# Service Recovery

The resilience supervisor exposes states `NORMAL`, `WATCH`, `CYBER_ANOMALY`, `ISOLATE_SOURCE`, `RECONSTRUCT_STATE`, `RESCHEDULE`, `DEGRADED_SERVICE`, `RECOVERY`, and `SAFE_STOP`. Recovery quality is evaluated through departure-SOC satisfaction, energy not served, peak charging power and recovery duration.
