from dataclasses import dataclass

STATES = ["NORMAL", "WATCH", "CYBER_ANOMALY", "ISOLATE_SOURCE", "RECONSTRUCT_STATE", "RESCHEDULE", "DEGRADED_SERVICE", "RECOVERY", "SAFE_STOP"]

@dataclass
class ResilienceSupervisor:
    state: str = "NORMAL"
    clean_steps: int = 0

    def step(self, max_score: float, isolated_count: int, service_risk: float) -> str:
        if service_risk >= 0.95:
            self.state = "SAFE_STOP"
            self.clean_steps = 0
        elif max_score >= 0.85:
            self.state = "ISOLATE_SOURCE" if isolated_count else "CYBER_ANOMALY"
            self.clean_steps = 0
        elif max_score >= 0.65:
            self.state = "RECONSTRUCT_STATE"
            self.clean_steps = 0
        elif isolated_count:
            self.state = "RESCHEDULE"
            self.clean_steps = 0
        elif max_score >= 0.35:
            self.state = "WATCH"
            self.clean_steps = 0
        else:
            self.clean_steps += 1
            if self.state != "NORMAL" and self.clean_steps < 4:
                self.state = "RECOVERY"
            else:
                self.state = "NORMAL"
        return self.state
