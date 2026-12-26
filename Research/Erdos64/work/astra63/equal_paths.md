# Equal-length paths using different end edges

This is a finite obstruction at consecutive candidate powers. It has no comparison or embedding hypothesis. Suppose a finite simple subcubic graph has girth at least \(g=L-1\), where L is a power of two at least eight. Exclude cycles of lengths L and \(2L\). All path lengths count edges.

For two distinct sites u,v consider simple paths of length L from u to v. Say that a family uses different end edges if its first edges are pairwise distinct and its last edges are pairwise distinct. Internal intersections are allowed.

* Each pair in such a family meets internally in exactly one nonempty path of edges. If the orientations on that path agree, the path is a single edge.
* For a triple the three pairwise shared paths are disjoint. They occur in **cyclic order** in the following sense. Number them \(X_0,X_1,X_2\) so that the three u-to-v paths meet \(X_0,X_1\), \(X_1,X_2\), \(X_2,X_0\), respectively and in that order. The total length of shared segments on which the directions disagree is at most \(L/4-1\).
* At \(L=8\) only one configuration occurs up to relabelling. It has seventeen sites. Whenever there is such a triple it is the entire family of eight-edge paths between u and v, **including** paths not subject to the end-edge requirement. Consequently if there are more than three such paths, at most two edges incident with u or v together hit all of them.

The last assertion about all paths uses a small physical check. Without the degree conditions on the remainder, examples below give triples at every power in the statement and are free of *all* dyadic cycles. Thus a new global argument is required to use the restrictions.

## One shared segment

For paths P,Q as above, each shared internal site with positions i,j counted from u satisfies
\[
                              i+j=L-1\ \text{or}\ L+1.          \tag{1}
\]
Indeed the two prefixes give a nonzero even edge set by symmetric difference, since their first edges differ. Its size is at least g. The same holds for the suffixes, so \(g\le i+j\le 2L-g\). Equality \(i+j=L\) would give an even-cardinality nonempty even edge set of size at most L. Two cycles would need at least \(2g\) edges, and one would have to have length L, excluded.

The paths meet internally since otherwise they give a \(2L\)-cycle. Each common internal vertex has a shared incident edge by the degree bound. Thus the common interior consists of c disjoint segments with a total of t edges, \(t\ge c\ge1\). The union has \(2L-t\) edges and \(2c\) vertices of degree three, the rest of degree two. Its cycle rank is \(c+1\).

Here is the short rank estimate needed to show \(c=1\). In a connected subcubic graph of rank at least three, keep a spanning tree and three more edges, then prune leaves. The rank-three remainder has four cubic sites. Suppress bivalents, retaining multiplicities and loops. The resulting connected cubic multigraph either is a complete graph on four sites or has two vertex-disjoint cycles, allowing loops and parallel pairs. A loop leaves a cycle on deleting its site by the edge count. With a parallel pair and no loops the other two sites have at least two edges between them. Two disjoint physical cycles with a connector cost at least \(2g+1\). In a subdivision of the complete graph each edge of the kernel is on two of its four triangles, so there are at least \(2g\) physical edges.

For \(c\ge2\) the budget is at most \(2L-2=2g\). Thus we have exactly a subdivision of that complete graph, \(c=t=2\), and all four kernel triangles have physical length g. Opposite kernel edges consequently have equal lengths, say a,b,d with \(a+b+d=g\). The two single shared edges have four distinct cubic ends, so take \(a=1\). The two four-corner cycles of lengths \(2(a+b),2(a+d)\) are even, at least g and different from L. Thus \(a+b,a+d\ge L/2+1\), impossible since \(2a+b+d=L\). This proves the single-segment assertion. Parallel orientations on it increase i+j by two along each edge, so by (1) the length must be one.

## Excluding the transitive order

With three paths a common internal site of all three would give three pair sums of positions all odd by (1). This is impossible. Each pair of shared segments lies on one of the three paths, giving a tournament on the segments by their order from u to v.

Use half-edge distances to the midpoint of each shared segment. For a pair of paths sharing X, their distances from u to this midpoint sum to L if their orientations on X agree and to \(L\pm1\) otherwise. This follows by averaging (1) at its two ends. The same holds from v. All distances from u or v to a shared midpoint are at least \(3/2\).

If the three orders are transitive, call them AB, AC, BC. Write x and \(x'\) for the first midpoint distances at A from u on AB and AC. Write z and \(z'\) for the last midpoint distances at C from v on BC and AC. At B let y denote its distance from u on BC, and w its distance from v on AB. The three gaps between successive midpoints have total
\[
                 3L-(x+x')-(z+z')-y-w\ \le\ 3L-2g-3=g .
\]
They form a central simple cycle after omitting any retraced half-segments. More precisely the three open connectors outside A,B,C have pairwise disjoint interiors. At each joint use the shared segment if the two connectors end on opposite sides, and only the endpoint if they end on the same side. The resulting length is at most the displayed sum, so equality is compulsory.

