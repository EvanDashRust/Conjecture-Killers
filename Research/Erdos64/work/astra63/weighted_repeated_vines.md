# Paying a variable rung on the two tracks by its dense menu

30 December 2026 UTC. Weighted version of
[the correction for repeated targets](ordinary_repeated_vines.md).
The possible extra contact of the resource is relevant: it might
be the very bypass used to approach its own rung.

## 1. Data

Use a simple 3-connected logical skeleton with disjoint marked
edges, actual disjoint tracks P,Q from the ends of one mark to
the ends of the other, oriented in that order, and the
[physical slot model](signed_two_tracks.md). Use either
terminal pairing and all actual linkage totals V. Put
\(f=|V|-1\). The selected tracks do **not** need to
be maximal. All positions and costs on them are measured
by their actual physical lengths.

Take records in different logical resources (a chord or one
off-rail component with its contact edges). Their designated
rungs have different P tips x, Q tips y allowing repetitions,
and weights \(w_i\ge1\) integral. The P-coordinate intervals
and designated menus satisfy the
[dense rail assumptions](dense_weighted_rails.md#1-data)
with a common fixed constant. In particular, a rich menu
below means a menu of at least two prices, with size at
least a fixed positive fraction of its maximum p, where
\(p\ge c w_i\). Each chosen passage has just its two stated
contacts on the rails.

For each selected resource assume there are no more than
three distinct rail contacts. If it has a third contact t,
require at least one of these further menus to be rich:
the passage from t to one of the two designated contacts
or the passage from t to the other. Thus on replacing a
designated station by the other end of its own same-rail
bypass, one may either use a rich rung there or pay the
record by varying that bypass itself. There is no such
requirement on the unselected resources.

We prove, with constants depending only on the richness
and coordinate constants,
\[
                           \sum_i w_i=O(f+\max_i w_i).         \tag{1}
\]
A bound \(O(f)\) holds if there are no exceptional end
cases as specified in §6. All uses of separate resources
below allow fixed track portions between them. Prices on
newly selected routes use their actual passages.

### Payment conventions

A set of local through menus on rectangles ordered and
disjoint on both rails adds inside V up to translation, as
the two continuations can be interchanged in each rectangle.
We allow one-axis returns independently on disjoint intervals,
keeping the other track. Any count of two or more local
totals pays at least half that many in excess cardinality.
Touching endpoints on the same rail can be avoided by
thinning if the intervals have positive length.

For intervals on a consecutive list of records with their
weights, a greedy disjoint selection by decreasing total
weight covers, on tripling the selected weight intervals,
the union of the original list intervals. Use disjoint
unit subdivisions per weight in the same order. We use
this only for a weighted bound, never as the positions of
actual contacts. For a single series of contacts at one
y the [interval count](dense_weighted_rails.md#1-data)
gives
\[
          \big|\bigcup_i(\pm x_i+R_i)\big|
                                  \gtrsim\sum_i w_i,           \tag{2}
\]
with either fixed sign and their designated menus \(R_i\).
This estimates possible passage prices. We do not assume
that many rungs to the same y may be taken together.

## 2. Monotone order and arbitrary inversion anchors

By [weighted inversion blocks](dense_weighted_rails.md#2-weighted-inversion-blocks)
we may delete records of total weight \(O(f)\) to leave
nondecreasing y in increasing x. We next discard every
record strictly inverted by **any** resource. Here we
spell out why the resource carrying a varying menu never
blocks its own payment.

For each resource choose an anchor from its first P tip a
to its last Q tip b where these exist. The records with
\(x>a,y<b\) are a consecutive interval. None uses the
anchor resource itself, because it would have to have
additional contacts on **both** rails. With the anchor
and its P prefix and Q suffix fixed, the free other track
uses the whole selected interval by the dense two-rail
theorem, from first Q to last P. Even one record gives
at least two actual totals. Select disjoint list intervals
greedily by weight. As in [the unweighted charge](repeated_vines.md#2-removing-the-inverted-records)
the corresponding rectangles occur in order on the two
rails. Indeed for two such intervals the earlier one's
last x is no later than the later a, and the earlier b
no later than the later one's first y. Each rectangle
has positive extent on both rails. Taking alternate ones
gives strict separation, also ensuring that an anchor
resource cannot be a rung resource in another tested
rectangle, by its extreme contacts. Their weights sum
to \(O(f)\). Reflect both axes for the remaining orientation.
For every remaining record no resource has a P and Q
contact strictly inverting it.

## 3. Groups under a single bypass

A group consists of the records at one Q site. Use extreme
contacts of a resource on either rail to define a bypass
there, on the open interval between the two distinct contacts.
We can afford both of the following deletions, at total
weight \(O(f)\).

* On Q remove the records strictly covered by any one bypass
  whose open interval contains at least two records.
* On P remove the records strictly covered by any one bypass
  whose open interval contains at least two different groups.

For the first rule the bypass allows detours of the other
track through the exposed Q portion; for the second rule
interchange the rails. When two different groups are covered
we can fix one record in the first and vary over the second,
or the other way around. The variable part is a translate
of prices \(x_i+R_i\) or \(-x_i+R_i\), by fixing its group
and hence y. Equation (2) pays the whole varied group.
Use disjoint adjacent pairs of groups and both alternations
of the pairing, so all groups are paid. When just one group
of at least two records occurs in the first rule, keep its
first record as guard for a detour on P through the common
free y. Vary over every later x, and in a separate test
vary the first against one other fixed record. Again (2)
applies. A tested group with just one moving record still
has at least two choices.

Take disjoint covered intervals in list order greedily by
weight. In the Q test the list intervals consist of whole groups.
The actual bypass intervals of two consecutive selections
may extend as far as the intervening gap from either side.
In the P test the Q ranges of the records are ordered with
positive span, since every selection there uses at least
two groups. On the bypass axis each bypass lies between
the preceding and following **outside records**, allowing
boundary equality. Thus keeping every third selected interval
suffices for disjointness on both axes and strict separation.
Each tested bypass has a different resource. Its own record
if present has its contact at a bypass end, not inside, by
the three-contact assumption. It cannot be tested on the
separated ranges either. This proves both deletion charges.

## 4. A chain of bypasses

For P use the components \(J=(a,b)\) of the union of its
open bypass intervals as in
[the vine construction](repeated_vines.md#4-the-spans-on-p).
A site in no open interval forms a singleton instead. Take
an irredundant chain covering an open J, with intervals
\((a_i,b_i)\) and fixed bypass paths \(U_i\) of savings
\(s_i\) against the actual P portions. The endpoints
increase on each side and
\[
                 a_{i+1}<b_i\le a_{i+2}.
\]
Take \(b_0=a\). There are two paths through J, using every
other bypass on each. They have disjoint interiors.
Different bypasses use different resources.

We explain the payment in J for the groups that have not
been removed. No open P bypass contains sites of two
different groups. Retain records in two separate tests:

* the ordinary ones, whose resource is not used on this
  chain of bypasses;
* the records whose resource **is** a chain bypass \(U_i\).
  Their x is one of \(a_i,b_i\), and y their only Q tip.
  If the \(a_i,b_i\) passage itself offers a rich menu,
  pay the record simply by independent P substitutions,
  separating the two index parities. Otherwise both its
  P contacts offer rich menus to y. Keep such a record in
  the second test.

The independent substitutions above also work over all J
since the open intervals are disjoint, closed end
coincidences cost no extra in successive substitutions,
and a resource with P contacts in one open J has all its
P contacts in that closure. A bypass with neither endpoint
in the open J still belongs to just that J.

**Ordinary test.** As in
[the online correction](ordinary_repeated_vines.md#5-a-moving-contact-with-a-freely-chosen-suffix),
for a left approach assign a tip x to j by
\(b_{j-1}\le x<b_j\). Thus the moving track has parity
\(j+1\), with a possible stub from \(a_{j+1}\).
Equality \(x=b_{j-1}\) is on this very track. When there
is a stub, its attachment site and all positions up to
but not including \(b_j\) belong to the **open** bypass
\((a_j,b_j)\), so they cannot carry different groups.
The same is true for the reversed assignment. For an
earlier fixed guard the menu in the correction formula
uses \(D_j=\bigcup_x(x+R_x)\) on the moving group. Thus
(2) and the online correction bound that entire weight
by a constant times local excess, since one moving choice
alone already has two prices. The final index of the
group portion may be paid separately at fixed correction
as in the cited proof. When it is paid this way and the
preceding indices varied separately the two estimates
are not combined physically. This needs no count of the
number of chain endpoints.

**Own-bypass test.** Separate the parities of i. Approach
the variable record on its own parity track at \(a_i\)
from the left, and take its actual rich crossing to y
instead of traversing \(U_i\). The companion does not
use \(U_i\) either. Use \(j=i-1\) in the correction,
so \(b_{i-2}\le a_i<b_{i-1}\); at \(i=1\) start at
a with index zero and empty prefix. The variable portion
is a translate of
\[
                          a_i+R_i'-\sum_{l<i}s_l ,
\]
with \(R_i'\) the menu at this contact. The ordinary
P continuation from \(b_{i-1}\) allows every nonconsecutive
sublist starting at \(i+1\), exactly the input to the
online lemma. At \(i=1\) one may instead pay the initial
record separately, by the guard rule below. The reflected
test uses \(b_i\) from the right.

The interval count is still valid on the shifted coordinates.
When the shift from the original x is at most \(2 w_i\),
the same greedy windows pay for all the original intervals,
since each counted center is within that distance of its
original one. When it is larger, use the subinterval of
length \(w_i\) from the new coordinate toward the old one
inside \([a_i,b_i]\). Such intervals are disjoint in
interiors at a fixed parity. The two types can be tested
separately. Thus (2) holds for the shifted data. A record
of the same parity used instead as an earlier guard enters
the moving track at \(b_i\) from its Q tip, and that
\(U_i\) is not traversed. This gives an approach along
the track to the variable \(a_k\) at each later same-parity
index k. In particular \(b_i\le a_k\), with equality
permitting a zero connecting segment. These track portions
are disjoint across adjacent pairs of groups. Treat the last
index in each varying group separately, as in the ordinary
test, so the companion corrections stop before the next
guard. The companion always has parity opposite to that
of the tested records.

## 5. Groups with a guard

Suppose a collection of whole groups has each group's P
positions in a single open J. In each separate test of
§4, order its nonempty group portions on one moving track.
Use pairs of consecutive portions, the first providing
a fixed guard and the later portion varying. The Q track
takes the detour from the earlier target via the moving
track to the later target. The P track uses the companion
with the indicated correction. These are simultaneous for
disjoint pairs, as in
[the suffix compatibility argument](ordinary_repeated_vines.md#6-compatibility-between-the-corrections).
For own-bypass tests, both poles of an earlier record
are at or before both poles tested later on that parity.
Their order in the list agrees with the original order
of x because the closed parity intervals have disjoint
interiors and original x's were different. Independent
choices of both totals compose in their actual positions.
The two alternations of the pairs charge all but the
first portion of each type on each track. Thus there are
only a bounded number of group portions left per J.

We give the single-portion guard details, including the
cases where a guard or variable contact is itself a
bypass endpoint. Suppose a guard resource has an actual
passage from \(y'<y\) to a site in J and all its P sites
are at or before the first x in the variable y group.
This last condition is automatic by noninversion.
Use its **last** P contact \(x'\). If it equals b it
could not precede the variable internal sites, so \(x'<b\).
The other orientation reflects both axes. If there is
another group in J, one of the two orientations gives
such a guard immediately, taking that group as guard
and fixing an appropriate passage in its resource.
It is a different resource from every variable record.

For an ordinary variable record use the guard construction
of [one surviving group](repeated_vines.md#6-a-single-surviving-group-in-j).
If the guard is not a chain resource, first pay any records
in its own overlap when the guard lies in it or at its
left stub attachment, using one strictly covering bypass.
The Q detour through \(x'\) and x follows P in that freed
gap. Formula (2) applies. Equality \(x'=x\) can likewise
be paid using any strict covering bypass, with variable
menu size at least two. Such a bypass cannot be the
guard resource since \(x'\) was its last P contact.
For the others take the leftward stub, if needed, and
continue from its track attachment strictly before the
variable attachment. When the guard is the resource of
\(U_l\), join from \(y'\) inside that resource to the
first hit on the interior of \(U_l\). Then \(b_l=x'\),
so the contact on that track is strictly before the
variable site except possibly the already handled equality
of P coordinates. In fact when \(x'=x\) one may simply
use the direct Q detour with a different covering bypass.

For own-bypass records on a single parity the changed
site \(a_i\) might satisfy \(a_i\le x'\le b_i\).
At most two such intervals meet \(x'\). If \(a_i<x'\),
use the strict inversion of the rich \(a_i,y\) rung
against the guard, with no bypass needed. If \(a_i=x'\)
inside J, use the common contact in a Q detour with any
strict covering bypass. Neither the guard nor \(U_i\)
strictly covers this site. This handles also the possibility
\(a_i=a\), since \(x'>a\). On all other tested intervals
we have \(x'<a_i\). If the guard itself is the resource
of \(U_l\), then \(b_l=x'<a_i\) and the interior approach
works as before. Otherwise a possible leftward guard stub
reaches its own track at or before \(x'\). Its open stub
cannot meet the variable \(a_i\) or the companion suffix
starting at \(b_{i-1}>a_i\).

In either test, with both contacts on the moving track,
use the segment between them for a Q detour. With contacts
on different tracks use the initial part of the moving track
to reach the variable contact and cross to the later Q
target. Use Q up to the guard and continue on the companion
from its fixed contact through \(b_j\), where \(j=i-1\)
for own-bypass variables. These are disjoint paths by
track disjointness, the clearance of the two stubs and
the fixed order of the Q contacts. Now apply the same
online correction of §4 after \(b_j\). There is no further
moving portion in J in this round.

A guard's Y interval contains no strictly internal
target belonging to an earlier J in the corresponding
order, since it would invert the guard. The same applies
to a later J after reflection. Any resource having a
P contact strictly in J cannot have a P contact outside
its closure, by the definition of the bypass components.
A chain resource is likewise private to J in this use.
Accordingly the bounded number of single-portion tests
per J can be taken over different J's simultaneously in
a bounded number of rounds, by separating the two directions
and taking alternate tested intervals to avoid shared ends.
This pays all tested weights by \(O(f)\).

## 6. Obtaining the guards

Here the cuts are at actual logical vertices. The components
of open bypass intervals, including their endpoints, are taken
on those rails. If a P and a Q site are both in no open
bypass, and the unions of strict prefixes and of strict
suffixes are nonempty, then some cross resource meets one
prefix and the opposite suffix. Indeed remove the two sites
in the completed 3-connected graph. A surviving path between
the sets has two consecutive rail visits on opposite sides.
The two completion marks join sites on the same side and
a same-rail bypass was excluded at the cut.

First take all records whose y is not in an open Q bypass.
Every such group lies in one open P component J. For a
record with x not in an open component, apply the preceding
cut at \(x,y\), contradicting noninversion. The only possible
exceptions have x,y both first or both last, at most two
records by distinctness of x, which can be paid by the
maximum in (1). If two records in one group were in
different open P components, use any uncovered P site
between them with y for the cut. A cross connection there
would invert one of those records.

Use §5 in all J containing several groups. If there is
only one group in J with target y, take the cut \((a,y)\)
when a strict prefix exists. A cross connection from before
a into Q beyond y would invert the record. Thus a guard
comes from a P contact strictly after a and a Q contact
strictly before y. Noninversion forces the P contact and
all its resource's other P contacts to be at or before
every record of that group. This gives exactly the required
guard in J. The reflected cut \((b,y)\) with both orders
reversed gives the other direction whenever a strict suffix
exists.

In a given direction the guard might itself be one record's
resource. Set that one record aside for the other direction.
Such a coincidence needs both y and the further Q contact
on that side. The same resource cannot then be a guard for
that record from the other side, by the three-contact bound.
Use separate tests in opposite directions. At a missing
direction one may lose one record, but a missing strict
prefix requires both a and y at the very first sites, and
a missing strict suffix similarly at the last. This costs
only \(O(\max w_i)\) overall. In these guard tests the
resource of a set-aside record in one direction can be
used as a guard only in its own J, by its internal P
contact. Thus these exceptions and the use of the other
direction cause no further conflicts.

What remains has distinct targets on **both** rails, by
the Q deletion in §3. For each open P component with at
least two records use the multi-group argument of §5.
Then do the same over open Q components after reflection
of the rail roles. All tested groups now have only one
record, so the individual varied menu at its one site
suffices in place of (2). No clearance assumption on Q
is required. The single-portion test in a multi-record
component uses another record in that component as guard.
The earlier Q deletion ensures no Q bypass covers two of
these records. Thus the needed single-group overlap rule
holds on both rails.

For each leftover record use its P component J and Q
component K, allowing either to be a singleton at the
designated site. There is at most one remaining record
in each such component on each rail. Put a,c equal to the
left boundary sites of J,K, respectively. Both are
uncovered. Suppose there is a strict prefix and a strict
suffix for this pair. The cut argument either gives an
earlier Q contact \(y'<c\) and a P contact \(x'>a\),
necessarily \(x'\le x\), or the reflected rail roles.
In the former case \(a<x'\le x\), so J is open and
the P-vine procedure with this guard applies. In the
latter case use the Q vine. Apply the opposite-direction
test at the two right boundaries as well. For an open
J or K, a resource strictly crossing its boundary on
that same rail is impossible. If a guard is the designated
resource of the record itself, one additional tip strictly
outside is required on a singleton side. That single tip
cannot also supply a guard at the opposite boundary.
At a terminal loss, or if both components are singletons
at a common end, charge the one record to \(\max w_i\).
The ordering gives only two endpoint exceptions at this
stage. In detail, for a strict prefix failure at the left
boundaries, both components begin at the first sites.
For a strict suffix failure there both are singletons at
the last sites; the reflected situation is identical.

Finally separate the two choices of active rail and the
two directions into different rounds. Among the remaining
singleton groups in each round the tested J interiors
are disjoint and the X-contact of a guard strictly in
J forces every other P contact of that guard into the
same closure. Its interval on the opposite rail contains
no strict target from a different tested group, by
noninversion. This is the separation in §5, so the prices
add in a bounded number of rounds. This finishes (1).
