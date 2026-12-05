# Paper analysis

Source: Jiu, Li and Luo, EJOR 337 (2027), 1036–1049, https://doi.org/10.1016/j.ejor.2026.08.020. Page references below use printed pagination. These are independent research notes, not a copy of the paper.

## Research problem (Sections 1–3)

A retailer operates one regional distribution center (RDC) and multiple forward distribution centers (FDCs), serving multiple customer zones. Supplier replenishment uses fixed single-SKU or multi-SKU packs. The economic benefit of bundling conflicts with the flexibility required to satisfy uncertain SKU-level demand. The model jointly chooses procurement, unpacking, allocation and fulfillment across periods.

## Literature positioning (Section 2)

The authors distinguish three streams: prepack operations, two-echelon inventory control, and online retail operations. Their claimed contribution is combining general pack configurations, selective unpacking, dual allocation modes and flexible fulfillment under distributional ambiguity. This is the authors' novelty claim, not an independently verified literature survey. Lim et al. (2021) provides the antecedent two-phase framework; Lim and Wang (2017) motivates target-oriented robustness.

## Operational assumptions (Sections 3–4.1)

- Receive pipeline orders, procure packs, unpack selectively, allocate to FDCs, observe demand, fulfill and carry inventory forward.
- Procurement has positive pack-specific lead times; allocation is available before current-period fulfillment.
- Intact packs are integer quantities; loose quantities are continuous.
- FDC arrivals in packs are unpacked before fulfillment.
- RDC and FDC capacity is measured in constituent SKU units.
- MOQ commitments apply each period; conditional order-triggered MOQs are excluded.
- Demand can be served from FDCs, RDC or supplier drop-shipping; no explicit lost sales or backorders.
- Ten cost components cover procurement, unpacking, allocation, fulfillment, drop-shipping and inventory holding.
- Pre-demand decisions cannot use current-period realized demand.

## Uncertainty and solution approach (Sections 4.2–5)

The ambiguity set consists of joint demand distributions with specified means and bounded support. The original objective minimizes worst-case expected operational cost.

Phase 1 uses a target-oriented reformulation: maximize the support expansion parameter gamma under a cost target. Demand equality is relaxed to a covering inequality for this phase. Propositions 1–2 establish static-rule results for that relaxed problem. Lemma 1 identifies monotonicity of the minimum static cost as gamma increases, enabling binary search over gamma with deterministic MILP subproblems.

Phase 2 fixes the integer pack decisions and optimizes affine decision rules for continuous quantities over the full support. Allocation depends on prior demand; fulfillment and closing inventory may depend on current demand. The paper restricts each SKU's rule to its own demand history to reduce coefficient count.

The binary search guarantee concerns the static reformulation (subject to subproblem accuracy and search tolerance), not global optimality of the original adaptive DRO problem. The affine policy is an approximation.

## Evidence and reproduction (Section 6)

The paper evaluates synthetic configurations and real-world JD.com demand. Pack configurations and cost parameters are synthetic even in the real-demand study. SKU categories include fast, medium and slow movers; default constituent batch sizes are 30, 20 and 10 respectively. Reported experiments investigate computational efficiency, adaptability, bundling and operational trade-offs. The paper reports cumulative cost improvements for TPDF over deterministic mean and upper-demand policies in its JD.com study. These are published findings, not our reproduced results.

## Open issues and reproduction risks

| ID | Issue | Required action |
|---|---|---|
| R01 | Equation (1), p. 1040, sums pack counts, while prose describes SKU-unit MOQ | Preserve published equation; investigate weighted alternative using composition; verify with supplement or authors |
| R02 | Technical proofs and explicit Phase 2 LP are in online supplement (including C.4) | Obtain supplement via DOI; do not claim proof verification before reading |
| R03 | Original benchmark inputs, code and exact random seeds not yet obtained | Check availability; label synthetic reconstructions separately |
| R04 | Initial inventory, pipeline boundary and terminal procurement handling | Explicitly define in data contract; verify against original experiment settings |
| R05 | Phase 1 static plan must support feasible Phase 2 policy over full support | Test feasibility and document failures; do not assume a guarantee beyond stated propositions |
| R06 | Finite solver gaps can make binary-search classification ambiguous | Use valid bounds and incumbent evidence; report unresolved subproblems |

## Future research

Authors suggest conditional/supplier-level MOQ contracts, sparse-demand SKUs, assortment planning and reverse logistics (Section 7). Our separate proposed direction is structure-aware strategy selection, warm starts and runtime adaptation under fixed budgets, evaluated against strong baselines. Novelty and performance remain unverified.

## Status

Main article analysis documented. Supplement and benchmark artifacts remain unverified. No code, solver runs or reproduced results yet. Next: mathematical formulation and hand-worked deterministic validation instance.
