# A linear ordinary count for activated rungs on two tracks

30 December 2026 UTC. This removes the signed correction in
[repeated-target service](repeated_vines.md) and the logarithmic
order loss in [inversion removal](signed_cross_rungs.md).
The correction below counts ordinary totals. It uses a different
continuation after the moving contact, so its variable changes
do not require simultaneous occupation of a blocked rail.

## 1. Statement

Use the data of [the two-track movement](signed_two_tracks.md).
In the simple 3-connected logical skeleton take disjoint marks
and use the actual physical expansion away from both marks.
A linkage connects the two ends of one mark to the two ends of
the other by vertex-disjoint paths, in either pairing. Use the
true linkage totals V, writing \(f=|V|-1\). Choose maximum
tracks P,Q and orient both from the first to the second mark.
In this proof a resource is a logical resource as in
[the monotone theorem](monotone_track_bands.md#1-statement).
All costs use actual physical realizations of steps. The
original upper bounds on prices are not needed.

Take n rungs from P to Q, one per resource, with different
P tips, Q tips allowed to repeat. Require an available
power price on each rung, allowing one and two. Open
rungs miss P and Q. Then
\[
                             n=O(1+f).                         \tag{1}
\]
No equality of the powers is needed. The only constant
involving a triple or higher sum of path sets comes through
the ordinary [rail theorem](power_rail_count.md).

In fact the proof works without maximum total for the chosen
linkage whenever its two tracks lift to actual simple routes
using whole slots and the prescribed rungs use different
resources. To justify this detail, in the
[strictly increasing theorem](monotone_track_bands.md)
the first case of §2, with at least half the internal rungs
in the resource being used to cross many ranks, never arises
for distinct resources. All remaining long-rank tests there
use the nonzero triple change and ordinary concatenation.
The local exactness contradiction of §3 assumes all
linkages in the working rectangle have equal price, which
itself supplies maximality inside that rectangle. Neither
that test nor the clean-height test needs global maximality
beyond equality of these local choices. In the proof below
all bypass savings may have either sign.

## 2. Deleting inversions

Order the rungs by P. Rank them also by Q, breaking ties
in increasing P order. At any stage let d be the largest
absolute rank displacement. If d is zero the list is
already nondecreasing. Otherwise, by reversing both rails
if necessary, choose a pivot of P rank a and Q rank \(a+d\).
Take d records later in P rank and earlier in Q rank.
They have **strictly** smaller physical Q coordinates than
the pivot, by the tie convention. These records together
with the pivot have P ranks from a to \(a+2d\) and Q
ranks strictly above \(a-d\) through \(a+d\). Recurse
on P ranks strictly below \(a-2d\) and strictly above
\(a+2d\). At most \(4d+1\) ranks are removed at this step.
The subproblems are separated in rank on both rails from
the pivot block and one another. Undo any reversals in
assembling the ordered blocks. The remaining terminal
lists concatenate to a nondecreasing list.

In each pivot block one track uses the pivot with its
P prefix and Q suffix. The companion can use the two-rail
theorem on the d records between first Q and last P,
with fixed flanks. In particular the ordinary local
linkage menu has size at least \(\rho d\). This holds
because the P tips are distinct and the power prices
satisfy the pair test. The blocks have positive Q span.
Their ranges are disjoint in P and ordered in Q, with
at most boundary equality there. Alternate blocks can
therefore be used simultaneously with the two possible
pairings. All blocks of menu size at least two account for
\(O(f)\) removed records in total. A block with singleton
menu has \(d\le1/\rho\). One pivot from every other
such block is a strictly increasing family, of size
\(O(1+f)\) by the monotone theorem, paying the other
blocks too. Thus the entire deletion costs \(O(1+f)\).

We are left with a nondecreasing list. Its number of
different Q targets \(g_0\) is \(O(1+f)\), by taking one
per target and applying the same strictly increasing test.

## 3. The online correction

For any integer shifts \(s_1,\ldots,s_m\) and any finite
sets \(D_j\) of integers (possibly empty), write
\[
                        S_j=\sum_{i\le j}s_i .
\]
Suppose a menu contains, up to a common translation,
the sets
\[
       D_j-S_j-\sum_{i\in E}\{s_i\},\qquad
       E\subseteq\{j+2,\ldots,m\}\quad
       \text{with no consecutive indices}.                  \tag{2}
\]
Here the last sum is just a fixed scalar for the selected
E. Then the menu size is at least
\(\tfrac12|\bigcup_j D_j|\).

Indeed let \(A_j=D_j-S_j\), start \(U_{-1}=U_0=W_0=\varnothing\)
and put
\[
    U_j=U_{j-1}\cup(U_{j-2}-s_j)\cup A_j,\qquad
    W_j=(W_{j-1}-s_j)\cup A_j.
\]
The first recurrence uses precisely the admitted independent
suffix choices. The second need not be physical, but
\(W_m=(\bigcup D_j)-S_m\). Since the same \(A_j\) joins both,
\[
 |W_j\setminus U_j|\le |W_{j-1}\setminus U_{j-1}|
                               + |U_{j-1}\setminus U_{j-2}|.
\]
Indeed the translate of \(U_{j-2}\) is already included.
The latter costs telescope, so \(|W_m|\le2|U_m|\).
In particular one need not realize a signed correction
as a small change on the given route.

## 4. The ordered bypasses

Use [repeated vines §§2–5](repeated_vines.md#2-removing-the-inverted-records)
through the payment of overlaps meeting multiple groups.
All charges up to that point are for **ordinary** choices.
We recall the needed conclusions:

* After \(O(1+f)\) deletions no resource strictly inverts
  a surviving record and no Q bypass strictly spans a
  surviving target. Every group's P tips lie in one
  component \(J=(a,b)\) of the union of open P bypass
  intervals. The \(O(g_0)\) needed J's have disjoint
  interiors and contain consecutive disjoint lists of
  target groups.
* A minimal covering chain in J has ears \(U_i\), with
  end coordinates \(a_i,b_i\) increasing on P and
  \(a_1=a,\ b_m=b,\ a_{i+1}<b_i\le a_{i+2}\).
  Each uses a different resource, with savings \(s_i\)
  against its actual P interval. The total number of
  these ears is \(O(1+f)\): consecutive ears have
  two single changes and a reversal, at least one of
  these three nonzero since the signed combination is
  twice the positive overlap. Disjoint such tests add.
* Discard the records at chain endpoints and in chain
  resources. The odd-ear and even-ear paths from a to b
  are internally disjoint. Any surviving overlap
  \((a_{i+1},b_i)\) with records now contains just one
  group. Indeed if several groups occur there, one ear
  suffices to leave the interval available for detouring
  between two targets on Q. Varying one tip in a group
  gives distinct prices by the power comparison. As in
  the cited proof this pays all but a bounded cost per
  group occurrence in such overlaps.

These uses of the cited proof work at unequal powers:
\(x+p_x\) and \(-x+p_x\) are both injective on one
target group, since a collision closes a dyadic at twice
the larger power. The inequalities used in a connector
test are then inequalities between **coordinates**, not
between prices. None of the stated charges needs the sign
of \(s_i\).

## 5. A moving contact with a freely chosen suffix

Put \(b_0=a\) and assign an internal remaining P tip x to
the unique index j with \(b_{j-1}<x<b_j\). Approach x
from the left along the parity track of \(j+1\), called
the moving track, with the forward P stub from \(a_{j+1}\)
if x is strictly in the overlap. For \(j=m\) the forward
rail at the end supplies any required approach. The
opposite parity is called the companion. Restrict the
variable group to a fixed parity of j. The moving-track
price from a through x is
\[
                    x-a-\sum_{\substack{i<j\\i\not\equiv j\ (2)}}s_i .
\]
Meanwhile the companion through \(b_j\), including \(U_j\),
costs
\[
                    b_j-a-\sum_{\substack{i\le j\\i\equiv j\ (2)}}s_i .
\]
As in [the guard layouts](repeated_vines.md#one-target-portion-in-j)
one may begin either portion at a fixed later site of its
track, with a corresponding fixed additive correction. If
a fixed guard begins inside one of the used ears, the
discarded part of that ear likewise contributes a fixed
correction. In each of the applications below the starting
site does not move with x.

Let r be the last j in the variable group portion being
tested. The companion need only reach \(b_r\) on its
parity track and thereafter resume its prescribed
continuation. From \(b_j\) to \(b_r\) **replace its usual
continuation** by the original P segment, allowing any
nonconsecutive sublist of \(U_i,\ j+2\le i\le r\).
The first available ear starts at or after \(b_j\), and
nonconsecutive ones overlap at most at an endpoint. This
continuation misses the moving track used up to x and its
stub, since those P sites are strictly before \(b_j\).
The companion has not visited any later such P site, and
each used bypass has private open support. This is a
simple continuation at actual price
\(b_r-b_j-\sum_{i\in E}s_i\).

Including the crossing at x, the variable part of the total
cost is precisely
\[
                  x+p_x - S_j-\sum_{i\in E}s_i                 \tag{3}
\]
up to a fixed translation. Thus (2), on the index range of
the portion in question, applies with \(D_j\) the possible
\(x+p_x\) there, empty at indices of the other parity. The
sum of the preceding fixed \(s_i\) is absorbed into the
translation. These values are **all** distinct for the
given target. This pays the whole number of tested records
up to an absolute factor two and the additive unit for
excess cardinality. The proof is unchanged on reversing
both orientations, with the coordinates in the new order.

## 6. Compatibility between the corrections

For the adjacent-group tests in J from
[the common-track argument](repeated_vines.md#many-different-groups-with-a-common-track)
use a fixed earlier guard on the moving track, then the
track up to the variable x of the later group. This
detours the Q path between the two target sites. The
companion is the a,b path replacing P.

At a given parity and within each variable group first
set aside the records of its **last occupied index**.
They can be paid in a separate test with the original
two tracks: the prefix correction is fixed at one index,
so varying x gives distinct prices. The detours in
disjoint pairs compose as before. For the remaining
indices, the r of §5 is strictly below that original
last occupied index. Therefore \(b_r\) is strictly
before the P positions of all later guards. The new
companion continuation can never meet any later used
P tip. If a subsequent guard uses a backward stub,
its track contact is also strictly beyond \(b_r\):
the first later index on the same moving track can
only be \(r+2\) or higher, and an overlap stub there
begins at \(a_{r+3}>b_r\). When there is no such
overlap no stub is needed. The guard and the moving
tip in one test do not share an overlap, by §4.
The altered intervals on the companion are mutually
disjoint. Each begins later than the preceding \(b_r\),
and a later guard's track portion cannot meet the
interior of an earlier modified interval. Thus the
menus (3) add independently. This argument does not
rely on a future guard avoiding P merely by being
on a different abstract track.

Use the two pairings of consecutive groups on each track
separately. Only the first group of that track is left as
a possible exception, with a bounded number of portions in
each J. For those use the
[last guard constructions](repeated_vines.md#one-target-portion-in-j)
unchanged up through the fixed guard contact. A later guard
is treated by reversing both rails before assigning j and
splitting by parity. With a guard on the same moving track
we have just verified (3), now with no subsequent detour
in J. With a guard on the companion, the moving track runs
from a to x then crosses to Q at the tested target. The
other path enters the companion at its fixed guard and
continues to b. It reaches \(b_j\) along that track,
so the identical suffix replacement works.

At a J with just one remaining target use the
[single-target guard](repeated_vines.md#6-a-single-surviving-group-in-j).
When the guard is inside a stub, or at that stub's first
site, the exceptional same-overlap test uses a single bypass
and distinct variable prices, with no correction. Otherwise
the guard contact on its track precedes the variable tip.
In the case of a guard entering the interior of its own
bypass \(U_i\), the end \(b_i\) of this bypass is at or
before every tested x. Thus when this track is the companion
the exceptional ear has finished before \(b_j\).
No shifted suffix needs that guard resource. The separation
of different J's and guard ranges is the same as in the cited
argument, since all altered continuations remain within J
and use only its original chain of resources. A bounded
number of rounds suffices, including the two orientations
and alternate J's.

Consequently the total number of moving records is
\(O(f+g_0+1)=O(f+1)\). All local unit costs from passing
to excess sizes are absorbed by \(O(g_0+1)\), since there
are a bounded number of portions per group. This proves (1).
The correction also works with arbitrary rung prices in a
nondecreasing list for which both \(x+p_x\) and \(-x+p_x\)
are injective on each one target and the stated one-target
guard and bypass properties hold.

This is a statement on actual private rungs and a single
maximum linkage, with the nonmaximum variant in §1. It
does not count several overlapping rungs in one resource
without a separate argument.
