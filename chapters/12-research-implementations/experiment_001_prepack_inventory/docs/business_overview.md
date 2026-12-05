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
