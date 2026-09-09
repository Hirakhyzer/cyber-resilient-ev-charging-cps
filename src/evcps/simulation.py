from __future__ import annotations
from dataclasses import dataclass
from typing import Dict
import random

from evcps.physical import Battery, EV, Charger, ChargingHub, SolarPV
from evcps.charging import TrustAwareScheduler, Aggregator
from evcps.cyber import Telemetry, Network, AttackConfig, SyntheticAttackInjector, FreshnessMonitor
from evcps.twin import DigitalTwin, Uncertainty
from evcps.security import HybridDetector, TrustManager, diagnose, isolate_sources
from evcps.resilience import StateReconstructor, ResilienceSupervisor, apply_trust_derating, RecoveryTracker
from evcps.metrics import classification_metrics, departure_satisfaction, energy_not_served_kwh, peak_power_kw, grid_energy_kwh, service_resilience_score

@dataclass
class Scenario:
    name: str = "normal"
    attack: AttackConfig = None
    loss_prob: float = 0.0
    delay_steps: int = 0
    jitter_steps: int = 0
    charger_fault_step: int | None = None
    v2g_event: tuple[int, int] | None = None

    def __post_init__(self):
        if self.attack is None:
            self.attack = AttackConfig()


def build_default_system():
    evs = {
        "ev1": EV("ev1", Battery(60.0, 0.25, 11.0, 7.0), 0.80, 80, 1.2),
        "ev2": EV("ev2", Battery(75.0, 0.40, 22.0, 10.0), 0.85, 90, 1.0),
        "ev3": EV("ev3", Battery(52.0, 0.55, 7.4, 0.0), 0.90, 70, 1.3),
        "ev4": EV("ev4", Battery(82.0, 0.30, 22.0, 12.0), 0.75, 100, 0.9),
    }
    chargers = {
        "c1": Charger("c1", 11.0, bidirectional=True),
        "c2": Charger("c2", 22.0, bidirectional=True),
        "c3": Charger("c3", 7.4),
        "c4": Charger("c4", 22.0, bidirectional=True),
    }
    assignments = {"ev1": "c1", "ev2": "c2", "ev3": "c3", "ev4": "c4"}
    return evs, chargers, ChargingHub(evs, chargers, assignments, transformer_limit_kw=45.0)


