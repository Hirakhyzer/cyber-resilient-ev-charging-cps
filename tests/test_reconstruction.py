from evcps.resilience import StateReconstructor

def test_low_trust_uses_twin():
    r=StateReconstructor(.5)
    assert r.soc(.2,.7,.1)==.7
