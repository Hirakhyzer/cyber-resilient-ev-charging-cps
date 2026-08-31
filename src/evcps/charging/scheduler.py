from dataclasses import dataclass
from typing import Dict
from evcps.physical.ev import EV

@dataclass
class TrustAwareScheduler:
    hub_limit_kw: float
    min_trust_to_charge: float = 0.15

    def allocate(self, evs: Dict[str, EV], step: int, trust: Dict[str, float] | None = None) -> Dict[str, float]:
        trust = trust or {}
        weights = {}
        for ev_id, ev in evs.items():
            if not ev.connected or ev.energy_needed_kwh() <= 1e-9 or step >= ev.departure_step:
                continue
            remaining = max(1, ev.departure_step - step)
            urgency = ev.energy_needed_kwh() / remaining
            t = trust.get(ev_id, 1.0)
            if t < self.min_trust_to_charge:
                continue
            weights[ev_id] = max(1e-6, urgency * ev.priority * (0.35 + 0.65 * t))
        total = sum(weights.values())
        if total == 0:
            return {}
        alloc = {}
        for ev_id, w in weights.items():
            ev = evs[ev_id]
            alloc[ev_id] = min(ev.battery.max_charge_kw, self.hub_limit_kw * w / total)
        return alloc
