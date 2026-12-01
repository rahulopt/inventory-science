# Inventory Science: From Fundamentals to Research

An open-source learning and research repository connecting inventory theory, mathematics, Python, optimization, and reproducible experiments.

## Curriculum

| Chapter | Topic | Coverage | Status |
|---|---|---|---|
| [01](chapters/01-inventory-fundamentals/README.md) | Inventory fundamentals | Stock types, flows, costs, KPIs | Started |
| [02](chapters/02-classical-inventory-models/README.md) | Classical models | EOQ, EPQ, discounts, reorder point, safety stock, review policies | Started |
| [03](chapters/03-probability-and-statistics/README.md) | Probability and statistics | Distributions, estimation, uncertainty, risk pooling, lead-time demand | Started |
| [04](chapters/04-stochastic-inventory/README.md) | Stochastic inventory | Newsvendor, base stock, (s,S), (Q,R), lost sales and stochastic lead times | Started |
| [05](chapters/05-inventory-simulation/README.md) | Simulation | Daily simulator, Monte Carlo, policy evaluation, automated test suite | Started |
| [06](chapters/06-demand-forecasting/README.md) | Demand forecasting | Baselines, intermittent demand, censoring, leakage, rolling-origin evaluation | Started |
| [07](chapters/07-mathematical-optimization/README.md) | Mathematical optimization | LP, MILP, dynamic programming, Wagner–Whitin, rolling horizon | Started |
| [08](chapters/08-multi-echelon-inventory/README.md) | Multi-echelon inventory | Echelon stock, risk pooling, allocation, transshipment, network model | Started |
| [09](chapters/09-optimization-under-uncertainty/README.md) | Optimization under uncertainty | Stochastic, robust, DRO, recourse, VSS and EVPI | Started |
| [10](chapters/10-machine-learning/README.md) | Machine learning | Predict-then-optimize, contextual newsvendor, decision-focused learning, RL | Started |
| [11](chapters/11-specialized-inventory/README.md) | Specialized systems | Perishables, spare parts, repairables, substitution, prepacks, inventory routing, VMI | Started |
| 12 | Research implementations | Independent reproduction, benchmarks and extensions | Planned |

## Learning format

Each chapter will include definitions, assumptions, mathematical derivations, numerical examples, Python implementations where useful, tests, exercises and references.

## Research roadmap

The first planned reproduction is Jiu, Li and Luo (2026), *Robust optimization of prepack-based inventory control and demand fulfillment for two-echelon e-commerce distribution networks*, European Journal of Operational Research. [DOI](https://doi.org/10.1016/j.ejor.2026.08.020).

Implementations will be independently written and clearly distinguished from original authors' results. Experimental claims require documented inputs, solver settings, random seeds and validation. No publisher PDFs or restricted datasets will be redistributed without permission.

## Project status

Early development. Planned chapters and research experiments are not yet implemented.
