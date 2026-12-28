# The six single turns pay for a simultaneous double visit

This is a finite local result. Use the setting of [the four-shore margin](four_shore_margin.md). A shore K is simple with four distinct bivalent ports, cubic elsewhere, no cycles of lengths 4, 8 or 16, and
\[
                 3|U|-2|E(K[U])|\ge4\qquad (|U|\ge2).
\]
In particular it is 2-connected and every nonempty set missing all ports has at least three boundary edges. The six single turns have genuine shortest and longest prices \(d_{ij},B_{ij}\), without forbidding the other ports internally. Use
\[
  w_{ij}=B_{ij}-2d_{ij}-1,\qquad S=\sum_{i<j}w_{ij}.
\]
The cited theorem gives \(B_{ij}\ge13,\ w_{ij}\ge1\). These are the only single-price estimates needed. For a port matching M let \(a_M,b_M\) be the least and greatest **total** prices of two vertex-disjoint paths realizing that exact matching, when feasible.

**Theorem.** At least two of the three matchings have
\[
                         a_M\le S-2.                            \tag{1}
\]
By [every feasible steps](every_feasible_steps.md) every feasible matching has \(b_M\ge a_M+1\). Consequently for each of these two choices
\[
                S+(b_M-2a_M-2)\ge1.                           \tag{2}
\]
The two units in the double term are the real edge cost per two visits. No minimum on a single path is treated as part of a disjoint pair.

## Two elementary comparisons

For a matching i write \(D_i,B_i\) for the sums of the two *individual* shortest and longest prices and \(w_i=B_i-2D_i-2\). In particular \(D_i\le a_i\) when feasible, \(w_i\ge2\), and \(S=w_i+w_j+w_k\) for the three matchings. For any indexing
\[
                       B_i\ge D_j+D_k .                        \tag{3}
\]
Indeed, either path of type i can pass through either of the remaining ports by 2-connectivity. Its maximum is at least the average of the two routes via each such port, charging the separate distances as lower bounds. Adding for the two paths gives (3).

Next prescribe a split into two left and two right ports. Denote the two crossing matchings by i,j. Suppose there is no left-right vertex separator of size two except a whole pair of left or right ports. By the [chart lemma](chart_ports.md) there are two three-channel charts whose two omitted types make one matching, say j. In each chart the other matching i has both routes simultaneously disjoint. Write a for its minimum disjoint total. In a chart the omitted single type can be traversed along the three channels in succession. Thus
\[
                      B_j\ \ge\ 2a + D_j .                    \tag{4}
\]
This keeps the cost of **both** disjoint transits in each chart. The charts themselves can use different interior sites.

## With no nontrivial two-edge cut

A cut is nontrivial if both sides have at least two sites. When there is none the chart comparison works for each split. Here and in the layer proof use the majority assignment of [four shore margin](four_shore_margin.md). For clarity, a pair of adjacent ports would be a nontrivial cut by itself. For a putative two-vertex separator leaving a port on each side, allocate the remaining components to their sides and assign the two deleted vertices to their neighbor majority. If adjacent to one another they can be put together at cost at most two by using the at most four other incidences. If nonadjacent each costs at most one. Each side still has at least two sites. Indeed if it retains only one of its two ports, the separator contains the other and cannot isolate the retained one since they are not adjacent. This yields the excluded two-edge cut.

Apply (4) for a specified split. Apply it again to the two matchings i,k under their own split. In one notation the second bound is \(B_k\ge2D_i+D_k\), and (3) gives \(B_i\ge D_j+D_k\). The other notation interchanges i,k in these two inequalities. Either way \(w_i+w_k\ge D_j-4\). With \(w_j\ge2a-D_j-2\) this yields
\[
                           S\ge2a-6 .
\]
This is at least \(a+2\) when \(a\ge8\). If \(a\le7\), \(w_i\ge24-2D_i\ge24-2a\) already suffices. Every two choices of matchings form a split, so at least two matchings satisfy (1).

## A chain across a nontrivial two-edge cut

Take two opposite pairs of ports separated by some nontrivial two-edge cut. All such cuts separating a prescribed first and last port have nested left shores by the cut argument in [four shore margin](four_shore_margin.md). Indeed crossing cuts would give four nonempty corners of boundary two, and each would have to contain a port, hence exactly one and then be a singleton by the cost bound. This would give only four sites. Every nontrivial cut carries two ports on each side, so no cut can give a different partition of the ports. Use all cuts separating the two pairs, including the initial choice, to obtain \(L\ge2\) consecutive layers with two-edge seams. No edge skips a layer, since that would make an internal difference have cost at most two. Each layer has cost four. A two-site layer is one edge, called bare, and no two such layers are adjacent by square exclusion. In a bare layer its two sites form both boundary pairs, with a trivial disjoint through matching of price zero.

