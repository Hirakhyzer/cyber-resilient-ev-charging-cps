from evcps.resilience import ResilienceSupervisor

def test_supervisor_reconstructs_on_medium_alarm():
    s=ResilienceSupervisor(); state=s.step(.7,0,0)
    assert state=='RECONSTRUCT_STATE'
