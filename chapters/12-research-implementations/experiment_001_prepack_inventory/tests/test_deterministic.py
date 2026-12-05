import importlib.util
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

gp = pytest.importorskip("gurobipy")
validation = load_module("prepack_validation", "data/validation.py")
package_name = "_prepack_inventory_models"
package_spec = importlib.util.spec_from_loader(package_name, loader=None, is_package=True)
package = importlib.util.module_from_spec(package_spec)
package.__path__ = [str(ROOT / "models")]
sys.modules[package_name] = package
deterministic = importlib.import_module(f"{package_name}.deterministic")
solver = importlib.import_module(f"{package_name}.solver")
solution = importlib.import_module(f"{package_name}.solution")
validator = importlib.import_module(f"{package_name}.solution_validator")

@pytest.mark.parametrize("filename", [
    "hand_calculated_1sku.json",
    "synthetic_2sku_3pack_3period.json",
])
def test_baseline(filename):
    data = validation.load_instance(ROOT / "data/instances" / filename)
    model, variables, components = deterministic.build_model(data)
    try:
        solver.solve_model(model)
        assert model.Status == gp.GRB.OPTIMAL
        assert model.ConstrVio <= 1e-6
        assert model.IntVio <= 1e-6
        assert model.BoundVio <= 1e-6
        costs = {name: expr.getValue() for name, expr in components.items()}
        report = solution.extract_solution(model, variables, components)
        checked = validator.validate_solution(data, report)
        assert checked["valid"], checked["violations"]
        assert not validator.validate_solution(data, dict(report, objective=report["objective"] + 1))["valid"]
        assert report["objective"] == pytest.approx(model.ObjVal)
        assert report["costs"] == pytest.approx(costs)
        assert set(report["variables"]) == set(variables)
        assert len(costs) == 10
        assert sum(costs.values()) == pytest.approx(model.ObjVal)
        print(filename, model.ObjVal, costs)
        if filename == "synthetic_2sku_3pack_3period.json":
            assert model.ObjVal == pytest.approx(169.5, abs=1e-6, rel=0)
        if filename == "hand_calculated_1sku.json":
            assert model.ObjVal == pytest.approx(12)
            assert variables["w"]["PA", "F1", 1].X == pytest.approx(1)
            assert variables["q"]["A", "F1", "Z1", 1].X == pytest.approx(8)
            assert variables["z"]["A", "F1", 2].X == pytest.approx(2)
    finally:
        model.dispose()
