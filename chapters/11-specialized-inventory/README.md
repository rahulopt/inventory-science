# Chapter 11 — Specialized Inventory Systems

[← Curriculum](../../README.md) | [Previous chapter](../10-machine-learning/README.md)

> Alex's chocolate business now sells fresh desserts, maintains packaging machines and distributes gift boxes. Can one inventory policy handle everything?

## 11.1 Why inventory systems differ

A chocolate bar can expire, a machine spare may sit unused for months, and a gift pack may contain several different products. Each introduces a different operational constraint. The principles of conservation, uncertainty and cost still apply, but the state and decision variables must change.

## 11.2 Perishable inventory: the clock is ticking

Alex has four desserts expiring today, five expiring tomorrow, and three fresh desserts with three days of remaining life. Six customers arrive.

![Age-based inventory and FEFO](images/fefo.svg)

**Think:** Which desserts should Alex sell first?

<details>
<summary>Reveal the answer</summary>

Sell the four oldest and two from the next bucket. Six units remain, none expire today, and the remaining units age by one day.

</details>

A single stock count is no longer sufficient. Let I(a,t) be beginning stock with a days of remaining life; R(a,t) receipts and F(a,t) fulfillment from that bucket. Assume receipts precede demand and aging occurs at day end.

```text
0 ≤ F(a,t) ≤ I(a,t) + R(a,t)
Σ[a] F(a,t) ≤ D(t)
W(t) = I(1,t) + R(1,t) − F(1,t)
I(a−1,t+1) = I(a,t) + R(a,t) − F(a,t),  a ≥ 2
```

W is expiry waste; unmet demand is demand minus total fulfillment in a lost-sales system. The next day's freshest bucket starts empty before receipts. Add holding, shortage, disposal and purchasing costs. Age-dependent prices, markdowns and customer freshness requirements can alter the best policy.

## 11.3 FIFO, LIFO and FEFO

| Rule | Which units leave first? | Typical context |
|---|---|---|
| FIFO | Earliest received | Stock rotation |
| LIFO | Latest received | Certain physical storage arrangements |
| FEFO | Earliest expiration | Food and pharmaceuticals |

FIFO and FEFO coincide when expiry dates follow receipt order. They can differ if suppliers deliver products with different remaining lives. Physical picking rules are distinct from financial inventory valuation methods.

## 11.4 Spare parts: demand is rare, consequences are large

Alex's packaging machine needs a replacement motor only occasionally. A shortage can stop production. Average daily demand may be small even when the cost of unavailability is high.

Distinguish criticality, installed base, failure rates, repairability and replenishment lead time. ABC classification describes monetary importance; criticality is a separate dimension.

If failures follow a Poisson process with rate lambda per day, and lead time L is fixed, lead-time demand follows a Poisson distribution with mean lambda times L. A coverage-based stock target is the smallest integer whose cumulative probability reaches the required target.

This assumes independent Poisson increments and does not automatically yield the unit fill rate or equipment availability.

## 11.5 Repairable inventory

Instead of discarding every failed motor, Alex sends some motors for repair. Inventory now circulates between working stock, equipment, failed units and repair pipelines.

~~~mermaid
flowchart LR
    A[Serviceable spare] --> B[Installed equipment]
    B --> C[Failed unit]
    C --> D[Repair queue]
    D --> A
    C --> E[Condemned or scrapped]
    F[New procurement] --> A
~~~

Repair turnaround time, limited repair capacity and condemnation probability matter. In a simplified fleet with N interchangeable installed positions and expected backorders EBO representing unavailable positions, expected availability can be expressed as 1 − EBO/N. This interpretation requires a one-for-one correspondence between backorders and unavailable positions. METRIC-type models study multi-echelon repairable spare allocation under specific assumptions.

## 11.6 Product substitution

A customer wants dark chocolate, but accepts milk chocolate if dark is unavailable. The demand SKU and fulfillment SKU can differ.

Define x(i,j) as the units of demand for product i fulfilled using product j, with one-for-one substitution and a given compatibility matrix.