Thus \(x+x'=z+z'=g\). Both A and C have opposite orientations on their two traversals. We have \(y=w=3/2\), so B has length one and parallel orientations. Write \(t_A,t_C\) for the lengths of A,C. Use the prefix of AC to A, the AB connector to B and the reversed prefix of BC. The first switch occurs at a common endpoint of A by opposite orientations, the other at a common endpoint of B by parallel orientations. The simple cycle has length
\[
       (x'-t_A/2)+(L-x-w-t_A/2-1/2)+(y-1/2)
                          =g+x'-x-t_A .
\]
Hence \(x'\ge x+t_A\). From v one similarly has \(z'\ge z+t_C\). This gives \(x'+z'\ge g+(t_A+t_C)/2\ge L\), leaving no room for the AC connector. The transitive order is impossible.

## In the cyclic case

Number the segments so path i uses \(X_i\) first and \(X_{i+1}\) last, modulo three. Write \(t_i\) for the shared length, \(x_i\) for the length before \(X_i\) on path i, and \(y_i\) for the length after \(X_i\) on path \(i-1\). These last two lengths measure the actual arms outside the shared segment. Call a segment parallel if its orientations agree, reversed otherwise. Write \(p_i=1\) for parallel and zero for reversed. By the midpoint sums,
\[
    t_i=1,\quad x_i=y_i\quad\text{if parallel},\qquad
                  |x_i-y_i|=1\quad\text{if reversed}.
\]
At a parallel segment the outside arms from u and v arrive at opposite ends, at a reversed segment at the same end. Thus there are three internally disjoint u,v routes, one at each segment, with odd lengths
\[
                  h_i=x_i+y_i+p_i t_i .
\]
Write \(H_0=\sum h_i\) and \(T=\sum(1-p_i)t_i\). Each pair sum is even and at least g, hence at least \(L+2\) by exclusion. The three connectors form a central cycle which uses the parallel segments in full and none of the interiors of the reversed segments. Its length is \(3L-H_0-2T\), by summing the original three path lengths. Consequently
\[
                 3L/2+3\le H_0\le2L+1-2T,
                 \qquad T\le L/4-1.                            \tag{2}
\]
This also gives \(h_i\ge 3+2T\) by adding the two pair sums involving i.

## Specialization at eight

Now \(T\le1\) and \(H_0\) is 15 or 17. For total 15 the pair bounds force \(5,5,5\). For total 17 all segments are parallel and the options are \(3,7,7\) and \(5,5,7\). Two sevens cannot occur, since the path between those two segments would spend \(3+1+1+3=8\) before counting its positive connector.

Either total 17 or total 15 with \(T=1\) gives a central cycle of length seven and two consecutive parallel segments with \(h_i=h_{i+1}=5\). The path between them uses a two-edge connector. The two entrance ends from u have distance three along this portion of the central cycle, using the first segment and the connector. Its complementary arc of length four together with the two two-edge arms from u gives an octagon. Thus \(T=0,H_0=15\).

There are three single shared edges \(a_i b_i\), paths of length two from u to \(a_i\) and from \(b_i\) to v, and connectors of length two from \(b_i\) to \(a_{i+1}\). All other sites of these paths are distinct. The order is seventeen. The three displayed u,v paths go round one connector each.

The [finite check](check_equal_paths.py) examines the six sites subdividing the outer arms and the three sites subdividing the connectors. These are the only places where an additional edge can reach the configuration in a subcubic host. For each pair of these sites list all simple internal path lengths d. An outside path of length r, with interior off the configuration, requires \(r+d\ge7\) and \(r+d\notin\{8,16\}\) for every d. An already present edge cannot be added again. For \(1\le r\le6\) the only surviving options have \(r=6\) between two connector sites. Thus a further u,v path of length eight cannot leave the configuration. Even its first excursion would need at least two edges from each end to reach such sites. Inside, the only paths of length eight are the three displayed, also checked directly.

For the endpoint transversal assertion put each first edge on one side of a bipartite graph and each last edge on the other. Join them for an eight-edge path with this pair. A matching of size three would give the triple and therefore exactly three paths. Otherwise a vertex cover of size at most two exists by the bipartite matching theorem.

## An obstruction with many unsupplied sites

For every power \(L\ge8\) put \(q=L/4\). Use the same six vertices \(a_i,b_i\), and u,v. Keep the three shared edges. Give each of the six outer paths length q and each of the three connectors length \(2q-2\). The three paths with one connector and two shared edges have length L, with all first and all last edges distinct. The order is \(3L-7\).

The simple cycle lengths of this graph, allowing coincidences between formulas, are
\[
          4q-1,\quad 4q+2,\quad 6q-3,\quad 6q-2,\quad
          6q-1,\quad 6q+1,\quad 8q-4,\quad 10q-5 .
\]
The checker enumerates the eight-site kernel retaining the coefficients of q symbolically. The smallest length is \(L-1\), the first power above that would be L and the last expression lies strictly between \(2L\) and \(4L\) for \(q\ge4\). The intermediate expressions lie strictly between L and \(2L\). At \(q=2\) the last expression is fifteen. Thus no physical dyadic occurs. These graphs have \(3L-15\) bivalent sites. They do not test the full minimum-degree premise.

## Replay

Run with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_equal_paths.py
~~~

The [receipt](check_equal_paths.txt) includes the symbolic kernel, the 36 terminal pairs and a direct generation of the two ordered triples after the first path has been labelled and the other two paths receive new names in order of first appearance. The general single-intersection and cyclic-order arguments are written proofs. Only the small controls and extension test use enumeration.
