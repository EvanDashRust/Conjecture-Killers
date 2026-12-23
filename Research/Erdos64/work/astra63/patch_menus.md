# Localization with bounded differences instead of step-two pairs

This supplies a version of [path localization](path_localization.md)
which avoids the three-ray requirement in the patch supply. As
there, a dyadic is a simple cycle of length \(2^j,\ j\ge2\).
Paths and cycles always have their physical edge lengths.

## Turns from finitely many menus

In [turn projection](turn_projection.md), replace each turn pair
\(p,p+2\) by \(p+T\) where T ranges through a **fixed finite**
collection of finite sets of nonnegative integers containing zero,
with gcd one or two. All choices lie in \([0,B]\). Retain the
coherent tree option and all other hypotheses, including the
lifting condition. The average-degree bound remains \(O(B^4)\),
with the constant now depending on the collection.

Indeed use the same edge thinning for coherent parity. Give each
turn the center \(p+\max T/2\), possibly a half-integer. On a
k-cycle write w for the sum of edge lengths and these centers.
If the sum with the p choices is odd, one coherent option has
the opposite parity from p, so fix that option there, moving the
center by at most B. For each T occurring r times among the
remaining turns use the [finite sumset observation](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate).
The r increments realize all even numbers between \(K_T\)
and \(r\max T-K_T\). This follows by reaching each possible
even residue modulo twice the maximum with a bounded number
of terms, then padding by pairs of maxima and zeros. For
bounded r with an empty interval just use increment zero.
After rounding to the even grid and summing, every even target
within
\[
                         k/2 - B - O(1)
\]
of w is available. Indeed each class contributes a two-step
interval with each endpoint within a fixed constant of its
full endpoint, and there are boundedly many classes. There
is no assumption that a common T occurs at all the turns.

The path coordinates in the projection proof still have steps in
\([1,2B]\) and the same endpoint error. In the short logarithmic
range choose the degree constant so that the error including
\(B+O(1)\) is less than half the prefix length. In the long
range enlarge the constant in H for the new fixed cost. There
are at least \(U/(4B)\) steps with coordinate discrepancy at
most \(U/(128B)\) and the closing error together with
\(B+O(1)\) is at most H, where \(128BH\le U\).
This fits within half the step count. The subdivision proof
uses only that distinct coordinates differ by at least one.
This proves the variant.

## The patch input needed by the rank cuts

Call a finite 2-connected physical graph a patch if every two
distinct vertices admit path lengths \(p+T\) within it for a T
from one fixed collection as above. The choices of p and T are
individual to the pair. The collection is fixed **before**
varying the circumference requirements in the rank cuts. No
simultaneous choices at different pairs are assumed.

In [the two rank reductions](r2.md) use these patches throughout.
In the counting consequence of the joint argument the finite
list is explicitly allowed. Each time a path is extended to
two exterior sites by disjoint first-hit links, translate the
whole menu. The maximum passage is at least the largest menu
entry. For the short-link counts at a carrier of circumference
scale D with a designated patch of order at most K, the two
approaches of combined length at most twice the block circumference
still give a menu bounded by this sum plus K. At a joint of two
blocks use a menu on one and a fixed option on the other.
As before also keep a long option, at least the largest menu
entry, and a coherent tree passage. In the many-arms count
below \(D^8\) the ordinary edge projection permits the fixed
list, by filtering on T. Above that threshold use the turn
projection just proved since the menu may now depend on both
incidences. No other estimates change. These changes also apply
with bounded positive edge weights in the maximization as in
[exterior localization](external_path.md), since every projection
uses ordinary physical lengths.

## A fixed list from one-ended graphs

Suppose the regions V used for the supply of patches are tested in
the following way. Whenever their orders diverge with outside
boundary divided by order tending to zero, one can take a
uniform-root limit after deleting \(o(|V|)\) sites, and every
such limit under the chosen deletion rule satisfies the following
conditions. The rooted component is infinite, locally finite,
simple, unimodular, 2-connected and one-ended. The changes on
double rays have gcd one or two. A change means an absolute
difference of lengths on two finite sections with the same
exterior tails. The deletion rule may require passage to a
subsequence. The surviving graph is an actual subgraph.
Fixed-order comparison thresholds, if used, tend to infinity.

Every such limit contains a finite all-pairs patch with **some**
finite list. Here is the argument from
[the arbitrary-target proof](r1.md#why-an-arbitrary-target-has-a-bounded-menu).
Take finitely many changes realizing the gcd. Enclose their
sections in a finite connected set. Off this set the infinite
component has an infinite 2-connected block with finite complement,
by [finite puncture](universal_turns.md). Indeed any cutvertex
there separates at least two neighbors of the deleted set,
so lies in a finite tree joining those neighbors. Finite
components off the set are finite in number. Truncate each
pair of tails at their first contacts in the infinite block.
Use a finite 2-connected collar there containing all those
contacts and all block neighbors of its finite complement.
Taking the induced graph on that complement and the collar
gives a finite 2-connected region. Every boundary pair gives
all the changes as differences of internal path lengths,
since it links disjointly in the collar to the two contacts
for each particular change. The finite sections and the
initial parts of the tails are outside the infinite block
until those contacts. No ordering of the two links is needed.
Thus the difference gcd at any boundary pair is one or two.

For some finite bound on radius, such regions of bounded size
occur infinitely often, by countable exhaustion and absence of
a finite invariant nonempty set in an infinite unimodular law.
Take three disjoint ones and enclose in a finite induced
2-connected graph. For any pair of distinct sites there is
one region missing both, and two disjoint links within the
enlargement to it stopped at first hits. These hit boundary
sites, so the pair inherits the difference gcd. Finite
2-connected enlargements exist by reconnecting a finite
connected hull after each single-site deletion with paths
having both ends in the hull. This gives the all-pairs patch.

Now take as list all T of diameter at most L with the stipulated
gcd and minimum zero. There are absolute fixed L and positive
density such that linearly many disjoint patches of order at
most L occur in all sufficiently good V. If not, take orders
and test thresholds tending to infinity, boundary ratios tending
to zero and failures at \(L=i\), density \(1/i\). In the
limit some fixed ball sees a fixed bounded patch on a positive
probability event. Bound also the order of the doubled ball.
Finite transfer and greedy disjoint selection keep a positive
density, impossible. The event uses only presence of a
subgraph. One may restore other edges for induced patches.

Keep that L thereafter. In **any further limit** the disjoint
family loses only \(o(|V|)\) members to deletions. Some patch
of order at most L is seen with positive root probability,
by looking within distance L and using tightness of the ball.
On the event of such patches, infinitely many occur. For
each fixed s take three disjoint occurrences and enclose them
in a finite 2-connected graph of circumference at least s,
including a cycle through two sufficiently distant vertices.
Every pair in the enlargement inherits a translated menu
from the same list by first-hit links to a missed patch.
These enlargements in turn occur infinitely often for some
fixed radius on a positive event. Enclose three disjoint ones
once more. As before, transfer and contradiction at diverging
order cutoffs give \(K_s\) and positive density of outer
patches of order at most \(K_s\) containing three disjoint
inner patches of circumference at least s. All use the same
list. Finally the [extra-envelope proof](path_localization.md#choosing-three-thresholds-in-the-right-order)
applies for any further fixed circumference b, with \(K_s\)
unchanged. Thus one can make the same simultaneous slow
choices \(R_b,K,R_s\) there. Only one change at a time
enters the initial finite patch. This argument does not
require three disjoint rays in the limiting component.
