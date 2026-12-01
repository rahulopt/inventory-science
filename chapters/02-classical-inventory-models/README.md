# Chapter 2 — Classical Inventory Models

[← Curriculum](../../README.md) | [Previous chapter](../01-inventory-fundamentals/README.md)

> Alex's chocolate shop is growing. Should Alex order a little every day, or buy a huge batch once a month?

## 2.1 The dilemma

Alex sells 1,000 bars per year. Every supplier order costs ₹50, regardless of its size. Keeping one bar in stock costs ₹2 per year.

Imagine two choices:

| Strategy | Order size | Orders/year | Average stock | Annual ordering + holding cost |
|---|---:|---:|---:|---:|
| Small batches | 10 | 100 | 5 | ₹5,010 |
| Large batches | 500 | 2 | 250 | ₹600 |

Small batches reduce stock but increase ordering expenses. Large batches do the opposite. Is there a better middle ground?

## 2.2 Economic Order Quantity (EOQ)

The classical EOQ model assumes constant known demand, instantaneous replenishment upon arrival, constant order and holding costs, no shortages, and no quantity discounts. Lead time is known; zero lead time is not necessary if orders arrive when needed.

Let:

- $D$: annual demand (units/year)
- $K$: fixed ordering cost (₹/order)
- $h$: annual holding cost (₹/unit/year)
- $Q$: order quantity (units)

### Picture the inventory

![Inventory cycle showing constant depletion and instantaneous replenishment](images/eoq-inventory-cycle.svg)

*Figure 2.1 — Stock decreases linearly between receipts. The dashed midpoint is average inventory, Q/2.*

Inventory falls steadily from Q to zero, then replenishes. Its time average is Q/2. There are D/Q orders per year in the long-run model.

$$
C(Q)=\frac{KD}{Q}+\frac{hQ}{2}
$$

The first term is annual ordering cost; the second is annual holding cost. Constant annual purchase cost is omitted because it does not change the optimal quantity.

![Ordering, holding and total annual cost versus order quantity](images/eoq-cost-curves.svg)

*Figure 2.2 — Ordering cost falls as batch size grows, holding cost rises, and the total relevant cost reaches its minimum at EOQ.*

### Become the optimizer

Differentiate the cost with respect to Q:

$$
C'(Q)=-\frac{KD}{Q^2}+\frac h2
$$

Setting the derivative to zero yields

$$
Q^*=\sqrt{\frac{2KD}{h}}
$$

Since $C''(Q)=2KD/Q^3>0$ for positive Q, this is the unique global minimum on Q > 0 when D, K and h are positive.

For Alex, Q* = sqrt(50,000) ≈ 223.61 bars. The minimum relevant annual cost is approximately ₹447.21.

**Think:** What happens if ordering cost becomes four times larger?

<details>
<summary>Reveal the answer</summary>

EOQ doubles. Order less frequently and in larger batches. If holding cost quadruples instead, EOQ halves.

</details>

For indivisible bars, evaluate both positive neighboring integers rather than blindly rounding. Here 224 is best.

### Try Python

~~~python
from math import sqrt

D, K, h = 1000, 50, 2
q_star = sqrt(2 * D * K / h)

def annual_cost(q):
    return K * D / q + h * q / 2

for q in [10, 100, 223, 224, 500]:
    print(q, round(annual_cost(q), 2))
print("Continuous optimum:", q_star)
~~~

Try changing K or h. What happens to the optimal quantity?

## 2.3 Economic Production Quantity (EPQ)

Now imagine Alex makes chocolate instead of buying it. Production runs at a rate P, while customers consume at rate D. Production and demand rates must use the same time units, and P > D.

Stock builds at rate P-D during production and declines at rate D afterward.

Maximum inventory:

$$
I_{\max}=Q(1-D/P)
$$

Average inventory is half the maximum under the classical EPQ assumptions (constant rates, no shortages, fixed setup cost, no capacity constraints beyond production rate).

$$
C(Q)=\frac{KD}{Q}+\frac{hQ}{2}(1-D/P)
$$

$$
Q^*=\sqrt{\frac{2KD}{h(1-D/P)}}
$$

**Try it:** Use D = 1,000, P = 2,000, K = 50 and h = 2.

<details>
<summary>Reveal the answer</summary>

EPQ ≈ 316.23 units. Maximum stock ≈ 158.11 units. As P grows without bound, EPQ approaches EOQ.

