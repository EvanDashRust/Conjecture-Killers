# Sparse links between different cycles at all length ratios

**Written proof, 22 December 2026.** This extends the scope of the
[comparable-size estimate](perimeter_scale_dispersion.md) by changing
the objective. No degree, girth or dyadic hypothesis is needed.

Let L ≥ 3, and in a finite simple graph choose any vertex-disjoint
cycle packing maximizing the sum over its cycles of

    f(x) = max(0, x − a x^(2/3)),    a = L^(1/3),

where x counts actual edges. Keep only cycles of length at least L,
called rims. Write m for their total order. Let E be a family of
vertex-disjoint simple paths joining **different** rims, with all
internal vertices outside the union. A path can be a single edge.

**Theorem.** There is an absolute C such that

    |E| ≤ C m L^(−1/4).

For the links whose shorter rim has length in [V,2V), V ≥ L, the
bound is C m L^(−1/6) V^(−1/12). There is no restriction on the
longer rim or on the lengths or order of the links. The packing
covers at least half of the maximum order coverable by cycles of
length ≥ 8L, by direct comparison of the scores.

## The exchange

Color some rims red, the others blue. Use only links from a red
rim in [V,2V) to a blue rim of length at least V. Write D = a V^(2/3)
and h = floor(D/64). Assume D ≥ 128. If D < 128 then L and V are bounded
and |E| ≤ m/2 suffices with an absolute constant.
Partition each of these rims into consecutive bins of at most h sites,
using at most 2x/h bins on a rim of length x. Thus their widths in
edges are at most D/64.

At most one link can run between any red bin and any blue bin. Indeed,
two would join the complementary arcs, omitting the two intervals
within the bins, into one simple cycle. Write x ≤ y for the rim lengths.
The reduction in the penalty, before the omission, is at least D/3
since

    (y+x)^(2/3) − y^(2/3) ≤ (2/3)x y^(−1/3) ≤ (2/3)x^(2/3).

The omission costs at most 2D/64 as f is nondecreasing and 1-Lipschitz.
The actual link lengths can only help.

Select k different red rims with two links from a single bin of
each. The two blue destinations for one red rim are different bins.
Suppose the selected tips occupy b blue bins and the count in each
is even. We show that for k > 0

    b > 2^(−15) k (kV/m)^2.                                      (1)

Take on every selected red rim the complementary arc outside the
interval between its two tips. On each touched blue rim keep the
alternating arcs that omit intervals between tips 1 and 2, 3 and 4,
and so forth within each bin in its own order. These instructions
are consistent around the rim by evenness in each bin. There is one
retained exterior arc from the last tip of each occupied bin to the
first tip of the next occupied bin, including the wraparound for a
sole bin. All other retained arcs on blue rims lie inside those bins.

Join with the selected links. This gives simple, vertex-disjoint
cycles since each retained vertex has degree two and tips and
interiors are private. Every new cycle uses at least one red arc.
A new cycle with just one red arc uses a blue arc between different
bins, necessarily one of the b exterior arcs. Thus for the number t
of new cycles,

    t ≤ (k+b)/2.

For a lower bound on their total score ignore the positive lengths of
all links and the interior blue arcs. The red arcs retained cost at
most kD/64 in lost length from the red total. The exterior blue arcs
alone retain all but at most bD/64 of the touched blue total, since
only the intervals from first to last selected tip in each occupied
bin are missing. For a new cycle of length z with counted portion y,

    f(z) ≥ f(y) ≥ y − a y^(2/3),

even when the length is below L and the cycle may be discarded. Subadditivity of
the power permits charging the red contribution separately, using
the original red lengths grouped by new cycle. The two-summand
inequality above, starting with a largest red summand in each group,
saves at least (k−t)D/3 of the original red penalties. The charge for
all exterior blue arcs is at most a b^(1/3) m^(2/3) by concavity.
We can ignore all the old blue penalties. The net gain is at least

    (k−b)D/6 − (k+b)D/64 − a b^(1/3) m^(2/3).

If (1) fails, then b ≤ k/2^15 and the last term costs at most kD/32.
The gain is strictly positive, contradicting optimality. In particular
nothing in this argument infers one long cycle from a disconnected
selection.

