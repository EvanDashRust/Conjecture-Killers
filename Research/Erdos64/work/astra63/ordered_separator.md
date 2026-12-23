# A stronger separator by controlling the two orders

Under the hypotheses and with the **same cleaning** as the
[distant rails theorem](distant_rails.md), the number of disjoint
paths from prefix A to suffix B, at mutual distance at least L≥3,
is at most

    O((1+b/L)^(7/3)).

Here b is the greatest length of a simple s–t path. In fact P need
not be shortest, as long as the two rails have graph distance at
least L. This is a statement after the one cleaning off P, not a
fresh deletion for each pair of rails. The proof is elementary
and uses no dyadic exclusion or degree bound.

## The tips are nearly in the same order from the two outer ends

Truncate disjoint paths to n rungs, interior off both rails.
Orient A from s and B from t. Index the rungs 1,…,n by A order.
Let π(i) be the rank of rung i in B order. Put

    R = 2 + ⌈(8192(1+b/L))^(4/3)⌉.

By [the permutation theorem](permutation_rungs.md) any collection
of at least R rungs between two subrails admits a simple path
between the two ends of a specified subrail using more than 2b/L
whole rungs. This path has length greater than 2b.

For any i the number of j<i with π(j)>π(i) is less than R.
Otherwise apply that theorem on the A prefix strictly before i
and the B portion strictly after π(i), taking the A prefix
as the prescribed subrail. Continue across rung i and back
to t along B. The resulting simple s–t path is too long.
The same argument with A,B exchanged bounds the number of
j>i with π(j)<π(i). Subtract the two counts to obtain

    |i−π(i)| ≤ R.

Work from now on in the original graph as in the distant rails
proof. Write coordinate i at each A tip and π(i) at the matching
B tip. Interpolate on each rail and keep the end tails constant,
as in the ordered case. Give every rung interior the coordinate
of its A tip.

## Additional connections have bounded span

Take a path meeting this ladder exactly at its ends, with its
edges outside the ladder. A single unused edge is allowed.
The difference of its end coordinates is at most K=20R.
Otherwise order those coordinates u<v. From either end lying
inside a rung use the appropriate partial rung to reach a rail.
The two partial rungs, if both needed, are different, and their
rail ends are within R of the prescribed coordinates.

