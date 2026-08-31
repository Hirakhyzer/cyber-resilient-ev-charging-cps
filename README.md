# Cyber-Resilient EV Charging Cyber-Physical System

[![CI](https://github.com/Hirakhyzer/cyber-resilient-ev-charging-cps/actions/workflows/ci.yml/badge.svg)](https://github.com/Hirakhyzer/cyber-resilient-ev-charging-cps/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Status](https://img.shields.io/badge/status-research%20prototype-orange)

A reproducible **EV charging + V2G + cybersecurity + CPS** research platform centered on a resilience loop: **Detect → Diagnose → Reconstruct → Reschedule → Recover**.

> **Safety and research boundary:** this repository is simulation-only. It contains no real charger credentials, firmware payloads, OCPP exploitation, utility targeting, or operational EVSE control. Cyber scenarios modify only synthetic in-memory telemetry and abstract simulator commands.

## Core research question

**Can an EV charging CPS preserve charging service when telemetry becomes untrustworthy by combining digital-twin predictions, temporal consistency, source trust, state reconstruction, and trust-aware rescheduling?**

```text
EVs + Chargers + Hub + Solar
          ↓
      Telemetry
          ↓
   Loss / delay / synthetic attack
          ↓
      Digital Twin
          ↓
 Physics + freshness detector
          ↓
   Trust + diagnosis
          ↓
 State reconstruction
          ↓
 Trust-aware rescheduling
          ↓
 Resilient charging service
```

## Implemented in v0.1

- four heterogeneous EV battery models with SOC and departure targets;
- AC/DC-like charger abstractions and a charging-hub transformer constraint;
- solar generation and V2G event support;
- urgency/priority-based charging scheduler with source-trust weighting;
- timestamped/sequence-numbered telemetry;
- packet loss, delay and jitter;
- simulator-only SOC bias, EV power bias, station-meter bias, replay, rewritten replay, freeze and abstract command scaling;
- digital-twin SOC/energy/power prediction with deliberate model mismatch;
- uncertainty-normalized physics residuals plus freshness checks;
- per-EV dynamic trust;
- diagnosis labels for temporal, SOC, power, meter and charger anomalies;
- source isolation, SOC reconstruction, trust-aware derating and recovery state machine;
- service, energy, cyber and resilience metrics;
- reproducible scenario benchmark, plots, unit tests and CI.

## Quick start

```bash
git clone https://github.com/Hirakhyzer/cyber-resilient-ev-charging-cps.git
cd cyber-resilient-ev-charging-cps
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e '.[dev]'
pytest
python scripts/run_demo.py
python scripts/run_scenarios.py
```

## Benchmark scenarios

Normal charging, SOC spoofing, power-meter FDI, station-meter bias, replay, rewritten replay, sensor freeze, packet loss, latency/jitter, abstract command scaling, charger failure, simultaneous attack + charger fault, and attack during V2G support.

## Scientific integrity

All default electrical parameters, attack windows and thresholds are illustrative. Synthetic outputs must not be described as measurements from a real charging network. Publications should report software commit, configuration, random seed, attack window, thresholds, model mismatch, and parameter provenance.

See `docs/` for architecture, physical model, digital twin, threat model, detection method, trust and reconstruction logic, service recovery, benchmark protocol, baseline findings, reproducibility and roadmap.
