# Two anchors after arbitrary deletions

1 January 2027 UTC. A finite classification of the available third choices for one pair of anchors, and a transfer from a reference cycle with many such choices. Start with the **actual** graph X after any deletions. A third slot is called visible for e,g if some simple cycle in X uses it with both anchors. It need not be available with every other visible slot. No completed connectivity at the deleted edges is used.

## 1. Exact factorization

If the different edges e,g are in no common block there is no cycle through them. Otherwise take just their common block and the [separation tree](cut_chains.md#2-blocks-and-pairs-of-vertices) there, separating parallel choices as in that construction. This gives simple 3-connected nodes, triangles and parallel nodes. Every real edge has one location. Follow the tree path J between the locations of e and g, allowing a single node.

At every \(v\in J\) take two required edges. Toward e take the virtual edge pointing along J, or e at its own node. Use the same rule toward g. All other edges there represent nonempty disjoint bundles of real edges, either the edge itself or its entire side of the separation tree. Equip such an edge h with the **union** \(U_h\) of the actual menus of all simple paths through its bundle between its two contacts. A real single edge just has its given menu.

At a node v let C range over the local simple cycles containing both required edges, including a pair of parallel edges when appropriate. Form
\[
          V_v=\bigcup_C\left(\ \sum_{h\in C\ \mathrm{not\ required}}U_h\right).
\]
The empty sum is \(\{0\}\). The outside totals on **all real cycles** through e,g are exactly
\[
                            V=\sum_{v\in J} V_v .                           \tag{1}
\]
In particular every value of \(A_e+A_g+V\) is realized on one actual simple cycle.

To see this, across an interface on J a cycle using both anchors must use an excursion on each side. It can visit each separator vertex only once, so projection gives local cycles through the required edges. Off J a visit is likewise one through path. Conversely two cycles on the two sides using the common virtual edge become one simple cycle by deleting that edge on both sides and joining the two remaining paths at their common ends. The only common vertices of the sides are those ends. Repeat from the leaves of the subtree being used. This works also if successive interfaces share an endpoint. The intermediate graph is already a single cycle at each join, so no new visit to a persistent site is possible. Finally expand every real edge at its actual price, with all leads included. The construction gives all independent choices in (1), without fixing a consistent direction on intermediate pairs in advance.

There is an analogous identity for any real edge scores w, including negative scores. Replace every \(U_h\) by the greatest through-path score of its bundle, the local union by a maximum and the outer addition by addition of these maxima. This gives exactly the greatest outside score \(T(w)\) on an anchored cycle. In particular
\[
                              |V|-1\ge\sum_{v\in J}(|V_v|-1)              \tag{2}
\]
by elementary integer addition. A choice of local **routes**, even with constant prices on every individual edge, can supply the third adjustment. For residue tests one uses the gcd of differences in the actual sets \(V_v\) and their actual shifts. A zero difference alone provides no gain.

## 2. Which slots are unavailable?

Every real f other than e,g in this block belongs to one bundle h at one node on J. The full list of invisible positions is given by these local tests.

* At a triangle the remaining edge is usable.
* At a parallel node every other edge is excluded.
* At a simple 3-connected node with disjoint required edges there is at most one excluded edge. Its deletion with the pair disconnects that node.
* At a simple 3-connected node with incident required edges, precisely the other edges at their common vertex are excluded.

Each assertion applies to the whole bundle, however large. Indeed if h occurs on a local cycle, its virtual expansion can be made to use any one specified real edge on that side by the 2-connected side with its interface restored. The local criterion is exactly [the three-edge prescription](quartets.md#1-all-individual-triples). In particular **one visible edge per node of J can be prescribed simultaneously**. A list at a single bundle may instead be prescribed when there is one through path taking the list. Vertex incidences, parallel components and serial constraints are all tested in the actual decomposition. An arbitrary sequence of crossing original two-cuts need not be made laminar in advance.

## 3. From a reference cycle

Let w now be nonnegative, zero on the anchors and on invisible edges. Write T for \(T(w)\). Take any real cycle C avoiding the anchors, ignoring edges in other blocks. A cycle in another block has zero visible weight. The following bounds measure the possible loss in trying to transfer C to the anchored family. At a simple node consider just the local projection of C. Give each used bundle its C weight. This is a lower bound on its greatest through score whenever its C part is one passage.

If C is entirely inside a single off-J bundle, it has weight at most \(2T\). For a visible bundle choose a through path covering at least half the cycle by two disjoint approaches to C in its side with the interface restored. Those approaches from the two interface sites cannot use the interface edge, since both sites are starts. Use the richer arc. If the bundle is invisible the assertion is immediate.

Otherwise the nodes of J used in the projection form an interval of J. This follows by projecting across each interface separating two used parts. A single node may suffice. Its projected cycle then uses neither required edge. At a 3-connected node with disjoint required edges use [the four-cycle cover](anchored_four.md) with the indicated nonnegative weights. With required edges meeting at x, the part of the cycle away from x is either a cycle in the 2-connected node minus x, or a path there. In the former case the two approaches from the other required ends cover its weight up to factor two. The latter case belongs to the path bound below. The two incident edges of the projected cycle at x are invisible. At a triangle or parallel node the visible contribution in this single-node case is zero.

In a nontrivial interval of J, **all strictly interior projections can be used simultaneously as they stand**. They already go through both required directions. At each end the projected cycle uses one of the required edges and avoids the other. This is the only new case to estimate, in addition to the path case just noted. In a parallel node the remaining contribution is invisible. A triangle using one required edge must use both. The following estimate handles the other cases.

## 4. A local separating-pair certificate for the remaining loss

In a simple 3-connected node with disjoint required edges delete them both. For adjacent required edges delete their common site x instead. In the disjoint case any bridge in the resulting graph is invisible by the cut criterion. In the adjacent case the resulting graph is 2-connected, and every link between the other two ends extends through x. In both cases every simple cycle remaining has weight at most four times the local optimum \(T_v\), by [four covers](anchored_four.md) or the two approaches above.

In the path cases of §3 the visible part of the local projection is contained in one simple path of this deletion graph, ignoring bridges of zero weight. For example when just one required edge is on the local projection, removing it opens the cycle. For adjacent required edges, dropping their common site removes no visible edge. Take the nonbridge blocks of the deletion graph and split them at pairs until triangles, parallel nodes and 3-connected pieces remain. Let \(q_v\) count the final pieces to which **positive path weight** is assigned, with each edge assigned just once. The contribution of the path is at most
\[
                                10 q_v T_v.                               \tag{3}
\]
Indeed the intersection with each block projects to a simple path. Successively reading the retained vertices at each split again gives a simple path as in [the cut estimate](anchored_paths.md#2-what-happens-at-connectivity-four). At a central parallel node a projected path uses at most one assigned real edge, which is on a cycle of the block. On a triangle use the triangle itself. In every simple 3-connected piece cover the projected path by [Locke's ten cycles](https://www.sciencedirect.com/science/article/pii/0095895682900363) with multiplicity at least four. All these cycles lift to cycles of the deletion graph. New edges have numerical weight zero here. Their lifts may add weight, which is harmless. Thus the cost factor is at most \(4(10/4)\) per charged piece.

Combining the cases gives
\[
                  w(C)\le \max(4,10\max_v q_v)\ T ,                        \tag{4}
\]
with an empty maximum over path cases taken as zero. At most two nodes need any \(q_v\) test. Crucially the costs \(T_v\) add to T by §1. Thus a large loss on a single cycle of individually usable terms forces one exceptional end region with many charged pieces **after** the local pair deletion, or the analogous deletion of a shared site. One cannot bound these losses solely by counting original three-edge cuts. The [four-connected strip](anchored_paths.md#3-arbitrarily-many-designations-with-no-anchored-triple) displays the path loss at a single local test.

## 5. Direct arithmetic use

For the [small third-menu test](outside.md#2-meaning-at-a-star-or-a-serial-slot) take the two principal edges e,g, its stated early hits at \(t=\lfloor s/8\rfloor\), and actual combined deficit d with \(d/s\) sufficiently small. Score every other **visible nonbare** slot of price at most s by its maximum. Suppose all the real anchored cycles in the tested subgraph pay outside negative toll at most \(s/4\). This can be guaranteed by a bound on the total toll of that subgraph. Then
\[
                  \sum_{v\in J}T_v=T\le 2d/\beta,\qquad
                  w(C)\le \max(4,10\max_v q_v)\,2d/\beta .
\]
The first inequality follows on one maximizing cycle, the second by (4). In particular a single choice at each of many different nodes cannot escape just because the corresponding local passages vary in their pairing. If only cycles through a proposed route qualify for the toll test, use that restricted family for (1) only when its restrictions factor, or include the toll as part of the chosen score. The unconstrained identities do not imply independence after arbitrary global filtering.

One may instead test the **exact** exterior in (1) by [the directed vertex cut](deficit.md), or use just (2) with the corresponding reach and residue requirements. This gives a third menu after deletion of every higher-price position and the marker, with no restoration of those edges. The note classifies transmission for a fixed pair. It does not say the loss factor or the number of invisible edges is small for every pair in an arbitrary damaged graph.

## 6. The loss can be unbounded at one missing marker

Here is a graph-only obstruction to applying [the four-cycle theorem](anchored_four.md) blindly in the opening. For any even \(m\ge6\), take the cubic prism on m two-site columns. Write \(xy\) and g for its two rail edges at one closing gap. Replace \(xy\) by two fresh sites a,b, the edges \(xa,by\) and a triangle on \(a,b,s\) with s also new. Put \(e=ab\). Subdivide some horizontal edge at another gap, disjoint from x and y and from g, once at t. Call the result X, and restore just st to make R.

The completion R is cubic and 3-connected. One proof is to subdivide \(xy\) and the other horizontal edge once and join the two subdivisions. This preserves 3-connectivity: deleting the two new sites costs the old graph only two edges. Removing one new site and one old site uses connectivity after an old vertex and a further edge are lost, and a subdivision with one remaining end still attaches. Removing two old vertices leaves the old survivors connected and at most one subdivision without a surviving old end, which then reaches the other subdivision. Finally expand the subdivision on \(xy\) to the triangle, retaining the three old neighbors at different corners. Deleting two outside sites permits contraction of the intact triangle, deleting two inside leaves the old graph minus that site and a remaining attachment, and deleting one inside and one outside leaves a connected edge with at least one outside neighbor in the connected old remainder.

The opening X is 2-connected and subcubic with only s,t bivalent. It has no subgraph of minimum degree two with at most one bivalent. Indeed a nonempty proper vertex set has at least two boundary edges, and the lost incidences would create two low sites or one below degree two. A spanning subgraph cannot repair s,t.

Designate the rungs off the two columns at the closing gap. The \(m-2\) marks are a matching disjoint from e,g. A winding cycle through all m prism rungs can be chosen to use \(xy\) and avoid g. Take \(x,a,s,b,y\) in its place. This gives one real cycle in X missing **both** e and g and containing every designation. But a real cycle through both anchors projects to a simple prism cycle through both rail edges at the closing gap. It uses the triangle in the passage \(x,a,b,y\), since it also has to reach g. By the gap parity argument of [anchored paths](anchored_paths.md#3-arbitrarily-many-designations-with-no-anchored-triple) the maximum number of marks it can use is two. Every pair is possible by the same two-rail construction, restoring any needed subdivision at t. Thus every single mark and even every pair is visible with the anchors. No fractional combination can produce a column with three. These examples have short forbidden cycles. They test the exact connectivity and degree conditions of a marker opening without asserting any genuine ordinary pricing.

## 7. A direct sufficient test without a decomposition

There is a useful improvement to (4) when every edge of C is visible. It suffices for the factor **four** that the two anchors cannot be separated by a set of at most two vertices with at least one end of each surviving. Here separation means that no surviving end of one edge reaches a surviving end of the other. Use the component containing the cycle and anchors. This statement applies after arbitrary deletions.

Repeat [the four-cycle proof](anchored_four.md). In the four-approach case the two resulting cycles E,G can be joined by three disjoint links. Indeed a separator of size at most two would contradict the assumed condition unless it deletes both ends of one anchor, say e. But then the unused red-red arc on E, a nonempty part of C, has an edge at a surviving vertex of E. Any cycle through e and g uses a single excursion off the two ends of e, and its interior lies in the component containing g. It cannot reach the separated surviving vertex of E. This contradicts visibility. Exchange the anchors for the other case.

If there are fewer than four approaches, first use any linkage through a C edge. A track missing C gives two covers immediately. Otherwise its tails give at least three disjoint approaches, so we have a three-site separator as before. The pivot argument and the three-pivot case use only that separator and visibility. For two pivots x,y with third separator site z, the first hit into either open arc away from x,y still exists. In fact pick any internal vertex w of that arc and a linkage using an incident arc edge, possible by visibility. The track carrying the edge avoids the pivot and contains both z and the nonpivot member of \(\{x,y\}\), as its two separator sites on the two different tails. Every internal C vertex of this track lies **between** those sites, including w. Thus a path from z to w avoiding x,y exists. Stop at the first hit of the arc interior. The rest of the proof is unchanged. This criterion uses no artificial link and is consistent with the separating pair in §6.
