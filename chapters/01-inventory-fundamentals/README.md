# Chapter 1 — Inventory Fundamentals

> Imagine you own a tiny chocolate shop. Can you keep every customer happy without filling your entire shop with chocolate?

[← Back to curriculum](../../README.md)

No optimization or programming experience is required. We will start with a story, ask questions, and gradually turn everyday decisions into mathematics.

## 1.1 Meet Alex, the shopkeeper

Alex opens a chocolate shop on Monday with 10 chocolate bars. Each customer wants one bar.

🍫 🍫 🍫 🍫 🍫 🍫 🍫 🍫 🍫 🍫

Seven customers arrive. Alex sells seven bars and has three left.

**Think before reading:** What happens if five more customers arrive before the next delivery?

<details>
<summary>Reveal the answer</summary>

Alex can serve three customers. Two customers leave without chocolate, and the shop has zero bars left. This is a stockout. If the customers leave permanently, the two unfulfilled units are lost sales.

</details>

Why not buy 1,000 bars instead? They cost money, occupy space, and might expire before being sold. Buying too little and buying too much both have consequences.

**Inventory is stock held to meet future demand or support operations.** It helps bridge the gap between when supplies arrive and when customers need them.

### Different kinds of inventory

A chocolate manufacturer keeps ingredients (raw materials), unfinished chocolates (work in process), packaged bars (finished goods), and spare machine parts (maintenance inventory).

Inventory can also be classified by its purpose:

| Type | Imagine this |
|---|---|
| Cycle stock | Alex buys 20 bars at a time instead of one every hour. |
| Safety stock | Alex keeps extra bars because tomorrow's demand is uncertain. |
| Pipeline stock | Bars are travelling from the supplier to the shop. |

## 1.2 Learn the language of inventory

Alex now sells milk chocolate and dark chocolate.

| Term | Plain English | Example |
|---|---|---|
| SKU | Identifier for a distinct item | Milk chocolate 50 g |
| Lead time | Time between ordering and receiving | Two days |
| MOQ | Minimum quantity required under a supplier contract | At least 20 bars per order |
| On-hand stock | Goods physically held | 10 bars on the shelf |
| On-order stock | Orders placed but not received | 20 bars coming tomorrow |
| Backorders | Unfulfilled demand carried forward | 4 bars promised to waiting customers |

### Inventory position: what do we really have?

Suppose Alex has 100 bars on hand, 40 on order and 15 promised to waiting customers.

$$
IP = I + O - B
$$

Here, $I$ is on-hand inventory, $O$ is on-order inventory, and $B$ is backorders.

**Your turn:** Calculate the inventory position.

<details>
<summary>Reveal the calculation</summary>

100 + 40 - 15 = **125 units**. Notice that only 100 units are physically on hand. Inventory position is a planning measure, not a physical count.

</details>

## 1.3 Follow a chocolate bar through the system

```mermaid
flowchart TD
    A[Beginning inventory] --> B[Receive supplier deliveries]
    B --> C[Observe customer demand]
    C --> D[Fulfill as much demand as possible]
    D --> E[Ending inventory]
    D --> F[Lost sales if demand exceeds stock]
    E --> G[Next period]
```

For this example, assume one SKU, one location, receipts before demand, and customers who leave if stock is unavailable.

Let's introduce mathematical notation.

| Symbol | Meaning |
|---|---|
| $I_t$ | Beginning stock |
| $R_t$ | Receipts |
| $D_t$ | Customer demand |
| $F_t$ | Fulfilled demand |
| $L_t$ | Lost sales |

Available stock is $I_t+R_t$. Alex cannot sell more than customers want or more than the shop has.

$$
F_t=\min(D_t,I_t+R_t)
$$

$$
L_t=D_t-F_t
$$

$$
I_{t+1}=I_t+R_t-F_t
$$

These three equations are the foundation of our simple inventory simulator. All quantities are nonnegative. An order placed today is not a receipt today unless its lead time is zero. If customers wait instead of leaving, we need a separate backlog state.

### A three-day challenge

Try filling in the final three columns yourself.

| Day | Beginning stock | Receipts | Demand |
|---|---:|---:|---:|
| 1 | 100 | 0 | 35 |
| 2 | 65 | 20 | 90 |
| 3 | 0 | 50 | 25 |

<details>
<summary>Reveal the inventory ledger</summary>

| Day | Beginning stock | Receipts | Demand | Fulfilled | Lost sales | Ending stock |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 35 | 35 | 0 | 65 |
| 2 | 65 | 20 | 90 | 85 | 5 | 0 |
| 3 | 0 | 50 | 25 | 25 | 0 | 25 |

Check conservation: initial stock + total receipts = total fulfilled + final stock. Here, 100 + 70 = 145 + 25.

</details>

## 1.4 Inventory is not free

Imagine Alex has to decide how many bars to order. Four costs matter in our simplified model:

