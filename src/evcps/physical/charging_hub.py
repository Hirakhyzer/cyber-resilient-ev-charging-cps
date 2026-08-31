from dataclasses import dataclass
from typing import Dict
from .ev import EV
from .charger import Charger

@dataclass
class ChargingHub:
    evs: Dict[str, EV]
    chargers: Dict[str, Charger]
    assignments: Dict[str, str]
    transformer_limit_kw: float

    def apply_allocations(self, allocations: Dict[str, float], dt_h: float) -> Dict[str, float]:
        raw = {}
        for ev_id, requested in allocations.items():
            if ev_id not in self.evs or ev_id not in self.assignments:
                continue
            charger_id = self.assignments[ev_id]
            charger = self.chargers[charger_id]
            raw[ev_id] = charger.clamp(requested)
        positive_total = sum(max(0.0, p) for p in raw.values())
        scale = 1.0 if positive_total <= self.transformer_limit_kw or positive_total == 0 else self.transformer_limit_kw / positive_total
        applied = {}
        for ev_id, p in raw.items():
            p2 = p * scale if p > 0 else p
            applied[ev_id] = self.evs[ev_id].charge(p2, dt_h)
        return applied
