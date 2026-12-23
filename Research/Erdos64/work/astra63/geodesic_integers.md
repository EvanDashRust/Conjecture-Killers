# Exact lengths above a geodesic, with polynomial error at the far end

Let G be a connected subgraph of a finite simple 3-connected H.
Use distinct terminals s,t. Write d,b for the shortest and longest
simple s–t lengths in G, in edges, and count by z the vertices of
G missing any incidence of H. Suppose for fixed Δ,C≥1 that

    maximum degree in G ≤ Δ,    b ≤ C d,    z ≤ C d^(4/5).

**Theorem.** There is a constant K=K(Δ,C) such that G realizes
**every** integer of parity d in the following closed interval.

    [ d+K,  R d − K d^(6/7) ]                                    (1)

* One can take R=17/16 with no cycle exclusion or order hypothesis.
  This part is elementary.
* One can take R=2 for dyadic-free G of order below the
  [one-defect minimum](terminal_comparison.md) N, possibly infinite.
  This uses the computer-assisted [site estimate](site_deficit.md).
  More generally it suffices to impose that estimate on the connected
  sections used below. For d large they are all proper subgraphs,
  so in particular order **at most** N suffices for dyadic-free G.

All closures and substitutions below are on simple paths. A shortest
path can be chosen first. The new paths preserve its portions outside
disjoint intervals, but need not preserve individual vertices in them.
There is no assertion at the opposite parity.

## A local test with no length cutoff

In any one connected section F as above, temporarily write d for
its geodesic length and z for its marks, including all lost sites.
If d>5z+1 then the gcd of all terminal length differences divides two.

Indeed let the geodesic be P. An internal unmarked site has an
off-path neighbor, since the geodesic has no chord. In a component
W off P list its different contacts along P. Suppose a contact y
is not an extreme in this list and has a neighbor w in W admitting
a fan of three paths to P as in [the separator proof](distant_rails.md).
Take two arms avoiding y and ending on different sites of P. If both
tips are on one side of y, approach the fan from a W contact on
the opposite side by a path through W. At the first hit of an arm
replace its tail by that approach, or replace either arm if w
was hit first. We now have two arms out of w to x<y<u on P, of
lengths a,c, disjoint except at w and meeting P only at their
respective tips. The y arm is the actual edge yw.
For l=y−x and r=u−y the four lengths

    l+r,    a+1+r,    l+1+c,    a+c

replace the same interval, with the rest of P unchanged.
The middle two sum to two more than the other two, proving the
test. This is the [unit middle arm identity](middle_fan_or_crossings.md).

If there is no such y,w, the sites of P with any off-path neighbor
without a fan number at most 2z by the cleaning proof. Any W with
at most two contacts contains a mark by 3-connectivity of H.
All its contacts, over such W, number at most 2z. A W with at least
three contacts but no middle witness has at least one neighbor
without a fan and hence contains a mark. To justify this last count
without overcharging, for a fanless w use the component containing
it after removing at most two vertices separating w from P.
These vertices may be on or off P.
This subset of W must contain a mark. Thus **all** W with at most
two contacts or with a missing fan at a middle contact number at
most z together. Their extreme contacts cost at most 2z in total.
Adding the z marked sites on P itself and the at most 2z sites
neighboring a fanless vertex accounts for at most 5z internal sites.
This proves the test. Only the long d case was needed.

## A short initial interval growing linearly

Under the theorem's hypotheses there is a constant A=A(Δ,C)
such that every **even increment** in [A,d/40] over d is
realized for large d. Here the elementary bound is enough.
Apply the [bounded partition](geodesic_partition.md) with η=1/100
and m=100. Each retained section of length d_i and maximum b_i
has z_i≤d_i/100 and b_i≤W for fixed W. Its menu of increments
contains 0, has gcd one or two by the local test, and maximum

    b_i−d_i ≥ (d_i−2z_i−1)/16 ≥ d_i/20

by the [elementary spread estimate](rail_spread.md). Its terminal
paths concatenate independently, using P unchanged elsewhere.

