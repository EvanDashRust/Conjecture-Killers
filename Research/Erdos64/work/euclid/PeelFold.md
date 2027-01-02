# Three colors without degree slack, and a two-core comparison

2 January 2027 UTC. A finite strengthening of [Vivian 918](https://github.com/EvanDashRust/Conjecture-Killers/blob/93914552e80d852a3f8c76346b6177782f0f52dc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-918.md). The guard on high-degree adjacency is unnecessary for this particular fold. A separate peeling estimate distinguishes genuine cyclic branches from singly attached trees.

## 1. Use the whole conflict graph

Let Z be a connected ordinary test on at least two vertices with actual incidences to labels M, with no label-label edges, a simple dyadic-free graph at strict closed order below N. Retain any given partition of the labels into m classes. Promote the z ordinary sites of degree below three separately as in Pass 918, omitting all edges between the resulting names. Each still ordinary site has at least one nonfoldable neighbor, ordinary or promoted. When it has just one and all its foldable neighbors are in the same class, choose exactly one pair of distinct such neighbors to be given different colors.

The entire constraint graph on the original labels is 2-degenerate. Each chosen pair has a genuine two-edge path through the selecting site. No other pair was selected at that same site. All selected middle vertices are different, ordinary and outside the label set. Even a repeated pair from two such sites would give a square. Every simple dyadic cycle in the projection would therefore lift at multiplier two. The projection is simple, dyadic-free and of order below N. Every nonempty subgraph has a vertex of degree at most two by the numerical minimum. This proves the claim, also for an original label with arbitrarily many incident edges in Z. **Neither a high-high edge restriction nor an outside incidence guard is needed.**

Three-color the constraint graph and merge labels only inside a common class and color. At any site with two or more nonfoldable neighbors at least one foldable incident neighbor survives when needed; with just one nonfoldable neighbor at least two survive. Thus all remaining ordinary degrees are at least three. Empty ordinary outputs and names with no remaining neighbor supply no comparison and are not counted as used.

### Repair and price

If the number of used pre-merge names is at least three, refine the grouping only until at least three names remain. There are then at most \(\max(3,3m+z)\) names. Three names get a triangle. Four get a triangle with the fourth joined by a single edge to one triangle vertex. The latter fourth name has final degree at least two and is the only possible bivalent. For \(k'\ge5\) names use the disjoint odd cycles of sizes 3,5,7 summing to \(k'\), as in Pass 918. These graphs on the names alone are dyadic-free. None requires a new vertex. The retained graph has strict order and satisfies the one-defect degree rule.

Consequently a forced dyadic must split into j genuine ordinary passages with private interiors and h actual added edges, where
\[
                       j\ge1,\qquad j+h\le k',\qquad
                           \sum p_i+h=2^\ell,\quad\ell\ge2 .
\]
Two different names have disjoint sets of old preimages. A single return at one name must have different true ends, or it was already a cycle. This is exactly the witness convention of Pass 918 with its promotion qualifications. No folding of a promoted name is licensed. A witness can be uninformative: two different color neighbors of one site already close to four with two edges of a triangle whenever the names lie on that triangle.

## 2. All discarded tree sites have a linear payment

Return to the actual ordinary graph before promotion. Write t for the number of true labels, z for the number of ordinary sites below degree three. In the ordinary-only graph take the two-core, by iteratively deleting vertices of current degree at most one. The number of removed ordinary vertices is at most
\[
                                 60(t+z).                         \tag{1}
\]
This estimate works for a disjoint family of nonadjacent open tests with labels in one pool, using the **size of the pool once** for t and summing the ordinary losses. Use an actual dyadic-free simple host and assume only that the number of labels is strictly below N. In this section degree at an ordinary site counts its original retained incidences, including to the labels.

Indeed the removed parts form trees attached by at most one edge each to the retained core. An internal cycle, or a path joining two such attachments even to the same retained vertex, would survive the deletion. Measure the degree of each removed site using just the original ordinary edges, including any one edge into the core.

Every site of ordinary degree zero or one either is charged in z or sees two distinct labels. Select two incidences at each site of the second kind. By the same two-step projection there are at most \(2t\) such sites. Let \(b\le z+2t\) count the sites of ordinary degree below two. The number of sites of ordinary degree at least three is at most b by summing ordinary degrees in each tree, with its possible exit. There are at most b trees. The number of maximal strings of ordinary-degree-two sites is at most \(3b\): suppress the degree-two vertices, counting a distinct leaf at each possible core exit. The resulting forests have at most \(3b\) vertices. This includes a single string between a leaf and the core.

Cut each string at its sites charged in z. This leaves at most \(3b+z\) strings, at each position of which there is at least one real label incidence. Divide each from one end into disjoint triples, leaving at most two uncovered positions. Select any one label at the first and third site of a triple. Equal labels already give a four-cycle. The resulting four-edge paths between different labels have disjoint interiors. A repeated unordered pair gives an eight-cycle, and any dyadic cycle in their simple projection lifts at multiplier four. Thus there are at most \(2t\) triples. The full count is at most
\[
                      2b+z+6t+2(3b+z)\le60(t+z).
\]
This is a simultaneous payment even when a single exterior site occurs at many different trees.

## 3. One color per class with explicit losses

After peeling, every remaining ordinary site has at least two ordinary neighbors. At a site of ordinary degree two in the core, one direct label edge suffices for degree repair. If no direct label is available, this is an old low site or it lost a removed tree neighbor. There are at most \(z+b\) such sites since each removed tree has at most one attachment. One can therefore merge the actual labels now by **class alone**, retaining a single edge to each represented class per site. The resulting number of ordinary low sites is at most \(2z+2t\). Without the stronger total-arity guard this need not be small on a chosen path scale.

A strict comparison with full remaining ordinary sites is possible by promoting the actual post-peeling low sites to separate names before merging the original labels. Each former ordinary incidence at a promoted site survives at its unpromoted neighbor. The number of used names, before the optional refinement to three, is at most \(m+2z+2t\). Apply §1's repair whenever at least three pre-merge names are used. If each used name already has degree at least three except at most one of degree two, **no artificial edge is needed**. Then the witness must contain a mismatch between original labels in the same class; a visit at an individually promoted site cannot itself be a mismatch. No payment at a terminal is inferred when it was dropped.

## 4. Consequence at a common subgraph

For the two induced sides of [CoreProduct](CoreProduct.md), the original outside labels of each are among the omitted K sites. A branch at a joint that is a tree, connected by a **single** edge, lies in the peeled part. Its contribution summed over both sides is \(O(|K|+1)\) in a true minimum, regardless of degrees. More generally in [HangingPrices §1](HangingPrices.md) a remaining component attached at v has at most two edges to v. An acyclic component with two edges to v together with v contains a cycle and need not peel.

In fact one can count these latter acyclic components too. A tree D with two edges to v and no leaf off the tree path between their two ends has a path with \(a\ge2\) sites, all of ordinary degree two when including the attachments. The two sites adjacent to v both have at least one incidence to omitted labels. Their two labels must differ or there is a square through v. The corresponding path between labels through v has price four. A leaf off that tree path instead gives a two-edge path through the leaf by its full degree. At each surviving joint keep **one** such tree if any. From different joints the paths are internally disjoint since all hanging components miss the through block. Thus the two fixed-price projections use at most \(4|S|\) different joints over these two cases. Here S denotes the omitted label pool. The same argument works if the tree between the two ends has further incident branches: a leaf off the path is then available.

It follows in particular that in the low-count alternative of PowerBlockers, \(n^{1-o(1)}\) distinct joints must still have an omitted branch **containing a cycle**. The tree alternatives and the discarded packing cost are power-small there. No bound on the prices of all the surviving cyclic arms follows from the two-core argument.
