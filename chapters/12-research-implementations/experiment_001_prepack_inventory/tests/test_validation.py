import importlib.util
import json
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("prepack_validation", ROOT / "data/validation.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
validate = module.validate
FIXTURE = ROOT / "data/instances/synthetic_2sku_3pack_3period.json"

@pytest.fixture
def data():
    return json.loads(FIXTURE.read_text())

def test_valid(data):
    assert validate(data) == []
    assert module.load_instance(FIXTURE) == data

@pytest.mark.parametrize("table,field,value,rule", [
    ("demand","quantity",-1,"DV-001"),
    ("demand","quantity",True,"DV-001"),
    ("demand","quantity",float("nan"),"DV-001"),
    ("pack","lead_time",0,"DV-001"),
    ("pack_composition","units_per_pack",1.5,"DV-001"),
    ("demand","sku_id","unknown","DV-002"),
    ("moq","minimum",0.5,"DV-003"),
    ("pipeline_arrivals","period_id",3,"DV-007"),
    ("configuration","rdc_capacity",1,"DV-009"),
    ("configuration","moq_mode","invalid","DV-001"),
])
def test_invalid_field(data, table, field, value, rule):
    data[table][0][field] = value
    assert rule in {e["rule"] for e in validate(data)}

def test_duplicate(data):
    data["demand"].append(data["demand"][0].copy())
    assert "DV-002" in {e["rule"] for e in validate(data)}

def test_missing_row(data):
    data["demand"].pop()
    assert "DV-006" in {e["rule"] for e in validate(data)}

def test_missing_table(data):
    del data["pack_cost"]
    assert "DV-001" in {e["rule"] for e in validate(data)}

def test_empty_composition(data):
    data["pack_composition"] = []
    assert {"DV-004","DV-008"} <= {e["rule"] for e in validate(data)}

def test_unit_moq(data):
    data["configuration"][0]["moq_mode"] = "sku_units"
    data["moq"][0]["minimum"] = 0.5
    assert validate(data) == []

def test_loader_rejects_invalid(data, tmp_path):
    data["demand"][0]["quantity"] = -1
    path = tmp_path / "invalid.json"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="DV-001"):
        module.load_instance(path)
