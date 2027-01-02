# Thin geodesic triangles and one tree at every root below the square-root scale

2 January 2027 UTC. This is a direct geometric consequence of [the strict price interval with the improved seed](cheap_seed.md#1-distance-threshold). It works even with the trivial disjoint-path input in the quotient estimate. The key point is to retain a long **separated** geodesic portion while trimming the other two sides, producing a genuine simple cycle on which almost all edges can be adjusted simultaneously.

## 1. Metric conclusion and comparison scope

Let X be a finite simple 2-connected dyadic-free graph on \(n\le2N\) sites, with z sites below degree three. Use the strict numerical one-defect guard below N, the finite local, spread and generator hypotheses of [the improved seed](cheap_seed.md#1-distance-threshold) and the additional physical crossing slope \(2<\lambda\le5/2\) as there. Take \(0<\theta<1/8\) and
\[
 q=1+1/(1-\delta),\qquad
 T_\theta(n)=n^{(2-\theta)/(q+2-\theta)}
       \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n).
\]
At \(\delta=0\) use the trivial path input. At \(0<\delta\le1/4\) use a guarded exponent.

There is a constant C depending only on the fixed inputs such that for
\[
                       H=C(z+T_\theta(n))
\]
every site of any side of any geodesic triangle is within X-distance H of the union of the other two sides. This includes different geodesics to the same pair of vertices. For **each root separately**, form the tree of connected parts of successive high levels as in [the earlier square criterion](physical_squares.md#4-a-tree-of-thin-layers-at-every-root). Each part has X-diameter \(O(H\ln(2n))\), and for all vertices x,y,
\[
          \boxed{\displaystyle
         d_T([x],[y])\le d_X(x,y)\le
                     d_T([x],[y])+O(H\ln(2n)).}                   \tag{1}
\]
In particular for \(q=2\) and **every fixed \(b>15/31\)** both bounds are \(O_b(z\ln(2n)+n^b)\), and the triangle bound alone is \(O_b(z+n^b)\). This follows by choosing \(\theta\) close enough to \(1/8\) and absorbing logarithms. No bound on a maximum degree or on the length of other competing paths is used.

Under the [additional difference-count and aggregate hypotheses](price_difference_seed.md#3-iteration-consequence), use the strict protected interval at every distance at least \(C_b(z+n^b)\) for **any fixed \(b>1/3\)**. The identical geometric argument therefore gives triangle thinness \(O_b(z+n^b)\) and tree error \(O_b(z\ln(2n)+n^b)\), using a slightly smaller power to absorb the logarithm. The local triangle argument needs no simultaneous rank estimate once this individual interval input is available.

## 2. A direct cycle obstruction

Put \(\xi=(\lambda-2)/10^5>0\), and let r be an integer at least \(12/\xi\) and at least the threshold in the [strict seed estimate (1)](cheap_seed.md#1-distance-threshold) for tolerance \(\xi/8\). We use that estimate in X itself. Every two vertices at distance r admit all the actual lengths
\[
        [\lceil(1+\xi/8)r\rceil,\ \lfloor(2+\xi)r\rfloor],
\]
with open interiors in both open r-balls. This interval has excess (upper minus twice lower) at least \(\xi r/2\).

Suppose a simple cycle consists of at most three geodesic arcs and at most three additional paths, called connectors here, of length at most \(4r\) each. Allow stationary connectors, including at direct meetings of two arcs. Require that for any two sites on distinct arcs within distance \(4r\), at least one is an endpoint on its own arc.

Partition each geodesic arc into consecutive r-edge intervals and a possible remainder shorter than r. Drop the first and last full intervals. Drop also every interval having an end within distance r of one of the connector paths. For one connector the arc sites within that distance have coordinate span at most \(6r\) by geodesicity and the connector length. Therefore the total cost omitted on one arc is at most \(3r+3\cdot8r\), counting an extra r at each end of each such coordinate span. Including the connectors on the cycle, the unselected total is at most \(100r\).

We may additionally require that every selected interval endpoint be farther than r from **every endpoint** of every other arc. The connector test already ensures this when endpoints are incident to connectors, including stationary ones. If needed one can also explicitly charge the at most six endpoints as singleton connectors, increasing the unselected bound to \(200r\).

For an interval between coordinates i and \(i+r\) every variable open site is within distance strictly less than r from both these positions. This excludes every other site of the original cycle outside its own open interval. Indeed for other sites on the same arc use geodesicity, for connectors and other arc endpoints use the trimming, and for interiors of the other arcs use the separation condition. Two replacements on different arcs cannot share an interior site, by distance greater than \(4r\) between their selected endpoints. Two ordered replacements on the same arc also cannot share one. That would shorten the arc between the first left endpoint and the second right endpoint to less than \(2r\), although their separation is at least \(2r\).

Thus every simultaneous choice gives **one true simple physical cycle**. The integer interval of sums has excess at least
\[
                 \tfrac12\xi (|C|-200r)-200r.
\]
Nonnegative excess would force a power of two. In particular
\[
                          |C|<1000r/\xi .                             \tag{2}
\]
No use of independent choices in competing cycles has occurred.

## 3. Trimming an arbitrary triangle

Take a geodesic P from x to y and two other geodesics Q from x to w and R from y to w. They can have arbitrary repeated intersections. Suppose a P site p has distance D to \(Q\cup R\) with \(D>10L\), where \(L=4r\).

Take the maximal run of P containing p at distance strictly above L from \(Q\cup R\). Its neighboring sites on both ends, a and b, have distance L to that union. Use the P arc from a to b. It has length at least \(2(D-L)\). From a and b take shortest connectors to \(Q\cup R\), landing at u and v respectively. They avoid its sites before their final contacts. They are disjoint because otherwise \(d_X(a,b)\le2L\). The interiors of these connectors are off the retained P arc, since every site of the connectors has distance at most L from \(Q\cup R\).

If u and v belong to a common one of Q,R, take its intervening geodesic portion. It closes a simple cycle with the two connectors and the retained P arc. The required separation is immediate from the interior condition on that arc.

Otherwise use u on Q and v on R, interchanging names if necessary. Consider the Q and R portions from these contacts toward w. Choose a site q on the first and t on the second within X-distance L, minimizing the sum of the lengths from u to q and v to t on these portions. This is possible by w. Between the two retained arcs \(Q[u,q]\), \(R[v,t]\), every pair of sites other than \((q,t)\) has distance **greater than L** since its total initial length is smaller. Join q,t by a shortest connector. Its interior avoids both retained arcs by the same minimality.

This yields an a-to-b walk using the two original connectors, the two trimmed geodesic arcs and the new connector. Every site of the walk stays within distance L of \(Q\cup R\), so it misses the interior of the retained P arc. The extra connector might meet one of the original two. Erase loops on this walk before closing with P. The interiors of the two other geodesic arcs occur exactly once on the walk, since the original connectors avoided \(Q\cup R\) before their ends, and the new connector avoids those interiors. Hence each such arc survives whole or disappears, and each simple connector contributes at most a contiguous portion. Trivial arcs and connectors can be left as single sites. In particular no erasure removes an edge of the P arc from a to b. We get a **simple** cycle of the type in §2 with length at least \(2(D-L)\). Its geodesic interior separations hold by the choice of a,b,q,t. The argument also covers \(q=t\).

Bound (2) now gives \(D\le 1000r/\xi\). Use the least eligible r and increase the coefficient for bounded orders. This proves triangle thinness with the claimed dependence. The only ambient graph used for price selection was X. The [independent polygon argument](expander_thin_triangles.md) proves the same geometric implication with a different trimming rule.

## 4. Layers and arbitrary connected pieces

For any two sites joined by a simple path of length m, **every** geodesic between them is within distance \(H\lceil\log_2 m\rceil\) of the path for \(m\ge1\). Bisect the path by edges, choose geodesics to the middle site, and use triangle thinness to move any geodesic point to one of the two shorter geodesics within H. At a single edge there is nothing left to prove. This also works for any connected subgraph of order m, with \(\log_2 m\) in this upper bound. No claim that a shortest path stays inside the connected subgraph is needed.

Fix a root o. Split the sites at distance i by connectivity using sites at distance at least i. Suppose x,y lie in the same part. A high-level simple x,y path shows that each point on an X geodesic from x to y has distance at least \(i-E\) from o, where \(E=H\lceil\log_2 n\rceil\). A middle vertex of the geodesic is within H of a vertex on an o,x or o,y geodesic by the triangle bound. That latter site has level at least \(i-E-H\), and hence distance at most \(E+H\) to its indicated level-i end. Consequently
\[
                         d_X(x,y)\le2E+4H+2 .                    \tag{3}
\]
Every part has a unique parent on the previous level by connectivity at that lower threshold. Same-level neighbors lie in the same part. For arbitrary two vertices walk toward o until reaching the level of their lowest common ancestor in this tree. The ascents total their tree distance and land in the same part, giving the upper estimate of (1) by (3). The lower estimate follows by projection of any physical path.

A useful application is that **every** connected set of far sites lying at distance at least i from o projects onto a single part at level i, irrespective of how its shortest ascents are chosen. In particular, at the \(q=2\) input and \(z=o(\sqrt n/\ln n)\) all these projections have diameter \(o(\sqrt n)\). An individual part may still be arbitrarily large in order. Neither (1) nor (3) asserts a lower bound on the vertex expansion of X.

For an actual 2-connected minimum take \(z\le1\), always at its own order. For any induced 2-connected parent or child use its own order and its own number z of low vertices. In a [nested hierarchy](nested_lower.md#1-physical-statement-and-the-returned-alternative) with \(a>1/2\) and \(z\le m^{1-a}\) the same triangle and tree estimates hold at order m at every stage. Thus for every \(b>\max(1-a,15/31)\) the tree error is \(O_b(m^b)\), independent of depth. With the additional inputs the same assertion uses \(b>\max(1-a,1/3)\). At a cutvertex of an ordinary minimum apply these conclusions inside each actual one-defect lobe.

[Finite geometry checks](radial_thin_check.py) and [receipt](radial_thin_check.txt) test 225 genuinely simple trimmed returns, 177 nonzero local parities, 100 restored two-bank bands and 4,100 disjoint geodesic interiors. Run `python -B radial_thin_check.py` with NetworkX. The synthetic checks test the geometric interfaces only.
