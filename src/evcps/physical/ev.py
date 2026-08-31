from dataclasses import dataclass, field
from .battery import Battery

@dataclass
class EV:
    ev_id: str
    battery: Battery
    target_soc: float
    departure_step: int
    priority: float = 1.0
    connected: bool = True
    delivered_kwh: float = 0.0

    @property
    def soc(self) -> float:
        return self.battery.soc

    def energy_needed_kwh(self) -> float:
        return max(0.0, (self.target_soc - self.soc) * self.battery.capacity_kwh)

    def charge(self, power_kw: float, dt_h: float) -> float:
        if not self.connected:
            return 0.0
        applied = self.battery.step(power_kw, dt_h)
        self.delivered_kwh += max(0.0, applied * dt_h)
        return applied
