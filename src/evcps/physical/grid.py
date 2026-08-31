from dataclasses import dataclass

@dataclass
class Grid:
    import_limit_kw: float
    export_limit_kw: float = 0.0
    price_per_kwh: float = 0.20

    def clamp_exchange(self, kw: float) -> float:
        return max(-self.export_limit_kw, min(self.import_limit_kw, kw))
