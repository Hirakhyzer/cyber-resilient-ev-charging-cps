from dataclasses import dataclass

@dataclass
class SocEstimator:
    gain: float = 0.15

    def fuse(self, twin_soc: float, measured_soc: float, trust: float) -> float:
        g = self.gain * max(0.0, min(1.0, trust))
        return max(0.0, min(1.0, (1.0 - g) * twin_soc + g * measured_soc))
