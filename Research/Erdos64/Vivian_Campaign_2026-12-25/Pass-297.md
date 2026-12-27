# Pass 297 — Local hereditary density gap after removing expensive bridge contacts

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Pass 296 charged high/active structure to the edge deficit of the whole second quotient. This pass localizes the argument to an arbitrary marker-free set U, counting all its incident edges and only the number of distinct exterior labels. It then removes a second restriction: a small-boundary region need not have an a priori bounded local price mean. At fixed global circuit mean, deleting at most 18 times the number of exterior labels eliminates all bridge-price obstructions from its clipped support. Combining these facts with the principal finite forest lemma gives a local hereditary density gap, even in a region originally containing extremely expensive slots. This is an order bound for sublinear-deficit, sublinear-boundary regions, not the missing general ceiling.

## 1. Local deficit and the assignment argument

Use the actual marker-critical weighted second quotient J and star groups of [Mabel](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/weighted_second_quotient.md), as in [Pass 296](Pass-296.md). All degree comparisons restore the actual exterior, not a virtual edge.

Let U be any nonempty set of J sites avoiding both marker groups, let Y=N_J(U)-U and set

    n=|U|, y=|Y|,
    m*=|E(J[U])|+|E_J(U,Y)|,
    delta=2(n+y)-3-m*.

The graph on U union Y with edges counted by m* is simple and obeys P (no nonempty min-degree-two subgraph with at most one bivalent). Thus it is 2-degenerate and delta>=0. Since J is connected and U avoids the markers, y>=1.

Let H_U be the high sites of U, c=|H_U|, and R=U-H_U. All vertices of R have degree exactly three in the whole J, with all neighbors among U union Y. Let q and r be the component count and total cycle rank in J[R]. Let e_Z count edges in the selected graph with both endpoints in H_U union Y (only H_U-to-Y edges are possible). High sites are independent, so every such edge meets a low site of Y of degree at most three. Hence e_Z<=3y. Counting the actual cubic degrees in R gives

    m*=3(n-c)-|E(J[R])|+e_Z,
    delta=r+2c-q+2y-3-e_Z.                             (1)

Remove any entire component of J[R] in the full J. No marker is removed, and every other low interior site retains its degree. By marker criticality, some label in H_U union Y loses enough incidences that it fails its required degree. Assign the removed component to one such label. An internal high label has degree d>=4, so an assignment costs at least d-2 incidences and there are at most two. Two assignments require degree exactly four with both contacts exhausted in each assigned component. Each exterior label can be assigned at most three components, using the same argument for high labels and simply counting incidences for low or marker labels. Let p<=3y be the number assigned outside, and c0,c1,c2 count internal high sites with zero, one, two assignments. Then

    q=c1+2c2+p,
    delta=r+2c0+c1+2y-p-3-e_Z,
    r+2c0+c1 <= delta+4y+3.                            (2)

Bundle each double-assigned high label with its two assigned components. These bundles are disjoint and there are no edges between different bundles: their high incidences are exhausted, their low components are distinct, and no high-high edge exists. All their boundary edges go to the c0+c1+y other labels. A selected collection with its label incidences has every bundle site full. If all used labels were full, this would contradict P. Peel a label of positive degree at most two and its at most two incident bundles, until none survive. Consequently

    c2 <= 2(c0+c1+y),
    c+r <= 3delta+14y+9.                               (3)

In particular there is a feedback vertex set T inside U, |T|<=3delta+14y+9, obtained by taking the high sites and one endpoint of each non-tree edge within the low components. This is a **local** statement, including all exterior edges in m*, not an assertion that J[U] itself has minimum degree three.

## 2. Local weighted refinement

Let A include the nonterminal active groups of U (high or containing a doubled edge) and write a=|A| for this paragraph only. The remaining groups R'=U-A are passive cubic singleton anchors. Write r' for their cycle rank, q' for their component count, e_A for the edges of the selected local graph among A union Y (excluding Y-Y). Each internal active site has weighted total W>=4. Deleting a passive component in the full J forces failure of one of the weighted degree requirements, so assign it to an internal active label or an exterior label. Internal assignments again have capacity at most two, with two exhausting W=4; exterior assignments total p'<=3y, including the possible marker labels.

