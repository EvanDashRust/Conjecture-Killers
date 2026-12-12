# Reassembling the blocks at a least obstruction

Use the [one-defect minimum](terminal_comparison.md#exact-reduction).
Suppose one exists, and call it \(H\), of order \(N\).
We minimize order, then size, then prefer a bivalent vertex.
No upper degree bound is imposed.

## The branch without a bivalent vertex

**If there is no bivalent vertex, \(H\) is 3-connected cubic.**
Indeed it is 2-connected and cubic by the minimum comparison.
Suppose two edges form a cut. There are two components after
their deletion since neither is a bridge. The ends of the
two edges on either side are distinct. Otherwise deleting
their common end disconnects the graph, and a singleton side
cannot have cut size two in a cubic graph.

Identify the two ends of one cut edge across the two sides,
and replace the other cut edge by a two-edge path through a
fresh vertex. The result is simple since the old sides were
disjoint with no other crossing edges. It has the same order
and size, with a vertex of degree four at the identification
and a sole bivalent at the new vertex. A simple cycle either
lies in one side, or traverses the new path and returns
through the identification. The latter cycle uses one simple
path on each side, and had exactly the same length using the
two original cut edges. This contradicts the last tie-break.

If two vertices could disconnect \(H\), each remaining
component would meet both vertices and have at least three
edges to them. Cubicity forces two components, three such
edges each, and no edge between the deleted vertices. One
component receives two edges from one deleted vertex and
one from the other. Adjoining the first vertex to this
component gives a two-edge cut, already excluded.

## The block chain at a bivalent vertex

Now suppose \(q\) is bivalent and \(B=H-q\). As in the
[block-chain argument](serial_alignment.md#the-independent-choices),
the nonbridge blocks \(B_1,\ldots,B_k\) go in series from
one neighbor of \(q\) to the other. Each has two distinct
ports of degree at least two within the block and every
other vertex has degree at least three there. Each interface
is a bridge or an identification of ports, since an internal
vertex between consecutive bridges would be bivalent. Let
\(f\) count the identifications. Let \(L_i\) consist of the
lengths of simple paths between the two ports in \(B_i\).

**Both ports of every block are bivalent within the block.**
Indeed each block omits at least \(q\), so a port of degree
at least three would give a smaller graph with at most one
defect. This applies also for \(k=1\).

For \(k\ge2\) the following conclusions hold.

1. At most one interface is an identification.
2. If \(f=1\), every nonport in every block is cubic.
   The sole vertex of degree above three in \(H\) is the
   identified vertex, of degree four. Also, a cubic graph
   of order \(N\) and the same size exists with no dyadic
   cycle, made by joining all successive blocks by edges
   cyclically.
3. All block orders around the ring and both port orders
   in each block are allowed. At the original total number
   of linking edges, the two-edge path through \(q\) can
   be placed at **any** interface, and when \(f=1\) the
   identification can be placed at any other interface.

To prove this, take disjoint copies of the individual blocks.
Join successive ports around a ring by identifying them,
by one edge, or by two edges through a fresh vertex. Let
\(r\) count the total joining edges and use at most one
two-edge join. Before any duplicate-edge suppression the
order and size are
\[
        \sum_i |V(B_i)|+r-k,\qquad \sum_i |E(B_i)|+r .
\]
Each port has just one partner at an interface. Thus no
vertices of any one block are identified with each other,
and no two interfaces share a vertex. A simple cycle lies
in a single block or uses one simple port-to-port path in
each block and every joining edge. Indeed if a cycle leaves
a block it must enter and leave at distinct ports, since a
repeated interface would repeat a vertex or edge. Continuing
around the ring forces one transit in each block. Conversely
these choices concatenate to physical simple cycles since
the only shared sites are the successive identifications.
The cross-block lengths are exactly
\[
                               r+\sum_i L_i
\]
with a sum of sets. For \(k=2\) the two interfaces still
join **different** pairs of ports. The same reasoning
applies with at least one joining edge.

Originally \(r=r_0=k+1-f\), using one two-edge join.
Every arrangement under item 3 therefore has the same
order, size and set of cycle lengths as \(H\), and one
defect. It too is a minimum.

If \(f\ge1\), instead use \(f-1\) identifications and
make all other joins ordinary edges. Here \(r=r_0\ge2\)
still, with no duplicate edges even when \(k=2\).
The resulting graph has minimum degree at least three.
If it had any vertex of degree at least four, deleting an
incident edge would give a graph of the same order and
smaller size with at most one bivalent vertex. Hence it is
cubic. This excludes even one identification in this
arrangement, proving \(f=1\) and the other assertions.

## All smaller shifts

For \(k\ge2\), put \(T=r_0+\sum_i L_i\), the actual
through-\(q\) cycle lengths. Then \(T\) contains no
dyadic, but for **each** \(1\le j\le r_0\) it contains
a value \(2^{p_j}+j\) with \(p_j\ge2\).

Indeed realize \(r=r_0-j\) by \(r\) ordinary edges and
\(k-r\) identifications. The graph is strictly smaller
than \(H\) and has minimum degree at least three. Its
forced dyadic cannot lie in one block, so adding \(j\)
to its length gives a physical through-\(q\) length.
When \(k=2,\ r=0\), the two blocks share just the two
identified ports. If both blocks have an edge joining
their ports, retain only one copy. At both ports the
degree drops from four to three, still sufficient.
A cycle using the common edge is confined to one block
because the rest cannot switch blocks internally. Thus
the forced dyadic still gives a sum of a path in each
block. In this case the sumset could include the formal
value two, which is never used to infer a cycle.

Finally the [detour margin](detour_margin.md) gives
\(\max L_i\ge2\min L_i+2\) for every individual block.
Consequently
\[
                 \max T-2\min T\ge k-1+f .
\]
Neither this span nor the smaller shifts by themselves
assert the missing dyadic belongs to \(T\).

## If each menu has gaps at most two

Here is one restriction on where a missing length must
occur. Assume \(k\ge2\) and consecutive elements of each
\(L_i\) differ by at most two. Set \(P=\min T\),
\(Q=\max T\), \(W=\min_i(\max L_i-\min L_i)\).
Write \(A_i=L_i-\min L_i\) and let \(g\) be the smallest
odd number in any \(A_i\). Every block has both parities
by the [smaller-graph comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths),
so \(g\) exists and every \(A_i\) contains two consecutive
integers.

**Then at least one of**
\[
                        P-2,\quad P-1,\quad P+g-2
\]
**is dyadic.** In particular a dyadic lies in
\([P-2,P+W-2]\). When any block can lengthen its shortest
path by one, \(P\) must be one or two above a dyadic.

In fact take any dyadic \(D\) with \(D+2\in T\), available
by the shift \(j=2\). Represent \(u=D+2-P\) as a sum of
one element from each \(A_i\). If a positive element
could decrease by two, or two different elements could
each decrease by one, then \(D\) itself would occur.
Every positive element has a predecessor at distance one
or two. Thus at most one is positive. If \(u\le1\) we
are done.

Otherwise \(u\) comes from one block \(i\). For every
\(j\ne i\), the set \(A_j\) has no consecutive pair in
\([0,u-2]\). Its reflection about the sum \(u-2\) would
otherwise give two consecutive integers in \([0,u]\),
one present in \(A_i\), giving the forbidden sum.
Since \(A_j\) has a consecutive pair somewhere, its maximum
is greater than \(u-2\). Starting at zero and using gaps
at most two now shows that \(A_j\) in \([0,u-2]\)
consists of all even numbers there. In particular \(u-2\)
cannot be even. Also \(A_i\) cannot have an odd number
below the odd \(u\), since its complement to \(u-2\)
is available in \(A_j\). Therefore \(u=g\), as required.

There is a simultaneous restriction at the other end.
For any \(v,v+1\in A_i\), the whole interval
\[
           [\,P+v,\ Q-(\max A_i-v-1)\,]
\]
is present. Indeed the sum of the remaining menus has
gaps at most two by increasing one coordinate at a time,
and the two adjacent translates fill those gaps. Thus
neither the first nor any later dyadic can lie inside
any of these intervals.

## When the defect itself lies on a triangle

Let \(qst\) be the triangle, with \(q\) the bivalent
vertex. Its neighbors \(s,t\) are cubic. Write \(a,b\)
for their respective outside neighbors, distinct and
nonadjacent by square exclusion. Consider now the blocks of
\(X=H-\{q,s,t\}\), **changing** the chain under consideration.

**The chain of \(X\) has only bridge interfaces. All ports
are bivalent in their own blocks. At least one nonbridge
block has a gap of at least three between consecutive
port-path lengths.**

Indeed \(X\) is connected by 2-connectivity of \(H\).
An off-chain component attached only at one site would
again disconnect \(H\) when that site was removed. The
degrees at \(a,b\) are at least two, so the same block
description holds. Every block is smaller than \(H\) and
has internal degree at least three at every nonport, so
both ports must be bivalent by minimality. In particular
the outside neighbors \(a,b\) are cubic in \(H\).
Here let \(k\ge1\) count the new
nonbridge blocks, \(f\) the identifications, and \(L_i\)
their path sets. Cycles traversing the exterior of the
chain have lengths
\[
          T\ \cup\ (T+1),\qquad
          T=k+2-f+\sum_i L_i .
\]
The two return lengths via the triangle between \(a,b\)
are three and four.

If \(f\ge1\), then \(k\ge2\) and \(3\le k+2-f\le k+1\).
The reassembly above realizes \(r=k+2-f\) joining edges
with at most one bivalent vertex. This gives order
\(\sum_i |V(B_i)|+2-f=N-1\) and only old cycle lengths,
impossible. So \(f=0\). Permuting and reversing blocks
while keeping the terminal triangle preserves the original
order, size and cycle lengths.

Put \(P=\min T,\ Q=\max T\). The detour margin in each
block gives \(Q-2P\ge k-2\), hence \(Q+1\ge2P\), even
for a single block. If every block had consecutive gaps
at most two, increasing one coordinate at a time would
give gaps at most two in \(T\). Thus \(T\cup(T+1)\)
would contain the whole integer interval \([P,Q+1]\)
and in particular a dyadic. This proves the assertions.

## Gaps forced by independent length choices

In either chain let \(g_i\) be the largest consecutive
gap of \(L_i\). Split \(L_i\) into maximal runs of
consecutive integers. Let \(h_i\) be the smallest width
of such a run, where width is last minus first. Set
\(\epsilon=0\) for \(B\) and \(\epsilon=1\) for \(X\).
Then there is some block \(i\) with
\[
                  g_i\ \ge\ 2+\epsilon+\sum_{j\ne i}h_j .
\]
Indeed the possible cycle lengths being considered are
the block sum shifted by a constant and by \([0,\epsilon]\).
The extreme lengths span a dyadic by the margin. Fixing
one run per block gives an entire interval. Start with
the first runs and finish with the last runs, increasing
one run in one menu at a time. In a step at \(i\), the
next lower endpoint minus the previous upper endpoint is
at most \(g_i-\epsilon-\sum_{j\ne i}h_j\).
If all steps had this difference at most one there would
be no missing integer, proving the claim.

One can use as a lower bound on \(h_i\) the minimum number
of disjoint switchable triangles encountered by any port
path in the block. Here a triangle is switchable if its
nonports are cubic in the block and it contains at most one
port, which if present is bivalent there. A path meeting
such a triangle uses a single passage between two distinct
corners. With no port in the triangle it uses exactly two
of the three boundary edges by parity. With a port it
starts or finishes there and uses just one of the two
boundary edges. The passage can use one or two triangle
edges, with independent choices for disjoint triangles.
Thus the length of each path belongs to an interval whose
width is at least its switch count.

For \(B\) with \(k\ge2\) and all \(g_i\le2\), in fact
**every** block must have \(h_i=0\). Otherwise add to
each run of that block the sum of all other menus.
The latter has gaps at most two and positive width.
Each such addition fills an interval by the positive run
width. These intervals cover without gaps since consecutive
runs are separated by at most two and the other menus
contribute at least one unit of width. This again gives
a forbidden dyadic. In particular no port in that case
lies in a triangle whose other vertices are cubic
nonports in the block.
