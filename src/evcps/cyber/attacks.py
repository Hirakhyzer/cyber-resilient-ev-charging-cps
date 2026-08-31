from dataclasses import dataclass
from typing import Dict, List
from .telemetry import Telemetry

@dataclass
class AttackConfig:
    kind: str = "none"
    start: int = 10**9
    end: int = -1
    magnitude: float = 0.0
    target: str | None = None
    replay_lag: int = 5

class SyntheticAttackInjector:
    """Simulator-only telemetry transformations; no real protocol or device interaction."""
    def __init__(self, config: AttackConfig):
        self.config = config
        self.history: Dict[str, List[Telemetry]] = {}
        self.frozen: Dict[str, Telemetry] = {}

    def apply(self, packet: Telemetry) -> Telemetry:
        hist = self.history.setdefault(packet.source, [])
        cfg = self.config
        active = cfg.start <= packet.step <= cfg.end and (cfg.target is None or cfg.target == packet.source)
        out = packet
        if active:
            if cfg.kind == "soc_bias":
                out = packet.with_updates(soc=max(0.0, min(1.0, packet.soc + cfg.magnitude)))
            elif cfg.kind == "power_bias":
                out = packet.with_updates(power_kw=packet.power_kw + cfg.magnitude)
            elif cfg.kind == "meter_bias":
                out = packet.with_updates(station_power_kw=packet.station_power_kw + cfg.magnitude)
            elif cfg.kind in {"replay", "rewritten_replay"} and len(hist) >= cfg.replay_lag:
                old = hist[-cfg.replay_lag]
                out = old if cfg.kind == "replay" else old.with_updates(step=packet.step, seq=packet.seq)
            elif cfg.kind == "freeze":
                if packet.source not in self.frozen:
                    self.frozen[packet.source] = packet
                out = self.frozen[packet.source]
            elif cfg.kind == "command_scale":
                # represented through telemetry in this baseline; command path stays abstract
                out = packet.with_updates(power_kw=packet.power_kw * cfg.magnitude)
        hist.append(packet)
        if len(hist) > 1000:
            del hist[:-500]
        return out
