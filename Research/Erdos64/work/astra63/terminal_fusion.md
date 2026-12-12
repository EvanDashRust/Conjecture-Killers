# Moving the terminals of a minimum two-pole

Use the lexicographically least (order, size) graph \(H\) from
[the unrestricted pole reduction](../shore_push/UnrestrictedPoleCuts.md).
Write \(s,t\) for its bivalents, \(d\) for their distance and
\(\mathcal D=\{4,8,16,\ldots\}\). A nonempty lexicographically
smaller simple graph of total deficiency
\(\sum_v(3-\deg v)_+\le2\) must contain a dyadic cycle.
All paths and cycles below are simple.

## Paths to arbitrary sites

* Every two distinct sites of \(H\) have a path whose length is in
  \(\{2\}\cup\mathcal D\).
* From either terminal \(s\) to any nonneighbor \(y\ne s\) there are
  two paths of lengths in \(\{2\}\cup\mathcal D\) using different
  first edges and different last edges. At least one length belongs to
  \(\mathcal D\). Their interiors may intersect.
* In \(H-t\), each of the three bivalents \(r\) has paths to every
  other site \(y\) of both an even length in \(\{2\}\cup\mathcal D\)
  and an odd length in \(\{1\}\cup(\mathcal D-1)\).

For the first assertion a common neighbor suffices. Otherwise merge
the two sites, dropping a possible joining edge. This produces a simple
smaller graph. If adjacent, the sites originally had degree sum at
least five, so the merger has degree at least three. No other degree
drops. A dyadic cycle must use the merged site and take one incidence
from each original site, giving the desired path.

For the second assertion merge \(s,y\). Without a common neighbor,
the merged degree is at least four, with at most one bivalent
elsewhere. Delete any one edge at the merged site and apply the same
argument. In the bipartite relation of first and last incidences of
dyadic paths, no one edge of \(H\) covers all pairs. Hence there is
a matching of size two.

With a common neighbor \(a\), it is unique by square exclusion.
Keep just one edge to \(a\) at the merger. Its degree is at least
three, and the loss at \(a\) costs at most one unit alongside the
possible remaining bivalent. The forced cycle cannot take the edge to
\(a\), since it could then lift using the same original site for both
incidences. Thus the forced path and \(say\) have the required
incidences.

For the last assertion, both neighbors of \(t\) were cubic by
minimality, so \(H-t\) has exactly three bivalents. Add \(ry\)
when absent to obtain the odd length. For the even length use a
common neighbor or merge \(r,y\). In the adjacent case where both
were bivalent the merger is itself bivalent, still leaving just two
deficiency units.

## An obligatory site

Suppose \(d\ge3\). Merge \(s,t\) to \(z\), obtaining a simple graph
\(J\) of minimum degree three with \(\deg z=4\). Its dyadic cycles
are precisely the images of the dyadic terminal paths in \(H\).
As in [the edge avoidance argument](../shore_push/GeodesicBottleneckAudit.md),
no edge belongs to every such cycle, and one can avoid any two edges
incident respectively to distinct sites of degree at least four. In
the latter assertion the high sites are nonadjacent. Indeed deleting
any high-high edge in \(H\) contradicts minimality, and the terminal
neighbors were cubic. The two edges therefore cost at most two units.

Let \(v\ne z\) be on every dyadic cycle of \(J\). Form a graph on
the incident edges of \(v\) by joining two when a dyadic cycle uses
them together. If this graph is bipartite, then for each proper
two-coloring at least one of the following holds.

1. There are two simple cycles in \(J\) meeting exactly at \(v\),
   each using both colors there, with **dyadic sum** of their lengths.
   If \(\deg v\ge5\) this can be done avoiding any one prescribed edge
   at \(z\).
2. \(v\) has degree four and splitting it according to the coloring
   gives another least two-pole with the split sites as its terminals.

Indeed, if the graph is bipartite each color has size at least two,
by single-edge avoidance. Split \(v\) into those two classes. There
cannot be a dyadic cycle visiting at most one copy, since its image
would miss \(v\) or take a monochromatic turn there. A dyadic cycle
visiting both copies gives exactly the two cycles in item 1 by
identifying the copies. If \(\deg v\ge5\) the split graph has at
most one bivalent and the same order and size as \(H\). Deleting
an edge at \(z\) makes it smaller at a cost of just one deficiency
unit, forcing item 1. Otherwise a dyadic-free split graph has exactly
two bivalents and must be connected by minimality applied to any
proper component. This gives item 2.

## Detour after splitting

For **either** outcome, the simple cycles of \(J\) using both colors
at \(v\) have maximum length greater than twice their minimum,
unless a triangle and a pentagon among them meet exactly at \(v\).
Their dyadic lengths are exactly the dyadic terminal lengths in
\(H\). The strict detour uses the finite computations of
[the cap theorem](cap_detour.md).

