# Two prescribed edges and a long path of designations

1 January 2027 UTC. [Four anchored cycles](anchored_four.md) work at connectivity three when the reference is a cycle avoiding both prescribed edges. For **paths** there is a sharp connectivity threshold five for some absolute positive fraction. For lower connectivity a cut parameter suffices. No degree or order assumption enters.

## 1. A path bound with an explicit factor

Let R have disjoint edges e,g. Let \(X=R-\{e,g\}\). Give X nonnegative edge weights, and let t be the maximum total weight of an e-to-g linkage, meaning two vertex-disjoint paths joining the two sets of ends in either pairing. Thus t tests one simple anchored cycle. Assume R is finite simple and 3-connected.

If X is j-connected, \(j\ge3\), every simple path P of X has
\[
                        w(P)\le (6+4/(j-2))t .                           \tag{1}
\]
Indeed [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) gives \(3j^2-7j+4\) simple cycles of X covering each P edge at least \(2j^2-6j+4\) times. Each such cycle is covered by four anchored cycles in R. This is an explicit fractional cover of P by anchored cycles. Thus (1) holds also with weights only on specified positions in P. A simple path of R itself may lose two edges on breaking at e and g, leaving at most three applications of (1).

At connectivity five in R the deletion X is at least 3-connected. Indeed after at most two vertex deletions in R we still have a 3-connected graph, so two further edges cannot disconnect it. At least one tenth of the weight of any P in X can therefore be prescribed along with e and g. In particular **21 specified slots on P guarantee three of them** on one simple anchored cycle. A reference cycle using just one of e,g becomes a path in X and has the same conclusion on its remaining edges.

## 2. What happens at connectivity four

Suppose R is 4-connected. Then X is 2-connected. Denote by q the number of separating pairs of vertices of X. We have
\[
                              w(P)\le10(q+1)t                             \tag{2}
\]
for every simple path of X. Moreover each separating pair is disjoint from the four ends of e,g, its deletion leaves just two components, and **both** e and g cross between them.

In fact in R minus a separating pair there is still 2-connectivity. Thus both deleted edges must survive and form an edge cut of size two. Deletion of a minimum edge cut leaves precisely two components. To see (2), split X at a separating pair into the two pieces, retaining the pair in each piece and adding its edge if missing. Each piece is 2-connected. Assign every actual edge to just one piece, and use weight zero on extra copies or new edges. Cycles in a piece lift to cycles in X of at least the indicated cost by real excursions on the removed side. Connectedness between surviving sites after deletion of any subset of a piece is the same there and in the parent: a returning excursion can be shortened through the pair and conversely. This also proves that every subsequent separating pair was a separating pair of X. It leaves just two components in its piece, since those two parts must be separated in X as well. The pair just used cannot separate again, as either side with that pair deleted is connected, and taking another side preserves connectedness of the remaining sites. No other pair can be retained on both sides. Thus the split tree has at most \(q+1\) final pieces.

Project P to each such piece by reading just the retained vertices. A section with open interior outside the piece at one split uses the two pair sites as ends when it has a return. This gives a simple projected path or at most one vertex, with no repeated sites, retaining every assigned path edge. Each final piece is either a triangle or 3-connected. Cover the projected path using Locke in the latter case, or just the triangle in the former. Lift each covering cycle to X before using [the anchored cover](anchored_four.md#1-theorem-and-scope) in R. The cost per piece is at most \(10t\), proving (2). In particular no separation created by higher-price deletions was assumed to inherit connectivity.

## 3. Arbitrarily many designations with no anchored triple

Use \(m\ge4\) columns of two vertices \(a_i,b_i\) each. Give each column its rung \(a_i b_i\). Join consecutive columns along the line by **all four** edges. Close the two rails across the last gap by only \(e=a_m a_1,\ g=b_m b_1\). The designated edges are the m rungs, a perfect matching.

The graph is 4-connected. If every column still has a vertex after three deletions, the line connects all remaining sites. Otherwise exactly one column is lost. If internal, the one further deletion cannot destroy both closing edges. If extreme, the remaining line already suffices. For \(m\ge4\) two nonadjacent columns can be deleted to disconnect, and each end site has degree four. In X each internal column is a separating pair, and there are no others.

One simple path of X uses **all m rungs**, by stepping along the line and visiting both vertices per column. One can also prescribe its start at \(a_1\) and its end at \(a_m\) by using a diagonal between columns as necessary. Closing by e gives one cycle with all designations. Yet no simple cycle through e and g uses three rungs. In such a cycle the total number of edges across every gap has the same parity by summing degrees in a column. The closing gap uses exactly two. A gap using four would saturate both columns and give a separate four-cycle. So every gap uses zero or two edges. Any column between two used gaps has no room for a rung. The used gaps of a connected cycle form one run around the column circle or the full set, leaving at most two extreme columns for rungs. Thus (1) fails by an unbounded factor at connectivity four. Equality of the two-rung maximum follows by taking the two extreme rungs at the closing gap.

This also shows why individual three-edge prescriptions do not combine. For these anchors every single designated edge is available, and even every **pair** of different designated edges can be included with them. Use the run of doubled gaps between those two columns containing the closing gap, taking just the straight rail edges in it. Only the triple request fails. Neither unbounded outside-edge congestion nor a fractional packing with the same required marks can repair a column family that is empty.

## 4. Relation to the physical question

In (1) and (2) each selected position carries its own genuine price list on a single simple anchored circuit. If a third virtual marker is unavailable, apply these inequalities within a graph where those hypotheses remain true after its deletion, or keep a separate terminal charge as in [the original LP](layers.md#3-the-actual-lp). The 4-connected construction has unexpanded squares and is not an ordinary counterexample. It rules out a universal purely geometric anchored assertion. The [order argument](slot_counts.md#4-layer-counts) uses a single marker and the three-edge theorem instead of such a two-anchor path assumption.
