# Equality after one terminal triangle

Take the physical prefix \(E\) formed by the triangle \(s,u,b\),
the edge \(ua\), and a disjoint interval \(X\) with inputs \(a,b\)
and outputs \(x,w\). Only the inputs are shared with the earlier
piece. The physical graph is simple and has no square or octagon.
No edge \(ab,xw\) is in \(X\). Assume the following.

* The cap \(J=X+ab+xw\) is 2-connected, and only a whole side
  can meet every crossing in \(X\) in at most two vertices.
  Deletion of ports counts.
* Nonports in \(X\) have degree at least three. For a connected
  nonempty set of nonports with exactly two exterior neighbors, the
  lengths of paths between those neighbors with nonempty interior
  entirely in the set have spread at least three.

The second condition follows for a physical interval of the least
narrow core with all interior incidences retained by the
[hand estimate on two-contact pieces](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
and the two-contact minimum comparison there.

For each exit \(j\) let \(f_j,F_j\) be the smallest and largest
lengths from \(s\) avoiding the other exit, and \(U_j\) the largest
length allowing it. All paths are simple. Write \(Z=f_x+f_w\),
\(\Phi=\max U+\min F-2Z\), \(\Psi=U_x+U_w-2Z\) and
\(O=\min(\Phi,\Psi-1)\).

**Theorem.** We have \(U_j+F_j\ge2Z\) at both exits,
\(\Psi\ge2\), and hence \(O\ge0\). Equality \(O=0\) forces
exactly the six-cycle
\[
                 a,x,r,b,k,w,a
\]
with the single chord \(rk\) in \(X\). At both exits
\((f_j,F_j,U_j)=(3,5,7)\). In particular \(x,a,w\) gives a
physical two-edge path on this side. The example and lengths in
[the triangle prefix](triangle_exit.md#a-simultaneous-zero)
show equality is possible locally.

## The two unrestricted lengths

Use [complementary charts](chart_ports.md). Each traversal uses
three port-free channels, with no overlap except the indicated
successive ports. The two orders, after naming the exits temporarily,
are \(a,w,b,x\) and \(b,x,a,w\). Start each with its clean
two-edge approach from \(s\), using \(u\). Channels to \(j\)
from \(a,b\) respectively cost at least \(f_j-2,f_j-1\), by
using the short approaches \(s,u,a\) and \(s,b\).
Adding the two traversals gives
\[
                  U_x+U_w\ge3Z-5 .
\]
If \(f_j=2\), the edge \(bj\) is present and \(aj\) absent
by the square through \(u\). The channel from \(a\) to \(j\)
then costs at least two above its stated lower bound. This gives
\(\Psi\ge2\) whenever a short length is two, including when both
are two. It also holds for \(Z\ge7\). In the remaining case
\(f_x=f_w=3\), failure would make every channel tight. Then
\(a\) sees both exits, and the two channels from \(b\) in the
first traversal are disjoint apart from \(b\), each of length two.
Either edge from \(a\) can precede their concatenation in the
appropriate direction. Thus both unrestricted lengths are at
least seven, as desired.

## Small charge at one exit

Fix \(x\) and suppose \(U_x+F_x\le2Z\). Put \(v=F_x-f_x\).
We will prove
\[
        v=2,\qquad f_w=3,\qquad aw\in E(X),\qquad
        F_x=Z-1,\quad U_x=Z+1 .                           \tag{1}
\]
This is a version of [the individual zero lemma](weak_zero.md)
allowing branches after a port deletion.

For a proper path to \(x\) from \(a\), either of the approaches
\(s,u,a\) and \(s,b,u,a\) can precede it. From \(b\) use
\(s,b\) and \(s,u,b\). In particular \(v\ge1\), and the
spread of the proper lengths to \(x\) from either fixed input is
at most \(v-1\).

At least one of the two orders in this table exists by the charts.
The earlier channel bounds give
\[
\begin{array}{c|c}
  \text{order} & \text{lower bound on }U_x\\ \hline
  a,w,b,x & f_x+2f_w-2\\
  b,w,a,x & f_x+2f_w-3 .
\end{array}
\]
Since \(U_x\le f_x+2f_w-v\), we have \(v\le3\).
In either order a channel that can be varied by three while
retaining the other two is impossible. Even the short choice
already obeys all channel bounds.

## The trimmed chain

The graph \(X-w\) is connected. In \(J-w\) the added edge
\(ab\) can be replaced by the chart channels meeting at \(x\).
Keep the union \(H\) of all \(a,b\) paths in \(X-w\).
This is a chain of blocks from \(a\) to \(b\) and contains \(x\).
Each component off it in \(X-w\) attaches at just one site
\(h\) of the chain and sees \(w\), by 2-connectivity of \(J\).
Call an edge \(hw\) or a transit from \(h\) to \(w\) through
such a component a contact at \(h\). A nonedge contact can be
varied by at least three.

Every \(a,b\) path in \(X\) costs at least three by the exterior
path \(a,u,b\). No \(a,x\) path in \(H\) goes through \(b\),
since prepending \(s,u,a\) would give at least
\(2+3+(f_x-1)>F_x\). Thus \(H\) has at least two blocks,
and \(x\) lies outside the end block at \(b\) apart from its
junction. Indeed a nonbridge block containing \(x\) off that
junction would give the forbidden order by a two-fan from \(b\)
to \(x\) and the junction, or to \(x,a\) in a single block.
A bridge cannot accommodate three distinct sites.

No \(b,x\) path in \(H\) goes through \(a\) either.
Otherwise the approach \(s,u,b\) forces \(v=3\) and exactly
three edges from \(b\) to \(a\), since the suffix costs at
least \(f_x-2\). The portion in the end block at \(b\) can be
varied independently and has at most two edges, since the
junction differs from \(a\). A nonbridge block would supply two
internally disjoint routes of this same length, impossible by
simplicity and square exclusion. So this block is a bridge.
The port \(b\) has degree at least two in \(X\) by a chart
doubling it, hence there is a contact at \(b\). The only
possible chart order ending at \(x\) is now \(b,w,a,x\), and
all its channels must be tight. No \(bw\) edge is possible
since \(f_w=2\) would require a zero-length \(w,a\) channel.
A nonedge contact at \(b\) could replace the first channel
and vary by three, also impossible. Its interior cannot be used
by the other two channels since the only accesses are \(b,w\).

Write \(K_i\) for the end block at \(i=a,b\) and \(r_i\)
for its junction with the rest. We have proved, by the same
two-fan observation at both ends, that \(x\notin K_i-r_i\).

## Contacts at both ends

Each \(K_i-r_i\) contains a site with a contact. This follows
by degree at \(i\) for a bridge. Otherwise, if no contact
existed, take a component of \(K_i-\{i,r_i\}\). It meets both
deleted sites by 2-connectivity of the block, and has no other
outside neighbor. Vary its transit by three and continue from
\(r_i\) to \(x\) along the chain. This contradicts the proper
spread bound \(v-1\le2\).

For either order \(i,w,j,x\), use **any** contact in \(K_i-r_i\),
reaching it inside that connected set from \(i\). In \(K_j\)
take a two-fan from \(j\) to its contact site and to \(r_j\).
Extend the first arm by the contact to \(w\), and the second
from \(r_j\) to \(x\) along the middle of the chain. For a
contact at \(j\) use it directly and take any \(j,r_j\)
path in the block. This includes the bridge case. These
channels are disjoint off their prescribed common ends, even
when the junctions coincide. Thus both orders exist and every
contact in either end block off its junction is an edge, by
the three-unit variation test.

The stronger order gives \(v\le2\). If \(v=1\), all proper
lengths from each input to \(x\) are fixed. Thus each end
block is rigid between \(i,r_i\). Every internal bivalent of
such a block sees \(w\) directly by degree and the contact
conclusion. The [rigid-block argument](apex_width_one.md#rigid-parts)
excludes a nonbridge. Two bridges require \(aw,bw\) by the end
contacts, giving a square through \(u\).

Hence \(v=2\), the charge vanishes and every traversal
\(a,w,b,x\) is tight. In particular every \(a,w\) route in
\(K_a-r_a\) with its edges to \(w\) has length \(f_w-2\).

## The tight first channel

Take the graph on \(K_a-r_a\) with \(w\) and those edges to
\(w\), and let \(T\) be the union of its \(a,w\) paths. A
component outside \(T\) would attach at just one site \(h\).
Here \(h\ne w\) since \(K_a-r_a\) is connected. Such a
component also sees \(r_a\) by 2-connectivity of \(K_a\)
(a bridge has no such component). These are its only outside
neighbors, since all contacts in \(K_a-r_a\) are direct.
Approach \(h\) from \(a\) in \(T-w\), vary the transit to
\(r_a\) through the component by three, then continue to
\(x\). This contradicts the proper spread bound.

Thus \(T\) contains the entire graph. Its blocks are rigid and
every internal bivalent of a block sees \(r_a\) by degree.
The rigid-block argument gives a single path. Its initial
vertex \(a\) also sees \(r_a\) by degree in \(X\), so its
length is at most two. Otherwise the first and third sites
would give a square through \(r_a\). At length two we would
have \(f_w=4\), and the first two tight channels in
\(a,w,b,x\) would total five, closing with \(b,s,u,a\)
to an octagon. This proves (1).

## The equality interval

We have proved both individual charge bounds. If \(O=0\),
then \(\Phi=0\) since \(\Psi\ge2\). Choose \(x\) minimizing
\(F\). Then (1) holds and \(U_x=\max U\), so \(U_w=U_x=Z+1\)
by the sum bound. Every unrestricted crossing in \(X\) costs
at most \(Z-1=f_x+2\) by prepending the clean two-edge approach.

If \(f_x=2\), then \(bx\) is present and \(ax\) absent.
Prefixing a proper \(a,x\) route by \(s,b,u,a\) exceeds
\(F_x=4\). In the chart doubling \(x\) the two channels
there total at least \(2f_x-3\), and the third costs at
least one. Thus \(f_x\le4\), with equality requiring a
five-edge \(a,b\) route through \(x\), again an octagon with
the exterior. Hence \(f_x=f_w=3\) and the crossing bound is five.

The chart doubling \(b\) requires two length-two channels
from \(b\) and one edge at \(a\), since each \(b\)-channel
costs at least two. Their middle sites \(r,k\) are distinct.
In the complementary chart the other \(a\)-channel has
length at most two. If it is not an edge, its middle site
differs from both \(r,k\) by square exclusion through \(u\).
We obtain a seven-cycle whose complementary route to the
unit edge costs six, impossible.

We now have the six-cycle stated in the theorem. A path with
nonempty interior outside this cycle between two of its sites
cannot join adjacent sites, or sites two apart except possibly
\(x,w\). Indeed a two-edge arc requires at least three edges
in replacement by square exclusion. Each indicated arc lies
on one of the five-edge complementary crossings to \(ax,aw\),
so replacement would exceed the crossing bound.
The remaining possible pairs are the three opposite pairs
and \(x,w\). These contain no triangle of pairs. Thus a
component outside the cycle would meet at most two sites of
it, and at least two by 2-connectivity of \(J\). A transit
through this component has maximum at least five by the spread
bound. Such a transit extends by at least one edge to a
crossing if its ends are on the same side, or if one end
is an interior cycle site. Explicitly for \(a,b\) append
\(ax\) at \(a\), for \(x,w\) append \(ax\) at \(x\),
and for \(x,k\) or \(w,r\) append \(kb\) or \(rb\).
This is impossible.

The only possible chord is \(rk\). Opposite pairs would
give squares, \(xw\) is excluded, and \(a,b\) cannot share
a neighbor. Degree forces \(rk\), proving the classification.
Each clean maximum is five, attained for example by
\(s,u,b,k,r,x\). Indeed after deleting \(w\), a route via
\(a\) going directly to \(x\) has at most four edges, and a
route arriving through \(r\) must approach through \(b\).

For this literal triangle the input short lengths are \(2,1\)
and the clean maxima are both two. Any additional prefix
resources preserving the two short lengths can only increase
the outgoing maxima while leaving \(Z\) fixed, provided the
pieces meet just at the inputs. In particular a clean approach
of length three to either input rules out equality. In the
classified interval each input can reach either exit in five
edges, increasing both unrestricted maxima to at least eight.
