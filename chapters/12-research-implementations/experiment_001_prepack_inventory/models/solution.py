"""Extract solution values without changing the mathematical model."""

def extract_solution(model, variables, components):
    result = {"status": int(model.Status), "solution_count": int(model.SolCount)}
    if not model.SolCount:
        return result
    result.update(
        objective=float(model.ObjVal),
        costs={name: float(expr.getValue()) for name, expr in components.items()},
        variables={
            name: [{"index": list(key) if isinstance(key, tuple) else [key],
                    "value": float(var.X)} for key, var in group.items()]
            for name, group in variables.items()
        },
        quality={"constraint_violation": float(model.ConstrVio),
                 "integrality_violation": float(model.IntVio),
                 "bound_violation": float(model.BoundVio)},
    )
    return result
