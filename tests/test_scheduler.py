from evcps.simulation import build_default_system
from evcps.charging import TrustAwareScheduler

def test_scheduler_skips_low_trust_source():
    evs,_,hub=build_default_system(); s=TrustAwareScheduler(hub.transformer_limit_kw)
    a=s.allocate(evs,0,{"ev1":0.0,"ev2":1,"ev3":1,"ev4":1})
    assert "ev1" not in a
