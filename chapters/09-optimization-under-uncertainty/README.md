# Chapter 9 — Optimization Under Uncertainty

[← Curriculum](../../README.md) | [Previous chapter](../08-multi-echelon-inventory/README.md)

> Alex expects demand of 10 chocolate boxes tomorrow. But what if demand is 14? And what if the estimated probabilities themselves are wrong?

## 9.1 Three kinds of uncertainty

Suppose demand can be 6, 8, 10, 12 or 14 units, with estimated probabilities 0.1, 0.2, 0.4, 0.2 and 0.1. Every excess unit costs ₹2 and every unmet unit costs ₹8.

We must select stock before observing demand.

| Approach | Question |
|---|---|
| Deterministic | What is best for one assumed demand value? |
| Stochastic | What is best on average under a specified distribution? |
| Robust | What is best against the worst admissible realization? |
| Distributionally robust (DRO) | What is best against the worst admissible probability distribution? |

These objectives answer different questions. None is universally superior.

## 9.2 Stochastic optimization

Suppose Alex trusts the estimated demand probabilities. For stock q and demand d, define loss C(q,d) = 2 max(q−d,0) + 8 max(d−q,0). Minimize probability-weighted loss.

![Stochastic, robust and DRO formulations](equations/objectives.svg)

In the finite-scenario newsvendor example, the stochastic optimum is 12 units, with expected loss ₹6. The expected demand of 10 is not generally the optimal stock.

## 9.3 Two-stage stochastic programming

In a distribution network, Alex may place orders before demand is known, then allocate available stock after observing demand.

- First-stage decisions x: orders or commitments that must be chosen now.
- Second-stage decisions y(s): allocations, emergency replenishment or shortages after scenario s is revealed.
- Recourse: the ability to adapt later decisions to revealed information.

![Two-stage stochastic program](equations/two-stage.svg)

First-stage decisions must be identical across scenarios. This is non-anticipativity. In multistage models, decisions must coincide across scenarios sharing the same information history up to that decision time. A scenario-dependent initial order would give the planner information it does not possess.

A deterministic equivalent includes a recourse block for each scenario and weights recourse costs by scenario probabilities. Feasibility of recourse must be checked. A shortage variable can provide recourse, but only if the physical system allows it.

## 9.4 Robust optimization

Now suppose Alex knows only that demand lies between 6 and 14. Choose stock to minimize maximum loss across that interval.

At q between 6 and 14, the worst overage cost is 2(q−6), and the worst shortage cost is 8(14−q). Balancing these gives a continuous optimum of 12.4 units. For integer stock, compare adjacent feasible integers: 12 has worst-case loss ₹16 and 13 has worst-case loss ₹14. Thus 13 is optimal.

A box uncertainty set allows each uncertain component to move within bounds. A budgeted uncertainty set restricts how many components can simultaneously reach extremes. The uncertainty budget controls the degree of protection; it is not automatically a probability or service level.

Robust constraints require feasibility for all realizations in the specified set. Robust objectives instead protect against worst-case cost. Adjustable robust optimization permits later decisions to adapt to revealed uncertainty, subject to information restrictions.

**Think:** If the uncertainty set is unrealistically large, what happens?

<details>
<summary>Reveal the answer</summary>

The model may become overly conservative or infeasible. Uncertainty sets should reflect plausible variation and be validated against held-out data.

</details>

## 9.5 Distributionally robust optimization

Alex has historical data, but the true probabilities are unknown. Instead of trusting a single probability vector, DRO optimizes over an ambiguity set of probability distributions.

For an illustrative contamination ambiguity set, let P be the nominal distribution and allow the true distribution to be a mixture of P and any distribution R over the five demand values. The contamination weight epsilon lies between zero and one.

![Contamination ambiguity set](equations/contamination.svg)

The worst-case expected loss then equals (1−epsilon) times nominal expected loss plus epsilon times the maximum scenario loss. This identity follows because R can put all its mass on a worst-loss scenario.

At epsilon = 0 the model is stochastic; at epsilon = 1 it becomes worst-case robust over the finite support. At epsilon = 0.25 the optimal integer stock is 12, with ambiguity-averse objective ₹8.50.

