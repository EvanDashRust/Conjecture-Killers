# Pass 562 — a linear cycle bill before the first restoration, and real return/fan extraction

30 December 2026 UTC. A strengthening of a collaborator's written conditional theorem. It changes the cycle-rank lower bound from logarithmic to linear in the first-mark radius. It also extracts physically private cycles, returns, or a fan. This is not an unrestricted ceiling or new Lean closure.

## 1. Source frontier and exact assumptions

Mabel's new [power-prefix theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c452224c3e0569376a52dccc92ff745fca8e186d/Research/Erdos64/work/astra63/power_prefix_bounds.md) excludes all bare return prices one through four at the ratio-matching scale. More generally at any fixed power price it bounds the first successful bare prefix core and its restorations, and excludes a full folded record at the opposite tip. Nonpower p can still escape via a polynomially high prefix with a common odd prime dividing its short crossing choices. The [terminal correction theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c452224c3e0569376a52dccc92ff745fca8e186d/Research/Erdos64/work/astra63/terminal_correction.md) gives a fixed-label correction with no absolute cap on the wire price, using the prescribed small spread, unit variation and full residue system. The [four-return refinement](https://github.com/EvanDashRust/Conjecture-Killers/blob/c452224c3e0569376a52dccc92ff745fca8e186d/Research/Erdos64/work/astra63/four_return_closure.md) even allows the designated large price to be subpower in m under its log-scale separation. These conclusions use actual private routes and the narrower stopping-domain hypotheses, not an unconditional bound on all paths.

Here take the precise rooted branch of Mabel's [first-mark theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c452224c3e0569376a52dccc92ff745fca8e186d/Research/Erdos64/work/astra63/first_mark_cycles.md). E is a finite bare two-pole through subexpansion with poles a,b. At internal bivalents, choose one original private restoration to a common apex z, either a bare direct edge or a complete nontrivial restoration. T is the set of the latter internal bivalents. All nonbivalents in E retain their bare stars; the selected arms have private interiors off E and one another except at z. The fold is simple and dyadic-free. Use the [binary leaf-price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c452224c3e0569376a52dccc92ff745fca8e186d/Research/Erdos64/work/astra63/binary_leaf_prices.md) with the ordinary menu estimates for these arms: one unit pair and cardinality at least beta times the maximum P, for fixed beta>0. No claim is made about arms chosen at the poles. Assume T is nonempty and a genuine approach from a to a first mark exists. Let C be the component of a in E-(T union {b}), r=|E(C)|-|V(C)|+1, and B=deg_E(b) (at most two in the cited congruent setting).

For each possible actual approach in C from a to a first mark, followed by its final bare edge to T, let d be its length. Assume
```
d >= R,        P <= epsilon d
```
where P is the maximum of the chosen restoration at that mark. Mabel's theorem proves r>=c log R for sufficiently small epsilon. Below prove a linear bound with exactly this radial alternative, taking epsilon smaller by a fixed factor. It applies to nonpower records with these inputs, not merely p=4 (which has now been excluded by the separate collaborator theorem). No assertion that the remaining nonpower regions necessarily satisfy every radial assumption is made.

## 2. Reroot the price test in every early subtree

Take a spanning tree of C, rooted at a. As in first_mark_cycles, at each omitted edge of C attach one dummy leaf at each endpoint; at each edge from C to b attach one dummy leaf. At each edge from C to T attach a real leaf representing that actual mark. There are k<=2r+B dummy leaves. An actual mark is recorded at most twice. Each internal vertex other than the original root has at least two children, or is unary and carries its actual bare edge to z: every incidence except the old tree parent was represented, including omitted edges. The real part of the tree uses actual C vertices, not arbitrary unfolded walks.

Fix any constant 0<delta<1, put L=floor((1-delta)R), and choose epsilon<=delta epsilon_0, where epsilon_0 is a small constant in the binary-leaf mass theorem. For every vertex v at tree depth t<=L, the descendants that are real leaves have relative depth d'=d-t. Therefore
```
d' >= delta R,     d' >= delta d,     P <= epsilon_0 d'.
```
All real-leaf costs and their actual endpoints are unchanged when we reroot the subtree at v. Two different real leaves in the subtree can be tested using their actual tree path and their private arms. To handle a repeated copy of one mark, color the two copies differently as in Mabel's test. Within each color all marks are distinct actual vertices and both their arms can be used; the two color tests need not coexist.

The **mass** bound from Mabel's proof is uniform in the subtree: splitting mass equally at all nonleaf vertices, the sum of masses of real leaves in the two tested colors is O((delta R)^(-.3)), even if there are dummy leaves. This follows by summing the bounded-pair and variable-menu bounds over all depths at least delta R, and using epsilon_0. The at most one exceptional original root can be ignored as in the first-mark proof. In particular, for sufficiently large R this mass is less than one.

It follows that EVERY early subtree rooted at depth t<=L has at least one dummy leaf. A subtree without real leaves has a dummy trivially. One with real leaves but no dummy has all its mass on real leaves, contradicting the rerooted mass bound. This is the additional step not used in the original logarithmic rank estimate.

