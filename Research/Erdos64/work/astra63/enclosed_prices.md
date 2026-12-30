# A genuine defect ring at the nearly linear scale

29 December 2026 UTC. This is the application of [near-linear pricing](nearly_linear_prices.md) to [Vivian 470's real ring](https://github.com/EvanDashRust/Conjecture-Killers/blob/5eb87bad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-470.md) and [473's enclosed route](https://github.com/EvanDashRust/Conjecture-Killers/blob/5eb87bad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-473.md). It uses a single interval on a **chosen logical route**, then the gaps in the other blocks. No terminal interval hypothesis is imposed. In particular this includes roots with no bivalent test license at their own order plus one.

## 1. An enclosed route

Let N be the one-defect minimum. Take actual ordinary derivations of order strictly below N. Write M, K and R as in [near-linear pricing](nearly_linear_prices.md), taking their maxima over this family. Put \(L=\lceil\log_2(2M)\rceil\). Write \(\bar R=\max(3,R)\).

Let X be a raw body having the following actual exterior. There are k separate ordinary bodies from the family and u fixed unit costs, \(u-k\le\zeta\) with \(\zeta\ge0\). Every X price and all combinations of the exterior prices give simple cycles with these joins. Retain the whole exterior interiors and X together within an order of at most N. This is the support condition of Vivian 473, and applies to a proper X with the actual immediate-parent return. In particular all exterior menu gaps are at most K by [switching at true minima](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima), including at roots.

On any logical terminal route of r slots in X, its total maximum price p satisfies
\[
                           p=O(r+\zeta+\bar R L).               \tag{1}
\]

Indeed unpack the route as h raw terms of maxima \(p_i\le\bar R\) with v actual units. Each term lies in a slot of an opened circuit. We have \(v\le h+r,\ A=\sum p_i,\ p\le 2A+r\). If \(A/2< K+2E(\bar R)\) the conclusion is immediate with the [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) \(E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil)\), since \(K\le\bar R\) and \(\log(2\bar R)=O(L)\). Otherwise that exact sum offers an interval of width at least K, by the raw diameter bound of half the maximum. This absorbs every exterior menu from minimum through maximum by overlapping or abutting translates. Its cycle excess after paying all units is at least
\[
                  h+\gamma A+k-u-v-3E(\bar R)
                               \ge\gamma A-r-\zeta-3E(\bar R)
\]
by the charged margin on each raw body. It must be negative. This proves (1), without using any bound on an individual exterior maximum.

For \(\zeta\le M+1\), the enclosed tile proof in Vivian 473 gives \(r=O(M L^2)\). To recall the only needed change to [the proper traversal proof](unrestricted_paths.md), the original extra bill of \(M+1\) there was the units minus the count of exterior terms, exactly what \(\zeta\) now pays. The slot maxima on X itself have polynomial bounds independently, so the logarithmic budget still fits. Thus (1) controls **every** root terminal path in this case, and [the ten-cycle cover](unrestricted_paths.md#2-arbitrary-paths) gives \(O(M L^2+\bar R L)\) total price on every simple logical path of this opening. All prices on covered edges can be taken at true maxima in each separate test.

## 2. All roots together

Let H attain the one-defect minimum with the usual tie-break and suppose it has a bivalent q. Use [the chain of H minus q](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) with nonbridge blocks \(X_i\) and their true raw maxima \(b_i\). The whole cycle family traversing q pays at most one more unit than the number of blocks. Each block thus has an exterior as in Section 1 with \(\zeta\le2\). If using the triangle-deleted variant of Vivian 470 take the shorter return and allow two more units in the whole cycle than blocks, so \(\zeta\le3\). The other return increases the maximum by at most one. Use M, K and R across these actual root blocks and their derivations. We claim
\[
                         \sum_i b_i=O(\bar R L+M L^3).          \tag{2}
\]

Choose in each root a logical route attaining \(b_i\), of length \(r_i\le U=C_1 M L^2\) by the preceding argument, with \(U\ge1\). Take a fixed \(C_2>100/\gamma\) and select **all** roots with \(b_i>C_2 U\). Expand the selected routes one step into raw bodies inside their slots and genuine units. Write S for the selected index set, A for the summed exposed raw maxima, and T for the unit count minus the raw count on the entire ring after this expansion. Unselected roots count as single raw terms.
\[
       \sum_S b_i\le2A+U|S|,\qquad T\le2+(U+1)|S| .
\]
Consequently \(T\le2+4A/(C_2-1)\). All A terms are bounded individually by \(\bar R\).

Use the same two cases as for (1). Either \(A=O(K+E(\bar R))\), or the reserve absorbs all unselected **whole roots**, giving \(\gamma A\le T+3E(\bar R)\). Thus \(\sum_S b_i=O(\bar R L)\). For the other family return to the original ring and activate exactly those roots, now all of maximum at most \(\lceil C_2 U\rceil\). Either their summed maxima are \(O(K+E(\lceil C_2 U\rceil))\) or the unexpanded large roots can be absorbed, giving the same bound using \(T\le2\) on the original ring. This is \(O(K+ML^3)\), proving (2). No many-root price charge was counted twice in a single test.

The circumference of H is therefore \(O(M L^C)\) for an absolute C. Cycles within a root block cost at most R, and those using the ring are covered by (2) and the unit count. The [order conversion of Vivian 467](https://github.com/EvanDashRust/Conjecture-Killers/blob/5eb87bad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-467.md) on the individual blocks gives
\[
                  N\le3+O(\bar R L+M L^3)\,3^{\bar R}.
\]
This uses the number of blocks bounded by the sum of their positive maxima and permits overcounting any actual identifications.

In particular the price conversion only needs a ceiling on the logical parameter in the genuine-defect branch. The exponent constants have not been evaluated. The separate cubic minimum with **no** bivalent is outside this ring argument. [Finite checks](check_enclosed_prices.py) and [receipt](check_enclosed_prices.txt) concern only the two budgets and inclusion of the endpoints.
