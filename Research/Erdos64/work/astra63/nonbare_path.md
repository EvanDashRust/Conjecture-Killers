# A bound for a path made of nonbare links at an apex

Use the [decorated slot assumptions](armed_slots.md).
In particular there are no dyadic cycles, even at the
common apex \(z\), and the stated finite one-defect
comparisons apply. A slot contains a path between
its two poles and becomes 2-connected on adding the
pole edge unless it is just that edge. Paths and
cycles are simple. A power includes one and two.

**Theorem.** For every \(K\), there is a finite bound on
the number of **nonbare** slots each having an internal
bivalent and of decorated order at
most \(K\) that can occur consecutively along a simple
path. More precisely the path in the graph before
decoration concatenates passages through slots with
disjoint interiors. Consecutive slots share just their
common pole. All other pairs are disjoint. The internal
decorations are private apart from \(z\), with no
decoration at the poles needed. There is no assumption
of equal lengths, congruence, or excess degree at the
joints. The bound depends only on \(K\).

The nonbare restriction is essential in this form.
This result controls long paths in a skeleton where
every edge must expand, even if the linkage choices
at a vertex of the skeleton are unrestricted.

**Decorations with just one apex incidence.** Here and in
[the large-piece application](large_congruent.md) one may
also allow a nontrivial decoration with just one incidence
to the apex, still providing the stated private power arm
at its base. The pole and excess proofs invoked here need
only one incidence per decorated bivalent. In the proof
of exactness at modulus at least eight a spare arm from
a parallel alternative is used only after equality of
its length with the other alternative is known. These
lengths are then at least three. Each alternative has
at least two internal bivalents by descent, so contributes
at least two incidences. The exceptional spare-arm rule
of [the slot proof](armed_slots.md#boundary-degrees-and-spare-arms)
for a two-edge link with a single incidence need never be
used. The same check applies in [the exact-slot proof](adaptive_slots.md).

## An elementary spacing bound including cost two

A simple path cannot have arbitrarily many sites
at successive distances two with private arms of
bounded power costs to \(z\). The arms meet the
path only at their bases and are disjoint off \(z\).
Indeed number the sites consecutively from zero,
with costs \(a_i\). Then
\[
                      2(j-i)+a_i+a_j
\]
is never a power for \(j>i\). This positional
constraint alone gives the bound by induction on
a power \(C\) bounding the costs.

For \(C=1\) consecutive sites already fail.
For \(C\ge2\), positions with cost one have no
distance \(D-1\) in **indices** for any power
\(D\ge2\). At every other position put
\(c_i=a_i/2\), a power in \([1,C/2]\). Among
these positions \(j-i+c_i+c_j\) is never a power.
The [two-image bound](power_columns.md#counting-with-both-ends-of-a-distance-interval)
with threshold \(C\) implies that in \(2m\)
positions the number of these even-cost sites
is at most \(m+C-1\).

Group into \(m\) consecutive pairs. No pair has two
ones, and at most \(C-1\) pairs have no one. In a
run of the remaining pairs the ones must all be
in the same position, since a switch gives index
distance one or three. The even-cost sites of that
run are consequently at successive index distances
two. The halved costs satisfy the original positional
constraint on this shorter list, giving a bound
by induction. Drop a final position for odd size.
This also covers two-edge passages whose midpoints
have power cost two.

## Exact passages

Suppose first that all slots are exact, meaning
that every through path in an individual slot has
the same length. An exact nonbare slot has length
at least two. Every edge lies on a through path,
so length two requires a single two-edge path by
square exclusion. The middle has a private power
arm. The preceding spacing bound controls runs
of such slots.

In each longer slot choose the route with internal
arms given by the [exact excess bound](armed_slots.md#induction-through-series-and-parallel-nodes).
It applies with any sufficiently large power bound
on costs since the slot is finite and exact. The
excess, twice the number of arms minus the path
length, is at least one. Use zero excess at
length two. These excesses add on concatenation
as we made no use of arms at the joints. The
[path placement bound](armed_slots.md#two-placement-bounds)
with a fixed power upper bound on \(K\) bounds the
total excess by a constant. Thus the number of
longer slots is bounded, proving the exact case.

## What a varying slot must offer

In a slot with an internal bivalent and at least two
different route lengths, take a positive difference \(h\)
of smallest 2-adic valuation among all differences,
and let \(q\) be the largest power dividing \(h\).
Then on some route there is a private off-route power arm
of cost \(c\) with \(q\mid 2c\). Here the arm stays
in the decorated slot, can start at a pole, and
meets the route only at its start. In particular
it cannot use the other pole from a pole start.

For \(q\le2\) any of the given private arms at a
bivalent works, by taking a route through the site.
Otherwise suppose all off-route power arms are of
cost at most \(q/4\). All routes agree modulo \(q\).
For \(q=4\) the bivalents must be directly adjacent
to the apex, so no two have a path of length two
or six. The [clean strand theorem](clean_strands.md)
makes the slot a single path, impossible. For \(q\ge16\)
apply [the slot theorem](armed_slots.md) with \(L=q/4\).
Every spare arm used there is off a route in the
whole slot, by using the other alternative and
extending the route through its ancestors. Hence the
slot is exact, again impossible.

For \(q=8\) the same slot argument applies with \(L=2\).
Here are the numerical checks. With at most two internal
bivalents the deepest nonseries node is impossible since
its links have length at most three, whereas a rigid node
needs one divisible by four and a parallel pair must be
equal, duplicating an edge, giving a square or using
four bivalents. Thus the pole and spare-arm arguments
apply. The path excess bound is five, the cycle bound
applies from eight and is strict at two modulo four.
In a parallel pair the proof forces equal lengths below
four, and series composition gives positive excess at
length three or more. An internal band link of length
divisible by four has excess at least two. The
[rigid exclusion](armed_slots.md#no-rigid-node) uses
just these inequalities. No numerical order estimate
is needed here.

## Recurrence of a varying choice

If the asserted bound fails, take longer and longer
lists of slots. By the exact case a positive fraction
are varying. On passing to a subsequence a common
pair \(h,c\) as above occurs at positive density.
Indeed there are only finitely many possibilities in
bounded order. Use the odd occurrences for the
indicated arm on its route and the even occurrences
for their two passages differing by \(h\), initially
choosing the shorter one. These are independently
usable on the concatenation. Keep all other passages
fixed. Take a most frequent residue modulo \(h\) of
the physical positions of the chosen arm bases.
There are linearly many retained positions, all
distinct even if some arms start at poles, because
a full varying passage intervenes between consecutive
ones.

Subtract the first retained position to get
\(0=F_0<F_1<\cdots<F_{r-1}\) of positive density
in their span, since it is at most \(K\) times
the list length. Between positions \(i<j\) there
are at least \(j-i\) independently adjustable
passages. The two arms and the intervening segment
give simple cycles of every length
\[
                F_j-F_i+2c+hu,\qquad 0\le u\le j-i .
\]
All sufficiently large powers congruent to \(2c\)
modulo \(h\) are eligible for the
[integer selection lemma](discrete_scales.md#integer-selection-lemma).
There are infinitely many, since \(2c\) is a power
divisible by the two-part of \(h\), and the powers
are periodic modulo its odd part. This contradicts
dyadic exclusion and proves the theorem.

The bivalent condition can be dropped whenever each
individual slot has all route lengths in one residue
class modulo some integer greater than two. A slot
with no internal bivalent then has no nonbridge block,
since a nonbridge block on its chain has a step of
one or two between its ports by the
[two-spare lemma](fixed_two_spare_step.md). All blocks
are on that chain by 2-connectivity of the completion.
The only remaining possibility without an internal
bivalent is a single edge, excluded by hypothesis.
