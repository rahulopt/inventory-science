# Phase 05 — Demand uncertainty

Reference: paper Sections 4.2 and 5.1; Online Supplement B, (A1.1), (A1.8), (A1.9).

Keep the deterministic instance and pinned baseline unchanged. Add a separate demand_uncertainty table keyed by (sku_id, zone_id, period_id), with mean, lower_bound and upper_bound in SKU units. Require complete coverage of the demand keys, unique keys, valid master references, finite nonnegative real values (excluding booleans), and lower_bound <= mean <= upper_bound. For paired baseline comparisons require mean equal to deterministic quantity. Explicit zero rows are required.

Define left deviation = mean - lower_bound and right deviation = upper_bound - mean. At gamma in [0,1], the support interval is [mean - gamma * left deviation, mean + gamma * right deviation]. The joint support is the Cartesian product; the ambiguity set also fixes the mean vector. No independence or parametric distribution is assumed. Gamma is not a probability or service level.

Phase 1 maximizes gamma subject to total static cost <= phi and fulfillment from FDCs, RDC and drop-shipping >= mean + gamma * right deviation for each demand key. Gamma is a decision variable; phi is a finite nonnegative cost budget in instance currency. A fixed gamma is only used for feasibility/cost evaluation and subsequent binary search. Preserve existing inventory constraints and explicitly review the MOQ discrepancy between the main paper and supplement before solver integration.

Validation gates: reject missing, duplicate and unknown keys, nulls, booleans, negative/nonfinite quantities, reversed bounds and gamma outside [0,1]. Check gamma=0, gamma=1, asymmetric and zero-width intervals. Zero-width intervals are valid for the static model; review degenerate support separately before LDR coefficient matching. No solver or test execution is claimed by this document.