Other ambiguity sets include moment-based, Wasserstein-distance and divergence-based sets. Their formulations and tractability depend on the chosen metric, support, loss and constraints. The contamination example is not a general Wasserstein DRO implementation.

## 9.6 Compare the decisions

![Comparison of uncertainty objectives](images/uncertainty-cost.svg)

| Approach | Optimal integer stock | Nominal expected cost | Worst-case cost | Contamination objective (25%) |
|---|---:|---:|---:|---:|
| Stochastic | 12 | ₹6.00 | ₹16.00 | ₹8.50 |
| Robust | 13 | ₹7.00 | ₹14.00 | ₹8.75 |
| DRO | 12 | ₹6.00 | ₹16.00 | ₹8.50 |

All costs are calculated using the same support and nominal probabilities. The optimal objective depends on which criterion is being minimized. A robust plan need not have the lowest average cost.

## 9.7 Value of information

For a minimization problem, distinguish:

- RP: optimal stochastic recourse objective.
- EV: solution obtained by replacing uncertainty with expected inputs.
- EEV: expected cost of executing the EV decision with appropriate recourse.
- WS: expected cost with perfect advance knowledge of each scenario.

![Value of information equations](equations/information.svg)

In Alex's example, the expected-value stock is 10, EEV is ₹8, RP is ₹6 and WS is ₹0 because perfect information allows stocking exactly the realized demand. Thus VSS = ₹2 and EVPI = ₹6.

These nonnegative values assume consistent models and feasible evaluation of the expected-value solution. They measure benefits under the modeled distribution, not guaranteed real-world savings.

## 9.8 Scenario generation and evaluation

Scenarios may come from empirical resampling, forecast residuals, fitted probability distributions or joint predictive models. Preserve dependencies across products, locations and time when they matter.

Separate model fitting, ambiguity-set calibration and held-out evaluation. Compare all policies on common scenarios; measure expected cost, tail cost, service and feasibility. Stress tests complement nominal validation.

Do not choose an ambiguity radius using test-set performance and then report that same test set as independent validation.

## 9.9 Algorithms and scalability

- Extensive-form MILP: combines all finite scenarios directly.
- Benders decomposition: separates first-stage decisions from suitable scenario subproblems; classical cuts rely on continuous convex recourse.
- Column-and-constraint generation: iteratively adds adverse realizations for suitable robust formulations.
- DRO reformulation: duality may produce a tractable equivalent under specific assumptions.

These methods are not interchangeable. Integer recourse, nonconvexity and multistage uncertainty require additional treatment.

## 9.10 Run the benchmark

~~~bash
cd chapters/09-optimization-under-uncertainty
python uncertainty.py
python -m unittest -v
~~~

[uncertainty.py](uncertainty.py) enumerates integer stock quantities and compares nominal, worst-case and contamination objectives. [test_uncertainty.py](test_uncertainty.py) checks ambiguity endpoints, optimality and information values. No external solver is required.

Try varying epsilon between zero and one. When does the preferred stock quantity change?

## 9.11 Exercises

1. Why must first-stage decisions be non-anticipative?
2. What does an ambiguity set contain?
3. Why can robust optimization have higher nominal expected cost?
4. Calculate VSS when EEV = 120 and RP = 100.
5. Explain why evaluating a policy on its own training scenarios can be misleading.

<details>
<summary>Reveal answers</summary>

1. Future uncertainty is not observed at the first decision time.
2. Candidate probability distributions.
3. It optimizes protection against adverse realizations rather than nominal average performance.
4. 20.
5. Model tuning can exploit sampling noise and overstate generalization.

</details>

## Further reading

- Birge and Louveaux, *Introduction to Stochastic Programming*.
- Ben-Tal, El Ghaoui and Nemirovski, *Robust Optimization*.
- Rahimian and Mehrotra, *Distributionally Robust Optimization: A Review*.

## Next chapter

Machine learning for inventory: connecting predictions, decisions and learning from feedback.

**Scope:** Introductory theory and an exact finite-scenario teaching benchmark. General stochastic MILP, robust decomposition and Wasserstein DRO implementations remain future extensions.
