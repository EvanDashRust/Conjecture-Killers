# Aligned binary trees with bounded marked insertions

Use two disjoint copies of a finite rooted tree with unit edges.
Call the copies left and right. Every internal vertex has either
two children (a split) or one child and a bare crossing between
its two copies. At each leaf join its two copies by a private
nonbare [slot](armed_slots.md) with degree two at **both** poles
inside the slot. A slot is a connected two-terminal graph
becoming 2-connected on adding the pole edge. Require every
slot to have all through lengths congruent modulo some integer
greater than two, allowed to vary among leaves.

At internal bivalents of each slot use private decorations
to one common apex \(z\), with the physical degree, power-arm
and finite comparison assumptions of the slot theorem.
The decorated order of each slot is at most \(B\), including
its two poles and the apex. Assume the entire configuration
including the apex has no dyadic cycle. A dyadic is a power
of two at least four. Powers on arms include one and two.
All paths and cycles are simple.

**Theorem.** The height is bounded in terms of \(B\). In
particular this permits both exact and varying leaf insertions
in the [large congruent pieces](large_congruent.md) setting.
No bound is assumed on the orders of unused subtrees.
Assume the bounded one-defect comparisons throughout,
including on sibling subtrees of bounded order with all
their leaf decorations, and in
[the unit theorem with one spare](spare_unit.md). Only
order bounds depending on \(B\) are needed.

## A shallow leaf in each subtree

Each leaf slot has at least three internal bivalents. Indeed
take any nonbridge block in its chain between the poles. One
exists since the pole degrees are two. A block with at most
two bivalents outside its entrance and exit would give a
difference of one or two by the
[two-spare theorem](fixed_two_spare_step.md), which would
extend along the whole chain. Nonport degrees in the block
are preserved since the completion is 2-connected.
Thus the apex has at least three incidences in the decorated
slot. With the left pole and the apex as roots, only the
right pole can be a further bivalent. By the unit theorem
fix two paths from the left pole to the apex of consecutive
lengths \(a,a+1\) within that decorated slot. They can use
the right pole. Since entry to the leaf in the downward choice is entirely
in the left copy, this poses no problem.

Fix a power \(P>2B+4\). In any subtree choose a downward
branch starting at its root. At a split avoid the child
giving any downward route of length \(P\) from the left
copy of the split to the apex, following the left tree
to a leaf and then either of the two fixed paths there.
At most one child is forbidden. Two such routes through
different children would meet only at the split and the
apex, giving a dyadic cycle of length \(2P\). At a unary
vertex follow its sole child.

If the resulting leaf had depth \(t\ge P\) in the subtree,
both ancestors at depths \(t+a-P,t+a+1-P\) would have
to be unary. Consecutive bare crossings give a square.
This proves that every subtree contains a leaf at depth
strictly less than \(P\).

## Testing one sibling at bounded depth

Follow a longest root-to-leaf branch in both copies. At a
split on this branch use only the **other** child and its
descendants. Measure depths from the split itself, so the
other child has depth one. A crossing goes down the left
copy to a bare crossing or a leaf, uses that crossing or
a through path of the leaf, and returns up the right copy.
It has length \(2t+l\) at depth \(t\), with \(l=1\) for
a bare crossing. Distinct splits of the chosen branch
give disjoint supports except for the apex.

Test all crossings to depth
\[
                   H= 8P+4B+10 .
\]
There is one to a leaf of depth at most \(P\), so the
length set \(S\) tested is nonempty and contains an element
at most \(2P+B\). Let \(q\) be the least two-part of a sum
\(u+v\) with \(u,v\in S\), allowing \(u=v\). Here the
two-part of a positive integer is the largest power of two
dividing it. Thus
\[
 q\le 4P+2B,\qquad s\equiv b\pmod q\quad(s\in S),\qquad
                         2b\equiv0\pmod q.                 \tag{1}
\]
Indeed \(q\) divides every pair sum, giving the common
residue by subtraction.

Call a split good if some tested crossing has an arm to
the apex of power cost \(c\le 2^{H+3}(B+1)\) with \(q\mid2c\),
within the sibling branch. The arm meets the crossing
only at its base. It must use no other part of the two
main rails. We analyze a split that is not good.

For \(q\le2\) the shallow leaf and any one of its private
arms suffice, using a through path via the bivalent.
Thus \(q\ge4\). No tested crossing is bare, since (1)
makes all of \(S\) even. Every tested leaf slot is exact.
Otherwise \(q\) divides every difference of its through
lengths, so [the varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer)
supplies a qualifying arm, since the two-part there is
at least \(q\). All off-route power arms within a tested
leaf slot have cost at most \(q/4\).

