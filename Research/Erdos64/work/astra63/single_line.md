# A spanning system of lines in two ends

Let a connected, infinite, locally finite simple graph \(B\)
have a unimodular law of finite mean degree. Suppose \(B\)
is 2-connected, has exactly two ends and minimum degree
at least three, and has no simple cycle of length \(2^k\)
for \(k\ge2\). Let there be a jointly unimodular decoration
by pairwise vertex-disjoint double rays, called lines,
covering all its vertices.

**Claim.** Almost surely there is exactly one line, and
its two tails go to opposite ends.

The proof needs no comparison against any finite obstruction.
In particular the step used in a finite two-pole piece is
the [square-free fixed-pair step](fixed_two_spare_step.md).
All lengths are physical edge counts.

## Line directions

Orient the two ends by a uniform random choice, naming
them left and right. Use the
[order of finite connected guards](two_ended_marks.md#ends-and-guards)
separating the ends. One may select an invariant bi-infinite
sequence of disjoint such guards, using auxiliary iid labels.
Here are details. Use the smallest order \(h\) of any guard,
a finite invariant parameter. Among all sites in some
guard of this order keep the local priority minima within
distance \(3h\), comparing with other such sites. Each
selected site chooses one witnessing guard by further
labels. All choices are finite at the selected site and
the guards are disjoint. Conditional on any realization
before labeling, there is positive probability of some
selection, by considering any candidate in its finite
ball. It suffices to argue on the event of some selection,
since each violating realization would have positive
conditional probability of this event.

A first or last selected guard would give an invariant
nonempty finite set, impossible by sending one unit per
vertex uniformly to that set. Between any two disjoint
guards there are only finitely many disjoint guards.
Hence the sequence goes arbitrarily far to either side,
beyond every fixed finite set. For example a connected
hull of that set and one selected guard meets only
finitely many selected guards, so later ones are to its
right and earlier ones to its left.

A line with both tails going to the right meets guards
arbitrarily far to the right, but has a first guard it
meets. Indeed both tails eventually remain on the right
of a fixed guard, and the intervening finite section is
to the right of some earlier guard. Send one unit from
every site of such a line uniformly to its intersections
with that first guard. This gives infinite receipts at
some sites and outflow at most one per site, impossible
by mass transport and visibility. Reverse the directions
for a line with both tails going left. Thus all lines
are longitudinal. In particular there are only finitely
many, since each meets any fixed guard.

## Three tracks and the case without finite traps

Call a nonempty finite component of \(B-\{u,v\}\) a
trap with poles \(u,v\). Restore all its incident edges
including those to the poles, omitting any direct
pole edge. The resulting piece becomes 2-connected
on adding the pole edge. Both poles see the component
by 2-connectivity, and after one deletion each surviving
interior site reaches a surviving pole by stopping a path
in \(B\) at its first pole.

More generally any nonbare finite two-pole expansion in
[the three-track proof](three_tracks_unit.md#a-deterministic-reduction-to-three-connectivity)
has two passage lengths differing by **one or two**.
Indeed its interior degrees are at least three, and its
completion at the poles is 2-connected. Its blocks form
a chain between the poles since no off-chain branch
could survive the completion test. Unless it is a bare
edge, it has a nonbridge block, as a chain of bridges
alone would have bivalent interior sites. In a nonbridge
block designate the two chain ports, possibly poles.
Every other vertex has degree at least three in that
block, and squares are absent. Apply the
[fixed-pair theorem](fixed_two_spare_step.md) there and
fix passages through all other blocks. This applies
also to the restored trap above.

If three disjoint longitudinal double rays exist, even
outside our decoration, the [three-track argument](three_tracks_unit.md)
now gives a contradiction. To check the slight change
in its local hypothesis, in the physical strip construction
a through option using a nonbare link supplies two totals
differing by one or two, so the gcd of the differences
is one or two. If no option uses such a link, the torso
totals are already physical. This is the only use of
a unit step there. The strip repetition and parity
argument needs just the stated gcd and gives all
sufficiently large even cycle lengths.

There remain at most two longitudinal lines. If there
is no trap at all, the two-ended unmarked case of
[the one-hub argument](one_hub.md#unmarked-components)
applies directly. For clarity, this is the portion after
the unimodular two-ended graph has already been obtained.
No limit construction or finite host property is needed
there. In the absence of three longitudinal tracks one
has an end-separating pair by Menger and the diagonal
net-flow argument. The stationary pairs and finite mean
bands use only unimodularity and local finiteness, and
there are no nonbare off-path two-pole expansions since
there are no traps. A nontrivial elementary cell supplies
through differences of gcd one or two by the two-mark
and incident-mark arguments there, while elementary moves
alone force a square. The [physical closures](../shore_push/VertexSeparatorLimit.md#closing-real-cycles)
give the required contradiction in the first case.
This use is independent of any comparison hypothesis.

## Two spanning lines with a finite trap

Suppose now there are exactly two lines and a trap with
positive probability. Condition on this invariant event.
Label the lines \(A,B'\) in uniformly random order,
orienting both toward the right end.

A trap is traversed by exactly one line. Any line
meeting its interior must leave it through both poles,
using each only once, since both tails are infinite.
Thus its entire intersection with the trap and poles
is one passage. The other line cannot enter at all.
By spanning, every interior site is on this passage.
In particular **no interior site has an edge to the
other line**. The two options obtained above from the
restored trap can be used with the original tails,
independently of everything on the other line.

With positive probability some such passage is on \(A\)
and has at most \(K\) vertices for some fixed \(K\).
Condition on that invariant event. From these passages
select a nonempty disjoint family equivariantly, allowing
further iid labels and conditioning on nonemptiness as
with the guards. For example choose at most one passage
per starting site along \(A\), then keep minima among
starts within \(2K\) along \(A\). There are only finitely
many choices at a start by local finiteness and the
bound \(K\). Fix a pair of options differing by one
or two for each selected passage. Their supports are
within the original disjoint intervals by spanning.
In particular all replacements can be used simultaneously.

### Ordered contacts

Use the [record argument](../shore_push/InvariantLinePackingAlternative.md)
in this spanning case. A contact is a physical edge
from \(A\) to \(B'\), and there is at least one by
connectivity. Contacts are unbounded in both directions
on either line. An extreme endpoint would receive
infinite mass by sending one unit from every site of
its own line. At each incident site on \(A\) keep just
one contact, say the one with greatest endpoint along
\(B'\). As contacts go to the right along \(A\), their
other endpoints tend to the right along \(B'\), and
likewise on the left. Indeed a fixed finite guard between
the ends has only finitely many incident edges and
separates the corresponding opposite tails.

Keep records in \(A\) order, meaning contacts whose
\(B'\) endpoint is strictly farther right than all
earlier endpoints. Every nonempty initial portion ending
at a given contact has a maximum \(B'\) position,
attained at a first contact by the left-tail property.
Hence records are bi-infinite, cofinal both ways on
both lines, and ordered strictly the same on them.
No record endpoint is internal to a selected trap.

Root now at the \(A\) endpoint of a record. This event
has positive probability by visibility. Under the
conditional law the record sequence is stationary when
shifting the root to the next record, by transporting
a bounded test along this bijection on record sites.
The combined gap length on the two lines has finite
mean. Indeed every site of either line sends one unit
to the \(A\) endpoint of the record beginning its
half-open gap. The received mass is the sum of the
two edge distances to the next record. The unconditional
mean receipt is one by spanning, so the conditional
mean is finite.

### Physical closure

Every selected passage belongs wholly to one record
gap, allowing either or both poles at the ends of the
gap. Use the shorter option at each such passage.
For consecutive records \(i,i+1\) let \(b_i\) be
the resulting sum of the two gap lengths and \(s_i\)
the number of selected passages there. These are
stationary with finite means, since each option has
order at most \(K\) and the unmodified gap means are
finite. Also \(b_i\ge2\). We have positive probability
of \(s_0>0\) under the record-root law, since some
record begins a gap containing a selected passage and
this is a covariant nonempty set of record sites.

Assign a uniform independent initial bit \(p_0\) and
extend it by \(p_{i+1}=p_i+b_i\bmod 2\) in both
directions. The process remains stationary, since
conditional on the whole original sequence the new
initial bit after a shift is again uniform. By the
ergodic theorem, on an event of positive probability,
\[
       \sum_{i=0}^{j-1} b_i=\mu j+o(j),\qquad
       \sum_{i=0}^{j-1} s_i=\sigma j+o(j),
       \qquad 2\le\mu<\infty,\quad \sigma>0 .
\]
Here the limiting frequencies and means can depend on
the realization. Positive mean of the nonnegative
\(s_0\) gives the positive-probability assertion.
On this event some bit has positive frequency. Fix a
record \(a\ge0\) with that bit and take the increasing
sequence of later records \(j\) with the same bit.
Consecutive such \(j\)'s have gaps \(o(j)\).

Use the two record edges at \(a,j\) to close both
line sections between them. This gives a simple cycle,
also after all chosen replacements. Its baseline
\[
                        2+\sum_{i=a}^{j-1} b_i
\]
is even and equals \(\mu j+o(j)\). There are at least
\(\sigma j/2\) independent increments of one or two
for all large \(j\). Pair the increments of one and
use the twos singly, giving all even increases through
at least \(\sigma j/2-2\). The intervals for consecutive
selected records eventually overlap in even lengths,
since the baseline increases by \(o(j)\). This yields
every sufficiently large even length through the record
edge at \(a\), contradicting dyadic exclusion.

Thus two lines are impossible too. Spanning supplies
at least one, proving the claim.
