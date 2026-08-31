def peak_power_kw(station_power: list[float]) -> float:
    return max(station_power, default=0.0)


def grid_energy_kwh(station_power: list[float], solar_power: list[float], dt_h: float) -> float:
    return sum(max(0.0, p - s) * dt_h for p, s in zip(station_power, solar_power))
