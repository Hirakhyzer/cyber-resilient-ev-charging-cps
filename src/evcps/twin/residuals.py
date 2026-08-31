def soc_residual(measured: float, predicted: float) -> float:
    return measured - predicted

def power_residual(measured: float, commanded: float) -> float:
    return measured - commanded

def station_balance_residual(station_measured: float, ev_powers: list[float]) -> float:
    return station_measured - sum(ev_powers)
