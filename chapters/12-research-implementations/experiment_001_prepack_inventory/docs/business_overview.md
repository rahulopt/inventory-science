# Business overview

## Purpose
Plan procurement, unpacking, warehouse allocation and customer fulfillment at minimum operational cost while respecting inventory and storage constraints.

## Network
Suppliers deliver fixed-composition packs to a regional distribution center (RDC). The RDC can retain packs, unpack them, or transfer intact packs and loose units to forward distribution centers (FDCs). FDCs unpack incoming packs. Customer demand is served from FDCs, RDC or supplier drop-shipping.

## Decisions and outputs
- Procurement plan: packs to order by period.
- Unpacking plan: packs to open at RDC.
- Allocation plan: packs and loose units to transfer to each FDC.
- Fulfillment plan: units served by each source and customer zone.
- Inventory plan: opening and closing stock by facility.
- Cost breakdown: procurement, handling, allocation, fulfillment and holding.

## Scope
The initial baseline assumes known demand, fixed pack composition, specified lead times and full demand fulfillment including drop-shipping. Uncertainty-aware policies are a later milestone. No production deployment or performance claims are made yet.

See [business rules](business_rules.md), [data dictionary](data_dictionary.md), and [research formulation](../mathematical_formulation.md).


## Distribution network

```mermaid
flowchart LR
 S[Supplier] -->|Prepacks| R[RDC]
 R -->|Intact packs or loose units| F1[FDC 1]
 R -->|Intact packs or loose units| F2[FDC 2]
 F1 --> Z1[Customer zone 1]
 F1 --> Z2[Customer zone 2]
 F2 --> Z1
 F2 --> Z2
 R -->|Direct fulfillment| Z1
 R -->|Direct fulfillment| Z2
 S -.->|Drop-shipping| Z1
 S -.->|Drop-shipping| Z2
```

Illustrative network with two FDCs and two zones; actual network size is configurable.

## Pack composition

```mermaid
flowchart TD
 A["Single-SKU pack: 10 units"] --> B["10 units of SKU A"]
 C["Multi-SKU pack: 10 units"] --> D["6 units of SKU A"]
 C --> E["4 units of SKU B"]
```

Illustrative quantities, not published benchmark parameters.

## Inventory movement and unpacking

```mermaid
flowchart TD
 A[Opening packs and arriving orders] --> B{Pack disposition}
 B --> C[Retain intact at RDC]
 B --> D[Unpack at RDC]
 B --> E[Transfer intact to FDC]
 D --> F[RDC loose stock]
 F --> G[Transfer loose units]
 F --> H[RDC fulfillment]
 E --> I[Mandatory unpacking at FDC]
 I --> J[FDC loose stock]
 G --> J
 J --> K[FDC fulfillment]
 F --> L[Closing RDC loose stock]
 J --> M[Closing FDC loose stock]
```

## Period-wise operational workflow

```mermaid
flowchart TD
 A[Opening inventory and pipeline receipts] --> B[Check RDC capacity]
 B --> C[Place procurement orders for future arrival]
 C --> D[Unpack and allocate inventory]
 D --> E[Unpack FDC arrivals and check FDC capacity]
 E --> F[Observe current demand]
 F --> G[Fulfill demand]
 G --> H[Record closing inventory and costs]
 H --> I[Next period]
 I --> A
```

Procurement, unpacking and allocation precede current demand observation in the adaptive model.

## Demand fulfillment

```mermaid
flowchart LR
 A[FDC fulfillment] --> D[Total fulfilled demand]
 B[RDC fulfillment] --> D
 C[Supplier drop-shipping] --> D
 D --> E{Equals customer demand?}
 E -->|Yes| F[BR-007 passes]
 E -->|No| G[BR-007 violation]
```

The three channels are joint optimization decisions, not a mandatory greedy priority sequence.

## Proposed optimization system architecture

```mermaid
flowchart TD
 A[Master data and demand inputs] --> B[Input validation]
 B -->|Valid| C[Canonical data model]
 B -->|Invalid| D[Input error report]
 C --> E[Optimization engine]
 E --> F[Independent solution validation]
 F -->|Valid solution| G[Procurement allocation and fulfillment plans]
 F -->|Invalid solution| H[Diagnostic report]
 G --> I[Cost and inventory reporting]
```

This is a proposed implementation architecture, not an already deployed system.
