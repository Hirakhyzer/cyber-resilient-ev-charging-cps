from typing import Dict

def apply_trust_derating(allocations: Dict[str, float], trust: Dict[str, float], floor: float = 0.20) -> Dict[str, float]:
    out = {}
    for ev_id, p in allocations.items():
        t = max(floor, min(1.0, trust.get(ev_id, 1.0)))
        out[ev_id] = p * t
    return out
