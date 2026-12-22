# Which exterior components can cross a critical line?

Assume the [critical limit](critical_speeds.md). Index the line by
integers and retain its random speed v in [1/2,1]. Almost surely,
as n→∞, the following holds simultaneously for all components W off
the line with **all** feet in [−n,n]. For feet x<y at separation S
comparable to n (that is, S≥c n for fixed c>0),

1. The shortest and longest costs of an x–y ear through W are
   vS+o(n) and 2vS+o(n), respectively.
2. There is a power of two D with vS=D+o(n).
3. Two such pairs in **different** components cannot interlace
   with overlap comparable to n.

In particular for any sequence of components with hull containing
0 and of span S→∞, every foot is within o(S) of an extreme or the
midpoint of the hull. There must be components spanning from
arbitrarily far left to arbitrarily far right. None of these
conclusions presupposes finite mean exterior volume.

## Uniform passages avoiding a large component

We give details of uniformity since the intervals and components
can be chosen after seeing the whole realization. Keep the
notation d(I),b(I) of the critical speeds argument. Uniformly
over subintervals I of [−n,n], writing t for their length,

    d(I) = vt+o(n),        b(I) = 2vt+o(n).                       (1)

For the upper bound on d and lower bound on b, first use fixed
blocks of k edges with an order cutoff K per exterior component,
and average over k offsets as in that argument. Conditional on
the shift-invariant field the averages per edge tend, for a
long interval, to E[d_k^K | invariant]/k and
E[b_k^K | invariant]/k. We only need one offset for each desired
one-sided inequality. Fill the two end gaps by line edges.
The errors in the sums are o(n) uniformly on the displayed
intervals by subtraction of prefix sums on the two tails and
the ergodic theorem. The end errors are bounded for fixed k,K.
Let K grow, then k, using conditional monotone convergence and
the conditional extremal formulas in the subadditive ergodic
theorem. Equivalently take the infimum of the lower-cost rates
and supremum of the upper-cost rates, which equal v and 2v.
All tests use a countable family. This argument already works
avoiding any specified component whose order tends to infinity.
For the other inequalities use the corresponding enclosing
bound on [0,n] or [−n,0] and subtraction of flanking bounds.
For intervals straddling 0 use the enclosing [−n,n] estimate.
For precision, the latter estimate follows by good starts as
explained next.

For a given ε>0 take starts i good when for every j≥i+K₀ the
two rates on [i,j] are within ε of v,2v. For some finite K₀
these have positive frequency on both tails, by the almost
sure rate limits and countable exhaustion. In particular there
is a good start i≤−n with −n−i=o(n). The passage to n gives
d([−n,n])≥2vn−O(εn)−o(n) by prepending line edges to a
shortest passage. Similarly b([−n,n])≤4vn+O(εn)+o(n).
This justifies the enclosing argument for all I. In particular
(1) holds even when a given component of growing order is
unavailable, by the first bounds and inclusion.

We also need **all exact lengths** strictly inside the interval,
up to o(n) losses. More explicitly for fixed ε>0 and all
sufficiently large n, every integer in

    [vt+εn, 2vt−εn]

occurs subject only to matching t modulo two if the whole graph
is bipartite. One can avoid any component of sufficiently large
order (the threshold may depend on ε and the realization).
To verify this use the preceding fixed k,K estimate to within
εn/10 on the unreserved part. Reserve an end segment of length
⌊εn/20⌋ of I, whose original line length suffices there. Use
the bounded menus of [tight interpolation](tight_interpolation.md)
in that segment. Some fixed menu of gcd one or two has positive
frequency on the line, by stationarity applied to the countable
family of finite witnesses. Its components used have bounded
order and all their feet in its supporting interval. Thus any
such segment has linearly many disjoint copies by the same prefix
sum argument. In a nonbipartite graph an odd change also occurs.
Indeed if an odd cycle meets the line at least twice, split it at
its visits. Some ear disagrees in parity with its span. Otherwise
link the cycle to the line by two disjoint paths with distinct
ends, trivial at a common site when necessary, trimming at first
hits. Existence follows by 2-connectivity and the two-path form
of Menger. The complementary arcs give a parity change. Enlarge
the interval to include the feet of the finite supports as before.
An odd change of bounded size then occurs at positive frequency.