Here is a direct bounded sum argument. Each of at most 2^(W+1)
types of menu which occurs sufficiently many times gives all even
sums from a bounded threshold to within a bounded distance of its
total maximum. To see this divide by its gcd, write h for its new
maximum, and represent every residue modulo h as a nonnegative
sum of at most h−1 entries. A shortest walk from 0 to the residue
in the finite group has no repeated vertices, and all residues
are generated. The representative sum is at most h(h−1). With n
copies one can add up to n−(h−1) copies of h and pad with zeros.
This gives the stated interval after scaling back, taking the even
terms. Discard types occurring only boundedly many times, using
zero there. The sum of step-two intervals is a step-two interval,
and all losses here are bounded solely in terms of W. The sum of
the available maxima before these bounded losses is at least
0.99 d/20. This proves the initial assertion, increasing A if
necessary. This argument needs no dyadic exclusion.

## Keeping a reserve for all the larger choices

Apply (2) of [the quantitative partition](geodesic_partition.md)
with k=64, choosing p=64^J of order d^(2/7). Put M=(d+1)/p,
of order d^(5/7), and E=d^(6/7). The disjoint sections satisfy

    d_i≤M,   Σ d_i ≥ d−O(E),    Σ b_i ≤ C d,    Σ z_i=O(E).

Indeed b^(4/5) p^(1/5)=O(E), and 2^J z=O(d^(4/5+1/21))=O(E).
The constants implicit here depend only on Δ,C.

A positive fraction of p sections have simultaneously

    d_i≥M/2,    b_i≤C' d_i,    z_i≤C' d_i^(4/5)

for some fixed C'=C'(Δ,C). The total possible length pM is d+1,
so only O(E/M)=o(p) can fail the first test, counting missing
sections too. For the other two use the sums above and
p M^(4/5) of order E, taking C' large. On any of these sections
the initial assertion gives all even increments from a **common
constant** A' up to d_i/40. Increase A' to a positive even number.
For large d the upper endpoints rounded down to even exceed 2A'.

Choose enough such sections to give, after summing their rounded
upper endpoints, at least 4E. This takes O(E/M)=o(p) sections,
of total geodesic length O(E). Their combined menu covers every
even increment from A' through that sum. Indeed one may use zero
in any section. The interval from the previous sections already
reaches 2A', where its translated sum with the next interval
starts. This explains why no growing loss occurs at the near end.

## The rest of the route

Keep P unchanged on all other sections with b_i>E. Their total
geodesic length is at most M C d/E=O(E). The remaining sections,
excluding the reserve, have Σ d_i ≥ d−O(E). In each the longest
path gives an increment h_i=b_i−d_i with 0≤h_i≤E. For R=17/16
the elementary spread estimate gives

    h_i ≥ (R−1)d_i − O(z_i+1).

For R=2 the [site estimate](site_deficit.md) gives this inequality
as well, because the total deficiency there is at most 3z_i.
Every such F_i has strictly smaller order than G for large d,
since it omits part of P. Summing gives total increments at least
(R−1)d−O(E). Pair the odd increments, losing at most E by
discarding one, and keep even increments singly. These independent
even choices have size at most 2E each. Each can be added or
omitted, extending the reserve interval by its value without a
gap on the even grid. Concatenation is physical by the partition.
This proves (1) for large d, and increasing K makes the interval
empty for the bounded remaining d.

## What is still missing

If a disjoint physical return of length r closes all these paths
and r+d is even, a dyadic in [d+r+K, R d+r−K d^(6/7)] now gives
an actual dyadic cycle. For R=2 and bounded r this forces d to be
within O(d^(6/7)) of a power in a dyadic-free host, with only a
constant allowance on the side immediately **below** a power.
This follows by taking the least power at least d+r+K and dividing
by two if it exceeds the upper endpoint. The interval by itself
cannot exclude that narrow range. Nor does it address unbounded
detour ratios, unbounded maximum degree or the opposite parity.
