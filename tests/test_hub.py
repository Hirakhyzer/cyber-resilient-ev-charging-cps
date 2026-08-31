from evcps.simulation import build_default_system

def test_hub_respects_transformer_limit():
    evs, chargers, hub=build_default_system()
    applied=hub.apply_allocations({k:30 for k in evs}, 1/12)
    assert sum(max(0,p) for p in applied.values()) <= hub.transformer_limit_kw + 1e-6