```text
Σ[j] x(i,j) + lost(i) = demand(i)     for every i
Σ[i] x(i,j) ≤ available(j)            for every j
x(i,j) = 0 when substitution is forbidden
```

All variables are nonnegative. Include substitution penalties or revenue differences and any customer acceptance constraints. Do not assume every customer is willing to substitute.

## 11.7 Prepack-based inventory optimization

Alex receives mixed chocolate gift packs. A supplier offers two pack patterns:

| Pattern | Dark | Milk |
|---|---:|---:|
| A | 2 | 1 |
| B | 1 | 2 |

Demand is five dark and four milk bars. At most four packs can be purchased.

**Think:** Can Alex meet both demands exactly?

<details>
<summary>Reveal the answer</summary>

Two A packs and one B pack provide five dark and four milk bars. Three packs satisfy demand exactly.

</details>

![Prepack composition](images/prepacks.svg)

Let z(k) be the integer number of packs of pattern k, a(i,k) the units of SKU i in pattern k, and u(i), v(i) the unmet and excess quantities.

```text
Minimize Σ[k] c(k) z(k) + Σ[i] (p(i) u(i) + h(i) v(i))

Σ[k] a(i,k) z(k) + u(i) − v(i) = d(i),  for every i
Σ[k] z(k) ≤ B
z(k) ∈ {0,1,2,...}; u(i), v(i) ≥ 0
```

With nonnegative penalties and an appropriate fulfillment interpretation this is an integer linear model. Positive penalties discourage simultaneous shortage and excess for a SKU. Pattern design, multiple warehouses, uncertain demand and fulfillment decisions introduce additional complexity.

This is an independently constructed teaching example, not a reproduction of any research paper.

## 11.8 Inventory Routing Problem (IRP)

Alex owns several stores and delivers chocolate using a truck. Delivering too frequently increases transport costs; delivering too much increases inventory holding and potential expiry.

An IRP jointly determines delivery quantities, visit schedules and vehicle routes. The formulation combines inventory balance, storage capacities, vehicle capacities, route connectivity and delivery timing. Vehicle-routing subtour elimination is necessary in formulations where degree constraints alone permit disconnected cycles.

A sequential approach that first plans inventory and then routes trucks may be a useful baseline, but can miss better joint plans. Exact MILP, decomposition and heuristics are possible depending on the instance.

## 11.9 Vendor-managed inventory (VMI)

Instead of each store placing orders, a supplier monitors stock and makes replenishment decisions within agreed limits. VMI is a coordination arrangement, not a single mathematical algorithm.

Define who owns stock, who pays holding costs, how service is measured, what data is shared and how stockout disputes are handled. Information quality and incentives influence the benefits.

## 11.10 Run the Python examples

The examples use the Python standard library.

~~~bash
cd chapters/11-specialized-inventory
python specialized.py
python -m unittest -v
~~~

- [specialized.py](specialized.py): FEFO inventory aging and exact enumeration of a small prepack problem.
- [test_specialized.py](test_specialized.py): tests for expiry, conservation and pack selection.

Try increasing demand, changing shelf life and introducing a positive pack cost. Explain how waste, shortage and purchasing costs interact.

## 11.11 Exercises

1. When can FIFO and FEFO differ?
2. Why is average demand insufficient for critical spare parts?
3. What prevents a product from serving incompatible demand in a substitution model?
4. Why must pack counts be integers?
5. Why might separately optimizing inventory and transport produce a poor joint solution?

<details>
<summary>Reveal answers</summary>

1. When receipt order differs from expiry order.
2. Failure consequences, variability, lead time and availability targets also matter.
3. Compatibility constraints force forbidden allocations to zero.
4. Packs cannot be purchased fractionally in the stated system.
5. Delivery frequency affects both holding and routing costs.

</details>

## Further reading

- Nahmias, *Perishable Inventory Systems*.
- Sherbrooke, *Optimal Inventory Modeling of Systems: Multi-Echelon Techniques*.
- Axsäter, *Inventory Control*.

**Scope:** Introductory specialized systems chapter. FEFO and a small deterministic prepack example are implemented; repairable inventory, substitution, VMI and routing are theoretical introductions. Research reproduction is reserved for Chapter 12.
