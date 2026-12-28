# Quantitative interior links without induction

Write \(\|w\|_D\) for distance to the nearest multiple of a fixed positive integer D. Use unoriented real edge weights and their sums. A terminal path test of tolerance E means that **every two** simple paths between the terminals differ in weight by at most E in this modular distance. No chosen representative is required.

## The interior estimate

Take the graph of [interior weights](interior_weights.md), simple 3-connected J with marker \(xy\) in no proper three-edge cut. Test paths in \(J-xy\). Every edge e disjoint from the marker satisfies
\[
                          \|2w_e\|_D\le 6E .
\]
There is no dependence on the order, number of paths, or modulus.

Use the maximizing cycle and the notation of that proof through its case of a single nonbridge block. When the remaining D-side there is just a cycle, subtracting its two arc comparisons gives a bound of \(2E\). Each arc comparison uses the same tails for both arcs. In the one-block case, comparing opposite departures at visible sites i,j of the path P bounds twice the weight of the **entire segment** between them by \(2E\). Indeed use the prefix via p up to i, avoiding q, and the prefix via q to j avoiding p. Using tails of weights \(t_i,t_j\) through Y, the differences are \(t_i-w(P[i,j])-t_j\) and \(t_j-w(P[i,j])-t_i\). Add. This works also when a site is the corresponding visible port.

Only \(e=pb\) with p invisible remains, using the reflection if necessary. The other port q is visible by the original cut argument. The preceding comparison gives \(\|2w(P[b,q])\|_D\le2E\). Give p a final cost \(A=w_e\), q a final cost \(B=w(P[b,q])\). Every simple path in the nonbridge block from x to either p or q, plus its final cost, satisfies the pairwise tolerance E. Indeed extend along P to b and use the same tail from b through Y. No passage inside the block can meet that tail.

**Three-site comparison.** In any 2-connected block with distinct x,p,q and these final costs, \(\|2(A-B)\|_D\le4E\). If one cycle contains all three sites, compare arriving from x at p directly and continuing on to q, then arriving at q directly and continuing to p, using the same intervening arc. Subtraction gives the bound \(2E\). Otherwise take a cycle through p,q and a two-fan from x to the cycle, stopped at distinct first hits i,j. Each open i,j arc contains precisely one of p,q, since otherwise one closed arc and the fan give the previous case. We have a theta with x,p,q on the interiors of its three branches. Let \(P_i,P_j,Q_i,Q_j\) be the half-branch weights from p or q to the indicated ends. Starting from x via i, compare reaching p directly or via q, and reaching q directly or via p. Thus
\[
 \|P_i-Q_i-Q_j-P_j\|_D\le E,\qquad
 \|Q_i-P_i-P_j-Q_j\|_D\le E .
\]
Their difference bounds \(\|2(P_i-Q_i)\|_D\) by \(2E\). Comparing the two direct arrivals gives \(\|P_i+A-Q_i-B\|_D\le E\), proving the claim. This replaces the induction in the exact proof as well. With the visible segment estimate we get \(6E\).

## Lumped near-modular closure

Take a rigid opening with marker st and at most L edges on any simple path of the opened graph. Put nonnegative weights d on its edges. Assume the s,t path test of tolerance E, and one reference s,t path of weight at most C. Then on **every** edge
\[
                      \|2d_e\|_D\le 2C+(12L+2)E.
\]
Indeed use the bands in [directed bands](directed_bands.md). Fix continuations outside a given band separately for each of its entrance and exit seams. Add those costs to the corresponding incident links of the local marker endpoints. Each local terminal route now has the weight of a global one. Hence every internal doubled edge has error at most \(6E\). Any seam is crossed once by the reference path, giving one slot of weight at most C. Swap to the other slot, keeping the other seam choices and changing only the adjacent internal paths, possible by connectedness of those bands, including an outer singleton. Compare the doubled routes. At most \(2L\) internal edge occurrences change, proving the displayed estimate. No control of the sum of costs on the second route was assumed.
