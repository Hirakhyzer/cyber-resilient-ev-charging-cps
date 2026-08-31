from evcps.twin import DigitalTwin

def test_twin_soc_increases_under_charge():
    t=DigitalTwin({'ev1':50}); t.initialize({'ev1':.5}); t.predict({'ev1':10},.1)
    assert t.state.soc['ev1']>.5
