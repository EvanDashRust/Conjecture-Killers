# Strict exit estimate at an arbitrary-degree terminal

Consider a terminal \(s\) of degree at least two, on the side
of a separating pair \(\{x,w\}\) that is closest to \(s\)
after its neighborhood. We use the following precise local
hypotheses on a finite simple graph \(E\).

* There are no squares or octagons, and \(s,x,w\) are pairwise
  nonadjacent. The graph \(E+sx+sw+xw\) is 3-connected.
* Both \(E-w\) and \(E-x\) are 2-connected.
* Among neighbors of \(s\), each has a nonneighbor distinct from
  itself. This holds automatically at degree at least three since
  two neighbors of one neighbor in that set give a square through
  \(s\). At degree two we take the graph omitting any edge
  between the two neighbors.
* In \(E-s\), for each choice of doubled exit there is a chart
  to two distinct neighbors of \(s\), with no other use of the
  four selected ports. Unselected neighbors can appear internally.
  Here a [chart](chart_ports.md) consists of three simultaneously
  internally disjoint paths of three different cross types.

For each \(i=x,w\), use the minimum and maximum clean \(s,i\)
lengths \(f_i,F_i\), avoiding the other exit, and the unrestricted
maximum \(U_i\). Then
\[
                  U_x+F_x\ge 2(f_x+f_w)+1
\]
and the same holds at \(w\). This generalizes the
[bivalent estimate](exit_charge.md).

## A replacement from another neighbor

Let \(D=E-w\) and \(B=D-s\), connected since \(D\) is
2-connected. The [punctured graph lemma](apex_width_one.md)
gives \(F_x\ge f_x+2\), since \(D\) cannot be a triangle.
Use a chart with traversal
\[
           s,a\ \longrightarrow w\
            \stackrel{Q}{\longrightarrow} b\
            \stackrel{R}{\longrightarrow} x
\]
for two neighbors \(a,b\) of \(s\). This gives
\(U_x\ge f_x+2f_w-2\). If the desired strict estimate fails,
both inequalities are equalities. In particular
\[
                 |Q|=f_w-1,\qquad |R|=f_x-1,
\]
and \(f_w\ge3\), since at two both \(a,b\) would see \(w\)
and give a square.

Whenever \(y\) is another neighbor of \(s\) nonadjacent to \(b\),
a path from \(b\) to \(x\) in \(B\) cannot use \(y\), and
conversely. Its part between \(b,y\) would cost at least three
by square exclusion through \(s\), exceeding the clean spread
after prefixing \(sb\) and comparing with the suffix prefixed
by \(sy\).

We claim that one can choose such a \(y\), a site \(r\ne b,y\)
and a component \(A\) of \(B-r\) containing \(y\) but neither
\(b\) nor \(x\), with these properties:

1. \(Q-w\) misses \(A\) and \(r\).
2. \(R\) can be chosen to miss \(A\) and, unless \(r=x\),
   also \(r\), still disjoint from \(Q\) except at \(b\).
   In this replacement we only need \(R\) to have length at
   least \(f_x-1\). We no longer require the original
   \(s,w\) part of the chart.

If no single site separates \(b\) from \(x\) in \(B\), choose
any \(y\) as above. The block containing \(b,x\) may be a
bridge. The projection of \(y\) to that block has to be \(x\).
Otherwise a path from \(y\) to the projection and a path in
the block from the projection through \(b\) to \(x\) violate
the restriction. In a nonbridge block use a two-fan from \(b\)
if the projection differs from \(b\). Hence \(r=x\) works,
since \(Q\) avoids \(x\) and \(R\) ends there.

Otherwise let \(z\) be the last separating site on the block
chain from \(b\) to \(x\). Let \(V\) be the component of
\(B-z\) containing \(x\). Since \(D-z\) is connected, \(s\)
has a neighbor \(y\) in \(V\), necessarily nonadjacent to
\(b\). The route \(R\) uses \(z\), so \(Q-w\) lies in
the component at \(b\) of \(B-z\). In \(V+z\), meaning the
induced graph on \(V\cup\{z\}\), the sites \(z,x\) share
a block. The projection \(r\) of \(y\) to this block is not
\(z\), since \(V\) is connected. Also \(y\) is not itself
on the block. Otherwise a \(z,x\) path through \(y\)
would extend to the forbidden \(b,x\) path. Now keep \(R\)
up to \(z\), and complete it inside the block avoiding \(r\)
unless \(r=x\), possible by 2-connectivity or the single-edge
case. This proves both properties.

## The isolated side forces a triangle

