# Chapter 7 — Mathematical Optimization for Inventory Science

[← Curriculum](../../README.md) | [Previous chapter](../06-demand-forecasting/README.md)

> Alex now knows tomorrow's expected demand. But a forecast does not tell Alex when to place orders, how much to buy, or how to respect a limited budget. Can mathematics make these decisions?

## 7.1 From prediction to prescription

Imagine four days of chocolate demand: 4, 6, 2 and 8 bars. Each supplier order costs ₹10, and holding one bar overnight costs ₹1. Assume instantaneous replenishment before demand, no shortages, zero initial and terminal inventory, and no capacity limit. The unit purchase price is constant, so it contributes the same amount to every feasible plan.

Alex could order every day, or buy several days' demand together.

| Strategy | Order quantities | Setup cost | Holding cost | Total |
|---|---|---:|---:|---:|
| Order daily | 4, 6, 2, 8 | ₹40 | ₹0 | ₹40 |
| Order everything on day 1 | 20, 0, 0, 0 | ₹10 | ₹34 | ₹44 |
| Group selected days | 12, 0, 0, 8 | ₹20 | ₹10 | ₹30 |

**Think:** Is there a systematic way to discover the third plan rather than guessing?

<details>
<summary>Reveal the answer</summary>

Yes. Define the allowable decisions, the cost of each decision and the physical constraints. An optimization algorithm can then search for a minimum-cost feasible plan.

</details>

![Optimal four-period lot sizing plan](images/optimal-plan.svg)

*Figure 7.1 — One replenishment covers the first three periods, and another covers the final period.*

## 7.2 The language of optimization

Every optimization model has three central elements:

| Element | Question | Inventory example |
|---|---|---|
| Decision variables | What can Alex control? | Quantity ordered each day |
| Objective | What defines a better plan? | Minimize total relevant cost |
| Constraints | What must be respected? | Demand fulfillment, capacity, stock balance |

Parameters such as forecast demand and holding cost are inputs, not decisions.

A feasible solution satisfies all constraints. An optimal solution is a feasible solution with the best objective value. An infeasible model has no feasible solution under its stated assumptions.

## 7.3 Linear programming (LP)

Suppose orders have no fixed fee. Alex buys quantities q(t) and ends each period with inventory I(t). Demand d(t), purchase cost c(t) and holding rate h(t) are known.

Mathematical formulations are presented as scalable vector equations, with expandable text equivalents for accessibility.

![Minimize   Σ[t=1 to T\] (c(t) × q(t) + h(t) × I(t))  Subject to: I(t) = I(t−1) + q(t) − d(t)     for every t 0 ≤ q(t) ≤ U(t)                for every t I(t) ≥ 0                       for every t I(0) = initial stock](equations/lp-formulation.svg)

<details>
<summary>Accessible equation text</summary>

```text
Minimize   Σ[t=1 to T] (c(t) × q(t) + h(t) × I(t))

Subject to:
I(t) = I(t−1) + q(t) − d(t)     for every t
0 ≤ q(t) ≤ U(t)                for every t
I(t) ≥ 0                       for every t
I(0) = initial stock
```

</details>

U(t) is purchasing capacity. A terminal stock requirement can be included when appropriate.

If quantities are continuous and every expression is linear, this is an LP. A graphical solution is possible for some two-variable examples; larger models use algorithms such as simplex or interior-point methods.

**Think:** What if tomorrow's demand exceeds today's purchasing capacity, but Alex can order early?

<details>
<summary>Reveal the answer</summary>

The model may purchase extra inventory in an earlier period. Holding cost is the price of shifting supply across time. If capacity and initial inventory cannot cover cumulative demand, the hard-demand model can become infeasible.

</details>

## 7.4 Mixed-integer linear programming (MILP)

Now restore the ₹10 fixed fee. Buying one bar and buying 100 bars both trigger this charge.

Introduce a binary variable y(t), equal to one when an order is activated.

![Minimize   Σ[t=1 to T\] (c(t) × q(t) + K(t) × y(t) + h(t) × I(t))  Subject to: I(t) = I(t−1) + q(t) − d(t) 0 ≤ q(t) ≤ M(t) × y(t) I(t) ≥ 0 y(t) ∈ {0, 1}](equations/milp-formulation.svg)

<details>
<summary>Accessible equation text</summary>

```text
Minimize   Σ[t=1 to T] (c(t) × q(t) + K(t) × y(t) + h(t) × I(t))

Subject to:
I(t) = I(t−1) + q(t) − d(t)
0 ≤ q(t) ≤ M(t) × y(t)
I(t) ≥ 0
y(t) ∈ {0, 1}
```

