from dataclasses import dataclass

@dataclass
class StateReconstructor:
    measurement_trust_threshold: float = 0.45

    def soc(self, measured_soc: float, twin_soc: float, trust: float) -> float:
        if trust < self.measurement_trust_threshold:
            return twin_soc
        alpha = max(0.0, min(1.0, trust))
        return alpha * measured_soc + (1.0 - alpha) * twin_soc
