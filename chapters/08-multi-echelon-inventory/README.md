# Chapter 8 — Multi-Echelon Inventory

[← Curriculum](../../README.md) | [Previous chapter](../07-mathematical-optimization/README.md)

> Alex opens three chocolate shops. Should every shop keep its own safety stock, or should a central warehouse protect the entire network?

## 8.1 From a shop to a supply chain

A supply chain echelon is a level of the distribution or production network. Here retailers form echelon 1 and a central warehouse forms echelon 2. An external supplier replenishes the warehouse.

![Two-echelon inventory network](images/network.svg)

*Figure 8.1 — A distribution network with one central warehouse and three retail locations.*

Decisions at one location affect other locations. If the warehouse has insufficient stock, even a perfectly calculated retail reorder point cannot guarantee timely replenishment.

## 8.2 Installation stock versus echelon stock

Installation stock refers to inventory at an individual location. Echelon stock accounts for inventory at that location and downstream locations belonging to its echelon, including relevant internal transit stock and subtracting external customer backlog under the net-stock convention.

Consider a simple two-store network:

| Location or state | Units |
|---|---:|
| Warehouse on hand | 60 |
| Store A on hand | 20 |
| Store B on hand | 10 |
| Warehouse-to-store transit | 15 |
| External customer backlog | 5 |

The warehouse installation on-hand stock is 60. Its net echelon stock is 100 units: 60 + 20 + 10 + 15 − 5. Do not count internal orders as additional physical stock. Echelon inventory position additionally accounts for replenishment outstanding into the echelon.

**Think:** If the warehouse dispatches ten units to a store, does the warehouse's echelon stock change immediately?

<details>
<summary>Reveal the answer</summary>

No, if the shipment stays within the echelon and there is no simultaneous customer fulfillment or loss. Warehouse on-hand decreases while internal pipeline increases.

</details>

## 8.3 Risk pooling

Imagine two identical stores with independent normally distributed lead-time demand. Each has standard deviation 10. For a 95% coverage target, each requires a safety buffer of approximately 16.45 units.

If their demand can be served immediately from one shared stock location with the same protection interval, the aggregate standard deviation is approximately 14.14 rather than 20.

![Correlation and pooled safety stock](images/risk-pooling.svg)

*Figure 8.2 — Under the stated normal-demand assumptions, centralization reduces the safety buffer when demand correlation is below one.*

The analytical buffer for separate locations is 32.90 units. With independent demand, the pooled buffer is approximately 23.26 units, a reduction of about 29.3%.

This comparison holds the demand protection interval and marginal coverage target fixed. It does not establish equal end-customer service across arbitrary distribution networks. Additional delivery time, capacity, correlations, allocation rules and product availability can change the result.

## 8.4 Inventory allocation under scarcity

The warehouse has only 20 bars, but its three shops need 10, 12 and 8. Every unmet unit has a different penalty.

| Store | Required units | Shortage penalty per unit |
|---|---:|---:|
| A | 10 | ₹5 |
| B | 12 | ₹9 |
| C | 8 | ₹2 |

**Think:** Should Alex divide stock equally?

If the sole objective is to minimize total linear shortage penalties and each unit uses the same resource, give stock to the highest-penalty store first. Allocate 12 to B, 8 to A and zero to C. Total unmet-demand penalty is ₹26.

This is an exact greedy solution for this particular allocation problem, not a general multi-echelon optimization algorithm. Fairness, minimum service levels, fixed shipment costs and pack constraints can invalidate the greedy rule.

## 8.5 A mathematical network model

Let the warehouse be indexed by 0 and retailers by i. Let x(i,t) denote shipments dispatched from the warehouse to retailer i in period t, q(t) external orders, and L(i) a positive integer internal shipment lead time.

The model uses end-of-period on-hand inventories, receipts before demand, and no disposal. An external order arrives after a fixed positive integer external lead time L(0). Initial pipeline quantities must be specified for shipments placed before the planning horizon.

The mathematical formulation is supplied as a standalone vector equation sheet with explicit indices and constraint domains.

![Deterministic two-echelon network formulation](equations/network-model.svg)

The objective includes purchasing, inventory holding, per-unit shipment and lost-sales costs. Warehouse inventory must remain nonnegative, retailer lost demand cannot exceed realized demand, and all order and shipment quantities are nonnegative. A terminal valuation or appropriate terminal constraints should be added for finite-horizon operation.

The lost-sales balance permits a planner to choose unmet demand; if physical rules require immediate fulfillment whenever stock is available, enforce those rules explicitly. With known deterministic demand this is a linear programming formulation. Add fixed shipment costs, truck activation, minimum order sizes or integer packs and it can become a MILP.

## 8.6 Lateral transshipment

What if Store A has excess chocolate and Store B is about to run out? A transfer from A to B may be faster than a warehouse replenishment.

Transshipment can be proactive, based on expected demand, or reactive, after a shortage becomes apparent. Transfer costs, transit times, donor-store service and handling capacity must be considered.

A transfer is dispatched inventory at the source and scheduled future receipt at the destination. It is not available at both stores simultaneously. Zero-lead-time transfers require an explicit within-period event order to avoid circular flows.

## 8.7 Echelon base-stock policies

Instead of managing each facility independently, a coordinated policy can target echelon inventory positions. A warehouse order then considers downstream inventory, internal pipeline and customer backlog, not merely warehouse on-hand.

For certain serial systems with stochastic demand, suitable cost assumptions and no fixed ordering cost, classical Clark–Scarf results establish echelon-stock policy structures. These results do not automatically extend to arbitrary branching networks, capacity constraints, lost sales or shared resource limitations.

Two major modeling traditions are stochastic-service models, which explicitly model replenishment delays and uncertainty, and guaranteed-service models, which use bounded-demand and guaranteed service-time assumptions to position safety stock. The choice depends on network assumptions and the service promise.

## 8.8 Run the analytical and allocation examples

The Python module uses only the standard library.

~~~bash
cd chapters/08-multi-echelon-inventory
python multi_echelon.py
python -m unittest -v
~~~

- [multi_echelon.py](multi_echelon.py): correlated risk pooling and exact weighted-shortage allocation.
- [test_multi_echelon.py](test_multi_echelon.py): four tests including exhaustive enumeration of small allocation instances.

Try changing correlation from zero to one. Then change shortage penalties and observe the allocation.

## 8.9 Exercises

1. Why does moving inventory between warehouse and retailer not create new inventory?
2. Two independent stores have standard deviations 3 and 4. Find the aggregate standard deviation.
3. Why might centralization increase delivery lead time?
4. When can a highest-penalty-first allocation become suboptimal?
5. What is the difference between installation and echelon inventory?

<details>
<summary>Reveal answers</summary>

1. The transfer changes location or pipeline state, not total physical units.
2. Five units.
3. Customers or stores may be farther from the central stock location.
4. With fixed shipment charges, different resource consumption, service constraints or other coupling.
5. Installation inventory describes a local facility; echelon inventory includes the relevant downstream system under the defined stock convention.

</details>

## Further reading

- Clark and Scarf (1960), *Optimal Policies for a Multi-Echelon Inventory Problem*.
- Graves and Willems (2000), *Optimizing Strategic Safety Stock Placement in Supply Chains*.
- Axsäter, *Inventory Control*.

## Next chapter

Optimization under uncertainty: how should Alex plan when neither demand nor supplier availability is known with certainty?

**Scope:** Introductory network chapter with analytical examples, a deterministic model formulation and a small allocation implementation. A full network simulator and solver implementation remain extensions.
