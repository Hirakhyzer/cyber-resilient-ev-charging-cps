from evcps.simulation import Scenario, run_simulation
from evcps.cyber import AttackConfig

def test_normal_simulation_runs():
    r=run_simulation(Scenario('normal'),steps=30)
    assert len(r['logs'])==30 and r['summary']['service_resilience']>=0

def test_soc_spoof_creates_attack_labels_and_detection():
    s=Scenario('soc',AttackConfig('soc_bias',5,15,.3,'ev2'))
    r=run_simulation(s,steps=30)
    assert r['summary']['cyber']['tp']>0
