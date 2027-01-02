# Charging selected visits off an arbitrary connected exterior

2 January 2027 UTC. **Conditional argument using the named inputs.** Extension of [PassageBill](PassageBill.md). The desired application is a pair of paths between two labels of a many-contact receiver. There may be arbitrarily many additional labels, repeated in many children. Here a connected exterior can be a tree with arbitrarily high degree. It need not be a geodesic. See [the scope audit](#8-scope-audit) and [the subsequent full-name estimate](ExteriorNames.md). Independent review of the analytic inputs remains desirable.

## 1. Statement

Let H be the true one-defect minimum and Y a set of actual boundary sites. Use a family of components Z of \(H-Y\) with full stars, strict individual orders including their used labels \(L_Z\subseteq Y\), and proper-price comparisons
\[
                  p^Z_{xy}\le R d^Z_{xy}\qquad(x\ne y\in L_Z)
\]
for fixed R. Require all labels in Y to belong to an actual connected exterior F, wholly off the interiors of the selected Z. Let \(s=1+|E(F)|\), so \(|Y|\le s\). F is allowed to contain further sites. For each used owner prescribe **any** active subset \(A_Z\subseteq L_Z\) of at least two labels. Use \(k=\sum_Z|A_Z|\), charging repetitions between owners. Let \(M_Z(A_Z)\) denote the minimum tree cost on those names with actual proper minimum weights through Z. Under the same named local, signed, marked and chain inputs as PassageBill,
\[
                    \boxed{\sum_Z M_Z(A_Z)\le C_R(s+k).}             \tag{1}
\]
For a list of j actual proper passages in these owners with disjoint ordinary interiors, using each individual name at most twice per owner, take as active names their endpoints. The total price is \(O_R(s+j)\). Here the edge coloring and leaf-tree bound of PassageBill §1 use **only the active leaves**, and the ratio hypothesis still concerns **all** true pairs in each original owner. In particular when contacts can appear at most twice globally the total is \(O_R(s)\).

We give the changes of proof, including the two places where counting names by coordinate span would be invalid. Each input from A is pinned in [DependencyMap](DependencyMap.md), with the relevant A revisions 74bf048e, d8ef6a4f and 0468e13b. The geometric fixed-visit and signed inputs from M are the same as in [RemoteBlock](RemoteBlock.md). All asymptotic constants here inherit their uniformity qualifications.

## 2. A finite bound for large label lists at bounded price

Consider a family of connected pieces off Y, with assigned incidence edges to Y. Edges are assigned once, ordinary overlaps only at marked sites. Count \(z_i\) marks in a piece, covering every ordinary site with any missing H incidence and the original low site if present. Assume the pieces have strict order including labels, each has at least two names, and every proper passage in each costs at most a fixed J. There is no ratio assumption here. Then
\[
                \sum_i |L_i|\le C_J\big(|Y|+\sum_i z_i\big).          \tag{2}
\]
Indeed keep in each piece just the ordinary hull of the proper passages and all label incidences. By [V877 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/51c46717a1fd13418078003947aadd233839cf0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-877.md), the hull is connected and every omitted component hangs from just one site. Every such component contains an old mark. Otherwise deleting the joint would separate the component in H. Mark the affected joints too, costing at most \(2z_i\) marks altogether.

Every simple ordinary path in the hull has length at most \(4J^2\). Divide the labels into two nonempty groups, merge each group, simplify duplicate incidences and add an edge joining the two new names. This is only a geometric test. It is 2-connected. Deleting a merged end leaves the connected hull and the other name. Deleting an ordinary site leaves each surviving component with a label incidence, by following one of the two sides of a witnessing passage from any surviving site. Every path between the two new names has length at most J. Hence a longest cycle has length at most \(2J\), by the two disjoint approaches to that cycle.

For the elementary quadratic bound on ordinary paths, take a simple path of length b in a 2-connected graph of circumference c. Use chords and, for each component off the path, an ear between its extreme contacts. Each internal position is strictly inside one of the resulting spans by connectivity after deleting that position. For \(b\ge2\) start at the left end and repeatedly choose a span going farthest right among those starting strictly before the previous right end (first choose a span starting at zero). The starts and ends strictly increase, consecutive spans overlap strictly, and nonconsecutive spans have disjoint interiors by greediness. They have private open ears, and these ears form a cycle by joining the first two left ends, each earlier right end to the left end two steps later, and the last two right ends, using the intervening disjoint path portions. Equivalently go out on the odd ears and back on the even ears. A single span closes by the path. The cycle uses every selected ear and each span has length at most c by closing that ear on its own. Thus \(b\le c^2\), also immediate at \(b=1\).

Put the marked sites of the hulls and Y in a common separator T. Every remaining ordinary site keeps its actual outside incidences only to T or to its own unmarked piece. There is a depth-first forest on these unmarked sites of height at most \(4J^2+1\), with all edges joining comparable sites. Here is the physical cost, as in [A SaturatedPairGeometry §§1,3](https://github.com/EvanDashRust/Conjecture-Killers/blob/780a8f715445b8be8958b5f22e436a8c36dfe0ac/Research/Erdos64/work/archimedes/SaturatedPairGeometry.md). Give each edge from a remaining site u into a deletion a weight \(1/(\deg_H(u)-r_u+1)\) at u, with \(r_u=2\) at the actual defect and three elsewhere. Every proper nonempty deletion costs at least one by original minimality. The root subtrees' summed weights are at most \(3|T|\). The child-subtree weights sum to at most the weight of their parent subtree plus three, since only the parent site becomes a new possible source. Thus the total number of sites at bounded height is \(O_J(|T|)\). The union including labels and marks has only linearly many edges, since each strict H-subgraph is 2-degenerate and at order N removing a vertex first adds at most another N edges. The assigned incidences are distinct, proving (2).

For tests with \(z_i\le z_0\) fixed, those above a sufficiently large **constant** number of names thus have summed name count and cardinality \(O_{J,z_0}(s)\). Apply (2) only to this sublist and absorb \(C_J z_0\) per test. In particular no constant bound on the names of a single bounded-price test was assumed.

## 3. Separated classes and bounded depth without coordinate counting

The marked separated-class charge of PassageBill §1, item 3 holds on the exterior F with its size s if the number of **names per class** is bounded by an absolute constant B, even with no arity condition. The DFS subdivision of [M radial_label_clusters §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_label_clusters.md) is unchanged. In each useful unretained subtree there are fewer than \(M_0\) classes and hence at most \(BM_0\) names, along with \(O(D_i)\) ancestor sites. The small-list case has at most \(BM_0\) names as well. The local marked cut is therefore inside its label allowance. Discarding subtrees with too much loss and marking shared sites works as in [A SpineRetention §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/0468e13bf820c5933c33ea22a2af6df7c6ef1ced/Research/Erdos64/work/archimedes/SpineRetention.md). The even-set payment requires only that the exterior connect the original true labels. Thus
\[
                         \sum m_i D_i\ll_{R,B}s+\sum z_i
\]
with the cap ratio in that application in place of R.

Likewise the **greatest-price** part of A SpineRetention §3 works without the geodesic for fixed-depth splits whenever each nontrivial block center used in the induction has boundedly many true names at each singleton projection class. In the bounded-name base one uses the prescribed cut directly. At the large-center step replace its marked estimate by the preceding paragraph. In the small-center step use one dominating child or the two true arms with a short center link. Neither arm requires counting label names by a geodesic distance. The case of one projection class at a block uses its single carrying child. At site centers the center length is zero. Positive routes with shared visits frozen charge to the connected F. This proves the first assertion of (4) there, including the allowance of a fixed number of marks per piece before summing excess damage. We use no vanishing-name assertion.

## 4. Obtain the cuttable pieces

Use [A LabelExpenditure §§2–5](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8ef6a4f7d845eca7cb9eaf2dd68ff13415d1262/Research/Erdos64/work/archimedes/LabelExpenditure.md). Root the ordinary block-site tree, at the defect in the owner containing it. A site is heavy when its descendant tree has at least three incidence edges into Y. The number of rooted leaves of the heavy-site trees is \(O_R(s)\) by A HubDescent §7, as is the sum of the branching degrees. The number of original owners is at most \(3|Y|\) by the deletion weights in §2.

Form the connector-block pieces and whole site pieces as in that proof. Every light child-site subtree at a connector block or at a side block of a site piece has at most two assigned incidences. Thus in the depth-one and depth-two calculations of their greatest prices, the projection class bound in §3 holds with B=2. Connector blocks with more than two gates are already counted in total gate cost. On the other pieces there are at most two gate losses per piece plus the possible defect. The marked supremum charge of §3 at fixed depth therefore sets aside only \(O_R(s)\) pieces of price above a fixed J. On the remaining one- and two-gate pieces apply (2) to set aside also the ones with more than a fixed B' names. There are \(O_R(s)\) of these, allowing the threshold to depend on J. Tests with fewer than two names require neither estimate.

This is all the exceptional-piece counting needed in [A SpineRetention §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/0468e13bf820c5933c33ea22a2af6df7c6ef1ced/Research/Erdos64/work/archimedes/SpineRetention.md#4-place-a-sparse-set-of-cuts-at-block-centers). In particular **we do not need the total arity at these set-aside pieces**. All remaining chain pieces have boundedly many names. The adjacent-window signed payment still works by its bounded-name estimate and the connected F. On bounded windows the whole-owner tree of bounded pair maxima, the one-apex chain payment and the simple power projections on Y in A LabelExpenditure §§4–5 require no ordering of Y. Every counted power has fixed bounded price, and the number of projected edges per price is \(O(|Y|)\) by actual disjoint interiors and strict comparison. Use precisely the cuttable boundaries in A SpineRetention §4, retaining **all** the pieces. This yields \(O_R(s)\) fixed-depth pieces with total shared ordinary gate occurrences \(O_R(s)\).

The pieces with unbounded names are single connector blocks with light hanging directions or distinguished sites with light side blocks. When such a piece is used as the central cell of a panel in PassageBill §4, split at any joining gates first. Prefix and suffix have at most one name each. Every nontrivial block split still has a bounded class size, by the light-child property. Restricting to whole blocks or subtrees cannot put a name at a projection where it had no occurrence. This gives the panel maximum sum (4) there. If the number k of active leaves exceeds s, the number of extra subdivisions and cuts at active branches is \(O(k)\). Use \(s+k\) as the overall size allowance in these estimates.

## 5. Remote block payment with a general exterior

For a branching block in the active tree, use PassageBill §3 unchanged through the trimming of long sides. Price payment for the latter uses F in place of Q. Every nongate projection remaining has at most two incidence edges. The true labels are now on F and may be numerous. All true proper and near-gate caps proved there are unchanged. With k' names on a particular remaining block test, the separated-class inequality of §3 gives
\[
                \sum_{\{B:\ k'\ge3,\ c_B\text{ sufficiently large}\}}
                            k' c_B=O_{R,A}(s+k).
\]
At bounded circumference charge one bounded link per active direction and skip the block test.

There is a necessary modification of the remote-site proof. A count of names in a whole block does not pay their repeated appearances on separate DFS subtrees. Use [RemoteBlock §3](RemoteBlock.md) with the same scale \(D_i=\epsilon c_B\), retained pieces and e useful subtrees. For each such subtree restore **all of its actual contacts on its ancestor path as ordinary marked sites**, with only their edges into that subtree. Keep its true exterior labels on F. It is connected and the total number of new low or marked sites here is \(O_K(D_i)\) per useful subtree. These tests have disjoint edges, and all overlaps are marked. Their proper passages using restored ancestors still lie in the parent block test, with the same cap. Different parent classes keep their separation and the class sizes are at most two.

Write \(k_U\) for the distinct F labels reached by this subtree. The inequality of §3 for the subtrees with at least three names gives
\[
           \sum_{U:k_U\ge3}k_U D_i
             \ll_K s+\sum_i z_i+\sum_i e_iD_i .
\]
Use only sufficiently large D and skip smaller scales as before. Discard those with \(k_U\) above a sufficiently large fixed \(K_1\). Their total D cost is at most \(O_K(s+\sum z_i)+\frac1{10}\sum e_iD_i\). For the rest use the original subtree, **without** the restored ancestors. In RemoteBlock §2 the exterior contacts now consist of one short ancestor path and at most \(K_1\) singletons. Its rail-cut proof works verbatim, giving one bin per singleton in place of the second short path. The remote point is far from every contact. Closing the resulting fixed-visit records uses F, only one tree connector in each visited ancestor piece and the same bridge count. The extra one-tenth loss is absorbed along with the retained-piece cost. The final small-list payment uses the displayed whole-block \(k'c_B\) sum. This proves (3) of PassageBill with the additive \(O_{R,A,\epsilon}(s+k)\).

## 6. Conclusion

Choose the active incidence tree in PassageBill §2 using just \(A_Z\). The direction bounds and the numerical minimum-tree comparison use only its leaves. Equation (2) there about distances with labels restored still uses **all** labels, on which the hypothesis was imposed. The cuttable analysis in §4 and branch estimate in §5 now supply all inputs for the panel grouping, the three-portal estimate and the final absorption, with F in place of Q and \(s+k\) for the additive bound. A circuit crossing two positions in an exterior tree uses genuine fixed edges. The tree need only be connected and disjoint from ordinary variable supports. No circuit is measured by an artificial geodesic coordinate. This proves (1).

The price conclusion for a passage list follows by taking just its required labels, with \(k\le2j\). Separate use of many different lists does not license summing their prices. In particular this theorem does not control a traffic count of alternatives at the same contacts.

## 7. Application to one actual high-only region

Assume (1). Keep a strict connected full-star open test U with true boundary L, all proper prices at least D. For every distinct pair of L assume an actual exterior path of cost at most h missing U internally. This is a short **length** assumption, stronger than a small signed debt alone. Fix R first and take \(D\to\infty,\ h=o(D)\). At any actual pair x,y take a shortest proper path Q of length d and any other proper path P at that pair. Then the total price of P spent in children off the open Q whose every true pair has ratio at most R is \(O_R(d)\), with no dependence on the number of old labels.

Indeed use just the moderate children visited by P. The j visits have disjoint open parts and ends on Q, with \(j\le d\) by simplicity. Each child keeps its full contact list in \(Y=L\cup V(Q)\). Omit from Y any unused old names off Q. This cannot change the selected components since they have no such incidence. Include the endpoints of the visits as active names. Of the r distinct used old names off Q, assign each to one selected child where used, making it active there too. Thus \(k\le2d+r\). Join Q to these old names by one actual exterior path from x to each. Their union with Q is connected, misses every selected ordinary child and costs at most \(d+hr\). We need no disjointness between these fixed paths. Write M for the summed active tree cost. By (1),
\[
                        M\le C_R(1+3d+(h+1)r).
\]

An assigned name is near if in its assigned child it has a proper path of price below \(D/4\) to a Q site. That site is internal on Q by the old minimum. Two such chosen sites for distinct names have separation at least \(D/2\). Otherwise join the two approaches along Q and erase loops to get a shorter old proper path, with no old label internally. Hence there are at most \(1+2d/D\) near names. Any edge of the numerical tree incident to a remaining assigned name costs at least \(D/4\). For an edge to another old name this follows directly from D. Charging each edge at most twice gives
\[
                          r\le 1+2d/D+8M/D .
\]
Absorb \(8 C_R(h+1)/D\) when at most one half. Since \(d\ge D\), this gives \(M=O_R(d)\) and the matching argument gives the claim. In particular if \(|P|/d\) diverges then almost all of its price is in children with their own high-ratio pairs. Edges of P wholly on Q cost at most d. A high-ratio pair can have a small minimum and need not be the traversed pair.

This uses a region already above the hole. A least high passage in a parent admitting lows need not be shortest there. Transfer to a descendant or use the actual fixed approaches before invoking this statement. No claim of a preserved minimum for another generation is made.

## 8. Scope audit

* Every ordinary overlap in (2) is marked before DFS. Removing the marks as ordinary sites leaves disjoint true components with all edges to the separator or within their own tree. If only low sites, rather than all missing-incidence sites, are marked in this specific count, the deletion weight argument can fail.
* In §3 the arity condition on an unretained DFS subtree is supplied by its bounded number of classes **times the bound on the names per class**. Bounded classes alone would not suffice. In §4 the pieces of bounded depth with a large list have only light child projections. No application to an arbitrary large projection class is made.
* The extra vertices restored in §5 are real ancestor sites, never identified. Only edges into the one tested subtree are restored. With these choices no edge belongs to two restored tests. Mark each restored occurrence separately, even when the same ancestor is used many times. This accounts for the term proportional to \(\sum e_iD_i\) **before** selecting the large threshold \(K_1\).
* The physical exterior size in §7 charges a distinct old label only once, while the active tree estimate charges an occurrence in one chosen owner. Full charge of all occurrences is proved separately in ExteriorNames.
* [Finite controls](check_exterior.py) check the two-connectivity and pricing used for the bounded-hull bound, greedy spans including coincident joints and exact near/far arithmetic. They do not certify the analytic imports or provide numerical values of the thresholds.