</details>

If y(t) = 0, the linking constraint forces q(t) = 0. If an order is positive, y(t) must be one. A positive fixed fee discourages activating an unused order. This implication alone does not prohibit y(t) = 1 with q(t) = 0.

For our uncapacitated, zero-terminal-stock example, a valid tight upper bound is remaining total demand:

![M(t) = Σ[k=t to T\] d(k)](equations/big-m.svg)

<details>
<summary>Accessible equation text</summary>

```text
M(t) = Σ[k=t to T] d(k)
```

</details>

With capacity, use a tighter valid bound where possible. If terminal stock is permitted or disposal exists, the bound must be reconsidered. Arbitrarily huge big-M values can weaken the relaxation and create numerical difficulties.

A minimum order quantity m(t) can be modeled as q(t) ≥ m(t) × y(t). Integer packs of size b can be represented by q(t) = b × z(t), where z(t) is a nonnegative integer.

## 7.5 How a MILP solver thinks

A solver such as Gurobi can first relax binary restrictions to obtain an LP bound. It explores discrete decisions using branch-and-bound, strengthened by cutting planes, presolve and primal heuristics.

- An incumbent is the best feasible integer solution found.
- A lower bound is a proven bound on the minimum objective.
- The gap indicates how far apart those values remain.

For a nonzero incumbent objective in a minimization model, the commonly used relative gap is:

![Relative gap = |incumbent − bound| / |incumbent|](equations/relative-gap.svg)

<details>
<summary>Accessible equation text</summary>

```text
Relative gap = |incumbent − bound| / |incumbent|
```

</details>

Check solver-specific handling of zero objectives and termination statuses. A time limit does not imply optimality or infeasibility. A feasible incumbent may still exist.

**Production insight:** When decisions must be delivered within an SLA, report runtime, solution status, objective, bound, gap and any fallback policy. A beautiful formulation that misses operational deadlines may not be useful.

## 7.6 Deterministic dynamic lot sizing

The classical uncapacitated Wagner–Whitin problem chooses order periods and quantities for known time-varying demand. Under our simplified assumptions of zero initial and terminal stock, constant nonnegative holding and setup costs, constant purchase cost, no shortage and instantaneous replenishment, an optimal plan exists that orders only when beginning inventory is zero.

An order at period i can cover demand through period j. Its relevant cost for a positive total order is:

![G(i,j) = K + h × Σ[k=i to j\] (k−i) × d(k)](equations/interval-cost.svg)

<details>
<summary>Accessible equation text</summary>

```text
G(i,j) = K + h × Σ[k=i to j] (k−i) × d(k)
```

</details>

A zero-demand interval can be covered without ordering or setup cost.

Why multiply by k−i? A bar purchased on day 1 for day 3 is held overnight twice.

### Dynamic programming recurrence

Let V(j) be the minimum cost of satisfying periods 1 through j with zero ending stock.

![V(0) = 0 V(j) = min[i=1 to j\] { V(i−1) + G(i,j) }](equations/dp-recurrence.svg)

<details>
<summary>Accessible equation text</summary>

```text
V(0) = 0
V(j) = min[i=1 to j] { V(i−1) + G(i,j) }
```

</details>

Store the minimizing i to reconstruct the orders. This recurrence evaluates all possible last replenishment intervals. With precomputed interval costs it can be implemented in O(T²) time; the deliberately simple accompanying Python version recomputes interval sums, so its worst-case time is O(T³).

For the four-day example:

| Prefix ending day | Minimum cost |
|---:|---:|
| 0 | ₹0 |
| 1 | ₹10 |
| 2 | ₹16 |
| 3 | ₹20 |
| 4 | ₹30 |

The optimal last order occurs on day 4. Trace back to the first three days, whose optimal order occurs on day 1.

| Day | Demand | Order | Ending stock | Period cost |
|---:|---:|---:|---:|---:|
| 1 | 4 | 12 | 8 | ₹18 |
| 2 | 6 | 0 | 2 | ₹2 |
| 3 | 2 | 0 | 0 | ₹0 |
| 4 | 8 | 8 | 0 | ₹10 |

The resulting total is ₹30.

## 7.7 LP, MILP or dynamic programming?

| Method | Strength | Limitation |
|---|---|---|
| LP | Continuous linear decisions, efficient large-scale solving | Cannot directly enforce fixed-charge binary decisions |
| MILP | Fixed costs, pack sizes, capacities and logical rules | Runtime and formulation quality matter |
| Dynamic programming | Exploits special sequential structure | State space or transitions can grow rapidly with added constraints |

