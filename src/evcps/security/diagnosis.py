def diagnose(*, alarm: bool, freshness: float, soc_z: float, power_z: float, balance_z: float, charger_available: bool = True) -> str:
    if not charger_available:
        return "CHARGER_FAULT"
    if not alarm:
        return "NORMAL"
    if freshness < 0.5:
        return "TEMPORAL_ANOMALY"
    if soc_z >= max(power_z, balance_z) and soc_z > 2.0:
        return "SOC_INTEGRITY_ANOMALY"
    if power_z > 2.0:
        return "POWER_INTEGRITY_ANOMALY"
    if balance_z > 2.0:
        return "METER_INCONSISTENCY"
    return "UNKNOWN_ANOMALY"
