# Chapter 1 — Inventory Fundamentals

[Return to curriculum](../../README.md)

## Learning objectives

Understand why inventory exists, distinguish stock states, derive inventory balances, calculate basic costs and service measures, and translate a business problem into a mathematical decision problem.

## 1.1 What is inventory?

Inventory is stock held to meet future demand or support operations. It decouples supply from demand when their timing, quantity or availability differs.

Common types include raw materials, work in process, finished goods, and maintenance or spare parts. Cycle stock arises from replenishment in batches; safety stock protects against uncertainty; pipeline stock represents goods in transit.

## 1.2 Core terminology

| Term | Definition |
|---|---|
| SKU | Stock keeping unit: an identifier for a distinct inventory item |
| Lead time | Time from order placement to receipt |
| MOQ | Minimum order quantity under a specified supplier contract |
| On-hand stock | Physical inventory available at a location |
| On-order stock | Outstanding replenishment quantities |
| Backorders | Unfulfilled demand carried forward |
| Inventory position | On-hand plus on-order minus backorders, under the conventional definition |

Example: 100 units on hand, 40 units on order and 15 backordered units give an inventory position of 125 units. The physical on-hand stock remains 100 units.

## 1.3 Inventory flow and conservation

For a single SKU at one location, assume receipts occur before demand and unsatisfied demand is lost. Let I(t) be beginning on-hand stock, R(t) receipts, D(t) demand, F(t) fulfilled demand and L(t) lost sales.

- F(t) = min(D(t), I(t) + R(t))
- L(t) = D(t) - F(t)
- I(t+1) = I(t) + R(t) - F(t)

All quantities are nonnegative. An order placed today is not a receipt today unless the lead time is zero. With backordering, an additional backlog state is required.

### Worked example

| Day | Beginning stock | Receipts | Demand | Fulfilled | Lost sales | Ending stock |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 35 | 35 | 0 | 65 |
| 2 | 65 | 20 | 90 | 85 | 5 | 0 |
| 3 | 0 | 50 | 25 | 25 | 0 | 25 |

## 1.4 Inventory costs

- Purchasing cost: unit price times quantity ordered.
- Fixed ordering cost: incurred when an order is placed.
- Holding cost: inventory carried over a period times its holding rate.
- Shortage cost: economic penalty for unmet demand, defined consistently with lost sales or backordering.
- Other relevant costs may include transport, spoilage and disposal.

For a simplified lost-sales system, period cost is c Q + K 1{Q > 0} + h I_end + p L, where Q is order quantity, c is purchase price, K is fixed ordering cost, h is holding cost per unit per period, and p is lost-sales penalty per unit. The timing of purchase charges is an explicit modeling convention.

## 1.5 Performance metrics

| Metric | Definition |
|---|---|
| Unit fill rate | Total fulfilled demand / total demand |
| Cycle service level | Probability of no stockout during a replenishment cycle |
| Inventory turnover | Annual cost of goods sold / average inventory value |
| Days inventory outstanding | 365 / annual inventory turnover |
| Stockout-period rate | Fraction of observed periods with positive unmet demand |

Fill rate is undefined when total demand is zero. Cycle service level is not the same as unit fill rate.

For the worked example, fill rate is 145/150 = 96.67%, and the stockout-period rate is 1/3.

## 1.6 From inventory accounting to optimization

A basic inventory optimization problem chooses replenishment quantities and policies to minimize relevant costs while respecting material balances, capacity, lead times and service requirements. Demand may be deterministic or uncertain; order quantities may be continuous or discrete.

A cost-only model and a service-constrained model can recommend different decisions. Always specify the operational objective before choosing an algorithm.

## 1.7 Exercises

1. Calculate inventory position when on-hand stock is 80, on-order stock is 120 and backorders are 30.
2. Starting with 50 units, receive 10 units and observe demand of 75. Find fulfilled demand, lost sales and ending stock.
3. For exercise 2, calculate the unit fill rate.
4. Explain why observed sales may underestimate actual demand during stockouts.
5. Explain the difference between a 95% fill rate and a 95% cycle service level.

Answers to numerical exercises: 170 units; 60 fulfilled, 15 lost, zero ending stock; 80%.

## Further reading

- Silver, Pyke and Thomas, *Inventory and Production Management in Supply Chains*, 4th edition.
- Zipkin, *Foundations of Inventory Management*.

## Status

Initial theory draft. Python examples, automated tests and extended exercises are planned.