First \(J\) is 3-connected. Only deletions including \(z\) need
checking, by 3-connectivity of \(H+st\). The graph
\(R=J-z=H-\{s,t\}\) is connected. If it had a cutvertex,
[the end-block argument](../shore_push/FourPortFusions.md) would
give two internally disjoint dyadic terminal paths, impossible
at \(v\). Here are the details needed. The four terminal neighbors
are distinct bivalents of \(R\), and all others have degree at
least three. Each end block is a nonbridge block and needs two
of the four bivalents off its junction by minimality. So there
are exactly two end blocks, each with two such bivalents and a
junction of degree exactly two within the block. Join its two
interior bivalents by a fresh two-edge path. This smaller graph has
just two bivalents, forcing a path of length in \(\mathcal D-2\)
between the original pair within the block. They must therefore
be neighbors of opposite terminals. If the end blocks are disjoint,
these paths extend to the required disjoint-interior dyadic paths.
If they share their junction, take disjoint copies instead, join the
junctions by an edge, and join the two neighbors of \(s\) by an edge.
This has order \(|H|-1\) and two bivalents. A cycle using the new
edges lifts at equal length by identifying the junctions and using
the two-edge path through \(s\), a contradiction.

Now split \(v\) and add an edge between the copies. This preserves
3-connectivity. If neither copy is deleted, contract the joining
edge to check connectivity after up to two deletions. If both are
deleted use \(J-v\), and if just one is deleted the other retains
an attachment to the connected remainder since its class has at
least two incidences. Before adding that edge, the split graph has
no square. An octagon would have to visit both copies and project
to exactly the triangle-pentagon exception. The cap theorem now
applies outside the exception, since paths between the copies
correspond exactly to cycles using both colors.

## When all dyadic terminal paths are shortest

Suppose \(d\in\mathcal D\) and there is no dyadic terminal length
at least \(2d\). The following conditions are necessary.

* Every internal site common to all shortest paths has at least
  two entering and two leaving shortest-path edges. There is at
  least one such site. The entering and leaving colors extend to
  all its incidences so that the strict detour above applies.
* If \(H\) has maximum degree at most four, write the common sites
  in distance order, including \(s,t\). Between each consecutive
  pair all four combinations of first and last shortest-path edges
  occur, and their distance is at least **six** and is not a power
  of two.

Use the directed acyclic graph of shortest paths, with edges from
each layer to the next. Two internally disjoint shortest paths
would give a dyadic cycle, so an internal common site exists by
vertex Menger. At each such site the indicated edge counts follow
from single-edge avoidance. The turns are bipartite by their layer
orientation. In fact \(d\ne4\), since two edge-disjoint shortest
paths exist by edge Menger and their portions on either side of
an internal common site would each need length at least three by
simplicity and square exclusion. Thus \(d\ge8\), so \(J\) has no
square and the triangles through \(v\) pair disjoint incidences
there. No such triangle pairs an entering and leaving edge, as that
would shorten a shortest path. This also holds if the triangle uses
\(z\), since a triangle at \(z\) can only lift to a physical
triangle at one terminal when \(d\ge8\). Hence the remaining
incidences can be colored to keep every triangle monochromatic at
\(v\), removing the exception.

Under the upper degree bound, the two counts are exactly two.
For consecutive common sites \(u,v\), including the end
cases, their images in \(J\) are distinct and have degree four.
Deleting the opposite two edges at these sites forces every
prescribed combination.

Let the distance between \(u,v\) be \(l\). It exceeds one by
single-edge avoidance. There are two internally disjoint directed
routes between them by vertex Menger, since an intermediate common
site is excluded. Write these rails as \(A_i,B_i\) at relative layer
\(i\), for \(0\le i\le l\). Their union excludes dyadic \(l\),
including \(l=2\).

A directed path starting on the first rail and ending on the other
gives a segment from \(A_i\) to \(B_j\) internally avoiding both
rails, with \(0<i<j<l\). Take the first internal hit of the second
rail and the last preceding hit of the first. Comparing with the
two rails gives simple cycles of lengths \(2j\) and \(2(l-i)\)
through \(u\) and \(v\) respectively. Thus \(j,l-i\) are both at
least three and are not powers of two. This excludes \(l=3\).
For \(l=5\) both must equal three, giving the edge \(A_2B_3\).
The opposite combination similarly forces \(B_2A_3\), giving a
square with the two rail edges.

In particular, if the interior is cubic, every dyadic terminal
distance \(d\ge4\) forces an actual dyadic terminal length at
least \(2d\). The general case still allows longer nondyadic
terminal paths even when the shortest paths satisfy these
conditions.
