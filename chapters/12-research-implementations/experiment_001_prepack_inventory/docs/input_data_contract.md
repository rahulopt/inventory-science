# Deterministic baseline — input data contract (v0.1)

Proposed solver-independent logical schema. One RDC per instance; multiple FDCs, zones, SKUs, pack types and periods. Original published MOQ counts eligible packs by SKU and period. No uncertainty inputs in this baseline.

## Tables

PK = primary key; all identifiers are nonempty strings; period is an integer from 1 to T. All fields required unless explicitly stated. Numeric values must be finite.

| Table | PK | Other fields and units |
|---|---|---|
| sku | sku_id | name (string) |
| pack | pack_id | lead_time (positive integer periods) |
| pack_composition | pack_id, sku_id | units_per_pack (positive integer SKU units) |
| fdc | fdc_id | capacity (nonnegative real SKU units) |
| zone | zone_id | name (string) |
| period | period_id | none |
| configuration | singleton | rdc_capacity (nonnegative real SKU units), moq_mode (published default or sku_units) |
| demand | sku_id, zone_id, period_id | quantity (nonnegative real SKU units) |
| moq | sku_id, period_id | minimum (nonnegative integer packs in published mode, SKU units in alternative mode) |
| initial_pack_stock | pack_id | quantity (nonnegative integer packs) |
| initial_rdc_stock | sku_id | quantity (nonnegative real units) |
| initial_fdc_stock | sku_id, fdc_id | quantity (nonnegative real units) |
| pipeline_arrivals | pack_id, period_id | quantity (nonnegative integer packs) |
| pack_cost | pack_id, period_id | procurement, unpacking, holding (currency/pack) |
| pack_transfer_cost | pack_id, fdc_id, period_id | cost (currency/pack, includes FDC unpacking) |
| loose_transfer_cost | sku_id, fdc_id, period_id | cost (currency/unit) |
| fdc_fulfillment_cost | sku_id, fdc_id, zone_id, period_id | cost (currency/unit) |
| direct_fulfillment_cost | sku_id, zone_id, period_id | rdc_cost, drop_ship_cost (currency/unit) |
| rdc_holding_cost | sku_id, period_id | cost (currency/unit/period) |
| fdc_holding_cost | sku_id, fdc_id, period_id | cost (currency/unit/period) |

Every identifier in a composite key references its corresponding master table. All costs are finite nonnegative reals in one declared instance currency (proposed baseline restriction). Holding applies to closing inventory.

## Relationships

```mermaid
erDiagram
 SKU ||--o{ PACK_COMPOSITION : contains
 PACK ||--|{ PACK_COMPOSITION : defines
 SKU ||--o{ DEMAND : requested
 ZONE ||--o{ DEMAND : receives
 PERIOD ||--o{ DEMAND : schedules
 PACK ||--o{ PIPELINE_ARRIVALS : arrives
 PERIOD ||--o{ PIPELINE_ARRIVALS : schedules
 SKU ||--o{ INITIAL_FDC_STOCK : stocked
 FDC ||--o{ INITIAL_FDC_STOCK : holds
 SKU ||--o{ MOQ : requires
 PERIOD ||--o{ MOQ : schedules
```

## Validation rules

| ID | Check |
|---|---|
| DV-001 | Required tables and fields exist; no nulls, invalid types or nonfinite values. |
| DV-002 | Primary keys unique; all foreign keys resolve. |
| DV-003 | Nonnegative quantities and costs; pack counts and composition integral; lead times positive integral. |
| DV-004 | Every pack has at least one positive composition entry; omitted SKU-pack pairs mean zero. |
| DV-005 | Periods contiguous from 1 to T; all time-indexed records in horizon. |
| DV-006 | Demand, MOQ, initial stock and cost tables cover their full applicable Cartesian products; explicit zeros required. Pipeline rows may be sparse; missing means zero. |
| DV-007 | Pipeline arrivals only in periods t where t minus pack lead time is less than 1; subsequent arrivals derive from modeled procurement. |
| DV-008 | Positive MOQ requires at least one eligible pack containing that SKU. |
| DV-009 | Opening RDC and FDC stock cannot exceed corresponding capacities; also check first-period RDC stock plus pipeline receipts. |
| DV-010 | One currency and consistent period duration per instance; no silent conversion. |
| DV-011 | MOQ mode explicitly recorded; published is default. |

Validation errors report rule ID, table, key, actual value and expected condition. Passing input validation does not guarantee optimization feasibility. Independent solution validation covers BR-001 through BR-009 and all ten objective components.

## Boundary conventions and limitations

Use exogenous pipeline arrivals for pre-horizon orders; charge procurement within horizon even if receipt falls after horizon; no terminal salvage or terminal constraint. These are proposed deterministic baseline conventions, not verified published benchmark settings. Full demand is required; drop-shipping has no explicit capacity in the documented formulation. Continuous loose quantities preserve the paper's domains. No lost sales, backorders, conditional MOQ or extra transport lead time introduced.

## Next gate

Review schema, then implement typed loader and validation tests; create the hand-worked one-period fixture (expected optimum 12) and the planned multi-period synthetic instance. No solver implementation or automated validation claimed here.
