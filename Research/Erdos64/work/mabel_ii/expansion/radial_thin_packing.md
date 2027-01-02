# A superquadratic cost for every packed obstruction to thin levels

2 January 2027 UTC. This improves [the earlier all-root packing test](square_packing.md), using [the aggregate interval estimate](aggregate_intervals.md) and [the separated geodesic construction](radial_thin.md#2-a-direct-cycle-obstruction). The gain above the square is present even at the initial rank exponent \(q=2\). The points counted below can have unrelated roots. There is no assumption that their long returns are disjoint.

## 1. The distance test and the count

Let X be a finite simple 2-connected dyadic-free graph of order \(n\le2N\), with z sites below degree three and strict comparison below N. We isolate the exact extra input. At every fixed sufficiently small \(\epsilon>0\), assume strict terminal intervals of the [seed type](cheap_seed.md#1-distance-threshold) with upper coefficient \(2+\xi\) for some fixed \(\xi>0\), with the following [aggregate qualification](aggregate_intervals.md). On any list of pairwise disjoint connected induced tests in X with their own two ends at intrinsic distances \(d_i\ge l\), each missing star at intrinsic distance at least \(d_i-1\) from one end, the total distance at failures satisfies
\[
         \sum_{\rm failed}d_i\ll
          1+z+n\,l^{-p}\ln^C(2l) .                                  \tag{1}
\]
Here \(p=q/(2-\theta)\), \(0<\theta<1/8\), for the available input exponent q. We may decrease p below its supplied value. We use \(1<p<2\). The constants may depend on the fixed inputs. If using just the version with \(\ln(2n)\) on the right, use that logarithm also in the results below. This is the only analytic input after specifying the exponent, including its own order guards.

At integer \(r\ge2\) say x passes if for some o,y,
\[
          d_X(o,x)=d_X(o,y)=j,\qquad d_X(x,y)\ge3r
\]
and x,y are joined on levels at least j from o. For **every** t passing x at pairwise distances greater than \(12r\),
\[
  \boxed{\displaystyle
          tr\ll (1+z)\ln(2r)+n\,r^{-p}\ln^{C'}(2r).}                \tag{2}
\]
For the initial \(q=2\) this gives volume exponent \(1+p\) arbitrarily close to \(31/15\) from below. When the input permits q arbitrarily close to \(15/7\), this approaches \(15/7\). The [quotient iteration](quotient_iteration.md#4-rates-from-the-trivial-starting-power) gives this initial range, with the local logarithm under its extra low-count and partition conditions. More generally the proof below accepts any \(1<p<2\) supplied in (1). In particular [the difference-count iteration](price_difference_seed.md#3-iteration-consequence) supplies **every fixed \(1<p<2\)** with its additional hypotheses. Thus at bounded low count the exponent \(1+p\) can approach three. This use of the local logarithm requires \(z\le\sqrt n\) and the explicit partition input. The global-log version has no such restriction. The conclusion holds without assuming a diameter bound or short generator support through a particular test site.

## 2. One type of failure is entirely local

Use an integer \(l\) large enough in terms of \(\xi\), and choose \(\epsilon<\xi/8\). For a geodesic section of l edges, test the component containing it induced on the intersection of the two open l-balls about its ends, with both ends restored. The geodesic is present. Any site of this component losing an X edge has X-distance at least \(l-1\) from one end, hence its intrinsic distance to that end is at least as large. A success in (1) gives precisely the protected choices needed on this section. Rounding leaves interval excess at least \(\xi l/2\) when \(l\ge12/\xi\).

Count first the centers with \(|B_{2r}(x)|>r^3\). There are at most \(n/r^3\), sufficient since \(1+p<3\). For the others set \(l=\lfloor c_\xi r/\ln(2r)\rfloor\) for a sufficiently small fixed \(c_\xi>0\), absorbing the bounded small r by disjointness.

If a geodesic triangle with its three corners in \(B_{2r}(x)\) has a point farther than \(1000l/\xi\) from the other two sides, then some length-l test fails inside \(B_{6r}(x)\). Indeed all its sides are in \(B_{4r}(x)\) by the distance to a nearer endpoint. Apply the [three-side trimming and activation proof](radial_thin.md#3-trimming-an-arbitrary-triangle), using l in place of its activation length. All the length-l tests there are on original geodesic portions, so their two-ball supports lie inside \(B_{5r}(x)\). If all had succeeded the proof would give one genuine dyadic cycle. The failure can thus be selected in this ball.

Every such center uses a disjoint test. Applying (1) gives (2) for these centers, by increasing the logarithm exponent. For every remaining center all triangles with corners in \(B_{2r}(x)\) obey the indicated bound. This local condition will suffice even though the original high path and root may be arbitrarily far outside the ball.

## 3. The other centers force a genuinely expensive parity

Use \(U=d_X(x,\cdot)\) near one such x, and \(V=d_X(o,\cdot)\) for its own witnessing root. Choose one breadth-first tree from o and return from x to y through the last common ancestor in that tree. This is a simple path with internal sites below level j, hence closes with the high path to a simple cycle. The two ascents from x,y to the common ancestor both have length at least \(3r/2\), since the sum of their equal lengths is at least \(d_X(x,y)\).

Let u be the site r steps up the ascent from x. Let D be the component containing u in the induced annulus \(r\le U\le2r\). Then
\[
                            \operatorname{diam}_X(D\cap\{U=r\})<r/2.     \tag{3}
\]
Indeed connect any two of these sites by a simple path inside D, of length at most \(r^3\). In the [layer estimate by repeated bisection](radial_thin.md#4-layers-and-arbitrary-connected-pieces), only triangles whose corners are on this path or at x are used. Thus the bound there is at most
\[
            (2\lceil\log_2(r^3)\rceil+4)\,1000l/\xi+2<r/2
\]
by choosing \(c_\xi\) sufficiently small. All distances are in the full X, including the ones used in bisection.

Mark precisely the edges from D down to \(U=r-1\). Their parity is nonzero on the physical cycle space. To see this, by (3) every marked edge has its D end at V-level less than \(j-r/2\), so none occurs on the high path. The ascent from x crosses this marked boundary exactly once, at u, since U is the number of steps taken along that tree ascent. The other ascent cannot use it. Its sites at most r steps from y have U at least \(2r\), and its later sites have V below \(j-r\), hence U above r. This gives one odd cycle.

An odd cycle cannot stay in \(B_{2r}(x)\). Within that ball the marked set is **all** edges of the cut of D. Every witnessing simple cycle must thus spend at least r edges of the ball, from a marked edge out toward the first exit. These payments are disjoint at the different centers.

## 4. Length of the common support at a freely chosen scale

Here is the precise cycle-space consequence needed for those remaining centers. For any collection of nonzero binary tests of joint rank h, and any sufficiently large integer L, there is a common representative with at most
\[
                       O\big(hL+1+z+n L^{-p}\ln^C(2L)\big)              \tag{4}
\]
cyclic edges. We give the proof from (1) to specify how the order of the free parameter is used, also allowing the [quotient support estimate](expander_quotient_support.md#1-the-support-bound) at its original exponent when that suffices.

Take a connected minimum-edge support onto the joint image. By [the kernel exchange](expander_quotient_support.md#2-a-replacement-in-the-kernel) it has rank h and \(O(h)\) segments. For any path otherwise off this support of length at most \(5L\) starting on a segment at distance more than \(5L\) from either node, a return to the support is on that same segment, at coordinate displacement no greater than the actual price. This includes a loop segment with both nodes equal. No prescribed basis between deleted vertices is needed.

Keep consecutive L-edge intervals on each segment after omitting \(20L\) at each end, using no intervals on short segments. The omitted length including remainders is \(O(hL)\). Each interval is a geodesic in X. In fact every path of length at most \(4L\) starting at any of its sites can next meet the support only on the same segment, within the number of steps taken in coordinate displacement. Split the path at all its support contacts. Ordinary segment edges and the stated returns each obey this displacement bound, since throughout the test all contacts remain more than \(5L\) from either node.

The two-ball tests of §2 on these intervals are disjoint between segments and between intervals of one segment with at least one intervening interval. To check the latter it is enough to take the left ends, whose positions differ by at least \(2L\), and use the strict open-ball constraint for interiors. Restored endpoints on **other** intervals cannot be in the open balls by the displacement bound. Apply (1) twice, alternating the intervals in each segment. In using the successful intervals simultaneously, even at adjacent intervals open interiors cannot meet by the displacement bound on the first left and second right ends. Every replacement misses the rest of the support outside its own open interval.

Give successful intervals their positive excess and all other edges value \(-1\). On each simple circuit of the resulting compressed graph the sum is negative by actual simple lifting. In particular no digon can lift to a repeated physical unit edge, since the changing intervals have physical lengths at least L. Averaging over binary even sets as in [the support proof](minimum_support.md#4-independent-physical-choices-and-one-averaging-step) bounds the total successful cyclic length by \(2/\xi\) times the fixed cyclic cost. This proves (4). It uses the number of **cyclic** edges only.

Let \(t'\) count the centers of §3. Joint rank is at most \(t'\). Even if a test is dependent on many others, some simple cycle in the representative is odd for it by surjectivity and decomposition. Thus the disjoint payments give \(t'r\) as a lower bound in (4). Use \(L=\lfloor c r\rfloor\), for c sufficiently small after fixing the constants in (4), absorbing the \(hL\) term. This proves (2) for the remaining centers, completing the count.

## 5. Width over many levels and many roots

At any root put \(w_j\) equal to the maximum X-diameter of a single part of level j, using the [high-component definition](radial_thin.md#4-layers-and-arbitrary-connected-pieces). Pick one passing site on each level with \(w_j\ge3r\). A sublist of at least \(1/(12r+1)\) of these levels has index gaps greater than \(12r\). Their sites are physically separated by at least those gaps. Hence
\[
          \boxed{\displaystyle
             \#\{j:w_j\ge3r\}\ll (1+z)\ln(2r)
                                +n r^{-p}\ln^{C'}(2r).}        \tag{5}
\]
In particular, for any fixed \(0<s<p\),
\[
                       \sum_j w_j^s
                       \ll_s n+(1+z)^{1+s}\ln^{1+s}(2n)
\]
under the local-log version of (1). Indeed (4) and §2 at just one passing site give \(w_j\ll (1+z)\ln(2n)+n^{1/(1+p)}\ln^{O(1)}(2n)\). Equivalently, apply (2) at a single passing site. Sum (5) over dyadic r, absorbing the product of \(1+z\) with the second term of the maximum raised to s into the stated bound by Young's inequality and \(s<p\). At \(z=O(1)\) this is an \(O_s(n)\) moment even for some \(s>1\) with \(q=2\).

The argument also bounds **every** sequence of points at strictly increasing distance from any one site, with the witness root at each point free to vary. More generally count passing sites on one geodesic: spacing by \(12r+1\) along it is already physical separation, so (5) applies to their count verbatim. Thus a geodesic of length d at fixed low count has all but \(o(d)\) of its sites avoiding the distance test at any scale with \(n r^{-p}\ln^{C'}(2r)=o(d)\) and \(\ln r=o(d)\), simultaneously over all choices of the witnessing root. No common choice of upper-level routes is assumed.

Conversely the failure of the packing bound would have located separated portions eligible for simultaneous price changes or a more expensive rank representative. Thin levels may still contain many sites with identical shortest-path ancestors. This is a control of genuine distances, with no upper bound on the volumes of those parts.

[Finite geometry checks](radial_thin_check.py) and [receipt](radial_thin_check.txt) test 225 genuinely simple trimmed returns, 177 nonzero local parities, 100 restored two-bank bands and 4,100 disjoint geodesic interiors. Run `python -B radial_thin_check.py` with NetworkX. The synthetic checks test the geometric interfaces only.
