# Deterministic MILP refactoring plan

Status: agreed design; implementation pending.

## Module boundaries

- parameters.py: typed ModelParameters, validated input mapping, sets, composition, costs, initial stocks and arrival lookup.
- config.py: typed SolverConfig (time_limit, mip_gap, threads, seed, output_flag). Preserve MOQ mode from the validated instance; reject conflicting overrides.
- variables.py: typed DecisionVariables container and variable factory.
- constraints/: independent functions for MOQ, capacity, inventory balances and demand fulfillment. Explicit arguments: model, parameters, variables. Preserve domains and constraint names.
- objective.py: construct the ten named cost expressions from parameters and variables.
- deterministic.py: orchestration only; retain build_model(data) compatibility and its existing return contract.
- solver.py: apply solver configuration, optimize, check status and incumbent availability.
- solution.py: extract decisions, cost breakdown, status, gap and runtime; independent feasibility and cost checks.
- CLI: explicit input path, output path, model type and solver settings via argparse; deterministic only until other models exist.

## Invariants

No mathematical changes during refactoring. Preserve published pack-count MOQ default, optional SKU-unit mode, lead-time and pipeline logic, initial stocks, terminal state, nonnegative domains and all ten objective components. No fixed SKU, pack, warehouse, demand or cost values in model code. Period indexing follows the existing contiguous one-based contract. No silent relaxation of constraints.

## Sequence and acceptance gates

1. Establish executable baseline: hand-calculated objective 12 and multi-period fixture; record status, objective and cost breakdown.
2. Extract typed parameters and variable factory.
3. Extract constraint groups and objective; keep public build_model interface.
4. Add solver configuration, extraction and CLI.
5. Compare baseline and refactored feasibility, objective and cost totals within documented tolerance; do not require identical decisions when multiple optima exist.
6. Run existing 17 validation tests plus new solver and regression tests. Require a usable Gurobi license for solver tests; explicitly report skips.
7. Only then extend to DRO or alternative algorithms.

Avoid unnecessary inheritance, global mutable configuration and premature abstractions. Use typed data containers and independent functions. Do not claim equivalence until regression tests pass.
