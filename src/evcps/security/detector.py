from dataclasses import dataclass
from evcps.cyber.telemetry import Telemetry
from evcps.twin.uncertainty import Uncertainty

@dataclass
class Detection:
    score: float
    soc_z: float
    power_z: float
    balance_z: float
    freshness: float
    alarm: bool

@dataclass
class HybridDetector:
    uncertainty: Uncertainty
    threshold: float = 0.65

    def evaluate(self, packet: Telemetry, twin_soc: float, commanded_kw: float, station_ev_sum_kw: float, freshness: float) -> Detection:
        soc_z = abs(packet.soc - twin_soc) / max(self.uncertainty.soc_sigma, 1e-9)
        power_z = abs(packet.power_kw - commanded_kw) / max(self.uncertainty.power_sigma_kw, 1e-9)
        balance_z = abs(packet.station_power_kw - station_ev_sum_kw) / max(self.uncertainty.station_sigma_kw, 1e-9)
        residual_component = min(1.0, max(soc_z, power_z, balance_z) / 4.0)
        temporal_component = 1.0 - freshness
        score = min(1.0, 0.72 * residual_component + 0.28 * temporal_component)
        return Detection(score, soc_z, power_z, balance_z, freshness, score >= self.threshold)
