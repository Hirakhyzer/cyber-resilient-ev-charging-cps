from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Telemetry:
    source: str
    step: int
    seq: int
    soc: float
    power_kw: float
    energy_kwh: float
    station_power_kw: float

    def with_updates(self, **kwargs):
        return replace(self, **kwargs)
