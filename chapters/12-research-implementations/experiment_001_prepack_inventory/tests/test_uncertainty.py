import pytest
from data.uncertainty import support_interval, validate_uncertainty

@pytest.mark.parametrize("gamma,expected", [(0,(10,10)),(.5,(7,15)),(1,(4,20))])
def test_support(gamma, expected):
    assert support_interval(10,4,20,gamma) == expected

@pytest.mark.parametrize("gamma", [-1,1.01,float("nan"),float("inf"),True,None])
def test_invalid_gamma(gamma):
    with pytest.raises(ValueError):
        support_interval(10,4,20,gamma)

@pytest.mark.parametrize("values", [(10,11,20),(10,4,9),(-1,0,2),(10,0,float("inf")),(True,0,2),(10,None,20)])
def test_invalid_bounds(values):
    with pytest.raises(ValueError):
        support_interval(*values,1)

def test_zero_width():
    assert support_interval(0,0,0,.5) == (0,0)

def instance():
    key = dict(sku_id="A",zone_id="Z",period_id=1)
    return dict(demand=[dict(key,quantity=10)],demand_uncertainty=[dict(key,mean=10,lower_bound=4,upper_bound=20)])

def test_valid():
    assert validate_uncertainty(instance()) == []

@pytest.mark.parametrize("change,rule", [
    ("missing","DU-006"),("duplicate","DU-002"),("unknown","DU-003"),
    ("bounds","DU-004"),("mean","DU-005"),("table","DU-001")])
def test_invalid_rows(change,rule):
    data = instance()
    rows = data["demand_uncertainty"]
    if change == "missing": rows.clear()
    elif change == "duplicate": rows.append(rows[0].copy())
    elif change == "unknown": rows[0]["sku_id"] = "B"
    elif change == "bounds": rows[0]["lower_bound"] = 11
    elif change == "mean": rows[0]["mean"] = 12
    elif change == "table": del data["demand_uncertainty"]
    assert rule in {e["rule"] for e in validate_uncertainty(data)}
