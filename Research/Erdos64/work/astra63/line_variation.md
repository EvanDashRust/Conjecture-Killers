# Variation of lower prices on one actual circuit

Work with the [weak interval data](weak_bins.md), with lengths of paths measured in logical edges unless a price is specified. For a path P write \(l(P)\) and \(u(P)\) for sums of the lower and upper prices. Then
\[
                 u(P)\ge2l(P)-|E(P)|.
\]
This remains true if one retains just the subinterval \([l_e,2l_e+1]\) on each nonbare edge.

Let C be a simple circuit of M logical edges. On pairwise vertex-disjoint segments \(P_i\) of C allow alternative simple paths \(Q_i\) between the same ends. Require pairwise disjoint supports across switches. An alternative may meet C only on its own segment, including possibly shared edges of that segment. Require that all combinations keep a simple cycle. Suppose the two paths of each pair have at most h edges. Then, except for at most two indices,
\[
                  \sum_i |l(P_i)-l(Q_i)|
                        \le (M+h\,k)/2+2hk,                    \tag{1}
\]
where k counts all pairs, and the sum omits the exceptions.

## Combining disjoint switches

Order the pairs by \(H_i=\max(l(P_i),l(Q_i))\), largest first. If the second largest is below \(2h\), all but the first have difference below \(2h\). The result is also immediate for at most two pairs. Otherwise reserve the two largest pairs and take their alternatives of greater lower price. Their combined width is at least \(H_1+H_2-2h\ge H_1\).

Add each other pair in turn. Since the interval in hand can bridge the difference of the two lower prices, adding either alternative and taking the union gives an interval. Its lower endpoint rises by the smaller lower price, its upper endpoint by at least \(2H_i-h\). Its signed cost (twice lower minus upper) increases by at most
\[
                          h-2|l(P_i)-l(Q_i)|.
\]

The two reserved alternatives cost at most \(2h\) in total signed cost and the remaining portions of C cost at most M. All prices in the final interval occur as prices of simple circuits, with the same two end contacts at each switch. Its least price is at least three, so avoidance implies strictly positive signed cost. This gives the first term of (1) alone in this second case.

## Finite discrepancies in a line limit

Use vertex-disjoint oriented rims with minimum logical length tending to infinity. Assume bounded logical degree, uniformly in the sequence. Put the root uniformly on all rim sites. Pass to a subsequential local limit of the connected component of the root with the orientation and the interval data retained. A rim containing the root becomes an oriented double ray. Other rays may be visible as well.

Use the discrete compactification of the nonnegative integers by infinity for edge prices, and that of the integers by both infinities for the difference
\[
                          l(P)-l(Q)
\]
for every finite rim segment P and alternative Q avoiding **all** rims except at its ends. These additional marks are local at each fixed size. For precision one can give incident edges independent local orders first, so paths of any bounded length have finite position codes. Then diagonal compactness over radii and path bounds supplies all the marks. Almost surely there is one sequence of finite realizations converging to the sampled rooted graph with all those marks, since its every finite basic neighborhood has positive limiting probability. Root shift along the oriented line preserves the limiting law by the permutation of the finite set of rim sites.

Almost surely every such discrepancy on the root line is finite. In fact for fixed h the maximum absolute discrepancy at segments starting at the root with both paths of length at most h has finite expectation. Use zero for an empty family. In each finite graph keep a maximizing witness per start. Color their intersection graph with a number of colors depending only on h and the degree bound. It suffices to color starts within distance \(2h\) differently since both paths are in the h-ball. For each color and each rim apply (1), for large enough minimum rim length. The exceptional starts are at most twice the number of colors times the number of rims, a vanishing fraction. For any fixed truncation of the discrepancy they therefore make a negligible contribution. The remaining sum per rim site is bounded by (1), independently of that truncation. Pass to the limit and let the truncation grow. Stationarity gives finiteness at every integer starting site of the root line.

Thus in a converging realization of a typical limit every fixed admissible comparison has eventually constant difference, even if both lower prices diverge. Nothing is asserted here about a nonlocal comparison whose support grows with the approximating circuit. Nor is an edge price individually integrable by this argument. See [finite prices on one line](finite_line_prices.md).
