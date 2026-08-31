from evcps.security import HybridDetector
from evcps.twin import Uncertainty
from evcps.cyber import Telemetry

def test_detector_flags_large_soc_residual():
    d=HybridDetector(Uncertainty())
    p=Telemetry('ev1',1,1,.8,5,1,5)
    r=d.evaluate(p,.5,5,5,1.0)
    assert r.alarm
