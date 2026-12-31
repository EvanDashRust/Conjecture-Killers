# Two real exits at distant incidences of one logical path

31 December 2026 UTC. This is the first part of a width-independent signed price argument. It modifies the [one-joint geometry](width_distance_power.md#3-finding-private-pieces-with-two-low-cost-omissions). We cut only returns on the starting path. A large number of edges incident with the cut is permitted. The order comparisons are strictly below the one-defect minimum N.

## 1. A local test inside one rigid opening

Take a heavy rigid opening in an ordinary derivation below N. In this note p is the maximum terminal price of the original raw, which may be an ancestor of this opening. Put
\[
 S=2^{\beta\sqrt{\log_2 p}},\quad T=\lfloor p/S^2\rfloor,\quad
 D=\lfloor p/S^{40}\rfloor,\quad
 A=\lceil p/S^{100}\rceil,\quad B=\lceil p/S^{160}\rceil .
\]
Fix a sufficiently small \(\beta>0\) as in [the expansion](signed_geodesic_expansion.md#2-parameters-and-the-local-partition). The numerical estimates here use only \(S\to\infty,\ S^{O(1)}=p^{o(1)}\). Write \(r=\lfloor\delta D\rfloor\) for a sufficiently small **fixed** positive \(\delta\), to be chosen in [the tile argument](signed_jump_tiles.md).

Work in a connected logical subgraph G within the opening without its marker. Retain whole slots on every edge. At most six logical sites are missing an incidence of the original simple 3-connected skeleton R. Give G two distinct terminals with actual true maximum \(p_G\le p\). Every simple logical path in G costs at most \(20p\) at true slot maxima, by the [ten-cycle charge](signed_geodesic_expansion.md#2-parameters-and-the-local-partition) in the original opening. This holds also when the measured path need not extend to the prescribed terminals in G.

Take P a shortest terminal path measured in **unweighted logical steps**, of length m. Use \(f\) equal to logical distance in G from its first end. It rises by one per P step and is 1-Lipschitz on every logical edge of G. In this note suppose \(m\ge p/S^{20}\). Thus G contains many sites. A coordinate or span on P refers to its logical order. A large price is always a claim about a true physical path.

## 2. Localizing contacts at the cost of a small set of sites

There is a set Z of \(O(S^{900})\) logical sites including the two terminals of P and the initially damaged sites, such that every proper P-ear avoiding Z has f-diameter at most \(10B\). Indeed a packing of disjoint P-ears of length at least B costs \(O((1+20p/B)^3)\). Disjoint closed intervals can be installed on P simultaneously. Stab the intervals by that many sites, then use a monotone subsequence across a stabbing position, with at most one exceptional hit at its endpoint. This is the [two-order traversal](deep_stem_cut.md#1-two-packing-facts).

Apply the [long-excursion cut](width_distance_power.md#2-the-cut-for-long-excursions) using successive B-site bins, with a possible shorter last bin. Between nonadjacent bins apply vertex Menger with the two sets of contact sites. In the union of each consecutive pair of bins take the transversal for returns containing a site of f-distance greater than B from their height range, omitting all other P sites in that test. Its size is at most twice the long-ear packing by the marked A-path theorem, since a path through the marked sites always contains such a proper ear by trimming. This gives total \(O((1+20p/B)^5)=O(S^{800})\) before the fixed additions. The larger exponent allows rounding. No cut is being taken to hit arbitrary long paths confined in f height.

Call P sites outside Z fresh. Each component U of \(G-(P\cup Z)\) touching a fresh site has all its fresh contacts within a single P interval of length at most \(10B\). Consider only these U. Include the incidences to all fresh contacts, without any edges among contacts. Let \(K_U\) be the union of all proper passages between different fresh contacts, taking the single fresh site alone if there is just one. This core includes every fresh contact and, in the multiple-contact case, every edge to one. Its open sites all have f within \(20B\) of every fresh contact of U. A component remaining in U off the core has a unique attachment t to the core, by the [return-core property](r2.md#the-return-core-and-a-separator-lemma). With one fresh contact this means the entire U has just that joint and its incidences to Z.

Put aside any U having a fresh-to-fresh proper passage of true maximum above A. All fresh P contacts of **all** these components together number \(O((1+p/A)(1+B))=O(p/S^{60})\). For each such U select the P span of a witnessing passage. Take a maximal subfamily with disjoint closed spans. Its size is at most \(p/A\) by simultaneous substitution. Every contact of any omitted U of this class lies within \(20B\) of the span of some selected witness, using intersection of spans and the fresh-contact diameter bound. We will count all these P sites among the possible tile losses.

## 3. What can be missing at an ordinary joint

In every other U, take a hanging component W off \(K_U\), with joint t. All its neighbors in R besides t are in Z and there are at least two of them, since all open stars are present and the rest of P is large. Restore W with all its internal and incident slots, including those to t, and no edges among contacts. Identify its Z contacts to one site. A duplicate or a new dyadic lifts to a true passage of power price between different Z labels, with a possible visit to t.

Mark every joint with any such failed identification. There are \(O(|Z|^2\log(2p))\) different marked joints. Indeed choose only one failure at each such site, including at a repeated P joint. Their open portions including any t visits are private off Z. Equal label pair and power give a dyadic by doubling, and each individual price is at most \(20p\) by logical projection. At these marked joints we may omit **all** hanging components, retaining the joints and charging at most one missing star per joint.

Every other W sees exactly two Z labels y,z, with one physical incidence to each. At t it has one or two physical incidences. Otherwise the successful fold would give a smaller one-defect graph, pruning a possible leaf at t when the merged vertex is full. In particular the incidences at y,z each use exactly one logical edge. At t there are one or two logical edges. These are the [successful chamber conditions](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening). We use only the degree conclusion of the identification.

Call an unmarked joint relevant if some W there has an exit y satisfying
\[
                             |f(y)-f(t)|\ge r .                  \tag{1}
\]
Direct edges from a core or a P site to Z cannot satisfy this inequality. Choose **one** such W and one such y at each relevant joint. Its other exit is z, which may be near or far. If a P site t occurs in several cores, keep one such choice over all its occurrences. Apart from a possible mark at t, every other omitted incidence at a retained relevant joint will be handled in [the next note](signed_jump_tiles.md). This choice does not delete any actual contacts in the graph.

## 4. Private short entrances

Take the union K of the remaining cores, with fresh P sites included, but no edges of P. Take a maximum number of vertex-disjoint paths in K from fresh P sites to relevant joints. Allow paths of length zero. Trim each at its last P visit. Its start x is a fresh P site. A nontrivial path lies in the core with its joint t, and a zero path at a P joint is assigned the component chosen at that joint. Minimize the total **true maximum bill** of these paths keeping those starts, ends and pairing and disallowing other P visits. Here an edge is weighted by its slot maximum. The paths still have distinct starts and joints and their open supports never meet the chosen W's.

Every retained entrance has bill at most \(2A\). For the proof let C be a selected nontrivial path from x to t of greater cost, and call a site shallow on C if its prefix from x has bill at most A. The joint t lies on a proper fresh-to-fresh passage Q in that core of bill at most A. Follow Q from t toward an endpoint. Until the first hit on a shallow site of C it cannot meet P or any other selected path. Otherwise stop at the first such encounter, and use the last preceding C site. It is deep. From x take C to that last site, then Q to the encounter, and then the other entrance backwards to its own start if needed. This is a proper fresh-to-fresh passage through U costing more than A, impossible. An encounter with x itself is already a shallow hit. In particular a first shallow hit must exist on the way to the endpoint. Use C to that hit and Q back to t. These two portions meet only there since the Q portion had no earlier shallow C visit. The new path costs at most \(2A\), misses the other paths and makes no intermediate P visit, contradicting minimality.

This argument permits unbounded degree and arbitrary intersections of the initial Q with other choices. In particular it does not assert that any arbitrary path from a fresh contact to a core vertex can be extended to a proper through passage.

## 5. A long two-terminal test within W

For each selected entrance retain its W, its joint t and exits y,z from §3. Define a logical graph J as follows.

* If exactly one logical incidence from t enters W, let u be its inner neighbor and take \(J=W\).
* Otherwise take \(J=W+t\) with both incidences to t, and \(u=t\).

Let v and w be the inner neighbors of y and z respectively. The graph J is 2-connected, with at most the three sites u,v,w missing R incidences. These three sites are distinct. Here are details. Its order grows by (1). In the one-incidence case two coincident terminal sites would allow deleting their common site and the remaining exit contact to isolate the rest of W. In the two-incidence case v and w cannot coincide since deleting that common site and t would isolate the rest. At a possible cutvertex of J each component after the deletion requires at least two of the three terminal roles u,v,w to survive in that component. With at most one, deleting that cutvertex and the one available exterior contact would isolate it in R. When this latter role is t itself, delete t as the other site. A component consisting of t alone is impossible since t has two different inner neighbors. These requirements cannot hold in two components at once. The logical interiors are full, and expanding the slots preserves 2-connectivity by the [shore calculation](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge).

Let \(q_y,q_z\) be the **maximum physical prices inside J** from u to v and w respectively. The approach from x to t and any lead from t to u, and the two exit slots to y,z, are **outside** those prices. Write \(R_x=|f(y)-f(x)|\), so \(R_x\ge r-20B\). The u,v distance \(m_J\) in J satisfies
\[
                         m_J\ge R_x-2A-2 .
\]
The [sparse logical detour theorem](sparse_logical_detour.md) at the three possible damaged sites consequently gives \(q_y/R_x\to\infty\), uniformly on these records. Both q's are at most \(20p\) by the absolute path bill, whether or not an individual chosen exit has yet been used on a terminal route.

There is a fixed large \(C_2\) with these alternatives for the u,v turn.

1. If \(q_y\le C_2 T\), keep its whole menu as an independent term. It has unit difference, linear excess cardinality at \(q_y\) and \(q_y-(2+\gamma)d_y\ge c_1q_y\) for an absolute \(c_1>0\) and all sufficiently small fixed positive \(\gamma\), where \(d_y\) denotes its physical minimum. These follow from [unit variation](spare_unit.md), [linear counting](linear_terminal_unbounded.md) and [the damaged margin](damaged_margin.md), since \(q_y\to\infty\).
2. If \(q_y>C_2 T,\ q_z\le T\), the physical circumference of J is at most \(2q_z\) by the disjoint u,w approaches to any cycle. Thus [linear omission](linear_omission.md#1-statement) provides a true interval \([a,b]\) of excess at least \(c_1 q_y\) after choosing \(C_2\) large enough and decreasing \(c_1\). Keep that interval directly. It satisfies \(b-(2+\gamma)a\ge c_1 q_y/2\) at sufficiently small \(\gamma\).
3. Otherwise \(q_y>C_2T,\ q_z>T\). In this case the u,v test is proposed for a recursive call inside the **same** R, with all its price options. It has just three possible damaged sites and its logical distance is at least \(R_x-2A-2\).

We call alternatives 1 and 2 paid and alternative 3 recursive. The terminology applies to this chosen arm separately. Its actual use means going along the entrance, its optional t,u slot, one u,v path and the v,y slot. An unused exit z is never visited. Different arms in the list meet only at their Z labels. A route through the other exit uses the same entrance and the u,w test instead.

## 6. Reserving a second large price for a maximum comparison

Discard at most \(O(|Z|^2)\) records from the maximum linkage of §4 so that every remaining recursive record has this property:
\[
                    p_G\ge q_y+T .                              \tag{2}
\]
This is a maximum comparison alone. There is no requirement to retain the same auxiliary traversal on the eventual priced path.

Group recursive records by **ordered** pair y,z. When one or both are on P, subdivide the starts by the open components of P with those sites removed. Starts x are outside Z and so cannot equal any such site. Except for the first and last two starts in each resulting list, use these constructions.

* If y is off P, take this arm and the y arm of one other record with the same labels. They replace the interval between the two starts through y.
* If y is on P and z is off P, replace the x,y interval by the indicated y arm. On the side of x away from y, take two other records to z. Their start interval is disjoint from the x,y interval. Replace it by the two z arms via z.
* If both are on P, take the y arm here and a z arm of another start. When x lies between the labels, take the other start toward z, giving disjoint intervals. When both labels are on the same side, take the other start so the order of the two starts agrees with that of their assigned labels, in the original P order. The two intervals strictly interlace. Use both jumps, reversing the middle P portion.

The used proper passages are disjoint except for the indicated joins. The two occurrence tests chosen for (2) have maxima \(q_y\) and greater than T, with real private slots. In the second construction both auxiliary z tests exceed T. This proves (2) by simultaneous realization, without charging any label twice on one path. Finally for every off-P y represented only once among **all** remaining designated y's drop its single record, at cost at most \(|Z|\). All drops are recorded only for restoring later regions. The original maximum linkage and the separate comparison paths remain valid.
