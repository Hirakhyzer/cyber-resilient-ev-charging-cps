from dataclasses import dataclass
from .battery import Battery

@dataclass
class StationStorage:
    battery: Battery

    def step(self, requested_kw: float, dt_h: float) -> float:
        return self.battery.step(requested_kw, dt_h)
