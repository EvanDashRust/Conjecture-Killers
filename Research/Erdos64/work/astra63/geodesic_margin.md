# A strict multiplicative margin above twice the distance

Let H be a finite simple 3-connected graph, G a connected dyadic-free
subgraph, and s,t distinct sites in G. Write d for their distance
and b for the maximum length of a simple s–t path, in G. Count by z
the vertices of G losing any incidence of H. Fix Δ,C≥1 and δ>0.

**Theorem.** Assume

    maximum degree in G ≤ Δ,          z ≤ C d^(1−δ),

and the hereditary [site comparison](site_deficit.md) on connected
subgraphs of G omitting at least one vertex, for every choice of
two terminals. For all sufficiently large d,

    b ≥ (2+γ)d

for some γ=γ(Δ,C,δ)>0. The constants do not depend on H or |G|.
There is no upper bound on b/d in the statement, no hypothesis on
exterior sizes and no restriction on parity. The site input holds
for |G| at most the one-defect minimum N, with computer-assisted
dependencies. The new proof is by contradiction and is ineffective.

The key point is to **derive** tightness of the exterior distribution
from failure of the margin. A large piece is cut at vertices without
three exits. Each generation costs at most a factor of two in lost
sites, while the spans shrink by an arbitrarily small factor.

## A uniform local test on the line

If the assertion fails, take a sequence with d→∞ and b≤2d+o(d).
Fix an s–t geodesic P and identify its sites by their indices 0
through d. Use the [geodesic isolation theorem and grid](geodesic_isolation.md),
with R=2. They apply since b≤3d and all sections invoking a site
comparison are proper for large d. In particular b=2d+o(d).

For fixed 0<ε<1 and integer K≥1 call a site good if for every
interval I of P containing it with length L≥K the following
hold.

1. For any x<y in I with S=y−x, a substitution for [x,y]
   has length at most 2S+εL. A substitution is a simple path
   between its ends using no P sites outside [x,y].
2. For any ear of length p≤3L between x and y (interior off P),
   the interval [x,y] admits, disjoint from the ear except at
   its ends, all substitutions of length S+e for even e with

       εL ≤ e ≤ S−εL.

Then the proportion of sites failing the tests satisfies

    lim as K→∞ of limsup as d→∞ Pr(not good) = 0.           (1)

Here probability is uniform on P. We prove this assertion because
at later stages both the interval and the exterior component can
be chosen after seeing the entire graph.

### Price upper bound

Suppose the first test fails at a positive fraction along a
subsequence with K→∞. For each failing site take one witness,
of length p. Form an interval on the real index line about that
site of radius 3 max(p,L). Take a maximal disjoint selection
greedily in order of decreasing radius. Their triples cover all
the original centers. The selected radii sum to Ω(d) and O(d),
since they are O(d), the centers are in [0,d] and the intervals
disjoint. Each witness lies in a graph ball about its center
of radius at most L+p. Those balls are disjoint by isometry.
The selected substitutions are thus simultaneous, over q=o(d)
disjoint intervals [x,y]. Their total length is O(d), and

    Σ(p−2S) = Ω(d),

since p>2S+εL and S≤L.

The unaffected P intervals can still be lengthened by their
total length minus o(d), if that length is linear. We explain
the use of isolation since the substitutions may visit P often.
Choose t→∞ with tq=o(d). The excursions of length ≥t form,
on removing their P tips, o(d) disjoint paths of total order
O(d). Use the bounded, trimmed sections in the isolation proof
at any fixed small loss η. Only o(d) sections meet these paths.
A section of bounded order V meeting a shorter excursion within
a substitution has a P site within t+V of a substituted interval
by isometry. When its interval is in the unaffected portion,
it lies near one of q intervals' ends. This costs O(q(t+2V))
sites. Drop sections straddling ends too. Now use the disjoint
section maxima on the unaffected portion as in the isolation
grid, and let η decrease. If the unaffected portion is sublinear,
keeping it unchanged suffices. Hence

    b ≥ Σp + 2(d−ΣS) − o(d),

a contradiction.

### Exact disjoint closures

For a violation of test 2 use the same selection with radii 5L,
so the selected intervals I are disjoint and their corresponding
ears are disjoint. Again ΣL=Ω(d), ΣL=O(d), q=o(d). Use the bounded
sections with loss η. For each selected [x,y] retain all sections
with P interval entirely there, except those meeting its ear
interior. Across all witnesses only o(d) sections of bounded
order are lost to the ear interiors, by isolation on their
union. Sections straddling ends also cost o(d). Thus for
λ_i the uncovered length in [x,y], measured as S minus the
sum of the retained section lengths,

    Σ λ_i ≤ ηd+o(d).

The section menus realize all even combined increments between
a fixed constant and at least S−λ_i−O(ηS)−O_η(1), independently
for each i. Indeed each section has at most η times its length
in marks, and one uses the site bound, local gcd test and bounded
sum argument of [the integer theorem](geodesic_integers.md).
Take minimum section length at least 100 and η<1/100. The loss
for bounded menu types used rarely is a constant **per witness**.
All substitutions avoid the interior of the relevant ear. For
η sufficiently small and K tending to infinity each failed test
requires λ_i≥εL/2. This contradicts the sum bound on taking η
small enough. This finishes (1).

