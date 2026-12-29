# A uniform price cap on a cyclic chain of terminal tests

This strengthens the [two-sided calculation](double_station.md). Take n stations in circular order. Give them positive integer arm prices \(a_i\), with positive integer step prices \(b_i\) from station i to the next. Fix any \(T\ge1\). Put \(0<s_i\le\min(T,b_i)\) and \(X=\sum_i s_i\). Write \(B_{ij},x_{ij}\) for the clockwise step sums from i to j in b and s respectively, and \(B=\sum_i b_i\).

Assume for every **ordered** pair \(i\ne j\) there is a power of two \(P_{ij}\ge2\) with
\[
           1\le a_i+B_{ij}+a_j-P_{ij}< T+x_{ij}/2.                \tag{1}
\]
Then for an absolute constant C,
\[
 \boxed{\quad X\le CT\quad\text{or}\quad
          \max_i(a_i,b_i)\le CT.\quad}                            \tag{2}
\]
There is no degree bound, graph-order comparison, bound on the ratios of consecutive prices, or test on the entire circumference B in this assertion. The constants below are not optimized. A through interval of signed cost at most \(s_i\) on step i and at most T on each arm gives (1) if the independent sums on each indicated path avoid dyadics. Only one path and its two arms need simultaneous support at any test.

For example, on a genuine logical cycle with a station every at most r logical steps and private bare or weak-interval accesses to a common apex at all stations, take \(T=r\) and let \(s_i\) count the logical steps to the next station. Use weak lows throughout, with one for a bare edge. Every designated arm and step has lower price \(O(r)\) whenever the cycle has more than Cr sites. The bound concerns the chosen prices. It does not restrict arbitrary prices outside the weak intervals.

## Small arms in a well-populated interval

We argue on sequences and use a scale W with \(T=o(W)\). An interval of consecutive stations with total s-length at least \(cW\) and total b-length at most \(KW\) contains a station with arm price \(o(W)\), for fixed \(c>0,K<\infty\). It suffices to show this when the interval is proper. This assertion and the following proof also work on a line.

Put \(m=\lfloor(W/T)^{1/3}\rfloor\). Partition the interval by cumulative s-length into m consecutive subintervals, each of s-length at least \(cW/(2m)\) for large W, allowing shared boundary stations. Each step has s-length at most T. Some subinterval has b-length at most \(KW/m=o(W)\). In each of its outer quarters measured in s, take a step of b-length \(O_{c,K}(T)\), possible by averaging since the s-length of each quarter is much greater than T.

For the two pairs of ends in order \(1,2,3,4\), write \(a,g,b\) for their successive b-gaps. Thus \(a,b=O(T)\), \(g/T\to\infty\), \(g=o(W)\). If every arm cost is at least \(\epsilon W\) for some fixed \(\epsilon>0\), then every preceding power on \(12,34,13,24\) exceeds \(\epsilon W\) eventually. But with errors e in (1)
\[
    P_{13}+P_{24}-P_{12}-P_{34}
                     =2g-e_{13}-e_{24}+e_{12}+e_{34}
\]
is positive and \(o(W)\), since \(e_{13}+e_{24}<2T+g+(a+b)/2\). This contradicts divisibility by the least power. The minimum arm in the interval is therefore \(o(W)\).

## Total step cost

We prove \(B=O(X)\) uniformly as \(X/T\to\infty\). Suppose instead that \(B/X\to\infty\).

First the station positions in b-distance are covered by a bounded number of closed cyclic balls of b-radius \(100X\). To see this, consider pairwise more widely separated positions and restrict to one semicircle of b-coordinates. For any pair in linear order i,j in that semicircle, subtract the two equations (1). We obtain
\[
             P_{ji}-P_{ij}=B-2B_{ij}+O(X),
             \qquad |\text{error}|\le2X
\]
eventually. Also \(P_{ji}+P_{ij}\ge B-2X\). Equal powers therefore imply \(|B-2B_{ij}|\le2X\). Since \(B_{ij}\le B/2\), a strictly smaller \(P_{ji}\) would have a difference of order B in the wrong direction. Otherwise
\[
                        B/4\le P_{ji}\le 3B .
\]
This leaves a bounded number of colors for a pair, using a separate color for equality and otherwise the value of \(P_{ji}\).

By finite Ramsey, unboundedly many separated positions would give five in order with one pair color. The equality color is impossible even on three, since each of two successive gaps would have to be nearly \(B/2\). In any other color Q we have
\[
                 P_{ij}=Q-B+2B_{ij}+\eta_{ij},
                      \qquad |\eta_{ij}|\le2X .
\]
For positions \(1,2,3,4,5\) we get \(P_{15}>\max(P_{14},P_{25})\), and \(P_{24}>100X\) by comparison with \(P_{23}\). Yet
\[
                 |P_{14}+P_{25}-P_{15}-P_{24}|\le8X.
\]
The two smaller powers sum to at most \(P_{15}\), a contradiction. Taking a maximal separated set proves the covering claim.

Consequently deleting a bounded number of individual steps leaves pieces of total b-length \(O(X)\). Indeed merge intersecting covering intervals and omit the steps crossing between successive resulting arcs. If there is only one resulting arc omit the wrapping step. Each deleted step costs at most T in s-length.

It follows that in **every** fixed positive-fraction s-window of the circle there is an arm \(o(X)\). The boundedly many omitted steps have s-total \(o(X)\). Some uncut part of the window still has s-length at least a fixed multiple of X, up to two partial steps. Apply the small-arm observation there.

