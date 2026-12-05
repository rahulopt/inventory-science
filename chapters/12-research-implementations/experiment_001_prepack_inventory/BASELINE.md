# Deterministic baseline

Verified code revision: `adf7f3847e193910652fc054a43450bdd732c685`.

## Observed local results (2026-12-05)

Python 3.12.7, pytest 7.4.4, macOS, Gurobi academic license.

| Instance | Objective |
|---|---:|
| hand_calculated_1sku.json | 12.0 |
| synthetic_2sku_3pack_3period.json | 169.5 |

All 19 listed regression tests passed in user-provided logs. The hand-calculated CLI run returned Gurobi status 2 (optimal), objective 12.0 and independent validation True. Independent validation checks feasibility and cost consistency, not global optimality. Synthetic CLI execution was not separately evidenced.

## Reproduce

From the experiment directory:

```bash
python -m pytest tests/ -v -s
python run_deterministic.py --input data/instances/hand_calculated_1sku.json --output results/hand_calculated_result.json
```

Use the solver defaults at the pinned revision; record explicit overrides in subsequent experiments. The baseline assumes deterministic input demand and the inventory, pack composition, lead time, MOQ, capacity and fulfillment rules encoded at that revision. Preserve this reference when developing distributionally robust extensions; compare on common instances and clearly distinguish in-sample objectives from out-of-sample performance.
