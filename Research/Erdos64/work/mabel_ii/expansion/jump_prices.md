# All price gaps via a cover of the least high path

2 January 2027 UTC. This sharpens the [strict jump bound](radial_jump_strict.md) under the additional [arbitrary fixed slope](radial_arbitrary_slope.md). It uses one adjustable geodesic section in a genuine physical cycle. A separate calculation keeps the cost of a possible third label.

## 1. Results

Take X simple, 2-connected and dyadic-free with order \(n\le2N\), z original sites below degree three, and strict numerical one-defect comparison below N. Require the inputs of [the arbitrary-slope theorem](radial_arbitrary_slope.md#1-statement). For a fixed \(c>0\) write
\[
                        t=z\ln^2(2n)+n^c.
\]
With the [uniform rate inputs](restart_rate.md#1-result-and-input-choice) one may replace \(n^c\) by the function \(\Psi(n)\) there, increasing its coefficient as needed. For every fixed \(\eta>0\) the following hold.

1. For any prescribed distinct vertices of X and consecutive attained prices \(a<b\) of simple paths between them,
\[
                   \boxed{b\le(3/2+\eta)a+O_{\eta,c}(t).}       \tag{1}
\]
2. The same estimate holds at consecutive attained lengths of cycles, and for the sublist of cycles through **any one prescribed edge**.
3. For a connected open U with its actual exterior labels, suppose every proper price between different labels is at most a or at least b, with \(0\le a<b\) and some high price. Suppose the two true labels of a least high path can be joined off U at cost at most h. Then
\[
                  \boxed{b\le(5/3+\eta)a+O_{\eta,c}(t+h).}      \tag{2}
\]
In (2) a proper path has nonempty interior inside U and uses no label there. With just two labels the coefficient in (2) may be replaced by \(3/2+\eta\) with the same exterior charge. The proof measures the **union** of proper prices over all pairs in the general case. It does not permit fixing two endpoints and forbidding arbitrary labels for free.

For a sequence with \(g/t\to\infty\), at every distance \(\delta g\) rounded to an integer, \(\delta>0\) fixed, all actual X-geodesics have protected price intervals with any separately fixed upper multiple. In the quantitative version fix the coefficient inside \(\Psi\) to dominate the *original* fixed-slope threshold times \(\ln^2(2n)\). In [the arbitrary-multiple argument](radial_arbitrary_slope.md#2-a-single-scale-cut-around-a-real-segment) all later costs depending on the multiple are fixed constants multiplying that scale, or qualitative large-order tests. No upper multiple increasing with n is required.

## 2. A normalized set of short jumps

Take a contrary sequence to one assertion with the error coefficient tending to infinity. In the proper case increase b to the actual least high price. In the cycle case select a cycle at b through the required edge, or through any one of its edges in the unrestricted case. Remove that edge and decrease both prices by one for this argument. In every case we have a path P of price b with no allowed shorter price in \((a,b)\). The removed edge, if any, is forbidden.

Put \(g=b-a\). After passage to a subsequence,
\[
                 g/t\to\infty,\qquad b/g\to L ,
\]
where \(1\le L<3\) for (1) or the two-label version, and \(1\le L<5/2\) for (2). In the proper test \(h=o(g)\).
Number P by edge distance in its orientation. A jump is a simple ear between positions \(i<j\), otherwise off P, with price \(p<j-i\), respecting the forbidden edge if present. In the proper test require every non-P site of that ear to lie in U. Omit a direct label-label edge since there is no proper interior. Then
\[
                            j-i\ge g+p                          \tag{3}
\]
by single substitution. Take the triples \((i/g,j/g,p/g)\) for \(p\le g\). After a further subsequence these finite sets converge in Hausdorff distance to a compact set, allowing an identically empty list. For example subdivide one fixed bounded cube into successive dyadic grids and keep the occupied cells constant along each subsequence. Take S to be the pairs at height zero in this limit. Thus any sequence of jumps of price \(o(g)\) can limit only to pairs in S, and every member of S can be approximated along the whole chosen subsequence by jumps of price \(o(g)\).

This S satisfies (1) of [the cover lemma](jump_projection.md#1-cover-lemma). Indeed suppose \(x<x'\), \(y<y'\), and the positive displacement sum is strictly below one. Then \(x'<y\) by (3). The realizing ears must have disjoint open parts. A meeting would connect the left tips at cost \(o(g)\) by their two prefixes, after erasing loops, contrary to (3) since their limiting separation is strictly between zero and one. The route going forward to i, across to j, backwards to \(i'\), across to \(j'\), then forward is one genuine allowed path. Its saving divided by g tends to the indicated sum, which is impossible. The internal reverse segment has positive length and uses actual open sites, so the proper constraint also survives. Equal limiting tips were never used in this inference.

## 3. One open interval suffices

Write W for the tip projection of S. A clean position is a point strictly inside \((0,L)\) off W. In the proper test with a possible third label require also that it miss \([1,L-1]\), taken empty for \(L<2\).

For any closed interval I of clean positions of positive length, slightly shrink I and choose a sufficiently small fixed \(\delta>0\). All X paths of length at most \(10\delta g\) starting at P coordinates scaled into the smaller interval have the following properties:

* Each visit back to P has coordinate displacement at most the path length to that visit.
* A forbidden edge cannot be used. In the proper case the path stays within U.

Indeed on a still larger closed clean interval inside \((0,L)\), no jump tip of price at most \(10\delta g\) occurs, on choosing \(\delta\) small. Otherwise a subsequence of prices with ratio to g tending to zero would supply a tip in W there. Use \(10\delta\) smaller than the margin from the smaller interval to the ends of the larger one. Up to the first shortening between consecutive visits each portion pays its displacement, so that shortening would be a prohibited jump. Visiting either end of P is impossible before such a shortening. For a first exit to a third label, the leg from the last P visit at i has cost q at most \(10\delta g\). The two continuations give proper prices \(i+q,b-i+q\), both below b by the margins. Hence both are at most a, giving \(g+q\le i\le a-q\). This lies in the excluded middle after scaling, or within a vanishing error of it. This is why the whole proper-price gap was used.
Thus a \(\lfloor\delta g\rfloor\)-step subarc there is an X geodesic. The protected prices of §1 at tolerance \(1/20\) and fixed upper multiple \(100/\delta\) extend while leaving the rest of P fixed. Each open site has witnesses of cost strictly below the subarc length to both poles, so no such site is on another part of P, by the displacement check. They also stay in U in the proper case.

In the cycle or proper test, reclose by the removed edge or by the given simple exterior path. This is a genuine simple cycle for **every** choice since the replacement avoids the closing part. Its price interval begins below \(5g\) and ends above \(50g\) for large g. This contains a power of two, a contradiction. It follows that in the cycle and two-label tests W covers \([0,L]\). In the other proper tests it covers the two end intervals, or the entire path if \(L<2\). When \(L<2\) even a full cover is impossible by (3). In all other cases the [cover lemma](jump_projection.md) contradicts the asserted bounds on L.

## 4. The terminal test without an exterior price

In the ordinary path problem, restrict to a component of the union of the limit jump intervals \([x,y]\) when S is nonempty. These components are disjoint closed intervals of length at least one, finitely many by bounded total length. A point outside W in the interior of one is strictly between the tips of some limiting jump. Take the clean interval in §3 strictly inside those two tips. The corresponding physical jump has cost \(o(g)\). It closes the P arc between its tips, including our one varied section. Open choices also miss the jump. Otherwise a path of length at most \(\delta g+o(g)\) from a pole could reach a tip, violating the displacement check on taking \(\delta\) smaller than a quarter of the limiting tip margin.
The same price comparison gives a forbidden power on this one jump cycle. Thus all of that component is covered by W, by closedness including the ends. All tips inside it belong to jumps in the component. Translating the component to start at zero and using the first assertion of the lemma gives length at least three, impossible.

Finally if S is empty, take the original two-open-ball threshold \(r=O(t)\) with fixed positive strict margin \(\mu\) and sufficiently small tolerance. There are no jumps of price through \(\lceil10^6/\mu\rceil r\), since this is \(o(g)\). The [two-route argument](radial_jump_gap.md#6-ordinary-terminal-prices-with-no-fixed-short-closing-path) then compares P to a shortest route between its ends of length at most a. Its displacement test uses just absence of those jumps. Between consecutive times within \(3r\) of P, any gap above \(Mr\), \(M=\lceil1000/\mu\rceil\), gives a simple cycle on the two trimmed arcs with protected prices. Otherwise thinning the near times gives
\[
                       b\le(1+6/M)a+6r .
\]
Since \(a/g\to L-1<2\), this is impossible as well. This proves both results.

## 5. What these estimates do not imply

The factor in (1) is an infimum of fixed coefficients established here, with no claim of a uniform coefficient for the error as \(\eta\downarrow0\). Both results allow isolated missing integers including the powers of two. No single prescribed path in the proof is presumed to make its exterior adjustable as well.
Run [the finite tests](jump_cover_check.py) with Z3. [The receipt](jump_cover_check.txt) covers 41,161 genuine simple reversals with private ears of varying prices, and both sharp continuum examples sampled on 80 grids each. It also records the first feasible integral lengths when all sites or just the two strict end intervals must be covered, allowing repeated destinations. Below the first length all tests start at \(2k-1\) for spacing \(1/k\), since a shorter grid has an uncovered central site. These finite grid minima are exploratory checks only. The proof of the limiting statements is the closed-set argument in [the projection lemma](jump_projection.md).
