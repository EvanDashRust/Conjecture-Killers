# Exact lengths with a polynomial allowance on the detour

Use the [strict margin hypotheses](geodesic_margin.md) for G in a
3-connected host H. In particular the degree bound applies to G,
z≤C d^(1−δ) sites of G miss H incidences and the site comparison
is required in all proper connected subgraphs omitting a vertex.
The latter condition follows at order ≤N with computer-assisted
dependencies. All constants below are ineffective.

**Theorem.** Fix 0≤β<1/10 and assume b≤C d^(1+β), where d,b
are shortest and longest simple s–t lengths. For some γ>0,
for all large d there are simple s–t paths of **every integer
length of parity d** in

    [d+o(d), (2+γ)d].                                        (1)

Here o(d) can be replaced by O(d^θ) for any fixed 10β<θ<1.
If β=0 it can even be replaced by a constant.
If there is an ear of a geodesic whose length is o(d) and of
parity different from its index span, both parities are attainable
in (1) with a possibly larger o(d) loss. Decrease γ if necessary.

Thus for every positive r=o(d) with r+d even there is an **actual**
s–t length D−r for a power D≥4. The same holds for either parity
of r in the extra ear case. A disjoint return of length r closes
the simple cycle. There is no assertion of a short parity-changing
ear or of a bound of this order on b in general.

## Many disjoint sections

Take parameters

    4β < h < θ/2 − β,       β+h < w < θ/2.

We use the [quantitative partition, formula (2)](geodesic_partition.md#quantitative-loss)
with branching factor k>32 large enough that log_k 2<δ/2, and
p=k^J comparable with d^(1−h). Take M=(d+1)/p of order d^h.
For some ρ>0 the disjoint sections satisfy

    d_i≤M,   Σ b_i ≤ b,   d−Σ d_i + Σ z_i = O(d^(1−ρ)).

Indeed b^(4/5)p^(1/5)=O(d^(1+(4β−h)/5)) and 2^J z=O(d^(1−δ/2)).
Here d_i is the interval length, b_i the terminal maximum, z_i
the local count of sites missing incidences.

Discard sections of length <M/2. Their total length is o(d)
since pM=d+1 and the sum of the deficits from M, including
missing sections, is o(d). Discard also z_i>d_i^(1−σ) for
any fixed 0<σ<min(1,ρ/h), losing O(M^σ d^(1−ρ))=o(d).
Finally discard sections with b_i>W=⌈d^w⌉, at cost at most
Mb/W=o(d). The retained sections have total length d−o(d)
and number of order d^(1−h). Since d_i→∞ uniformly, the
strict margin gives, with a common γ₀>0,

    b_i ≥ (2+γ₀)d_i.

Every retained section meets the hypotheses with exponent σ,
the same Δ, and the same host H. The disjointness makes every
choice below a substitution on the original geodesic.

## Pairs giving a two-edge change

The [unit middle arm calculation](geodesic_integers.md#a-local-test-with-no-length-cutoff)
gives in each section a menu of **increments** over d_i including

    0, A_i, B_i, C_i,       A_i+B_i=C_i+2,

all between 0 and W. The calculation gives the actual four
choices since d_i>5z_i+1. Some may coincide.

Pair indices having the same A_i, leaving at most W+1 unpaired.
Take 2W pairs, possible since 1−h>w. In a pair i,j one can
use C_i and zero, or B_i and A_j. The second total exceeds
the first by exactly two. Thus these pairs yield all increments

    E, E+2, ..., E+4W,       0≤E≤2W².

Unused sections are still independent. If E is odd one selected
C_i is odd. Keep that pair at zero instead. The initial value
is now even, the width at least 4W−2. The cost in both geodesic
length and maximum length of all selected sections is O(W²)=o(d).
No supposition about disjoint paths within a section is used.

On the remaining sections take the maximum increments b_i−d_i.
Pair odd increments, discarding at most one, and keep even ones
singly. These independent even changes of at most 2W can each
be taken or omitted. They extend the preceding even interval
without gaps. Their sum is at least (1+γ₀)d−o(d). This proves
(1), since E=O(d^(2w)) and 2w<θ. For a single γ, first fix θ₀=(1+10β)/2 and use
its far endpoint. For any other fixed θ the new interval with
its own γ still reaches 2d and overlaps this first one in the
same parity. The union keeps the first γ.

## Bounded ratio refinement

When b≤Cd one can use bounded sections directly. Take k as
before and J maximal with M=(d+1)/p≥L, for a large constant L.
Then L≤M<kL. The missing length and total marks are at most

    O(d L^(−1/5))+o(d).

Keep d_i≥M/2 and z_i≤d_i^(9/10), losing O(d L^(−1/10))+o(d)
in length by the same estimates. Apply the strict margin with
exponent 1/10 and fixed coefficient one for the mark bound.
Choose L large enough both for its length threshold and for
the relative losses to be small compared with its fixed γ₀.
Drop b_i>W at further cost ≤kLCd/W, for a sufficiently large
constant W. The total maximal increments are still at least
(1+γ₀/2)d. Now the pairing argument costs just O_W(1) at
either end. This proves the bounded ratio assertion.

## Changing parity once

If a parity-changing ear of length l=o(d) is available, fix
it and keep out all sections touching its interior or its
closed span. In either proof this costs only o(d) total
geodesic length. Indeed any P site of a retained section has
a route within the section of length at most W to any site on
a terminal path through it, up to an immaterial factor of two.
First trim to the union of section terminal paths, which keeps
all menus unchanged. By isometry the indices of a conflicting
section then lie within l+2W of an ear tip, including the case
of touching the span. As l+W=o(d) the claim follows. Apply
the same construction elsewhere, shifting the baseline by
the odd difference between the ear length and its span.

One can likewise protect any one specified edge on the geodesic
in the original parity, discarding the section containing it.
The argument makes no inference from two different separately
attained paths to their simultaneous availability.

## Isometric cycles

Suppose instead that G has an isometric cycle of length m→∞,
z≤C m^(1−δ), and circumference ≤C m^(1+β), with the same degree,
host, dyadic exclusion and site hypotheses. Separate its opposite
arcs as in [the cycle proof](isometric_integers.md), now with
r=⌈m^(4(1+β)/5)⌉. The separator size is O(r+z), still polynomially
sublinear, by the same ordered-rung count. Both arc components
have distance m/2−o(m) and terminal maximum ≤C m^(1+β), by
closing with the complementary original arc. Use (1) in both.
The independent choices with the two original gaps give all
lengths of parity m in

    [m+o(m), (2+γ')m]

for some γ'>0. In particular **no such even cycle can occur**
for large m, since the interval contains a power of two.
If m is odd the same contradiction follows with an ear of
length o(m) differing in parity from its shorter circular span.
Center one arc on that span. As in the parity argument discard
all choosing sections touching the ear or its span, using the
original circular isometry to bound the cost by o(m). This
applies on both arcs. Use the ear itself in the original graph
with the resulting choices, whether or not it survived the
separation. No existence of a large isometric cycle is asserted.
