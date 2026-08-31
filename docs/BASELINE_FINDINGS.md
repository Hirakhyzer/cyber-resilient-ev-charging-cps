# Baseline Findings

These results come from the deterministic synthetic v0.1 benchmark and are not measurements from operational charging infrastructure.

With the default seed and configuration:

- normal charging produced no alarms and all four EVs reached their target SOC;
- obvious SOC, EV-power, and station-meter biases were detected throughout their configured attack windows in this baseline;
- ordinary replay reached about **54.8% recall**;
- metadata-rewritten replay reached about **38.7% recall**;
- sensor freeze reached about **67.7% recall**;
- the abstract command-scaling scenario was **not detected** by the current telemetry residual design;
- high latency produced a **14.2% false-positive rate**, illustrating the need for mode/network-aware thresholds;
- the current detector does not independently identify charger failure unless trustworthy telemetry exposes a resulting inconsistency.

The strongest v0.2 research targets are therefore: stealthy temporal replay, command-path integrity, charger-fault versus cyberattack diagnosis, and communication-aware anomaly scoring.
