from evcps.security import TrustManager

def test_trust_decays_on_anomaly():
    t=TrustManager(); before=t.get('ev1'); after=t.update('ev1',1.0)
    assert after<before
