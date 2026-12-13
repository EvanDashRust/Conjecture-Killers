# The two-ended case with only two longitudinal tracks

Let \(G\) be an infinite connected locally finite simple
unimodular random graph, 2-connected, of minimum degree
at least three, with exactly two ends. Assume it has no
dyadic cycle and no finite obstruction to the
[two-site test](terminal_runs.md). Thus there is no
nonempty finite simple dyadic-free graph of minimum degree
at least two with at most one bivalent that becomes a
subgraph of \(G\) after deleting at most two vertices.
All paths and cycles are simple. A dyadic is a power of
two at least four. A longitudinal double ray has a tail
in each end.

**Theorem.** On the event that there are no three disjoint
longitudinal double rays, almost surely for every pair of
positive integers \(m,r\) and every \(L\ge1\), there are
\(r\) runs of cycle lengths, each of \(m+1\) consecutive
even integers, with the first minimum greater than
\(L\) and the minimum of each later run greater than
\(L\) times the maximum of its predecessor. All the
cycles realizing these runs can use one common edge.

In fact on this event the orders of finite components
behind two vertices are almost surely unbounded. The proof
uses no bound on the number of disjoint rays to one
particular end.

## Unbounded finite components

Take a finite component \(D\) after deleting \(x,y\) and
restore its incidences to \(x,y\), without adding any edge
between them. Call this piece \(W\). Both sites see \(D\)
by 2-connectivity. Adding \(xy\) makes \(W\) 2-connected
by compressing exterior excursions after any one deletion.
Consequently it is a chain of blocks and bridges between
the poles, with all internal degrees at least three.
Each nonbridge block has at least two incidences at each
of its ports and degree at least three at every other site.
Consecutive bridges are impossible.

