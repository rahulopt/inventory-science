# Mathematical formulation

Source: Jiu, Li and Luo, EJOR 337 (2027), pp. 1039–1042, Sections 4–5. DOI: https://doi.org/10.1016/j.ejor.2026.08.020.

## Sets and notation

| Symbol | Meaning |
|---|---|
| I, P, J, K, T | SKUs, pack types, FDCs, customer zones, periods |
| $P_i$ | Packs containing SKU i |
| $n_{ip}$ | Units of SKU i per pack p (zero if absent) |
| $l_p$ | Procurement lead time |
| $MOQ_i^t$ | Period-specific minimum commitment |
| $Y, Z_j$ | RDC and FDC storage capacities in SKU units |
| $d_{ik}^t$ | Demand |

All sums below run over the corresponding index sets unless restricted. Time is indexed 1 through T; closing states use t+1.

## Variables

| Variable | Meaning | Domain |
|---|---|---|
| $u_p^t$ | Pack procurement | Nonnegative integer |
| $v_p^t$ | RDC unpacking | Nonnegative integer |
| $w_{pj}^t$ | Intact allocation | Nonnegative integer |
| $o_{ij}^t$ | Loose allocation | Nonnegative real |
| $q_{ijk}^t$ | FDC fulfillment | Nonnegative real |
| $r_{ik}^t$ | RDC fulfillment | Nonnegative real |
| $s_{ik}^t$ | Drop-shipping | Nonnegative real |
| $x_p^t$ | Opening RDC pack inventory | Nonnegative integer |
| $y_i^t$ | Opening RDC loose inventory | Nonnegative real |
| $z_{ij}^t$ | Opening FDC loose inventory | Nonnegative real |

The source's fulfillment prose appears to swap RDC and FDC labels; the balances and objective unambiguously associate q with FDC and r with RDC. We follow the equations.

## Published constraints (1)–(9)

Functional policy arguments are suppressed for readability.

**(1) Minimum order quantity**

```math
\sum_{p\in P_i}u_p^t\geq MOQ_i^t
```

**(2) RDC capacity**

```math
\sum_i\left[y_i^t+\sum_p n_{ip}(x_p^t+u_p^{t-l_p})\right]\leq Y
```

**(3) FDC capacity**

```math
\sum_i\left[z_{ij}^t+\sum_p n_{ip}w_{pj}^t+o_{ij}^t\right]\leq Z_j
```

**(4) Prepack balance**

```math
x_p^{t+1}=x_p^t+u_p^{t-l_p}-v_p^t-\sum_j w_{pj}^t
```

**(5) RDC loose balance**

```math
y_i^{t+1}=y_i^t+\sum_p n_{ip}v_p^t-\sum_j o_{ij}^t-\sum_k r_{ik}^t
```

**(6) FDC balance**

```math
z_{ij}^{t+1}=z_{ij}^t+\sum_p n_{ip}w_{pj}^t+o_{ij}^t-\sum_k q_{ijk}^t
```

**(7) Demand satisfaction**

```math
\sum_j q_{ijk}^t+r_{ik}^t+s_{ik}^t=d_{ik}^t
```

**(8) Integer domains**

```math
u_p^t,v_p^t,w_{pj}^t,x_p^{t+1}\in\mathbb{Z}_{\geq 0}
```

**(9) Continuous domains**

```math
o_{ij}^t,q_{ijk}^t,r_{ik}^t,s_{ik}^t,y_i^{t+1},z_{ij}^{t+1}\in\mathbb{R}_{\geq 0}
```

Constraints apply for every free index. Initial states are fixed data. Capacity is checked before unpacking/allocation at RDC and after allocation but before fulfillment at FDC. Pack allocation includes unpacking at FDC.

## Operational cost