Each nonbare layer has the same four-port hypotheses as K, and (4) holds between its entering and exiting pairs. For the latter assertion use the majority assignment above with all earlier layers kept on the left and all later ones on the right. Each side contains at least one surviving vertex of this layer. If a terminal layer had its two outer ports adjacent it would already expose a two-site initial or final layer, so at an outer end the singleton issue is excluded as before. A separator would refine the chosen consecutive cuts. The layer properties follow also directly by applying the cost bound to subsets of a cost-four set. In particular a leaf would leave cost three after its removal, and a bridge would split the cost into a sum of six over two nonsingletons.

In a nonbare layer choose the crossing matching i from (4), with simultaneous cost a, and put
\[
 x=D_j,\quad y=D_i\le a,\quad p=\min(x,y),\quad M=\max(B_i,B_j),
 \qquad W=2M-4p-4,\quad Z=w_i+w_j .
\]
Then \(W\ge Z\), \(Z\ge4\), and
\[
               M\ge \max(26,2a+x),\qquad Z\ge2a-x .            \tag{5}
\]
For a terminal layer put E equal to the shortest single price between its two **outer** terminals within that layer. The triangle inequality via either of the two other tips gives \(2E\le x+y\).

We need the following estimates.
\[
\begin{array}{ll}
 W\ge a+5, & (W+Z)/2\ge a+2,\\
 W\ge E+5, & (W+Z)/2\ge E \quad\text{at terminal layers}.
\end{array}                                                       \tag{6}
\]
Indeed \(W\ge\max(48-4a,2a-4)\), proving the first inequality by integrality. Also
\[
 (W+Z)/2\ge\max(26-2a,\ 3a+x/2-2p-2)
            \ge\max(26-2a,\ 3a/2-2)\ge a+2 .
\]
Since \(2a+x-2p\ge\max(a,x)\ge E\), one has \(W\ge 2E-4\) and \((W+Z)/2\ge E\). The uniform bound \(W\ge14\) gives the remaining claim at \(E\le9\), and \(2E-4\) works thereafter. For a bare layer take
\[
                  a=0,\quad E=1,\quad W=0,\quad Z=-6 .
\]
Here one matching uses two trivial passages, and the other uses the same edge in the two separate single-path tests. The latter is never used for a double passage.

### Paying the seams

The independent simultaneous layer choices concatenate across all seams into one of the two crossing matchings of K, with price
\[
                    A=\sum a+2(L-1).
\]
In addition the same-side matching is feasible by two paths within the first and last layers, of total cost \(E_1+E_L\). These two matchings are different. We show S pays both, with two units spare.

Write \(S_{\rm cross}\) for the sum over the four crossing **single** types of K. At any one chosen layer r,
\[
                 S_{\rm cross}\ \ge\ Z_r+\sum_{\nu\ne r} W_\nu .   \tag{7}
\]
For the four maximum tests across K use the larger matching sum in each layer other than r. At r switch between the two local matchings. Composing permutations across seams gives the two different global matchings. Each track by itself is simple. Thus the four maxima sum to at least twice the sum of M outside r, plus both matching sums at r and \(4(L-1)\) seam edges. Use the smaller matching sums and switch at r for the four minimum tests, getting the reverse bound. The cost of subtracting twice those minima and the four single-turn units is four per layer, giving (7). This use of single paths requires no simultaneous disjointness.

If all layers are nonbare, average (7) over r and use \(L\ge2\), \(W\ge Z\). By (6) we get \(S_{\rm cross}\ge A+2\) and \(S_{\rm cross}\ge E_1+E_L\). The other two single terms sum to at least two.

Otherwise use a bare layer for r. Let n be the number of nonbare layers, b the number of bare layers, and t the number of bare terminal layers. Thus \(n\ge1,\ b\le n-1+t\). A bare terminal layer makes that pair adjacent in K and hence supplies \(w_{ij}\ge10\) by \(B_{ij}\ge13\). The two same-side terms therefore sum to at least \(2+9t\). From (6) and (7),
\[
 \begin{aligned}
 S-A &\ge 5n-6-2(n+b-1)+2+9t \ \ge n+7t,\\
 S-E_1-E_L &\ge 5n-6-t+2+9t=5n-4+8t .
 \end{aligned}
\]
Both are at least two since \(n=1\) requires \(t\ge1\). This proves (1).