Let b0,b1,b2 count internal active sites by assigned components. As before, counting the true cubic passive incidences gives

    delta = r'+2b0+b1+2y-p'-3-e_A.                    (4)

Orient edges between nonmarker active sites from a chosen exceptional weight-two end, as licensed by the principal weighted rule. Its outdegree is at most one. Let X be those singly assigned active sites in U with an outgoing edge to a nonmarker active site (possibly outside U). Each x has spent W_x-2 or more weight on its assigned component; its one outgoing exceptional incidence consumes the remaining two. Thus x has no other active edge or passive-component neighbor. Double-assigned internal sites have none left at all.

Every edge counted by e_A is either an oriented active-active edge or meets an exterior label that is passive or a marker. Oriented edges from inside U have at most b0+|X| possible sources, those from outside at most y. Other exterior labels have degree at most three, so contribute at most 3y edges. Hence e_A<=b0+|X|+4y. Put z=b0+b1-|X|. From (4),

    z+r' <= delta+5y+3.

Bundle every double-assigned internal active label with its two components, and every x in X with its one assigned component. There are again no interbundle edges. In particular an outgoing edge of x cannot reach another X (the target would have to spend its sole other incidence on an incoming edge, contradicting its own outgoing choice), or a double-assigned group with no remaining incidences. All boundary labels lie among the z+y remaining labels. With all chosen incidences retained, bundle sites have weighted degree at least three. The principal weighted P gives the same peeling bound, since every incidence weight is at least one. Thus

    |X|+b2<=2(z+y),
    a+3r'<=3delta+17y+9.                              (5)

A dense region of small deficit and small boundary must therefore be made mostly of literal cubic anchors; its passive cycle rank is also small. This gives the local form of the stronger active statement in Pass 296. No orientation assumption on edges at ordinary markers is hidden in (5); they are charged through y.

## 3. First local density estimate, with a cost proviso

Use the regional cost bill T(U) of [Mabel's local forest estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/378cd241a4243f41d98b0cb676c89acd430789a8/Research/Erdos64/work/astra63/low_forest_cost.md#local-form-for-a-forest-behind-a-few-contacts): all real group slots within U, all singles incident to U, and the clipped parts of the actual exterior hub groups in Y at these arrivals. Although that theorem is stated for forests, this cost union is defined for every U. If T(U)<=Bn, remove the feedback set T of (3). For W=U-T the true exterior labels lie in Y union T. Its clip cost T(W)<=T(U): inside T the newly clipped parts are already retained in full in the old bill, and at Y the surviving arrivals select a subset of the old clipped parts. Internal group slots and single slots all come from the old bill.

If |W|>=n/2, then T(W)<=2B|W|. The finite forest bound gives |W|<=C'(2B)(y+|T|). If |W|<n/2 the set T alone has size >n/2. Defining K_B=max(2,1+C'(2B)) in both cases yields

    n <= K_B(3delta+15y+9),
    m* <= (2-1/(3K_B))n +7y.                          (6)

Thus at bounded local mean the deficit or the boundary must pay a linear part of the size. There is no bound on a single slot price in this deduction. The next step removes the local mean proviso using the global circuit mean.

## 4. The logical bridge forest of a clipped region

Assume the fixed true logical circuit-price bound

    sum_(e in C) p_e <= L|E(C)|

on every simple cycle of the original opened rigid logical G, where p_e is the maximum real slot price. For fixed ordinary child h, Pass 296 gives L=1+h+h³ as one safe explicit choice. Let K be the actual **logical** support defining T(U): all original groups at U, all single slots incident to U, and the clipped groups at exterior labels Y. At each clipped hub retain its actual central anchor o_y; for an arrival at a low doubled leaf retain its two inward positive links and their necessary F-star edges. For an arrival at an F leaf retain its F edge to the root. We need only original logical edges, not the layout changes used to prove individual power openings.