</details>

## 2.4 Quantity discounts

The supplier offers a cheaper unit price if Alex buys at least 300 bars.

| Quantity | Price per bar |
|---|---:|
| 1–299 | ₹10 |
| 300 or more | ₹9 |

Assume an all-units discount and an annual holding rate i = 20% of purchase price. In each tier h = i c, where c is the unit price.

$$
TC(Q)=Dc+\frac{KD}{Q}+\frac{icQ}{2}
$$

Unlike basic EOQ, purchase cost now matters. Compute each tier's EOQ, find its feasible minimum within the tier (including integer boundaries when required), and compare total annual costs.

For the first tier, the best integer candidate is 224 (also check 223). Total cost is about ₹10,447.21. For the second tier, its unconstrained EOQ is about 235.70, below the threshold; the feasible optimum is 300. Total cost is about ₹9,436.67.

**Think:** Does a lower unit price always justify larger orders?

<details>
<summary>Reveal the answer</summary>

No. Higher holding costs, expiry risk, limited storage and the size of the discount may outweigh purchasing savings. Incremental discounts require a different purchase-cost function.

</details>

## 2.5 Reorder point: when should Alex order?

EOQ answers how much. The reorder point answers when.

Suppose demand is 10 bars per day and delivery takes three days. With constant demand and known lead time, reorder when inventory position reaches

$$
ROP=dL=10\times3=30
$$

If Alex waits until the shelves are empty, demand during the next three days cannot be fulfilled from stock.

For a continuous-review (Q,R) policy, trigger replenishment using inventory position, not merely on-hand inventory. With random demand, a simple extension is

$$
ROP=\mathbb E[D_L]+SS
$$

where D_L is lead-time demand and SS is safety stock.

## 2.6 Safety stock: prepare for surprises

Suppose demand is independent across days with mean 10 and standard deviation 4. Lead time is fixed at 3 days.

Mean lead-time demand = 30; standard deviation = 4 sqrt(3) ≈ 6.93.

Under a normal approximation and a target probability of no stockout over lead time of 95%, use z ≈ 1.645:

$$
SS=z\sigma_d\sqrt{L}
$$

The reorder point is approximately 41.40, or 42 units when rounding up to an integer. This normal-approximation rule is not a general fill-rate formula. Correlated demand or random lead times need different treatment.

## 2.7 Continuous vs periodic review

Imagine checking the chocolate shelf after every sale versus every Friday.

| Feature | Continuous review | Periodic review |
|---|---|---|
| Review timing | Continuously | Every T periods |
| Typical decision | Order Q at reorder point R | Raise inventory position to target S |
| Protection interval | Lead time | Review interval plus lead time |

For a periodic order-up-to policy, at review time order Q = max(0, S - IP), subject to supplier constraints. Under independent normal-approximated demand and fixed lead time, a simple target is mean demand over T+L plus z times its standard deviation.

~~~mermaid
flowchart TD
    A[Inventory position] --> B{Review type}
    B -->|Continuous| C{At or below reorder point?}
    C -->|Yes| D[Trigger replenishment]
    C -->|No| E[Continue monitoring]
    B -->|Periodic| F[Wait for scheduled review]
    F --> G[Order up to target]
~~~

## 2.8 Test yourself

1. D = 2,000, K = 100, h = 4. Find EOQ.
2. If annual holding cost doubles, how does EOQ change?
3. Daily demand is 12 and lead time is five days. Find deterministic ROP.
4. Why does EPQ usually exceed EOQ with the same cost parameters?
5. What is the difference between EOQ and reorder point?

<details>
<summary>Reveal answers</summary>

1. Approximately 316.23 units.
2. Multiply by 1/sqrt(2).
3. 60 units.
4. Finite production allows demand to consume stock as it is produced, reducing average stock per batch.
5. EOQ determines how much to order; ROP determines when to trigger an order.

</details>

## Further reading

- Silver, Pyke and Thomas, *Inventory and Production Management in Supply Chains*, 4th edition.
- Zipkin, *Foundations of Inventory Management*.

## Next chapter

Probability and Statistics: what changes when Alex can no longer predict tomorrow's demand exactly?

**Status:** Introductory chapter with derivations, worked examples and reveal-answer exercises. Standalone modules and automated tests are planned; the embedded Python snippet has not been executed as part of this commit.