Join the two rail ends inside the ladder, as follows. Let the
rail of the lower end be the top. Between u+3R and u+8R in
A index there are at least R entire rungs with both tips strictly
between u+R and u+10R in their respective rail coordinates.
Use the permutation theorem from the first to the last selected
top tip, allowing the bottom interval from its first to its
last selected tip. Extend at both ends along the top rail.
If the upper end is on the other rail, switch once more on
a rung with A index between u+12R and u+15R, then finish along
the other rail. All joining and closing pieces are disjoint
except at consecutive ends, by the bounds on rank displacement
and since v>u+20R. Thus a physical cycle meeting P at least
twice has length greater than 2b. This contradicts the first
and last P site comparison in the [original argument](distant_rails.md#ordered-rungs).

## Long local returns

At each i, except possibly one, there is a return of length
at least L/2 on one rail, otherwise off both rails, with its
ladder sites within 2K of i. Its sites off the ladder lie in
components incident with that coordinate range. To verify
this take the proof of [local returns](distant_rails.md#a-long-return-to-one-rail-near-each-index).

* If an additional path joins the interior of rung i to that
  of a different rung j, then |i−j|≤K. Going out both subrungs
  to A or both to B gives combined length at least 2L. The B
  tips may cost an extra R in the locality bound.
* Otherwise the component of the interior of rung i off the rails
  has no other rung interior. It can meet the middle interval of P
  for at most one such i. In all other cases its rail contacts
  are within K+R of i by the additional connection estimate.
  Its midpoint fan in the original graph gives the return,
  using distance at least ⌊L/2⌋ to each rail and two different
  tips on the same rail.

Omit indices within 4K of 1 or n. If none remain the claimed
bound already holds. Select a return greedily, discarding indices
within 6K, and repeat. The selected returns have disjoint
coordinate ranges, and cannot share a component off the ladder,
since any two ladder contacts of that component are within K.
Take the cycle formed by the first and last rungs and their two
rail intervals. The B tips of those rungs are within R of
their respective A ranks. Thus every selected return is usable,
and they replace disjoint intervals simultaneously. The resulting
cycle still uses both outer rungs, so it meets P twice and has
length at most 2b. At most 4b/L returns were chosen, giving

    n = O(K(1+b/L)) = O((1+b/L)^(7/3)).

The count includes a possible path along P itself. Apply vertex
Menger allowing deletion of the tips.

## Consequence for exact powers

In the [geodesic partition](geodesic_partition.md) one may now
replace 4/5 by 7/10 throughout and 1/5 by 3/10. Indeed a gap of
order l^(7/10) for a parent of terminal maximum l pays for
O((1+l/l^(7/10))^(7/3))=O(l^(7/10)) separator sites.
The same one-time cleaning and geometric summation apply for
k>32. Thus the quantitative loss for p pieces is at most

    O(b^(7/10)p^(3/10)) + 2^J z.

In [the superlinear exact grid](superlinear_grid.md) this changes
the allowable parameters to

    0≤β<3/20,      20β/3 < θ < 1,
    7β/3 < h < θ/2−β,     h+β < w < θ/2.

The exponent for the first term of the loss is
1+(7β−3h)/10<1, as required. All later uses of a strict margin
and the exact two-edge pairing are unchanged. Use θ₀=(1+20β/3)/2
in the overlap step for a common γ. In particular
for matching parity, any positive r=o(d) gives an actual D−r
terminal path for large d if b≤C d^(1+β) under the same host,
degree, defect and site assumptions.

For the isometric cycle application leave two gaps of
⌈m^(7(1+β)/10)⌉ sites. First delete **one** gap, taking the
component of the remaining cycle path P. Its ends are s,t.
It costs O_Δ(m^(7(1+β)/10)) extra marked sites. Any s–t path
closes along the deleted gap, so b≤C m^(1+β). The two arcs
are the rails of P, separated by the other gap and at distance
at least the gap size by the original isometry. Apply this
separator and delete the second gap, restoring separated rail
vertices with their rail edges as in the [arc proof](isometric_integers.md).
The additional loss, including the fanless cleaning, keeps the
total marks polynomially sublinear. Both arc components have
the required upper bound on terminal maximum by closing with
the complementary original arcs. This proves the same cycle
conclusion for β<3/20.

## A wider range when only a dyadic is needed

There is one more improvement for the D−r target as opposed to
an interval starting at d+o(d). In the same setting assume

    0≤β<3/17,     7β/3 < h < (1−β)/2,     h+β < w < 1−h.

Such h,w exist throughout the displayed range. Keep the same
sections of the partition and the deletion thresholds, including
W=⌈d^w⌉. Write m for their count, Q for the median of their
terminal maxima b_i and U for the sum of those maxima. Then

    m = Θ(d^(1−h)),      W=o(m),       U≥mQ/2,
    U ≥ (2+γ₀)d − o(d).

Take the [2W pairs for the exact adjustment](superlinear_grid.md#pairs-giving-a-two-edge-change)
**only from the lower half**, all with b_i≤Q. This is possible
since only W+1 indices need be left unpaired even in that half.
The cost of the entire reserve in sum of maxima is at most
4WQ=o(U). Still the reserve gives an even interval of width
at least 4W−2 after parity repair. Use all remaining maxima,
pairing odd increments and dropping at most one of size at
most W=o(U). The resulting paths include all lengths of the
original parity in an interval with endpoints

    d+o(U),        U−o(U).

Adding a positive r=o(d) of matching parity gives even lengths.
After division by U the lower endpoint is at most
1/(2+γ₀)+o(1), the upper at least 1−o(1). Therefore a power
of two is attained. A short parity-changing ear still suffices
to treat either parity of r. Remove its conflicting sections
**before** taking the median and defining U, exactly as in the
original parity argument. In the isometric cycle version pool
the separated sections from both arcs before taking the median.
The sum of their chosen changes is realized independently,
leaving the two original gaps in place.

This is a statement about one exact hit for each such r. At
these larger ratios the reserve may cost much more than d.
