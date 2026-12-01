# Chapter 5 — Inventory Simulation

[← Curriculum](../../README.md) | [Previous chapter](../04-stochastic-inventory/README.md)

> Alex wants to try a new replenishment policy. But experimenting in the real shop could cost money and upset customers. What if we could build a virtual chocolate shop first?

## 5.1 What is simulation?

A simulation is a computational representation of a system that evolves over time. It lets us ask what would happen under a specified policy and a given sequence of events. Unlike an optimization algorithm, a simulator does not automatically find the best policy: it evaluates decisions.

Imagine playing the same 90 days twice, with identical customer demand but different replenishment rules. Which shop performs better?

## 5.2 Build the virtual shop

Our first simulator has one SKU, one warehouse, integer demand and stock, and a fixed positive integer supplier lead time. It supports either lost sales or backorders. There is no storage or supplier capacity limit yet.

Every day follows the same event sequence:

~~~mermaid
flowchart TD
    A[Receive scheduled orders] --> B[Serve existing backlog]
    B --> C[Observe and serve today's demand]
    C --> D[Update stock and unmet demand]
    D --> E[Compute inventory position]
    E --> F[Apply replenishment policy]
    F --> G[Schedule future arrivals and record cost]
    G --> A
~~~

An order placed after demand on day t arrives before demand on day t+L. This timing is important: for daily post-demand reviews, the protection window contains L future demand periods, not L+1. We will not silently mix conventions across models.

## 5.3 State transitions

Let I be beginning stock, R receipts, B beginning backlog and D new demand. Available inventory is

~~~math
A_t=I_t+R_t
~~~

For a backorder system, serve old backlog first:

~~~math
U_t=\min(A_t,B_t)
~~~

~~~math
F_t=\min(A_t-U_t,D_t)
~~~

~~~math
I_{t+1}=A_t-U_t-F_t
~~~

~~~math
B_{t+1}=B_t-U_t+D_t-F_t
~~~

For lost sales, B and U are zero, and lost demand is D minus F. Unserved demand does not carry forward.

**Think:** Alex has 8 bars on the shelf, 2 arriving today and 12 demanded. How many are sold? What changes if customers are willing to wait?

<details>
<summary>Reveal the answer</summary>

10 are served immediately; ending stock is zero. The remaining two are lost sales or new backorders depending on the modeled system.

</details>

## 5.4 A four-day experiment by hand

Start with 10 bars, base-stock target 10, two-day lead time, and lost sales. Demand is [5, 8, 4, 6].

| Day | Receipts | Demand | Served | Lost | Ending stock | Order | Pipeline after order |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 5 | 5 | 0 | 5 | 5 | 5 |
| 1 | 0 | 8 | 5 | 3 | 0 | 5 | 10 |
| 2 | 5 | 4 | 4 | 0 | 1 | 4 | 9 |
| 3 | 5 | 6 | 6 | 0 | 0 | 6 | 10 |

Notice that an order is not the same as a receipt. On day 1 there is stock in transit but nothing left on the shelf.

![Four-day inventory simulation ledger](images/daily-ledger.svg)

*Figure 5.1 — Receipts, demand, immediate fulfillment and ending stock for the worked example.*

## 5.5 Turn the policies into code

The simulator implements three daily-review policies:

| Policy | Decision |
|---|---|
| Base stock | max(0, S − IP) |
| (s,S) | Order S − IP if IP is at or below s |
| Batch threshold | Order sufficient multiples of Q to raise IP above R when IP is at or below R |

The third is a **daily-review approximation** to continuous-review (Q,R), not an exact continuous-time implementation. A large demand jump may trigger multiple batches; the simulator charges one fixed fee for the combined daily order.

The policy receives inventory position (on-hand plus outstanding orders minus backlog) after today's demand. It has no access to tomorrow's demand.

## 5.6 Measure performance

For a lost-sales system, period cost is

~~~math
C_t=cQ_t+K\mathbf{1}_{Q_t>0}+hI_{t+1}+pL_t
~~~

Purchase cost is charged at order placement; holding cost is charged on end-of-day stock. In backorder mode, the shortage term is instead a daily penalty on ending backlog.

Unit fill rate is immediate fulfillment divided by total new demand:

~~~math
\mathrm{FR}=\frac{\sum_t F_t}{\sum_t D_t}
~~~

If total demand is zero, fill rate is undefined. Fulfillment of old backlog is excluded from immediate fill rate.

For finite horizons we treat initial stock as sunk, charge all placed orders, and report ending stock, backlog and pipeline explicitly. No terminal salvage credit is applied. Policies with different terminal states may require a more appropriate terminal valuation or longer evaluation horizon.

## 5.7 Monte Carlo: repeat the experiment

One demand realization is not enough to establish a policy's superiority. Generate many independent demand paths and evaluate each candidate policy on the same paths (common random numbers). This makes paired comparisons possible.

For replication j, define the cost difference between candidate A and baseline B:

~~~math
\Delta_j=C_{A,j}-C_{B,j}
~~~

~~~math
\bar{\Delta}=\frac{1}{n}\sum_{j=1}^{n}\Delta_j
~~~

~~~math
SE=\frac{s_{\Delta}}{\sqrt{n}}
~~~

The standard error estimates uncertainty in the mean paired difference across independent replications. A negative mean difference favors A on cost, but compare service and terminal inventory too. The example reports mean replicate fill rates; a pooled unit fill rate is a different aggregation.

## 5.8 Run your own shop

Both Python files use only the standard library (Python 3.10+).

~~~bash
cd chapters/05-inventory-simulation
python simulator.py
python -m unittest -v
~~~

- [simulator.py](simulator.py): inventory states, replenishment policies, demand sampling, and a 30-replication comparison.
- [test_simulator.py](test_simulator.py): checks lead times, lost sales, backlog, conservation, zero-demand metrics and reproducibility.

Change initial inventory, lead time, costs and policy parameters. Predict the outcome before running the experiment.

The demand model uses the illustrative distribution introduced in Chapter 3. It does not represent a real company's data.

## 5.9 Research habits

Check physical stock conservation, pipeline conservation and demand conservation independently. Separate calibration scenarios from evaluation scenarios when tuning policies. Use explicit random seeds, shared demand paths, clear cost conventions and sufficient replications. Do not select a winner based on one attractive trajectory.

Future extensions include random lead times, capacity and MOQ constraints, multiple SKUs, multiple warehouses, warm-up analysis and terminal value approximations.

## 5.10 Exercises

1. With no stock and no pipeline, how does a base-stock target of 20 react after demand?
2. What happens if two policies are evaluated on unrelated demand scenarios?
3. Why can a cheaper policy have worse fill rate?
4. With a daily shortage charge of ₹8 per backordered unit, what is the penalty for a backlog of three units persisting for two days?

<details>
<summary>Reveal answers</summary>

1. It orders 20 under lost sales; under backorders it orders 20 plus the remaining backlog.
2. Comparisons remain possible but demand noise can obscure policy differences; paired evaluation often reduces variance.
3. It may carry less inventory and accept more unmet demand.
4. ₹48.

</details>

## Further reading

- Law, *Simulation Modeling and Analysis*.
- Zipkin, *Foundations of Inventory Management*.

## Next chapter

Demand forecasting: estimate what Alex's customers will need before making replenishment decisions.

**Scope:** Educational simulator for a single SKU and fixed lead time, not a production inventory platform.
