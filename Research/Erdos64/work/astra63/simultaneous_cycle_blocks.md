# Bounded blocks with simultaneous cycle tests and local label obstructions

31 December 2026 UTC. Written extension of [the bounded-window proof](absolute_window_edges.md). The extra step is a **single common set of real labels** on arbitrarily many copies of one fixed finite region, obtained from sparse projections on every pair of its marked terminals. This also permits a different labeling to be attempted independently on every finite block. There is no minimum-order comparison. The constants below have not been evaluated.

## 1. General statement

Give a finite simple dyadic-free graph a parameter \(\omega\) in a fixed nonempty compact space and give each of its edges a label in a fixed nonempty product of finite alphabets. One-point spaces suffice if no choices are needed. A test for a simple cycle of length j uses the parameter and the multiset of its labels. Require the following.

1. For fixed j the verdict is clopen in the parameter and labels and uses just a fixed finite list of label coordinates.
2. With the same parameter, doubling the multiset of a passing cycle gives a pass at twice the length.
3. There is a finite fixed constant \(C_0\) such that whenever some choice of parameter and labels makes **no** cycle pass, the order is at most \(C_0 d\), where d counts sites of degree below three.

Call a 2-connected subgraph on at least three vertices an obstruction if **every** choice of parameter and edge labels on that subgraph makes at least one cycle pass. No compatibility with a labeling outside it is requested. There are absolute finite B,C depending on the test such that for every finite simple dyadic-free graph G
\[
                        |G|\le C(d+|T|)                          \tag{1}
\]
whenever T is an edge set meeting all obstruction subgraphs of order at most B. Consequently a maximal packing of edge-disjoint such subgraphs has size at least
\((|G|/C-d)/\binom B2\). In particular when d is negligible there are linearly many bounded obstructions, with genuinely independent failed labeling problems. This is a statement about edge-disjoint copies. High vertices may be shared.

