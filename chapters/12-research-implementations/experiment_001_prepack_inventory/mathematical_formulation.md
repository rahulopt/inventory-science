# Mathematical formulation

Source: Jiu, Li and Luo, EJOR 337 (2027), pp. 1039–1042, Sections 4–5. DOI: https://doi.org/10.1016/j.ejor.2026.08.020.

## Sets and notation

| Symbol | Meaning |
|---|---|
| I, P, J, K, T | SKUs, pack types, FDCs, customer zones, periods |
| P_i | Packs containing SKU i |
| n_ip | Units of SKU i per pack p (zero if absent) |
| l_p | Procurement lead time |
| MOQ_it | Period-specific minimum commitment |
| Y, Z_j | RDC and FDC storage capacities in SKU units |
| d_ikt | Demand |

All sums below run over the corresponding index sets unless restricted. Time is indexed 1 through T; closing states use t+1.

## Variables

| Variable | Meaning | Domain |
|---|---|---|
| u_pt | Pack procurement | Nonnegative integer |
| v_pt | RDC unpacking | Nonnegative integer |
| w_pjt | Intact allocation | Nonnegative integer |
| o_ijt | Loose allocation | Nonnegative real |
| q_ijkt | FDC fulfillment | Nonnegative real |
| r_ikt | RDC fulfillment | Nonnegative real |
| s_ikt | Drop-shipping | Nonnegative real |
| x_pt | Opening RDC pack inventory | Nonnegative integer |
| y_it | Opening RDC loose inventory | Nonnegative real |
| z_ijt | Opening FDC loose inventory | Nonnegative real |

The source's fulfillment prose appears to swap RDC and FDC labels; the balances and objective unambiguously associate q with FDC and r with RDC. We follow the equations.

## Published constraints (1)–(9)

Functional policy arguments are suppressed for readability.

```text
(1) sum_{p in P_i} u_pt >= MOQ_it
(2) sum_i [y_it + sum_p n_ip (x_pt + u_p,t-l_p)] <= Y
(3) sum_i [z_ijt + sum_p n_ip w_pjt + o_ijt] <= Z_j
(4) x_p,t+1 = x_pt + u_p,t-l_p - v_pt - sum_j w_pjt
(5) y_i,t+1 = y_it + sum_p n_ip v_pt - sum_j o_ijt - sum_k r_ikt
(6) z_ij,t+1 = z_ijt + sum_p n_ip w_pjt + o_ijt - sum_k q_ijkt
(7) sum_j q_ijkt + r_ikt + s_ikt = d_ikt
(8) u, v, w, x_next: nonnegative integers
(9) o, q, r, s, y_next, z_next: nonnegative reals
```

Constraints apply for every free index. Initial states are fixed data. Capacity is checked before unpacking/allocation at RDC and after allocation but before fulfillment at FDC. Pack allocation includes unpacking at FDC.

## Operational cost

```text
Psi = sum_{t,p} c_pt u_pt
    + sum_{t,p} g_pt v_pt
    + sum_{t,p,j} a_pjt w_pjt
    + sum_{t,i,j} A_ijt o_ijt
    + sum_{t,i,j,k} f_ijkt q_ijkt
    + sum_{t,i,k} F_ikt r_ikt
    + sum_{t,i,k} b_ikt s_ikt
    + sum_{t,p} h_pt x_p,t+1
    + sum_{t,i} hhat_it y_i,t+1
    + sum_{t,i,j} H_ijt z_ij,t+1
```

The ten coefficients correspond respectively to procurement, RDC unpacking, intact allocation, loose allocation, FDC fulfillment, RDC fulfillment, drop-shipping, RDC pack holding, RDC loose holding and FDC holding. Holding is charged on closing stock.

## Original adaptive DRO

Minimize the supremum of expected Psi over joint demand distributions having the specified componentwise means and probability one on the specified box support. Constraints (1)–(9) must hold for every demand vector in that support. No independence assumption is required by this ambiguity set.

Procurement, unpacking and allocation use demand history through t-1; fulfillment and closing states can use history through t. Opening states depend on past demand. Phase 1 of the published framework uses a target-oriented support expansion and a relaxed demand covering inequality. Phase 2 fixes integer decisions and uses affine continuous policies. Full derivation is deferred until the supplement is available.

## Deterministic baseline (our implementation)

Replace random demand with fixed input d, minimize Psi and retain equality (7). This is a known-demand planning model, not a nonanticipative policy for unknown demand.

For t-l_p < 1, use explicit exogenous pipeline arrivals; otherwise use the corresponding earlier procurement decision. Include procurement cost for orders placed within the horizon even if arrival is beyond it; no terminal value or extra terminal constraint in the initial baseline. These boundary conventions are proposed for our implementation and must be compared against published benchmark settings.

MOQ mode published: equation (1) as printed.
MOQ mode sku_units: sum_p n_ip u_pt >= MOQ_it.
The second mode is an explicitly labeled alternative motivated by the prose, not a verified correction.

## Hand-worked validation fixture (synthetic)

One period, one SKU, one pack type (10 units), one FDC and one zone. Lead time 1, opening RDC pack stock 1, all other initial stock and pipeline arrivals zero. Demand 8, MOQ 0, both capacities 10. Costs: procurement 20/pack, RDC unpack 2/pack, intact allocation 3/pack (includes unpacking), loose allocation 1/unit, FDC fulfillment 1/unit, RDC fulfillment 2/unit, drop-shipping 5/unit, pack holding 1/pack, loose holding 0.5/unit at both facilities.

Candidate: w=1, q=8, closing FDC stock=2, all other decisions and closing states zero. RDC capacity usage 10; FDC capacity usage 10; demand fulfilled 8. Cost = 3 + 8 + 1 = 12.

Independent optimum argument: no new order can arrive within the horizon and positive procurement cost makes u=0 optimal. The one opening pack can be retained, unpacked at RDC, or allocated intact. Retaining costs 1+40=41. Unpacking at RDC costs 2 plus at least 2 per fulfilled unit (direct or loose allocation plus FDC fulfillment), plus holding on the two unused units, giving 19. Intact allocation costs 3 plus 8 plus holding 1 = 12; substituting drop-shipping raises cost. Thus 12 is the exact optimum for this fixture under the stated assumptions. No solver run has yet verified it.

## Status

Published equations and a deterministic fixture documented. Supplement, original benchmark boundary conventions and MOQ interpretation remain open. Implementation and automated tests are pending.