## A gap on every fixed relative scale

Consider any connected W off P, not necessarily a whole component.
Use every edge from W to P that is present in G. Call the different
P feet its labels, identified with their integer indices. Suppose
their hull I contains a good site and has length L≥K. The following
estimates are uniform as ε decreases to zero and K increases to
infinity. They require **only the two tests on I**.

Choose one incidence per label and append it to a spanning tree
of W, making the selected labels leaves. For distinct leaves x,y,
their tree distance p satisfies, with S=|x−y|,

    S ≤ p ≤ 2S+εL.

Color each leaf by the sum modulo two of its index and its tree
bipartition bit. For two leaves of the same color, p+S is even.
Test 2 shows that **no** power of two lies in

    [p+S+εL, p+2S−εL].                                     (2)

The tree path and substitution would be a simple cycle.

In any subinterval of length T with T/L bounded below by a fixed
positive constant, neither color can have points with all successive
gaps and end misses at most T/100, once ε is sufficiently small
and K sufficiently large. Otherwise start at its first point x
and scan its points y in order. The quantity

    F(y) = tree distance from x to y + 3(y−x)/2

starts at zero, ends above 2T, and changes by at most
3.5 T/100 + εL per step, by the triangle inequality. Take a power
D in [T,2T). At the first crossing S=y−x≥(T−εL)/3.5, while
|F(y)−D|≤0.035 T+εL. For εL≤T/100 these bounds put D strictly
inside (2). This is impossible.

In particular two consequences hold.

* The number k of incidences from W to P is o(L) in this two-limit
  sense. For either color subdivide I into 400 equal parts, and
  then repeat for any fixed number j of generations. At least
  one child in each parent is empty for that color by the gap
  just proved. There are at most 399^j occupied final intervals,
  each with at most L/400^j+1 integer sites. Sum over both colors,
  use Δ, and let j increase after the two limits.
* For any fixed η>0, every subinterval of length ηL in I contains
  an open interval of length at least ηL/40000 missing **both**
  colors for small ε and large K. Take a first gap for one color
  and a second inside it for the other, allowing a factor of two
  for rounding or trimming at each step.

No statement about the order of W was used.

## Repeated deletion at a controlled cost

For W keep all incidences of G inside W and from W to P.
Count by r the sites of W that miss any incidence of H in
this convention. The preceding two consequences remain valid
in this situation regardless of r.

