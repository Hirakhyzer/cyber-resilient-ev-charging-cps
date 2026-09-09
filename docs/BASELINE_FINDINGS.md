# Baseline Findings

These results come from the deterministic synthetic v0.1 benchmark and are not measurements from operational charging infrastructure.

With the default seed and configuration:

- normal charging produced no alarms and all four EVs reached their target SOC;
- obvious SOC, EV-power, and station-meter biases were detected throughout their configured attack windows in this baseline;
- ordinary replay reached about **54.8% recall**;
- metadata-rewritten replay reached about **38.7% recall**;
- sensor freeze reached about **67.7% recall**;
- the corrected command-scaling scenario now modifies the **simulated delivered charger command**, while preserving the controller's intended command and leaving telemetry as an independent observation; the attack window is aligned with active EV1 charging, but the current detector still records **0% recall**, making command-path integrity a confirmed detector blind spot rather than a scenario-implementation artifact;
- high latency produced a **14.2% false-positive rate**, illustrating the need for mode/network-aware thresholds;
- the current detector does not independently identify charger failure unless trustworthy telemetry exposes a resulting inconsistency.

The command-scaling correction is important for interpretation: older v0.1 code represented this scenario by scaling reported power telemetry and used a late attack window that could occur after the target EV had largely completed charging. The benchmark now separates **intended command**, **delivered simulated command**, and **observed physical power**, and regression tests ensure that the attack overlaps a nonzero charging command.

The strongest v0.2 research targets are therefore: stealthy temporal replay, command-path integrity, charger-fault versus cyberattack diagnosis, and communication-aware anomaly scoring.
