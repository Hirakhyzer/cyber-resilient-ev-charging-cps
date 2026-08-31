from dataclasses import dataclass, field
from typing import Dict
from .telemetry import Telemetry

@dataclass
class FreshnessMonitor:
    max_age_steps: int = 2
    last_seq: Dict[str, int] = field(default_factory=dict)

    def score(self, packet: Telemetry, now_step: int) -> float:
        age_bad = now_step - packet.step > self.max_age_steps
        prev = self.last_seq.get(packet.source)
        seq_bad = prev is not None and packet.seq <= prev
        self.last_seq[packet.source] = max(packet.seq, prev if prev is not None else packet.seq)
        return 0.0 if (age_bad or seq_bad) else 1.0
