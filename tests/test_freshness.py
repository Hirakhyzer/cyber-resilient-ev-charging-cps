from evcps.cyber import Telemetry, FreshnessMonitor

def test_replay_seq_detected():
    f=FreshnessMonitor(2)
    p=Telemetry('ev1',1,1,.5,1,1,1)
    assert f.score(p,1)==1.0
    assert f.score(p,2)==0.0
