# Experiment 001 — Robust Prepack Inventory Optimization

## Research objective

Reproduce the published prepack inventory optimization approach, establish independently validated baselines, and investigate whether structure-aware adaptive optimization can improve decision quality and computational performance under fixed time budgets.

Reference: Jiu, Li and Luo, *Robust optimization of prepack-based inventory control and demand fulfillment for two-echelon e-commerce distribution networks*, [DOI](https://doi.org/10.1016/j.ejor.2026.08.020).

## Research roadmap

| Phase | Tasks | Deliverables | Completion gate | Status |
|---|---|---|---|---|
| 00 | Set up repository, branch and local paper storage | Research directory | Branch pushed; PDF excluded from Git | Complete |
| 01 | Study problem, assumptions, literature and supplement | paper_analysis.md | Assumptions and missing evidence documented | In progress |
| 02 | Transcribe and derive sets, parameters, variables, objective, constraints and decision timing | mathematical_formulation.md | Equation-by-equation review and hand-worked example | Pending |
| 03 | Design solver-independent schema, synthetic instances and validation | data/ and tests/ | Valid instances accepted; invalid inputs rejected | Pending |
| 04 | Implement deterministic MILP and independent solution validator | models/ and tests/ | Inventory balances, feasibility and objective independently verified; tiny instances cross-checked | Pending |
| 05 | Study and implement demand uncertainty and ambiguity set | Uncertainty model and tests | Information timing and uncertainty assumptions verified | Pending |
| 06 | Reproduce the original two-phase decomposition framework | algorithms/ | Each phase validated against applicable small-instance references; guarantees scoped correctly | Pending |
| 07 | Reproduce published computational experiments | benchmarks/ and results/ | Published settings matched where available; discrepancies and unavailable inputs reported | Pending |
| 08 | Establish controlled computational benchmarks | Benchmark harness and results | Same instances, budgets and documented hardware/settings; reproducible runs | Pending |
| 09 | Investigate improved formulations, bounds, warm starts and alternative algorithms | Ablation studies | Improvements measured against strong baselines, including negative results | Pending |
| 10 | Investigate automatic strategy selection and runtime adaptation | Adaptive prototype | Held-out evaluation under fixed budgets; valid certificates where available | Pending |
| 11 | Consolidate research findings | Technical report and reproducibility instructions | Results, limitations, code and configuration documented | Pending |

## Immediate milestone: M01 — Deterministic baseline

- [ ] Complete paper analysis and obtain or document missing supplementary material.
- [ ] Document the published formulation and verify decision timing.
- [ ] Resolve or explicitly parameterize the apparent MOQ interpretation ambiguity; do not silently alter published equations.
- [ ] Define input schema, initial inventory, pipeline arrivals, demand, capacities and costs.
- [ ] Create a small synthetic instance (2 SKUs, 3 prepacks, 2 FDCs, 2 zones, 3 periods).
- [ ] Implement data validation and tests.
- [ ] Implement the deterministic MILP using Gurobi.
- [ ] Implement independent feasibility and cost reconciliation.
- [ ] Cross-check tiny instances against hand calculations or exhaustive enumeration.
- [ ] Record baseline results and commit the milestone.

The deterministic model is a validation baseline, not a reproduction of the full adaptive distributionally robust model.

## Benchmark protocol

Record model construction time, time to first feasible solution, total runtime, objective value, valid bound, optimality gap, feasibility residuals, memory where measurable, and reoptimization time where applicable. Record solver versions, hardware, threads, seeds, tolerances and time limits. Compare objectives and bounds only for mathematically comparable models. Separate synthetic instances from published instances. Report timeouts, infeasibility and missing results explicitly.

## Planned directory structure

```text
experiment_001_prepack_inventory/
├── README.md
├── paper_analysis.md
├── mathematical_formulation.md
├── papers/                 # Local references; publisher PDFs excluded
├── data/                   # Schema, validation and instances
├── models/                 # Baselines and independent solution validation
├── algorithms/             # Reproduction and experimental methods
├── benchmarks/             # Experiment configurations and runners
├── results/                # Reproducible results and summaries
├── tests/
└── notebooks/
```

## Research and development rules

- Preserve published formulations separately from proposed modifications.
- Keep input contracts solver-independent.
- Verify mathematical correctness before performance tuning.
- Do not claim global optimality for approximate policies; state the scope of each certificate.
- Use fixed seeds and controlled budgets; separate tuning from held-out evaluation.
- Document assumptions, deviations, limitations and negative results.
- Keep publisher PDFs and restricted datasets out of the public repository.
- Update this roadmap and commit after each validated milestone. Merge into main only after review.

## Current next action

Complete Phase 01 and Phase 02 documentation before writing optimization code. The availability of the online supplement and original benchmark inputs remains to be verified. No implementation or computational results are claimed yet.
