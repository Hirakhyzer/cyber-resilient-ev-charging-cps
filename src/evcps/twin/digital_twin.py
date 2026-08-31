from dataclasses import dataclass, field
from typing import Dict

@dataclass
class TwinState:
    soc: Dict[str, float] = field(default_factory=dict)
    energy_kwh: Dict[str, float] = field(default_factory=dict)
    station_power_kw: float = 0.0

@dataclass
class DigitalTwin:
    capacity_kwh: Dict[str, float]
    efficiency: float = 0.95
    model_mismatch: float = 0.0
    state: TwinState = field(default_factory=TwinState)

    def initialize(self, initial_soc: Dict[str, float]) -> None:
        self.state.soc = dict(initial_soc)
        self.state.energy_kwh = {k: 0.0 for k in initial_soc}

    def predict(self, allocations_kw: Dict[str, float], dt_h: float) -> TwinState:
        total = 0.0
        for ev_id, p in allocations_kw.items():
            if ev_id not in self.state.soc:
                continue
            cap = self.capacity_kwh[ev_id]
            eff = self.efficiency * (1.0 + self.model_mismatch)
            delta = p * dt_h * eff / cap if p >= 0 else p * dt_h / max(eff, 1e-6) / cap
            self.state.soc[ev_id] = max(0.0, min(1.0, self.state.soc[ev_id] + delta))
            self.state.energy_kwh[ev_id] += max(0.0, p * dt_h)
            total += p
        self.state.station_power_kw = total
        return self.state