Here are the final details, with no assumption that B alone avoids powers. Inside one uncut interval of s-length \(\Omega(X)\), take two small-arm stations at b-distance \(o(X)\) in interval order. This can be done by the small-arm observation on arbitrarily many consecutive equal s-portions, taking their number to infinity slowly. Equivalently the proof of the observation produces two such stations by applying it separately on the two halves of the cheap subinterval used there, at scale \(X/m\). Both halves have s-length \(\Omega(X/m)\), b-length \(O(X/m)\) and \(T=o(X/m)\).

Use the reverse arc for this pair. Its preceding power P satisfies
\[
                    P=B+O(X),\qquad B-P\le X/2+o(X).           \tag{3}
\]
Take a fixed number, say 12, of further small-arm stations, one within s-distance \(X/100\) of each equally spaced s-coordinate around the circle. Consecutive chosen stations leave s-gaps below \(X/8\). For every pair of these stations,
\[
                    P_{ij}+P_{ji}=P+O(X).
\]
Since \(P\gg X\) here in the sense \(X=o(P)\), either both powers equal \(P/2\), or one equals P and the other is \(O(X)\). Thus relative to any one chosen station all the others lie in two b-windows of radius \(O(X)\), one at that station and one at its antipode up to \(O(X)\). If only one window is occupied, the long gap between the two extreme chosen positions has preceding power P. If both are occupied, the two gaps between windows each have preceding power \(P/2\). This follows also directly from their lengths \(P+O(X)\) or \(P/2+O(X)\), the small arms and error in (1).

In both cases the total b-length of the one or two gaps is at least \(P-o(X)\). The total b-length of the remaining arcs is at most \(X/2+o(X)\) by (3). But those arcs have total s-length greater than \(3X/4\) and \(b_i\ge s_i\), impossible. This proves the total estimate.

## The individual prices

Still on sequences with \(X/T\to\infty\), every arm is \(O(X)\). Otherwise take an origin with \(c=a_0\gg X\) in the sense \(X=o(c)\). Choose small arms at clockwise s-distances between \(X/100\) and \(X/50\), and between \(X/4\) and \(X/3\), using the total b-bound just proved. Both anchored powers have value \(c+O(X)\), so they coincide. But the increase of their lows is at least the increase in s-coordinate minus \(o(X)\), greater than the second permitted error in (1). Contradiction.

For any chosen origin and any other station i, writing \(x=x_{0i}\), we next have
\[
                             P_{0i}=O(c+T+x).                    \tag{4}
\]
If false, pass to \(P=P_{0i}\) with \(c+T+x=o(P)\). We have \(P\le C_1 X\) with \(C_1\) fixed, by the preceding estimates. Take a station j just counterclockwise from the origin with \(y=x_{j0}>x+2c+2T\), so \(y\le x+2c+3T=o(P)\). The two arcs have disjoint interiors. The crossing comparison of [the double-ray proof](double_station.md#linear-growth-from-any-origin) gives \(P_{j0}=P\). Indeed the crossing low exceeds P by more than \(T+(x+y)/2\), forcing its power to be at least \(2P\). The expression \(P+P_{j0}-2c+e_{0i}+e_{j0}\) then excludes \(P_{j0}\le P/2\), and if \(P_{j0}\ge2P\) the low is above that larger power by more than the permitted error but below its double.

Take a fixed \(0<\alpha<\min(1/128,1/(4C_1))\). For every station k with clockwise s-distance \(z\in[\alpha P,8\alpha P]\) the same comparison, reversing the roles of the two sides, forces \(P_{0k}=P\). The anchored errors total at most \(2T+(y+z)/2<P/4\). The arcs fit since \(y+z<X\). On the first window \([\alpha P,2\alpha P]\) the total b-cost is \(O(P)\) by this common power. There is a station k there with arm \(o(P)\), hence \(B_{0k}\ge P-o(P)\). At a later station l with \(x_{0l}\in[7\alpha P,8\alpha P]\) the error relative to P is at least \(x_{0l}-x_{0k}-o(P)>T+x_{0l}/2\), impossible. This proves (4).

Finally, if \(c/T\to\infty\), look clockwise out to s-distance \(\delta c\) for a fixed sufficiently small \(\delta>0\) so the arc fits. The anchored powers lie between \(c/2\) and \(O(c)\), a bounded number of possibilities. Use more than this many geometrically spaced windows \([4^{-j}\delta c,\frac32 4^{-j}\delta c]\), \(j=1,2,\ldots\), with their number fixed first. Each has s-length of order c and b-length \(O(c)\) by (4). Choose an arm \(o(c)\) in each. For two chosen stations in order, the increase in anchored lows is at least \(x_{0j}-x_{0i}-o(c)\), exceeding the second error since \(x_{0i}\le3x_{0j}/8\). Thus all chosen powers are distinct, impossible. This bounds the arms by \(O(T)\), and (4) on successive stations bounds each step by \(O(T)\). The contradiction to a sequence with both ratios in (2) diverging proves the assertion.

The same small-arm observation and last two comparisons give an **absolute** \(O(T)\) bound on every arm and every step on a doubly infinite chain with \(x\) diverging on both tails. In that case neither the total-cost argument nor a cap on the origin is needed before (4), since the comparison windows always fit.