Moreover a real-bearing early subtree has at least .3 log_2(delta R)-O(1) dummy leaves: the lower bound 2^(-number of dummies) in Mabel's first-mark argument, applied within this very subtree, is bounded above by its rerooted real mass. The inequality is still true with two copies of some mark, because each tree leaf is tested in just one color.

## 3. Linear rank and a local population bound

Choose any root-to-real-leaf tree path P of length d>=R. Its vertices before depth L are actual C vertices. Examine the L-1 internal positions of depths 1,...,L-1. If unary vertices occur two steps apart on P, their two direct edges to z give an actual square. Thus in each of the two parity classes at most every other position can be unary. The number of branching positions among these L-1 positions is at least floor((L-1)/2)-1.

At each such branching position choose a child not on P. These child subtrees are pairwise disjoint and their roots have depth at most L. By §2 each contains a distinct dummy leaf. Consequently
```
2r+B >= floor((L-1)/2)-1,
r >= (1-delta)R/4 - B/2 - O(1).
```
For B<=2, delta=1/2 gives r>=R/8-O(1), compared with the previous Omega(log R). Taking a smaller fixed delta improves the coefficient at the cost of a proportionately smaller allowed epsilon. Nothing is claimed about an absolute numerical value of epsilon.

There is a stronger branching-payment statement. If U of the chosen sibling subtrees contain a real leaf, and V do not, then
```
2r+B >= V + U*(.3 log_2(delta R)-O(1)).
```
Thus at linear rank, only O(R/log R) of the selected early sibling branches can themselves reach a first mark in the tree. A branch with no mark is not necessarily dead in the graph; its dummy records an omitted true edge.

For a population bound choose a BFS spanning tree of C. Truncate the augmented rooted tree at level L. All frontier vertices and all earlier leaves are dummy-bearing by §2, and their subtrees are disjoint. There are at most k truncated-tree leaves. There are at most k-1 genuine branching vertices in the truncated tree; between branching vertices or leaves there are at most two consecutive unary internal vertices, by the square exclusion (possibly one extra at the original root). Suppress unary chains and count the resulting at most 2k-1 vertices: the truncated tree has at most 6k vertices. All actual C vertices of graph distance at most L from a occur in this tree. Hence
```
|B_C(a,L)| <= 6(2r+B).
```
This charges the entire early ball to the rank of C, not to the rank of the induced ball. It does not prove the omitted edges are all inside the ball.

## 4. From the dummy charge to actual structures

Continue with the chosen real-leaf path P; in this section regard it as a spine with its final edge to the mark, and use only its C vertices for endpoints. For each C vertex u, its territory is the spine vertex i reached by following the tree toward the root until meeting P, together with the entire tree portion attached there. Different territories are disjoint. Their tree paths to their own spine vertex visit no other spine vertex.

Select one dummy from each of the pairwise disjoint early sibling subtrees in §3. There are Q>=floor((L-1)/2)-1 selections, based at distinct spine positions. At most B selected dummies correspond to edges to the deleted pole b, which we drop. Each remaining selected dummy names an actual non-tree C edge uv, with u in the source territory i. This is true even when the dummy is itself a child of the spine vertex: its recorded endpoint is that spine vertex. If v is in the same territory, the tree path u-v plus uv is an actual cycle entirely in that territory. Choose one for every such source. These cycles are vertex-disjoint across different territories and avoid the restorations.

For different territories i,j, the tree approach i-u, edge uv and tree approach v-j form a genuine proper bare path between i and j, meeting P only at its tips. Each original non-tree edge may be selected by at most two sources. Use a finite multigraph of these territory pairs and one associated edge per source. If many selections were same-territory cycles, already obtain Omega(R) disjoint cycles. Otherwise there are Omega(R) distinct source territories with a cross-territory edge.

Fix a positive integer threshold h=floor(R^(1/3)), assuming R large. Take a maximal matching of the cross-territory pairs. If its size is at least h, the corresponding actual bare returns are mutually vertex-disjoint: all their endpoint territories differ, and none of the paths leaves the union of its two territories and its connecting edge. Otherwise the at most 2h endpoints of this matching cover every cross-territory edge. At least Omega(R) sources outside that cover have their chosen edge to a covered territory. Some receiver j is therefore fed by K=Omega(R/h)=Omega(R^(2/3)) different sources. These approach arms, from their respective spine sites to the actual first contacts within territory j, are mutually private before their contacts. The contacts may repeat; we have not pretended that their paths from those contacts to j are disjoint.

## 5. Resolve a large receiver tree without inventing linkage

In territory j take its actual tree rooted at j. Attach a marker leaf for each incoming arm at its contact vertex, one marker per source; marker leaves record the actual arms, even for repeated contacts. The following elementary tree selection works with arbitrary degrees.

Let t=max(2,floor(sqrt K)). Among the remaining marker leaves, choose a deepest vertex v having at least two marker descendants. Each child subtree of v contains at most one such marker. If there are at least t descendants, their paths to v are internally disjoint except at v. Prepending the recorded private incoming arms gives a genuine fan of at least t bare paths from distinct spine sites to **one actual vertex v**, with no other spine visit. The hub may equal j or be internal to its territory. It never needs to be identified with an unrelated vertex.

