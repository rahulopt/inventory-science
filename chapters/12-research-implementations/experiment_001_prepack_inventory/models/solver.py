"""Solver configuration independent of model formulation."""
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class SolverConfig:
    output_flag: int = 0
    mip_gap: float = 0.0
    feasibility_tol: float = 1e-8
    int_feas_tol: float = 1e-8
    time_limit: Optional[float] = None
    threads: Optional[int] = None
    seed: Optional[int] = None

def solve_model(model, config=None):
    config = config if config is not None else SolverConfig()
    for name, value in (
        ("OutputFlag", config.output_flag),
        ("MIPGap", config.mip_gap),
        ("FeasibilityTol", config.feasibility_tol),
        ("IntFeasTol", config.int_feas_tol),
        ("TimeLimit", config.time_limit),
        ("Threads", config.threads),
        ("Seed", config.seed),
    ):
        if value is not None:
            model.setParam(name, value)
    model.optimize()
    return model.Status
