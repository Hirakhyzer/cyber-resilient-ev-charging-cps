from dataclasses import dataclass

@dataclass
class Battery:
    capacity_kwh: float
    soc: float
    max_charge_kw: float
    max_discharge_kw: float = 0.0
    efficiency: float = 0.95

    def step(self, power_kw: float, dt_h: float) -> float:
        """Positive power charges; negative power discharges. Returns applied power."""
        p = max(-self.max_discharge_kw, min(self.max_charge_kw, power_kw))
        if p >= 0:
            delta = p * dt_h * self.efficiency / self.capacity_kwh
        else:
            delta = p * dt_h / (self.efficiency * self.capacity_kwh)
        next_soc = max(0.0, min(1.0, self.soc + delta))
        # adjust applied power if clipping occurred
        actual_delta = next_soc - self.soc
        self.soc = next_soc
        if dt_h <= 0:
            return 0.0
        if actual_delta >= 0:
            return actual_delta * self.capacity_kwh / (dt_h * self.efficiency)
        return actual_delta * self.capacity_kwh * self.efficiency / dt_h
