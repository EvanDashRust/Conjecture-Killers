# A strict ratio below two at all adjacent gaps

2 January 2027 UTC. This improves [the jump argument](radial_jump_gap.md) by a fixed positive margin. It uses compactness of tip coordinates in a square. No limit of graphs or of orders in a comparison premise is used. The only price assumption remains the [one-scale protected interval](radial_jump_gap.md#1-statement).

## 1. Result

Use the notation, graph and guard of [the factor-two result](radial_jump_gap.md#1-statement). Thus at some integer r above the fixed rounding threshold every pair at actual X-distance r has all protected simple prices from \((1+\epsilon)r\) through \((2+\mu)r\), where \(0<\epsilon<\mu/10,\ 0<\mu\le1/2\). There are constants \(\lambda>0\), \(C<\infty\) depending only on the fixed slopes such that
\[
                         \boxed{b\le(2-\lambda)a+C r.}          \tag{1}
\]
This holds in all three cases of that note, taking \(r\ge h\) for the proper test with exterior connections. In particular the cases include consecutive lengths of cycles through **one given edge**, as well as the set of lengths of all simple cycles. Use \(\lambda\le1/2\) by weakening. The constants here have not been evaluated. With the [protected power hierarchy](restart_power.md#4-physical-implications-and-remaining-gap), also available on [the alternate unweighted inputs](restart_unweighted.md), the additive term can be \(O_c(z+n^c)\) for every fixed \(c>0\), plus \(O(h)\) at the proper test.

Take a contrary sequence with proposed \(\lambda\to0,\ C\to\infty\). Then \(r=o(b)\) and \(a/b\to1/2\), by the preceding factor-two theorem. Make the same choices of P and allowable replacements as in [§2 there](radial_jump_gap.md#2-the-path-and-the-prohibited-shortening), decreasing both prices by one in the cycle case, taking the actual least high price if necessary in the proper case. These choices preserve the denial and the ratios. Now with \(g=b-a\) we have
\[
                      r/g\to0,\qquad a/g\to1,\qquad b/g\to2.
\]
Keep \(K=\lceil10^6/\mu\rceil,\ R=Kr\). A jump is an allowed proper P ear of price at most R shorter than its P span. Its span is at least g plus its price. In the proper test add the coordinate interval between g and a to the excluded positions for choosing r-windows. This interval has length \(o(g)\). Away from it and the end collars a first exit to a third label is impossible by the same two-continuation argument. Indeed two prices below b would have to be at most a, putting the last P site between g and a. Thus the first-shortening checks of that note still hold, enlarging all these and all other exclusions by \(4R\).

If no jumps exist, the closing argument or the thinning of the lower geodesic in [§§5–6 there](radial_jump_gap.md#5-a-short-closing-edge-or-an-exterior-of-cost-at-most-r) still works. In the former proof a loss of \(o(g)\) edges for the additional collar is harmless, and in the latter the final \(b\le(1+6/M)a+6r\) contradicts the limiting ratio. Pass to a sequence with jumps.

## 2. A closed limiting tip set

Represent every jump with P tips \(x<y\) by
\[
                                (x/g,y/g-1).
\]
These are in a fixed compact square eventually. Take a subsequence with nonempty compact limit S in Hausdorff distance. For example take successive subsequences keeping fixed occupied cells in each bounded dyadic partition of that square and use a diagonal subsequence. The resulting finite sets are Cauchy in Hausdorff distance. Equivalently every point of S is approached by jumps along the sequence, and every jump is within a common \(o(1)\) of S. We have
\[
                  S\subseteq\{(x,v):0\le x\le v\le1\}.
\]
The variables in S are now normalized real coordinates. For any two elements
\[
       (x,v),(x',v')\in S,\quad x<x',\ v<v'
                   \quad\Longrightarrow\quad
                         (x'-x)+(v'-v)\ge1.                    \tag{2}
\]
Indeed use approximating jumps and the proof of [the reversal inequality](radial_jump_gap.md#3-two-families-of-approximately-nested-jumps). When their original P intervals are disjoint or touch, the displacement sum already exceeds g. On interleaving intervals with disjoint interiors the reversal is allowed. If their ears meet internally, each side's tip displacement is at most \(2R\) or at least g by switching the two approaches on that side. This last alternative allows \(a\ge g\), with no change to (2).

Call two elements comparable if both coordinates increase strictly from one to the other. An antichain has no comparable pair, including no restriction on two points with a common coordinate. The set S is covered by **two compact antichains and finitely many points**.

Indeed if no chain of three exists, separate elements without a predecessor from the remaining ones and take closures, which preserve the antichain condition. Otherwise (2) forces the first and last elements of a chain of three to be \((0,0),(1,1)\), with the middle on the line \(x+v=1\), \(0<x\le1/2\). Comparison with the two extremes shows that every point of S is on one of
\[
            x=0,\qquad v=1,\qquad x+v=1 .
\]
Each gives a compact antichain on intersecting S. If one of the two edge sets has no point in the relative interior of the edge, the claim follows. Otherwise take \((0,w),(t,1)\) with \(0<w,t<1\), and one of the middle points \((x,1-x)\). By (2),
\[
                  w\le t,\qquad w\ge1-x,\qquad t\le x .
\]
For instance \(w<1-x\) would make the first and middle points comparable with total displacement \(1-w<1\). Thus \(w=t=x=1/2\). This is true for all such choices and S is finite, proving the claim also in this case.

## 3. A jump with no open interval of clean coordinates

Use a cover as above, with a nonempty first antichain and any exceptional points outside both. If S is finite one may simply include one of its points in the first antichain. Assign each actual jump to a nearest point of S and one of the corresponding families. For jumps assigned to an exceptional point exclude their tips as usual but ignore them when selecting the opening cycle. These extra exclusions occupy only a fixed finite number of intervals of total length \(o(g)\). Some nonexceptional jump exists eventually by approximation of a point of the first antichain, at positive distance from the finite exceptional set.

On each family of ordinary jumps (those assigned to the same antichain), a jump of larger or equal span has left tip no farther right than the other left tip up to \(o(g)\) and right tip no farther left up to \(o(g)\), uniformly. If not, both assigned coordinates would increase strictly, impossible. This gives [the two-interval covering estimate](radial_jump_gap.md#3-two-families-of-approximately-nested-jumps) on any sublist of the family, with error \(o(g)\). The total length of the two covering intervals is at most the difference of the largest and smallest spans plus this error.

Use the same least span m, first dyadic \(D\ge m+(K+4)r\), upper cutoff \(B=D-(K+4)r\) and largest span \(s\le B\) as in [the jump cycle proof](radial_jump_gap.md#4-one-physical-jump-cycle-reaches-the-chosen-power), on nonexceptional jumps only. Tile the P arc of this last jump by consecutive r-windows. Keep all the complete ones avoiding the required neighborhoods of the excluded positions, **including** the exceptional tips. Their total edge length T satisfies
\[
                         T\ge s-2(s-m)-(b-B)_+-o(g).             \tag{3}
\]
Indeed spans through B cost \(2(s-m)+o(g)\) in the two antichains. The larger spans in the chosen antichain contribute only near the two tips of the arc, while those in the other antichain cost at most \((b-B)_++o(g)\). All expansions and window rounding at this bounded list of intervals are \(o(g)\).

The original cycle costs at most \(D-4r\). If \(s+(1+\mu/2)T\ge D\), the exact integer calculation of that same proof gives a dyadic using just this jump and the simultaneous windows. Thus
\[
                    \mu T/2
                    \le D-2m+(b-B)_++o(g)\le o(g)
\]
as an upper bound, since \(D\le2m+O(R),\ b\le2m+o(g)\). Hence \(T=o(g)\).

Take a further subsequence such that the normalized tips of the chosen jump tend to \((u,v)\in S\). Let X' and V' denote the two coordinate projections of S, compact subsets of \([0,1]\). The estimate \(T=o(g)\) gives
\[
                     [u,1]\subseteq X',\qquad [0,v]\subseteq V'. \tag{4}
\]
For example if an open subinterval of \((u,1)\) missed X', take a smaller closed interval of positive length at positive distance from X' and both ends of \((u,1)\). After scaling it lies inside the chosen arc and misses the jump-tip neighborhoods, since the other tip coordinate is at least one in these scaled P coordinates. It also avoids the beginning, end and central collars. The fixed tiling would have retained order g there. The proof for the right-hand rail uses \((1,1+v)\). Closedness gives endpoints except possibly at a singleton, where the indicated coordinate is already attained.

## 4. The only possible full projection and its real closing cycles

By (4) S contains \((0,0)\) and \((1,1)\). Thus any point with \(x>0,\ v<1\) has \(x+v=1\) by (2). If \(u>0,\ v<1\), choose \(0<w<\min(v,1/2)\). A point with second coordinate w exists by (4) and must be \((0,w)\). But it is comparable to \((u,v)\) with displacement \(1-w<1\), impossible.

Thus \(u=0\) or \(v=1\). We can assume \(u=0\) by reversing P, which transforms a limiting point into \((1-v,1-x)\). We have \(X'=[0,1]\). Every point with first coordinate \(x>1/2\) must have second coordinate 1. An interior point with \(x>0,\ v<1\) would be comparable to \((3/4,1)\) at displacement \(3/4<1\). Thus every point with \(x>0\) has second coordinate 1. A point \((0,w)\) with \(0<w<1\) is now impossible by taking \((w/2,1)\), since the displacement is \(1-w/2\). Consequently
\[
                       S=\{(0,0)\}\ \cup\ ([0,1]\times\{1\}).
\]

This last set gives the contradiction directly. Take a dyadic \(P_*\) in \([3g/2,3g)\), on a subsequence with \(P_*/g\to t\in[3/2,3]\). We need \(1<s_*<2\) and
\[
                         0<t-s_*<1+\mu/2 .
\]
These are possible even at \(t=3\), using the strict slope. Choose actual jumps tending to \((2-s_*,1)\). Their spans divided by g tend to \(s_*\), and their prices divided by g tend to zero. Their P arcs contain every fixed closed subinterval strictly inside the scaled interval \((1,2)\) eventually. This interval has no possible limiting jump tips, since the second projection consists just of zero and one. Use such a subinterval of length \(\ell<1\) with \((1+\mu/2)\ell>t-s_*\). The r-windows in it supply every increment from \(\lceil\epsilon r\rceil\) up to at least \((1+\mu/2)(\ell g-O(r))\) on that **single chosen jump cycle**. This includes the precise positive integer needed to reach \(P_*\) eventually. We have reached a contradiction in every case, proving (1).

## 5. Checks

Run `python -B radial_jump_check.py` with NetworkX. [The script](radial_jump_check.py) and [receipt](radial_jump_check.txt) cover 4,828 compatible point lists on finite grids, 500 actual reversals, 2,200 selected jump windows and 328 genuine cycles from trimmed connectors. These tests isolate the geometric assertions, without imposing the large-order price input on the fixtures.

Both extreme points in §4 are essential to that argument. For example on the grid of side three the list
\[
                (0,1),(0,2),(0,3),(1,1),(2,3),(3,3)
\]
meets the scaled displacement rule and covers all integer first coordinates. It omits \((0,0)\) and does not have the extremal form. The use of (4) includes this endpoint even when one of its two displayed intervals degenerates to a singleton.