| Cost | Why Alex pays it |
|---|---|
| Purchasing | Paying the supplier for every bar ordered |
| Ordering | Paying a fixed delivery or administration fee per order |
| Holding | Paying for space, capital and storage while bars remain unsold |
| Shortage | Losing economic value when demand cannot be fulfilled |

Transport, spoilage and disposal can also matter in real applications.

Suppose purchasing costs ₹10 per bar, ordering costs ₹30 per order, holding costs ₹2 per leftover bar per period, and lost sales carry a ₹5 penalty per unit.

For order quantity $Q$, purchase price $c$, fixed ordering cost $K$, holding rate $h$, and lost-sales penalty $p$:

$$
C_t=cQ_t+K\mathbf{1}_{\{Q_t>0\}}+hI_{t+1}+pL_t
$$

The indicator equals one when an order is placed and zero otherwise. We charge purchasing cost at order placement in this example.

**Try it:** Alex orders 20 bars, ends the period with 5 bars and loses 2 sales. What is the period cost?

<details>
<summary>Reveal the calculation</summary>

Purchase: ₹200; ordering: ₹30; holding: ₹10; shortage: ₹10.

Total: **₹250**. This is a cost calculation, not an optimized decision.

</details>

## 1.5 Is Alex doing a good job?

Imagine two shops. Shop A serves nearly everyone but holds huge stocks. Shop B keeps almost no stock but disappoints customers. Which is better? We need both cost and service measures to decide.

| Metric | Meaning |
|---|---|
| Unit fill rate | Total fulfilled units / total demanded units |
| Cycle service level | Probability of no stockout during a replenishment cycle |
| Inventory turnover | Annual cost of goods sold / average inventory value |
| Days inventory outstanding | 365 / annual inventory turnover |
| Stockout-period rate | Fraction of periods with positive unmet demand |

Fill rate is undefined if total demand is zero. Turnover and days inventory outstanding also require meaningful nonzero denominators.

From the three-day ledger, Alex fulfilled 145 of 150 demanded bars.

$$
\text{Fill rate}=\frac{145}{150}=96.67\%
$$

One of three periods had unmet demand, so the stockout-period rate is 1/3. This is not a cycle service level calculation.

**Think:** Can a shop have a high fill rate but experience stockouts in many periods?

<details>
<summary>Reveal the insight</summary>

Yes. Imagine losing just one unit on each of ten days when demand is 100 units per day. Fill rate is 99%, but every day experiences a stockout. Different service measures capture different aspects of performance.

</details>

## 1.6 From a shopkeeper to an optimization scientist

Alex's questions are the questions we will solve throughout this repository:

- How much should I order?
- When should I order?
- How much uncertainty should I prepare for?
- Can I reduce cost while maintaining customer service?

An optimization model makes these questions precise. We choose decisions, define an objective, and impose constraints such as inventory conservation, capacity, lead times and service requirements. Demand can be deterministic or uncertain; quantities can be continuous or discrete.

A model minimizing cost alone may recommend a different policy from one requiring a minimum service level. Choosing the objective is a business decision, not merely an algorithm choice.

## 1.7 Your first inventory experiment

Before looking at the output, predict what happens.

```python
inventory = 10
for demand in [3, 5, 6]:
    fulfilled = min(inventory, demand)
    lost = demand - fulfilled
    inventory -= fulfilled
    print(fulfilled, lost, inventory)
```

<details>
<summary>Expected output and explanation</summary>

```text
3 0 7
5 0 2
2 4 0
```

The shop cannot sell more than it has. There are no replenishments in this example. Try changing initial stock to 15 and observe the difference.

</details>

## 1.8 Check your understanding

1. On-hand stock is 80, on-order stock is 120, and backorders are 30. Find inventory position.
2. Starting with 50 units, receive 10 and observe demand of 75. Find fulfilled demand, lost sales and ending stock.
3. Calculate fill rate for Question 2.
4. Why might recorded sales underestimate actual demand?
5. Explain the difference between a 95% fill rate and a 95% cycle service level.

<details>
<summary>Reveal answers</summary>

1. 170 units.
2. 60 fulfilled, 15 lost, zero ending stock.
3. 80%.
4. Customers who cannot buy during stockouts may not appear in sales records.
5. Fill rate measures the fraction of demanded units fulfilled; cycle service level measures the probability of a stockout-free replenishment cycle.

</details>

## Further reading

- Silver, Pyke and Thomas, *Inventory and Production Management in Supply Chains*, 4th edition.
- Zipkin, *Foundations of Inventory Management*.

## What's next?

Chapter 2 will ask: if demand is steady, what order quantity best balances ordering and holding costs? This leads to the Economic Order Quantity (EOQ) model.

**Status:** Introductory lesson with illustrative examples, a flowchart, reveal-answer exercises and a short Python snippet. Standalone Python modules, automated tests and extended experiments are planned. The code snippet has not been independently executed as part of this update.