```math
\begin{aligned}
\Psi={}&\sum_{t,p}c_p^t u_p^t+\sum_{t,p}g_p^t v_p^t\\
&+\sum_{t,p,j}a_{pj}^t w_{pj}^t+\sum_{t,i,j}A_{ij}^t o_{ij}^t\\
&+\sum_{t,i,j,k}f_{ijk}^t q_{ijk}^t\\
&+\sum_{t,i,k}F_{ik}^t r_{ik}^t+\sum_{t,i,k}b_{ik}^t s_{ik}^t\\
&+\sum_{t,p}h_p^t x_p^{t+1}+\sum_{t,i}\hat h_i^t y_i^{t+1}\\
&+\sum_{t,i,j}H_{ij}^t z_{ij}^{t+1}
\end{aligned}
```

The ten coefficients correspond respectively to procurement, RDC unpacking, intact allocation, loose allocation, FDC fulfillment, RDC fulfillment, drop-shipping, RDC pack holding, RDC loose holding and FDC holding. Holding is charged on closing stock.

## Original adaptive DRO

Minimize the supremum of expected Psi over joint demand distributions having the specified componentwise means and probability one on the specified box support. Constraints (1)–(9) must hold for every demand vector in that support. No independence assumption is required by this ambiguity set.

Procurement, unpacking and allocation use demand history through t-1; fulfillment and closing states can use history through t. Opening states depend on past demand. Phase 1 of the published framework uses a target-oriented support expansion and a relaxed demand covering inequality. Phase 2 fixes integer decisions and uses affine continuous policies. Full derivation is deferred until the supplement is available.

## Deterministic baseline (our implementation)

Replace random demand with fixed input d, minimize Psi and retain equality (7). This is a known-demand planning model, not a nonanticipative policy for unknown demand.

For t-l_p < 1, use explicit exogenous pipeline arrivals; otherwise use the corresponding earlier procurement decision. Include procurement cost for orders placed within the horizon even if arrival is beyond it; no terminal value or extra terminal constraint in the initial baseline. These boundary conventions are proposed for our implementation and must be compared against published benchmark settings.

MOQ mode `published` (default for research reproduction): equation (1) as printed. For each SKU and period, count ordered prepacks containing that SKU, not individual SKU units. This is an explicit reproduction assumption; the authors' intended interpretation has not been confirmed.
MOQ mode `sku_units` (optional production extension, not the reproduction default):

```math
\sum_p n_{ip}u_p^t\geq MOQ_i^t
```

The second mode is an explicitly labeled alternative motivated by the prose, not a verified correction.

## Hand-worked validation fixture (synthetic)

One period, one SKU, one pack type (10 units), one FDC and one zone. Lead time 1, opening RDC pack stock 1, all other initial stock and pipeline arrivals zero. Demand 8, MOQ 0, both capacities 10. Costs: procurement 20/pack, RDC unpack 2/pack, intact allocation 3/pack (includes unpacking), loose allocation 1/unit, FDC fulfillment 1/unit, RDC fulfillment 2/unit, drop-shipping 5/unit, pack holding 1/pack, loose holding 0.5/unit at both facilities.

Candidate: w=1, q=8, closing FDC stock=2, all other decisions and closing states zero. RDC capacity usage 10; FDC capacity usage 10; demand fulfilled 8. Cost = 3 + 8 + 1 = 12.

Independent optimum argument: no new order can arrive within the horizon and positive procurement cost makes u=0 optimal. The one opening pack can be retained, unpacked at RDC, or allocated intact. Retaining costs 1+40=41. Unpacking at RDC costs 2 plus at least 2 per fulfilled unit (direct or loose allocation plus FDC fulfillment), plus holding on the two unused units, giving 19. Intact allocation costs 3 plus 8 plus holding 1 = 12; substituting drop-shipping raises cost. Thus 12 is the exact optimum for this fixture under the stated assumptions. No solver run has yet verified it.

## Status

Published equations and a deterministic fixture documented. Supplement, original benchmark boundary conventions and MOQ interpretation remain open. Implementation and automated tests are pending.
