from typing import Dict
from evcps.physical.ev import EV


def v2g_support(evs: Dict[str, EV], requested_export_kw: float, min_soc: float = 0.45) -> Dict[str, float]:
    """Return negative-power allocations for eligible bidirectional EVs in the simulator."""
    eligible = [ev for ev in evs.values() if ev.connected and ev.battery.max_discharge_kw > 0 and ev.soc > min_soc]
    if not eligible or requested_export_kw <= 0:
        return {}
    share = requested_export_kw / len(eligible)
    return {ev.ev_id: -min(share, ev.battery.max_discharge_kw) for ev in eligible}
