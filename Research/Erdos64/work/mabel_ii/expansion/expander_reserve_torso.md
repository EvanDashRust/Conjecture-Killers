# One small graph allowing an interval at every pair of its sites

2 January 2027 UTC. This is the local construction used in [the universal interval argument](expander_reserve.md). It includes two different ways to obtain an interval between **every** pair of distinct sites, even on the interiors of optional passages.

In a simple physical graph X call K an h-reserve if it is a subgraph with at least three vertices and between any two different vertices of K the simple paths in K have lengths including an integer interval of width h. Locations may differ freely between pairs. We use the convention of h increments, hence at least \(h+1\) lengths. One passage at a time will be used. In particular the conclusion does not prescribe linkages between several pairs.

## 1. Three large parts

Work along a sequence with size bound n. Let T be a simple 3-connected skeleton, realized by disjoint private two-pole expansions in X, with genuine minimum passages of cost \(n^{o(1)}\) on all links. Allow one of them to be just a genuine marker bypass. Take three different parts, each of one of the following types.

* A link expansion, with its two poles retained as contacts, whose deletion here means suppressing just that edge in T.
* A connected open logical set W with three different exterior sites, each having at least two neighbors outside W. Keep the expansions of all edges touching W. Here deletion means removing W from T. The number of edges entering W is bounded.

Require the three parts to have disjoint open interiors, with all contacts outside the interiors. In particular their sets of represented edges are disjoint. At each part suppose some two of its contacts have an actual interval of width \(h=n^{o(1)}\) at prices \(n^{o(1)}\), with the open portions of all these alternatives private to that part. Require subpower costs on shortest surviving paths in T after any bounded number of site and link losses. Then there is an h-reserve of order \(n^{o(1)}\) in X.