In the graph on \(A\cup\{s,w\}\) with all physical edges,
\(w\) sees \(A\), since otherwise \(s,r\) isolate \(A\)
in the 3-connected completion. Every \(s,w\) path here can
precede \(Q\) and the chosen \(R\), so must have length exactly
\(f_w\), and the replacement \(R\) must also have length
exactly \(f_x-1\), by equality in the unrestricted bound. Deleting one vertex leaves every component touching
a surviving end. Indeed every exit from \(A\) goes to \(s,w,r\)
and we can delete \(r\) as well in the completion.

Thus this graph is a chain of blocks, each rigid between its
chain ends, and each bivalent internal site sees \(r\).
The rigid case of the punctured graph lemma leaves just one
simple path. All its internal sites see \(r\), so there are
at most two by square exclusion. Since \(f_w\ge3\), the path
is \(s,y,u,w\), and \(y,u,r\) is a triangle.

If \(r=x\), then \(f_x=2\), so \(R\) must use the edge
\(bx\), making a square through \(s,y,x,b\). Otherwise use
\(s,y,r,u,w\) before \(Q,R\), a simple path exceeding \(U_x\).
This proves the strict estimate.

## Consequence for a terminal graph

Let \(H\) be finite, simple, without squares or octagons,
\(s,t\) distinct and nonadjacent and \(H+st\) 3-connected.
Use shortest and longest physical \(s,t\) lengths \(d,b\).
There is **no terminal degree restriction** beyond that implied
by the hypothesis.

For \(d\ge3\) use a maximal chain of separating pairs of
\(s,t\) ordered by inclusion of the open side at \(s\).
Add the two end neighborhoods as boundaries, counting each only
once and allowing sizes greater than two. Call all pairs of the
chain except for the two boundaries interior pairs. Then
\(b>2d\) in each of these cases.

* \(d\le4\), without any chain condition.
* No interior pairs.
* The first and last interior pairs are disjoint from the
  respective closest boundaries, and successive interior pairs
  are disjoint.
* Under the same two end conditions, the interior steps admit
  [moving-site transport](moving_charge.md), including any one
  string of overlaps keeping a common site, or the
  [turn argument](turn_charge.md) for one string of
  non-elementary overlaps, or more generally several such
  strings with compatible available transitions between them.

Indeed \(b\ge9\) by the [short replay](short_paths.md).
Also \(H\) is 2-connected, as deleting one vertex from the
completion leaves a 2-connected graph, and then deleting the
added edge if present leaves it connected. Both \(H-s,H-t\)
are 2-connected. With no interior pairs the [single interval
argument](overlap_inner.md#the-single-interval) gives
\(b\ge3d-4\), which suffices for \(d\ge5\).

Otherwise, take the open side of the first interior pair
\(X=\{x,w\}\) at \(s\), together with the pair itself,
discarding any edge \(xw\). If \(s\) has at least three
neighbors, completing \(s,x,w\) to a triangle gives a
3-connected graph. Any component after at most two deletions
must meet that triangle, since otherwise it would be stranded
also in \(H+st\), with \(t\) outside. The survivors of the
triangle form a clique. The [first interval argument](overlap_inner.md#a-first-interval-with-a-separating-pair)
provides the charts. Deleting either exit from the physical
piece gives a 2-connected graph by the [deletion argument](overlap_inner.md#transport-through-some-nested-overlaps).
In that argument, any earlier separator is comparable with
the first pair and thus refines the chain.

If \(s\) is bivalent discard also the edge between its
neighbors if present. The [bivalent proof](exit_charge.md)
applies directly. For clarity, the region from its neighbor
pair to \(X\) has 3-connected cap by the
[region proof](separator_budget.md). Subdivide the first
pair edge with \(s\) and link \(s\) to \(x,w\). This
preserves 3-connectivity. When \(s\) survives, at least two
neighbors survive and the old connected graph after the
deletions can still traverse the subdivided edge whenever both
ends survive. Deleting \(s\) and at most one other vertex
leaves the old cap minus that other vertex and the edge, still
connected. Deleting either exit in the physical piece gives
a subdivision of the old cap minus that exit. The charts can
be taken entirely in the region.

Thus both charges are at least one from either end. Between
the interior pairs only the [region-cap argument](separator_budget.md)
and the stated local transports are used. They only require
the interfaces there to have size two. In particular proper
and unrestricted witnesses at the same site, paired against
one another at a common cut, give \(2b\ge4d+2\) also
when there is just one interior pair. This proves the assertions.
They do not justify assuming 3-connectivity of a completion
in the unrestricted detour problem.
