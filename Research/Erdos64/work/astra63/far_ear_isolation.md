# Isolating disjoint long ears and reducing to two ordinary contacts

31 December 2026 UTC. Consequence of [three-tip traversal](three_tip_path.md) for the setup of [width and distance](width_distance_power.md#2-the-cut-for-long-excursions), with the weaker contrary bound \(L\le d^{2-\epsilon}\), \(0<\epsilon<1\). All lengths in this note are logical unless otherwise stated.

## 1. A subcubic forest of ears

Take any family of pairwise vertex-disjoint P-ears of length at least \(\rho d\), with \(\rho>0\) fixed. There is a set \(S_1\) of \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\) vertices off P such that, outside as many discarded ears, all the open ears lie in **different connected components** of \(G-(P\cup S_1)\). The surviving ears avoid the set.

Start with these paths as a forest. Repeatedly join two different current trees by an actual path off P from a degree-two vertex of one to a degree-two vertex of the other, missing the forest internally. Stop at maximality. No degree exceeds three. Each merging operation creates exactly two branch sites. P vertices are leaves, and all leaves are original P vertices. The interior of every original ear is still a path of this tree, though it may contain many branch sites.

We show that each tree containing \(k\ge2\) original ears supplies at least \(c k\) vertex-disjoint resources of three P tips of the kind in [the traversal theorem](three_tip_path.md#1-statement), with every permitted turn of length at least \(\rho d/2\). Temporarily contract each original ear in this tree to a node, and suppress all unmarked degree-two sites. The result is a tree W with k marked nodes, each representing a full ear, all leaves marked, and every unmarked node trivalent.


Let a be the number of leaves of W. Each such original ear has a single outside joint. Its farther P tip is at distance at least \(\rho d/2\) from this joint. If \(a\ge k/20\) and \(a\ge3\), work in the **uncontracted** subcubic tree spanned by these chosen tips. Group a linear number of them into triples with vertex-disjoint connecting subtrees. For instance root at an internal vertex, take a deepest rooted subtree with at least three surviving designated leaves, use three, and remove that subtree. At most six designated leaves are removed at a step since there are at most three children, each with at most two. Continue until at most two remain. Each chosen pair in a triple uses both of its long terminal portions. No other P site can occur internally on a path in the tree.

Otherwise, if a is two there are only marked nodes on a path and we can pair adjacent ones. If \(a<k/20\), at most \(2a-2\) nodes of W are not bivalent, by the tree degree sum. The bivalent nodes, all marked, therefore occupy at most \(2a-3\) paths after removing the nonbivalent ones. Pair adjacent nodes in each path to obtain a linear number of disjoint pairs. For each adjacent pair in W use both tips of the first ear and the farther tip of the other from their joining path in the original tree. The first two alone are at distance at least \(\rho d\). Either with the third uses its terminal portion of length at least \(\rho d/2\). These resources are disjoint in the original graph since the pairs were node-disjoint and all connecting paths project onto the indicated single edges.

The total number of ears in nonsingleton trees is thus \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\) by the traversal theorem and the upper bound L, using for instance exponent \(1-\epsilon/4\) there. Use all branch sites of the forest as \(S_1\). There were at most as many merges as ears in nonsingleton trees. Two untouched ears in the same remaining off-P component would give a path between different trees missing the branch sites, hence a further merge by taking one transition between trees. This proves §1.


## 2. A fixed-height witness and two entrances

Assume now that there are \(\Omega(d)\) disjoint P-ears each with a vertex v of coordinate at distance at least \(\rho d\) from one of its P ends, where \(f(v)=\operatorname{dist}_G(s,v)\) and P is the logical geodesic of length d. We may assume \(0<\rho<1\). First take a set \(S_0\) of \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\) sites hitting all P-ears between any two nonadjacent intervals of a fixed partition of P into intervals of diameter below \(\rho d/20\), of nearly equal lengths. Use [Menger between separated intervals](shortest_route_escapes.md#4-ear-cuts-and-true-rung-combinations) and the same two-order bound as there. This step only handles separated **ends**. Omit all paths meeting \(S_0\). Endpoints of each remaining ear differ by at most \(\rho d/8\) for large d. Its indicated far site is internal.

Apply §1 and omit the indicated losses. Write U for the different open components off \(P\cup S_0\cup S_1\) containing the surviving ears. Omit also the \(o(d)\) components containing original damage. Every P contact of such a U outside \(S_0\) is within \(\rho d/8\) of the indicated initial endpoint by connectivity and the first cut. Thus all are at f-distance at least \(\rho d/2\) from v.

In each U call a site high if its f-coordinate differs by at least \(3\rho d/4\) from the chosen initial endpoint. Greedily use any three internally disjoint paths in one U from **any high site** to three different P sites outside \(S_0\) not yet used, with interiors in U, taking at most one triple per U. Each gives a three-tip resource with all pair prices at least \(\rho d\). Thus only \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\) can be taken. Add their P sites to the cut and omit their U's along with any other listed ears touching the new cut. The full cut S is still \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\). There are still linearly many uncut ears.



