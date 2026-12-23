# Count each pair at its own scale

Use [the full-component setting](detour_bins.md#components-with-no-contact-loss)
with a path P of length m maximal for its own parity. Make the
same single choice of a cut site q if needed and the same exclusions
of at most Δ+1 components. Then on the remaining full components
every pair of feet on the same side has maximum price at most its
distance on P. For ordinary longest P use a single side, with no
exclusion.

Fix 1/2<α<1. Fix C and 0≤κ<α. For B→∞ count the remaining
full components W satisfying

    B/2 < B_W ≤ B,     f_W ≤ C B^κ,

where f_W is the number of all distinct feet and B_W the largest
pair maximum. The number of components is

    O(m (log B)² B^(−α + (7/9)max(α/2,κ))).                   (1)

In particular, for any fixed

    κ < 9/16,

choose α>16κ/9. Components with f_W≤C B_W^κ and B_W>K touch o(m) sites of P
as K tends to infinity, uniformly in the family. No condition
on the minimum price among all pairs of W is imposed.

## A single scale

We use the [variable loss bound](many_feet.md#a-reserve-tolerating-larger-losses)
and the [physical projection lemma](projection_cycles.md).
In disjoint bins of diameter at most εD suppose we choose a
simple graph of bin pairs, one pair per used W, with each
pair's maximum price in [D,4D) and at most Z sites losing an
incidence in its passage graph. If D→∞ and Z=O(D^(1−δ)) for
some fixed δ>0, its average degree is

    o(max(√D,Z)^(7/9)).                                      (2)

Indeed perform the bit selection from the [simple graph
argument](detour_bins.md#a-simple-graph-on-intervals), keeping
at least half the edges. In the physical union of bins and fixed
shortest passages, each simple cycle uses each ear wholly or
not at all. It has even length by the bit assignment, including
when bins are visited repeatedly. The total of the intervening
bin turns is ≤ε times the sum of the maxima, and every choice
of ear replacements preserves simplicity. For each fixed ρ>0,
a cycle using at least ρ max(√D,Z) ears is thus impossible for D
large. Apply variable loss widening with upper bound 4D, lower
bound D and fixed ε≤μ/2. The passage graphs are proper for such
cycles since the simple projection uses at least three bins.
The physical projection lemma at L=⌈ρ max(√D,Z)⌉, followed by
ρ tending to zero, proves (2).

## Three feet, two scales

Choose the triple guaranteed by [the improved vine theorem](vine_diagonals.md)
for each W. Its three prices are at least c_(Δ,α)(B/2)^α.
They obey the triangle inequalities. To see this, approach a
longest ear between two of the feet from the third foot through W,
stopping at first contact with the ear interior. The two tails
give separate ears whose lengths sum to at least the original
ear length.

Name the feet x,y,z so the smallest price is b_W(x,y). Group
components by the dyadic floors S and R of the smallest and
middle prices. Then

    c' B^α ≤ S ≤ R ≤ B,
    S ≤ b_W(x,y) < 2S,     R ≤ b_W(x,z), b_W(y,z) < 4R.

The last upper bound follows from the triangle inequality.
At least two feet are on the same side, so S≤m. It is possible
that R>m. For each of the three passage graphs the number of loss
sites is at most Z=2+ΔC B^κ. This is O(D^(1−δ)) for D=S and R
with a fixed δ>0 depending only on κ,α. Thus we may use one
fixed dyadic ε=2^(−j) satisfying (2) and ε<1.

Fix S,R. On each side of q, excluding q, partition consecutively
from the left into bins of εS sites with the last possibly shorter.
Use bins of εR sites from the same starts for the coarse partition.
For large B the sizes are integers and each fine bin is contained
in a single coarse bin. The two numbers of bins are O(m/S)
and O(m/R₀), where R₀=min(m,R). Any coarse bin contains O(R₀/S)
fine bins. These facts also cover a lone side with no q.

Write X,Y for the fine bins of x,y, U,V for their respective
coarse bins and J for the coarse bin of z. Then X≠Y and J lies
outside {U,V} by the price lower bounds and the same-side
distance property. U=V is allowed.

## Heavy pairs at both scales

At the fine scale record the unordered pair XY. At the coarse
scale record UJ and VJ, counting a given W just once per bin
pair, including if U=V. Work separately at the two scales even
if their partitions coincide. Call a pair heavy whenever at least
20Δ different W in this group record it at its scale.

At each scale the heavy pairs form a noncrossing simple graph
by the [two and four ear argument](detour_bins.md#counting-triples-even-with-repeated-bin-pairs).
The proof uses the maximum ears, which here cost at least the
scale, and the two gaps in their bins each cost less than the
scale. Even when one W has supplied two possible records at a
coarse pair one chooses just one before the argument. At most
Δ different W can use a given tip.

For each W with at least one light pair choose one light pair and
its actual two feet. Keeping one W per chosen pair at each scale
loses a factor of at most 20Δ. By (2) these W number at most

    O_Δ((m/S) max(√S,Z)^(7/9)).                              (3)

For the coarse term when R≤m use that max(√D,Z)^(7/9)/D
is nonincreasing in the scale D. If R>m, there are only O(1)
coarse pairs, so a light coarse pair costs O_Δ(1), also covered
by (3).

Suppose now all recorded pairs are heavy. Map the fine heavy
graph to the coarse bins by the containment map. Delete loops
and identify repeated edges. This is still noncrossing, since
any two strictly interlacing edges on four different coarse
bins would have strictly interlacing preimages in the fine order.
The union with the coarse heavy graph has O(m/R₀) triangles.
Indeed each graph is outerplanar, so each induced union on h
vertices has at most 4h edges. Peel vertices of degree at most
eight, counting triangles at the first deleted site.

Thus there are O(m/R₀) possible labeled triples U,V,J with
U≠V. When U=V the single heavy coarse edge UJ gives the same
bound. For fixed U,V the fine heavy graph induced on their fine
bins has O(R₀/S) edges, by outerplanarity. Therefore there are
only O(m/S) possible X,Y,J, including both orders of X,Y.

For each fixed X,Y,J there are O_Δ(1) possible W. Classify them
by the three saving parities of their three maximum ears.
In a class of size greater than 3Δ choose two W having all six
tips distinct. At least two of the three comparisons of tip order
within X,Y,J have the same direction. For X,Y this contradicts
the two-ear reversal at scale S. For X,J or Y,J it contradicts
the reversal at scale R, since the order within the fine bin
is also its order within the containing coarse bin. Only one
passage in each W is used. This proves the all-heavy bound
O_Δ(m/S).

## Summing and using the estimate

Bound (3) using S≥c'B^α and Z=O(B^κ+1) and sum over O((log B)²)
choices of S,R. This proves (1). Multiplying by C B^κ leaves
a negative power of B times the logarithmic factor exactly
when κ<9α/16 in the range under consideration. Sum over dyadic
B beyond K. In particular if the excluded or nonfull components
and any other exceptions touch o(m) sites, and all remaining
components have f_W≤C B_W^κ in this range of κ, this gives the
[tight exterior condition and its consequences](detour_bins.md#from-the-number-of-feet-to-the-actual-target).
Indeed at bounded B_W both foot count and component order are
bounded by the same fan and degree argument as there.

This does not control arbitrary components with more feet than
the stated power of their largest price.
