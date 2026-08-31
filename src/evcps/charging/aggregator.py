from dataclasses import dataclass
from typing import Dict

@dataclass
class Aggregator:
    reserve_fraction: float = 0.05

    def enforce_site_limit(self, allocations: Dict[str, float], site_limit_kw: float, solar_kw: float = 0.0) -> Dict[str, float]:
        allowed_grid_draw = max(0.0, site_limit_kw * (1.0 - self.reserve_fraction) + solar_kw)
        positive = sum(max(0.0, p) for p in allocations.values())
        if positive <= allowed_grid_draw or positive == 0:
            return dict(allocations)
        scale = allowed_grid_draw / positive
        return {k: (v * scale if v > 0 else v) for k, v in allocations.items()}
