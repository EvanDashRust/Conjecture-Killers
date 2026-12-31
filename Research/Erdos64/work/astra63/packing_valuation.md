# A cycle-packing score and two barriers to an algebraic proof

31 December 2026 UTC. An alternative finite line after [the even support theorem](dyadic_support.md). This records counterexamples to two proposed inequalities. They are **not** counterexamples to Erdős–Gyárfás.

## 1. A sufficient inequality

For a connected cubic graph G let
\[
             \mu(G)=\max_{\mathcal C}\sum_{C\in\mathcal C} d(|C|),
                   \qquad d(j)=2^{\nu_2(j)},
\]
over vertex-disjoint cycles. This is also a maximum over binary even subgraphs scored **component by component**, since a nontrivial component in such a support is a simple circuit. If no dyadic occurs then \(j\ge3d(j)\) on every cycle, so \(3\mu\le n\). A theorem \(3\mu>n\) for cubic graphs would suffice for the cubic case. No such theorem is proved. Using the two-part of an entire disconnected support can only detect a dyadic *total*.

## 2. A family below half the order and below the cycle rank

Take the following simple unit graphs, using bivalent vertices as free ports.

* Form T from two disjoint triangles by connecting them with two disjoint links of lengths one and two at different corners. It has seven vertices, with three ports, and \(\mu(T)=2\).
* Form D from two copies of T. In each T leave the internal vertex of its two-edge link free. Join the remaining two ports across copies by disjoint links of lengths one and two. D has fifteen vertices and three ports. It has \(\mu(D)=4\) and no dyadic cycle.
* For a seven-vertex graph E with one port use the edges \(63,56,12,46,52,34,51,32,40,10\), writing endpoints together. Here \(\mu(E)=4\). In particular E **has** a square.

These small values can also be seen directly. Each T has the two triangles and otherwise uses both links with two turns of length one or two, giving five through seven. A cycle using both links between T copies uses the two unjoined corners in each T. Its path in that T crosses just one internal link, using at least one edge in each triangle. This leaves no disjoint cycle in that T. Its length in D is nine through fifteen, contributing at most four. The four triangles attain four. In E a cycle of length six or seven leaves no further cycle, and a square could beat four only with a complementary triangle. Its only square is \(6,3,2,5\), meeting both triangles.

Now take a tree with t trivalent vertices and \(t+2\) leaves, \(t\ge1\). Replace each trivalent vertex by D and each leaf by E, joining the indicated ports by bridges. The result is connected, cubic and simple, and
\[
                n=22t+14,\qquad
                \mu=8t+8 < n/2 < r=11t+8 .
\]
Indeed the bridges cannot occur in a circuit. Thus the stronger conjectured inequalities using half the order or the full cycle rank fail even with actual unit lengths. This family still has \(3\mu>n\). The bridge structure matters here.

## 3. The weighted third also fails

Give edges positive integer prices, test d at the *price sum* of each cycle, and still normalize by the number of original vertices. The triangular prism with both triangles of constant edge prices, respectively one and three, and the three matching edges of price one has \(\mu=2\). Its triangles have prices three and nine. A cycle crossing between them has exactly two matching edges and price \(2+a+3b\) with \(a,b\in\{1,2\}\), hence six, seven, nine or ten. It excludes any disjoint cycle. Split one edge of price three into two of prices one and two. Join two copies of the resulting graph by one bridge at the new sites. This weighted cubic graph on fourteen sites has \(\mu=4<14/3\) and no dyadic *price*. Subdividing the nonunit edges introduces bivalents. The graph with every edge charged one has squares, so this gives no unit obstruction.

## 4. Checks and search boundaries

The [standalone Python check](check_packing_valuation.py) and [receipt](check_packing_valuation.txt) enumerate simple cycles and optimize disjoint subfamilies, including the first tree example, independent of the exploratory binary basis code.

[Sample search](mu_cubic.cpp) scans Gray-code changes of cycle basis coordinates on randomly paired sockets, rejecting loops, parallel edges and disconnection. Its early exit once the best known value and the rank threshold are both exceeded is for minimizing over the sample. The reported minimum and the threshold counts do not require larger scores. The exploratory commands used were

~~~text
mu_cubic 4 30 800 0
mu_cubic 5 35 2000 1
mu_cubic 4 36 2000 2
mu_hill 8 24 60 2 5000
~~~

The last argument of the first three runs counts bivalents. Only compatible parity orders are sampled. No connected cubic sample in the first run fell below rank. The two-bivalent run included a fourteen-site example below rank. A [two-edge switch search](mu_hill.cpp) then found the fifteen-site piece inside a twenty-two-site graph with two bivalents. The random and optimization runs are **not exhaustive**. Their results supplied constructions for the separate finite checks. Do not infer a lower bound on every graph from these samples.
