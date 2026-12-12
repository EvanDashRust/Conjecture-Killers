# A six-edge spread without 3-connected completion

Let \(N\) be finite and simple, free of squares and octagons,
with distinct ends \(a,b\), at least one other vertex, and
degree at least three off the ends. Suppose \(N+ab\) is
2-connected. The ends can be leaves of the physical graph and
the edge \(ab\) may already be present.

**Theorem.** There are two simple \(a,b\) paths in \(N-ab\)
whose lengths differ by at least six, the longer having at
least eleven edges. They agree outside a
single two-terminal subgraph whose own local maximum exceeds
twice its minimum.

In the proof use \(C=N+ab\) and mark the edge \(ab\).
If \(C\) is 3-connected, use the [strict detour](cap_detour.md)
and [short path bound](short_paths.md) on \(N-ab\). With
extrema \(B,D\), we have \(B\ge11\) and \(B\ge2D+1\).
Thus \(B-D\ge\lceil (B+1)/2\rceil\ge6\).

Otherwise its order is at least four by degree at an internal
site. Take a separating pair \(x,y\) of \(C\). The surviving
ends, if any, lie in one component by the marked edge. Take
one component \(W\) of the deletion containing neither end,
leaving at least one other component. Use \(W\) with \(x,y\)
and all edges incident to \(W\). Every vertex of \(W\)
retains all neighbors and none of its edges is the marked
edge. Both contacts are seen, by 2-connectivity. The smaller
piece becomes 2-connected after adding \(xy\). Indeed
deleting one site cannot strand any component missing both
surviving contacts, by 2-connectivity of \(C\), and the
surviving contacts are joined. Apply induction.

If the pair is the two ends, we already have the required
paths. Otherwise a simple cycle in \(C\) through the marked
edge and any one edge incident with \(W\) exists by
2-connectivity. The cycle traverses \(W\) exactly once,
between \(x,y\). It cannot enter twice or return at a single
site since it also uses the marked edge outside. Replace that
segment by either inductive path and remove the marked edge.
Both witnesses are simple and use the exact same exterior.
This proves the theorem.

## Local consequence for any two-site cut

In a 2-connected graph \(D\) with prescribed distinct ends
\(s,t\), suppose a nonempty component \(W\) after removing
\(x,y\) contains neither end and consists of vertices of
degree at least three in \(D\). In the absence of squares
and octagons, the spread of simple \(s,t\) lengths is at
least six. Apply the proof above in \(D+st\) using exactly
this component, with the direct argument when the separator
is \(s,t\). Only the vertices of \(W\) need their degrees.
The same reasoning works with a 2-connected completion by the
end edge, even if \(D\) itself is not 2-connected.

In particular a 2-connected square- and octagon-free graph
with at most two bivalents has this spread between its two
bivalents. With minimum degree at least three it has the spread
between **any** two distinct vertices. Neither a spread nor
a pair differing by two controls a prescribed dyadic length.
