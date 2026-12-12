# End estimates in the presence of unmarked two-site cuts

For a 2-connected graph call a vertex **protected** if deleting
it leaves a 2-connected graph. Thus no separating pair in this
graph contains a protected vertex. All graphs below are finite
and simple. The statements refer to the actual paths in the
physical graph, with no edge added to a cap used in a path.

**Theorem.** Let \(H\) have no square or octagon. Suppose
\(s,t\) are distinct nonadjacent vertices and \(C=H+st\)
is 2-connected with minimum degree at least three. Suppose
\(s,t\) are protected in \(C\), and that one maximal chain
of separating pairs of \(s,t\) in \(H\), ordered by inclusion
of the open side at \(s\), consists of protected vertices of
\(C\). The chain may be empty. Then
\[
             b>2d
\]
for the longest and shortest simple terminal lengths \(b,d\).
Only the chosen pairs have this protection requirement, apart
from the terminals. Two-site cuts elsewhere may be present.
This extension uses the already proved
[3-connected case](cap_detour.md), including its short replays,
through the [nested spread estimate](nested_spread.md).

## Four-port inputs

First work locally. Use a cell \(X\) with disjoint pairs
\(a,b\) and \(c,d\), no edges \(ab,cd\), and no physical
square or octagon. The local letter \(d\) here denotes a port.
The hypotheses for all the disjoint steps below are as follows.

* \(J=X+ab+cd\) is 2-connected with minimum degree at least
  three, and its four ports are protected.
* The only sets of size at most two meeting every crossing
  in \(X\) are the two sides, allowing deletion of ports.

Every proper type is available as a path by deleting the two
other ports from \(J\). The existence of complementary charts
uses the second assumption. In particular the use of three
paths for a concatenation is simultaneous in the required
chart.

