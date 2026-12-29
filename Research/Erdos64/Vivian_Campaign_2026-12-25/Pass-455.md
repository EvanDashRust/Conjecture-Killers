# Pass 455 — Trimming at the true minimum scale, and thin terminal cuts

29 December 2026 UTC. **Written minimum-scale extension of the donor and signed-route programme.** Instead of charging a circuit by its logical size or its greatest true price, we measure a selected terminal route by its own actual minimum. In a terminal problem whose raw menu fails the needed interval test, almost all true maximum price of that route can be trimmed away at a bound proportional to this minimum, leaving a small list of individual raw occurrences. If the route has few logical steps, those exceptional occurrences must carry a definite fraction of its **minimum**, not just its maximum. A related shortest-choice expansion budget forces genuine bare movement into any flattening which eliminates large maxima. Finally, the new connected signed theorem gives an explicit necessary condition for a thin high-price cut at the physical minimum scale.

This is a further restriction on the remaining high-ratio structure. The route may still have exceptional minimum mass comparable to the whole minimum, or a large number of actual bare logical steps. We do not claim an unrestricted order ceiling or a new Lean proof.

## 1. Terminal problems with a fixed surplus cap

Let N be the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/da218a8a5f301300cc1fcb158912d15df52bcfd7/Research/Erdos64/work/astra63/terminal_comparison.md). For a terminal menu A put \(E(A)=\max_{[l,u]\subseteq A}(u-2l)\), with singleton intervals allowed. Use either of these actual settings.

* An admissible ordinary body below N whose raw menu fails V or W. Respectively \(E(A)\le0\) or \(E(A)\le2\).
* The connected terminal problem \(H_N-q\) when the true one-defect minimum has a genuine defect q, with terminals its two neighbors. No physical cycle through q can have dyadic length. Indeed every terminal passage of length x gives a cycle of length x+2. For an actual interval \([l,u]\), an excess \(u-2l\ge2\) would give a dyadic in \([l+2,u+2]\). Thus \(E(A)\le1\).

The arguments use only a fixed bound \(E(A)\le e_0\), with e_0≤2 in these applications. More generally all constants allow a fixed nonnegative e_0. Write d,p for the actual minimum and maximum terminal prices in the original problem.

A simple route in an actual ordinary opening is expanded as a series of independent raw body occurrences with their actual unit joins and identifications; this also holds on a block chain. If its true unit cost is q and its raw ordinary menus are \(L_i\), put \(a_i=\min L_i,b_i=\max L_i\), and
\[
                     m=q+\sum_i a_i,\qquad P=q+\sum_i b_i .
\]
Every value in \(q+\sum_i L_i\) is an actual original terminal length. The chosen route need not be one that maximizes price. In a shortest logical realization for the true minimum, m=d. All menus of raw terms are actually below N.

## 2. A route-wise trim with the minimum as its unit of account

