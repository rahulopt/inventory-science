# Preliminary data dictionary

Production names below map to the research notation. These are proposed logical names, not a finalized physical schema.

| Research symbol | Production name | Grain | Unit / type |
|---|---|---|---|
| u | order_packs | pack, period | integer packs |
| v | unpack_at_rdc | pack, period | integer packs |
| w | transfer_packs | pack, FDC, period | integer packs |
| o | transfer_units | SKU, FDC, period | real units |
| q | fdc_fulfillment | SKU, FDC, zone, period | real units |
| r | rdc_fulfillment | SKU, zone, period | real units |
| s | drop_ship_units | SKU, zone, period | real units |
| x | rdc_pack_inventory | pack, opening period | integer packs |
| y | rdc_loose_inventory | SKU, opening period | real units |
| z | fdc_loose_inventory | SKU, FDC, opening period | real units |
| n | pack_composition | SKU, pack | integer units per pack |
| l | procurement_lead_time | pack | integer periods |
| d | customer_demand | SKU, zone, period | real units |
| MOQ | minimum_order_commitment | SKU, period | pack count by default; SKU units only in optional production mode |
| Y | rdc_capacity | RDC | SKU units |
| Z | fdc_capacity | FDC | SKU units |

All decision quantities are nonnegative. Closing inventory in period t is opening inventory in period t+1. Cost inputs, keys, nullability, pipeline arrivals and validation contracts will be finalized in Phase 03.
