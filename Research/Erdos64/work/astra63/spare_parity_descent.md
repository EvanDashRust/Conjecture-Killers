# One additional bivalent and the degree at a shared mark

30 December 2026 UTC. This extends the
[raw parity count](linear_raw_parity.md) to
one extra bivalent, with one degree dependence.
The case of a constant two-track movement at a
common terminal is included without a degree loss.
The counted through lengths and the cycles used in
the proof are physical.

## 1. Statement

Let X be finite, simple, 2-connected and dyadic-free
of order strictly below the one-defect minimum N.
Prescribe any distinct s,t, allowing high degrees,
and assume all sites outside them have degree at
least three except possibly one bivalent.
Write p for the greatest length of a simple s,t path,
k for the number of lengths in either one prescribed
parity, and \(\Delta\) for maximum degree. Then
\[
                        p\le C(1+\Delta)k                       \tag{1}
\]
for an absolute unevaluated C. The additional degree
in this argument is needed only in the cases in §4
where the incoming and outgoing marks share a site,
or all true children at a node are incident with its
two terminals. With the same bound a connected chain
with at least one such nonbridge block can be used, provided all internal
sites off its two ends have degree at least three
except at most one bivalent.

In particular for **every edge** of an order-minimal
one-defect graph of maximum degree \(\Delta\) and
circumference c, at least \(c/(C'(1+\Delta))\)
distinct lengths of each parity occur through it.
The proof at order equality is in §7. This gives
a linear bound at bounded degree. It does not pay
an unbounded shared degree at an absolute rate.

## 2. Decomposition with the extra site

Recursively decompose a current 2-connected body with
its prescribed ends. A child without an extra bivalent
is ordinary and both its ends are bivalent by the
strict comparison. We can stop at that child by the
raw parity count. More generally at least one current
terminal must be bivalent, by the same comparison.
All degrees within the decomposition are bounded by
\(\Delta\).

Here are the conventions for the decomposition. If
there is a terminal edge or the open graph after
deleting the two terminals is disconnected, the top
node is parallel. Use the edge, if present, as one
alternative and take each open component with both
terminal incidences as another. There are exactly
two alternatives since one terminal is bivalent.
Otherwise use the rigid construction, equivalently
the standard reduced series, parallel and rigid
decomposition rooted at an extra terminal marker.
The underlying graph plus the marker is simple
3-connected. The terminal degrees need not both
be three in this skeleton. To see the type of
the top node directly, a series splitting would
give a cut vertex before adding the marker, and a
parallel splitting here requires an actual terminal
edge or separate open alternatives. In either
construction every slot is the actual side at its
two poles with attachment only there, 2-connected
after supplying a pole edge, allowing a single edge.
We use the [ordinary block-chain convention](general_pole_geometry.md#physical-bodies-and-decomposition)
in these sides. The marker is never a physical price.

In detail the blocks in each side form a single chain
between its poles, since only such a chain is repaired
by adding the pole edge. Its nonbridge blocks are
the actual children. A nonterminal of a block keeps
the degree it had in the body. At most one child can
have a low internal site, and that low site is the
original spare. There are at most \(r+1\) unit
bridges in a slot with r nonbridge blocks, plus
one extra unit only if the spare is the joint of two
successive bridges. Thus the only slots with no
child are single edges and at most one two-edge
path. Every child is strictly smaller in order.
For the parallel case with the other alternative
a single edge, the terminal of degree two has
only one incidence in the chosen alternative, so
its first block is a bridge and no nonbridge child
can have the full order. At a rigid node a child
omits other skeleton sites. The decomposition
and the through paths in it require no new
identifications on the physical graph.

Every slot with a nonbridge child has a unit change
by [one spare](spare_unit.md), using that child
only. Call these slots active. This adjective
refers to menu variation at the indicated poles.

## 3. Two disjoint marks with a damaged remainder

At a rigid node write e for the terminal marker
and g for an active slot being traversed. After
removing these two edges in the skeleton retain
the full physical expansions on all others.
Let V be the set of total lengths of linkages.
Each linkage consists of two disjoint paths from the two ends of e to
the two ends of g in either pairing. Use trivial
paths at common ends. In this section the marks
are disjoint. Then
\[
                         \max V=O(|V|).                         \tag{2}
\]

We detail the minor extensions of
[ordinary two tracks](ordinary_two_tracks.md).
When there is another **active** slot h incompatible
with g on a terminal path, the three-edge criterion
gives a three-edge cut consisting of e,g,h.
For the incident-edge case one can also delete
the common end of two adjacent edges and use
2-connectivity on the rest to traverse the third.
Three edges at one vertex are impossible with
disjoint e,g. On the cut the total is the
independent sum of the turns on its two shores.
Both shores here are nonsingletons. As in
[the three-edge argument](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge)
each has distinct cut contacts and all internal
stars. Each expanded shore has at most four
low sites, including the spare, so that
[linear counting](linear_terminal_unbounded.md)
bounds its maximum turn by an absolute constant
times its own cardinality. This gives (2).

Otherwise all active slots are compatible. The only
physical loss away from the four endpoints is at
most the one spare. The following checks permit
the ordinary two-track proof with this loss.

* On the two maximizing tracks ignore a possible
  single low position in assigning the extra
  incidences. If the spare is instead off the
  tracks, one off-track component can be nonfull.
  Its assigned sites cost \(O(1+|V|)\) by
  [the ordinary tree count](tree_normalization.md#an-ordinary-terminal-count)
  with the other track fixed. All remaining
  components used for folding and narrow service
  have their full internal stars.
* An active slot, even a damaged one, still varies.
  The only exception to the description of menus in
  [monotone tracks](monotone_track_bands.md#3-a-local-interval-cannot-be-rigid)
  is a possible single constant two-edge slot.
  The long-interval tests there use the fixed
  positive prices and actual changes of layout,
  so are unchanged. In the disjoint 400-rank
  windows paid by the short-interval argument,
  discard the at most one window actually containing
  that exceptional edge, whether a rail edge or
  part of a retained resource. The others have
  the identical equality test, unit bare edges
  and no bare square or octagon. An exceptional
  resource of long rank span is already covered
  by the long-interval charge. This constant
  exception also works on each separate application
  to a fixed linkage. The inversion and repeated-tip
  counts use the monotone estimate with its additive
  constant. Their bypass and ordered-turn tests
  use genuine positive prices, independent slot
  choices and skeleton connectivity only.
* The physical open circumference bound for the
  terminal bundle exceptions is still \(7\max V\).
  Indeed [the weighted theorem](two_track_circumference.md)
  applies to the skeleton with actual maxima.
  Cycles inside one slot are charged by its
  traversability and the two disjoint approaches
  in its block. A singleton two-edge slot has
  no cycle within it. No low-site condition on
  these blocks is needed. The physical-to-logical
  crossing projections are unchanged since all
  slots remain actual chains.

The other estimates in §§2–4 of ordinary two tracks
use only these rung counts, the full components,
and ordinary prices. In particular, the narrow
last decorations all lie in the tested full
components. This proves (2) also in this case.

If the spare lies in the continuing child, no
spare is present in the remainder, so the
ordinary proof applies directly. Then \(|V|\ge2\).
In the cut case each nonsingleton shore has the
unit change with its one spare contact. Otherwise
any remaining active slot can be used on a linkage,
and with none remaining all edges of the remainder
are units, so the [two-mark theorem](two_mark_step.md)
applies.


## 4. Shared marks, stopping bodies and movement costs

When e,g share u, let t,v be their other ends. The
movement menu V consists of all actual t,v paths in
the expansion of the skeleton minus u. This graph
is 2-connected. It may have lost many incidences,
but at most \(\deg_R(u)+1\) sites can be deficient,
since only neighbors of u and the possible spare
can lose full degree. The ordinary linear count
gives
\[
                 \max V=O(|V|+\deg_R(u)+1).                  \tag{3}
\]
We do not assume that every other nonbare slot at
u is bare or compatible. If the spare belongs to
the continuing child and \(|V|=1\), then the
expansion minus u has only bare edges. Indeed each
remaining edge lies on some t,v path, so cannot
vary. A two-edge constant would require the spare
there. We treat this exact case separately in §5.

If some maximum terminal path in a current body uses
no child, then its maximum is \(O((1+\Delta)k')\)
where \(k'\) counts any prescribed parity at that
body. This is immediate in a parallel node (maximum
at most two). In a rigid node suppose all active
slots are incident with one of the two terminals.
Delete all active slots, omit a possible constant
two-step link, and mark their endpoints and marker
ends in the remaining bare skeleton. There are
\(O(1+\Delta)\) marks. All other stars agree with
the simple 3-connected completion, so
[the embedded order bound](embedded_loss.md)
gives order \(O(1+\Delta)\), proving the estimate
using \(k'\ge1\). A bare maximum may use the one
two-step slot before its deletion.

Otherwise choose an active g disjoint from e. Every
other active slot is compatible, since the three-edge
cut would force exactly one of the two active slots
on **every** terminal route, contradicting the
child-free maximum. Combining every member of V
with one of two adjacent prices on g gives
\(|V|\le2k'\) by correcting the parity. By §3
the physical expansion excluding e,g has circumference
\(O(k')\), remains connected and has at most five
low sites. It retains the maximum terminal path.
[Linear omission](linear_omission.md) now gives
the estimate as in [the bare-route case](linear_raw_parity.md#2-a-terminal-route-using-no-child):
an interval of excess at least \(cp-C(k'+1)\)
has at most \(k'\) entries in that parity and
hence width at most \(2k'\).

In all other cases descend along a maximizing
route to one nonbridge child on it. For an actual
step let U be the total movement choices outside
that child, including the other terms of its slot
and all the real units. These choices are independent
of the child, by substitution. Its maximum h is
exactly the drop in maximum. For rigid steps this
menu is V plus the fixed units on the continuing
slot and the independent other child prices there.
For parallel steps it is the latter sum alone.
Each other child has cardinality at least two by
the unit theorem, and maximum linear in cardinality
by ordinary counting, even with a spare. The
bridge allowance in §2 gives
\[
                    h=O((1+\Delta)|U|).
\]

If no spare continues inside the chosen child,
that child is ordinary and the descent stops.
There is at most one such step, called the final
exception, even if U is a singleton. Otherwise
stop on reaching a child-free maximizing route.
Pairwise independent sums of the movements up to
the end, together with any terminal price in
the stopping body, are genuine prices at the
original root. At positive depth the stopping
body has a unit pair by the spare theorem. Thus
\(\sum (|U|-1)\le 2k\), since a unit pair can
correct the parity of every member of the movement
sum with multiplicity at most two. Its terminal
maximum is also \(O((1+\Delta)k)\), by fixing
the preceding movements and applying the stopping
estimate or the raw parity theorem.

The final exception and all steps with
\(|U|\ge2\) therefore have **total** drop
\(O((1+\Delta)k)\), and there are \(O(k)\) of
them. Call these steps paid. The remaining steps
have no other child on the continuing slot, since
that would give variation, and the spare continues
inside the selected child. They have either a
parallel opening or a shared-mark rigid opening
with an exact movement. All the individual
positions below use the original physical units.


## 5. Exact shared-terminal steps give more than one site per two units

At an unpaid parallel step the drop h is one
or two. Indeed there is a single child and a
possible unit lead on either side. At least one
lead is present because a bivalent terminal has
only a single incidence on this alternative.
The opposing branch contains no spare. Use a
direct edge when present, of price one. Otherwise
a common neighbor gives price two, or identifying
the terminals gives a genuine power by the strict
one-defect comparison. Each terminal has at least
one incident edge on this branch, and every other
site retains its full degree. Take this price as
a single offer.

At an unpaid rigid step, §4 supplies a bare
2-connected graph between t and v with every
through price equal to its maximum l. Since a
direct edge would have a longer alternative
and two internally disjoint two-edge paths would
form a square, \(l\ge3\). Every internal bivalent
has a genuine unused restoration to u: its lost
incidence must go to u in the skeleton, since
the spare is in the continuing child. These are
private direct edges or actual ordinary slots.
The whole test graph including u is a dyadic-free
subgraph of the physical body. It is strictly
below N since the open continuing slot has been
omitted. The drop is \(h=l+r\) with \(0\le r\le2\)
actual unit leads on that slot.

Use [exact power service](large_gcd_service.md)
on a through path from t to v. Take its l positions
\(j=0,\ldots,l-1\), **including t and excluding v**.
Every one can be given an offer of power price Q
to u, allowing one. At t the exact nonbridge root
has an unused parallel alternative, with one incident
edge at each end and length at least three. Thus
the pole request for t is supplied there, avoiding
v, by the same unused-side argument. No request
for v from that side is made. All further choices
are inside the traversed branch. The only possible
conflicts are two poles using the same deeper
unused alternative. Choose the traversed branch
at every exact decision so that the two integer
images \(j+Q\) there are distinct, as in
[the positive choice](folded_residues.md#the-positive-images).
For completeness a collision forces the positive
difference of two powers to equal that decision's
through length. Such a representation, when it
exists, is unique. Both possible unused branches
cannot give this collision since they would give
equal powers at one pole through independent
branches, a forbidden dyadic. The offers here
avoid the opposite pole and have price at least
two for a genuine unused branch. On the other
positions a positive collision is already prohibited
by a real cycle. The chosen traversal still has
length l.

Let x be the total prior drop of a step. Use a
site at coordinate x for an unpaid parallel step,
and sites at coordinates \(x+j\) for an unpaid
rigid step. These sites are all distinct and
ordered along the descent, since \(h\ge l\) at
a rigid step. For each offer of price Q at a site
a, \(a+Q\) is an actual root length. Indeed at
the rigid step enter its chosen through path
from t, stop at j and take the offer to u. The
fixed outer advances lift this path unchanged.

At sites \(a<b\) in **different** steps the price
\[
                            Q_a+Q_b+b-a
\]
is a real cycle length. At the earlier parallel
step this is the opposing cap and the continuing
branch as in the ordinary proof. At an earlier
rigid step, leave that offer's base toward v on
the remainder of its chosen passage and continue
through both real leads with the later terminal
traversal in the child. The total to u is the
remaining \(l-j+r\) at this step, all intermediate
advances and the later price inside its body.
There is only one encounter with u, even if one
or both child interfaces are identifications.
The offer misses the selected passage off its
base, and uses no part of the continuing slot
except the final contact u. This verifies simplicity
and the formula. Within an individual step we
need only positive injectivity as already verified.
It follows that the images \(a+Q_a\) are distinct
over the entire list: a tie across steps gives
twice the earlier power, at least four. This also
works when the later choice is a unit.


## 6. The counting argument

Let n be the number of sites in §5 and write
\(E=(1+\Delta)k\). The primary images have
\(n\le p/2+k+1\), since at most k images have
the prescribed parity. On the other hand,
\[
 2n\ \ge\ p-O(E)
       +\#\{\text{unpaid parallel steps of drop one}\}
       +\frac13\sum_{\text{unpaid rigid steps}}l .
\]
Indeed each unpaid rigid contribution \(2l-h\)
is at least \(l-2\ge l/3\). The cost omitted
from p consists only of the stopping body and
paid steps. Thus all but \(O(E)\) steps in number
and total drop are unpaid parallel steps with
drop two.

Suppose now \(E=o(p)\). The retained parallel
steps occur in \(O(E+1)\) uninterrupted runs.
Use coordinates x from §5 and write r for the
prescribed parity. The unit sites with \(x\ne r\)
modulo two and the even-power sites with \(x=r\)
modulo two together cost at most k. On a run
with \(x=r\) the unit sites cannot be consecutive
by the square test, hence the remaining such
sites cost at most k plus the number of runs.
The surviving even-power sites with \(x\ne r\)
therefore number \(p/2-o(p)\); denote this set I.
The even power may be two.

The proof now follows [raw saturation §§5–6](linear_raw_parity.md#5-no-macroscopic-opposing-cap-can-survive-that-saturation).
At \(i\in I\) all but \(o(p)\) even prices in
\([2,p-x_i]\) occur on its continuing branch:
each later \(j\in I\) gives a distinct one
\(x_j-x_i+Q_j\), and at most \(x_i/2\) earlier
members of I occurred. Its opposing branch of
maximum \(b_i\) has at most k odd prices by
translation. The ordinary terminal count applies
to the entire branch with at most two low sites.
If any \(b_i\ge\eta p\), fixed \(\eta>0\), there
are \(\Omega_\eta(p)\) even prices a on it above
a fixed positive fraction of p. For the first
power D strictly greater than a, the price
\(D-a\) would be forbidden on the continuing
branch. It is even, between two and \(p-x_i\),
and the possible D have bounded count. This
contradicts the saturation.

Thus the greatest chosen \(Q_i\) on I is \(o(p)\).
Take S the next strictly larger power than twice
that maximum. Both images \(x_i+Q_i,x_i-Q_i+S\)
are distinct across I and within each index by
the actual two-step cycle comparisons of §5.
They all have one parity and lie in \([1,p+S]\).
There are \(p-o(p)\) such images and room for
\(p/2+o(p)\), impossible. Since \(k\ge1\)
by the one-spare unit theorem, a failure of (1)
would give such a sequence. This proves (1).

For a chain with at least one nonbridge block
and at most one low internal site, the maximum
is the sum of the nonbridge maxima plus at most
the number of nonbridge blocks plus two for
bridges. Prescribe parities on the blocks giving
the desired total. The corresponding cardinalities
minus one add at least. Also each block has a
unit pair, so for r blocks there are at least
\(\lfloor(r+1)/2\rfloor\) prices of either parity.
Combine the bounds. A chain consisting only of
bridges has at most two edges under this damage
convention and is excluded from the chain claim.

## 7. Every edge at the minimum

Take any graph H realizing N. It is 2-connected.
For any edge st let \(X=H-st\) with ends s,t.
Its block tree is a chain and it has at most one
internal bivalent. By the
[physical edge argument](parity_global.md#both-parities-on-every-edge-at-the-comparison-order),
both parities occur in X. With \(c\) the circumference
of H, its maximum is at least \(c/2-1\) by two
disjoint approaches to a longest cycle, or by
using the complementary arc if the edge is on it.
If X has multiple blocks, the preceding strict
comparisons apply to each nonbridge block.

If X is 2-connected, it has full order N. No
parallel branch can be the direct edge st since it
was removed. In particular every nonbridge child
in a top parallel split is strictly smaller even
if both root degrees are high. At that root
one can have more than two alternatives, but then
on any continuing selection retain just one
opposing branch. When the spare continues it
has no internal damage. The unpaid pure parallel
case can have drop zero if neither terminal is
bivalent. Simply pay the whole first step when
it is parallel, even if the drop is zero. Its
sum of advances still satisfies the estimate
of §4. A child-free parallel maximum costs at
most two.

At a top rigid step all child comparisons are
strict. Two-track counting with a nonbare
traversed slot omits an open vertex of that slot.
The same strictness holds for the apex comparison
in §5, and the disjoint two-mark step test needs
no order hypothesis. The bare skeleton estimate
and linear omission permit equality in order.
Thus every place needing strictness either
occurs below this initial step or has the
required vertex omission. The existence of both
parities at a stopping root follows from the
edge argument already cited. This proves the
asserted bound through st after restoring its
one edge.

### Scope

The degree dependence in (3) can be confined
to the number of actual incidences at the
shared skeleton site in the indicated movements.
The child-free case with all active slots incident
to the two terminals also uses a degree bound.
The proof does not justify deleting all edges at
a shared high vertex at a constant cost. Nor
does it assert full order equality for arbitrary
one-spare graphs unrelated to a minimum edge.

The [finite controls](check_spare_parity_descent.py)
and [output](check_spare_parity_descent.txt) check the
coordinate budgets, primary and reflected image ties,
and the cross-step cycle formula for sequences of
abstract two-sided exact layouts with arbitrary
choices of external leads. These tests do not assert
dyadic avoidance of the layouts or verify the
graph-theoretic inputs.


## 8. A path-specific form of the degree charge

For a fixed allowed descent one may replace
\(C(1+\Delta)k\) in (1) by
\[
 C\left(k+1+q+\sum_{\mathcal J}\deg_{R_i}(u_i)\right).
\]
Here \(\mathcal J\) consists of the **paid** rigid steps
with a shared mark, including a possible paid last step
where the spare ceases to continue. Use the local
skeleton degree only. The terminal quantity q is zero
except for a child-free maximizing stop at a rigid
opening whose active slots are all incident with
one of its two terminals. For that stop take q to
be the number of active slots there. Indeed the
embedded-order test in §4 then marks at most
\(2q+4\) sites. The shared-mark movement estimate adds
only the displayed degree at each paid step. Replacing
E in §6 by the new expression inside parentheses
therefore leaves the contradiction unchanged.
In particular an exact shared movement that is
unpaid contributes **no** degree charge even at
an arbitrarily high vertex.