## Sampling the target bins

Write δm for the number of links in the band, orienting from the
shorter rim with any fixed tie rule. Assume δ > 0. Independent fair
colors retain at least δm/4 red-to-blue links in some coloring.
Discard red rims with fewer than δV/8 retained links. At most m/V
red rims were eligible, so δm/8 links remain. There are at least
δm/(16V) remaining red rims by the distinct-tip condition. On each
one fix a single bin with at least d = δh/32 links. This is possible
as it has at most 4V/h bins. Those links all go to distinct blue
bins by the two-link exchange.

If d < 8 the claimed band bound already holds since h ≥ D/128 for
L large and D^2 ≥ V. Otherwise sample every blue bin independently
with probability p = 8/d. For each red bin fixed above the number
of sampled destinations has mean μ ≥ 8 and variance ≤ μ. The
probability of at most one destination is ≤ μ/(μ−1)^2 ≤ 8/49.
By Markov's inequality on the number of failures and on the
number of sampled bins, there is a sample giving at least

    k0 ≥ δm/(32V)

successful red rims and at most B = 8pm/h sampled bins. Indeed the
probabilities of losing over half the red rims and of exceeding B
sum to at most 16/49 + 1/4.

For each success take any two links to the sample in its fixed bin.
Each pair is an edge of a multigraph on the sampled blue bins.
By removing at most B edges we make all degrees even. In each
component take a spanning tree and process leaves towards the root,
deleting a parent edge exactly when needed to correct odd degree.
The final root is even by parity. This leaves k ≥ k0−B red rims,
with at most B occupied blue bins.

If B ≤ 2^(−15) (δm/(64V)) (δ/64)^2, we have k ≥ δm/(64V) > 0
and (1) is violated. Thus B exceeds that expression. Substituting
B = 2048m/(δh²) gives

    δ^4 = O(V/h²) = O(L^(−2/3) V^(−1/3)).

This proves the band estimate. Sum over V = L, 2L, 4L, ... by the
converging geometric series. All constants are absolute.

## What this changes for Erdős 64

In the [bounded-degree access setting](maximal_perimeter_switches.md),
fix the maximum degree bound and t ≥ 1. In a sufficiently large
one-defect minimum H the selected packing is nonempty for every
sufficiently large *fixed* L. Indeed H is 2-connected, and bounded
circumference and degree bound its order. Access gives cm private
returns with a step-two menu of t+1 lengths, for c independent of L.
By the theorem only O(m L^(−1/4)) can join different rims.

Also only O(m/L) can have largest menu price greater than 8L.
For just such returns, discard at most the number of rims to achieve
even tip counts on each rim and use a consecutive alternating pairing
on every touched rim as in the [price argument](maximal_perimeter_switches.md#simultaneous-pairing-of-the-actual-tips).
Every new cycle contains a selected return of price greater than 8L,
so its score is at least half its length. The old score is at most m,
hence at most 2m/(8L) such returns survive. Thus for large fixed L
at least cm/2 private returns are **on individual rims with their
entire offered menu costing at most 8L**. Some rim has a corresponding
positive density measured against its own length.

All such rims are individually longest cycles after excluding the
other rims, since f is strictly increasing above L. The theorem
does not limit the spans along a rim of these self-returns, and the
[split-favoring bound](localizing_self_returns.md) concerns another
optimizer. A dyadic cycle still has to be forced in the physical
graph. The inter-rim estimate is independent of the large-order and
computer-assisted dependencies in the application.

**Review and replay.** A separate adversarial reading checked the
two-link swap, the physical grouping, cost estimates, parity repair,
sampling and conditional application. The written version makes the
small-D case and the counted-length monotonicity explicit following
that review. Run `python3 all_scale_exchange_check.py` from this
directory. It builds physical edges for 5,904 selections on seven
small configurations, checking degrees, components, prices, red
groupings, the bound on t and the score inequality with actual bin
widths and three thresholds. The floor of (k+b)/2 is attained in
some configurations. This tests the exchange and is not a proof
by enumeration or a Lean verification. See [the common
blocker](rim_blocker.md) for the simultaneous cut consequence.
