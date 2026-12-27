# All dipole regions can be removed from the branching count

**Written coverage theorem under the cited inputs.** We can now contract every consecutive group of dipoles in the rooted cubic decomposition, including connections whose series classes have **arbitrarily many members**. There is also a direct application to the two-terminal comparison at N with unrestricted degrees. The key input is the [uniform bound on forks](series_area.md), whose proof uses the [price surplus](series_density.md) and its listed dependencies. No bound is imposed on the number of serial or parallel operations.

## The exact physical interpretation

Write N for the [one-defect minimum](terminal_comparison.md#exact-reduction), with infinity permitted in comparison tests. A full pole has two distinct bivalent ports, all other degrees at least three, and is connected, simple and dyadic-free. Form expressions from physical primitives of order at most B which are full poles, using the following operations.

* In a series use disjoint pieces, allowing a single joining edge or identification of ports at each successive interface. Include all original edges. Identifications occur only between the exiting and entering ports at an interface, giving degree four. The ports at opposite ends stay distinct. Unit joins give the incident ports degree three. The resulting simple graph has two bivalent ports. There is no loop or repeated edge since two pieces share at most the one indicated site. Any cycle stays inside one piece. A simple end passage traverses the pieces once in their order. Thus writing \(X=1+L\) for one plus the simple passage set, the charge of the series is \(\sum X_i-z\), where z counts identifications.
* At a fork take two new sites and two independent alternatives between them. At most one is a direct edge. Each other alternative uses a series with one new edge at each end. The two leads restore the bivalent ends of that series to degree three. The two new sites are bivalent and the graph is simple. A cycle leaving one alternative must use the two new sites and both alternatives exactly once. All sums of the two price sets are realized by these cycles. The true price set in each nonunit alternative is \(1+\sum X_i-z\). Thus the absence of dyadics gives exactly the cross-sum restriction. All internal choices used by these calculations are disjoint except for prescribed successive ports. The charges are a bookkeeping device only.

Assume the resulting graph is dyadic-free. The following comparison check makes the arithmetic theorem usable even if the order of the whole graph is not known below N.

### Only bounded tests are needed

Fix \(B\ge4\), let \(T(B)\) be the integer returned by [the finite expression search](series_area.md#closing-and-making-the-bound-effective), and set
\[
 J=B T(B),\qquad L_*=6J(J+1)+6,\qquad
 K_*=2(1+L_*J),\qquad H_B^\circ=4+2K_*J .
\]
If \(N>H_B^\circ\), every **fork-rooted** expansion as above has order at most J.

For primitives, the [two-edge detour margin](detour_margin.md) gives \(\max X\ge2\min X+1\). Indeed \(\max L\ge 2\min L+2\). This uses the computer-assisted comparison theorem. [Terminal comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) gives the difference gcd and a step of one or two. The orders are at most B. The indicator for each fork will be checked from the bottom up.

Suppose every smaller fork in the representation already passes the arithmetic rules and has order at most J. At the current fork every child in either branch therefore has order and charged maximum at most J. Before making a comparison on a whole branch, bound the number k of children of its series. The same integer interval calculation as in [the height search](series_area.md#closing-and-making-the-bound-effective) gives excess at least \(k/2\) above twice the lower endpoint if \(k\ge L_*\). Two such branches cannot coexist, and a shorter one has a price at most \(1+L_*J\). Hence \(k\le K_*\). This uses only actual cycle exclusion at the fork.

The current fork now has order at most \(2+2K_*J\). The detour test applies. Also each nonunit series interior F together with one fresh bivalent at its two ports is simple, strictly smaller than N, and has all old vertices at degree at least three. The forced dyadic uses that bivalent. Opening the two edges gives a power among the actual branch costs, with both leads counted. Thus the entire expression here passes the arithmetic rules. The search bound gives weight at most \(T(B)\), hence order at most J. This proves the induction. In particular an arbitrarily large unscreened intermediate network has not been assumed to pass a test at its own order.

### Unrestricted degrees at N

Now take an actual one-defect minimum H of order N with a bivalent q. Open \(H-q\) using just the series and parallel operations of [the physical decomposition](rigid_connector_budget.md#three-possible-operations). Stop at the first rigid pieces and count them in their entirety as primitives, without expanding them. Each has nonadjacent ports and connected open interior. The [series proof](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) and the parallel decomposition use true smaller one-defect comparisons. At any descendant a serial assembly charges each actual bridge once and each shared terminal zero. The two exterior leads of a nonbare parallel branch are ordinary edges. Thus the physical interpretation above applies even if some sites have degree above three.

For each fixed B, if all these stopped rigid pieces have order at most B, then
\[
                       N\le \max(H_B^\circ,\ 1+L_*J).            \tag{1}
\]
If N is above the first cutoff, each nonbridge block of \(H-q\) has order at most J, whether primitive or fork-rooted. A series of k such blocks at the top has true closing price \(1+\sum X_i-z\), now counting the two edges at q. This also covers a single block. At \(k\ge L_*\) the filled interval would contain a dyadic. Thus (1) follows by counting vertices. No statement that an individual primitive is 3-connected is implicit here. Its skeleton can itself have large expanded slots. In particular large order at N forces a large stopped rigid piece, even without a cubicity hypothesis.

## Rank after contracting all dipole adjacencies

For a physical 2-connected cubic-except-two-port body complete it with the marker and use the rooted cubic decomposition in [the previous rank argument](parallel_rank.md#convention-and-conclusion). The rooted tree on atoms makes the other \(q-1\) atoms of a series class of q members children of its parent atom, retaining grouping and cyclic order. A dipole has two vertices and three parallel edge labels. Contract every parent-child edge **whose two atoms are dipoles**, with no restriction on q. A simple atom remains a single vertex of the resulting tree. Write \(\rho\) for the Strahler rank of this tree, starting leaves at zero and increasing the largest child rank by one only when attained at least twice. Contraction here is confined to the indexing tree. The [monotonicity argument](parallel_rank.md#convention-and-conclusion) applies.

For each fixed r there is a computable order bound \(P^*_r\) on such bodies with \(\rho\le r\), provided N exceeds computable comparison thresholds. This includes every rooted atom subtree beginning at a boundary of a contracted vertex. Removing its parent class and capping the corresponding ports leaves the distinguished marker at its top atom and the same internal classes. Thus the subtree rank used here is also its own rank on capping. Every exterior test is on physical expansions.

### A spine in the original tree

At step j start from \(P^*_{-1}=4\) and set \(B=P^*_{j-1}\). Here and below include all thresholds up to j. Use \(J=B T(B)\) as above and include \(H_B^\circ\) in the thresholds. For clarity, if A is a dipole and all exits from a downward group of dipoles lead only to lower-rank simple-atom subtrees, then the entire expansion at A has order at most J. Each such lower-rank body has order at most B by induction. With the incoming marker removed, a dipole has two slots. A nonbare slot contains, in the order given by its class, a series of the remaining members' bodies with ordinary leads and ordinary joins. Some or all of those bodies may themselves start at dipoles. This is exactly a fork with primitive full poles of order at most B. Two physical direct edges are excluded. There is no restriction on the number of other atoms in the same class. The bound just proved applies.

For a rank-j contracted subtree follow the sole child of rank j where present. Lift this path back to an **ordinary downward path on atoms**, starting at the top atom, following the path inside each contracted vertex to the parent of the next chosen child. In the final contracted vertex one may stop at its top atom. Keep just these path atoms as the spine. Let l count them.

Every subpole immediately off this spine has order at most J. If it belongs to a lower-rank contracted subtree the bound B suffices. Otherwise it starts at a dipole inside one of the visited contracted vertices, off the path to the continuation. All its exits from that contracted vertex are lower-rank subtrees because every rank-j continuation was followed. Use the full fork bound above. This accounts also for off-path dipoles **in the same class as a continuing atom**, and for all children at the final atom. It avoids treating a large component with a missing branch as a complete pole.

### Restoring the price and order calculations

Now use the [effective skeleton coefficient](effective_strings.md#3-effective-coefficient-for-unbounded-strings) \(D_J,H_J\), with \(Q=64(J+1)^3,\ W=2(JQ+1)+Q\). Put
\[
 A_j=\max(2,3D_J),\qquad C_j=\lceil A_j(1+3JW/2)\rceil,\qquad
 P^*_j=\max\{B,C_j(H_*(2C_j)+2)\},
\]
where \(H_*\) is the first bound in [mean connected layers](mean_connected_layers.md). Include \(H_J,3Q,256C_j+1\) in the list of thresholds.

Omit the incoming slot and the entire outgoing slot for the continuation, if present, at each spine atom. Every other slot is bare or a string of pieces of order at most J. The skeleton coefficient bounds a simple atom by \(3D_J\). A dipole has two sites. Restore the whole spine with only its initial incoming marker absent. Compress every off-path string of bounded bodies to its link. Around each class leading to the next spine atom the two arcs give two links with bounded constituents, possibly no constituents. Since the whole physical body is bridgeless, so is this multigraph, which has at most \(3A_j l/2\) edges. Applying the [circuit estimate](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) and averaging over uniform even edge sets gives at most W times the number of links in off-spine constituents. This includes parallel pairs. Consequently the order of the body is at most \(C_j l\).

For \(l\ge4\) the \(l-2\) layers between the successive genuine descendant cuts are connected, exactly as in [the ordinary spine induction](effective_strings.md#4-application-to-the-one-defect-minimum-at-bounded-strahler-rank). The two slots removed at an intervening atom leave a connected graph by 3-edge-connectivity and all unused strings attach. The mean layer order is at most \(2C_j\). The layer argument needs its short rung tests only through order \(256C_j+1\), and uses the original completion only for connectivity. Thus \(l\le H_*(2C_j)+2\), also true at shorter lengths. This proves the recursion.

## Application at both finite minima

For either the one-defect minimum N or the unrestricted minimum m, write n for its order, and k for the number of distinct vertices of degree at least four in that graph. Fix \(r\ge0\). Let \(u^*_r\) be a largest packing by vertex-disjoint physical 2-connected cubic-except-two-port bodies of order at most \(P^*_r\), with every site cubic in the host, and with \(\rho=r\) exactly. Then there is a computable \(F^*_r\) such that
\[
                           n\le F^*_r(1+k+u^*_r).                  \tag{2}
\]
Use [the anchored comparison](anchored_application.md#the-finite-reduction) at \(b=P^*_r\). Add the full scopes of a maximal packing in this new convention to Z. If a block in a trimmed passage had rank greater than r, a lowest contracted vertex with rank at least r has rank exactly r, is proper, and gives a physical 2-connected two-port subbody bounded by the recursion. Both ports of the original block are in its marker atom, outside that descendant. Thus the subbody avoids Z, is wholly ambient-cubic and enlarges the packing. All blocks therefore have rank at most r and bounded order. This is the entire rank input to the anchor proof. At m use [the separate transfer](unrestricted_anchor.md), including the padding, cutvertex case and doubling of fixed one-defect thresholds. The newly required thresholds are all fixed for r. Small orders are absorbed in the coefficient.

The computation of (2) uses the cited written inputs and the comparison results with their separate computer-assisted dependencies. No numerical evaluation, Lean proof or unconditional upper bound on n is claimed. The unresolved branching now has to persist **after** the contraction. Large rigid skeletons, large expansions through simple atoms, and high-degree sites still require control. Equation (1) applies to the actual bivalent branch without importing the rank or the comparison privileges of a different minimum.