There are at most 34(n+y) logical edges in K. Indeed the total original anchors in U groups is <=3 sum_(v in U)d_J(v)<=6m*<=12(n+y). Within such groups, the F-star and doubled links have at most twice their number of anchors in edges. The incident singles number <=2(n+y). Each clipped incoming single in Y adds at most four internal slots (at most two inward doubled links and two F edges). Thus the displayed conservative edge count follows.

**Claim: K has at most 6y bridges.** Every connected component contains a central root o_y, since each connected component of J[U] meets Y and every clipped arrival connects to its actual root. Consider the forest of bridge blocks of K, namely the connected components after all bridges are removed, connected by those bridges. Mark a block if it contains any central root, at most y marked blocks over the forest.

All original anchors in U retain their full logical star of the original R=G+st, since U excludes both marker groups and all incidences are kept. In an exterior hub, every retained low doubled leaf lies in a nonbridge block containing its central root: its two positive links to distinct F anchors and the F-tree path between those anchors form a genuine cycle through the root. The same is true of the F edges on that cycle. The only other noncentral exterior anchors are F leaves, each cubic in original G with one F incidence and two further positive incidences. A retained such leaf has at least one of the latter incidences, hence misses **at most one** original edge. If its bridge block does not contain its central root, its retained F edge to that root is a bridge joining directly to a marked block.

In a rootless bridge block with bridge-forest degree s, every missing original logical incidence can therefore be charged to an F leaf whose own F edge is one of those s outgoing bridges. Marker incidences cannot occur there, since the ordinary marker singleton is the root and the terminal doubled leaf has no arriving single and is not retained in an exterior clip. Thus in the original 3-connected R the vertex set of this block has edge boundary at most 2s: s retained outgoing bridges and at most s missing original edges. For s=1 this is impossible by 3-edge-connectivity (the block is nonempty and proper because its component has a root). A rootless block of degree two must have at least one missing incidence, otherwise its actual cut in R has size two, also impossible. It is consequently directly adjacent to a marked block by the F edge of such a leaf. Rootless isolated blocks cannot occur, as each connected component has a root.

In each bridge tree all leaves are therefore marked, and every rootless degree-two node is adjacent to a marked node. Suppress just the rootless degree-two nodes in that abstract tree. The rootless branch nodes number at most its marked leaf count minus two (with the isolated case harmless). Across the forest the suppressed trees have at most 2y vertices and at most 2y edges. Any suppressed chain contains at most two rootless degree-two nodes, because each must be adjacent to a marked endpoint of the chain. Restoring these chains gives at most 6y bridges as claimed. This argument needs original 3-connectivity and the specific clipped star geometry; a generic contracted graph need not satisfy it.

## 5. Delete at most 18y groups to remove all bridge price obstacles

Each bridge of K can be removed from the bill of a smaller target region by excluding at most three U groups:

* If a bridge is a single, remove its endpoints' U groups (at most two).
* If a bridge is internal to one of the original groups, it must be an F-star edge. Every doubled-leaf inward slot is on the cycle through the two F neighbors, so cannot be a bridge. An F edge having such a retained doubled incidence at its leaf also lies on a cycle. Inside a full U group, therefore, a bridge F leaf has no doubled incidence at all. Remove the owner U group, if it is in U, and remove any U groups making direct single arrivals at that F leaf (at most two, since the leaf is cubic). At exterior clipped groups its retained arrivals must likewise be direct singles: a retained doubled incidence would make it nonbridging. Remove their U groups.