In a remaining U retain its contacts \(C\subset P-S\) and all incidences from U to C, with no P edge. Use the core J consisting of all paths between two different members of C having open interior in U, and C itself. Each connected piece off this core attaches at one joint, for example by adjoining a fresh vertex adjacent to all of C and taking the block containing it. Every nonempty subset of \(J-C\) has at least two outside neighbors in J: a path of the indicated kind through any one of its vertices must enter and leave at different sites.

All high sites of \(J-C\) belong to open sets with just two outside neighbors in J and disjoint from C. Indeed this follows by vertex Menger from the absence of a third fan, allowing the cut to use a contact but never its origin. The maximal such open sets are disjoint and nonadjacent. Two intersecting sets would have union with at most two neighbors by submodularity of the exterior-neighbor count and the lower bound two on their intersection. Two disjoint but adjacent sets would also have union with at most two neighbors, since each loses at least one neighbor to the other's interior. A maximal set can have separate components; each touches both of its two neighbors.

Take the component of such a maximal set containing v, and add every part off J attached at one of its sites. Call the resulting open side D, with the two ordinary contacts a,b. Its only other possible exterior neighbors in the original completion are in S. Neither a nor b can be a high site, since such sites are in the disjoint nonadjacent maximal open sets and all C sites are low. In particular
\[
                |f(v)-f(a)|,\ |f(v)-f(b)|\ \ge\ \rho d/4 .
\]
The designated ear traverses D properly from a to b. Its portions before and after that visit connect them disjointly to its P ends. Use their true slots at any fixed prices. These portions can be empty, and have no contact with S. There is a different U for every selected D. By 3-connectivity at least one additional S contact is present. Every open site in D retains its entire original star on restoring its actual contact incidences.


## 3. A simultaneous family of individual high-label comparisons

Use all real slots of each D and those to a,b and its actual S contacts, with no edges between contacts. Merge its S contacts to one label y **locally**. A duplicate or forbidden cycle opens to a power path between different S contacts, possibly through a and b. These witnesses have private interiors off S even when an ordinary contact is a P site, since then it is one of the distinct designated ear tips. By the fixed-power projection of [the one-joint proof](width_distance_power.md#3-finding-private-pieces-with-two-low-cost-omissions), the assumption \(\log(2+B)=d^{o(1)}\) on individual slot prices bounds total failures by \(O(|S|\log(2+LB))=o(d)\). Work at successful individual mergers.

If the physical degree of the new terminal y is at most two, the proper a,b passage graph omitting the S incidences has only bounded damage. It contains a passage through v costing at least \(\rho d/2\), and its true price menu has linear cardinality and a unit change by the tests of [the one-joint proof §4](width_distance_power.md#4-both-real-exit-choices). Only \(o(d)\) designated ears can have this property. Indeed their contact spans on P have overlap at most \(O_\rho(d^{1-\epsilon/2})\) by the two-order traversal across one common cut point. A linear list would therefore supply arbitrarily many disjoint spans, giving independent such menus on one true terminal path, against the list bound.

In the other case both a and b have physical degree at most two on this side by the one-defect comparison, pruning the other one if a leaf. The folded comparisons from either to y therefore have bounded damage on dropping the other. These give genuine **unions** of proper menus at the many possible destinations. Selecting a specified one of those destinations still needs a separate argument. No pair of different projected choices is inserted at a common merged site on P.


The [two-cut script](check_far_ear_isolation.py) and [receipt](check_far_ear_isolation.txt) check maximal-core sides and their restored neighbors in 3,000 small connected graphs. The tests do not certify the packing or asymptotic counts.
