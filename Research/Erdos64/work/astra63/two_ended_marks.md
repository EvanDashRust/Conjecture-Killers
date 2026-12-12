# A unique infinite block with two ends cannot carry marks

Consider the unimodular marked graph of
[the infinite-block argument](infinite_recurrence.md).
It is connected and locally finite with finite expected
physical degree. Count one extra edge at each mark toward
minimum degree three, and require dyadic exclusion after
joining all marks to one new apex \(z\). Dyadic cycles are
simple cycles of length a power of two at least four.
Assume the finite comparisons in
[the vertex packing argument](vertex_rank.md#the-reduction-to-an-infinite-core).
In particular a finite connected physical subgraph cannot
give a dyadic-free graph of minimum degree two or more
with at most one bivalent by joining a selection of its
marks each to one common vertex, fresh or existing, with
the result simple. The selection can be empty.

**Theorem.** Almost surely on the event of a unique infinite
2-connected block \(B\) and exactly two ends in \(B\),
the graph has no marks. Together with the
[finite-block theorem](vertex_rank.md) and
[multiple-infinite-block theorem](infinite_recurrence.md)
this excludes marks if every infinite block is two-ended.

We use a weighted finite cap with two roots at the ends of
a long region. The artificial edges are all incident with
the roots and disappear from the physical cycles below.

## Ends and guards

Assume the event of a unique two-ended infinite block and
at least one mark has positive probability and condition
on it. The components off \(B\) are finite with single
attachments, by [mass transport](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction).
For each vertex \(x\in B\), take its finite group made of
\(x\) and all components attached there. By
[the finite-side and fusion arguments](apex_limit.md#finite-sides-and-the-number-of-ends),
each nontrivial group contains a mark, and any group
containing a mark supplies a path from its base to \(z\)
of cost a power of two, including one or two, using only
the group before reaching \(z\). Every bivalent of \(B\)
has such an arm by the degree condition.

Condition also on the root belonging to \(B\), of positive
probability by visibility. The resulting rooted \(B\)
with all its group data is unimodular, since transports
restricted to \(B\) satisfy the original identity. We may
orient the ends by a uniform independent choice. We call
them left and right. A longitudinal double ray has one
tail in each end.

A guard is a finite connected separating set between the
two ends. Such a set exists by taking a connected hull
of any finite separator. Its complement has two infinite
components and only finitely many finite components.
Guards occur arbitrarily far to either side, beyond any
fixed finite set. Indeed enlarge a guard by a finite
connected hull containing that set. In either infinite
component outside this hull connect the finitely many
vertices adjacent to the hull by finite paths inside the
component. This gives a new guard to that side. One can
include arbitrarily large balls in the original hull.

Disjoint guards are linearly ordered. Each lies in one
of the two infinite components of the other's complement.
It cannot lie in a finite component, since the other
guard and its two infinite sides together connect the ends.
The open left components are then nested in the order of
the guards, with the earlier guard in the later open left
component, and vice versa for the right. Between two guards,
removing just the open left side of the first and open
right side of the second gives a connected finite strip
including both guards. Indeed after deleting both guards the
only infinite components are the two outer ones. A path
joining the guards can be trimmed to have interior outside
both, and every remaining component touches a guard.

We record two facts valid for **any** locally finite
2-connected two-ended graph.

* Every edge lies on a longitudinal double ray. Take a
  connected guard containing the edge and two further
  disjoint guards on opposite sides of that guard. Link its
  two ends disjointly to them, one to each. For detail,
  contract each guard to a different target. There is no
  separating vertex between the two edge ends and the two
  targets, allowing a separator to include starts or targets.
  This follows by deleting a single vertex before contraction
  for nontargets, and using the central guard and the side away from
  the deleted target if a target is deleted. Finite Menger suffices,
  using a first path and separately paths avoiding each
  vertex of that path. The two links cannot use the given
  edge and can be extended to the two ends through their
  respective guards and outer sides.
* There are two vertex-disjoint longitudinal double rays.
  Take two disjoint paths joining distant opposite guards
  by Menger, trimming each path to the middle. Such paths
  exist by 2-connectivity and the guards have at least two
  vertices. Color them separately, orient left to right
  and take a diagonal limit of the directed edge indicators
  as the guards escape. Each color consists of double rays,
  since endpoints escape and finite cycles are impossible.
  Its net flow across any fixed finite edge cut between
  the two end sides is one. Such a cut is obtained by
  taking the boundary of an open left side of a guard.
  Only finitely many rays meet the cut, and a double ray
  with both tails on the same side has zero net flow.
  Thus each color supplies a longitudinal double ray.

A **change** of size \(h>0\) is the absolute length
difference of two finite sections with the same endpoints
that give longitudinal double rays with the same exterior
tails. At least one change exists. Take the disjoint double
rays above and two disjoint connectors between them with
interiors missing both rays, one in each of two far guards.
They can be taken in the same order along both rays by
choosing the second guard beyond all earlier visits.
Replacing the section between connector ends of one ray
by both connectors and the other section gives a longitudinal
double ray. The analogous replacement on the other ray
is also valid. The two signed changes sum to twice the
positive total connector length.

Call a power \(c\) available if some longitudinal double
ray in \(B\) admits a path to \(z\) of cost \(c\) meeting
the ray only at its base. At least one power is available
since every vertex of \(B\) is on such a double ray and
some finite group contains a mark.

## Stationary repetition of witnesses

Almost surely, for every change \(h\) and every available
power \(c\),
\[
                            4c\mid h .                       \tag{1}
\]
The two witnesses need not be supported by the same
double ray.

Suppose a violating pair occurs with positive probability,
fixing \(h,c\) by countability. We may enclose the two
witnesses in one finite strip. A strip records two options.

1. A path between its bounding guards, missing them
   internally, with an alternative having the same guard
   ends and length differing by \(h\).
2. A path of the same kind, possibly with different guard
   ends, with an arm of cost \(c\) at an interior vertex,
   missing that path elsewhere and using only interior
   strip vertices and their groups before reaching \(z\).

Indeed take sufficiently distant opposite guards and trim
the double rays to the last visit to the left guard before
the witness and the first right visit after it. Choose
the guards beyond the finite parts of the tails making
excursions toward the wrong end, so the trimmed segments
have the required avoidance. Both variants of a change
have identical tails there. For some fixed \(H\), with
positive probability such a strip has at most \(H\)
vertices of \(B\) and the sum of their degrees in \(B\)
is at most \(H\).

Call each vertex in any such strip a candidate. Retain
candidates with minimum independent continuous label
among candidates within distance \(3H+3\) in \(B\).
These anchors have positive root probability by visibility
and local finiteness. Choose one witnessing strip per anchor
equivariantly, using further independent labels to break
ties among finitely many choices. The strips are disjoint.
They are themselves guards, hence ordered. There can be
no first or last anchor, since a finite nonempty equivariant
set in an infinite unimodular graph would receive infinite
mass by sending a unit from every vertex to it, split equally.
The anchor order is discrete with finite intervals, by
finiteness of strips between disjoint guards. It extends
to both ends.

Under conditioning that the root is an anchor, moving to
the successor preserves the law by mass transport, since
each anchor has one predecessor. The strip sizes including
intervening gaps have finite mean in this law. Allocate
the vertices of each strip and of the gap up to the next
strip to its anchor. These sets are disjoint and finite.
The expected size of the set at the rooted anchor is
at most the reciprocal of its unconditioned root probability
by mass transport. The pointwise ergodic theorem thus gives
arbitrarily long lists of \(k\) consecutive strips with
their intervening gaps of total order \(O(k)\) almost
surely in the anchor law.

Use the arm option and the change option alternately
along such a list. Connect consecutive strips by paths
between their facing guards missing both internally,
and join the specified ends inside each guard by a path
possibly of length zero. This gives a simple path with
all changes independent, missing each arm off its base.
The arm interiors on different strips are disjoint.
Choose shorter variants for the baseline and retain
one residue modulo \(h\) of the physical path coordinates
of the arm bases, giving \(\Omega(k)\) of them. The
translated coordinates \(0=F_0<F_1<\cdots\) have total
span \(O(k)\). For every \(i<j\) there are simple cycles
of all lengths
\[
                    F_j-F_i+2c+hu,\qquad 0\le u\le j-i,
\]
since at least \(j-i\) changes lie in between.

If \(4c\nmid h\), infinitely many dyadics are congruent
to \(2c\bmod h\), by periodicity modulo the odd part and
divisibility of \(2c\) by the two-part of \(h\).
The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
then yields a dyadic cycle, proving (1).

In particular (1) holds for all changes simultaneously
by countability. Let \(L\) be the largest available power,
finite by any one change, and set \(g=4L\). All changes
are divisible by \(g\). We may fix a realization with
these properties and disjoint guards escaping to both
ends whose degree sums are bounded by a single constant
\(H\). Indeed repeat the anchor construction for any
occurring pair and sufficiently large \(H\) on a
positive-probability event, without requiring a violation.

## Reduction to bounded exact links

Suppress bivalent vertices of \(B\) in series and combine
equal parallel links, with their full physical expansions,
as in [the infinite-block reduction](infinite_turn.md#the-reduction-stabilizes-locally).
Use a fair order of operations and stop if unequal parallel
lengths appear. Each finite-stage link is an exact
series-parallel expansion, of fixed positive through
length. Its internal vertices have no other incidences
in \(B\). The reduced graph stays infinite and 2-connected
by projecting paths after a deletion. Loops cannot occur,
as a bivalent with only one neighbor would be separated
by that neighbor.

Every such link can be traversed on a longitudinal double
ray by taking a ray through a physical edge in it. The
ray must pass between the two poles since the expansion
is finite and has no other exits. Every route in the link
can be substituted on that ray, and an alternative parallel
link can replace it. Thus parallel links agree modulo \(g\).
All power arms off such routes using only the link and its
internal groups have cost at most \(L\), as the supporting
ray can use the indicated route.

For \(g=4\) every bivalent of \(B\) has a direct mark.
Two cannot have a common neighbor by square exclusion.
Thus the bivalent chains have length at most three and
the stretched links (length above one) form a matching.
There are no parallel links by congruence, simplicity
and the matching property.

Suppose \(g\ge8\). We recall precisely the
[excess count for exact links](variable_core.md#charging-the-expanded-links-when-qge8)
that we need. Each exact link of length \(l\) has a
route with private power arms at \(m\) internal positions,
all within the expansion and its internal groups before
reaching the apex, giving excess
\[
               2m-l\ge
     \begin{cases}
       -1& l=1,\\
        0& l=2,\\
        1& l\ge3 .
     \end{cases}                                             \tag{2}
\]
Even length at least four gives at least two. The arms
are disjoint before the apex and miss the route elsewhere.

For the hypothesis check, the internal bivalents in any
series of bare edges have arms from their private groups.
Parallel parts have equal alternatives of length at least
three by simplicity and square exclusion, each containing
at least two internal bivalents by descent. Hence the
[two parallel comparisons](exact_line.md#parallel-parts-and-the-unused-branch)
apply. Both poles have degree two in the parallel part,
and an unused alternative supplies a power arm from a
chosen pole avoiding the other. This arm is used only
off a traversal in the other alternative and so has cost
at most \(L\). In particular the proof needs no spare
arm from an isolated two-edge link. These comparisons
join only marks to the apex or to the chosen pole.
All are among the allowed comparisons. In the expansion
at a finite stage the parts are finite, and the attachment
condition at their interior vertices is exactly the one
in the parallel argument.

By [arm placement](armed_slots.md#two-placement-bounds)
a physical cycle of length at least \(g\) with such arms
has nonpositive excess, strictly negative at length two
modulo four. A path with internal arms has excess at
most \(g-3\). These placement arguments use just
\(g=4L\) and arm costs at most \(L\), so include \(L=2\).
Unequal parallel lengths would give a cycle longer than
\(g\) with positive summed excess by (2), unless the shorter
link is bare. In that case the sum is nonnegative and
the length is two modulo four, still impossible.

There is a uniform bound on exact lengths. Every parallel
part has common length below \(g/2\), since both alternatives
contribute positive excess on their cycle. In a series
of \(k\ge1\) parallel parts and \(a\ge1\) bare edges
after flattening series compositions, the count proving
(2) gives excess at least
\[
               k-a+2k+2\max(0,a-k-1).
\]
Use one spare arm from each parallel part at the junction
toward one chosen bare edge and the arms between successive
bare edges. The displayed bound is at least \(2k-1\) and
also at least \(a-2\), so \(k,a\) are bounded by the path
placement bound. For \(a=0\) add the positive child
excesses, and for \(k=0\) all internal vertices are armed.
This proves the uniform bound, say \(l\le C(g)\).

Each physical edge stays in an expansion of bounded
diameter, since every edge of that expansion is on a
through route. Every change to the expansion strictly
increases its physical edge set, inside a fixed finite
ball by local finiteness. Thus each edge's expansion
stabilizes. All incident links at a surviving vertex
stabilize by its finite physical degree. The stabilized
graph \(H_0\) is simple by fairness, has minimum degree
at least three, and is infinite since finitely many
finite links could not cover \(B\).

The graph \(H_0\) is 2-connected by projecting finite
paths avoiding any one survivor. Replacing each edge by
its finite expansion preserves the ends. Rays project by
reading successive poles, and lift by choosing any fixed
route per expansion. To avoid a prescribed finite set
of physical vertices one can avoid the finite set of
surviving vertices there and both poles of every link
meeting it. In the reverse direction paths between
survivors avoiding a finite set of survivors project
to paths avoiding it. These tests show that \(H_0\)
has exactly the same two ends. Every edge is again
on a longitudinal double ray. Lengths in \(H_0\) now
use the exact weights of the links. Finite changes
on longitudinal double rays preserve length modulo
\(g\) by lifting with fixed realizations on the tails.

## No finite part behind two vertices

Suppose two vertices \(x,y\) of \(H_0\) cut off a finite
nonempty component \(U\). Choose such a component of
smallest order. Take its graph with its two contacts
and the virtual edge \(xy\), omitting any physical
\(xy\) edge. The cap is simple, 2-connected by excursion
replacement, and of order at least four by the interior
degree bound. It is 3-connected. Another separating pair
would leave a smaller component missing the surviving
contacts, which lie together by the cap edge when both
survive. The original pair leaves \(U\) connected.
All \(x,y\) paths here avoiding the virtual edge have
one residue modulo \(g\). Indeed a longitudinal double
ray through an incidence of \(U\) passes once across it
between \(x,y\), so any such path may be substituted.

Apply the [cycle argument](variable_core.md#reducing-one-block)
with \(u=x,v=y\). On a cycle through \(x\) in the cap
minus \(y\) maximizing the component of \(y\) off the
cycle, every site sees that component. Thus both arcs
from \(x\) to any other site can use a common continuation
to \(y\). Subtraction at consecutive sites shows every
edge of the cycle off \(x\) has length divisible by \(g/2\).

At \(g=4\) such edges have length two and form a matching,
giving a triangle of weights one, two, one, a physical
square. For \(g\ge8\) two such edges give a cycle of
length at least \(g\) with excess at least \(2+2-1-1>0\).
If there is just one, the cycle is a triangle, say with
opposite weight \(w\) and incident weights \(a,b\).
The same arc comparison gives \(a\equiv b+w\bmod g\).
At \(w=g/2\) one incident weight exceeds \(g/2\),
giving length above \(g\) and positive excess. At
\(w\ge g\) we again have positive excess unless both
incident edges are bare. Then \(g\mid w\), the cycle has
length two modulo four and the excess is nonnegative.
This proves the asserted impossibility. All physical
expansions in each cycle use distinct links, and the
arms counted in (2) use disjoint private interiors.

## A finite cap protecting any prescribed central set

The graph \(H_0\) has end cuts of uniformly bounded edge
size arbitrarily far on either side. Indeed take an
escaping guard of \(B\) of degree sum at most \(H\)
as above and the edge boundary of its outer infinite
side. Remove in \(H_0\) the at most \(H\) links whose
expansions meet that edge boundary. No remaining path
can cross from that side to the other. Take the infinite
component on the outer side, whose boundary in \(H_0\)
has size at most \(H\). It exists by projection of
a tail far enough beyond the guard. Its surviving
vertices all belong to the indicated outer side of the
original guard. Thus these connected infinite sets
can be taken arbitrarily far toward that end.

Fix any finite connected set \(Z\) of at least four
vertices of \(H_0\). For each \(w\in Z\) there are two
rays from \(w\) to the right end disjoint except at \(w\).
Indeed take two disjoint longitudinal double rays and
a finite 2-connected subgraph containing \(w\) and a point
on each of their right tails. Such a subgraph exists by
[finite two-fans](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction).
Use tails beyond \(w\) and take a fan inside the finite
subgraph to the last sites of the tails in it. Continue
along the disjoint tails. Make the reflected choice for
the left end.

Take the two connected infinite outer sets far enough
apart to be disjoint, nonadjacent, disjoint from \(Z\),
and each missing all the chosen rays toward the opposite
end. This last requirement is possible since the finite
collection of opposite rays eventually stays on the other
side of any fixed intermediate guard. Contract the left
set to \(p\) and the right one to \(q\), and add a virtual
edge \(pq\). The graph is finite. Indeed the outer sets
have finite edge boundary, so there are only finitely
many remaining components. Another infinite one would
give a third end by removing the boundary vertices.
Keep just one of any parallel links. The degrees at
\(p,q\) are at most \(H+1\).

Choose a reference site and an outward infinite ray
in each contracted side starting at that site. For each link
at a new root take a simple path within the contracted
side from its old endpoint to the reference ray, stopping
at its first contact at distance \(j\) along that ray.
Give the link its old weight plus the chosen path length
**minus** \(j\). These lengths use the exact weights.
All simple \(p,q\) paths avoiding \(pq\) then agree in
total weight modulo \(g\). Each path extends along its
chosen approaches and the two outward rays to a simple
longitudinal double ray. Truncate any two of these at
common far points on the reference rays. The lengths
between the truncations equal the assigned path weights
plus the same two reference distances. This proves the
congruence even if some artificial weights are negative.

The resulting cap is connected and stays connected on
removing a nonroot by projection. Removing a root might
disconnect it. We next retain a 3-connected cap by
discarding only regions at the roots. We give the details
to account for cuts created by contraction.

Maintain these properties.

* All surviving edges off \(p,q\) are original weighted
  edges of \(H_0\). Every surviving nonroot which has
  lost a neighbor of \(H_0\) is adjacent to at least
  one root.
* The graph is connected after deletion of any nonroot.
  For every \(w\in Z\), after deleting either root and
  optionally one other vertex different from \(w\) and
  the remaining root, \(w\) reaches that remaining root.
  This holds initially by the two fans to the corresponding
  end, trimmed at first entry to its contracted set.
  Each ray to that end eventually enters that set,
  since its finite boundary would otherwise separate
  a tail from the same end inside the set.
* \(Z\) survives connected, \(pq\) remains the virtual
  edge, root degrees are at most \(H+1\), and all
  \(p,q\) paths avoiding \(pq\) have the stated residue.

No two nonroots separate the graph. A component missing
the adjacent roots after deleting them would have no root
neighbor and hence would already be cut off in \(H_0\)
by the two nonroots, contradicting the finite-part
exclusion.

For a separating set of one or two vertices containing
just one root, say \(p\), discard a component missing
\(q\). It misses \(Z\) by the second property. If the
other deleted vertex \(t\) is present and sees the
discarded component, so does \(p\), since deletion of
\(t\) alone does not separate. In that case insert a
single edge \(pt\) if absent, weighted by the length
of a passage through the discarded component. If both
roots form the separator, just discard any component
missing \(Z\).

These operations preserve all properties. Lost nonroot
incidences are covered by the new or retained adjacency
\(pt\) when needed. Paths witnessing connectivity or
the claims about \(Z\) can replace a passage through the
deleted component by the edge at its two boundary
vertices, including \(pq\) when those were the separator.
A path avoiding any specified deletion still does so
after replacement. Conversely a path testing congruence
that uses a new edge can expand it through the discarded
component, whose interior is private. No root degree
increases, since a new edge replaces at least one old
incidence. Order decreases each time, yielding a simple
3-connected cap containing \(Z\).

## Counting bands away from the two artificial roots

Apply the [band decomposition](clean_strands.md#decomposition-and-clean-pieces)
to this cap rooted at \(pq\), with weights taken modulo
\(g\). The [interior-weight lemma](interior_weights.md)
is purely additive and allows the artificial weights.
Recall that each band has \(n'\ge2\) internal vertices
inducing a connected graph, and every link between two
such vertices has weight divisible by \(g/2\). All such
links are actual links of \(H_0\). At an end an original
root contributes at most \(H\) incidences into the band.
Every interface to a neighboring band consists of two
links with distinct ends on both sides.

The internal graph in a band is a tree. For \(g=4\)
the links are stretched and form a matching. For
\(g\ge8\) they each contribute excess at least two,
so an internal cycle would have length at least \(g\)
and positive excess, impossible. If \(d\) is the number
of incidences from outside the band, the degree sum gives
\[
                    3n'\le2(n'-1)+d .
\]
In particular the end bands have bounded size, including
the case of a single band. A middle band has \(d=4\)
and thus precisely two vertices, with their one internal
link.

For \(g\ge8\) two consecutive middle bands are impossible.
Their two internal links and the two links of the intervening
interface give a cycle using no artificial edge. It has
length at least \(g\) and excess at least \(2+2-1-1>0\).

For \(g=4\) each middle internal link has length two, so
the links of every interface between middle bands have
length one by the matching property. Three consecutive
middle bands would give a physical octagon. Use the
internal links of the first and third, and both links
of each of the two interfaces between them. At the middle
pair of vertices the interfaces continue in two disjoint
paths because each uses distinct ends.

Thus the order of the cap is bounded in terms of \(H\)
alone. This contradicts preservation of the arbitrarily
large connected set \(Z\), and proves the theorem.
