# Short ears that survive a shortening

No dyadic, degree, girth or order hypothesis is needed here. Measure
length by the number of physical edges. Let P be a simple s–t path
with m edges in a finite simple graph. Let n≥1 pairwise vertex-disjoint
ears be given. Each joins different sites of P by a path with no
internal site on P, and can be a chord. Give ear i a designated end
x_i, and call its other end y_i. Assume that along P

* every x_i is at distance at least r from s,t and every other
  ear tip, including y_i, with r≥2,
* the sum of the ear lengths is at most nr/1000.

There is no required spacing between different y_i. Fix
0≤a<b≤1, with am≤nr/1000. Suppose no s–t path has saving
from m in (am,bm]. Put K=⌈4/(b−a)⌉+2. Then there exist at least

    n/(4K²)

s–t path lengths pairwise separated by ≥r/2. In fact the paths
are obtained from a common path by **single** substitutions
at a family of Q ears in reversed order, some of which can join
two original ears. No change of parity is prescribed. Only
the union of P and the given ears is used.

## Counting physical losses

In that union choose a simple s–t path Q of maximum saving at
most am. This exists since P is a candidate. Its saving is
nonnegative, and no positive further saving at most (b−a)m
is possible. Every original ear is either used in full or not
at all since its interior is private and has degree two. If D
original spine edges are omitted, then

    D ≤ am + Σ prices ≤ nr/500.

Call x_i intact when Q contains all P edges within distance
r/2 along P on both sides of x_i. Regard edges as unit intervals.
Here and below one may use the actual continuous segments up to
distance r/2, including any edge used in part. At most 2D/r
designated sites fail this test. Indeed no other ear end or
terminal is inside either open half of this neighborhood, so
any missing portion on one side costs the whole half. These
neighborhoods have disjoint interiors. An intact x_i cannot
use its ear, since both P edges there survive.

For every intact x_i with y_i on Q the original ear gives an
ear of Q. Among intact x_i with y_i absent from Q, pair the y_i's
in order within each maximal run of missing P edges, dropping an unpaired end if
needed. The interior sites y_i used here do not belong to Q.
The segment between each such pair misses Q completely. Indeed
a vertex on Q in the interior of a missing run would have to
use two off-spine edges there, impossible by disjointness of
ear tips. Each run has a first end on Q incident with a used
ear, possibly at s. The number of runs is thus at most twice
the number of used ears. Each used ear has a nonintact x_i,
so the number of runs is at most 4D/r. The two unused ears together with the missing
segment between the paired y's give an ear of Q between the
intact x sites.

This gives mutually vertex-disjoint Q ears. Their total price
is at most D+nr/1000≤3nr/1000 since the missing segments used
are disjoint. Retain only ears of price <r/16, losing at most
48n/1000. At least

    (n−2D/r−4D/r)/2 − 48n/1000 ≥ n/4

remain, each with at least one intact x. Along Q such an end
is separated by at least r/2 from every other ear tip, and
by at least r from any other intact x, because its original
spine neighborhood survives unbroken. A paired ear has two
such ends. Designate one of them.

## Missing lengths force reverse order

Every remaining ear gives a strictly positive saving on Q,
so has span greater than (b−a)m. Partition Q into at most K
successive intervals of diameter at most (b−a)m/4 (in the
length coordinate). Group by the ordered pair of intervals of
the designated and other end. At least n/(4K²) ears share that
ordered pair, of distinct intervals. Their ends have to be in
reverse order. Indeed an increasing pair between the two
intervals gives the simple reversal, traversing the first ear,
returning on Q to the inner tip in the first interval and taking
the second ear to the last tip. Its saving is the sum of the
two within-interval distances minus both prices. This is at least
r−r/8 and at most (b−a)m, impossible.

In reverse order the spans of distinct ears differ by at least
r, and their prices differ by less than r/16. Replacing one ear
at a time on Q gives the asserted separate lengths. No assumption
that the individual changes can be combined has been used.

## A limit consequence

Suppose m→∞ and the set of normalized savings of all s–t paths
in [0,1] has Hausdorff limit A. In the theorem, if n→∞ and
nr≥ηm for some fixed η>0, then A has positive Lebesgue measure.
If A contains [0,η/1000] there is nothing to show. Otherwise
choose 0<a<b<η/1000 with [a,b] disjoint from A. Eventually this
gap is also missing in the finite graphs. The separated points
in the theorem have spacing ≥η/(2n) after scaling and number
at least n/(4K²). Intervals of radius η/(5n) about them have
total length bounded below and lie in shrinking neighborhoods
of A. This proves the assertion.

In particular consider P an ordinary longest s–t path and
suppose A is null. If each component of G−P has o(m) distinct
feet uniformly, then for every δ>0

    lim_{ε↓0} limsup_m (# of P sites incident with an ear
      of span ≥δm and price ≤εm) / m = 0.                       (1)

To prove it, suppose a positive fraction occurs for prices o(m)
along a subsequence. Pass to a positive fraction in one fixed
pair of separated intervals of the scaled spine, with designated
ends in the first, bounded away from the terminals. Choose one
such ear per designated site and take a weak limit of their
endpoint pairs sampled uniformly. The first marginal has bounded
density, by counting grid sites. The second marginal has no
atom. Otherwise on such an atom the spans have an absolutely
continuous nonzero subdistribution, while they lie in A since
the prices vanish in the limit.

For any fixed large n, one can now select n of the ears with
distinct second ends, in different connections (a chord counts
as its own connection) and with the first ends separated by
ηm/n for a fixed small η>0 independent of n. Indeed any single
second end or connection covers o(m) sampled sites uniformly
by non-atomicity and the foot bound. The n neighborhoods on
the first side exclude at most 2ηm+O(n) sites. Use a greedy
selection, taking η also smaller than the inter-interval and
endpoint clearances. As n increases take examples far enough
out to achieve total price ≤ηm/1000 and r=ηm/n≥2. This gives
the contradiction just proved. Thus (1) follows.

This argument charges the omitted length, not the number of
times Q changes direction. A small lost portion on the second
side alone can carry arbitrarily many contacts. Pairing inside
the missing runs is what permits the asymmetric spacing test.
