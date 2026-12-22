# Two ends when only line sites are sampled

**Written result.** Let a connected locally finite simple infinite
graph have minimum degree three, be 2-connected, have two ends, be
dyadic-free, and pass the finite [two-site test](terminal_runs.md).
It has a nonempty collection of disjoint oriented double rays called
lines. The root is on their union. Assume mass transport between
**line sites** for all invariant nonnegative transports, with the
whole graph visible as a decoration. This is all the stationarity
used below. There is no assumption of a probability law uniform
over the off-line vertices, or a finite mean number of such vertices
per line site.

Almost surely there is exactly one line, and on that line a
replacement of a finite interval by a **longer** simple path is
possible, with the same endpoints and avoiding the two remaining
tails. In particular a single longitudinal line locally longest
under all such replacements is also impossible. This extends the
application of [the finite-mean argument](spacing_mean.md).

## What is integrable

A nonempty invariant set of line sites has positive root probability,
by sending one unit per line site to its nearest members, dividing
ties. An invariant finite nonempty set, even of off-line sites, is
impossible: take its nearest line sites first. Independent random
labels and invariant conditioning preserve these statements.

The [guard ordering and line-direction argument](single_line.md#line-directions)
uses just these facts. Finite connected sets separating the ends
can be chosen in an invariant disjoint bi-infinite sequence.
Every line is longitudinal: two tails going to the same end give
a first or last visited guard, receiving infinite mass on the
line. There are finitely many lines since each meets a fixed
guard. Choose their order uniformly, and orient the two ends by
a fair bit. Reverse the line coordinates as necessary.

For disjoint, ordered, connected guards selected invariantly, root
the process at the **first hit on line 1** of a selected guard.
These anchors are in guard order since a path from the left tail
cannot reach a later guard before an earlier one. The law conditional
on a root anchor is stationary for the successor shift by transporting
a bounded test along the bijection. On **each** line the mean distance
between first hits of successive guards is finite. Send one unit
from each site in the half-open gap on that line to the corresponding
anchor on line 1. Its expected receipt before conditioning is at most
one.

When using bounded witnesses below, also require that on each line
the interval from first to last visit to any one witness has length
at most a fixed H. This is legitimate by countable exhaustion:
there are finitely many lines, each visits a finite witness only
finitely often, and we can condition on existence for some H.
Select disjoint witnesses by the local priority rule of the cited
guard argument with the enlarged bound. The absence of extremal
selected witnesses follows from the same finite-set argument.
Thus all first-to-last lengths we use are bounded. In particular,
no bound on how often a line can oscillate across *arbitrary*
unselected guards is being assumed.

Suppose there are at least two lines, or else the unique line is
locally longest as in the statement. Two disjoint proper passages
between separated guards can now be given finite mean total length.

* With two lines, use a subpath of each, stopping on first hitting
  the right guard and starting at the last hit of the left one
  before that time. These paths are disjoint, and the lengths are
  bounded by the corresponding first-hit gaps.
* With one locally longest line, **every** proper passage is bounded
  by the length between first hit of the left guard and last hit of
  the right guard on that line. Join to those sites inside the
  connected guards. The earlier tail lies on the open left side,
  the later one on the open right side, while the proper passage
  has interior between the guards. This is a simple replacement.
  Choose two disjoint proper passages by Menger and trimming.
  The comparisons bounding them are separate.

For three disjoint longitudinal double rays, designated or not,
apply the [deterministic strip construction](three_tracks_unit.md#a-deterministic-reduction-to-three-connectivity).
The local one-step assumption on nonbare expansions there follows
from the two-site test as explained in that proof. Select the
bounded witness strips with the additional H restriction just
described, anchoring on line 1. The two connector lengths between
successive strips have finite mean by the preceding argument for
their facing guards (first hits of the strip and either of its
guards differ by at most H). The baseline and end caps within the
strips are bounded. The [through-menu and phase calculation](three_tracks_unit.md#repetition-and-a-fixed-edge)
therefore gives all sufficiently large even lengths. It uses only
these integrable costs, an ergodic component with a recurring
bounded menu of gcd one or two, and physical disjoint passages.
The off-line order of a gap is not used. This gives a contradiction.

## Two tracks without a bound on finite components

In the absence of three longitudinal rays in each direction linked
into three disjoint longitudinal double rays, a separating pair
exists by the [end Menger argument](two_tracks_unit.md). Use its
invariant, disjoint, bounded connected hulls as guards, with the H
restriction. Take every second pair as boundary in the stationary
process, leaving an intermediate guard in each band. The band
convention is exactly that of [the finite decomposition](two_tracks_unit.md#a-finite-band).
A direct edge on the boundary pair and any finite components
attached only there are set aside at that seam. The two boundary
sites are distinct, and both see the open infinite side in each
direction. All internal sites away from the boundary pairs retain
their full stars.

The **minimum through total** in one band is integrable. With two
lines each must use exactly one vertex of each separating pair,
so their segments give a through pair. With one locally longest
line extend each single through path from its left socket into the
open left side to first hit the preceding hull, and from its right
socket similarly to the next hull beyond the band. These extensions
are disjoint from the band away from their starts and from one
another. The outer hulls are in the respective open exterior sides,
since they are connected and disjoint from the boundary guards.
This gives a proper passage between outer hulls bounded as above.
For the two-line case the boundary visits lie within H of first
hits. The bound uses a fixed number of integrable gaps in either
case.

If a band admits either a change of one or two, or an armed change
as in [the node tests](two_tracks_unit.md#options-at-the-nodes),
take a fixed such finite type recurring with positive frequency.
Use minimum through pairs outside occurrences of this type. On
the chosen type use the fixed options in [the closing argument](two_tracks_unit.md#closing-through-recurrent-bands).
The through clock now has total O(n) over n bands by integrability,
including any bounded changes of reference at occurrences. The two
ends of the selected sequence of bands physically close the two
tracks. For a small change the corrections have the even parity
given by the spanning tree. For an armed change of magnitude h
with power rung c the totals have the form F_j−F_i+2c+hu on a
common residue class of the F values, 0≤u≤j−i. The two-part of
h divides 2c. In both cases the [integer selection lemma](discrete_scales.md#integer-selection-lemma)
forces a dyadic. Here and in what follows the alternative of no
occurrences is justified by stationarity and countability of all
finite marked types, conditioning on the invariant event as needed.

It remains to rule out a sequence all of whose bands fail both
change tests. This is precisely where replacing physical volume
by line length requires a new argument.

## Concatenating the finite decompositions

Use the SPQR paths of the bands. We spell out the properties of
[the exact-node proof](two_tracks_unit.md#exact-incident-nodes-and-a-bound-on-the-band-length)
that do not require a uniform size bound. Each band is finite so
the local tests there apply with a bound chosen afresh for that
band. There is no uniform bound on the costs.

* An S node advances by one or two, using bare edges with at most
  one advance along either track. A P node is stationary and has
  an unmarked passage across its pair, an edge or an ordinary
  two-pole expansion with full interior degrees.
* An R node must have incident marks and an exact opposite slot
  of length d≥3. Its passage advances just one track by d. At
  distinct interior clock positions it offers a collection of a
  power rungs with 2a≥d+1, disjoint off the tracks. It also offers
  a further power rung at its output pair if the next node is S.
  These are the [private-arm count](exact_line.md#counting-positions)
  and the unused outer branch. The rung arms can share the
  stationary track vertex, so its portion of a rectangle can
  have length zero.
* The reference total is independent of the possible choices
  in this no-change case. Indeed any disjoint through pair must
  use one socket per path at every intermediate two-socket cut.
  Neither path can cross back since the other socket is allocated.
  Each path therefore follows the skeletons in order, allowing
  ties at persistent sockets. This gives the local options of the
  finite decomposition. Hence the reference total equals the
  minimum and is integrable.

At a seam insert a P node if there is a set-aside edge or finite
piece, with that resource as its unmarked expansion. Otherwise
simply concatenate. There is no endpoint P in the trimmed band,
since an extra link parallel to the end mark would be just a
resource set aside at that seam. The first and last actual nodes
exist since the separating pairs are disjoint.

Merge adjacent S nodes at seams. Indeed with no intervening P a
site moving on both sides would be bivalent, since its two active
bare edges would be its only incidences. Thus the moves in adjacent
S nodes use disjoint tracks and combine to advance two. This also
rules out any longer consecutive run, since an entire band of
one one-track S move would have a common boundary socket. There are now no adjacent S
nodes and no adjacent P nodes. Rigid nodes keep their passage and
rung options, including the choice to use the right rung just before
a series step. Distinct bands meet only at their two shared sockets.
This concatenation uses actual disjoint edges at every step. It
does not require uniqueness of a decomposition of an infinite graph.
The placements can be made stationary by choosing finite reference
data with independent labels at the bands and seams.

## Charging positions, then using the companion prices

Use a clock advancing by the sum along the two tracks. For each P
use one power rung. In each R use the interior rungs above, and
its right rung exactly when followed by S. These positions are
distinct. At any two of them the two rungs and intervening track
sections make one physical cycle, as the tracks are disjoint and
the rungs are private off them. Their cost is the clock difference
plus their two powers.

For the first n bands let T be their through total. Count p rungs
in the half-open clock window of length T. Then

    2p−T ≥ (# R nodes) + (# unit S advances) − O(1).

Each R pays for its own advance and contributes at least one more
unit. Each S has a preceding P or an R with an additional right
rung paying two. A cut through a merged S or a boundary charge
alters the comparison by only a constant. Equivalently count R
by its start in the window, since the window starts and ends at
original seams and cuts no R in its interior.

For fixed power K, the [two-image count](power_columns.md#counting-with-both-ends-of-a-distance-interval)
gives 2p_{<K} ≤ T+2K on the retained costs below K. The number of
positions in one band is bounded by its through total, of finite
mean. All costs are finite. Hence the expected count of positions
of cost ≥K per band tends to zero by dominated convergence,
**without a moment of the costs**. Taking expectations, dividing
by n and then letting K grow forces zero mean count of R and
unit S nodes. Almost surely none occur, by stationarity.

Thus P nodes and S advances of two alternate. At each P node take
a direct edge if possible, else one nonbare expansion with all
interior incidences. Its terminals may have any degree within it.
It offers an ordinary column in the sense of [mixed aligned
strips](mixed_aligned.md). The needed comparisons are finite and
change at most two sites: for a merger delete the merged site,
and for a fresh two-edge passage delete its middle. The remaining
graph is a physical subgraph. Pruning a leaf changes nothing else
in the comparison target.

Successive P positions differ by two in the through clock, one unit
on each rail. Thus the mixed aligned count applies in any clock
window, including all the companion prices. P positions number
T/2+O(1) there. Discard the positions with prices at least S for
a fixed power S. Their expected count per band tends to zero as S
increases, again by the integrable through total. The inequality
n_columns ≤ 22·discarded + 13S + 10, divided by the number of
bands after taking expectations, now contradicts positive mean
advance. This proves the result.

The graph-level dependencies here are the finite node and strip
arguments linked above. The new steps concern the scope of mass
transport, finite-mean passage bounds and the no-change case with
arbitrary decoration prices. No Lean certification is claimed.