These exclusions are simultaneous. Let S be the union of the removed U groups, so |S|<=18y by §4. Set U'=U-S, Y'=N(U')-U' (hence |Y'|<=19y). Its clipped support is a subgraph of the previous K: previously exterior clips only lose arrivals, and formerly full groups in S may now be clipped using a subset of their old slots. No old bridge is present. Indeed any old bridge single has no target incidence remaining, and any old bridge F edge has its owner outside the target and none of the arriving U' links that would trigger its retention. For an old Y edge even an omitted doubled route cannot reappear when arrivals are only removed; for an old U F leaf no doubled route was present even in the formerly full group. This addresses the case where removing the owner alone would not suffice.

By uniform even-edge-set averaging on K (not U'), each **nonbridge** edge appears with probability one half. The even set decomposes into simple logical circuits, each with physical maximum-price sum at most L times its edge count. Hence the sum of maximum prices of *all* nonbridge edges of K is at most L times their number. It follows that

    T(U') <= 34L(n+y).

No estimate of the prices of the excluded bridges is necessary. This is a local counterpart to the global even-set estimate: expensive bridge slots may occur, but can all be omitted from the local cost bill at the price of only O(y) target groups.

If n>=36y, then n'=|U'|>=n/2 and the preceding bound gives T(U')<=72L n'. If n<36y, the region is already bounded linearly in its boundary.

## 6. A hereditary local density gap with a global fixed circuit mean

Assume n>=36y and apply (6) to U' with B=72L, K=K_(72L). Its deficit delta'=2(n'+y')-3-m*' uses its actual exterior labels and incident edges. The only old incident edges no longer counted by m*' lie inside S or between S and the original Y. By 2-degeneracy on S union Y, their number is at most 2(|S|+y)<=38y. Also n'+y'<=n+y. Consequently delta'<=delta+38y, without having to bound the degrees of the removed groups. Equation (6) now gives

    n <= |S| + K(3delta'+15y'+9)
      <= 3K delta + (408K+18)y,

using |S|<=18y, y'<=19y and y>=1. For n<36y this same inequality is automatic, since delta>=0 and K>=2. Thus for every nonempty marker-free region with no local mean restriction,

    m* <= (2-1/(3K)) n + 141 y,      K=max(2,1+C'(144L)). (7)

This hereditary bound counts every edge incident to U once, not just the edges induced by U. In particular a growing region of sublinear distinct exterior-label count and sublinear local deficit cannot exist at fixed global circuit mean. The constant is finite through the previously established finite forest-window estimate; it is not evaluated numerically. It remains dependent on fixed true-slot constants (or h) and actual-minimum star geometry. It is not a new unrestricted order or edge-density constant for the original graph. Together (3),(5),(7) are local obstructions even in high-cost parts of an otherwise nonsaturated quotient.

For a disjoint family of marker-free regions, if their total exterior label count and total local deficits are sublinear in the entire quotient order, their total volume is sublinear by the same uniform inequality, with no requirement that each original region have a bounded mean bill. The result provides a way to test separator-based structural forcing with the real boundary labels instead of charging the whole graph price to every region. The almost-cubic region with linear deficit/cycle rank is still not excluded.

## 7. Verification and collaborator updates

The [finite control](Pass297Control.js) and [receipt](Pass297Control.log) test all 17,988 marker-free subsets of 1,236 legal small marker-critical graphs up to six sites, plus 669,492 marker-free weighted subset tests on 45,324 legal weighted configurations, checking the component-assignment identities, bundle boundary and peeling constraints, and local deficit inequalities. Among 18,248 labeled trees up to seven sites, 231,969 markings satisfying the rootless leaf/degree-two restrictions all obeyed the 6y bridge bound. These are finite graph-theoretic controls; the bridge-block cut argument and the elimination of old bridge prices from the new clip are written arguments, not Lean-verified or a physical counterexample census.

Latest checked Mabel [1cc8bfd](https://github.com/EvanDashRust/Conjecture-Killers/commit/1cc8bfd84c148580b5cca92994951980aa24d618) strengthens the two-entry-turn construction, retaining a linear part of a prescribed large traversal with two independent child turns, and gives an ordered label cover or a cycle with short physical connectors. Its lower retained connector cost does not by itself charge the two free-menu widths enough to close the exact dyadic target. The simultaneous pair and label-cover geometry is relevant to our local regions; no full proof is inferred. The latest independent Eastern Front [e0a7964](https://github.com/EvanDashRust/Conjecture-Killers/commit/e0a7964617e65be5c23cd24adea6f9d45454bb39) records the written **unrestricted** least-order/edge-minimized density upper bound 32/17, separate from these fixed-slot, one-defect true-node quotient results. Clarence unchanged at [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). The unrestricted vertex ceiling remains open. No collaborator scripts were executed.
