from dataclasses import dataclass, field
from typing import Dict

@dataclass
class TrustManager:
    decay: float = 0.22
    recovery: float = 0.035
    values: Dict[str, float] = field(default_factory=dict)

    def get(self, source: str) -> float:
        return self.values.get(source, 1.0)

    def update(self, source: str, anomaly_score: float) -> float:
        old = self.get(source)
        score = max(0.0, min(1.0, anomaly_score))
        new = old - self.decay * score + self.recovery * (1.0 - score) * (1.0 - old)
        self.values[source] = max(0.0, min(1.0, new))
        return self.values[source]
