# Arbitrary bounded regions with unbounded incidence multiplicity

Write \(N\) for the least order of a nonempty graph with
minimum degree at least two, at most one bivalent vertex and
no simple cycle of length a power of two at least four. Use
\(N=\infty\) if no such graph exists. All graphs are finite,
undirected and simple.

**Theorem.** Fix a positive integer \(b\) without restriction on its size.
There are \(g,c>0\) depending only on \(b\) with the
following property. Partition a nonempty graph into \(u\)
connected sites of order at most \(b\), with at most one
edge (a link) between any two sites. Assume quotient girth
at least \(g\). If at most \(cu\) physical vertices have
degree below three and at most \(cu\) sites have quotient
degree below three, impose also the following socket condition
at all but at most \(cu\) sites. Every component of the site
remaining after removing any one vertex contains an endpoint
of a link to a different site. Then there is a **physical
simple dyadic cycle**.

The socket condition is automatic for a 2-connected host
with at least two sites. It is also automatic at physically
full sites in a dyadic-free graph when \(b<N\). Otherwise
a component missing all sockets together with the removed
vertex would violate \(N\), deleting that vertex again if
it is a leaf. In particular this gives a statement for
arbitrary graphs with \(b<N\), counting sites with deficient
physical vertices against the socket allowance as well.

There is no maximum degree hypothesis, and no numerical assumption on
the turns between the sockets. The proof
gives the following reduction independently of the final
expander argument.

**Reduction.** For every fixed \(\eta>0\), in a dyadic-free
graph satisfying the hypotheses with suitable \(g,c\),
one can retain all the original sites with a subset of their
links so that the maximum quotient degree is bounded only
in terms of \(b,\eta\). At most \(\eta u\) sites have a
physical degree or quotient degree below three or fail
the socket condition.