Along a sequence with \(|D|\) unbounded, take a subsequence
with either a growing nonbridge block or arbitrarily many
of them. The former gives step-two runs of \(m+1\) terms of
each parity between the poles, with one edge fixed throughout
each run, by the [terminal theorem](terminal_runs.md)
and fixed passages on the rest of the chain. In the latter
case fix one block passage and use independent
[unit changes](unit_passage.md#two-terminal-consequence)
in the others. All comparisons are covered by the two-site
test. We obtain the same two runs, each with a fixed edge.

In \(G-D\) there are \(x,y\) paths of unbounded length.
Indeed adding \(xy\) if absent makes this graph 2-connected,
again by compression. Every remote edge can be put on an
\(x,y\) path by linking its ends disjointly to \(x,y\)
in this completion, possible by Menger. The two links
cannot use \(xy\), and local finiteness gives arbitrarily
remote edges. Keep an unbounded family of one parity.
For a single sufficiently large \(D\), close the run of
the **same** parity in \(W\) with successively longer
members of this family to meet all separation requirements.
The chosen run supplies the common edge.

It remains to exclude bounded component orders. Suppose
with positive probability that no such component has
more than \(K\) vertices, for some fixed \(K\), and
condition also on no three longitudinal tracks.

## A finite band

Take two disjoint pairs \(X,Y\) separating the two ends,
in that order, with disjoint finite connected hulls.
We use the [finite pair decomposition](../shore_push/VertexPairStripCells.md)
with off-path expansions retained. Each pair leaves one
infinite component on each side, possibly with additional
finite components. Both sites of each pair see each
infinite component since no one vertex separates the ends.
The two sites of \(Y\) lie in the open right component of
\(G-X\) and conversely for \(X\) on the left of \(Y\).
Indeed the disjoint connected hulls order the pairs as
in [the guard argument](two_ended_marks.md#ends-and-guards).
Neither pair can be in a finite component off the other,
as the other hull would still connect the two outer sides.

Remove the open left component off \(X\) and open right
component off \(Y\). The retained band is finite. There
are only finitely many components off the four sites,
and an infinite one in the middle would supply a third
end. Retain all physical edges there except for any
within \(X\) or \(Y\), and add one virtual edge across
each pair. This simple cap is 2-connected by replacing
excursions into either omitted side by its virtual edge,
before or after any single deletion. Every retained site
outside the two pairs still has its full physical star.

For disjoint interiors between consecutive bands we
also omit all finite components off \(X\) and off \(Y\)
attached just to their own pair. This preserves the same
cap and star properties by the same compression. Bands
then meet only at consecutive boundary pairs.

Follow the SPQR tree path between the two virtual edge
leaves. Each node on this path has two marked links,
pointing left and right. The other links expand to single
edges or to finite pieces meeting the rest only at their
poles. Sites of an outer pair occurring inside such a
piece must be poles, since both distinguished leaves lie
on the other side of its tree edge. Thus each piece has
full physical degrees internally. All its internal
components off its poles have order at most \(K\). The
completion at its poles is 2-connected, as usual for
split components.

Every nonbare link supplies two terminal lengths differing
by one, by the same block argument as before. Every link
also supplies a terminal length that is a power of two,
allowing one or two, bounded by \(K+1\). Take a terminal
edge if present. Otherwise take a component between the
poles and restore its incidences to them. A common neighbor
gives two. If there is none, fuse the poles. The new
vertex has degree at least two, all others degree at
least three. The forced dyadic opens to a pole passage
since the physical graph has none. This uses at most
one exceptional vertex in the comparison.

At every node take two disjoint through passages between
the two marked pairs. These use no marked edge. At a
common socket use a trivial path. At a rigid node the
passages are given by a cycle containing the two marks.
At a series node use the two remaining arcs, and at a
parallel node both sites stay fixed. Choices at the nodes
are independent. The skeletons containing any given site
are an interval on the tree path, so matching sites at
successive pairs gives two disjoint simple paths, ignoring
stationary steps. This is the running intersection argument
of the cited finite pair decomposition. Every expansion
has private interior. Write \(T\) for the total length
of a reference pair of through paths. It is at least
twice the distance between the bounding pairs and at
most the order of the band.

## Options at the nodes

We first look for a pair of through totals differing by
one or two. Call this a small change.

* At a series node a nonbare unmarked link supplies a
  unit change. Otherwise each unmarked link is bare.
  Two consecutive unmarked links would have a common
  internal bivalent in the physical graph. Thus the
  total advance is one or two.
* A parallel node is stationary. At least one other
  link is present, so there is a physical path of power
  length at most \(K+1\) across its pair.
* At a rigid node, if a cycle containing both marked
  edges can traverse a nonbare third link, it gives a
  unit change. Assume henceforth this is impossible.

For disjoint marks at the rigid node there can be at
most one nonbare third link, and together with the marks
it gives a proper three-edge cut by
[the three-edge argument](zigzag_choices.md#the-branching-nodes-at-a-fixed-count).
Two different cuts would give a two-edge cut by symmetric
difference. With no nonbare third link the
[two-mark step theorem](two_mark_step.md) gives a small
change, as the unmarked graph is physical. With a cut
the shores are 2-connected with distinct sites at the
three cut edges on each side. Within either shore the
two marked ends have degree at least two, and only
the third cut endpoint can be another bivalent. Apply
the [one-spare unit theorem](spare_unit.md) on one
shore and keep a fixed path on the other. This also
gives a small change. Here and below, in the unit proof
one minimizes over the physical subgraphs being tested.
The smaller block and separating-pair pieces are physical,
and the parity tests by edge addition and identification
are covered by the assumed two-site comparisons.

For incident marks \(ws,wt\), every link not incident
to \(w\) lies on a simple \(s,t\) path in the skeleton
minus \(w\), by its 2-connectivity. Thus the latter
graph \(J\) is physical with unit lengths. The passage
at \(w\) stays still. Every internal bivalent of \(J\)
has a link to \(w\) in the skeleton. Regard its physical
expansion as a private decoration of that bivalent to
the apex \(w\), which in this argument is an actual
vertex. Each supplies the bounded power arm just proved.
There is no need for extra decorations on the other
sites. All tests at the apex are available, since the
decorated graph is physical and each merger or new
vertex used in the slot arguments costs at most one
changed vertex. The version allowing a decoration with
a single apex incidence is explicit in
[the nonbare path bound](nonbare_path.md).

If there is no internal bivalent, use the one-spare
unit theorem directly on \(J\). Otherwise, when the
through length in \(J\) varies, use the
[varying slot test](nonbare_path.md#what-a-varying-slot-must-offer).
We obtain a positive change \(h\) of through length
and a possibly different through passage carrying
a path of power length \(c\) from a site of this
passage to \(w\), disjoint otherwise from both tracks,
with
\[
                            2^{\nu_2(h)}\mid 2c.              \tag{1}
\]
Call such a path between the tracks a rung. It can
start at a pole. Its interior is private to the node.

## Exact incident nodes and a bound on the band length

We show that a band admitting neither a small change nor
the options (1) has bounded \(T\) in terms of \(K\).
The only rigid nodes still possible are incident-mark
nodes where \(J\) is exact, all \(s,t\) paths having
one common length \(d\).

These \(d\) are uniformly bounded by the
[exact-slot theorem](adaptive_slots.md#exact-slots-with-a-local-bound-on-spare-arms).
In fact a simple passage from a bivalent to \(w\)
within its decoration has length at most \(K+1\)
since the interior lies in a single component off
the two poles. This is the sufficient condition there
for local spare-arm bounds. For each such \(J\) we
can take a passage carrying \(a\) interior power rungs
to \(w\) and, if desired, one further power rung
from its right pole, with
\[
                         2a\ge d+1 .                         \tag{2}
\]
All these rungs have bounded costs in terms of \(K\),
have disjoint interiors and meet the through paths
only at their bases and \(w\). To recall the count
from [the exact route proof](exact_line.md#counting-positions),
\(J\) is 2-connected, so its outermost decomposition
is parallel, with two alternatives of length at least
three. On a chosen passage let \(V\) count internal
bivalents and \(P'\) count traversed parallel parts,
including the outer one. Then \(V\ge2\) and
\(d-1\le V+2P'-2\). At every bivalent use its own
arm, and for every parallel part except the outer one
use an arm from its left pole in the unused alternative,
avoiding its right pole. These starts are distinct
and internal, since each alternative begins and ends
with an edge. Thus \(a=V+P'-1\) works. The outer
unused alternative provides the optional arm at the
right pole avoiding the left. The local bound applies
since \(d\) is bounded.

Give each node an interval on a clock starting at zero
and advancing by the sum of the two through lengths
there. A rung is at the sum of the positions of its
two ends along their respective through paths from
the left of the band. Use the following rungs.

* At every parallel node use its power rung.
* At every rigid node use the \(a\) interior rungs
  in (2), and the extra right rung just when the
  immediately following node is series.

All chosen positions are distinct. Series and rigid
nodes have positive advance, parallel nodes are never
consecutive, and an extra right rung is followed
by a positive advance. For rungs at positions \(i<j\)
of costs \(c_i,c_j\), their union with the portions
of the two tracks between them is a simple cycle of
length
\[
                         j-i+c_i+c_j .
\]
Indeed the ends occur in the same weak order on
the two tracks, including within a rigid node where
one track stays still. The two rungs may have a single
common endpoint, in which case its intervening track
section is trivial. The rung interiors are disjoint
and miss both tracks. Thus this length is never a power.

Let \(p\) be the number of rungs. The
[two-image bound](power_columns.md#counting-with-both-ends-of-a-distance-interval)
on positions \(0,\ldots,T\), at a bounded power greater than
all the costs, gives \(2p-T\le O_K(1)\).
On the other hand
\[
             2p-T\ \ge\ \#\{\text{rigid nodes}\}-2 .
\]
Each rigid node contributes at least one by (2).
Each series node costs at most two and, except possibly
the first, is preceded by a parallel node or a rigid
node, since consecutive series nodes are merged.
The preceding node supplies a rung worth two in
addition to any counted in (2).

There are therefore boundedly many rigid nodes.
In each remaining alternating parallel-series run,
positions of consecutive parallel rungs differ by
one or two. The same two-image bound within the
span of this run shows that only boundedly many
of the gaps can be one. Indeed for \(b\) rungs
and \(j\) gaps of one their span is \(2(b-1)-j\).
A run with all gaps two has bounded length by
[the spacing bound](nonbare_path.md#an-elementary-spacing-bound-including-cost-two),
which uses precisely that \(2(l-k)+c_k+c_l\) is
never a power when the rungs are numbered consecutively
and \(k<l\). Thus the whole band has bounded \(T\).

It follows that sufficiently distant pairs give
a band with a small change or with (1). The parity
argument below needs a physical connection between
the two tracks, for which we retain a further guard
inside each band.

## Stationary choice of pairs

There is a two-site end separator. Otherwise Menger
between connected guards far out on opposite sides
gives three disjoint paths. Indeed any two deletions
leave a longitudinal path between surviving guard
sites, by joining the two remote tails and trimming
at the guards. One can take finite Menger in the
closed finite strip between them. A diagonal limit
as in [the two-track existence proof](two_ended_marks.md#ends-and-guards)
then gives three disjoint longitudinal double rays.
For each color use the net flow one across a fixed
finite cut separating the two ends. A double ray
with both ends on the same side contributes zero,
so at least one is longitudinal. A singleton separator
is impossible by 2-connectivity.

Orient the ends by a fair independent choice. Fix
a required separation \(M\) large enough for the band
conclusion. By countability we may condition on having
a separating pair with a connected hull of order
at most \(B\), with \(B\) fixed. Take as candidates
all sites on any such hull. Following
[stationary repetition](two_ended_marks.md#stationary-repetition-of-witnesses),
retain those with least independent continuous label
among candidates at distance at most \(3B+M\), choosing
a witnessing pair and hull for each by fresh labels.
These anchors have positive root probability by
visibility and local finiteness. Their hulls are
disjoint guards, linearly ordered with finite intervals
and with no first or last anchor by mass transport.
Condition on the invariant event that anchors occur,
or work directly under rooting at an anchor. A
positive-probability contrary law suffices.

Moving the root to the successor preserves the
anchor-rooted law by mass transport. Use **every second**
pair as a boundary, so the intervening unused hull is
a connected guard inside each band. Indeed it lies on
the inner sides of both boundary pairs by the order
of the disjoint hulls. It is unaffected by deleting
finite components incident just to a boundary pair.
Both through paths meet it, since each can be extended
on its own into the two infinite exterior components,
reaching both ends. The sequence of bands under the
second successor is still stationary. Their orders
have finite expectation. Indeed if we count the band from
each anchor to its second successor then each vertex
belongs to at most three bands, so sending one unit per
membership to the left anchor gives expected band order
at most three times the reciprocal of the anchor
probability.

We may choose all finite decompositions and paths
equivariantly with further independent labels. This
gives a stationary sequence of finite bands. By the
pointwise ergodic theorem almost surely the total
order in the first \(n\) bands is \(O(n)\), and
every occurring member of a countable list of band
types has positive asymptotic frequency, on its
event of occurrence. For the latter, a zero conditional
frequency on an invariant event gives zero probability
at every index there.

## Closing through recurrent bands

Take a finite band type occurring at positive frequency,
including its ordered interfaces and all chosen passage
data. For every other type fix any through pair. Through
pairs concatenate across bands since the boundary pairs
are their only common vertices. Any permutation of the
two ends is allowed. The sum of the two passage lengths
adds across the concatenation.

Give the occurrences of the recurrent type the baselines
specified below. The coordinate of each band is the sum
of the baseline through totals strictly before it, starting
at zero. In the first \(n\) bands there are linearly many
occurrences at distinct coordinates of span \(O(n)\).
Keep a positive fraction as end bands and write \(F_i\)
for their coordinates in retained order. For every two
retained bands, the intervening ones give independent
variations and the two end bands close the tracks.
The resulting sets of lengths contradict the
[integer selection lemma](discrete_scales.md#integer-selection-lemma).

### A small change

Use as baseline the shorter through total \(b\)
of the two options. Extend the two physical paths
to a spanning tree of their common component in
the band, possible by the interior guard. Let
\(l,r'\) be the tree distances between the two
left sites and the two right sites respectively.
Bipartition of the tree gives
\[
                         l+r'\equiv b\pmod 2.
\]
Use the tree path on the right as the closing path
in the earlier end band and the one on the left in
the later end band. These are separate occasions.
Keep every third occurrence of the type and then
a most frequent parity of its coordinate. Between
retained indices \(i<j\) there are at least \(2(j-i)\)
further occurrences. A change of two in one such
band or of one in each of two bands supplies an
increment of two. The cycles therefore include
\[
              F_j-F_i+(r'+l-b)+2u,\qquad 0\le u\le j-i.
\]
All are even. Both closing paths meet the
intervening bands only at their own two sites of
attachment, giving simple cycles. After translating
the coordinates to start at zero, the cited lemma
applies with fixed correction \(r'+l-b\), step two
and all dyadics eligible.

### A change with a power rung

For (1) use the armed through pair as baseline at
every even occurrence of the type, and the shorter
of the two through totals differing by \(h\) at
every odd occurrence. Only the odd occurrences need
to provide changes. After computing the coordinates
with these baselines, retain the even occurrences
of a most frequent coordinate residue modulo \(h\).

Write \(b'\) for the armed total and \(a\) for
the sum of the distances to the two rung ends
from the left sites on this pair. Thus its two
ways of closing, from the left and from the right,
have lengths \(a+c\) and \(b'-a+c\), respectively.
They are simple even if one rung end is a boundary
site. The two closures and intervening bands give
\[
                     F_j-F_i+2c+hu,\qquad 0\le u\le j-i .
\]
Indeed the subtracted baseline at the earlier end
band is \(b'\), and there are at least \(j-i\)
reserved odd occurrences strictly between the two
retained end bands. These cycles are simple by
the same disjointness as before. By (1), dyadics
equal to \(2c\) modulo \(h\) occur infinitely often,
by periodicity modulo its odd part. The cited lemma
with step \(h\) and this eligible set forces a dyadic.

This excludes bounded finite components under the
stated hypotheses and proves the theorem.
