from evcps.physical import Battery

def test_battery_charge_increases_soc():
    b=Battery(50,0.5,10)
    p=b.step(10,1)
    assert p>0 and b.soc>0.5

def test_battery_clamps_soc():
    b=Battery(10,0.99,50)
    b.step(50,1)
    assert 0 <= b.soc <= 1
