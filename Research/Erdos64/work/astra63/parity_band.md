# A prescribed parity cannot live in a narrow band

Use finite simple dyadic-free graphs G below the
[one-defect minimum](terminal_comparison.md) N. Let P be a longest
simple s–t path of some prescribed attainable parity, with m edges,
for distinct s,t. Let z count all vertices of degree below three.
Let h be the maximum **even saving** from P, the difference between
the longest and shortest s–t lengths in this parity. Other lengths
may exceed m.

**Spread.** There is no sequence with m→∞, z+h=o(m) and the following
property on P.

    The sum of degrees on any o(m) of its sites is o(m).          (UI)

In particular with degrees at most Δ on P,

    m = O_Δ(1+z+h).

**Gap beyond a band.** With degrees at most Δ on P, for any integers
0≤a≤g≤m such that no even saving lies in (a,g],

    g = O_Δ( z + sqrt((a+1)(m+1)) ).                             (1)

With just (UI), z=o(m) and a=o(m), one necessarily has g=o(m).
Thus zero is nonisolated in every Hausdorff limit of the sets of
even savings divided by m. At fixed Δ,z the i-th distinct positive
even saving from P is O_{Δ,i}(m^(1−2^(−i))) for each fixed i, for m
sufficiently large. These bounds apply all the way to the terminal
graphs obtained by deletion at N. They do not give an exact saving
of two or ensure that an available dyadic path is a parity maximum.

The proof uses the computer-assisted [site inequality](site_deficit.md)
and the [long-path packing theorem](no_lines.md), with ineffective
constants. No order ratio assumption or degree cap off P is imposed.

## Large odd changes go through two cuts

Suppose the sequence in Spread exists. Write Δ_m for the maximum
degree on P. By (UI) it is o(m), and the total degree on P is O(m).
For the latter, if the average grew without bound on a subsequence
one could take the largest degrees on a vanishing fraction of
sites with total at least m.

