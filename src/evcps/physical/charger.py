from dataclasses import dataclass

@dataclass
class Charger:
    charger_id: str
    max_power_kw: float
    min_power_kw: float = 0.0
    bidirectional: bool = False
    available: bool = True

    def clamp(self, requested_kw: float) -> float:
        if not self.available:
            return 0.0
        lo = -self.max_power_kw if self.bidirectional else self.min_power_kw
        return max(lo, min(self.max_power_kw, requested_kw))