Fix η in (0,1) with log base 1/η of 2 less than δ. If L≥K,
the hull has a good site and r≤ζL, apply the
[partial mesh lemma](exterior_mesh.md#a-version-with-lost-incidences)
with

    h = 1 + εL + 5(k+r+2).

The lower price bound follows from isometry, the upper from
test 1. For the tail estimate, retain one component as in that
lemma with its attaching site and its fixed label. Only those
two sites, the r sites and the sites with edges to P can be
deficient. Apply the hereditary site estimate there. A direct
edge works too. All these graphs are proper, omitting other
sites of P. Choose ζ,ε sufficiently small and then K sufficiently
large, depending on η and Δ, so that

    120h < ηL/40000

and the empty-interval conclusion holds at scale η. This choice
is possible by the uniform estimates just proved.

Delete simultaneously from W every site lacking a three-fan to
P through W. Any surviving component with two feet at least ηL
apart would straddle a gap bigger than 120h among the **old**
labels, by the empty-interval conclusion. The partial mesh lemma
forbids this. Thus the span in every child is at most ηL.

Recall the [fanless deletion count](distant_rails.md#cleaning-off-the-geodesic).
Every nonempty set in W with at most two outside neighbors
in W plus P contains one of the r marked sites. This uses
3-connectivity of H and at least three P sites in the whole
graph. Hence the total number of marks in all surviving W
components, including new losses, is at most 2r. Also at most
2r sites of P were adjacent to a deleted site, by the same
count charging surviving neighbors, including P. One can
apply that proof to P with W adjoined, counting only marks
off P initially. In a genuine split, each nonempty surviving
child has at least one new or retained mark since W was
connected and a vertex was deleted. The shrinkage forces a
deletion whenever this step applies and L≥K.

Start with each component W of G−P that contains a mark. Count
only good P sites incident to these components. At any stage
ignore pieces without a good foot. Stop at L<K or r>ζL, charging
at most O_(K,ζ,Δ)(r) feet, since r≥1. Otherwise use this step
and charge the deleted contacts, continuing on the surviving
pieces. At depth j the total marks are ≤2^j z and the maximum
span is ≤η^j d. Consequently the number of good sites accounted
for is

    O_(K,ζ,Δ)(z · d^(log_{1/η} 2)) = o(d).                   (3)

No bound on the number of generations independent of d is needed.
The tests are applied afresh at every piece containing a **good
foot of its own**. No local conclusion at smaller scales follows
merely from a single good point in the largest hull.

An initial unmarked component whose hull contains any good site
cannot have span ≥K at all. All its sites have three-fans by
3-connectivity and Menger, so nothing could be deleted. At
span below K enlarge the hull to an interval of length K
containing the good site. Every vertex of the component is on
an ear between distinct feet by its fan, so by test 1 within
3K edges of some such foot. Bounded degree bounds the order
of this entire component in terms of K and Δ.

These conclusions give (T) of [the tight-exterior theorem](tight_exteriors.md):
the fraction of P sites incident with exterior components of
order greater than M tends to zero as first d and then M tend
to infinity. Indeed (1) permits making the bad fraction arbitrarily
small with fixed K after ε is fixed, and (3) applies for every
such K. Under the extra finite comparison tests in
[beyond doubling](beyond_tight.md), applying that result with
P shortest now gives a contradiction immediately. We supply
the ending without those extra hypotheses next.

## Two ends and finite mean passages

Pass to a uniform P-root limit. Retain good-site flags for one
fixed choice above with bad fraction less than 1/4 in the limit.
The graph almost surely has a unique isometric oriented line,
minimum degree three, no finite set behind two or fewer outside
neighbors, and no dyadic cycle. It is stationary along the line.
These follow as in [geodesic isolation](geodesic_isolation.md#the-law-sampled-along-the-paths).
By (T) every component off the line is finite almost surely.
To see this, incidence at the root with a component of order
greater than M is a finite test at each M. Take M to infinity,
then use stationarity at each index.

Condition on the invariant event that some good site exists,
of positive probability. Every exterior component whose feet
straddle a good site has span <K, by the finite conclusion for
unmarked components. Indeed any particular finite component
and its full boundary transfer, and any marks disappear locally.
Remove the interval of radius K about a good site. The two line
tails are separated since there are no chords. With finite
off-line components these are the only two ends. There is no
cut vertex, since every cut would separate the two line tails,
and three cuts would trap a finite nonempty set behind the
outer two. Stationarity rules out a finite nonempty set of cuts.

One more consequence of a good site o is the following bound
in the infinite graph. Every finite substitution for any line
interval J of length at least K containing o has length at most
3|J|. This transfers by a finite witness, including membership
in the line for all visited vertices. We explain why this is
enough to apply the [two-ended argument](line_root_two_ends.md)
even though the one line need not be locally longest.

Use the disjoint bounded witness strips in the three-track
case or the separated bounded connected hulls of pairs in the
two-track case, in their stationary order, as in the
[guard argument with no finite two-pole regions](geodesic_isolation.md#applying-the-line-results-with-these-hypotheses).
Anchor each by its first hit on the line. Impose a fixed bound
on first-to-last hit range of each witness, by isometry for
bounded connected hulls. One can thin to disjoint ordered
ranges, keeping positive intensity by the usual bounded-witness
selection. The anchor gaps have finite mean under the anchor
law, by sending one unit per line site to the preceding anchor.
Use proper passages between facing guards. Each can be installed
between the first hit on the left guard and the last hit on the
right guard, joining within the connected guards. The untouched
tails lie on the outer sides. For two-track bands a single
through path extends out to the next outer hull on either side
as in [the band argument](line_root_two_ends.md#two-tracks-without-a-bound-on-finite-components).
All these operations use a fixed number of successive guards.

For each such type of comparison take the maximum passage
length, zero if there is none. It is finite by enlarging the
installation interval along the line to include o and applying
the good-site bound. Moreover any finite list with disjoint
and separated guard ranges admits the corresponding installations
**simultaneously**. Each stays between its outer guards, including
the joins within them, so interiors and joins for the selected
ranges are disjoint. Partition the first n ranges into a fixed
number c of lists by their starting indices modulo c, leaving
an intervening guard where needed. In each list the sum of
maxima is at most three times the length of the enclosing line
interval enlarged to include o and at least K edges. Almost
surely that length divided by n tends to the conditional mean
anchor gap by the ergodic theorem. The enlargement at the
starting end costs only a realization-dependent constant.
Apply the ergodic theorem to truncated maxima at successive
anchors and take expectations. The resulting expectation is
at most 3c times the mean anchor gap, uniformly in the truncation.
Monotone convergence gives integrability.

This gives finite mean for each of the two connector lengths
between three-track witnesses or for the minimum through total
in the pair bands. In the latter case bound each of the two
members separately. The no-finite-trap condition makes the
two-pole expansion hypothesis vacuous. Use the same bounded
recurring through menu and parity closing as in the
[isolation proof](geodesic_isolation.md#applying-the-line-results-with-these-hypotheses),
using the integrable through pairs in the other bands.
The two physically disjoint passages and end caps give single
cycles, with baseline even lengths growing at finite positive
rate and independently available even increments over an
interval of linearly growing size. This forces a dyadic in
the limit graph, impossible. The contradiction proves the
theorem.
