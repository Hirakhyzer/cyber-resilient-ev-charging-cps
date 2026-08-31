from dataclasses import dataclass

@dataclass
class Uncertainty:
    soc_sigma: float = 0.025
    power_sigma_kw: float = 1.5
    station_sigma_kw: float = 2.0