A concrete example is a *pair* of tests, with the parameter selecting one. Use lengths strictly between \(D/2\) and \(2D/3\) for a power of two D, or strictly between \(3D/4\) and D. These tests meet condition 3 by [the lower-window bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere) and [the upper-window bound](upper_window.md#2-defect-bound-at-all-degrees). A single forced bounded 2-connected subgraph must contain actual cycles of **both** kinds, with D allowed to vary. In particular each contains a [mixed theta](upper_window.md#3-the-two-ranges-together-without-length-caps).

## 2. Two consequences of the all-length hypothesis

At one fixed parameter an assignment causing no pass in a connected graph of minimum degree two with at most two bivalents is impossible. With no bivalents this is condition 3. With one, identify that bivalent in two disjoint copies. With two, join copies in a chain by single edges between different bivalents on the two sides of each internal copy. The new edges are bridges with arbitrary labels. Every simple cycle lies in one copy and the number of defects stays at most two at arbitrary order, contrary to condition 3. In this paragraph use the same parameter on all copies.

A finite graph H containing **no** obstruction has
\[
                          |H|\le(3C_0+2)d(H).                   \tag{2}
\]
To verify it, use one nontrivial connected component at a time. Use the block tree with a node for every nonbridge block and every bridge, joined to its cut vertices. For block i let \(h_i\) count its cut vertices, \(d_i\) its private vertices of degree below three in H, and \(b_i\) its bivalent sites in the nonbridge case. Set \(b_i=2\) for a bridge. We have \(b_i\le h_i+d_i\); a nonbridge block has \(b_i\ge3\) by the preceding paragraph and order at most \(C_0 b_i\) by condition 3, with its own choice of parameter. For the cut nodes x let \(k_x\ge2\) be their degrees in the block tree. Thus
\[
                    \sum_i(b_i-2)+\sum_x(k_x-2)\le d(H)-2
\]
within this component, using the tree identity. The sum of \(b_i\) on nonbridge blocks is at most \(3d(H)\). Sites outside these blocks are low or are cut nodes of degree at least three in the tree. This proves (2), including isolated vertices separately.

## 3. Repeating the entire map to the deleted sites

It suffices to treat \(T=\varnothing\), since edge deletion only raises d by at most \(2|T|\) and does not create an obstruction subgraph. Suppose (1) fails on a sequence with growing cutoffs and \(d=o(n)\), \(n=|G|\to\infty\); bounded orders would contradict (2).

Use the [same marked law as in the window proof](absolute_window_edges.md#2-the-additional-test-in-the-limit), with Y the deleted sites, \(|Y|=o(n)\), \(F=G-Y\), and A marking sites in F with a neighbor in Y. At a uniform site of F there is a locally finite unimodular limit L of finite mean degree. The degrees in F are uniformly integrable. In L each site has degree at least three counting its possible one mark, and adjoining one fresh vertex z to all marks makes no dyadic. These assertions used only the ordinary dyadic path projections. No labels of the proposed cycle test need be placed in the limit law. There is almost surely no finite obstruction in L, since a fixed finite pattern would be visible in the finite graphs.

**The simultaneous transfer.** Almost surely the following statement holds at every finite 2-connected subgraph U of L with a specified set A' of at least two marked vertices. Suppose that for every different pair from A' the menu of simple path lengths in U between that pair has difference gcd one or two. Then \(U+z\), with z joined to just A', admits a parameter and labels with no passing cycle.

Suppose otherwise. Since these are finite unlabeled patterns, fix one such U with positive probability within a bounded distance of the root. In F we have \(\Omega(n)\) mutually vertex-disjoint copies, by [the uniform integrability argument](absolute_window_edges.md#2-the-additional-test-in-the-limit). Distinguish the sites of U in each copy. Select one actual edge to Y at every A' site in every copy, giving a map \(\phi:A'\to Y\) for each copy.

Build a simple graph on Y joining all different labels which occur together in one of these maps. This graph has **bounded degeneracy**. Indeed fix any set \(Y'\subseteq Y\). For each pair in A' choose just one copy realizing each distinct unordered pair in \(Y'\) for those two positions. The open supports are disjoint across these chosen pairs since any one copy gives at most one pair at the specified positions. The full simple menus in U plus two actual label edges have bounded prices and difference gcd one or two. Every simple projected circuit lifts simultaneously on disjoint interiors. Apply [dyadic-step projection](DyadicStepProjection.md#theorem) with singleton trees. This gives \(O_U(|Y'|)\) pairs. Summing over the fixed number of positions proves the hereditary edge bound, and hence bounded degeneracy.

Each image of \(\phi\) is a clique in this graph, including the singleton case. There are only \(O_U(|Y|)\) nonempty cliques, by choosing their first vertex in a degeneracy order and a subset of its bounded list of later neighbors. At each clique of size at most \(|A'|\) there are at most \(|A'|^{|A'|}\) maps. Thus there are arbitrarily many copies of **one identical map**. No estimate on a list of tuples by a product of unrelated one-pair counts would have sufficed here.

If the image has one vertex, the desired \(U+z\) is an actual subgraph already. Otherwise use q copies of U with this same map and keep their selected edges to the common image, with q a sufficiently large fixed integer. This union is 2-connected. After deletion of an image site all copies are joined by another image site. After deletion of a vertex of a copy the rest of that copy is connected and still meets the common image, and the other copies keep it connected to every surviving site. The order is bounded independently of G.

Try **any** parameter and labeling on this union. Take q larger than the number of patterns of label coordinates on a copy and its selected edges, looking at all coordinates needed for verdicts through length \(2(|U|+1)\). Two copies agree on all these coordinates. Use the labels of the first on \(U+z\), taking the appropriate selected edge label on each formal edge to z. A passing cycle entirely in U transfers directly. One through z with its two marks sent to the same image site transfers to a physical cycle of the very same length. For two different image sites, take the path and the two selected edges in each of the agreeing copies. They form a simple physical cycle of double length. It passes by condition 2 and agreement also on the coordinates for the doubled length. Thus if \(U+z\) were an obstruction, this entire bounded 2-connected union would be an obstruction, impossible eventually. This proves the transfer. It has not assumed that labels chosen in different copies were identical in advance.

## 4. Completing the limit argument

There is no finite component in L, and no finite nonempty side at a single site. Otherwise take a nonbridge end block U whose bivalents except possibly the joint carry marks, exactly as in [the leaf proof](absolute_window_edges.md#3-no-finite-component-and-no-finite-side-at-one-vertex). This block cannot be an obstruction and therefore has at least three bivalents. Choose A' to be its marked bivalents, so there are at least two. No two have a common neighbor by the closure with z. [The spare marked-pair theorem](spare_marked_pair.md) verifies the menu hypothesis of §3 on **all pairs**. But adjoining z at A' gives a graph of minimum degree two with at most two bivalents, including z if needed. It is dyadic-free, and hence an obstruction by §2. This contradicts the transfer.

If there is a mark, use the [same marked component argument](absolute_window_edges.md#4-every-marked-pair-in-the-remaining-marked-component). The marked law is one-ended and 2-connected, every pair of marks admits a finite menu with difference gcd one or two, and there are invariant increasing sets inducing only finite components and exhausting L. For the additional unmarked finite-set test in that argument, any violation supplies a graph with at most two bivalents after pruning, which would have a nonbridge block with at most two bivalents. This would be a finite obstruction in L.

Every finite subgraph of \(L+z\) admits a choice with no passing cycle. Indeed take its finite base subgraph and all its used marks. Include paths witnessing the gcd test between every pair of these marks, taking two marks if necessary. There are infinitely many marks on this event by nearest-site transport. Enclose this finite material in one finite 2-connected U in L. This enclosure uses only 2-connectivity: for each prescribed edge take a cycle containing it and a fixed starting edge, then take the union. In the infinite graph these finite cycles follow by the same two-edge connectivity test, or by subdividing the two edges and using finite disjoint links between the subdivision sites. One path and a path avoiding each individual internal vertex of the first suffice for the finite Menger proof. Section 3 now applies and the resulting choice restricts. Thus each finite exhausting component together with z and its mark incidences has order at most \(C_0\) times one plus its number of internal boundary sites. As in [the averaging proof](absolute_window_edges.md#4-every-marked-pair-in-the-remaining-marked-component), distributing the boundary counts by mass transport contradicts exhaustion in the infinite graph. No measurable or globally consistent assignment of auxiliary edge labels was needed.

There are therefore no marks in the limit. Use [the last unmarked proof](absolute_window_edges.md#5-no-marks) with the coefficient \(3C_0+2\) of (2). All its bounded H comparisons now hold by (2) because H contains no bounded obstruction. A clean small side with its at most two exits after leaf pruning would contain a nonbridge block with at most two bivalents, again a bounded obstruction. These are the only two small-graph uses. The contradiction proves (1).

## 5. A local polynomial obstruction on the same block

Use any of the finite fields in [the series test](absolute_series_quota.md). Add a third parameter choice requiring \(2\deg P_C\ge |C|\), where the labels assigned independently to the edges are series over that field and the cycle precision is its length. The first two parameter choices in §1 ignore all labels. For the third one use [the all-length estimate](absolute_series_quota.md#2-the-argument) and the doubling identity \(P_{2C}=P_C^2\) on repeated multisets. The theorem now supplies a bounded 2-connected subgraph in which

* both physical windows of §1 occur, and
* for **every local assignment** to just its own edges there is a half-degree obstruction.

The polynomial obstruction is in the weak inequality with full-length precision. These assertions are stronger than forcing one short cycle for a labeling already assigned throughout G. This argument does not select the same cycle for different assignments or replace the dyadic-free premise by a finite cap. In particular the existence of such a block alone is not asserted to close the conjecture.

## 6. All characteristic-two fields at once

For the polynomial test in §5, the same bounded block can be required to obstruct assignments over **every field of characteristic two**, with the field itself freely chosen for that block. The all-length combinatorial bound in [the series proof](absolute_series_quota.md#2-the-argument) is uniform over these fields. Only the agreement step in §3 used finite alphabets. We give its replacement.

Fix the finite U and its marks in §3, write \(m=|U|+1\), and take any field and assignment on the union of q copies with the identical map. Suppose each copy tested after the formal addition of z gives a violation \(2\deg P_C\ge |C|\). An internal violation or a same-image closure already works physically. Otherwise thin to copies giving exactly the same simple cycle through z on the abstract graph, of length p with the two different image sites, and the same witnessing index k as follows. Use \(u=1+t\). If \(A_i\) is the product of the series of that cycle in copy i, the violation means that for some
\[
           \lfloor(p-1)/2\rfloor\le k<p,\qquad
                           [u^k]\frac{A_i}{1+u}\ne0 .           \tag{3}
\]
Indeed dividing \(P_C\) by t reduces its degree by one, and the quotient remains congruent to \(A_i/(1+u)\) to precision p since t is a unit at \(u=0\). Its coefficients in that range therefore witness precisely the violation. There are only a bounded number of cycle-index choices in terms of U, independently of the field.

For any two different copies in this list the doubled route is a true cycle with product \(A_iA_j\). If all of these avoided the violation, then
\[
                          [u^{2k+1}]\frac{A_iA_j}{1+u}=0
                              \qquad(i\ne j).
\]
Here \(p-1\le2k+1<2p\). For the diagonal the same entry is **nonzero**, being the square of (3): use
\(A_i^2/(1+u)=(1+u)(A_i/(1+u))^2\).
The matrix has rank at most \(2k+2\), since each entry is a fixed bilinear form on the first \(2k+2\) coefficients of the series \(A_i,A_j\). A diagonal matrix with nonzero diagonal of larger size is impossible. Choose q initially so that some such list has more than \(2m\) members. This proves the replacement. In §4 only statements on finite subgraphs and their restrictions were used, so there is no issue of choosing a field measurably or bounding its cardinality.

All fields here have characteristic two, and the precision is still j, not arbitrary deletion rank. The linear-algebra argument does not require that the labels of two different real copies be the same. It uses their common **physical target map**, supplied before any algebraic assignment.