## A placement estimate for these exact leaves

Write \(l\) for the length of a tested leaf slot, and
put \(Q=q/2\). We show
\[
                         6\le l\le 3Q-6 .                   \tag{2}
\]
Use the [exact decomposition](exact_line.md#parallel-parts-and-the-unused-branch)
into binary parallel parts and series operations, flattened
as usual. Each parallel part has equal branch lengths at
least three, and the length of a parallel part cannot
be a power, by closing the two branches. The whole leaf
slot either is a parallel part or begins and ends in a
series decomposition with parallel parts, by its two pole
degrees. Its length is even by (1), giving the lower bound.

On any route, at **each** of the \(n=l+1\) sites including
both poles assign a power arm as in the
[matched-pair argument](power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion).
At internal bivalents use their own decoration. At all other
positions use the unused alternative of a parallel part
starting or ending there, choosing just one. The two
outer poles have this option by the degree condition.
All costs are at most \(Q/2\). Arms are disjoint except
possibly for a pair using the same unused alternative.
The spans of these paired positions are the lengths
of the corresponding traversed parallel parts and are
strictly less than \(Q\). Indeed on the cycle through
both branches of a part of length at least \(Q\), use
the positive internal excess in each of the length
at least three exact branches from the
[exact excess bound](armed_slots.md#induction-through-series-and-parallel-nodes).
The power arms there, including in smaller unused
alternatives, are off some route of the whole leaf,
so have the stated cost bound. This contradicts the
cycle placement bound on the cycle of length at least
\(2Q\).

Place the two images \(i+a_i,i-a_i+2Q\) of the cost
\(a_i\) at position \(i\), numbering from zero. They lie
between \(1\) and \(n+2Q-2\). All are distinct apart
from at most one collision within each exceptional
pair. A cross collision within such a pair is impossible
since it requires distance at least \(Q\). A same-sign
collision requires distance \(|a_i-a_j|\), and can
occur for just one sign. All other collisions are
forbidden by the [path placement argument](armed_slots.md#two-placement-bounds).
Thus, writing \(k\) for the number of colliding pairs,
\[
                        2n-k\le n+2Q-2.                     \tag{3}
\]

In fact \(n\ge3k+3\). To see this, the closed intervals
of colliding pairs are nested or disjoint by the parallel
decomposition and have distinct endpoints. Each span
\(d\) is even since both arms from the same omitted
alternative have cost at least two. It is a difference
of two powers and is not itself a power. Thus \(d\ge6\).
There cannot be three such spans at consecutive even
integers. On division by two any odd member would have
to be one less than a power and at least three.
Two such odd numbers cannot differ by two, and in a
triple centered at an odd number the next would be a
power.

Use the forest of these intervals ordered by containment.
In an interval count the sites other than its endpoints
and outside its immediate child intervals. A leaf gives
at least five. A unary node gives an even count, zero
only if its child's span is two less than its own.
Hence two unary zero counts cannot be consecutive.
If the forest has \(f\) leaves, \(b'\) branching nodes,
\(p\) positive unary nodes and \(v\) zero unary nodes,
then \(b'\le f-1\) for a nonempty forest and
\(v\le f+b'+p\) by charging each zero node to its
immediate child. The sites counted are disjoint, so
\[
   n-2k\ge5f+2p,\qquad k=f+b'+p+v\le4f-2+2p.
\]
This gives the claim for \(f\ge1\), and for no intervals
use \(n\ge7\). Combining with (3) gives
\(2n\le6Q-9\), proving (2).

## Two powers for the downward choice

Let \(d\in[1,Q]\) be the positive representative with
\(2d\equiv b\bmod q\). We claim that the sibling tree
has **no internal vertex** at depth \(d\). If it had
one, that vertex would be a split since no bare crossings
occur through depth \(H\). Use it as a new origin. All
crossings below it to the tested depth have length
divisible by \(q\) when measured from this new origin,
by (1). At most one of its children can give a crossing
of length exactly \(q\), since two such crossings through
different children would form a dyadic cycle. Choose the
other child. For any tested leaf in this child, writing
\(t\) for its depth from the new origin and \(l=2r\)
for its through length, we therefore have
\[
                         t+r\ge q,\qquad Q\mid(t+r).         \tag{4}
\]
In particular \(t+r\) is even.

For the next downward choices use two kinds of leaf
routes into the apex, always entering from the left.
The first kind is only for leaves with \(t<P\), which
are tested since \(d+P+2\le H\). In the assigned route
of (2) take position \(j=r\) if its arm cost is even.
If the cost is one take \(j=r+2\). This is internal
since \(r\ge3\), and there the cost must be even, since
two direct arms two apart make a square. In both cases
the route from the left pole to that position followed
by its arm has length \(c=j+a_j\) satisfying
\[
                    r<c<q,\qquad c\equiv r\bmod 2 .
\]
Indeed \(r+2+Q/2\le2Q-1\) by (2).
The second kind, for **all** leaves including beyond
the test depth, consists of the two consecutive paths
of lengths \(a,a+1<P\) fixed at the start.

At each subsequent split at positive depth \(i\) from
the new origin use the following rule.

* If \(i<P\) is even, avoid any child giving length
  \(q\) from this split to the apex through a route of
  the first kind.
* Otherwise avoid any child giving length \(P\) from
  this split to the apex through a route of the second
  kind.

As before at most one child is forbidden in each rule.
Follow the sole child of any unary vertex. Eventually
a leaf must be reached. If \(t<P\), by (4) the ancestor
at depth \(t+c-q\) is at a strictly positive even depth
less than \(t\). It is a split, and its choice precluded
this leaf. If \(t\ge P\), the ancestors at depths
\(t+a-P,t+a+1-P\) are at consecutive positive depths
less than \(t\). If either receives the first rule,
the other receives the second and both are splits
since \(d+P+2\le H\). Otherwise at least one is a
split since unary vertices are never consecutive.
Either way a split using the second rule precluded
the leaf. This proves the claim.

Consequently a split that is not good has a sibling
of height at most \(d\) measured from the split,
hence of bounded decorated order at most
\(2^{H+3}(B+1)\). The entire crossing through that
sibling, including its first and last tree edges, is
a slot. Indeed every edge lies on a through path,
and adding the pole edge makes the resulting graph
2-connected by the parallel and series construction.
Every through path chooses just one such closing
location. Indeed both tree edges to a chosen child
must be used together to cross there, so neither
parent site can be revisited. All internal bivalents
have decorations since the
internal tree vertices and the insertion poles have
degree at least three. Now all crossings are tested.
If the slot is varying, \(q\) divides every difference
and the varying-slot test supplies a qualifying arm
within the stated size. Such an arm misses the main
rails away from its base since both poles belong to
the tested crossing. Thus the slot is exact. It has
even length at least four by (1) and the absence of
bare crossings there. In particular it admits a
crossing with internal power arms of total excess
at least two, with costs uniformly bounded.

## Joining the splits

Suppose the height \(n\) of the main branch is unbounded.
It has linearly many splits since bare levels are never
consecutive. We first rule out a positive fraction of
good splits. Pass to linearly many with the same
bounded data \(u,v,c\), where \(h=u+v\) has two-part
\(q\) and \(q\mid2c\). In each consecutive triple
of these splits use the first for a crossing with
the designated arm. At the second and third choose
either no crossings or both crossings of lengths
\(u,v\) respectively. This gives an independent step
of \(h\) with the same outgoing rail. The path proceeds
downwards on the current rail, changing to the other
after each crossing. It is simple since each crossing
has private interior and neither rail is used twice
at the same level. Each selected arm misses the rest
of the path.

In the baseline with no optional crossings the arm
bases have linear density in their span. Keep one
frequent residue modulo \(h\) of their coordinates.
Between two retained bases with coordinates \(F_i,F_j\)
in increasing order there are at least \(j-i\)
independent steps. The cycles through the two arms
therefore include
\[
            F_j-F_i+2c+hw,\qquad 0\le w\le j-i .
\]
This contradicts the
[integer selection lemma](discrete_scales.md#integer-selection-lemma)
exactly as in the [varying-slot recurrence](nonbare_path.md#recurrence-of-a-varying-choice).

A positive fraction of bare levels is likewise impossible.
Group their successive occurrences into triples. Immediately
after the first bare level of a triple is a split, before
the second bare level. Use it for a crossing to a shallow
leaf with any private power arm at one of its bivalents.
The second and third bare levels together give an optional
step of two with unchanged outgoing rail. Pass to a common
arm cost and repeat the same argument with \(h=2\).

All but \(o(n)\) levels are therefore splits that are
not good. Use their exact crossings of excess at least
two in the downward path, changing rail at each such
split. The crossings give disjoint power arms of bounded
cost, and at most \(n\) additional rail edges are used.
The total excess is at least \(2(n-o(n))-n\), which
contradicts the path placement bound. This proves the
theorem.
