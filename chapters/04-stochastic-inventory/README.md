# Chapter 4 — Stochastic Inventory Models

[← Curriculum](../../README.md) | [Previous chapter](../03-probability-and-statistics/README.md)

> Alex knows tomorrow's demand is uncertain. The question is no longer just how much chocolate customers will buy, but how much chocolate Alex should have ready before they arrive.

## 4.1 A decision before the surprise

Imagine Alex sells fresh chocolate gift boxes at a one-day festival. Unsold boxes cannot be carried to another day. Before the festival starts, Alex must select a stock quantity Q.

| Tomorrow's demand | 6 | 8 | 10 | 12 | 14 |
|---|---:|---:|---:|---:|---:|
| Probability | 0.1 | 0.2 | 0.4 | 0.2 | 0.1 |

Should Alex stock the average demand of 10 boxes? Not necessarily. The answer depends on the consequences of ordering too much or too little.

## 4.2 The Newsvendor model

For every leftover box, Alex loses ₹2. For every unmet unit of demand, Alex loses ₹8 in opportunity cost. These are the overage cost Co and underage cost Cu.

For stock Q and realized demand D, define the positive part as max(x,0).

~~~math
C(Q,D)=C_o\max(Q-D,0)+C_u\max(D-Q,0)
~~~

The decision minimizes expected cost before observing demand.

~~~math
\min_{Q\geq 0}\mathbb{E}[C(Q,D)]
~~~

Assumptions: one selling period, known demand distribution, no replenishment during selling, no interaction between products, and linear overage and underage costs.

### Discovering the critical fractile

Imagine adding one more box. It helps if demand exceeds the original quantity, and hurts if demand is already covered.

For continuous demand with CDF F and finite expected demand, differentiation gives

~~~math
\frac{d\mathbb{E}[C(Q,D)]}{dQ}=(C_o+C_u)F(Q)-C_u
~~~

For positive overage and underage costs, an optimal stock quantity is a demand quantile:

~~~math
Q^*=\inf\left\{q:F(q)\geq\frac{C_u}{C_o+C_u}\right\}
~~~

For integer-valued demand and stock, the smallest integer reaching the critical fractile is optimal. This follows from the expected marginal cost of adding one unit; equality can yield multiple optimal quantities.

In the standard selling-price model, with purchase cost c, selling price r and salvage value v (r > c > v), Cu = r - c and Co = c - v. Additional shortage or disposal penalties can change these coefficients.

### Alex's answer

The critical fractile is 8/(8+2) = 0.8.

| Q | Probability demand is covered | Expected leftover | Expected unmet demand | Expected cost (₹) |
|---:|---:|---:|---:|---:|
| 6 | 0.1 | 0 | 4 | 32 |
| 8 | 0.3 | 0.2 | 2.2 | 18 |
| 10 | 0.7 | 0.8 | 0.8 | 8 |
| 12 | 0.9 | 2.2 | 0.2 | 6 |
| 14 | 1.0 | 4 | 0 | 8 |

![Expected newsvendor cost against stock quantity](images/newsvendor-cost.svg)

*Figure 4.1 — Expected underage and overage costs determine the best stock quantity.*

**Think:** Why does the optimum exceed average demand?

<details>
<summary>Reveal the answer</summary>

Underage costs four times more than overage, so Alex prefers a buffer. The smallest quantity reaching the 80th percentile is 12. Because demand is discrete, its actual coverage probability is 90%, not exactly 80%.

</details>

The critical fractile is not a universal target fill rate.

### Try Python

~~~python
demand = [6, 8, 10, 12, 14]
probability = [0.1, 0.2, 0.4, 0.2, 0.1]

def expected_cost(q, cu=8, co=2):
    return sum(
        p * (co * max(q-d, 0) + cu * max(d-q, 0))
        for d, p in zip(demand, probability)
    )

q_star = min(range(max(demand)+1), key=expected_cost)
print(q_star, round(expected_cost(q_star), 2))
~~~

Expected output: 12 6.0. Try increasing overage cost, and predict how the chosen stock changes.

## 4.3 Repeated decisions: inventory states

The festival ends after one day, but the chocolate shop operates continuously. Leftovers can be used tomorrow, and orders may take several days to arrive.

Inventory decisions must distinguish:

- On-hand stock: physical units present.
- Pipeline: outstanding orders and their expected arrival times.
- Backlog: outstanding customer demand, if waiting is permitted.
- Inventory position: on-hand plus pipeline minus backlog.

~~~math
IP_t=I_t+O_t-B_t
~~~

Two shops with the same physical stock may need different orders if one already has replenishment on the way.

## 4.4 Lost sales versus backorders

Alex has 8 bars. Ten customers arrive. Two cannot be served immediately.

In a lost-sales system, they leave permanently. Let A be available stock:

~~~math
F_t=\min(A_t,D_t)
~~~

~~~math
L_t=D_t-F_t
~~~

~~~math
I_{t+1}=A_t-F_t
~~~

In a backordering system, assume receipts arrive before service, old backlog is served first, and all unserved demand waits. Let B_t be beginning backlog, and A_t = I_t + R_t.

~~~math
F_t=\min(A_t,B_t+D_t)
~~~

~~~math
B_{t+1}=B_t+D_t-F_t
~~~

~~~math
I_{t+1}=A_t-F_t
~~~

Here F includes fulfillment of old backlog as well as current demand. For an immediate fill-rate metric, track those separately. Backlog holding penalties and lost-sales penalties are different economic assumptions.

