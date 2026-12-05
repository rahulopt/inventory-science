"""Known-demand prepack MILP; no adaptive DRO claims."""
import gurobipy as gp
from .parameters import make_parameters
from .variables import create_variables
from .constraints import add_constraints
from .objective import set_objective


def build_model(data):
    parameters = make_parameters(data)
    m = gp.Model("deterministic_prepack")
    variables = create_variables(m, parameters)
    add_constraints(m, parameters, variables)
    components = set_objective(m, parameters, variables)
    m.update()
    return m, variables, components