Indeed the logical graph after deleting just part i is 2-connected. For a link this follows from 3-connectivity. For W this is [the three-contact argument](ap_terminal.md#2-uniform-visibility-at-three-contacts). After at most one other site loss every remaining component must contain two of the contacts, since deleting its only contact would separate remaining sites from W in T. It cannot be a singleton contact since each had two neighbors outside W. Thus there is just one component. Distances there after a further site loss are subpower, since suppressing the bounded set of entering edges suffices.

Let L be the union of the contacts of all three parts, with at least three sites. In the graph omitting i choose a small support \(H_i\) protecting L after one site loss. Between each pair take a shortest path and, for each interior hit of this path, another shortest path avoiding that hit. Their union has subpower order. All of L is in a single 2-connected block, since surviving contacts stay together after any loss. The union itself is that block, as every added path is simple between two of its sites. Lift using one fixed set of true minima on T. This gives an actual subpower block, a subdivision of \(H_i\).

Take K to be the union of the three lifted supports and one representative of each prescribed price in each interval. Discarding part i, including its open sites and every edge of the part, leaves a 2-connected graph containing L. Indeed the remaining pieces of each path in any other support split at L into passages between different members of L. The same holds for the other menus. Adding any path between two sites of an existing block keeps all of it in the block. Only its successive visits to the block need be considered. This argument uses the partition of represented edges among the parts and the untouched exterior.

Given two distinct sites of K, choose one part containing neither of them openly. In the block remaining on discarding this part, join the two sites disjointly to the two designated contacts of the part by Menger, with trivial approaches allowed. Use its interval to complete a simple path. This proves the assertion for every pair in the same K.

## 2. Three short interval links plus many links with small positive changes

Here is a second **finite** sufficient condition. Take a simple 3-connected graph J realized by private edge expansions, each expansion the union of simple through paths between its two poles. Let K be their union. Suppose three distinct links have full intervals of width g, called anchors. They may have common endpoints. Suppose at least **sixteen other links**, lying on a single simple J path, each allow a sequence of through prices with at least h strictly positive successive increments through g. Then K is an h-reserve.

Fix distinct sites u,v of K. We explain an auxiliary edge e and the simple 3-connected graph in which to require it.

* If u,v are both on one closed edge expansion, including the possibility that they are its poles, take e to be that edge in J. Inside the expansion use two disjoint approaches from u,v to its poles, allowing either pairing and trivial approaches. To check Menger, after one loss any surviving start can still reach a surviving pole along its own through path. The costs of these two approaches will be fixed.
* Otherwise subdivide any link containing u or v internally by one vertex for the site it contains, and join the two resulting distinguished sites by a new edge e. For each subdivision use a fixed true through route visiting the indicated site. The two links if both needed are different. A distinguished site already in J is kept. There is no duplicate since the first case was excluded.

The latter graph is simple and 3-connected. Under at most two deletions the old sites still communicate. Indeed a lost subdivision vertex costs one suppressed old edge, and any two mixed losses of old vertices and edges leave the remaining old sites connected by 3-connectivity. A surviving subdivision site attaches to a surviving pole unless both its poles were lost. In that case its new neighbor across e survives and reaches an old site, because the two underlying edges are different in a simple graph, or that neighbor already was an old site distinct from both poles. This proves the assertion.

At most two original links have been committed at this stage. Choose an uncommitted anchor f. Among the sixteen links with small positive changes, omit the committed links and any touching an end of e or f, at most \(2+8\) omissions since they lie on a path. There is a simple cycle through e, f and at least one remaining link.

* For disjoint e and f, choose two of the remaining links as alternatives. At most one triple consisting of e, f and one alternative disconnects. Otherwise the two cuts of size three would have a two-edge cut as their symmetric difference, contradicting 3-connectivity. Apply [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact) to the other triple. The two alternatives need not be independent of one another.
* If e and f meet at w, the graph without w is 2-connected. Join the other ends of e and f by a path through any one remaining link, using the two disjoint approaches to its different ends. Restore w and the two edges.

Open at e. Restore the chosen approaches, or use the indicated portions of the fixed routes at the subdivisions. Expand the other edges along their private interiors. The resulting u,v path is simple, retaining the independent through choices at f and one link with h positive increments. The translates of the anchor interval at those prices overlap, yielding width at least h. Neither the auxiliary edge nor any contraction contributes a physical price.

## 3. Obtaining the small graph from many signed comparisons

Use T with the physical realization of §1. Suppose there are three distinct anchors as in §2 with true through prices \(n^{o(1)}\), for fixed g. The next conclusion concerns a simple logical path P in T, all physical choices using private expansions. Take vertex-disjoint nontrivial windows on P, each with a finite list of alternatives at the same T tips. Include the old section. Require mutual disjointness of the window supports on logical sites, and avoidance of the rest of P except for their own tips. Require each path option simple. This includes the corresponding physical disjointness.

Bound the price of P as lifted and the price of each option by \(D\ge2\) with \(D\le n^{O(1)}\). Count windows whose price sets A satisfy
\[
                           t(A-A)\cap[1,g]\ne\varnothing
\]
for \(1\le t=n^{o(1)}\). The same notation \(t(A-A)\) as in the [signed test](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) allows repeated choices arithmetically. Keep at most \(2t\) witnessing paths besides the old one. For \(h=n^{o(1)}\) put
\[
                      k=h\lceil20t\log_2(2+tD)\rceil .
\]
There is a uniform \(b=n^{o(1)}\), depending only on the short protections below, such that **at least \(10^5b(k+1)\)** counted windows imply an h-reserve in X of order at most
\[
                              D^2 n^{o(1)} .                 \tag{1}
\]

Here b bounds the number of vertices of a subgraph protecting any list of at most 40 prescribed T sites against any two site losses, including any required anchors whose ends are prescribed. Such a bound follows by keeping shortest paths between each pair and taking backups after each one and then each second interior hit, using the short surviving distances and 3-connectivity. We may enlarge b to include all their edge counts.

Drop windows using an anchor endpoint in any of their options and split P at all anchor endpoints. Lose at most six windows and use the best of at most seven parts. Inside this part take Q from the first to last tips of retained windows. Split Q by prescribing 17 sites including its ends so that each of the sixteen consecutive portions contains at least \(3b(k+1)\) whole windows. This is possible by using the last tip of a selected window at each division. Protect these 17 sites and the anchor endpoints in one H with all three anchors included.

Apply the [protected projection](radial_activation_anchor.md#2-a-protected-path-with-two-anchors) to the block of \(H\cup Q\) containing the protected sites. At each separating pair keep its side containing the protected sites, using an edge for the complementary side. If Q had a passage there use that very passage. It can have at most one because Q has protected ends and is simple. The three protected anchors can also be retained since Q avoids their ends. Thus the resulting simple 3-connected torso J has private representations, those of the projected Q lifting to the original Q and all others being in H. Every surviving torso vertex lies in H since any site off H started with degree at most two and neither suppression nor simplification can increase that degree. The projected Q still visits all 17 protected sites in their original order.

Omit all windows with supports meeting H, at most b. In each of the sixteen portions at least one projected link contains at least k remaining whole windows in its representation, as the entire projected Q has at most b links. These sixteen links are distinct and none is an anchor. Along each choose k such windows and split them into h batches of \(k/h\) windows. In each batch [signed translation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) gives two attainable sums differing positively by at most g. Starting with the lower choices in all batches and switching one batch at a time gives h positive increments through g in this representation. No term in a signed certificate is repeated as a visit.

Keep the supports of the actual through choices for each represented link, using shortest true passages on H away from Q and the indicated cheap choices on the anchors. Every added option avoids the rest of Q and H, so these are private representations of J to which §2 applies. Even retaining all the witness choices would use only \(O((2t+1)D^2)\) edges besides the fixed subpower allowance for H and the anchors. This proves (1). It gives a single K even though the route through its small changes can depend on the eventual pair of sites.

[The controls](expander_reserve_check.py) test every marker position in seven small 3-connected graphs, with all available second anchors including those sharing one end with the marker. Each possible third edge away from both is tested by direct simple-path enumeration. They also check all pairs in three physical examples in which every large part has the same three contacts. [Receipt](expander_reserve_check.txt). Neither general protection costs nor asymptotic interval inputs are tested by this enumeration.
