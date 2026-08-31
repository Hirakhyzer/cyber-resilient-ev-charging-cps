from evcps.metrics import classification_metrics

def test_metrics():
    m=classification_metrics([1,1,0,0],[1,0,1,0])
    assert m['tp']==1 and m['fp']==1 and m['fn']==1 and m['tn']==1