## Proportional payment

In fact both certified choices give \(S+(b_M-2a_M-2)\ge S/32\). Here is a calculation to keep this independent of the order or number of layers. Let a be the certified price, possibly above the true minimum, and put \(g=S-a\ge2\). We show \(S\le16g\), so the actual margin is at least \(g-1\ge S/32\).

* Without a nontrivial cut, \(S\ge2a-6\) gives \(S\le2g+6\).
* In a chain without bare layers the average in (7) is a sum of \((1-2/L)W+(2/L)(W+Z)/2\). For the crossing choice (6) gives \(S\ge A+3L-2\), counting the other two terms. Also \((W+Z)/2\ge 3a_\nu/2-2\) in each layer, giving \(S\ge3A/2-5L+5\). Thus \(L\le g\) and \(S\le3g+10L-10\). For the same-side choice, each terminal layer has \((W+Z)/2\ge 2E-a_\nu\) by (5) and \(x\ge2E-a_\nu\). It also has \((W+Z)/2\ge E+a_\nu/2-2\) by the displayed bound after (6), since \(2E\le x+a_\nu\). Combining gives \((W+Z)/2\ge4E/3-4/3\). Thus \(S\ge 4(E_1+E_L)/3-2/3\), yielding \(S\le4g+2\).
* In a chain with a bare layer, \(L-1\le2n\) and \(S\ge2\sum a_\nu-4n-4\) yield \(S\ge2A-12n-4\) at the crossing choice. Since \(g\ge n\), one gets \(S\le2g+12n+4\le16g\). At the same-side choice use \(W\ge2E-4\) at both ends, which also holds at a bare end. Thus \(S\ge2(E_1+E_L)-12\) and \(S\le2g+12\).

## Averaging actual double visits

Partition a physical graph into disjoint K sites as above, optionally also cubic singletons and ordinary three-port sites. Each incident quotient edge represents one actual connecting edge on its stated port, with no loops. Require the quotient to be 3-edge-connected. Each three-port site is 2-connected with three distinct bivalent ports and cubic elsewhere. It need only have its actual three single menus.

The projection of a uniform binary even edge set onto the incidences of any vertex is uniform over its even subsets. Deleting the vertex leaves the quotient connected, since separation into two or more parts would take at least six incident edges. Thus every even selection at that vertex extends by pairing in the complement, and the uniformity follows by linearity. At a four-port site each of the six single patterns and the double pattern therefore have probability \(1/8\).

In each connected nonempty support component one can select cheap matchings as in (1) at every double visit so that all visits form **one** circuit. Start with arbitrary cheap matchings and the forced single turns. If two circuits meet at a double visit, change to a different cheap matching there, joining those two circuits. Connectivity and descent of the circuit count finish the construction. Every choice of the corresponding disjoint physical paths still yields one simple physical cycle, since all ports in a double visit are distinct. Put L and U for the total prices taking the matching minima and maxima after making these choices, including all connecting edges. Then \(U-2L\) is exactly the sum of the charged local margins, with one unit per single and two per double. The two-pair selection and (2) imply that the expected sum of these margins over all components is at least
\[
              \frac{n_4}{8}+\frac14\sum_{v\ {\rm three\ port}}S_v
                      -\frac{3n_1}{4},                           \tag{8}
\]
where \(S_v\) sums the three \(B-2d-1\) values, \(n_4\) counts four-port sites and \(n_1\) counts singletons. No arbitrarily chosen pairing can be charged as cheap. The worst of the two certified cheap matchings suffices.

One may replace \(n_4\) in (8) by \(\sum_{v\ {\rm four\ port}}\max(1,S_v/32)\). In particular the coefficient at each four-port site controls a positive multiple of its six longest single prices by \(w_{ij}\ge (B_{ij}+1)/19\) from [four shore margin](four_shore_margin.md).

If the right side is nonnegative, some nonempty realized component has \(U\ge2L\). In particular this holds with only four-port sites, or with sufficiently much four-port margin compared with the singleton deficit. When its chosen menus contain every integer between their extrema, a physical power follows immediately. More generally use the actual independent-price criteria of [Vivian 324](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0099200762f2f67866f13379a8c2aac6f266d6c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-324.md) or the transition interpolation of [circuit interpolation](circuit_interpolation.md). Without a fill condition, \(U\ge2L\) is a span test only.
