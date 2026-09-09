from evcps.cyber.attacks import AttackConfig, SyntheticAttackInjector
from evcps.simulation import Scenario, run_simulation


def test_command_scale_changes_command_not_telemetry():
    injector = SyntheticAttackInjector(AttackConfig("command_scale", 2, 4, 0.5, "ev1"))
    assert injector.apply_command("ev1", 10.0, 1) == 10.0
    assert injector.apply_command("ev1", 10.0, 3) == 5.0
    assert injector.apply_command("ev2", 10.0, 3) == 10.0


def test_command_scale_changes_delivered_command_during_active_charging():
    result = run_simulation(
        Scenario("command_scale", AttackConfig("command_scale", 10, 30, 0.45, "ev1")),
        seed=5,
    )
    active = [r for r in result["logs"] if 10 <= r["step"] <= 30]
    relevant = [
        r for r in active
        if "ev1" in r["intended_power_kw"] and abs(r["intended_power_kw"]["ev1"]) > 1e-9
    ]
    assert relevant, "the command-scaling benchmark must overlap an active EV1 charging command"
    mismatches = [
        abs(r["intended_power_kw"]["ev1"] - r["delivered_command_kw"]["ev1"])
        for r in relevant
    ]
    assert max(mismatches) > 1.0
    assert any(
        r["delivered_command_kw"]["ev1"] != r["intended_power_kw"]["ev1"]
        for r in relevant
    )