**Think:** If five units arrive tomorrow and tomorrow's new demand is zero, what happens?

<details>
<summary>Reveal the answer</summary>

Lost sales: all five units remain in stock. Backorders: two units satisfy yesterday's backlog and three remain.

</details>

## 4.5 Base-stock policy (order-up-to)

Suppose Alex reviews inventory every morning. The desired inventory position is S = 20. If the position is 13, Alex orders 7.

~~~math
Q_t=\max(0,S-IP_t)
~~~

The policy replenishes up to a target rather than ordering a fixed quantity. In a periodic-review system with fixed lead time L, review interval T, and conventional timing, a simple service-based target uses a quantile of demand over the protection interval T+L.

For a single-stage system with iid demand, linear holding and backorder costs, no fixed order cost and suitable timing assumptions, base-stock policies have well-known optimality results. They are not universally optimal for lost sales, capacity limits or fixed ordering charges.

## 4.6 The (s,S) policy

Now suppliers charge a fixed fee whenever Alex places an order. Ordering tiny quantities every morning becomes expensive.

Choose a lower threshold s and an upper target S, with S > s. At a review:

~~~math
Q_t=\begin{cases}
S-IP_t & IP_t\leq s\\
0 & IP_t>s
\end{cases}
~~~

![Inventory position under an s,S rule](images/s-S-policy.svg)

*Figure 4.2 — A review triggers an order up to S when inventory position reaches or falls below s. This is a schematic, not physical on-hand stock.*

For s = 10 and S = 30:

| Inventory position | Order |
|---:|---:|
| 15 | 0 |
| 10 | 20 |
| 8 | 22 |

The thresholds depend on the demand distribution, lead time, costs and review convention. Classical optimality results for this policy require particular assumptions, including the cost structure.

## 4.7 The (Q,R) policy

Instead of choosing a variable order quantity, Alex decides on a fixed batch Q and a reorder threshold R.

Under continuous review, trigger a fixed replenishment batch when inventory position reaches R. If a large demand jump crosses multiple batch thresholds, an explicit multiple-order convention may be needed.

For Q = 20 and R = 10, a position of 10 triggers an order of 20.

A common approximation combines EOQ for batch size with a lead-time demand quantile for R. It is a heuristic in general, not a proof of joint optimality.

| Policy | When to order | How much |
|---|---|---|
| Base stock | Each designated review or replenishment opportunity | Raise position to S |
| (s,S) | At review if position is at or below s | S minus position |
| (Q,R) | Continuous-review threshold crossing | Fixed batch Q |

## 4.8 Stochastic lead times

Yesterday's supplier delivered in two days. Today's supplier might take two, three or five. The pipeline is now uncertain.

If daily demand is iid with mean mu and variance sigma squared, independent of a nonnegative integer lead time L, total demand during L days has

~~~math
\mathbb{E}[D_L]=\mu\mathbb{E}[L]
~~~

~~~math
\mathrm{Var}(D_L)=\sigma^2\mathbb{E}[L]+\mu^2\mathrm{Var}(L)
~~~

Both demand variability and lead-time variability matter. Correlation, order crossover and time-dependent demand can invalidate a simple reorder-point calculation. Simulation or richer optimization models may then be required.

## 4.9 How do we choose policy parameters?

A practical workflow:

1. Fit or estimate demand and lead-time distributions, checking for censored sales.
2. Specify costs, service targets and operational constraints.
3. Generate candidate policies and parameters.
4. Evaluate them on common demand and supply realizations.
5. Validate out of sample and check sensitivity to assumptions.

For a finite evaluation horizon T, one possible lost-sales cost objective is

~~~math
\min_{\theta}\mathbb{E}\left[\sum_{t=1}^{T}(cQ_t+K\mathbf{1}_{Q_t>0}+hI_{t+1}+pL_t)\right]
~~~

Here theta denotes policy parameters and L_t denotes lost demand, not lead time. Initial conditions, outstanding orders at the horizon and terminal inventory value must be handled consistently. A service-level constraint can be added if required.

This is the bridge from textbook formulas to simulation-based optimization.

## 4.10 Check your understanding

1. If underage cost is ₹9 and overage cost is ₹1, what is the critical fractile?
2. Using Alex's demand table, what is the smallest optimal stock at that fractile?
3. If S = 40 and inventory position is 24, what is the base-stock order?
4. For (s,S) = (10,30), what is the order when inventory position is 11? What about 9?
5. Why can stockout probability differ from one minus fill rate?
6. Why can stochastic lead times increase safety stock requirements?

<details>
<summary>Reveal answers</summary>

1. 0.9.
2. 12 units (the CDF reaches 0.9 at 12; other quantities can also be optimal when the marginal cost is zero).
3. 16 units.
4. Zero; 21 units.
5. Stockout probability counts events; fill rate measures fulfilled units.
6. Variation in the time spent waiting for replenishment introduces additional variation in cumulative demand, under the independence assumptions above.

</details>

## Further reading

- Zipkin, *Foundations of Inventory Management*.
- Axsäter, *Inventory Control*.
- Silver, Pyke and Thomas, *Inventory and Production Management in Supply Chains*, 4th edition.

## Next chapter

Inventory Simulation: build a day-by-day inventory engine and compare these policies under identical random demand.

**Status:** Introductory chapter with scientific diagrams, mathematical formulations, examples and a Python snippet. Standalone modules and automated tests are planned.
