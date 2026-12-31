# Operation Vise · restart 53

31 December 2026 UTC. **No unrestricted proof or verified counterexample.** Research branch through c371ac1f, main through [Vivian 624](https://github.com/EvanDashRust/Conjecture-Killers/blob/d50693d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-624.md). Read [the frontier](ViseFrontier.md) and [52](ViseRestart52.md) for the main hypotheses, the price and treewidth proof maps and earlier work. No new end-to-end formalization. The analytic results use the linked written inputs, and the finite checks address the stated subproblems only.

## Price and parity

Use the one-defect comparison N, the unrestricted \(N_3\) and the separate two-defect \(N_2\). Ordinary bodies are strictly below N. The maximum opened logical circumference M, maximum circuit sum K of slot minima and maximum circuit sum R of slot maxima are distinct. [Current bound](two_reflection_scales.md) \(R=O(K\log(2K)(\log(2+\log(2K)))^3)\), \(K=O(M)\).

* At 22fd5441 [proportional failures](proportional_failures.md) and [Vivian 622](https://github.com/EvanDashRust/Conjecture-Killers/blob/8017a864/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-622.md) force linearly many disjoint raw failures if \(R/K\to\infty\). With e the through minimum, \(b-(2-\eta)a<1-\eta(e+1)\) on every interval for a fixed \(\eta>0\). [Vivian 623](https://github.com/EvanDashRust/Conjecture-Killers/blob/caf74da6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-623.md) gives \(R=O(K)\) at a first V failure and in the stated first proportional case.
* At dfaf0a4b [large failures](large_proportional_failures.md), [directional costs](directional_cost_runs.md), [minimum frontier](minimum_frontier_pressure.md) and [transverse rank](prefix_layer_rank.md). For a linear family use h the uninterrupted run size at an opposition, q the maximum of an individual selected raw. Then \(h\gg\sqrt R,\ q\ge h/16,\ e\gtrsim R/K\), and the raw's own logical circumference is \(\Omega(q)\). One parity is uniformly sparse through \(H=h/32\), with \(eH/q\to\infty\). The disjoint selected raws have summed logical circumference \(\omega(R^{3/2})\). [Ear transfer](prefix_ear_transfer.md) counts the affordable dense replacements on a true path. [Primary plateaux](primary_plateaux.md) and [the parallel grid](parallel_primary_grid.md) use extra assumptions in the fixed-odd-step regime.
* At dc507745, take arbitrary terminals, max simple path length p, j starts of adjacent prices, z low sites, degree bound \(\Delta\) and through-core order n, strictly below N. Then
\[
                 p\le C\Delta(1+j+z),\qquad p^2\le C n(1+j+z).
\]
  [The first proof](damaged_adjacent.md) uses degree only at shared marker ends of rigid steps. [The second](adjacent_volume.md) pays for one-deletion movements by physical volume. In the last rigid body locate all unit slots at both terminals using their first access to the held path. These estimates concern entire menus. A price cutoff cannot replace a true maximum in them.

## Geometry and routing

* At 668b3063 [every physical ordinary body](unqualified_treewidth.md) has treewidth \(o(M)\) even at an unqualified root. [The physical transfer](physical_circumference_treewidth.md) gives \(o(c)\) at physical circumference c, order at most \(BN\) and at most \(c^{1-\epsilon}\) low sites, with B and \(\epsilon>0\) fixed. This is asymptotic. At c371ac1f [contracted-arm prices](contracted_occupied_arms.md) charge the maximum **per distinct receiver** in a bag. [The geometric obstruction](occupied_tail_barrier.md) contains squares and does not test the dyadic argument.
* At 7d504bbd [arbitrary rung order](almost_linear_rungs.md) gives \(n\,2^{-O(\sqrt{\log n\,\log\log n})}\) whole traversals on one prescribed-end path. [A cut profile](rung_cut_profile.md) suffices for a linear conclusion. [Rail compression](rail_compression.md) bounds the cost of a minimum traversal retaining the exterior. At 6022024a [anchored splicing](anchored_rung_splice.md) works in expanding local systems. [The row criterion](rail_row_rank.md) and [order count](rung_permutation_count.md) restrict a potential failure. Unrestricted linear selection is open.

## Finite route and next decisions

At 6043e95c [two boundaries](two_boundaries.md) resolve the two-color polynomial by matchings with forest complement. The 12-site examples obstruct simply repeating the full split. At efac1a7f [overlapping edge tests](matching_layers.md) extend Vivian 624, allowing independent edge tests and a distinct incidence at each high vertex in each layer. Charge the loss of cycle rank under one matching per layer. Positive residual rank forces a single genuine passing cycle. The rejection criterion needs a further restriction on all remaining cycles.

The [marked leaf comparison](marked_leaf_search.md) is on record through circumference 27 with overlap through 26. Only completed rows count. Earlier order floors and [Eastern density](eastern_audit.md) retain their scopes.

Target the sparse prescribed parity at \(eH/q\to\infty\). Find actual regions with terminal maximum below H that have low damage and limited through volume or bounded marker-end degrees. Also test the compulsory repeated contacts against the new separator theorems. Neither \(R=O(K)\) nor sublinear treewidth alone gives a universal bound on M. The first finite obstruction needs independent closure.