def run_simulation(scenario: Scenario, steps: int = 120, dt_h: float = 1/12, seed: int = 5) -> dict:
    rng = random.Random(seed)
    evs, chargers, hub = build_default_system()
    scheduler = TrustAwareScheduler(hub_limit_kw=hub.transformer_limit_kw)
    aggregator = Aggregator(reserve_fraction=0.05)
    solar = SolarPV(peak_kw=16.0)
    network = Network(scenario.loss_prob, scenario.delay_steps, scenario.jitter_steps, seed=seed)
    injector = SyntheticAttackInjector(scenario.attack)
    freshness = FreshnessMonitor(max_age_steps=max(2, scenario.delay_steps + scenario.jitter_steps + 1))
    twin = DigitalTwin({k: ev.battery.capacity_kwh for k, ev in evs.items()}, efficiency=0.95, model_mismatch=0.01)
    twin.initialize({k: ev.soc for k, ev in evs.items()})
    uncertainty = Uncertainty()
    detector = HybridDetector(uncertainty)
    trust = TrustManager()
    recon = StateReconstructor()
    supervisor = ResilienceSupervisor()
    recovery = RecoveryTracker()

    initial_soc = {k: ev.soc for k, ev in evs.items()}
    required_kwh = {k: max(0.0, (ev.target_soc - ev.soc) * ev.battery.capacity_kwh) for k, ev in evs.items()}
    seq = {k: 0 for k in evs}
    logs = []
    attack_labels = []
    alarms = []
    station_power_hist = []
    solar_hist = []

    latest_trust = {k: 1.0 for k in evs}
    for step in range(steps):
        if scenario.charger_fault_step is not None and step == scenario.charger_fault_step:
            chargers["c2"].available = False

        allocations = scheduler.allocate(evs, step, latest_trust)
        solar_kw = solar.power(step, steps)
        allocations = aggregator.enforce_site_limit(allocations, hub.transformer_limit_kw, solar_kw)
        if scenario.v2g_event and scenario.v2g_event[0] <= step <= scenario.v2g_event[1]:
            for ev_id, ev in evs.items():
                if ev.battery.max_discharge_kw > 0 and ev.soc > 0.55:
                    allocations[ev_id] = -min(3.0, ev.battery.max_discharge_kw)
        allocations = apply_trust_derating(allocations, latest_trust)

        # Preserve the controller's intended command separately from the simulated
        # command path. This makes command-path manipulation a physical/control
        # effect rather than a telemetry rewrite.
        intended_allocations = dict(allocations)
        delivered_commands = {
            ev_id: injector.apply_command(ev_id, command_kw, step)
            for ev_id, command_kw in intended_allocations.items()
        }
        applied = hub.apply_allocations(delivered_commands, dt_h)
        station_power = sum(applied.values())
        station_power_hist.append(station_power)
        solar_hist.append(solar_kw)
        twin_state = twin.predict(applied, dt_h)

        for ev_id, ev in evs.items():
            seq[ev_id] += 1
            measured_soc = max(0.0, min(1.0, ev.soc + rng.gauss(0, 0.004)))
            measured_p = applied.get(ev_id, 0.0) + rng.gauss(0, 0.25)
            station_meas = station_power + rng.gauss(0, 0.35)
            packet = Telemetry(ev_id, step, seq[ev_id], measured_soc, measured_p, ev.delivered_kwh, station_meas)
            packet = injector.apply(packet)
            network.send(packet, step)

        received = network.receive(step)
        step_scores = []
        step_alarm = False
        active_attack = scenario.attack.start <= step <= scenario.attack.end and scenario.attack.kind != "none"
        attack_labels.append(active_attack)
        diagnoses = []
        reconstructed = {}
        for packet in received:
            fr = freshness.score(packet, step)
            twin_soc = twin_state.soc.get(packet.source, packet.soc)
            intended_command = intended_allocations.get(packet.source, 0.0)
            det = detector.evaluate(packet, twin_soc, intended_command, station_power, fr)
            step_scores.append(det.score)
            step_alarm = step_alarm or det.alarm
            t = trust.update(packet.source, det.score)
            latest_trust[packet.source] = t
            reconstructed[packet.source] = recon.soc(packet.soc, twin_soc, t)
            charger_id = hub.assignments[packet.source]
            diagnoses.append(diagnose(alarm=det.alarm, freshness=fr, soc_z=det.soc_z, power_z=det.power_z, balance_z=det.balance_z, charger_available=chargers[charger_id].available))

        alarms.append(step_alarm)
        isolated = isolate_sources(latest_trust)
        service_risk = sum(1 for ev_id, ev in evs.items() if step > ev.departure_step and ev.soc < ev.target_soc) / max(1, len(evs))
        state = supervisor.step(max(step_scores, default=0.0), len(isolated), service_risk)
        recovery.observe(step, step_alarm, state)
        logs.append({
            "step": step,
            "station_power_kw": station_power,
            "solar_kw": solar_kw,
            "max_anomaly_score": max(step_scores, default=0.0),
            "alarm": step_alarm,
            "supervisor_state": state,
            "isolated": sorted(isolated),
            "trust": dict(latest_trust),
            "diagnoses": diagnoses,
            "reconstructed_soc": reconstructed,
            "intended_power_kw": dict(intended_allocations),
            "delivered_command_kw": dict(delivered_commands),
            "applied_power_kw": dict(applied),
            "soc": {k: ev.soc for k, ev in evs.items()},
        })

    final_soc = {k: ev.soc for k, ev in evs.items()}
    delivered = {k: ev.delivered_kwh for k, ev in evs.items()}
    targets = {k: ev.target_soc for k, ev in evs.items()}
    cyber = classification_metrics(attack_labels, alarms)
    satisfaction = departure_satisfaction(final_soc, targets)
    ens = energy_not_served_kwh(required_kwh, delivered)
    required_total = sum(required_kwh.values())
    summary = {
        "scenario": scenario.name,
        "cyber": cyber,
        "departure_satisfaction": satisfaction,
        "energy_not_served_kwh": ens,
        "service_resilience": service_resilience_score(satisfaction, ens, required_total),
        "peak_station_power_kw": peak_power_kw(station_power_hist),
        "grid_energy_kwh": grid_energy_kwh(station_power_hist, solar_hist, dt_h),
        "recovery_steps": recovery.recovery_steps,
        "final_soc": final_soc,
        "initial_soc": initial_soc,
        "final_trust": dict(latest_trust),
    }
    return {"summary": summary, "logs": logs}


def benchmark_scenarios() -> list[Scenario]:
    return [
        Scenario("normal"),
        Scenario("soc_spoof", AttackConfig("soc_bias", 35, 65, 0.22, "ev2")),
        Scenario("power_meter_fdi", AttackConfig("power_bias", 35, 65, 8.0, "ev1")),
        Scenario("station_meter_bias", AttackConfig("meter_bias", 35, 65, 10.0, "ev3")),
        Scenario("replay", AttackConfig("replay", 35, 65, target="ev2", replay_lag=6)),
        Scenario("rewritten_replay", AttackConfig("rewritten_replay", 35, 65, target="ev2", replay_lag=6)),
        Scenario("sensor_freeze", AttackConfig("freeze", 35, 65, target="ev3")),
        Scenario("packet_loss", loss_prob=0.25),
        Scenario("high_latency", delay_steps=3, jitter_steps=2),
        Scenario("command_scale", AttackConfig("command_scale", 35, 65, 0.45, "ev1")),
        Scenario("charger_fault", charger_fault_step=45),
        Scenario("attack_plus_fault", AttackConfig("soc_bias", 35, 65, 0.20, "ev2"), charger_fault_step=48),
        Scenario("attack_during_v2g", AttackConfig("power_bias", 45, 70, 6.0, "ev4"), v2g_event=(40, 75)),
    ]
