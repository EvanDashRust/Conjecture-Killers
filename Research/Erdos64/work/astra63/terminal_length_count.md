# A polynomial number of physical lengths at prescribed terminals

Let G be a finite simple dyadic-free graph of order below the
[one-defect minimum](terminal_comparison.md), with distinct connected
terminals s,t and z sites of degree below three. Let k be the
number of different simple s–t path lengths and m the greatest one.
No maximum degree, connectivity beyond the terminals, or linear
path-to-order assumption is made. Then

    m ≤ 1 + z + (k+1) [ z + k³(1+⌊log₂ m⌋) ].                    (1)

In particular for bounded z the number is Ω((m/log(2m))^(1/4)).
At a least obstruction this applies simultaneously to all terminal
pairs after deletion of the specified defect or any site in the
cubic case. In (1) we only use the order comparison once per
exterior component. The proof is elementary and does not use
the computer-assisted detour estimate. See also the different
[unprescribed weighted cycle count](weighted_circumference_count.md).

## One component cannot take too many positions

Use a longest path P with positions 0,...,m. An ear on P either
is a chord, treated separately, or joins two different feet of a
component W of G−P with all its internal vertices in W. Each ear of
price p (its length) and span S gives an attainable saving S−p≥0.

If W has f≥2 distinct feet, make the leaves of a tree in W with
pendant contact edges be those feet. Use one edge per foot and
prune. List the feet in increasing order. The f−1 savings from
the first to each of the others using the tree are strictly
increasing. Indeed for three successive relevant leaves a<b<c
with a the first, the saving at c equals the saving at b plus the
nonnegative saving between b,c, plus twice the distance of b to
the tree path from a to c. This last distance is positive.
Thus f≤k+1, including at components with deficiencies.

## A strictly positive saving at a power price

At most z components W contain a deficient site. Every other
component has at least two distinct feet, since with only one
we could include its sole attachment and remove it again if a
leaf, giving a smaller one-defect graph. A full component with
no foot is likewise forbidden. If one of its vertices sees two
different feet, use the two-edge ear. Otherwise replace all feet
by one new site joined to their neighbors in W. All W degrees
are retained. The new site has degree at least two. This graph
has order at most |G|−1, so it contains a dyadic cycle. That
cycle uses the new site and opens to an ear between distinct
feet. If both restored feet were the same, the original graph
would already have the cycle. Thus choose one ear of power price
p for each full W. For each chord choose that chord, with p=1.

The saving σ=S−p is strictly positive. For p≥2 equality would
give a simple dyadic cycle of length 2p with the P interval,
and for p=1 a chord has span at least two. These chosen ears
are internally disjoint, without any condition on shared tips.

## Counting intervals of fixed price and fixed saving

Fix p and σ. All chosen intervals in the group have length
S=p+σ and distinct left endpoints. Indeed repeated endpoints
would give a repeated chord or two private paths of equal
power price forming a dyadic. Disjoint closed intervals in
one group number at most k−1, since switching them successively
realizes all the distinct savings from zero to their number
times σ in steps σ. Stab the intervals at at most k−1 points
by greedily taking the first right endpoint and removing all
intervals containing it. The intervals providing those endpoints
are disjoint.

For all intervals at a given point fix the leftmost one [a,b].
Any other is [a+j,b+j] for 0<j≤S. Use the two ears and reverse
the overlap on P, allowing a zero overlap when j=S. The saving
is 2j−2p. This is a simple s–t path also at zero overlap, when
the common tip is visited once. These values are strictly
increasing in j and hence there are at most k other intervals.
Thus at most (k−1)(k+1)≤k² members are in the group.

There are at most k savings and at most 1+⌊log₂ m⌋ different
powers. Every internal site of P except possibly z sites has
a chord or a neighbor in an exterior component. Count all the
feet, allowing overcounting. This gives (1).

## Parity and exactness

The selected prices are powers, but the *terminal lengths* need
not be powers or even of constant parity. The interlacing count
does use lengths of a common parity with m. Formula (1) bounds
cardinality, without asserting a short additive gap or a long
interval. In particular it does not imply a dyadic after restoring
the two edges of the deleted root.