The bounded-degree last step uses the written [physical expander
theorem](../shore_push/PeripheralExpanderAdjustment.md)
as in [bounded regions](../shore_push/ContractedPhysicalRegions.md).
The reduction uses the [hub packing lemma](hub_links.md#packing-paths-of-a-given-number-of-links)
based on Liu and Montgomery, and the [movable-end
lemma](movable_gcd.md). It does not use any computer-assisted
terminal length estimate.

## Trimming and packing

Split every site inducing a tree into its individual
vertices. No parallel links result. A cycle on refined
sites projects after contracting tree edges to a nonempty
closed trail on original sites, and hence contains a
quotient cycle in the projection. Thus girth does not
decrease. Write \(n\) for the new number of sites,
\(u\le n\le bu\). The only sites are now singletons
and connected graphs containing cycles. At most \(3cu\)
sites are defective, meaning a physical vertex in them
or the site itself is below the required degree three,
or the socket condition fails.
For a split singleton the two degrees agree.

Keep all site interiors. Choose an inclusion-minimal
set of links preserving physical and quotient degrees at
least three wherever required at nondefective sites, and at
least one external incidence at every originally occupied
socket there.
There are at most \(3(b+1)n\) links. Indeed a retained
link is necessary at a tight physical vertex or a tight
site, each needing at most three links including any socket
requirement. Choose a threshold
\(D\) among \(2^2,\ldots,2^{p+1}\) such that the sites
\(X\) of degree above \(D\) satisfy
\[
                 D|X|\le12(b+1)n/p.
\]
Sum the thresholds below each degree, giving less than
twice that degree. The large integer \(p\) will be chosen
later. In the residual quotient \(F\) off \(X\), call a
site marked if it lost at least one retained link to \(X\).

Fix a large integer \(K\), and take \(g>4K+8\).
For each number \(h=2,\ldots,2K+2\) of links, pack
paths between different hubs in \(X\), maximal subject to
disjoint interior sites in \(F\), with this condition.
Between the actual end sockets the available physical lengths
along the path have gcd a power of two, allowing one. These
lengths are bounded by \(bh\). In particular any one turn
with gcd of differences a power of two suffices, fixing
the others. A path with all turns trivial qualifies whenever
\(h\) is a power of two.

Let \(B\) contain the interior sites of all packings and
the defective sites still in \(F\). The hub packing lemma
gives a constant \(C(b,K)\) with
\[
 |B|\le C(b,K)|X|+3cu .
\]
Thus \(D|B|/n\) can be made as small as desired **after**
\(K\) is fixed, by taking \(p\) sufficiently large and then
\(c\) sufficiently small since \(D\le2^{p+1}\). No qualifying
path is possible with interior in \(F-B\). Two different
lost links at a site off \(B\) have distinct sockets, by
the packing with \(h=2\).

## Local properties away from the excluded sites

At a cyclic site off \(B\), choose a nonbridge block.
Each vertex in that block can serve as the projection of
any sockets based there or in branches at it outside the
block. Every such branch contains a socket, by the socket
hypothesis and retention. In particular each bivalent of
the block is a projection, since it needs some further
incidence physically. Distinct projections give disjoint
approaches from their sockets, so any difference gcd
within the block carries over as a divisor bound for the
socket pair by fixing the approaches.

Two useful consequences follow.

1. Every site off \(B\) has degree at least two in \(F\).
   Otherwise there were at least two losses, at distinct
   sockets, so the site is cyclic. There is some nonbridge
   block with two distinct projections from lost sockets.
   Indeed if none exists, any two lost sockets are joined
   entirely by bridges, since on any nonbridge block of
   their route they project to distinct vertices. The minimal
   connecting tree of these bridges has at least two leaves,
   each a lost socket. Each leaf has just one lost incidence
   and one tree edge, so needs either the sole live link or
   an off-tree branch. Such a branch has no lost socket
   and must contain a socket, hence uses the live link.
   No two leaves can do this, since the tree edges are
   bridges.

   In the chosen block at most one bivalent can fail to be
   a projection of a lost socket. If at least two bivalents
   are such projections, use the [movable-end lemma with
   one forbidden target](movable_gcd.md#one-forbidden-target),
   or its ordinary version if none is forbidden. Otherwise
   pick two different lost projections including a bivalent
   if there is one among the projections. At most one
   bivalent remains outside the chosen pair, so use the
   [fixed-pair lemma](three_port_gcd.md). In either case
   we have two lost sockets whose path length differences
   have gcd dividing four. This qualifies their two-link
   path for the packing, impossible.
2. At every cyclic site with at least two occupied sockets
   some pair of retained incidences, live or lost, admits
   a turn with difference gcd dividing four. Choose any
   nonbridge block. It has at least two distinct projections,
   since otherwise the component on the far side of its
   unique projection after deleting that projection has
   no socket. All its bivalents are projections, so apply
   exactly the two selection rules in part 1. At a site
   with just one occupied socket all turns are trivial.
   Treat such sites as singletons in the walk and in the
   definition of cyclic site below. They lose at most one
   link off \(B\).

Call an outgoing live edge from a site \(v\) off \(B\)
blind if no simple path in \(F-B\) starting with that edge
reaches a marked site at a positive distance at most \(K\).
**Every cyclic site off \(B\) has a blind edge.** Indeed
take the pair of incidences just found. A lost one already
goes to a hub. Extend any live one which is not blind by
a witnessing path and one lost link. If neither needs a
blind edge, the two extensions cannot meet after leaving
the site, even at a hub, by girth and simplicity. The
result is a forbidden qualifying path of at most \(2K+2\)
links. Importantly this argument gives a blind live edge
at a socket in the selected pair, regardless of how many
other incidences use the same socket.

## A walk that tests all sockets

At every cyclic site off \(B\), form a special group of
incident live edges by taking one from each socket with a live edge.
For each socket with one or two edges then left over, add
those to the group. If the group still has just one edge,
borrow two further edges from that same socket, taking
all remaining ones too if fewer than three would be left.
Thus the special group has size between two and \(3b+5\).
The other groups consist each of the remaining edges of
one socket, in groups of size at least three. The special
group must contain a blind edge. Otherwise the pair from
the preceding paragraph could use representatives at the
same sockets to produce a qualifying path. If an incidence
is lost it stays fixed, and the two sockets differ.

At singletons and sites in \(B\) take just one group of
all incident edges. Use the uniform stationary law on
directed edges of \(F\), at each step choosing a uniform
different edge of the incoming group, reversing at leaves.
The transition matrices are symmetric with column sums one.
Consequently stationarity and reversal of vertex and edge
windows hold. Isolates have zero probability. Write
\(m=|E(F)|\). We have \(m\le3(b+1)n\), and \(m>0\) by
the minimum degree off \(B\) for the choices made above.
Every walk segment avoiding \(B\) of length below \(g\)
is nonbacktracking and simple.

Put
\[
              \alpha=\frac1{K+1}+
                    \frac{(K+1)D|B|}{2m}.
\]
The probability of a mark at time zero followed by departure
along a blind edge is at most \(\alpha\), charging visits to
\(B\) by stationarity. Otherwise no further mark occurs for
\(K\) steps, and such times are spaced at least \(K+1\)
apart. Each marked cyclic site off \(B\) contributes at
least one directed edge, so there are at most \(2m\alpha\)
such sites.

For \(1\le j\le H<K\) we have the bound
\[
 \Pr(\text{mark at zero, clean through }j,\quad
        \text{special group entered at }j)
      \le (3b+5)\left(\frac{j+1}{K+1}
                       +\frac{(K+1)D|B|}{2m}\right).       \tag{1}
\]
Here clean means avoiding \(B\). Given any such prefix
the incoming edge at \(j\) cannot be blind, by its reversed
prefix. With probability at least \(1/(3b+5)\) the next
edge is blind. In that case either \(B\) is reached within
the next \(K\) steps or there is no mark at any of those
times. The last mark at some time \(i\in[0,j]\) would
then have no successor for \(K\) steps. Use the spacing
bound at each of those \(j+1\) times. This proves (1)
without any inverse maximum degree factor. Reversal gives
the same estimate on the negative side.

## Rare marks at singletons

Take \(H=2^l-1\) for a fixed positive integer \(l\).
Consider the event \(E\) that time zero is a marked
singleton, the window \([-H,H]\) is clean, and no
cyclic site uses its special group in the window. At
the endpoints of the window use the edge inside the
window to specify the group. All turns within this
window use identical sockets at each site.

For every \(r=2^i-1,\ i=1,\ldots,l\), the positions
\(-r,r\) cannot both be marked singletons. Otherwise
their segment together with the two lost links would give
a qualifying path, with physical length \(2r+2\).
The two hubs are distinct by girth. At \(-r\) the next
edge is determined by the prefix under \(E\), including
the incoming edge at \(-H\). Two continuations would
otherwise give a nonbacktracking segment between the
two marked centers through the divergence. Even at the
divergence the two edges use the same socket, since they
come from the same nonspecial group or from a singleton.
Thus the two lost edges again close a qualifying path.

Except at marked singletons every group used in this
window has at least three edges. By reversal symmetry
the expected number of forced times with at least three
group edges, conditional on \(E\), is at least \(l/2\).
As in [the conditional entropy estimate](explicit_girth.md#removing-hubs-and-boundary-vertices),
each contributes at least a bit to the expected log ratio
of the conditioned walk probability to the original one.
All other prefix contributions are nonnegative. Thus
\(\Pr(E)\le 2^{-l/2}\), also true when the event is empty.

By (1) and the probability of hitting \(B\), the number
of marked singleton sites off \(B\) is at most
\[
 2m\left(2^{-l/2}+(2H+1)\frac{D|B|}{2m}
  +2H(3b+5)\left(\frac{H+1}{K+1}
                       +\frac{(K+1)D|B|}{2m}\right)\right).
\]
We have used only one incidence per site here. Together
with \(2m\alpha\) and \(|X|+|B|\), this can be made at
most \(\eta u\). Use \(2m\le6(b+1)bu\), first choosing
\(l\) large, then \(K>H\) large, then \(p\) large and
\(c\) small. Finally take \(g>4K+8\).

Restore all sites of \(X\) without their links and restore
every original tree site including all its internal edges.
Maximum original quotient degree is at most \(bD\). Every
original site containing no marked, excluded or hub site
meets both degree requirements and the socket condition.
In particular a restored
tree on \(k\) vertices of physical degree at least three
has at least \(3k-2(k-1)=k+2\) external links. Every component after deleting a vertex
in such a tree has a surviving socket by the degree sum
in that component. This proves
the reduction.

## Bounded degree finish

Here are the details of the use of the earlier expander
theorem. Let \(\epsilon>0\) be its absolute tolerance for
bivalent vertices. Choose \(\eta>0\) sufficiently small
in terms of \(b,\epsilon\) and perform the reduction.
Call the at most \(\eta u\) sites failing one of the
degree requirements or the socket condition exceptional. The new maximum quotient
degree bound \(\Delta=bD\) is now fixed.

Use [smaller-side splitting](../shore_push/HighGirthPhysicalCalibration.md)
on the bounded-degree quotient, splitting across cuts with
fewer than \(a s/\log^2(2s)\) crossing links for smaller
side \(s\), including zero cuts. With sufficiently small
\(a>0\) at most \(\eta u\) links in total are lost. Charge
each to its smaller side uniformly. The sizes of sides
charged at each vertex at least halve successively, so
the total charge per vertex is \(O(a)\). Some nonempty
final piece \(W\) thus has
\[
  3\,\#\{\text{exceptional sites in }W\}
    +\#\{\text{lost incidences in }W\}\le5\eta |W|.
\]
Its sum of positive deficits from degree three is at most
this much. Each deletion of a vertex of degree below two
decreases the sum by at least one. Hence the 2-core \(R\)
is nonempty and has order at least \((1-5\eta)|W|\).
Its cut profile persists up to a constant, extending a cut
by hanging trees on the sides containing their attachments
and using the increasing lower envelope of \(s/\log^2(2s)\).

For sufficiently large \(g\) the core \(R\) is 2-connected.
A smallest component after deleting a cut vertex has size
bounded by the cut profile and \(\Delta\). With that vertex
restored it contains a cycle, since it is connected and
only the restored vertex could be a leaf. This contradicts
the increased girth threshold.

Expand \(R\) physically. At each exceptional site or site
losing an incidence by splitting or trimming, retain only
a minimal tree connecting the sockets in use, possibly
a single vertex. There are at most \(10\eta |W|\) such
sites since trimming loses at most one edge per trimmed
vertex. At all other sites keep the whole interior. Every
component after deleting a physical vertex within a whole
site has a surviving socket, by the socket condition and
retention. The same socket
property is immediate for the minimal trees. Thus deleting
any physical vertex leaves a connected graph by connectivity
of \(R\) after deleting the corresponding site. The physical
graph has maximum degree at most \(b+\Delta\), and at most
\(10b\eta |W|\le\epsilon |V(R)|\) bivalent vertices.

It has a positive cut profile of the same form. For a cut
of smaller side \(s\) with \(h\) edges at most \(h\) sites
are split. If \(h<s/(2b)\), each side has at least
\(s/(2b)\) whole sites. Assign split sites arbitrarily to
get a quotient cut with at most \((1+\Delta)h\) crossing
edges and apply the core profile. Finally the physical
order is at least \(g\), since \(R\) contains a cycle.
Increase \(g\) after all other constants to apply the
[physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md).
This proves the stated implication with that dependency.

In particular a dyadic-free graph of minimum degree three
with the socket condition throughout and quotient minimum
degree three requires
more than \(cu/2\) link deletions to reach girth \(g\),
since each deletion affects the socket condition and quotient
degree at at most two sites, and physical degrees at at most
two vertices. A maximal edge-disjoint family of
quotient cycles shorter than \(g\) has more than \(cu/(2g)\)
members. Neither existence of such a high-girth partition
in a least obstruction nor any particular length among
these short cycles has been proved.

## Why a hypothesis on unused lobes matters

For arbitrary fixed site size, dropping the socket hypothesis
altogether would already imply Erdős 64, even with exactly
three links per site. Indeed if \(N\) is finite, start with
a simple cubic quotient of arbitrarily large girth. Replace
each vertex by a three-leaf star, allocating one incident
link to each leaf. At each leaf attach a separate copy of
a graph attaining \(N\), identifying the leaf with its
bivalent if present and otherwise with any vertex. These
are sites of order \(1+3N\) in a graph of minimum degree
at least three. A simple cycle entering a copy lies in that
copy since the attachment is a cut vertex. All other simple
cycles have lengths exactly three times quotient lengths,
so none is dyadic.

For completeness, cubic graphs of arbitrarily large girth
can be obtained starting at \(K_4\). From a simple cubic
graph with edge set \(E\) form vertices \((v,S)\) for all
\(S\subseteq E\), lifting each edge \(e=vw\) to the matching
\((v,S)(w,S\triangle\{e\})\). This is simple cubic. A cycle
projects to a cyclically nonbacktracking closed walk, of
length at least the old girth, and at equality it projects
to a simple cycle. But each projected edge occurs evenly,
excluding equality. Iterate the construction.

This example is conditional on the very obstruction being
sought. It does not construct such an obstruction.
