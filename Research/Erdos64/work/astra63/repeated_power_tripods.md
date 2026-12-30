# Tripods with repeated feet at both ends of the powered passage

30 December 2026 UTC. A linear ordinary count using the
[power rail argument](power_rail_count.md), the
[tripod layouts](tripod_rails.md), and
[the paired displacement argument](tripod_rails.md#a-displacement-selection-keeping-the-two-x-feet).
The only contact coordinate required to be distinct is on
the **third** arm of each tripod.

## 1. Results

Use three disjoint paths X,Y,Z with n tripods. Each tripod
has a foot on each rail and otherwise misses the rails.
Different tripods are disjoint off the rails, with distinct
edges. The x feet on X are distinct. The y feet on Y and
z feet on Z can repeat arbitrarily, including repetitions
of **both** together. Let p be the price of the path in
the tripod between y and z. Require a simple dyadic-free
host and each p a power. All arm lengths are positive
integers. Then between any prescribed ends of two **different**
rails the union has at least \(\sigma n\) different lengths
of simple paths, for an absolute \(\sigma>0\).

The second result uses two rails X,Y. Each tripod has its
own x on X and two distinct, possibly repeated, feet \(y,z\)
on Y. Different tripods are again disjoint outside the rails.
The path between y,z in a tripod has a power price p.
Between any specified ends of X and Y there are at least
\(\rho n\) different lengths of simple paths, for an absolute
\(\rho>0\).

In either result the effect of the dyadic assumption on y,z
passages is as follows. At a common y, the lengths p at
identical z are distinct. For different z the difference
of two prices is not, in absolute value, the separation of
the z sites on their rail. The reflected assertion holds
at a common z. These follow by closing with the intervening
rail segment, since equality would give twice the larger
power. In the two-rail case we also use that the y,z price
is different from its span on Y. At a common site shared as
the first foot of one y,z pair and the second of another,
we apply the price comparison to the other feet on one
side at a time. These elementary tests suffice. More
generally the proofs allow a private complementary alternative
on the y,z pair satisfying the same avoidance tests, used
only to certify these comparisons.

## 2. Tools

The number of distinct end-to-end lengths is denoted by M.
Whenever it includes a translate of \(A+B\), we use
\[
 M^2\ge |A||B-B|,\qquad M^4\ge |A|^3 |3B-B|                   \tag{1}
\]
by the [Plünnecke–Ruzsa inequality](https://arxiv.org/pdf/1101.3507#page=2).
One can exchange A and B in these inequalities.

We need the following version of [ordered signed growth](tripod_rails.md#signed-growth-on-two-ordered-rails-with-arbitrary-prices).
With three groups of rungs in strictly separated consecutive
ranges on two rails, suppose all X ends are distinct, repetitions
on the other rail allowed, with private open interiors. Rung
prices are arbitrary positive integers. If the middle group
has s rungs, the lengths B between the left end of a chosen
rail and the right end of a chosen rail satisfy
\[
                            |B-B|\ge c_0 s .                   \tag{2}
\]
Here and throughout, the orientation of each rail can be
chosen separately to follow the group order. The guards
at either end permit choices of entry and exit independently.

For precision use the second order lemma of
[Chen, Hao and Shan](https://arxiv.org/pdf/2612.39949#page=9)
on the middle group in X order. The selected blocks lie
in disjoint ranges and have pivots at opposite extremes.
With t blocks the total number of nonpivot rungs kept is
at least \((s-t)/4\). If \(t\ge s/2\), independent changes
on triples of successive pivots give (2) as in the cited
signed argument. Otherwise keep alternate blocks holding
at least half the nonpivot mass. In each orient both local
ranges so the pivot f goes from X coordinate zero to last
Y coordinate q. Write r for the X range length. For a
nonpivot rung e at \(i>0,j\le q\), use local prices
\[
       U_e=p_f+q-j+p_e+r-i,\qquad V_e=i+p_e+q-j .
\]
The first uses f then e, turning at their common Y tip
just once if \(j=q\). The second uses just e. Also allow
the straight X path in U and f alone in V. Thus \(U_e-V_e\)
distinguishes all e. For a singleton e the two families
cannot both be constant, since that would require
\(p_f+q-j+p_e=i\) and \(i+p_e+q-j=p_f\), impossible.
Hence \(|U-V|-1\) is at least half the block's nonpivot
count. Read local paths backwards after a reversal and
join successive blocks on the required rails by switching
if needed at an intervening skipped pivot. The two outside
guards give the same freedom at the ends. This gives
translates of the two sums in B. Elementary integer-set
addition proves (2). The proof includes ties in Y even
when the tied prices see no power test.

Here is the common order selection for three distinct
coordinate rails, even when two coordinates may repeat.
If no coordinate has multiplicity at least \(n/2000\),
bin each axis by consecutive ranks, keeping tied positions
together. End each bin on first reaching \(n/1000\),
allowing a last short bin. There are at most 1000 bins
per axis and the size cap is \(2n/1000\) for large n.
Keep bin triples carrying at least \(n/(4\cdot1000^3)\)
records. At least three quarters remain. Greedy selection
keeps at least 100 triples with disjoint bins on each axis,
since a selection conflicts with at most \(6n/1000\)
records. Order by X and take a monotone subsequence twice,
giving four groups in either order on each other axis.
All groups have size at least \(\eta n\) for an absolute
\(\eta>0\). The two-axis version works in the same way.

## 3. Three rails with one distinct coordinate

Induct on n. A set of r records sharing y gives at least
\(r-1\) ordinary lengths. If the desired ends are Y,Z,
use the y,z paths with their two rail portions. Otherwise
start on X. To reach Z, take one pivot from X to the common
y, then cross to Z on each other record. To reach Y, instead
take a pivot from X to an extreme z of the set. Move along
Z to the z of any other record and use that record to the
common y. In every case the prices vary distinctly by the
tests of §1, also when both ends repeat. No other contact
of an individual tripod is used on its chosen passage.
The argument at a repeated z is symmetric.

We may therefore take four groups as in §2. Call the two
designated rails R,S and the remaining one T, with R=X
if X is designated. Order the groups by R from its prescribed
end. Orient the others in the same group order, allowing
reversal. If the prescribed S end is last, use the first
group by induction between its first R site and last S
site. Continue from first S to last S through the other
three groups for (2), on S and X. X is different from S.
If the prescribed S end is first, use the last group by
induction from its first R to first S site. Use the first
three groups from first R to last R via R,T for (2),
keeping S straight to return. One of R,T is X here as
well. In either case the signed test uses the two indicated
arms of each tested tripod only. The third arm and its
terminal play no role in that test. The group ranges and
their open supports are disjoint, so fixed flanks give a
true translate of \(A+B\), where A is the inductive
length set. Consequently \(M^2\ge \sigma c_0\eta^2n^2\).
This proves the result for sufficiently small positive
\(\sigma\), including bounded n by the one-tripod path.

## 4. A split family for two tracks

In the two-rail version suppose all \(y_i\) are before all
\(z_i\) along Y. Write A for the totals of two vertex-disjoint
paths through the working ranges from the two first sites
to the two last sites, allowing either final pairing.
Trivial paths are allowed in this linkage convention.
Then
\[
                              |A-A|\ge c_1 n .                 \tag{3}
\]

Any r records sharing y, or sharing z, already give at
least r different totals by changing just the Y route
using individual powered passages at that common site.
Thus in the remaining case apply the three-axis order
selection to X and the two successive Y ranges.
Orient X and Y from first to last. With the groups in X
order, if the y ranges decrease, use a tripod in the last
group as a fixed pivot. Its y is before the whole first
group's y range. Take the first track from the beginning
of Y to that y and over the pivot to X, finishing on X.
For the other track use the three-rail count inside the
first group, entering on X and finishing on its z range,
with fixed portions at both ends. It avoids the two
pivot tails. If instead the z ranges decrease, take a pivot
in the first group, using X first and then z through to
the end of Y. The last group supplies the other track,
entering from Y on its y range and finishing on X.
Repetitions within those groups cause no loss by §3.

Suppose both ranges increase. Take one fixed tripod from
each of the first, second, fourth groups, called f,g,k,
respectively, and a moving one j in the third. We have
\[
                x_f<x_g<x_j<x_k,\qquad y_j<y_k<z_f<z_g .
\]
Use each mentioned rung only between the stated two
coordinates. In the first layout use the tracks

* X first to \(x_f\), over to \(z_f\), on to Y last,
* Y first to \(y_j\), over to \(x_j\), on to X last.

In the second layout use the tracks

* X first to \(x_f\), over to \(z_f\), backwards to \(y_k\),
  across to \(x_k\), on to X last,
* Y first to \(y_j\), over to \(x_j\), backwards to \(x_g\),
  across to \(z_g\), on to Y last.

Both are disjoint linkage pairs by the strict displayed
orders. With \(p_j'\) the price from \(y_j\) to \(x_j\),
the only moving terms of the two totals are respectively
\[
                         -x_j+y_j+p_j',\qquad
                          x_j+y_j+p_j'.
\]
Their differences distinguish all the records in the third
group. This proves (3), allowing a small absolute constant
for the bounded initial sizes as \(|A-A|\ge1\).

## 5. Two rails with a powered pair on the repeated side

Use induction on n to prove the second result. Read X
from its specified end. If r records have a common site
among their two Y feet, at least half have their other
tip on one fixed side of that site. When the other tips
are toward the prescribed end, take one pivot from X to
the common point, then a moving powered passage to its
other tip and follow Y to the end. Otherwise go over the
pivot to an extreme other tip, then along Y to the other
tip of the moving record, across it to the common point
and on to the end. The first pivot in this second layout
enters Y at its **other** tip, never the common point.
These are simple and give at least \(r/2-1\) different
prices by the common-point comparison. We can assume
multiplicity below \(n/2000\).

Bin the X sites as in §2, and the \(2n\) Y feet with
ties together, closing each bin upon reaching \(2n/1000\)
and allowing a short final bin. If half the records have
their Y pair in distinct bins, one pair of bins carries a
fixed positive fraction. Use §3 with the two bin intervals
as separate rails, reaching the one toward the prescribed
Y end, and continue along the fixed exterior portion.
Otherwise, keep the records with Y feet in one bin. As
in §2 retain bin pairs with at least \(n/(4\cdot1000^2)\)
records. They carry at least \(n/4\) records altogether,
with the load of any bin below \(3n/1000\). Greedy selection
and the monotone subsequence test give four groups with
disjoint ranges, in order on X and one order on Y, each
of size at least \(\eta n\) after decreasing \(\eta\)
if necessary. Orient Y in their order.

If the specified Y end is last, use the first group by
induction for a first-X to last-Y crossing. Use the last
three on Y with X in (2), taking one arbitrary rung from
X to one of its two Y contacts in each tested tripod.
This gives \(M^2\ge \rho c_0\eta^2 n^2\), as required.

Suppose now the prescribed Y end is first. Use the first
group for two tracks with totals A as in §4. On the last
three groups use B for the length set between the two first
sites. A translate of \(A+B\) is attainable by joining the
two far ends of the linkage to the two ends of the B path.
The three later groups use disjoint ranges and disjoint
interiors from the first group. Also
\[
                              |B|\ge\rho\eta n
\]
by induction, for example on the third group with fixed
initial rail portions.

### The signed estimate in B

Write \(y_i<z_i\) in the current Y order. Scan the third
group by increasing x. If \(y_j\) is strictly below the
largest earlier \(z_f\), use the inversion between the
two rungs \(x_f,z_f\) and \(x_j,y_j\).
The [two-track cancellation](tripod_rails.md#arbitrary-tripods-with-two-x-feet)
gives \(2(x_j+z_f)\) in \(3B-B\) up to a fixed coordinate
shift. Explicitly, the two single crossings have prices
\(x_f+z_f+p_f'\) and \(x_j+y_j+p_j'\), in coordinates from
the first sites. The exchange followed by a fixed closing
crossing of price L in the fourth group has length
\(L-(x_j-x_f+z_f-y_j-p_f'-p_j')\). Add the two single
prices and L and subtract the last length. The signatures
increase strictly.

On the rest of the list the intervals \([y_j,z_j]\)
are ordered and disjoint except possible common endpoints.
Keep alternate ones to get vertex-disjoint intervals.
Their individual changes from the Y price to the powered
passage are nonzero and can be made independently before
the fourth-group closing crossing. This gives
\[
                            |3B-B|\ge\eta n/3 .                \tag{4}
\]

### Two-track induction for A

Use the [displacement selection](tripod_rails.md#a-displacement-selection-keeping-the-two-x-feet)
with the two roles interchanged and with repetitions now
possible on the paired axis. We give the details. Within
the first group or a recursive subproblem rank the two
Y feet of every record and two corresponding consecutive
copies of each X foot. Break ties in Y by decreasing X
rank. For a linearly ordered set of N records there are
\(2N\) ranks on each side. The two Y feet at a record
are distinct. Choose d as the largest absolute displacement
of corresponding ranks. Each pair's Y ranks differ by at
most \(2d+1\), and every Y tie has size at most \(d+1\):
the first and last copies in a tie of size r are reversed
in X and separated there by at least \(r-1\), so
\(2(r-1)\le2d\).

For \(d\ge16\), reverse both orders if necessary to get
a pivot incidence of X rank a and Y rank \(a+d\).
Choose d incidences with X rank above a and Y rank below
\(a+d\), possible by counting ranks. Keep their whole
tripods and the pivot in a block. These tripods lie in
X ranks \([a-1,a+2d+1]\) and Y ranks
\([a-d-1,a+3d+1]\), by the displacement bound and
the consecutive copies. Recurse on records wholly below
\(a-8d-12\) or wholly above \(a+8d+12\) in X rank.
Only \(O(d)\) records were left out of these two recursions.
The rank gaps and tie bound give strict separation of the
three closed ranges on both axes, in order. For \(d<16\)
keep one whole record as a block and similarly clear 200
X ranks to either side of it. This costs \(O(1)\) records.
Undo the reversals on inserting each block. Over the
resulting sequence of ordered blocks the sum of charges,
d for large ones and one for small ones, is at least
\(c_2 n\) for an absolute positive constant.

A large block contains at least \((d-1)/2\) other tripods
with x later than the pivot x and at least one Y end at or
before its pivot Y site. One of three classes has size at
least \(d/10\).

1. Tripods sharing that Y site. Vary the Y track by the
   corresponding power passage, keeping X straight. On
   restricting to one side of the shared site we obtain
   at least half as many different totals, using the
   common-point comparison. This is also true when both
   Y ends repeat.
2. Both Y feet strictly before the pivot Y site. Use
   the pivot's X-to-Y crossing as one track, with its
   X prefix and Y suffix. In the second track use the
   induction hypothesis on these tripods, from their
   first Y to their last X, adding fixed portions to
   reach the block ends. Its rail portions miss the
   pivot's, and the pivot's unused third leaf is never
   visited by that pivot crossing. This gives at least
   \(\rho d/10\) actual totals.
3. The two feet strictly straddle the pivot Y site.
   Use (3) within this class, omitting the pivot.
   The difference of the local total sets has at least
   \(c_1 d/10\) elements. Extend to block ends on the
   two straight tracks.

Every block, including a singleton, admits at least two
totals, by the nonzero change of one Y-to-Y passage.
Different blocks' linkage totals add independently up
to translation because disjoint ranges can be joined
by the two straight tracks in either pairing. In these
counts a Y-to-Y passage never visits the tripod's X
foot. Since a count of at least two contributes at least
half that amount in excess of one, summing the block
estimates yields for positive absolute \(c_3,c_4\)
\[
                      |A|\ge c_3\rho n
                 \quad\hbox{or}\quad |A-A|\ge c_4 n.
\]
When combining difference sets every block has at least
two ordinary choices, hence nontrivial difference also.
In the first case (1) and (4) contradict \(M<\rho n\)
for small enough \(\rho\). In the second use
\(M^2\ge|B||A-A|\). As usual, the finitely many bounded
initial sizes are covered by the single-tripod path.
The constants \(c_i,\eta,\sigma\) can be fixed before
choosing \(\rho\).

## 6. Scope at an ordinary cut

Take two parts X,Y of a path after deletion of one edge.
In each of several disjoint off-path components suppose a
power ear joins two Y sites, and there is a distinct
assigned X site per component. Connect its X foot inside
that component to a first interior hit on the power ear.
This gives just the second statement's tripod, and counts
the components linearly in the ordinary menu even with
unlimited repetition at the two Y tips. Reflect for the
other orientation. At a single cut where the power ear
already joins the assigned foot and a site across the cut,
[the original two-rail bound](power_rail_count.md) suffices.

The proof above does not claim the analogous three-contact
estimate when the two powered tips lie on opposite sides
and the third x shares a rail with one of them. In that
case a within-rail passage need not have a nonzero change.
Nor does this count arbitrary extra assignments separately
inside the same component.

The [local checks](check_repeated_power_tripods.py) and
[receipt](check_repeated_power_tripods.txt) verify the
four-rung disjointness, arithmetic signs and rank bounds
on finite inputs. They are separate from the written
induction and prior additive theorem inputs.