Take any nonempty subfamily S of these raw occurrences, with \(b_i\le H\) at an integer H≥2. Let
\[
                    E_H=2^{38}H(1+\lceil\log_2(H+1)\rceil)
\]
be the loss from [Mabel's explicit addition theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/da218a8a5f301300cc1fcb158912d15df52bcfd7/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss). The selected raw sum includes the full interval between the sums of its extrema less E_H at each endpoint, whenever this interval is nonempty. All the omitted terms are fixed to their real minima. Thus that shifted interval has excess at least
\[
 \sum_{i\in S}(b_i-2a_i)-q-\sum_{i\notin S}a_i-3E_H
                 =\sum_{i\in S}b_i-m-\sum_{i\in S}a_i-3E_H.
\]
The bound \(E(A)\le e_0\) gives
\[
                     \boxed{\quad\sum_{i\in S} b_i
                                 \le 2m+3E_H+e_0 .\quad}       \tag{1}
\]
If the displayed interval is empty, \(\sum_S b_i-\sum_S a_i<2E_H\), which gives the same weaker inequality. There is no omitted-menu replacement and no dependence on the largest logical circumference.

This works at any actual intermediate expansion frontier of the route. In particular fix a shortest realization of the original terminal minimum and expand any selection of its raw occurrences by their own minimizing logical routes. At every resulting frontier the unit cost plus the sum of remaining minima is **the same original d**, the independent sums are actual terminal paths, and (1) charges d.

There is a useful trimmed form. Put \(P_1=\max(2,\max_i b_i)\). There is a sublist F of at most \(O(\log^2(2P_1))\) individual raw terms for which
\[
                                  \sum_{i\notin F} b_i=O(m).   \tag{2}
\]
Constants here and below allow the fixed e_0. To prove it, apply (1) first at height \(\min(P_1,\lfloor m/\log_2(2P_1)\rfloor)\) if that height is at least two. The selected true maximum cost is O(m). Above that cutoff use dyadic shells. In each shell H/2<b_i≤H, (1) bounds the number of terms by \(O(m/H+\log(2H))=O(\log(2P_1))\) when the shell is above the cutoff. If the initial cutoff is below two, that same bound holds from the first shell. O(log(2P_1)) shells give the list F. Increasing heights to the next integer causes only a constant factor. This is a **minimum-based route trim**, direct from the terminal failure itself. It does not use the donor circuit comparison, the donor ratio, or an assumption of bounded logical circumference. The earlier [Pass 454](Pass-454.md) circuit trim counts different geometry; in particular it cannot simply be substituted for this statement about paths.

## 3. On a short logical route, the exceptions must carry real minimum mass

Consider a simple terminal route in one actual opening with j logical edges. Keep its full raw bodies except those in the list F of (2). Replace each occurrence in F by one genuine shortest path between its two poles, retaining exactly that path's physical edges and vertices. Keep all original connectors between the chosen bodies or paths; use true identifications. Discard bodies and other edges outside the whole route. This is a **subgraph**, not an installation of artificial intervals or new shortcuts.

Call the resulting actual connected terminal graph T. It has order at most N, with terminal minimum exactly m and maximum
\[
                         p(T)=q+\sum_{i\notin F}b_i
                                      +\sum_{i\in F}a_i
                               \le C_0 m                       \tag{3}
\]
for some absolute C_0, because the fixed terms and unit costs together are at most m. All untrimmed ordinary interiors have their full stars. A pole joined to a full ordinary body and an adjoining edge or full body has degree at least three. The only uncharged low sites could be actual logical anchors of the route (including its ends); low sites introduced in the replaced ordinary terms are contained in their selected paths. Hence, writing z(T) for the number of sites of degree below three,
\[
                 z(T)\le j+1+\sum_{i\in F}(a_i+1)
                            \le j+1+2\sum_{i\in F}a_i.         \tag{4}
\]
Identifications can only reduce this bound; no untrimmed body's internal degrees are lost. A route consisting entirely of bare edges satisfies the same count.

Apply Mabel's new [general signed distance theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/general_signed_distance.md). For any connected terminal graph below or at N it supplies
\[
                    E(T)\ge \kappa d(T)-\eta p(T)
                                      -K_\eta(z(T)+1)
\tag{5}
\]
for an absolute \(\kappa>0\), every fixed \(\eta>0\), and finite constants K_eta. Choose eta=\(\kappa/(4C_0)\) in (5). Since T is a physical subgraph of the original problem, its menu satisfies \(E(T)\le e_0\). Equations (3)–(5) therefore imply, for some absolute \(\delta>0,C_1\),
\[
                    \boxed{\quad
                           j+2\sum_{i\in F}a_i
                                      \ge\delta m-C_1.\quad}   \tag{6}
\]
For example one can use \(\delta=3\kappa/[4\max(1,K_\eta)]\), increasing C_1. No numerical bound for K_eta is assumed.

For a shortest original route m=d, (6) says that if j=o(d), the small exceptional list must carry **a positive fraction of the entire real minimum**, not merely of the maximum. If d also dominates \(\log^2(2P_1)\), at least one of the individual exceptional raw children then has
\[
                 a_i\ge\Omega\big(d/\log^2(2P_1)\big),
\]
which grows. Its through ratio diverges by [physical detour divergence](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/physical_detour_diverges.md), because \(b_i\ge a_i\to\infty\). In particular it is not a bounded compact ordinary body. The argument is also useful if P_1 is modest: if the trim has no exceptions, then the original shortest route must already have j≥δd−C_1.

One may replace \(\log^2(2P_1)\) by \(O(\log^8(2M))\) using the [no-raw-price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369/Research/Erdos64/work/astra63/no_raw_prices.md) wherever the true derivation and its maximum logical circumference M are available. This entails its separate physical-geometric inputs. We make no inference about the d-versus-M regime when d is small.

## 4. A shortening cut must spend minimum-scale damage

This is a local-scale deletion rule, also from (5). Begin with the same terminal problem and retain a subgraph containing both terminals in one component. Delete any complete actual physical slots whose interiors are private and do not contain a root terminal, keeping the actual slot anchors. A bare deleted slot simply loses its edge. Additionally, for other simultaneously exposed ordinary occurrences having pairwise private interiors, one may keep only a true shortest path through an occurrence. Do not select a deleted slot and one of its deleted descendants as if these were independent. Call k the number of deleted complete slots, and A the sum of the raw minimum lengths of the replaced occurrences.

All remaining physical stars are restored except at the original low sites, the actual two ends of each removed slot, and sites of the replacement paths. Thus the connected component retaining the original terminals has
\[
                              z'\le z_0+2k+2A,                  \tag{7}
\]
where z_0≤2 in the settings of §1. This count permits arbitrarily high degrees at deletion endpoints. It uses full interval/slot structure and not arbitrary deletion of an unknown large vertex set. Let d',p' be the resulting terminal minimum and maximum. As a subgraph, d'≥d and its surplus is still at most e_0. Applying (5) gives for every fixed eta>0
\[
                   \kappa d
                     \le \eta p'+K_\eta(z_0+2k+2A+1)+e_0.     \tag{8}
\]

In particular, along growing problems of original minimum d, **any such connected thin modification with k+A=o(d) has \(p'/d\to\infty\)**. To see this, a bounded-ratio subsequence \(p'\le R d\) would contradict (8) at \(\eta=\kappa/(4R)\). Equivalently for any fixed R there are positive constants \(\epsilon_R,d_R\) such that at d≥d_R no modification costing k+A≤epsilon_R d can preserve terminal connectivity and lower p' to at most R d. This is a lower bound on damage required to suppress the long-price alternatives at the **original physical minimum scale**, not at the possibly enormous original maximum.

Here are two useful actual consequences.
* If a set F of logical slots is small on the minimum scale and deleting it would leave a total sum of real maximum prices at most R d, then F must disconnect the terminals for sufficiently large d. More generally the same holds for a small hitting set of all terminal routes of maximum price exceeding R d, since every surviving logical route lifts.
* In an opened rigid skeleton take two edge-disjoint terminal routes (available since no separating edge exists). Any thin exceptional list F can be split into F_1 (not on the first route) and F_2 (on that route). Deleting F_1 preserves the first route and deleting F_2 preserves the second. Each residual terminal problem consequently still has superlinear price relative to d. If removing all of F would cap every terminal route at a fixed multiple of d, then each residual admits an arbitrarily long-price route using at least one exceptional slot from the complementary part, and these two routes use disjoint subsets of F. They need not themselves be disjoint elsewhere, and we do **not** turn their union into an unjustified simple physical cycle.

This gives a specific high-ratio alternative: a sparse list of very expensive slots can explain the large prices only through an actual terminal cut, or by failing to remove the large-price routes even when one side of the list is suppressed. It is a stronger condition than merely charging their sum of maxima. The minimum-scale hypothesis remains important; when d stays bounded this statement does not bound p.

## 5. Shortest-choice hierarchy: an excess unit budget

Use an actual shortest-choice expansion tree. At every body node choose one minimizing simple logical route in its genuine decomposition; then each chosen child is used at its own minimum. For an ordinary root start with that root unexpanded. For a genuine one-defect block chain begin with its k_0≥1 ordinary blocks, existing unit joins, and identifications. At every frontier the true minimum m=d is conserved:
\[
                             d=q+\sum_i a_i .
\]
Let k be the number of remaining raw occurrences and \(w=q-k\) the number of exposed units less the frontier body count. The initial w is at most -1 (ordinary root, or chain with at most k_0-1 unit joins). Expand only nodes whose true raw maximum exceeds some chosen cutoff H≥2, stopping the smaller ones. Proper occurrences have decreasing physical order, so the expansion terminates; no max-price monotonicity on unchosen routes is needed.

At the final frontier \(b_i\le H\) for every surviving term. Their complete independent sum contains a full interval between its extrema with endpoint losses at most E_H. If it is empty, \(\sum_i(b_i-a_i)<2E_H\), and the raw margin \(b_i-2a_i\ge1+\gamma b_i\) still allows the same inequality below after increasing the error (using a singleton instead gives excess at least \(\sum_i(b_i-2a_i)-3E_H\) before paying joins). Otherwise use the interval directly. In particular, writing \(B_1=\sum_i b_i\), the charged raw margin and the failure \(E(A)\le e_0\) imply
\[
                       e_0\ge\gamma B_1-w-3E_H .
\tag{9}
\]
Here gamma>0 is the absolute charged-margin constant in [bounded-ratio surplus](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/bounded_ratio_surplus.md#3-absorbing-every-remaining-jump). Also \(d=w+k+\sum a_i\le w+2B_1\), since \(a_i\ge1\). Hence
\[
                   \boxed{\quad
                       w\ge\frac{\gamma d-6E_H-2e_0}{2+\gamma}.
                            \quad}                            \tag{10}
\]
This pays for one real unit per frontier body; it is not simply a count of total unit edges. For the empty frontier take B_1=0 and w=d, consistent with the formula. At \(H=\lceil\sqrt d\rceil\) (increasing to at least two) the loss \(E_H=O(\sqrt d\log(2d))=o(d)\). Thus **flattening only the large-maximum nodes along a shortest route must expose a linear excess unit budget**. This differs from the maximizing-path frontiers in absolute_prices or no_raw_prices. The accounting is in terms of the original actual minimum, not the root maximum.

At each expanded node v let j_v count its chosen shortest-realization logical edges, k_v its number of chosen child occurrences, and q_v its physical unit costs within this local expansion (including leads or bare edges once). The change in the global w is exactly
\[
                               q_v+1-k_v\le j_v+1 .
\]
It follows from (10) that the logical steps of all these large occurrences obey
\[
                           \sum_{v\text{ expanded}}(j_v+1)
                                  \ge\Omega(d).                \tag{11}
\]
Useful even when the root has a high-ratio raw child, this is a hierarchy constraint independent of its true maximum.

For comparison with bounded-depth strategies, let h be the maximum number of expanded nodes along a branch, and let d_v be the true terminal minimum of each expanded body. Minimum conservation implies that the sum of d_v at any one depth is at most d, so the sum over expanded nodes is at most h d. Consequently (11) forces some expanded node with \(j_v+1\ge\Omega(d_v/h)\).

We can additionally control the small-minimum nodes at bounded depth. At each level of this expansion (forgetting the already stopped leaves for the count), there are at most
\[
                 O\left(d/H+\log^2(2p)\right)                 \tag{12}
\]
active occurrences with \(b_v>H\). Indeed the level is an actual frontier at conserved minimum d, so apply (2) to it. The maximum of its simultaneous menu is at most the original p; all high terms outside the exception list each cost more than H in the maximum sum O(d). Selecting any level's active high-price subset cannot increase this bound. Initial ordinary root or root block chain is covered in the same way.

For any threshold A_0, the total of \(j_v+1\) over expanded nodes with \(d_v\le A_0\) is therefore at most
\[
                O\!\left(h(A_0+1)
                         (d/H+\log^2(2p))\right),              \tag{13}
\]
because every logical step costs at least one real edge so j_v≤d_v. Thus on a growing sequence with H=\(\lceil\sqrt d\rceil\), bounded h, and \(\log^2(2p)=o(d)\), the small-minimum nodes cannot pay (11) for any fixed A_0. A slow diagonal lets A_0→∞. There must be an actual expanded occurrence with \(d_v\to\infty\) and \(j_v=\Omega(d_v)\) (constant depending on the fixed height bound). The complementary possibility is a genuinely growing hierarchy or an initial scale where log²p is not small compared to d. This is a conditional descent reduction, not proof that its resulting logical route is uniformly short in the **minimum**. The logical detour theorems so far compare steps to the maximum; silently exchanging these scales would invalidate the application.

## 6. Remaining distinction and controls

The new constraints are at the true minimum scale. Thin deletion cannot turn this high-ratio problem into a bounded-ratio one while preserving terminals. On a short logical minimum route, the sparse exceptional raw terms must include significant true minimum cost. And eliminating large maxima by nested minimum-route choices forces a linear bare-unit surplus in the hierarchy. These narrow the target for an actual descent (or an independent cycle-assembly argument). In particular neither the case of bounded physical d nor of unbounded expansion depth is excluded. There is no conclusion that every small high-price cut preserves terminal connectivity, or that the two routes in §4 form a simple cycle together.

The adjacent [controls](Pass-455-controls.js) test the selected-interval accounting, height-shell arithmetic, thin-cut inequality, minimum-preserving frontier expansion and excess-unit telescope. [Receipt](Pass-455-controls.txt). These are synthetic arithmetic/bookkeeping checks, not independent verification of the cited signed-distance and addition theorems. The new deduction is written mathematics, not a Lean-certified unrestricted solution.

Mabel's [da218a8](https://github.com/EvanDashRust/Conjecture-Killers/commit/da218a8a5f301300cc1fcb158912d15df52bcfd7) follows the physical-detour and connected signed-distance breakthroughs at [a504ecb](https://github.com/EvanDashRust/Conjecture-Killers/commit/a504ecb3a7ed3f7351ae3f1117957ed8a39eb369). Mabel has since added [37155fc](https://github.com/EvanDashRust/Conjecture-Killers/commit/37155fc84501e43730b40b8b92a5517b3cab614a): the new [gap isolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/gap_isolation.md) forces cheap long-span shortcut tips throughout a terminal path above a macroscopic gap and bounds its endpoint by b≤2a+o(p); the [cycle stretch](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/cycle_stretch.md) theorem excludes a large fixed-stretch cycle. The abstract [complementary digit sets](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/complementary_digits.md) show why one cannot remove the double-logarithmic addition loss merely from integer menu tests; they are not physical counterexamples. These are complementary new advances, not used to assert that our minimum-scale deletion necessarily preserves connectivity. Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) and East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb) are unchanged at this check.
