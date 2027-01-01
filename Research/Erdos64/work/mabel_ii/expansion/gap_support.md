# A missing interval of switch sizes forces a cycle dominated by long links

1 January 2027 UTC. The key scales satisfy \(2x<(Q+1)y-1\), \(1/(Q+1)<y<1-\beta\), with \(Q=1/(1-\beta)>2\). This is the geometric step of [the three-sevenths bound](three_sevenths.md). The long cycle is used for a contradiction in the host. It does **not** have to fit into a step of the routing process.

## 1. Data

Take the skeleton T of a working graph P with \(|P|=u-o(u)\) and vertex expansion at least \(1/(4t)\), with the original physical [central decomposition](expander_finite.md#2-geometry-and-the-integer). Set \(k=u/t\). Assume \(t\to\infty,\ k/t\to\infty,\ \ln u=O(\ln t)\). Give each T edge e its true minimum length \(d_e\ge1\). Assume the short circuit rank estimate
\[
              \tau_B^d(T)=O(k t^{1-Qy}\ln^Q(2u)),\qquad
                      A=t^x,\quad B=t^y                        \tag{1}
\]
for fixed \(0<x<((Q+1)y-1)/2,\ 1/(Q+1)<y<1-\beta\), where \(Q=1/(1-\beta)\). Here \(\tau\) denotes the codimension of the span of simple cycles of cost at most B. This estimate follows from [robust rank](robust_rank.md#2-long-basis-members-after-deletion) on the actual trial under the explicit and implicit budget hypotheses in [the short modulus calculation](expander_short_modulus.md#1-rank-on-a-trial-and-on-its-genuine-skeleton). In detail, at \(L=\lfloor B\rfloor\) the bound divided by u is
\[
              O((\ln(2u)/B)^{1/(1-\beta)}
                              + t^{-\beta}\ln(2u)/B).
\]
The second term is \(o(t^{-Qy})\) because \(y<1-\beta\). In (1) and below we allow a factor \(\ln^Q(2u)\) in rank estimates. The strict exponent inequalities absorb it. This comparison uses the physical graph **before** removing the explicit labels, retaining their edges to P. Projecting the short span from P to T and using the minimum prices gives (1).

Suppose no simple T cycle has cost in \([A,B]\) and no \(2d_e\) belongs to that interval. Call an edge light for \(2d_e<A\) and heavy for \(2d_e>B\). Given any \(o(k)\) exceptional T sites, there exists a simple T cycle C such that

* its heavy edges miss every exceptional site at both ends,
* the sum D of the minima of its heavy edges satisfies \(D/k\to\infty\),
* the sum of the light costs is \(o(D)\), and so is the number of all logical edges on C.

The final light portions may reuse sites excluded in the initial search. Reoptimization never changes the heavy edges.

## 2. How many shared sites

Partition T edges by chains of cycles of cost at most B, sharing successive edges. A nontrivial class is 2-connected on its actual vertices since it is the union of cycles glued at edges. Every cycle generating a class costs less than A. In every nontrivial class the **weighted diameter is less than A**. Fix a starting edge at one vertex, move the other designation along short cycles to any edge at the target vertex by [the arc substitution](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices), and keep the starting edge. At each step the price increase is at most A. Starting below A one cannot reach A, because a first crossing would cost at most \(2A\le B\). Thus every vertex pair is on one cycle of cost below A. In fact the entire weighted circumference of that class is below A. Otherwise [the medium-length shortening](expander_series.md#2-a-middle-length) in the class, with maximum edge cost and diameter at most A, gives a cycle in \([A,10A]\subseteq[A,B]\). The same conclusion follows by shortening a least cycle above the threshold. A singleton light edge has diameter below A. Heavy edges are singleton classes.

Use the bipartite incidence graph I between the classes and all sites incident with at least two different classes. Its rank h is at most \(\tau_B^d(T)\) by [the class calculation](radial_rank.md#4-the-incidence-graph-and-the-open-chains). The graph is connected. There are several classes since the skeleton contains a cycle of length \(\Omega(k)\) as proved by the width argument below, already with no preliminary deletions. Every class has at least two distinct shared vertices, as T has no cutvertex. Every nonsingleton class with just two shared sites would have a private vertex. By 3-connectivity there can be no exterior vertex off those two contacts, so the exterior then consists of their single possible edge. There is at most one such exceptional class.

Consequently I has \(O(h+1)\) vertices and edges. Indeed all nodes of degree greater than two have total degree at most \(6h\) by the minimum degree of two. A degree-two site node must touch a nonsingleton class, since two singletons would give physical skeleton degree two. Charge those nodes to the preceding degree sum and the at most two further incidences at the exceptional class. All singleton centers are now covered by counting incidences at the site nodes. In particular all heavy endpoints are shared.

## 3. Cutting only the light graph

Remove the heavy centers of I, retaining all its site nodes. The resulting \(I_0\) has girth greater than \(2B/A\). In an incidence cycle through m class nodes, take a shortest path between the two indicated contacts in each class. Their binary sum is an even set of cost at most \(mA\). It has odd parity at the specified endpoints when restricted to one used class. If \(mA\le B\), decomposing it first into simple circuits would put each circuit in just one class, a contradiction. This argument does not require the paths in neighboring classes to avoid additional contact vertices.

We use an elementary girth estimate. A graph on \(s\le u^{O(1)}\) sites of girth above \(g\gg\ln u\) has rank \(O(s\ln(2u)/g)\). After pruning leaves and isolates, the nonbacktracking path entropy calculation of [the localized girth estimate](basis_moment.md#3-localizing-the-girth-estimate) gives \(\ln(a-1)\le O(\ln(2u)/g)\) for its average degree a. Thus \(a-2=O(\ln(2u)/g)\), and each surviving component costs at least g vertices. In particular no prior bound on the average degree of an incidence graph is needed.

By (1) the cycle rank of \(I_0\) is at most
\[
                 O((1+k t^{1-Qy}\ln^Q(2u))\ln(2u)\,A/B)=o(k).
\]
Delete one actual site endpoint of every nonforest edge of \(I_0\). Thereafter every simple cycle composed entirely of light T edges lies in one of the old classes. Otherwise projecting its maximal same-class portions would give a nonempty closed trail in the remaining forest, since the transition sites of a simple cycle are distinct. In particular every cycle of the remaining light graph has unweighted length less than A.

Choose once and for all
\[
                        1-Qy+x<\nu<y-x,\qquad m=\lceil t^\nu\rceil .
\]
Mark all original shared sites for counting, including the heavy endpoints. Delete \(o(k)\) further actual vertices so that every surviving light component contains at most m marked sites. Here are the details. A graph with all cycle lengths below A has a tree decomposition of bag size at most \(A+2\). Take an undirected depth-first forest and at each node include that vertex and the strict ancestors seeing its subtree. Each such ancestor lies within A levels. Indeed its edge to a descendant together with the tree arc gives a cycle unless it is the parent edge. The bags cover edges and the bags of each site are connected. Place each mark at one bag. A tree weighted by marks can be separated into pieces with at most m marks by choosing at most the total weight divided by m nodes, removing a deepest subtree with weight exceeding m at each step. Removing the selected **bags** in the graph suffices, since each surviving component has its bags in a single remaining tree piece. Thus the number of sites removed is
\[
               O\big((A+2)(1+k t^{1-Qy}\ln^Q(2u))/m\big)=o(k).
\]
Include the original exceptional sites in the deletion. This can only decrease the remaining component counts of marks. No class center was deleted in lieu of paying for physical sites.

## 4. A coarse path with many heavy steps

In the original working graph P remove the selected \(o(k)\) anchors. Use [fresh quarter-rate pruning](../long_padding.md#3-a-larger-pruning-range). The resulting connected induced \(P'\) has order \(u-o(u)\), expansion \(\Omega(1/t)\), and simple 3-connected skeleton \(T'\). Its anchors are old ones. We use this pruning only as a comparison. The same geometric construction applies with a changed fixed factor on t.

The treewidth of \(T'\) is \(\Omega(k)\). Indeed extend any tree decomposition back to \(P'\) by attaching one bag for each complete link at a bag holding its ends, and one for each anchor group at a bag holding that site. These bags have size \(O(t)\) by the central decomposition. But a graph on \(u-o(u)\) vertices with expansion \(\Omega(1/t)\) needs a bag of order \(\Omega(k)\) in every tree decomposition. A weighted centroid, assigning each physical vertex to one containing bag, gives a separator leaving components of at most half the original order. Its size is \(\Omega(k)\) by grouping components up to half, taking just one if it already has at least a quarter. Since \(k/t\to\infty\), the bound must hold in \(T'\). The same argument with \(P'=P\), then a depth-first path and [the ten-cycle cover](../../astra63/path_price_cut.md), verifies the long initial T cycle used in §2.

Choose a physical transit on each \(T'\) link and read its path of old T links. These projections form a subdivision of \(T'\) in T. Each old anchor internal to one projected path is an actual internal site of that chosen transit, so cannot occur on a different one. An old direct edge or whole old link cannot be used by two transits either. A path from an old anchor to another uses whole links since an open link has just those two exits. Every projection avoids the deleted anchors.

Color a \(T'\) edge red if its projection uses any heavy edge, blue otherwise. Each component of the blue graph lies within one remaining old light component after projection. Every blue cycle has fewer than A steps by the light cycle bound. Thus each blue component has treewidth at most \(A+1\). It has at most m **different vertices** with red incidences. For each such vertex follow one projected red edge to the first end of a heavy edge, possibly the starting vertex itself. These destinations are marked sites of the same old light component. Different starts give distinct destinations. This follows from subdivision privacy, including the case of two opposite starts on the same projected path, where the first and last heavy **ends** are distinct by simplicity.

Contract every blue component to a node in a graph J, dropping loops and allowing parallel edges. A tree decomposition of J with maximum bag size h yields one of \(T'\) with bag size at most
\[
                          \max\{mh,m+A+2\}.
\]
Replace each occurrence of a contracted node by all its red-contact sites and append the blue decomposition at one such bag with these same sites included throughout. This covers red edges even within a single component. For an isolated contracted node add the corresponding decomposition separately. Thus \(\operatorname{tw}(J)+1\gtrsim k/m\) and a depth-first search gives a simple J path with \(\Omega(k/m)\) steps. This path lifts to a simple \(T'\) path with at least that many red edges by using one blue passage per visited component. The passages can be trivial.

By [the path-cover theorem used in the price argument](../../astra63/path_price_cut.md), ten simple cycles of the 3-connected \(T'\) cover every edge of this path at least four times. One therefore uses \(\Omega(k/m)\) red edges. Lift this **one** cycle using the chosen transits, and project at all old anchors. The subdivision property gives a simple T cycle with
\[
               j\gtrsim k/m\ \text{heavy edges},\qquad
               D>jB/2\gg k,                                    \tag{2}
\]
where the last ratio diverges since \(\nu<y\). Its heavy edges avoid all the stated exclusions.

## 5. Rerouting with a linear bill inside each short class

Each light stretch between two consecutive heavy edges stays in a single surviving light component. It changes old class at most m times, since each change uses a distinct shared site. Consequently the number of light runs, splitting again at each such change, is \(l\le j(m+1)\). We keep all j heavy edges individually. There can be zero light runs.

Let \(\mathcal D\) be the at most l light classes visited. Count all sites common to two or more of these classes, and all endpoints of kept heavy edges lying in these classes. Their total number of incidences with the participating light classes is \(O(l+j)\). Indeed the incidence graph on just these class centers and sites is a subgraph of the **original** \(I_0\), hence has girth above \(2B/A\). At most \(2j\) site nodes can have degree one. If s denotes the number of sites and e the incidence count, then
\[
           2s-2j\le e\le (1+o(1))(s+|\mathcal D|)
\]
by the high girth estimate in §3. This proves the asserted count even for a very high-degree individual contact.

Now minimize independently inside each participating class as in [the disjoint visit lemma](expander_visit_cost.md#1-the-linkage-lemma), with this clarification about **unprescribed** shared sites. The original routes might already pass through such sites. Forbid in a class the counted sites other than its own prescribed ends **unless they were internal sites of its original runs**. A site so exempted in one class is forbidden to every other class. Simplicity of the original cycle proves this and precludes any exempted site also being a kept heavy endpoint. Thus the old paths are a feasible linkage in each class, every reoptimized choice has disjoint open sites from the other classes and from the kept heavy edges, and the costs add. Classes intersecting only at required consecutive ends use those sites precisely as prescribed. There is no need to avoid deleted sites that occur nowhere in this final support. The number of additional forbidden occurrences is \(O(l+j)\). A singleton light edge needs no optimization.

Since diameter and circumference within each class are at most A, the combined new light bill is at most
\[
                       O(A(l+j))=O(Ajm)=o(Bj)=o(D)
\]
by \(\nu+x<y\). The kept heavy edges and the newly routed light runs form one simple T cycle with the same heavy sequence. Each logical edge costs at least one, and \(j\le 2D/B\), proving all assertions of §1. In particular the search used no upper bound on the unweighted length of an arbitrary path inside a short class.

The next step is [the physical contradiction on this cycle](signed_shift_gap.md).
