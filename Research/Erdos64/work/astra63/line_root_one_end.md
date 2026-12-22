# One-ended graphs with mass transport only on line sites

Let a connected locally finite simple one-ended 2-connected
infinite graph have minimum degree at least three, no dyadic cycle,
and a nonempty system of oriented disjoint double rays called lines.
As in [the two-ended result](line_root_two_ends.md) assume mass
transport between line sites, rooting on their union, and no bound
on decoration volume. For the last step assume jointly decorated edge
cuts into finite components for which the probability a line root
is within any fixed radius of a cut endpoint tends to zero.
The line-site mass transport identity is assumed jointly with
these cut decorations.

**Result.** Almost surely there is exactly one line. No mean size,
mean radius or moment of exterior decorations is required. We do
not rule out one line with very large but finite exterior pieces.

## Speed and the problem with finite multiplicity

The [positive speed proof](line_speed.md) through its exact dyadic
closure applies. Indeed the shifts and frequencies use only roots on
each line, and the patch and collar are deterministic. To be explicit,
a patch with a one- or two-unit change has disjoint escapes by the
[finite-trap or peripheral argument](universal_turns.md#a-small-step-despite-finite-traps).
The [collar installation](local_reservoir.md#the-line-event-cannot-have-marks)
places both options on any one specified line, using no other site's
incidence outside a finite support. The same applies to an odd change
if the graph is nonbipartite. This single installation uses two escapes,
not the three-ray hypothesis of the longer chain construction. The
zero-speed contradiction uses stationarity on the line, compression
of suffixes and disjoint switches of bounded support, with local
finiteness at each step. Hence on every line A its distances satisfy

    dist(A_i,A_j) = v_A |i−j| + o(r)     uniformly on |i|,|j|≤r,

with v_A>0. Visibility of exceptional sets on all lines follows by
the line-site transport, as does stationarity along any invariantly
distinguished line when rooted on it.

The last, finite-multiplicity part of the original proof used
integrable nearest-cell radii. We replace it as follows.

## If two lines can be distinguished

Suppose on an invariant event of positive probability we have
distinguished two different lines A and B, allowing further invariant
random labels. Choose arbitrary origins for the following argument.
The contacts of minimum distance between the two lines have positive
frequency on both of them. Indeed each of these distinguished lines
has positive root probability, and stationarity on it gives positive
frequency for any occurring bounded-distance condition by countable
exhaustion. Hence every A_i is within o(|i|) of a B site in both
tails by moving along A to a contact. As in the
[alignment calculation](line_speed.md#finite-multiplicity-is-impossible),
the B indices of such approximations have absolute value
(v_A/v_B)|i|+o(|i|), by the speed estimates and triangle inequalities.
Their sign is eventually constant on either tail, since consecutive
approximations are o(|i|) apart in graph distance. It is opposite
on opposite tails, by comparing i and −i. Orient B accordingly.
In particular paths of any fixed bounded length between the lines
join corresponding tails outside finite central parts. The choice
of alignment is invariant under changing the two origins.

We claim there is a **finite** substitution on the two aligned
lines with two through totals differing by one or two, with no
prescribed matching of the left to the right sockets. The two
passages of any one option must be disjoint and simple.

First place a single patch with a one- or two-unit change on A,
as above, ignoring B. Choose a contact path on each side between
the two lines, missing both internally, well outside the patch
in both coordinates. They exist by positive frequency of contacts
of minimum distance, and can be chosen disjoint from the patch
and each other by local finiteness. These allow an incoming B
tail to reach A before the change and allow a return to B on the
right if desired.

Because the graph has one end there is a further path, outside
these fixed supports and arbitrarily large central intervals of
both lines, from a negative tail to a positive tail. Take two
consecutive visits to the two-line union, the first negative
and the second positive, and keep just that intervening path.
It meets the union only at these endpoints, which can be on
either line. Use it as one through passage. On the remaining
left line follow the tail toward the change, using the left
contact if starting on B. Traverse the change on A and exit on
the remaining right line, using the right contact if needed.
The last outside path is disjoint from both options. Choose the
four sockets far enough out to include all the contacts the
supports have with both lines. The two complementary passages
use only the indicated tails and the fixed central pieces. Thus
all four tails stay untouched outside the sockets. This is a
physical two-path substitution. Its size need not be bounded
uniformly in the graph.

Enlarge the finite witness on both sides by joining pairs of
sites across A and B by further short contacts, keeping the line
sections to those contacts. Include both complete original line
intervals and all replacement paths. This gives a connected finite
support with the four outer sites as sockets. Besides through
options, the support now gives paths for closing on each end,
separately. All contacts with A and B are in its two intervals.

## Ordered repetitions

On a positive probability event one such witness has connected
support of bounded order H, by countability. Keep all candidates
within that bound, choosing one per left A socket by independent
labels. Then retain disjoint supports by priority minima within
distance 2H of those sockets. All choices are among finite sets,
and nonemptiness has positive probability. The A intervals are
ordered disjointly, as are the B intervals, possibly in a different
order. Their starts are connected across each support within H.
By the alignment the B indices go to the correct infinity at
either end of the ordered A list. Neither list has an extremal
member, by mass transport. Retain strict records of the B starts
from left to right in A order. A nonempty initial section has a
largest B start, attained at some record. Records are bi-infinite
and cofinal, and both line intervals now occur in the same order.

Root at the first A site of a record. The sequence of records
is stationary under its successor shift, and the mean distances
between successive starts on each line are finite by sending one
unit from each line site in a half-open gap to its record anchor.
This does not count any interior vertices of the changes. Thus
intervening connector lengths have finite mean. The shorter pair
is a baseline, and a spanning tree of its connected support can
include the two disjoint paths. The left and right cap lengths
in that tree sum to the baseline modulo two.

Apply [the stationary phase calculation](three_tracks_unit.md#repetition-and-a-fixed-edge).
For clarity, assign a uniform initial bit and propagate by adding
the baseline and next connector total modulo two. At two records
with the same bit plus left-cap parity, close by the first right
cap and the last left cap. The resulting baseline cycle is even.
For the interior records every change is independently available,
including a permutation of the two through paths. The two end
caps make a single physical cycle for every choice. On an ergodic
component some phase and some fixed step size (one or two) have
positive frequency. Keeping that phase at the ends gives even
baselines growing as μj+o(j), μ positive and finite, along end
indices j with successive gaps o(j). All even changes from zero
to a positive constant times j are possible using the interior
step occurrences. The intervals overlap eventually and include
a dyadic, a contradiction.

## Ruling out infinite multiplicity

On the event of infinitely many lines, no invariant finite
nonempty subfamily exists. Otherwise distinguish a line A in it
uniformly. For any other line B some positive fraction of B sites
are within finite fixed distance R of A and have balls of
radius 2R of order at most J, by frequency on B (use all
integer R,J and visibility). For fixed R,J and fraction ρ>0 there
can be only finitely many such B. Given any finite list, take the
indices −n to n on each, with arbitrary fixed origins. For all
large n the close sites number at least ρn per line. Their A
partners have indices of size at most 3n/v_A by the triangle
inequality and positive speed on A. Each such index sees at most
J of the counted sites, since they are within 2R of any one of
them. Counting
bounds the list size independently of the chosen list. Thus for
some R,J and rational ρ one can distinguish a second line uniformly
from a finite nonempty set on an event of positive probability.
This is already excluded. When the original number of lines is
finite and at least two, distinguish the pair directly.

Finally the [infinite-family proof](diffuse_unbounded.md) applies on
the infinite event. Its needed subfamily assertion is exactly the
one just proved. All the switch and corridor frequency and thinning
steps use only line roots. The polynomial contact bound is metric.
For the passage to a finite graph, partition retained lines into
blocks of fixed size K as there. A lost endpoint due to a broken
block or corridor is within K plus the fixed corridor length of
a cut endpoint. Hence its probability is arbitrarily small by the
cut hypothesis. Average surviving endpoints and first sites of
unbroken blocks on **line sites** within each finite uncut component.
The ratio argument is unchanged, since both quantities vanish
elsewhere. The resulting finite balanced-subdivision and physical
turn argument gives a dyadic, ruling out this last event.

These are written arguments with the linked dependencies. Only the
line-count conclusion, not exclusion of every one-ended graph,
is asserted here.
