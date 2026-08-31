from evcps.cyber import Telemetry, AttackConfig, SyntheticAttackInjector

def test_soc_bias_is_synthetic_transform():
    a=SyntheticAttackInjector(AttackConfig('soc_bias',0,10,0.2,'ev1'))
    p=Telemetry('ev1',1,1,.4,2,1,2)
    q=a.apply(p)
    assert abs(q.soc-0.6) < 1e-12