The [rigid-port lemma](cell_two.md#a-rigid-port-with-equal-matching-sums)
uses 2-connectivity of \(J-b\) to obtain the covering by
paths through the component at \(a\). The final fan also
uses only a single port deletion, this time \(J-a\).
The remainder uses degrees, square exclusion and the charts.
Thus the rigid-port lemma and \(G+B-4A\ge2\) hold, with
the notation of that proof.

Likewise [the estimate \(G-2A\ge4\)](overlap_ports.md#extra-gain-when-a-disjoint-cell-can-use-unrestricted-paths)
holds. In its first observation the rigidity and fan are just
those checked above. In the second observation a component
meeting \(z\) and neither \(b\) nor \(d\) must see both
\(a,c\). Otherwise deleting \(z\) and one port would
strand it. In the version with an exterior length-three and
length-four path, the last distance pattern uses the fact that
a component seeing two ports must see a third. Deletion of
the two ports suffices. The [version with exterior two-edge
paths](overlap_ports.md#a-gain-at-an-endpoint-with-a-length-two-exterior-on-both-sides)
uses only the charts and actual forbidden cycles. Thus both
strengthenings to \(G-2A\ge5\) continue to hold with the
same exterior hypotheses.

For the remaining disjoint-step arguments, including the
two-component branch of the matching alternative, use the
[protected interior proof](protected_interior.md).

## How to check a rigid branch

There is one recurring use of 3-connectivity which does
require a replacement. In a 2-connected square- and
octagon-free physical graph \(D\) with designated ends
\(p,q\), assume that all simple \(p,q\) paths have
spread less than six. Then no component of \(D-\{r,z\}\)
missing both ends can consist of sites all of degree at least
three in \(D\). This is exactly the
[local spread consequence](nested_spread.md#local-consequence-for-any-two-site-cut).
It also works when some of \(p,q\) belong to the deleted
pair. The degree test applies to the **component**.

Here is the end-block version. In a four-port cell now
denote the exits by \(x,w\). The graph \(G=X-w\) is
a block chain between \(a,b\), since \(G+ab=J-w\) is
2-connected. Let \(K\) be a nonbridge end block at entry
\(i\), with junction \(r\) towards the other entry.
Assume \(x\notin K-r\) and the spread of paths from
\(i\) to \(x\) in \(G\) is less than six.
The spread from \(i\) to \(r\) in \(K\) is then less
than six, by taking a fixed continuation outside \(K-r\),
possibly trivial.

Some internal vertex of \(K\) sees \(w\), since deleting
\(i,r\) in \(J\) cannot strand the interior. Let \(P\)
be \(K-r\) with \(w\) and all actual links to it.
After one deletion in \(P\), every component contains a
surviving member of \(\{i,w\}\). Deleting \(w\)
itself leaves the connected graph \(K-r\). For any other
deletion \(z\), a counterexample component would be a
component of \(K-\{r,z\}\) missing \(i,r\), with no
links to \(w\). All its sites are internal to the end
block, so their full degrees, at least three, are retained
in \(K\). Apply the preceding spread consequence there.

Thus \(P\) is a block chain from \(i\) to \(w\).
All its internal bivalents see \(r\). If all its paths
between the ends have the same length, the
[rigid-block argument](apex_width_one.md) leaves just a
simple path. When \(iw\) is absent this forces the
triangle \(i,h,r\) and the edge \(hw\). Indeed \(i\)
has degree at least two in \(X\), hence must see \(r\).
Together with the internal sites of the path this gives
consecutive neighbors of \(r\), at most two by square
exclusion.

## Ordinary and triangle ends

Use the same physical prefixes as in the
[ordinary exit proof](exit_charge.md) and
[triangle exit proof](triangle_exit.md). Require square
and octagon exclusion in the whole prefix.

* At a bivalent end without an initial elementary move, the
  physical prefix minus \(w\) is a subdivision of \(J-w\).
  The ordinary proof gives both individual charges at least
  one. Its rigid end-block step is justified above. In the
  equality analysis the clean spread is two, and every
  \(i,x\) route in \(G\) can be prefixed by the edge
  \(si\), so the required spread bound holds.
* After one or two initial elementary moves from a bivalent
  end, the charges are nonnegative or at least one,
  respectively, as in the triangle exit proof. The block
  chain property used there is the same one. With one move
  the graph punctured at \(w\) is a subdivision of \(J-w\)
  with the extra ear through \(s\). With two moves the
  proof uses the block chain directly. In the uses of
  [the tight chart](triangle_exit.md#a-tight-chart-starting-in-a-nonbridge)
  the spread in \(G\) from either entry to \(x\) is at
  most two, so the end-block version above applies. The
  other cut arguments in the two-move proof are internal
  to blocks or to the graph \(G\) once it has been proved
  2-connected there.
* For a single vanishing charge the
  [individual zero lemma](weak_zero.md) continues to hold.
  The end-block fans use the internal links to \(w\)
  just proved, and the proof of its stronger chart uses
  only those fans and the block chain. Before the rigid
  branch test the clean spread is at most three, and in
  fact two by that chart. Every entry-to-\(x\) path in
  \(G\) extends by the indicated length-two approach
  avoiding the other entry. Thus the end-block argument
  applies here too.

For a terminal \(s\) of arbitrary degree use the local
hypotheses of [the many-entrance proof](many_exits.md)
with the following relaxation. Keep the chart, nonneighbor,
and puncture assumptions, but for the completion on
\(s,x,w\) require only degree at least three at sites
outside these three.

Indeed the only further connectivity tests are in the
isolated side \(A\) of that proof. There \(D=E-w\) is
2-connected and the \(s,x\) spread in \(D\) is two.
The set \(A\) is a component after deleting \(s,r\)
in \(D\), missing both \(s,x\). Thus it sees \(w\)
since otherwise it would retain all degrees and contradict
the local spread consequence. In the graph on
\(A\cup\{s,w\}\), deleting \(w\) leaves a connected
graph since \(A\) contains a neighbor of \(s\). If
deleting another site \(z\) stranded a component missing
both \(s,w\), that component would be a component of
\(D-\{r,z\}\) with no links to \(w\), missing both
\(s,x\) and retaining all degrees. Again the spread
consequence excludes it. This proves the block chain and
all the remaining arguments there use only degrees and
physical routes.

## The chain in the theorem

We verify that these local checks apply to the asserted
global hypotheses. The physical graph \(H\) is
2-connected. Indeed \(C\) is 2-connected, so deletion
of \(st\) leaves it connected. If some further vertex
deletion disconnects \(H\), it is a vertex \(u\ne s,t\)
and \(st\) is a bridge of \(C-u\). Removing either
endpoint of this bridge leaves \(C-u\) connected by
protection of \(s,t\). This would require both sides of
the bridge to be singletons, impossible by the order of
\(C\). We also have 2-connectivity of \(H-s,H-t\)
directly.

At each chosen pair \(P\), the graph \(H-P\) has
exactly two components because \(C-P\) is connected.
Each member of \(P\) sees both components by 2-connectivity
of \(H\). Therefore the order, interval and extreme-pair
arguments in the [separator proof](separator_budget.md)
apply on the chosen chain.

Take consecutive pairs and form the physical region and cap
as there. If it has at least four sites the cap is
2-connected and each port is protected. After one deletion,
or after two including a port, a component missing the
surviving interfaces would also be stranded in \(C\)
after the same deletions. Both cases contradict the hypotheses.
The surviving sites of each interface form a clique in the cap.
Disconnection would thus separate the two surviving interfaces.
This is impossible by maximality of the chain. Indeed a
passage in \(H\) would contain a region crossing between
survivors, and the new separator of size two would strictly
refine the chain, as in the separator proof. This argument
needs no protection of the new pair. Even if it leaves extra
components, the new open side contains the left open side
and a survivor of the left pair, while every survivor of the
right pair reaches \(t\) through the right open side.
Hence the new open side is strictly between the old ones.

Each port has degree at least three in the cap, since its
mate in a pair is protected and adjacent to it. Nonports
retain all their neighbors. In a disjoint cell any two-site
crossing separator other than an interface would refine the
chain by the same argument, giving all the four-port
hypotheses. In an overlap with interior sites, the
[three proper routes](turn_charge.md#three-proper-routes)
and the [routes through a third port](mixed_overlap.md#a-path-through-the-third-port)
use only 2-connectivity after deleting a port and cap degree
at least three. For three sites the moving edge is present
by connectivity of \(H\) after deleting the stationary site.
Consequently both transports in
[the full proof](full_transport.md#two-estimates-at-the-same-cut)
are available, with precisely the same rules for rungs and
clean versus unrestricted paths.

## Ends of the chosen chain

If there are no separating pairs except possibly entire
terminal neighborhoods, the [single interval argument](overlap_inner.md#the-single-interval)
uses only 2-connectivity of \(H,H-s,H-t\) and that separator
condition at distance at least three.

Otherwise consider the first cut \(\{x,w\}\) from an
end \(s\) of degree at least three, taking its open side
with the pair and discarding \(xw\). If the pair is disjoint
from the neighborhood of \(s\), the charts of the
[first interval argument](overlap_inner.md#a-first-interval-with-a-separating-pair)
follow from 2-connectivity of \(H-s\) and maximality of the
chain. The physical end minus either exit is 2-connected.
For example after deleting \(w\) and another site every
remaining component meets a surviving member of \(\{s,x\}\)
by protection of \(w\) in \(C\). A deletion separating
\(s,x\) would give an earlier separating pair. Connectivity
after deleting \(w\) alone follows directly from the left
open side and adjacency of \(x\). Thus the many-entrance
estimate above applies. If \(sw\) is present, the end cap
formed by restoring \(xw\) is 2-connected and protected at
\(s,x,w\). After one deletion or two including any of these
sites all components meet surviving sites among them, by the
same argument in \(C\). Separation is possible only between
\(s,x\) after deleting \(w\), already excluded. The cap
degrees are at least three by the two edges \(sw,xw\),
protection at their ends and the original internal degrees.
Thus the overlap proof of that high-degree end works.

A bivalent end uses the ordinary and triangle estimates
above, or the overlap routes. This verifies all local inputs
for the [end-piece argument](full_transport.md#end-pieces).
In particular no count or ordering of the components at an
unchosen two-site cut of \(C\) has been assumed.

## The lower distance and the two short configurations

Suppose \(b\le2d\). If \(C\) is 3-connected this is
already excluded. Otherwise choose a two-site cut \(u,v\)
of \(C\), necessarily missing \(s,t\). Some component
of \(C-\{u,v\}\) misses both terminals since \(st\)
is present. With \(u,v\) and all edges incident to that
component it satisfies the [nested spread hypotheses](nested_spread.md).
It has a physical \(u,v\) route of at least eleven edges.
Indeed the base case in that proof supplies eleven by the
short replay, and each inductive substitution preserves that
lower bound. A cycle of \(C\) through \(st\) and an
edge into the component traverses it just once. Insert that
route and remove \(st\). Each exterior tail costs at least
one because the cut avoids both terminals. Thus \(b\ge13\),
so \(d\ge7\).

Here is how to use this lower threshold instead of ten in
[full transport](full_transport.md) and the
[closure](cap_detour.md).

1. The single interval gives \(b\ge3d-4>2d\).
   When a bivalent end has only elementary steps up to the
   opposite extreme pair, each of its two sites has a
   clean approach of length \(g_i\le2\). The opposite
   terminal is of degree at least three and has no neighbor
   on this pair by distance. Its charts give
   \(U_i\ge f_i+2f_j-2\), with \(g_i+f_i\ge d\)
   and \(f_j\ge d-2\). Joining at \(i\) yields
   \(b\ge3d-6>2d\). If the end pieces from two
   bivalent terminals would consume the same step, a shared
   stationary site gives \(d\le4\), and a shared
   disjoint cell also fails. Indeed, for a total of \(e\le4\)
   initial moves from the two ends, the four shortest clean
   approaches total at most \(4+e\) and the four longest at
   least \(4+2e\), by the [terminal strings](zero_exits.md#terminal-strings-on-both-ends).
   The two short joins give \(2d\le4+e+A\), so \(A\ge6\).
   The two long joins give \(2b\ge4+2e+3A\) by the charts.
   Hence \(2(b-2d)\ge A-4>0\).
2. In the remaining case the joining inequality of full
   transport forces two weak ends, each with one elementary
   step followed by a disjoint cell, and only elementary
   overlaps between them. We need no extra exclusion for
   consecutive disjoint steps at this point. Apply the
   [first-pair analysis](cap_detour.md#the-first-pair-after-the-disjoint-cell)
   with the individual zero lemma and cell estimates above.
   At each such pair both shortest lengths equal three,
   both unrestricted maxima equal seven, both clean maxima
   are at least five, and there is a physical two-edge
   path between the sites inside the first cell.
3. Suppose just two disjoint cells occur. With no intervening
   step the two two-edge paths at the common pair give a
   square. With one step the stationary site gives \(d\le6\).
   With two or more, the first move cannot be followed by a
   rung since this would give another two-edge path at the
   starting pair. Hence the next move has to be on the
   other rail by degree. After those moves both unrestricted
   prefixes extend cleanly, giving clean lengths at least
   eight while the short sum is at most eight. This gives
   \(I\ge1\) in the notation of full transport. If
   there is a third move the disappearing site needs a
   rung at the pair after two moves. Taking it gives both
   unrestricted lengths at least nine and hence \(O\ge1\).
   Thus in the two-move case join directly to the opposite
   end with \(O\ge0\), and with more moves first use the
   remaining overlap transport. Either gives strict detour.
4. With three or more disjoint cells use the rest of
   [the triangle closure](cap_detour.md#before-the-next-disjoint-cell).
   Its second cell is distinct from both end cells. The same
   two-move argument applies, and the final cell comparisons
   use precisely the protected hypotheses as checked in
   [the interior proof](protected_interior.md).

These cases prove the theorem. It gives no assertion that
an arbitrary two-terminal graph admits a protected chain.
