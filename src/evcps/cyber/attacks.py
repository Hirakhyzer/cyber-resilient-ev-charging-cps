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
    """Simulator-only telemetry and abstract command transformations; no real protocol or device interaction."""
    def __init__(self, config: AttackConfig):
        self.config = config
        self.history: Dict[str, List[Telemetry]] = {}
        self.frozen: Dict[str, Telemetry] = {}

    def _active(self, source: str, step: int) -> bool:
        cfg = self.config
        return cfg.start <= step <= cfg.end and (cfg.target is None or cfg.target == source)

    def apply_command(self, source: str, command_kw: float, step: int) -> float:
        """Apply bounded simulator-only command-path manipulation.

        ``command_scale`` changes the command delivered to the simulated charger while
        leaving telemetry untouched. This lets the detector compare observed physical
        power with the controller's intended command instead of conflating command
        manipulation with telemetry falsification.
        """
        if self.config.kind == "command_scale" and self._active(source, step):
            return command_kw * self.config.magnitude
        return command_kw

    def apply(self, packet: Telemetry) -> Telemetry:
        hist = self.history.setdefault(packet.source, [])
        cfg = self.config
        active = self._active(packet.source, packet.step)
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
                # Command scaling is applied by apply_command() before the physical hub.
                # Telemetry remains an independent observation of the resulting power.
                out = packet
        hist.append(packet)
        if len(hist) > 1000:
            del hist[:-500]
        return out
