# Only unsupported bivalents of the actual terminal core are charged

30 December 2026 UTC. Refinement of [the label cut](label_edge_cut.md). The count concerns sites at which **all** the usable restoration choices are inadequate. In particular two different sides with one edge at either end need no charge when they serve the same site.

## 1. Statement

Use exactly the hypotheses and notation of [the label cut theorem](label_edge_cut.md#1-statement). Let R be the return core in \(U=X-Y\) on x,y. Its vertices are those on actual simple x,y paths, and it is induced. Keep the original d marks including the terminals. Additionally mark any site on R with a component of \(U-V(R)\) attached there containing an original mark. Counting original retained marks too, this costs at most d. Components disjoint from R are irrelevant.

For a still unmarked site r of degree two in R, inspect all its direct Y edges and all its attached components B with their r edges and Y edges. An attached component has just one joint, and reaches Y by the one-defect test. Give r no charge if any of the following holds.

1. It has a direct Y edge.
2. Some such B has at least two r edges or at least two Y edges.
3. There are at least two such B's.

Otherwise there is exactly one B, with one edge on each side. Call r unsupported. Thus **only a cubic r in X** can be unsupported. Its unique direction off R is a bridge lead to a private two-terminal region with one last edge to a specific Y label. Put t equal to the number of unsupported sites. The conclusion of [the label cut](label_edge_cut.md) holds with **t instead of z**. In particular t need count neither internal pockets in an already used arm, nor arms at sites of R with three ordinary directions.

Moreover L may use just an upper bound for simple paths **in R**, in addition to the maximum lengths of the retained arms and their internal paths, as made precise below. Repeated labels are paid as distinct vertices in h, not as individual incidences.

## 2. Work with whole arms

Trim X first. Keep R and the incident Y sites, with all desired edges from R to Y. At a marked site or a site of R-degree at least three one may drop all Y incidences and attached components. At a supported bivalent keep just one direct edge if possible, else one whole side of kind 2, else two whole sides of kind 3. Mark unsupported bases and omit their attached components. Retain the actual labels used, allowing unused labels to stay as isolated sites. This does not increase any order or change K. All unmarked sites have degree at least three in the retained graph, and all its original marks are now on R.

For the path bound \(\mu\) of [the preceding proof](label_edge_cut.md), one may use \(4m^2+2P+2\), where P bounds every simple path within a single retained off-core component, with P zero if there are none. Indeed the block chain in R gives \(4m^2\) by [the vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits), and a simple path in the trimmed nonlabel graph can use at most two off-core components, at its ends. The current reduction uses no control on the orders of those components.

At any successful common fold, two retained sides of kind 3 whose individual ends are leaves together give one connected two-terminal piece. Its base and the folded end both have degree two within the piece. All other sites are full. It is simple and dyadic-free by the success of the fold. Its actual transit menu consists of the separate choices on the two sides. This is the zero-lead case of [the restoration test](label_edge_cut.md#either-one-lead-placement). A whole side of kind 2 is already covered by that test. No new fold is being assumed successful.

## 3. Persistence of both incidences

Use the proof of the label cut estimate **starting after** its operation of marking pockets. In that proof the pocket prohibition is used only for restorations at internal bivalents of bare through cores in the short-strand tests, and on passing to a successful folded subproblem. The tripod test already works with two leaf ends. The end-price donor test also works with two leaf ends. We detail why an unmarked bivalent needing a restoration cannot see just one of the two chosen components of kind 3.

In the small-matching proof, the longest path P' is in R. At a two-foot test with both fresh feet remaining, all proper passages between them substitute in P', so their vertices belong to R. The interior of the tested component retains all its incident edges, apart from the redirection to the folded label. There is no old path label there, by [the removal of bad pairs](label_edge_cut.md#3-the-small-matching-after-new-labels-are-introduced). At a test inside a twenty-site interval the through passages likewise extend to full terminal paths, so again the core lies in R and all interior stars are represented.

At any such tested bivalent r, its old retained arm or pair, if present, is intact when its star is retained. Indeed the open sides meet R nowhere else. When r is off P', each side lies in the same component as r. When r is on P' in the interval test, each side itself supplies a single-foot component at r which is retained on the joint test. These components have no mark and have actual final labels. The two sides are always used together at the **same** successful fold. Thus r has a permitted restoration whenever it was bivalent in R.

If instead r had at least three directions in R, take one not represented on the tested through core. A direct label edge is sufficient. Otherwise this leads into a component attached at r alone in the tested nonapex graph. If that side has no further P' label, it has only its joint outside in the original U, so cannot contain any edge of R. A side with an extra P' label in these tests can arise at a one-fresh-foot component in a short interval. It has an original Y incidence in addition, by the preliminary exclusion of components full away from P'. Hence its folded end has at least two incidences. This proves the required restoration in the small-matching stage.

For every later retained record, all old P' labels beyond the fresh feet are already excluded by the tripod charge. Keep the entire component with its fresh feet, marking all of those feet. Use the **outermost** pair as roots. Its terminal paths extend in R by substitution, since every additional fresh foot lies inside the skipped interval. Its terminal core therefore lies in R. A component hanging off this new terminal core at a joint can contain one of the new marks. In that case charge only the joint as in §1. At an uncharged internal bivalent all other directions are still present. Every off-core component there has just its joint available in U, since no additional original P' site can be reached. Hence an uncharged bivalent had degree two in R, and all its chosen directions are intact. Its required restoration still works after folding. This verifies the same hypotheses with just the small new mark budget and no further t cost. Thus one can use the estimate for one successful apex on that child in the proof for separate labels.

In the middle two-terminal test for a difference gcd, extend paths using the fixed end portions of the chosen proper passage. All these paths extend in R too. Any other contact from that middle component goes only to original labels, by [the two end cores](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test). The same full-star check therefore applies. This covers every use of the condition and proves the refinement.