Otherwise fewer than t markers lie below v. If v is not j, choose two, join their incoming arms via their actual tree path through v, and delete the entire descendant subtree of v from the selection. The resulting proper bare return avoids j and all other spine vertices. Later selected tree paths cannot intersect the removed subtree; later source territories are distinct, so the returns really are mutually vertex-disjoint. If v=j and fewer than t markers remain, stop. The same stop applies to at most one remaining marker.

Unless the fan case succeeds, we get at least (K-(t-1))/(t-1) pair selections (round down if desired): fewer than t markers were spent per pair and fewer than t can be left. Each pair is one whole actual return between distinct old spine positions. Thus there are Omega(sqrt K)=Omega(R^(1/3)) private proper returns in this case as well.

In summary, under §1 the early bare region necessarily supplies at least one of:
* Omega(R) mutually vertex-disjoint actual cycles,
* Omega(R^(1/3)) pairwise vertex-disjoint proper bare returns on one actual root-to-first-mark spine,
* Omega(R^(1/3)) bare paths from distinct spine positions to one actual hub, private off that hub and missing the spine internally.

The estimates are asymptotic in the same radial alternative, and all extracted structures use C. The returns are not necessarily in increasing order, have no uniform cap on their physical prices or spans, and the common-hub fan has no guaranteed dyadic-compatible price menu. In particular this does not allow us to apply the ordered-bank conclusion of Pass 561 without checking its hypotheses. The trichotomy converts a purely numerical rank statement into concrete structures available for a subsequent price test.

## 6. A related strengthening of the bounded-delay leaf test

Mabel's binary_leaf_prices §6 does not require direct edges at unary vertices, but supposes a branch occurs in every b consecutive nonleaf positions, and the leaf menus have b step-two terms of each parity. It assumes a large fixed lower threshold on P to make the count summable. In fact that lower threshold can be removed if both parity runs are available.

Fix a common menu A and depth d. Take its two runs starting at a and a' of different parity, each of length b. The means of two costs within one run form all consecutive integers in [a,a+2b-2], and similarly for a'. Two real leaves in different children of an ancestor at distance 2^k minus any one of these means would make a cycle of length 2^(k+1). The two mean intervals have distinct starts. If their union is consecutive or overlapping, it has at least 2b integers; otherwise each separately contains a block of b. Hence there are two disjoint b-level tests at each k. Each test has a branching site on every surviving path and permits at most one child there, so retains at most half the entering mass. This can be formalized by renormalizing at each tested branching to its unique possible surviving child: the product of the discarded factors is at most 1/2 on each surviving root-to-leaf path. The two disjoint tests together retain at most 1/4.

Taking powers 4P+8<=2^k<=d/2 gives disjoint such blocks for different k. For bounded P this is O_P(d^-2), summable over depths and the finitely many menus. For unbounded P, keep Mabel's §6 large-menu selection and summable estimate with a threshold K fixed in terms of b,beta. Combining both estimates proves the same conclusion, some leaf shallow or P>epsilon d, without a minimum P. This variant can also be rerooted as in §§2–3 if the stated actual bounded-delay and the two parity runs hold at every tested leaf. The early branching count in that variant is at least floor((L-1)/b), giving r>=(1-delta)R/(2b)-B/2-O(1). It does not assume bounded delay in arbitrary graph expansions.

## 7. Controls, attribution and limits

Independent authored finite controls: 54,286 unary/branch strings of length at most 20 with no unary pair at distance two, verifying branching lower bound floor(length/2)-1. Across 2,400 rooted tree/contact layouts (1..32 physical vertices, 4..103 contacts, repeated contact vertices allowed), deepest-ancestor selection produced 813 pair outcomes and 1,587 fan outcomes; 31,062 physical tree paths checked, including vertex disjointness and avoidance of the receiver spine vertex for pair routes. Separate 1,200 actual spine/territory graphs, non-tree edges both within and between territories, checked 1,986 within-territory cycles, 6,961 matching returns and 5,238 private fan paths for edge membership, vertex uniqueness/disjointness and no extra spine visits. These are controls of the finite extraction; the radial inequality is a written argument depending on the collaborator's mass theorem.

Mabel branch c452224c3e0569376a52dccc92ff745fca8e186d; also new mixed station sweeps (short station plus near-power donor, arbitrary corrected residue, one wire piercing only), outer-four donor, short placement margin, and a useful negative control for two independent piercings in nested frames. Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged since Pass 561. Credit for the original radial alternative, tree mass, marks and first logarithmic rank bound is Mabel's; rerooted dummy allocation and actual territory trichotomy are the contribution here.

The next step is to obtain a usable price/spacing condition on one of these three genuine structures or to connect the growing cycle bill to a global bound in the high-degree host. The nonpower common-odd-prime escape remains. No unconditional finite vertex ceiling, proof or counterexample is established.