The classical uncapacitated lot-sizing DP does not automatically solve capacitated, multi-SKU or stochastic problems. Choose the algorithm based on the structure, not just familiarity.

## 7.8 When demand cannot be fully served

Hard demand fulfillment may be impossible. In a lost-sales formulation, introduce nonnegative lost demand L(t), with L(t) ≤ d(t).

![I(t) = I(t−1) + q(t) − d(t) + L(t) Additional objective term = Σ[t\] p(t) × L(t)](equations/lost-sales.svg)

<details>
<summary>Accessible equation text</summary>

```text
I(t) = I(t−1) + q(t) − d(t) + L(t)
Additional objective term = Σ[t] p(t) × L(t)
```

</details>

With appropriate positive costs, this permits economic trade-offs. If simultaneous withholding and shortages are physically forbidden, enforce the intended fulfillment logic explicitly or verify that the objective makes such solutions dominated under the given assumptions.

A unit fill-rate target beta can also be expressed for a known demand horizon:

![Σ[t\] L(t) ≤ (1−beta) × Σ[t\] d(t)](equations/fill-rate.svg)

<details>
<summary>Accessible equation text</summary>

```text
Σ[t] L(t) ≤ (1−beta) × Σ[t] d(t)
```

</details>

A target can itself create infeasibility. Backorders require a separate state and cannot be treated as identical to lost sales.

## 7.9 Rolling-horizon optimization

Alex cannot know the next year perfectly. Instead, solve a shorter planning problem today, execute only the immediate decision, observe actual demand, update stock and pipeline, refresh forecasts and solve again tomorrow.

~~~mermaid
flowchart TD
    A[Current stock and outstanding orders] --> B[Forecast planning horizon]
    B --> C[Build and solve optimization model]
    C --> D[Execute first replenishment decision]
    D --> E[Observe actual demand and receipts]
    E --> A
~~~

For positive lead time, a previously placed order is a scheduled receipt, not a new decision. At the horizon boundary, account for terminal inventory, outstanding orders and backlog. Without suitable terminal treatment, the optimizer may postpone purchases or shortages artificially.

A deterministic rolling MILP uses point forecasts; it does not become a stochastic program merely because it is re-solved each day. Chapter 9 introduces explicit uncertainty models.

## 7.10 Run the exact lot-sizing example

The included dynamic programming implementation uses Python's standard library. The optional Gurobi MILP function independently models the same assumptions.

~~~bash
cd chapters/07-mathematical-optimization
python lot_sizing.py
python -m unittest -v
~~~

- [lot_sizing.py](lot_sizing.py): exact dynamic programming, inventory ledger, optional Gurobi formulation.
- [test_lot_sizing.py](test_lot_sizing.py): five tests, including an exhaustive enumeration comparison on a small integer instance.

The Gurobi function requires gurobipy and an appropriate license. It is not invoked by the default demo or test suite. For example, after installing a compatible version and configuring licensing, call gurobi_lot_sizing([4,6,2,8],10,1) from Python and compare its objective with the DP result.

## 7.11 Exercises

1. Why does a fixed order cost require a binary variable in the MILP above?
2. What happens to the LP if cumulative capacity and initial inventory are insufficient to satisfy demand?
3. For demand [3,4], setup cost 10 and holding cost 1, compare one order on day 1 against ordering daily.
4. Why is a tight big-M useful?
5. If a solver reaches its time limit with an incumbent, what should Alex report?

<details>
<summary>Reveal answers</summary>

1. It represents a discrete activation decision and links positive orders to a fixed charge.
2. It is infeasible under hard fulfillment requirements.
3. One order: 10 + 4 = 14. Daily orders: 20. The first is cheaper.
4. It can strengthen the LP relaxation and improve numerical behavior.
5. The termination status, feasible incumbent, best bound, relative gap and runtime, plus any operational validation needed before executing.

</details>

## Further reading

- Wagner and Whitin (1958), *Dynamic Version of the Economic Lot Size Model*.
- Wolsey, *Integer Programming*.
- Zipkin, *Foundations of Inventory Management*.

## Next chapter

Multi-echelon inventory: what happens when Alex supplies multiple stores through a central warehouse?

**Scope:** Introductory optimization chapter, exact uncapacitated lot-sizing code and test suite. Full rolling-horizon implementation and stochastic extensions are planned.