Use the connections, feet, ears and colors of the
[band separator](gap_below_band.md#separator-with-a-band-of-errors).
A single connection has at most h+4 feet on P by its leaf argument
with g=m. All ear savings outside [0,h] are odd. For the family
above h, disjoint closed spans in different connections are impossible
by switching both, which would give even saving greater than h.
Likewise for the family below zero. In either family, if all spans
intersect pairwise take a common point on P. Otherwise take two
disjoint spans. They are in one connection, which we remove at
cost o(m) covered sites. All remaining spans of that family must
meet both, hence have a common point as well. Ignore empty families.

Make the at most two common points singleton sectors, taking the
intervening and end runs as other sectors, at most five in all.
For every remaining connection, every ear within a sector has
saving in [0,h] **without a parity restriction**.

## Paying for nonexact groups

For each connection in each sector where it has f≥2 different feet,
let S be the distance between the first and last. Let r be the
largest saving for an ear between these extremes. The leaf argument
now needs no colors, and gives

    2(f−2) ≤ r ≤ h.

A group with r=0 thus has just two feet and all its passages are
exact (length equal to their separation). For positive r we have
f≤(5/2)r. We claim the **sum of f** over groups with r>0 is o(m).

For a chord S=r+1. For a component
W keep it with the two extreme feet of this group and their
incidences, with no spine edge. The maximum passage is at most S,
the minimum S−r. Write e_W for the number of edges joining W to
P, counting multiplicity, and z_W for deficient sites of G in W.
The deficit k costs at most 2+e_W+3z_W, since the two ends each
have an incidence. The site inequality gives

    S ≤ 2r−1 + (3/2)(2+e_W+3z_W).

To justify summation when r is large, fix any ε in (0,1/4).
For the groups with r<ε S, the term 2r is absorbed on the left.
Their total S is O(m) **uniformly** in ε, as the sum of e_W
is O(m), the sum of z_W is at most z and the sector count is
bounded. Chords give S≤2r so never occur in this part. This
bounded sum is needed only for these groups.

For r≥ε S take one sector and a disjoint family of these closed
hulls. Their attaining ears can all be used simultaneously,
since the connections are different within this sector. Their
total saving is ≤2h. Indeed an even total is at most h, and
for an odd total we can omit one odd contribution of size ≤h.
Select greedily in nonincreasing order of S, rejecting intersecting
intervals. The union of all these hulls lies within the threefold
dilates of selected ones. Hence only O(h/ε) sites are in their
union, using S≥1. Their total f is o(m) by (UI), since a foot
for each connection needs a separate incidence. The groups
with 0<r<ε S have total f at most O(ε m), uniformly as shown
above. Send ε down to zero to prove the claim.

Remove all connections with a positive-r group. Their other
groups have at most two feet each, so all removed connections
together cover o(m) sites. Now remove all deficient exterior
components, of which there are at most z, at cost o(m) sites.
Every remaining component is full, with at most two feet per
sector, exact within each double group. It cannot have just
one foot by pruning the attachment below N. It cannot have
just two feet both in one sector. Indeed a common inward neighbor
gives price two, which cannot be exact by square exclusion.
Otherwise identify the two feet retaining their incidences to
W, forcing a dyadic through the merger by N. It opens to a power
price p between the two feet, and exactness would make a cycle
of length 2p. A chord in one sector also was already removed.

## Three or more sectors

All connections still meeting at least three sectors together
cover o(m) sites. Fix three sectors and one tip per sector for each
such connection. Take a maximal subfamily separated by more than
10(h+1) in each coordinate. Its size is bounded. To see this,
choose an ear for each of the three pairs within each connection
and fix the three colors by losing a factor of at most eight.
For any sector pair a strict increasing chain has size at most
three by the two-ear identity of the band separator. The saving
is even and at most h automatically, since it is realized.
Record at each triple the three ranks of chains ending there.
Between two triples some two coordinates compare in the same
direction. Thus the ranks distinguish triples and there are
at most 27 for these fixed colors. By maximality every connection
has a tip in one of boundedly many neighborhoods of size O(h+1).
By (UI) this costs o(m) connections, each of boundedly many feet.

## Two sectors

Use the [exact-passage analysis](square_root_gap.md#exact-passages).
For each remaining component W there are exactly two groups,
of one or two feet each, with a double group having all its
passages exact of length at least three. Two conclusions used
here are recalled to clarify multiplicities.

* For a double group let Y be the union of passages between
  its feet through W. Its internal bivalents each need a separate
  exit to the opposite group, directly or through a component
  off the chain. The equal-length bound gives at most 3e_W
  internal vertices in Y. For two double groups the two unions
  meet and cover W. If |W|>6e_W then W has a singleton group,
  and in the double-single case it extends outside Y.
* In that latter double-single case an exterior component off
  Y with its attachment in Y and the singleton foot as terminals
  is an ordinary two-pole, having both parities of prices within
  five of zero or some power of two. Use a prefix in Y to its
  attachment. For two singleton groups apply the same comparison
  directly in W. The [price proof](square_root_gap.md#removing-large-prices-without-charging-their-total-volume)
  uses no assumption on the savings for cross pairs.

Consequently for any W not covered by the order bound, **each
foot** is an endpoint of an ear between the groups with even
saving and price within 6Δ_m+5 of zero or a power. The double
prefix is this short because Y has at most 3 times the total
incidences at the opposite feet internally. Its span is within
B=h+6Δ_m+6=o(m) of the same list.

For fixed sectors and a fixed window of spans of width 2B, only
O(B) distinct tips occur among those ears. Choose a maximal
selection with first tips spaced by more than 20B. The other
tips strictly increase, with separation greater than 10(h+1).
No two of the selected pairs use the same connection, since
that would require two distinct tips in each of two groups
one of which is a singleton. The two-ear test gives at most
three selected pairs. All first tips thus lie in three intervals
of length O(B), and so do the second tips since the span window
has width 2B. Merge all the powers ≤B and zero into a single
window of comparable width, enlarging the spacing constant as
needed. There are O(1+log(m/B)) windows altogether, so they
account for o(m) sites. Discard all components above the order
bound.

## Why linear total order now suffices

Keep P, the remaining chords and the remaining components with
all their incidences. This is a physical subgraph J of order
O(m), since the sum of e_W is O(m). All but o(m) sites on P
have degree at least three and every site off P does. Each
remaining connection has feet in two different sectors. Every
foot is on a cycle using an edge of P between successive sectors,
by taking an ear to the opposite group and closing on P.

In fact each entire connection belongs to such a nonbridge block,
including all its edges. For a component W all its feet and
their contact edges belong to that block, since every contact
edge can start such a cross ear, and all these cycles contain
the same intersector edge. Any component left outside the block
can touch it only at one vertex. If it contains a site of W
it has only sites of W off the block in the part entered through
W, since all W contacts are already in the block. Equivalently
a component of W minus this block has only one possible attachment
in all of J. This is excluded by the full-degree comparison at N.
Thus J has at most four nonbridge blocks. Each contains a contiguous
part of P, since a path leaving a block cannot reenter at another
site. Except at the two ends of this part and at sites deficient
in J, vertices of the block have degree at least three inside it.
Indeed an incidence leaving the block at an internal P site
through a connection would put at least one of its two P edges
on that other block's cycle. A site off P keeps all incidences.

Some block therefore contains Ω(m) consecutive vertices of P.
It is 2-connected, has order O(m) and only o(m) bivalents. Both
local tests of [no linear packing](no_lines.md) hold eventually
through every fixed order. The first follows by m<N and the
second by the [two-edge margin and gcd](two_link_sites.md#the-density-bound-on-each-cycle)
for pieces below N. The theorem forbids such a path, a contradiction.
This proves Spread.

## From Spread to gaps

If (1) fails with unbounded ratio for some fixed Δ, apply the
[band separator](gap_below_band.md#separator-with-a-band-of-errors)
with h there equal to a here, and the specified parity. Take the
exempt fraction to zero sufficiently slowly along a subsequence.
More explicitly, for each fixed j choose the constants there so
that the exempt fraction is ≤1/j. For sufficiently late examples
the resulting interval has L≥c_j g sites, with z+a=o(L)
and (1+Δ) times the mark count o(L), for c_j>0 depending only
on j. Choose an example with each error ≤L/j and L≥j+2.
In its retained graph the spine replacement parity has maximum
L−1 and spread ≤a. Only o(L) vertices have degree below three.
This contradicts Spread.

For g≥δm with δ>0 fixed, a+z=o(m) and (UI), modify the
diagonal to keep L=Ω(m), so that (UI) transfers. Choose
w=⌊g/j⌋ for j tending to infinity sufficiently slowly that
w→∞ and even the marks over **all** pairs that are not large
number o(m), possible since their number of sites is O_δ(j²(a+1)).
Let b=⌊j/2⌋. If on a subsequence there is a large pair at
difference between ηj and b for some fixed η>0, take the interval
including its two bins and exempt just these bins. No pair from
an interior bin to the outside is large. Otherwise the largest
difference ≤b of any large pair is o(j), taking zero if none.
Take b full bins strictly inside a shortest large pair of difference
>b, or b arbitrary full bins if none. Exempt at each end as many
bins as the largest difference ≤b just defined. No nonexempt bin
now makes a large pair to the outside by the same minimum and
noninterlacing argument. Either way L=Ω(m), L≤g eventually,
with o(m) exempt sites. This proves the gap assertion.

The Hausdorff and fixed-rank consequences follow by the
[same argument](gap_below_band.md#applying-the-comparison-for-ordinary-lengths)
on the even savings only. All comparisons concern individual
simple paths with fixed endpoints.
