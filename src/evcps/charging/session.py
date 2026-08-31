from dataclasses import dataclass

@dataclass
class ChargingSession:
    ev_id: str
    charger_id: str
    arrival_step: int
    departure_step: int
    target_soc: float
