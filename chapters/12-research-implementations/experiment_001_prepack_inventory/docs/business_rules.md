# Business rules

These IDs map to the published constraints in [mathematical formulation](../mathematical_formulation.md). Business equations are written in words to avoid dependence on a math renderer. Quantities are evaluated for each applicable SKU, pack, facility, zone and period.

| ID | Business rule | Business equation / check |
|---|---|---|
| BR-001 | Minimum procurement commitment | For each SKU and period, the count of ordered packs containing that SKU must meet the minimum commitment (research reproduction default). Counting constituent SKU units is an optional production extension; author intent remains unconfirmed. |
| BR-002 | RDC capacity | Opening loose units + units contained in opening and arriving packs must not exceed RDC capacity. |
| BR-003 | FDC capacity | Opening loose units + units in incoming packs + incoming loose units must not exceed FDC capacity. |
| BR-004 | Pack inventory conservation | Closing packs = opening packs + arriving packs - unpacked packs - transferred packs. |
| BR-005 | RDC loose inventory conservation | Closing loose units = opening loose units + units released by unpacking - transferred loose units - RDC fulfillment. |
| BR-006 | FDC inventory conservation | Closing units = opening units + units released from incoming packs + incoming loose units - FDC fulfillment. |
| BR-007 | Complete demand fulfillment | Total FDC fulfillment + RDC fulfillment + supplier drop-shipping = customer demand. |
| BR-008 | Whole-pack quantities | Pack procurement, unpacking, allocation and closing stock must be nonnegative integers. |
| BR-009 | Loose quantity domains | Loose allocation, fulfillment and closing loose stock must be nonnegative real quantities. |

## Examples
BR-004: Opening packs 10, arriving packs 5, unpacked packs 3, transferred packs 4. Closing packs = 8.

BR-007: Demand 100 units, FDC fulfillment 70, RDC fulfillment 20, drop-shipping 10. Total fulfillment = 100; rule passes.

BR-003: Capacity 60 units, opening 20, incoming packs contain 30 units, incoming loose units 15. Total 65; rule fails by 5 units.

## Validation and reporting
Use the same rule IDs in solver constraint names, independent solution checks and client-facing diagnostics. Report rule ID, affected entity and period, actual quantity, allowed quantity and violation magnitude. Numerical tolerances will be specified during implementation. These rules describe the model, not implemented checks.
