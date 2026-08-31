from dataclasses import dataclass

@dataclass
class RecoveryTracker:
    first_alarm_step: int | None = None
    recovered_step: int | None = None

    def observe(self, step: int, alarm: bool, state: str) -> None:
        if alarm and self.first_alarm_step is None:
            self.first_alarm_step = step
        if self.first_alarm_step is not None and state == "NORMAL" and step > self.first_alarm_step:
            self.recovered_step = step

    @property
    def recovery_steps(self) -> int | None:
        if self.first_alarm_step is None or self.recovered_step is None:
            return None
        return self.recovered_step - self.first_alarm_step
