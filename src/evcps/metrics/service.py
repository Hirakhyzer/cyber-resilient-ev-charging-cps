def departure_satisfaction(final_soc: dict[str, float], targets: dict[str, float]) -> float:
    if not targets:
        return 1.0
    vals = [min(1.0, final_soc[k] / max(targets[k], 1e-9)) for k in targets]
    return sum(vals) / len(vals)


def energy_not_served_kwh(required_kwh: dict[str, float], delivered_kwh: dict[str, float]) -> float:
    return sum(max(0.0, required_kwh[k] - delivered_kwh.get(k, 0.0)) for k in required_kwh)
