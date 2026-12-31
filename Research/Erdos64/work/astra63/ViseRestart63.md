# Operation Vise · restart 63

31 December 2026 UTC. **Unrestricted #64 remains open.** Follow [62](ViseRestart62.md) for the near-quadratic logical distance proof and [61](ViseRestart61.md), [60](ViseRestart60.md) for prior inputs. [The full index](ViseFrontier.md) retains older results. These are written implications with separate finite controls, not new formal proofs.

## 1. New finite comparisons

At 1ca8ec9d consider [rounded degree demand](rounded_demand.md)
\[
                c(G)=2|V|-|E|-\tfrac12\#\{\text{odd vertices}\}.
\]
It would suffice to show \(c(G)\ge3\) for every simple dyadic-free G of order at least three. This is stronger than the original target and **unproved**. If false, choose least order P and then least size. This minimum is 2-connected with \(c=2\), independent even sites, at least two bivalents and exact value three on either shore of a two-vertex separation. Every nonadjacent pair must be joined by a real power path of length at least four. The argument gives added deletion tolerance when the neighborhood and parity costs permit. The [tree criterion](degree_forests.md) needs more than just the numerical demand.

[Vivian 657](https://github.com/EvanDashRust/Conjecture-Killers/blob/c079da41/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-657.md) shows the links on odd sites through bivalents form a forest F, and tracks the true lifted cycles after combined deletion and suppression. The new [pair projection](projection_parity.md) uses a Tutte–Berge calculation on one pair per high even site. A single edge deletion cannot make G bipartite. With k components of F, x odd-odd edges, z the summed half-excess above four over even sites of degree at least four and o odd sites,
\[
           6k+10z+6x\ge o+10,\qquad
           |E|\le 29|V|/16-75/32 .
\]
This removes the near-equality regime of the previous rounded bound. Do not apply this to the unrestricted order minimum. [Terminal profiles](tight_profiles.md) and the [replay](check_tight_profiles.txt) exclude all 110,113 permitted gluings on the sampled library only.

## 2. Actual finite cycle restrictions at any order

At ec0d1112 [upper window](upper_window.md) forces a simple cycle with \(3D/4<j<D\), D its next power, for minimum degree at least two with at most two bivalents in a connected dyadic-free graph. The distinct [lower window](third_window.md) is \(D/2<j<2D/3\), possibly at another power. At e80e1bd5 [four bivalents](shared_closure.md) completes the [Pass 651](https://github.com/EvanDashRust/Conjecture-Killers/blob/680fef98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-651.md) classification at all degrees subject to the finite searches. The only connected exceptions to the lower window are a triangle and two triangles sharing one vertex or joined by one bridge. The upstream JS receipt and the new Python calculations were replayed separately.

[Bounded window lengths](absolute_window_edges.md) force a linear edge packing for sublinear numbers of low sites, using [the marked-pair lemma](spare_marked_pair.md) and limit arguments. [Simultaneous blocks](simultaneous_cycle_blocks.md) allow both windows on a common bounded 2-connected subgraph together with [path-rank obstructions](path_rank_profiles.md) over arbitrary characteristic-two fields. The constants are unevaluated. High vertices can be shared. [Vivian 655](https://github.com/EvanDashRust/Conjecture-Killers/blob/9b524677/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-655.md) adds an upper-window complement test and [656](https://github.com/EvanDashRust/Conjecture-Killers/blob/1522ec43/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-656.md) gives a partial three-bivalent and local rank screen. Absence of either window is an extra premise.

## 3. Geometry strictly below the one-defect order N

At 75f50034 [thinness on a fixed rail](fan_thinness.md) controls distance to the rest of a terminal path from a segment that is shortest after that rest is deleted. This gives [short generators](thin_cycle_generators.md), including with sparse damage. The [held-link parity argument](held_links.md) keeps both actual ends via binary attachment choices and an incidence determinant. A [large price gap](gap_lamination.md) therefore needs many separated short links, and at the higher threshold many nested ones on one path. This uses [Vivian 654](https://github.com/EvanDashRust/Conjecture-Killers/blob/95b3b9ae/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-654.md). Do not infer a global gap bound from short generators alone; [these examples](isometric_gaps.md) address that failure.

Next attack the nested layouts with full stars, the [three-arm diameter test](three_rail_diameter.md) with repeated contacts and, independently, the first rounded-demand failure with its compulsory cuts. A transfer from distance to circumference is still missing. [Restart 62](ViseRestart62.md) records the previous minimum-price and binary-tree alternatives. Keep \(K=O(M)\), \(R=O(K\log(2K)(\log(2+\log(2K)))^3)\) for sums of true minima and maxima on one logical circuit, respectively. No absolute M or order ceiling.

[Two-defect screen](paid_extended.md) gives physical circumference at least 41 and \(N_2\ge41,\ N_3\ge N\ge42\). [Single deletion](marked_leaf_search.md) gives remaining circumference at least 29 in the full and one-defect classes. No later row is claimed here. [Eastern density](eastern_audit.md) \(15e\le28n\) is for the unrestricted order-then-edge minimum. Keep [the logical comparison](pinned_density.md) and the rounded comparison above distinct.
