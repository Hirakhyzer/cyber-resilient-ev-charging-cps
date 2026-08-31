from dataclasses import dataclass, field
from typing import List, Tuple
import random
from .telemetry import Telemetry

@dataclass
class Network:
    loss_prob: float = 0.0
    base_delay_steps: int = 0
    jitter_steps: int = 0
    seed: int = 7
    queue: List[Tuple[int, Telemetry]] = field(default_factory=list)

    def __post_init__(self):
        self._rng = random.Random(self.seed)

    def send(self, packet: Telemetry, now_step: int) -> None:
        if self._rng.random() < self.loss_prob:
            return
        jitter = self._rng.randint(0, self.jitter_steps) if self.jitter_steps > 0 else 0
        self.queue.append((now_step + self.base_delay_steps + jitter, packet))

    def receive(self, now_step: int) -> List[Telemetry]:
        ready = [p for due, p in self.queue if due <= now_step]
        self.queue = [(due, p) for due, p in self.queue if due > now_step]
        return ready
