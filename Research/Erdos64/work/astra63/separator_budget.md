# Width of a terminal network with disjoint consecutive cuts

Let \(H\) be finite, simple, with distinct bivalent vertices \(s,t\),
\(d=\operatorname{dist}_H(s,t)\ge3\), and \(b\) the maximum
length of a simple \(s,t\) path. Suppose \(H+st\) is 3-connected
and \(H\) has no square. All degrees other than the two prescribed
ones may be arbitrarily large.

**Theorem.** Choose an inclusion-maximal chain of separating pairs
as below. If consecutive pairs are disjoint and \(b\le2d\),
the chain has at most **five pairs** including the two end pairs.
The inequalities below also bound the variation within each region
and at the ends. No cutoff or enumeration is used.

This is one case of the [two-defect detour problem](../shore_push/detour_replay/README.md).
The extra connectivity and nonoverlap conditions are substantial.
For example a [minimal violating graph](../shore_push/LeastDetourBlock.md)
could have a triangle attached at a single site.

## Cutting the physical graph

Every interior separator of \(s,t\) has at least two vertices.
Indeed each end has a surviving neighbor after one deletion, and if
the ends were then separated, deleting also one end would disconnect
the completion. After removing any separating pair there are exactly
two components since restoring the one edge \(st\) makes the
remainder connected. Both members have neighbors in both components
by minimality of the separator.

Order the separating pairs by inclusion of their open \(s\)-components.
The least and greatest pairs are \(N(s),N(t)\), since any surviving
neighbor of an end is on its side. If \(X<Y\), all of \(X-Y\)
is in the open left side of \(Y\) by adjacency to the left side
of \(X\). The right side of \(Y\) is contained in that of \(X\),
and the reversed assertion holds for \(Y-X\). In particular a site
belongs to an interval of pairs. Take a maximal chain. When consecutive
pairs are disjoint they are therefore all pairwise disjoint.

For consecutive pairs \(X,Y\) take the region outside the open
left side of \(X\) and open right side of \(Y\). Keep its edges
except those within either pair. Add one edge on each pair for the
cap. If the region has at least four vertices this cap is 3-connected.
Indeed, after at most two deletions every component meets a surviving
pair, or it would also be separated in \(H+st\) since all outside
edges leave at a pair and both \(s,t\) are exterior. Surviving sites
of each pair form a clique. Disconnection would then leave both pairs
represented and separate their survivors. The deletion separates
\(s,t\) in \(H\), since a passage would have a subpath between
the interfaces in this region. Hence the deletion is a separating
pair. Its left component contains the entire left side of \(X\)
and at least one surviving site of \(X\), and its right component
strictly contains that of \(Y\) in the same way. This contradicts
maximality. See also the [strip construction](../shore_push/VertexSeparatorLimit.md).

## Two independent paths per comparison

Index the regions from 1 to \(k\). With disjoint pairs use the
[local quantities](cell_two.md) \(A_i,B_i,G_i\). In a region, a
proper route has no internal port. Take the minimum matching sum of
shortest proper lengths for \(A_i\), the maximum matching sum of
longest proper lengths for \(B_i\), and the maximum matching sum of
longest unrestricted lengths within the region for \(G_i\).
The [three-path lemma](chart_ports.md) gives \(G_i\ge3A_i\).
The [sharp excess lemma](cell_two.md) gives
\[
       e_i=G_i+B_i-4A_i\ge2.
\]
There is also an [independent rigidity proof](port_variation.md)
for the zero-variation case.

Use the two unit edges out of \(s\) and two into \(t\).
At each region choose a matching and a route for each matched
pair. Concatenate according to the actual sites. The two resulting
paths are tested **separately**. They can share vertices and edges.
Each path is simple whenever the regions using unrestricted routes
are nonconsecutive. Indeed a proper neighbor can meet a route only
at its matching interface site, and nonneighbors have disjoint
vertex sets. Discarding physical edges inside the interfaces is safe
for all these witnesses.

Put \(S=\sum_i A_i\). Shortest matching choices give \(2d\le4+S\).
For any independent set \(I\) in the index path,
\[
      2b\ge4+\sum_{i\in I}G_i+\sum_{i\notin I}B_i.
\]
Adding the two parity choices gives
\[
  4b\ge 8+4S+\sum_i e_i,\qquad
  4(b-2d)\ge\sum_i e_i-8+4(4+S-2d).
\]
This proves the theorem. If there is just one region, selecting it
alone gives \(b\ge 3d-4\), so narrowness forces \(d\le4\).

## How much freedom is left

At a pair \(X\) use its closed left side, discarding all edges
internal to separator pairs. For each \(p\in X\)
let \(U(p)\) be the longest simple path length from \(s\) to \(p\),
\(F(p)\) the longest avoiding the other member and \(f(p)\) the
shortest avoiding the other member. Set
\[
      W=\sum_{p\in X}(U(p)+F(p)),\qquad
      Z=\sum_{p\in X} f(p).
\]
At the first pair \(W=4,Z=2\). Across a disjoint region
\[
 W'\ge W+G_i+B_i,\qquad Z'\le Z+A_i.
\]
Indeed extend the two clean longest prefixes by the unrestricted
matching, and the two unrestricted prefixes by the proper longest
matching. Every choice leaves the new endpoints distinct in its own
matching, and a proper last route avoids the other new site.
Shortest proper prefixes concatenate in the same way. At the last
pair \(W\le4(b-1)\) and \(Z\ge2(d-1)\).
Consequently under narrowness the sum of all \(e_i\) plus all
nonnegative losses \(W'-W-G_i-B_i\) and \(4(Z+A_i-Z')\) is at
most eight. This also holds in reverse order.

In particular in the **first** region the two longest clean paths
to its right pair, including the step out of \(s\), have sum
at most \(2+B_1\) plus the first long-path loss, since the
unrestricted ones already have sum at least \(2+G_1\). The shortest
clean paths have sum \(2+A_1\) minus a quarter of the first
short-path loss. Thus
\[
 \sum_{p\in X_1}(F(p)-f(p))\le
 B_1-A_1+8-\sum_i e_i\le 8-2(k-1).
\]
Here \(X_1\) is the right pair of the first region. After dropping
edges within the separator pairs, this controls
all simple paths arriving for the first time at the two exits,
including those using both neighbors of \(s\).

## Overlap is a separate issue

Across \(\{a,w\},\{z,w\}\) take a longest \(a,z\) path avoiding
\(w\) of length \(B\) in this region. Such a path exists by
connectivity after deleting \(w\), truncating at the interfaces.
Then \(F'(z)\ge F(a)+B\), \(U'(z)\ge U(a)+B\) and
\(U'(w)\ge F'(w)\ge U(w)\), since the new site \(z\)
was absent from the old side. Thus
\[
                   W'-W\ge 2B+U(w)-F(w).
\]
This bound need not suffice to pay four times the increase in
\(Z\). A stationary site may persist through many regions. A
route using that site internally on both sides of a clean region
can repeat it. The alternating argument needs the disjointness
assumption above.
