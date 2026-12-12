# The individual exit charge after a terminal triangle

Use the [individual charge](exit_charge.md) after an initial string
of elementary overlaps and then one disjoint cell \(X\). Keep
the actual triangle at \(s\) in the prefix. The cell has entry
pair \(a,b\), exit pair \(x,w\), and no edges within those pairs.
The cap \(J=X+ab+xw\) is 3-connected. Throughout, the physical
graph has no square or octagon. With the lengths measured in this
prefix through the cell, set
\[
                   c_x=U_x+F_x-2(f_x+f_w).
\]

* After **one** elementary overlap, \(c_x,c_w\ge0\). Both can be
  zero simultaneously, even in a full terminal graph.
* After **two** elementary overlaps, \(c_x,c_w\ge1\).

The [terminal ladder description](overlap_ports.md#final-balance)
gives the two shapes. For one overlap the prefix before \(X\)
is a triangle \(s,u,b\) with the additional edge \(ua\).
For two it is a triangle \(s,u,v\) with edges \(ua,vb\).
An edge \(ab\) would give a square in either case. An edge \(xw\)
if present is omitted from the prefix. We prove the claims for
\(x\), with the other exit symmetric.

## A simultaneous zero

In the one-overlap shape take \(X\) to be the pentagon
\(a,x,r,k,w,a\) with \(b\) joined to \(r,k\).
Its cap is the triangular prism. Let \(E\) denote the prefix.
Its cycle lengths are \(3,5,6,7\). Inside \(X\) these are
\(3,5,6\). A cycle using \(u\) uses the triangle or joins the
edge \(ua\) to a three- or four-edge \(a,b\) route in \(X\)
and a one- or two-edge \(b,u\) route.

In \(E-w\) the \(s,x\) routes via \(a\) have lengths three and
four, and those via \(r\) have lengths three through five.
The unrestricted route \(s,u,a,w,k,b,r,x\) uses all eight sites.
Reflection exchanges the exits. Thus
\[
 (f_x,f_w)=(3,3),\qquad(F_x,F_w)=(5,5),\qquad
 (U_x,U_w)=(7,7),\qquad c_x=c_w=0.
\]

### A full graph realizing the prefix

Expand every vertex of the Petersen graph to a triangle, assigning
its three original incidences to distinct corners. Call the result
\(Y\). It is 3-connected by the triangle expansion argument in
[the port notes](port_variation.md). Each nontriangle cycle visits
a simple cycle of the Petersen graph, using at least one internal
edge at each visited triangle, so has length at least ten.
Choose two external edges \(xw,ij\) in \(Y\) with distinct ends.
Delete \(xw\) and subdivide \(ij\) at \(t\) to obtain the tail
\(T\). Glue \(T\) to \(E\) just at \(x,w\) to obtain \(H\).
Every \(x,w\) route in \(T\) has length at least nine since it
would close with \(xw\) in \(Y\) before subdivision. Thus \(H\)
has no square or octagon. The terminals \(s,t\) are bivalent and
at distance at least three.

For completeness, \(H+st\) is 3-connected. Augment \(E\) by
a site \(z\) joined to \(s,x,w\). This graph is 3-connected.
Deleting \(s\) leaves a subdivision of \(J\). Deleting \(u\)
leaves a subdivision of \(J-ab\) with the ear \(b,s,z\), and
deleting \(z\) leaves a subdivision of \(J-xw\) with the ear
\(u,s,b\). All three remainders are 2-connected. If two original
sites of \(J\) are deleted, the surviving sites still connect via
the subdivided edges, and the path \(u,s,z\) touches at least
one survivor. Similarly augment \(T\) by a site joined to \(t,x,w\).
This amounts to subdividing both chosen edges in \(Y\) and joining
the subdivision sites. Deleting either new site leaves a subdivision
of a 2-connected graph, and after two old deletions the new sites
are joined and have a surviving neighbor.

Now delete at most two sites of \(H+st\). If one deletion is
strictly inside each piece, both remainders are connected by the
augmented graphs and share \(x,w\). If the deletions lie in a
single piece and at most one is shared, the opposite piece is
connected and realizes the auxiliary site for that piece, using
\(st\) if available. If both shared sites are deleted, \(E-x-w\)
is connected by inspection and \(T-x-w\) is connected by
3-connectivity of \(Y\). The edge \(st\) joins them.

The pairs \(\{u,b\},\{a,b\},\{x,w\}\) occur consecutively
at the start of a maximal separator chain. The first transition
adds just one vertex to the open left side. In the second, an
intermediate separator would separate surviving members of
\(\{a,b\}\) from those of \(\{x,w\}\) inside the cell, contrary
to 3-connectivity of \(J\). This example concerns the individual
charge. No global upper bound on the terminal detour is claimed.

## Common reductions for the lower bounds

Put \(G=X-w\). It is a chain of blocks from \(a\) to \(b\)
since \(G+ab=J-w\) is 2-connected. Every component left by
deleting one vertex of \(G\) must meet a surviving member of
\(\{a,b\}\). Let \(d,L\) be the minimum and maximum lengths
of paths in \(G\) from either entry to \(x\), allowing the other
entry internally. Define \(M\) similarly for the maximum in \(X\).
In both shapes \(F_x\ge2+L\) and \(f_x\le2+d\), using prefixes
of length two to each entry avoiding the other entry. Also
\(U_x\ge2+M\).

Here are two elementary observations used below.

1. If no \(a,x\) path in \(G\) uses \(b\) and conversely, then
   \(x\) either is a cutvertex or lies strictly inside a nonbridge
   block between the two end blocks. Indeed if the first block
   contains \(x\) away from its junction, a two-fan in that
   block gives a path from \(b\) through \(a\) to \(x\).
   For a single nonbridge block use the same two-fan directly.
   A single bridge cannot contain three distinct sites.
2. In a 2-connected graph the path lengths from two distinct
   sites \(p,q\) to a third site cannot both be fixed. Take a
   cycle through \(p,q\). If the third site is on the cycle
   or reaches it first away from \(p,q\), the two sites would
   both have to be antipodal to the contact. Otherwise the
   third site has access first to each of \(p,q\), by
   2-connectivity. Comparing each such access with the other
   followed by the same arc gives a contradiction. In particular,
   in a connected graph with fixed lengths from \(a,b\) to \(x\)
   and with neither route allowed through the other entry,
   there is a single meeting site \(r\), possibly \(x\), such
   that \(a,b\) are in separate components off \(r\) and both
   reach \(x\) through \(r\). Indeed in the block tree the three
   routes meet at a vertex or at a block with three distinct
   attachment sites. The latter would contradict the observation
   by fixing the routes outside that block.

We will also use the [punctured graph lemma](apex_width_one.md).
In a chain of blocks every nonbridge block with all its internal
bivalents linked to a common exterior site has positive spread
between its chain ends. If the spread is one, that block is a
triangle. The choices concatenate independently at junctions.

### A tight chart starting in a nonbridge

Suppose no route in \(G\) from either entry to \(x\) visits the
other entry. Consider a chart traversal
\[
                         i\ \to w\ \to j\ \to x
\]
where \(i,j\) are the two entries in some order. Suppose the
first block \(K\) of \(G\) at \(i\) is a nonbridge, \(iw\)
is absent, and the first channel is shortest and cannot be lengthened while
keeping the other two unchanged. Then that first channel has
length two. The block \(K\) is a triangle \(i,h,r\) with
junction \(r\) and \(hw\) an edge.

Indeed the proof of the
[rigid terminal branch](exit_charge.md#a-rigid-terminal-branch)
applies inside the cell. The \(j,x\) channel must pass through
the last junction, so the \(w,j\) channel stays in the last
block off that junction until \(w\). Any path from \(i\) to
\(w\) in \(K-r\) with its links to \(w\) can replace the
first channel. At least one such link exists by deleting
\(i,r\) in \(J\). When the original first channel is shortest
among these alternatives, all lengths are fixed. This shortest
condition holds in both uses below by tightness of the chart.
Deleting \(r\) and one further site in \(J\) shows that this
graph is a block chain between \(i,w\). Its internal bivalents
see \(r\), so it is a path by the punctured graph lemma.
The entry \(i\) must see \(r\) as well since it has degree
at least two in \(X\). Three successive neighbors of \(r\)
would give a square, leaving only \(i,h,w\) as asserted.

## One overlap

The graph obtained by deleting \(w\) from the prefix is
2-connected. It is \(G+ab\) with \(ab\) subdivided at \(u\)
and the ear \(u,s,b\) added. Its internal bivalents see \(w\),
and it is not a triangle. Thus \(F_x\ge f_x+2\).

Take a chart traversal from the
[complementary chart lemma](chart_ports.md) ending at \(x\).
The prefix to \(a\) can have length two, and the prefix to \(b\)
can have length one or two, each avoiding the other entry.
Thus a channel from \(a\) to an exit \(j\) has length at least
\(f_j-2\), and one from \(b\) has length at least \(f_j-1\).
For the traversal \(a,w,b,x\) we obtain
\(U_x\ge f_x+2f_w-2\), as required. For \(b,w,a,x\) we obtain
\(U_x\ge f_x+2f_w-3\).

A negative charge therefore requires the second traversal and
equality throughout. In particular \(F_x=f_x+2\), \(L-d\le2\),
and the three channels have lengths \(f_w-1,f_w-2,f_x-2\).
There is no \(a,b\) path in \(X\) of length two, by the square
through \(u\). Thus no route in \(G\) from an entry to \(x\)
visits the other entry, since that would add at least three
to a route of length at least \(d\).

We have \(f_w\ge3\), so \(bw\) is absent. The first block at
\(b\) is a nonbridge by degree. The tight-chart argument gives
a triangle \(b,h,r\), with \(hw\) present, \(f_w=3\), and \(wa\)
a direct edge. If \(r=x\), then \(bx\) gives \(f_x=2\),
contradicting the positive length \(f_x-2\) of the third channel.
Otherwise \(a,x\) are connected in \(G-r\), and any such route
has length at least \(f_x-2\). Use \(s,u,b,r,h,w,a\) and this
route, which misses \(b,h\) since these are cut off by \(r\).
This exceeds the supposed value of \(U_x\), proving \(c_x\ge0\).

## Two overlaps

Both entries admit prefixes of lengths two and three avoiding
one another. Every \(a,b\) path inside \(X\) avoids lengths
four and five by the two exterior paths of lengths four and three.
Let \(\rho\) be the minimum length in \(X-x\) from either entry
to \(w\). Now
\[
 f_x=2+d,\quad F_x=3+L,\quad f_w=2+\rho,\quad U_x=3+M.
\]
Indeed a simple path enters the cell at one entry and cannot
use the exterior to move to the other after that first visit.
Write
\[
 S=L-d,\qquad T=M-d-2\rho,\qquad c_x=S+T-2.
\]
Here \(T\ge0\) by a chart ending at \(x\). At \(T=0\)
its three channels have lengths \(\rho,\rho,d\).

### The spread S is at least two

Suppose \(S\le1\). No route in \(G\) from one entry to \(x\)
can visit the other since they are nonadjacent. Use the block
chain of \(G\).

First let \(x\) be a cutvertex. Each chain from an entry to \(x\)
consists of bridges, possibly with one triangle, by the punctured
graph lemma with apex \(w\). A triangle can occur only first.
Otherwise its third vertex and the site just before its entrance
both see \(w\), giving a square. Here an initial entry incident
with just one bridge in \(G\) also sees \(w\) by degree.
There is at most one bridge after a triangle. Otherwise its
third vertex and the first vertex after its far junction see
\(w\), again a square. A pure bridge chain has at most two
edges since its vertices before \(x\) all see \(w\).

Thus each side has minimum length one or two. If neither
side has a triangle, the two neighbors of \(x\) both see
\(w\), impossible. If there is a triangle and the sum of
the minima is at least three, the two sides supply a length-four
\(a,b\) path by taking zero or one extra edge. If the sum
is two, each side still supplies a neighbor of \(x\) seeing \(w\),
using the third vertex of any triangle. This is again a square.

Otherwise \(x\) belongs to a nonbridge block \(B\) entered at
distinct sites \(p,q\) from the two sides. We justify the
following description of \(B\). It consists of \(pq\) and a path
from \(p\) to \(q\) through \(x\) with the two arms equally long.

To see the edge \(pq\), take any cycle through \(p,q\) in \(B\).
If \(x\) is on it, or can reach it first at a third site,
compare the arcs to that contact. Each of \(p,q\) lies within
half an edge of the antipodal point, by spread at most one.
They are therefore adjacent on the cycle. If all first contacts
are \(p,q\), there are accesses to both by 2-connectivity.
Comparing direct accesses with the opposite access plus an arc
gives length at most one for either arc, impossible.

In \(B-pq\) take arbitrary paths \(p\) to \(x\) avoiding \(q\)
and \(q\) to \(x\) avoiding \(p\). Prepending \(pq\) to either
and comparing with the other shows their lengths are equal,
say \(h\), since both spreads are at most one. Each spread
in \(B\) is now exactly one. In \(B-pq\) a route through the
other site would cost at least \(h+2\), so all routes to \(x\)
from either site have length \(h\). Since \(B-pq\) is a block
chain from \(p\) to \(q\), the meeting site in observation 2
must be \(x\). All blocks on its two arms are rigid and hence
bridges by the punctured graph lemma with apex \(w\). This
proves the description.

The chains preceding \(p,q\) must also be rigid since \(B\)
already contributes spread one from each side. Thus both are
nonempty strings of bridges and all vertices before \(p,q\)
see \(w\). Each string has at most two edges. Joining them
with \(pq\) forces both to have just one edge to avoid lengths
four and five. If \(h>1\) the first neighbor of \(p\) toward
\(x\) on the long arc is bivalent in \(G\) and sees \(w\),
giving a square through \(a,p\). If \(h=1\) the route through
\(x\) gives the forbidden length four between \(a,b\).
This proves \(S\ge2\).

### Equality in the chart cannot persist when S is two

Suppose \(S=2,\ T=0\). The chart gives an \(a,b\) path via
\(w\) of length \(2\rho\). Thus \(\rho\ne2\).

If \(\rho=1\), both entries see \(w\) so they have no common
neighbor in \(G\). No \(G\)-route to \(x\) from an entry can
visit the other, since this would add at least three. Prepend
to a longest such route the other entry followed by \(w\) and
the starting entry. This gives \(M\ge L+2>d+2\rho\).

Hence \(\rho\ge3\). If no route in \(G\) from either entry to
\(x\) visits the other, both end blocks are nonbridges since
neither entry sees \(w\). The tight-chart argument then gives
\(\rho=2\), a contradiction.

Suppose instead some \(a,x\) path in \(G\) visits \(b\),
renaming if needed. Every such path must start \(a,z,b\)
with a fixed \(z\), since the segment to \(b\) costs at most
two, and two choices would make a square. The same holds in
reverse if a \(b,x\) route visits \(a\).
In fact \(G\) is 2-connected. Otherwise the first block at
\(a\) is a nonbridge by degree, with its junction strictly
before \(b\) on the indicated route. Replacing the first
portion up to that junction by a path of length at least two
would yield a route through \(b\) with a longer initial
segment, impossible. The continuation does not return to the
first block because \(x\) is on the \(b\)-side of the junction.

In the connected graph \(G-z\), every path from \(a\) to \(x\)
avoids \(b\) and has length exactly \(d\), since prepending
\(b,z,a\) adds two. The same holds for \(b\). By observation 2
there is a meeting site \(r\) separating the \(a,b\) branches,
with \(x=r\) or beyond. Their distances to \(r\) agree and
are at least two since a common neighbor besides \(z\) gives
a square. Let \(A\) be the component of \(G-\{z,r\}\)
containing \(a\).

Only \(a\) in \(A\) can see \(z\). Otherwise follow a path
inside \(A\) from \(a\) to another neighbor of \(z\), then
go through \(z,b\) and use a \(b,x\) path in \(G-z\). This
last path misses \(A\), giving a forbidden longer initial
segment. Consequently \(G[A\cup\{r\}]\) is a block chain
from \(a\) to \(r\). Indeed deleting one vertex cannot strand
a component missing both ends since its only exits in the
2-connected graph \(G\) were through those ends. Its internal
bivalents see \(w\) and its paths from \(a\) to \(r\) all have
the same length, by using the same continuation to \(x\) in
\(G-z\). It is therefore a simple path. Its first internal
site sees \(w\), contradicting \(\rho\ge3\).

We conclude that \(S+T\ge3\), proving \(c_x\ge1\).
