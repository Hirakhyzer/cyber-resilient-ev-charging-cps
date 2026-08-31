def service_resilience_score(satisfaction: float, energy_not_served: float, required_total: float) -> float:
    energy_component = 1.0 if required_total <= 0 else max(0.0, 1.0 - energy_not_served / required_total)
    return max(0.0, min(1.0, 0.55 * satisfaction + 0.45 * energy_component))