For clarity the shortest and longest approximations on the
unreserved part might use different block offsets. Choose one
common partition instead. By (1), each offset has lower-cost
sum at least the corresponding v times length minus o(n), and
upper-cost sum at most twice that rate times length plus o(n).
The two nonnegative errors up to o(n) thus have small **combined**
average when the fixed k,K were chosen sufficiently accurate.
Use an offset with small combined error, which suffices with the
slack above. With these fixed bounded pieces, pair odd increments
after correcting baseline parity as in tight interpolation.
The largest step is bounded. A diverging sublinear number of
reserved copies fills the remainder in the required direction.
Where needed use also disjoint odd copies for gcd one. The
construction omits all off-line components above a fixed order.
These are single simple paths, with only consecutive joins on
the line.

## Costs through W

A component with separated feet as in the statement must have
order tending to infinity. For fixed K, feet of bounded-size
components with some other foot arbitrarily far have vanishing
frequency. This alone would not suffice to exclude one such
component. Instead use the [ambient speed theorem](line_root_one_end.md#speed-and-the-problem-with-finite-multiplicity):
the distance between any pair of line sites of separation S≥cn
is at least v₀ S−o(n) for a positive v₀, on this one-ended
2-connected component. It need not yet be identified with v.
Thus W has growing order.

The number of line sites touching this W is o(n), by stationarity
at line sites and finiteness of every exterior component. Indeed
first count sites in [−n,n] touching components larger than K
and let K grow. Since degrees are bounded, the graph on W with
x,y and all their incidences to W has o(n) sites of degree
below three. Omit any xy edge. Each passage in that graph,
of length p, extends to one over [−n,n] by using the two
flanking intervals and avoiding W there. Taking shortest flanks
and then separately longest flanks in (1) gives

    vS−o(n) ≤ p ≤ 2vS+o(n).

The [site deficit inequality](site_deficit.md) applies in this
finite graph. Every finite subgraph in the limit meets the
comparison, simultaneously by countability, even as the chosen
finite graphs grow within a realization. Thus the maximum is
at least twice the minimum minus o(n), proving assertion 1.
The [two-band theorem](two_band.md) now also gives a passage
whose cost is separated by a positive fraction of n from **both**
extremes, uniformly for S≥cn.

## Removing the middle exception

Put A=vS. With each chosen cost p through W, close by the
independent passages on [x,y] omitting W. In the bipartite case
p has the parity of S, as does every closing path. Hence no dyadic
can lie a positive fraction of n inside

    [A+p, 2A+p].

Pass to a subsequence and scale by A, which is comparable to n.
Use first the minimum and the maximum through W. In the limit
they exclude dyadics scaled into the two open intervals (2,3)
and (3,4). The intermediate cost just established excludes the
possible limiting value **3**. For instance take the least power
at least 2A and pass to a subsequence on which its ratio to A
converges. Its limit must be 2 or 4. Dividing it by two or four
proves assertion 2. Use of the third physical passage is essential
in this argument.

For one hull of span S containing 0 let n=S. Any limiting scaled
internal coordinate t strictly between 0 and 1 has both t and 1−t
positive ratios of powers of two, by assertion 2 at the two
subspans and the full span. Their only possible common value is
1/2, since two positive powers of two below 1 summing to 1 are
both 1/2. This proves the three-location conclusion by subsequences.

## Order

For x<u<y<w in two different components' foot pairs (x,y),(u,w),
take a longest passage through each. Use them in the order from
x to y, backwards along the line to u, then to w. Fill the two
outer flanks with long passages omitting both components by the
fixed cutoff. The resulting simple passage on [−n,n] has length
at least

    4vn + (2v+1)(y−u) − o(n).

The extra term counts the overlap twice in the through lengths
relative to the covered union and traverses it once backwards.
This contradicts (1) if y−u is comparable to n. It proves assertion 3.

Finally one end means the two tails can be joined outside every
finite interval and any additional finite set. Consecutive visits
of opposite sign give an ear over the interval. Long chords over
0 are impossible by positive ambient speed. The claimed spanning
components follow. This still permits a hierarchy of nested
components of widely separated orders.
