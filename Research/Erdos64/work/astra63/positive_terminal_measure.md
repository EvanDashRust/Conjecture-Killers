# Positive measure for the terminal length set itself

Let G be finite, simple, dyadic-free and below the
[one-defect minimum](terminal_comparison.md). Fix distinct connected
terminals s,t and a longest simple s–t path P, of m edges. No
parity is prescribed. Suppose z vertices in G have degree below
three. For m→∞, z bounded and maximum degree **along P** bounded,
every Hausdorff limit A of the sets

    { (m−length(Q))/m : Q a simple s–t path }

has **positive Lebesgue measure**. Degrees off P and the ratio of
ambient order to m are arbitrary. The earlier
[difference-set theorem](terminal_difference_measure.md) gave this
for A−A at arbitrary degree. Both use the hereditary site comparison
with its computer-assisted input. This is a normalized statement.
It implies neither a positive density among the integer lengths
in a finite graph nor a particular parity or exact dyadic.

More generally one can replace the two boundedness assumptions
by z=o(m) and these conditions on the components W of G−P, whose
feet are their distinct neighbors on P.

1. Those W containing deficient vertices together cover o(m)
   feet.
2. The union of foot sets of all W meeting any one P site has
   size o(m), uniformly in the site.

Under the boundedness assumptions, if A were null there would
be o(m) distinct lengths by the grid bound, so each W has o(m)
feet by the [tree argument](terminal_length_count.md#one-component-cannot-take-too-many-positions).
Consequently conditions 1 and 2 would hold.

## Two restrictions if A is null

Pass to a subsequence with this null limit. A full connection
is a chord or a component W with all interior degrees ≥3 together
with its incidences on P. Except for o(m) positions along P,
every site is a foot of a full connection. A full component has
at least two feet by the one-contact comparison. The hull of a
connection is its extreme foot interval, and an ear through the
connection has no other sites on P.

For hulls of length o(m) the covered fraction vanishes in the
following two-limit sense. For every ρ>0 there is δ>0 such that
eventually fewer than ρm sites are covered by full hulls of length
≤2δm. Otherwise disjoint full hulls of length o(m) would have
total length Ω(m), by greedy selection in decreasing length.
The [fractional hull saving](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component)
gives in each a savings option of at least one tenth of its
length. These options combine, since different hulls here use
different connections. Successive partial sums have steps o(m)
and so put an interval in A.

Second, for any fixed δ>0 and ρ>0, there is p>0 such that
eventually fewer than ρm sites are ends of any ear of span
at least δm and price at most pm. This is the
[survival lemma](surviving_ears.md#a-limit-consequence).
It is essential to apply this to the length set itself.
The difference set alone would not exclude such cheap ears.

Choose ρ=1/10 and take δ and then 0<p<δ/10 accordingly. At
least m/2 sites x may now be assigned a full W having a foot y
at distance ≥δm from x and with **every** x–y passage through W
of price greater than pm. Indeed use any incident full connection,
with one extreme at least half the hull length away. It cannot be
a chord. All distances between P sites here mean index distances.

## Large prices on three pairs

For each fixed τ>0 there are only o(m) assigned sites whose W
has three feet with, on each of the three pairs, **some** ear
of price ≥τm. The three ears need not be disjoint within W.

Indeed partition P into boundedly many consecutive intervals of
diameter <τm/4. The three feet belong to three distinct intervals
because every passage costs at most its span by longestness.
Choose one triple per offending W and fix its three intervals.
For two different such W with different tips in each coordinate,
two coordinates must compare the same way. Their large prices
on that pair are incompatible with ordinary longestness. The
reversal would omit two gaps of total length <τm/2 and insert
two disjoint ears of total price ≥2τm. Thus all offending W
for this interval choice have a foot among the three tips of
a single representative. Condition 2 proves the assertion.
No claim that x itself has low degree suffices for this step.

## Two groups in the passage metric

For every fixed 0<ε<p/10, discard at most m/10 more assigned
sites so that for every remaining x all ears from it spanning
at least εm cost at least c_ε m, for some c_ε>0. This again uses
survival. Also discard the o(m) exceptions just found for
τ=min(ε,c_ε,p)/2. For each remaining W assigned at x make groups

    L = feet at distance <εm from x,       R = all other feet.

Both groups are nonempty. Within L every passage costs ≤2εm
by longestness. Within R every passage costs ≤εm by the triple
test with x. The coordinate diameter of R may be large.

The [two-group comparison](terminal_difference_measure.md#a-long-passage-between-two-small-groups)
now gives an ear with ends u∈L, v∈R, of price within 10(2εm+1)
of zero or a power of two. Indeed the only use of small coordinate
diameter there is that **all within-group passages are short**.
For a multiple-foot group, span the neighbors in W of its feet by
the corresponding subtree of the vertex-block incidence tree,
restoring every block it uses. Every site of that core lies on
a passage between different group feet, of cost at most 2εm here.
If the two cores meet, short approaches meet. If disjoint, the
part between their unique attachment vertices gives either an
edge or an ordinary full two-pole with a power passage. The short
accesses through the cores are disjoint. A singleton group instead
uses the direct access or the ordinary piece up to the other core
as in that comparison. Incidences at a common foot are never
treated as different terminals.

This cross price is greater than (p−3ε)m. To see it, pass
from x to u and from v to y through the corresponding groups
using **the same neighbor** at u,v as the cross passage. For
distinct feet such routes exist for any specified incidence at
one of them, since W is connected. When u=x or v=y there is
nothing to add at that end. Remove the two occurrences of each
doubled incidence, and erase loops inside W. This gives an x–y
ear at cost at most the cross price plus 3εm. It must cost more
than pm. The argument does not require a single simple path
visiting the four feet.

## Diffuse spans at a fixed positive price scale

Let ε go to zero on a sufficiently slow diagonal, retaining at
least m/4 sites x with their witnesses. In particular u=x+o(m),
and the price is at least pm/2. Partition the path afresh into
a **fixed** number of bins of diameter <pm/8. Some ordered
pair of distinct bins of u and v accounts for a positive fraction
of all sites x, fixed along a subsequence.

For witnesses from different components within this bin pair,
u<u' implies v≥v'. Otherwise their prices would contradict
longestness by the reversal as before. Thus their spans differ
in magnitude by at least |u−u'|. To handle repetitions from the
same component, take just one witness per W in this bin pair.
Each x previously represented by it is still within o(m) of
the chosen u. Indeed two different u tips in this bin have
separation <pm/8, hence every passage between them is shorter
than pm/8. For the grouping made at the first x, the other u
cannot be in R. If it were, a short passage from it to y through
R, or the equality of those feet, would combine with the short
passage from x to it at total cost <(2ε+p/8)m, contradicting
the lower bound pm. Use the
same incident neighbor at that intermediate foot to erase it.
So the other u lies in L, within εm of x. This justifies the
replacement even when many sites are served by a single W.

It follows that the limiting law of the chosen span/m over
these uniformly sampled x is absolutely continuous. For a
span interval of width b in normalized units, the u indices
have diameter ≤bm and the corresponding x indices diameter
≤bm+o(m). This bounds the mass in each open interval by a
constant times its length, also after passage to a weak limit.

Pass also to a limit θ of the fractional parts of log₂ m. The
prices divided by m approach a finite set of positive numbers
of the form 2^(j−θ) in [p/2,1]. Each span minus its price is
an actual saving. Thus the limiting span law is carried by a
finite union of translates of A. This contradicts its absolute
continuity and proves the assertion.
