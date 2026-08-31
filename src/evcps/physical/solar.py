from dataclasses import dataclass
import math

@dataclass
class SolarPV:
    peak_kw: float

    def power(self, step: int, total_steps: int) -> float:
        if total_steps <= 1:
            return 0.0
        phase = step / (total_steps - 1)
        return self.peak_kw * max(0.0, math.sin(math.pi * phase))
