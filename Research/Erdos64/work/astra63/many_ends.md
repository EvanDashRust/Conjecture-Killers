# The marked block cannot have infinitely many ends

Assume the hypotheses on the marked unimodular graph
and comparisons of [the two-ended theorem](two_ended_marks.md).
In particular after attaching one common apex at all
marks the graph is dyadic-free and has physical degrees
at least three away from the apex. Almost surely a
component with marks cannot have a unique infinite
block \(B\) with at least three ends.

In combination with [the other block cases](unique_block.md)
and the two-ended theorem, a marked component under
those local comparison hypotheses has a unique
**one-ended** infinite block and finite parts attached
to it. This still allows very large one-ended graphs.

## Ends and available paths

Assume positive probability of the event to be excluded.
As in [the two-ended case](two_ended_marks.md#ends-and-guards),
condition on this event and on rooting in \(B\).
We get a unimodular locally finite 2-connected graph
of finite expected degree with the finite groups at
its vertices. A private arm goes from a vertex to
the apex in its own finite group. Every group carrying
a mark supplies such an arm of power-of-two length,
including one or two, and every bivalent in \(B\)
has one.

Almost surely \(B\) has no isolated end. To see this,
choose a radius \(r\) for which some closed \(r\)-ball
separates at least three infinite components. Such
a radius exists since there are at least three ends.
For each fixed \(r\), consider the invariant set
of all such centers. Any infinite component behind
a finite deletion must contain a center whenever the
set is nonempty, by the [nearest-site transport](infinite_turn.md#the-boundary-hypothesis-under-mass-transport).
The same holds after enlarging the deletion by its
radius-\(2r+1\) neighborhood. In particular in a
one-ended side behind a finite connected separator
there would be such a ball entirely inside that side.
All other sides stay connected together through the
separator. Hence at least two of the infinite components
after ball deletion lie in the one-ended side. This
contradicts its definition. An isolated end would
provide such a side, taking a connected hull of a
finite isolating set.

For **any** two distinct ends \(\alpha,\beta\) of
\(B\), every edge occurs on a double ray between them.
Take a finite connected set containing the edge and
separating the ends. In the two corresponding sides of
the complement, take two finite connected guards, each
containing all sites of that side adjacent to the set.
Link the edge ends disjointly to these guards in some
matching. After one deletion outside the guards this
is possible in the sense that at least one start still
reaches a guard, by 2-connectivity. Even if a whole
guard is deleted, the other one is reachable through
the connected set. Thus after contracting each guard
to a separate target there is no one-vertex separator
between the two pairs including terminal deletions.
Finite Menger suffices by retaining one path and paths
avoiding its individual vertices. The two links cannot
use the given edge. Stop at first contact and continue
inside each guard to a tail to its own end. These
continuations avoid the links, which cannot have
entered the side beyond that guard.

A **change** on a double ray between distinct ends
is a positive absolute length difference between
two finite sections interchangeable with the same
two exterior tails. Say a power \(c\) is available
for that end pair if some double ray between them
admits an arm to the apex of that length, meeting
the ray only at its base, using \(B\) and its finite
groups. Call a power universal if available for
every such pair. In particular a power realized in
a private group is universal by the edge property.

## A repeatable finite patch

We claim that almost surely, for each end pair, every
change \(h\) and every available power \(c\) for it
satisfy
\[
                            4c\mid h.                      \tag{1}
\]
They may be witnessed on different double rays.
We need only countably many tests, even for uncountably
many pairs of ends.

If there is a violation, take a finite connected set
\(K\) in \(B\) separating the specified two ends and
at least one other end into three sides. Include in it
the two interchangeable finite sections, the arm base
and all the arm vertices belonging to \(B\). The common
tails of the first witness and the tails of the arm
witness may meet \(K\) several times. In the side
toward \(\alpha\), choose a further finite connected
guard \(S\) so far out that both double rays meet it
only on their tails toward \(\alpha\), past the last
visits of those tails to \(K\). To be precise, first
enlarge a finite connected hull of \(K\) to include
the finite prefixes up to and including the last visits
and all portions of the opposite tails in this side.
Inside the component toward \(\alpha\) left by this
hull connect all its neighbors of the hull by a finite
connected set. This gives \(S\). Use the reflected
construction for \(T\) toward \(\beta\).

Trim the double rays at their first visits to \(S,T\)
from the witnesses. Form a connected finite patch \(P\)
from \(K\), both guards and the trimmed sections. The
two permutations of the change have the same tips on
the guards. The arm misses its own trimmed section
except at the base and misses both guards. All of its
vertices in \(B\) are in \(P\). The infinite side
toward \(\alpha\) beyond \(S\) attaches to \(P\)
only in \(S\), since all other included vertices on
this side of \(K\) are reached before the first hits
of the guard. The same holds at \(T\), and a third
infinite component remains since \(K\subseteq P\).

Nominate these two infinite sides of \(P\). For any
entry and exit from their respective directions the
patch admits the change and arm options, by paths inside
the individual guards to the two prescribed tips of
the selected option. For the change use the same guard
paths in both variants. All these are simple paths.
Only one option needs to be used in any one patch.

Thus a violation entails an occurrence of a finite
patch with the stated properties for some integers
\(h,c\) and some finite order bound \(M\). These
events are measurable, testing infinite sides by
arbitrarily long simple paths and connectivity by
finite paths. If such an event has positive probability
fix the parameters and condition on occurrence somewhere.
Choose one candidate patch per possible center, with
its nominations and paths, breaking ties by independent
continuous labels. There are finitely many connected
sets of order at most \(M\) through a site. Retain
centers with smallest independent priority within
distance \(2M\). This gives disjoint patches with
positive root probability by visibility and local
finiteness. We may condition further on the invariant
event that these retained patches exist.

Use the [stationary traversal of the contracted graph](many_guard_walk.md).
An occurrence of a retained patch visited between its
two nominated sides has positive probability, in either
direction combined. The mean number of physical vertices
traversed per step is finite, counting the cost of
restoring patches by the uniform bound \(M\). Thus by
the pointwise ergodic theorem there are arbitrarily
long lists of \(2k\) such visits in order using \(O(k)\)
physical vertices. Indeed some walks have positive
limiting frequency and finite limiting average cost.
The walk expands to a simple double ray in the quotient.
Allow all intermediate patch visits their arbitrary
simple internal passages, using the actual joining
edges. This makes the nominated visits independent,
since no patch is used twice.

Alternate arm and change options, using the shorter
changes for the reference path. Keep at least \(k/h\)
arm bases having the same path coordinate modulo \(h\),
then translate the coordinates to start at zero.
Between the \(i\)-th and \(j\)-th retained bases with
coordinates \(F_i,F_j\), all lengths
\[
               F_j-F_i+2c+hu,\qquad 0\le u\le j-i
\]
occur as simple cycles, closing through the two
arms at the apex. This is the situation of
[the two-ended count](two_ended_marks.md#stationary-repetition-of-witnesses).
The span is linear in the number retained.
Since \(4c\nmid h\), the largest power of two dividing
\(h\) divides \(2c\). Consequently arbitrarily large
powers of two agree with \(2c\) modulo \(h\), with
bounded ratios between successive ones. The
[integer selection lemma](discrete_scales.md#integer-selection-lemma)
gives a dyadic cycle, impossible. This proves (1)
by excluding every finite patch of the indicated kind.

## Passing to an infinite reduced graph

If any change exists, let \(L\) be the largest universal
power. It exists by (1) applied to this change and by
the mark hypothesis. Set \(g=4L\). Every change between
any two different ends is divisible by \(g\). If no
change exists, use \(g=0\), reading congruence modulo
zero as equality of integers.

Suppress bivalents in \(B\) and combine parallel links
of equal lengths, retaining their finite expansions, as
in [the two-ended proof](two_ended_marks.md#reduction-to-bounded-exact-links).
For every fixed pair of different ends, each link can
be traversed on a double ray between them by using
one of its original edges. The finite expansion has
no other exits and the two tails are infinite, so the
ray must traverse it between the poles. In particular
parallel links agree modulo \(g\). Every power-cost
arm off a through route contained in the expansion and
its interior groups is **universal**, since the chosen
route may be substituted in each such double ray.

When \(g>0\), all the costs required by the
[link calculation](variable_core.md#charging-the-expanded-links-when-qge8)
are thus at most \(g/4\), including spare arms in unused
alternatives. Exactly as in the two-ended proof, unequal
parallel links are impossible. For \(g=4\) the nonunit
links have length two or three and form a matching.
For \(g\ge8\) each link of even length at least four
contributes excess at least two to any cycle on which
it is used, by selecting the through route and internal
arms there. These facts use only the finite comparisons
and the established arm bound.

Use a fair order of reductions. Each physical edge
eventually lies in a stable finite expansion. Here is
a proof also for \(g=0\). Otherwise its successive
expansions form an infinite strictly increasing chain
along a subsequence. In their union, at most one vertex
can be incident with an edge of \(B\) outside the
union. Any such vertex must remain a pole forever
after it is included. If two remain poles forever,
infinitely many strict increases must be by parallel
merging, contrary to local finiteness at those poles.
By 2-connectivity the union therefore contains every
vertex of \(B\), and then every edge by simplicity.
But \(B\) has three disjoint rays, by choosing one
in each of three infinite sides beyond a finite
separator. A sufficiently late member contains the
three initial vertices. Each ray must meet one of
its two poles to leave it, impossible.

As in [local stabilization](infinite_turn.md#the-reduction-stabilizes-locally),
we have an infinite simple locally finite 2-connected
graph \(H\) of minimum degree at least three, with
fixed positive integer weights on its edges. Projection
and lift preserve the ends, as in the two-ended proof.
Every finite change on a double ray joining distinct
ends is zero modulo \(g\) in these weights.

No finite nonempty component is separated off in
\(H\) by two vertices. Indeed the [smallest finite
part argument](two_ended_marks.md#no-finite-part-behind-two-vertices)
uses just extension of one passage through it to a
double ray, and the congruences for finite changes.
For \(g=0\) the same cap proof yields a positive
internal link weight \(w\) with \(2w=0\) over the
integers, already impossible. This part needs no
bounded cuts toward the ends.

## A finite cycle with three escapes

Choose a finite cycle \(C\) of \(H\) minimizing the
size of the complement of the **union** of all
infinite components of \(H-V(C)\). This number is
finite by local finiteness. There are at least three
sites of \(C\) adjacent to this union. Otherwise
deletion of at most two sites traps the remaining
cycle vertices in a finite part. Thus any chord or
path between two cycle sites through a finite
complementary component can bypass an open arc
containing a third site adjacent to the infinite
union. This retains the entire union and enlarges it.
So \(C\) is induced and every complementary component
is infinite, each finite component having needed at
least two contacts. Every cycle site has an exit to
infinity by the minimum degree.

As in [the disjoint-ray test](remote_switch.md#a-cycle-giving-a-switch),
classify sites of \(C\) by whether two can send
disjoint rays immediately off \(C\). The independence
matroid is loopless and has rank at least three. Indeed
after deleting any two sites the surviving cycle sites
are in infinite components of the remaining graph,
so take one such ray and trim it at its last visit
to \(C\). Thus there are at least three parallel
classes and any two sites from different classes
have disjoint exits.

Moreover the exits can go to **different ends**.
If the two rays go to the same end, they lie off
the cycle in one component containing another end,
since there are no isolated ends. Take a ray toward
that other end and a finite connection within the
component to the two given rays. Trim the new ray
sufficiently far out to miss both given rays, possible
because their ends differ from its end. From its tail
link back to the union of the original rays, stopping
at first hit and trimming to the last visit to the
new tail. Use this connection to replace the struck
ray's suffix. The other ray stays disjoint.

Consequently for each independently escapable pair
\(i,j\), the two arcs give
\[
                        2d_C(i,j)\equiv w(C)\pmod g,
\]
where \(d_C\) measures either arc in link weights.
For any edge \(ij\) of the cycle take a third site
in a parallel class different from both endpoint
classes. Subtract the congruences from that site
to \(i,j\) in one cyclic direction. Thus
\(2w(ij)\equiv0\bmod g\) for **every** edge of \(C\).
For \(g=0\) this is impossible. For \(g=4\) the
whole cycle would be a matching of stretched edges.
For \(g\ge8\) each weight is at least \(g/2\) and
even. The expanded physical cycle has length at least
\(g\) and positive total excess, again impossible by
[arm placement](variable_core.md#charging-the-expanded-links-when-qge8).
This completes the proof.
