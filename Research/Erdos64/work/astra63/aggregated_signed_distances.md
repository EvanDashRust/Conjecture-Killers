# Signed distance charges on disjoint components with common deleted labels

31 December 2026 UTC. The single-pair proof of [apex tiles §8](apex_tiles.md#8-the-stronger-deletion-result) gives a summed estimate without charging the deletion set at each use. This distinction matters for repeated high-degree external sites.

## 1. Result

Take a simple dyadic-free graph of order \(n\le2N\), where N is the least one-defect order, possibly infinite. Delete h sites Y. Use m different components of the remainder, with a prescribed pair of distinct vertices in each. Write \(d_i\) for the distance in that component and \(E_i\) for the largest \(b-2a\) over consecutive integer intervals \([a,b]\) in its true terminal length menu. Count z vertices of degree below three **in the starting graph**, only among vertices of the selected components. With absolute \(c,C>0\),
\[
               \sum_i (c d_i-E_i)_+
                      \le C\left(z+((1+h+m)n^2)^{1/3}\right).     \tag{1}
\]
The graph need not be connected. One may take a subgraph keeping chosen disjoint systems with their edges to common exterior labels, charging z according to degrees in that subgraph.

In particular when the endpoints for a test are two **labels** instead, take a minimum passage with interior in its component. At length at least three trim its two end edges. Its new ends are at exactly the old distance minus two inside the component. Extend every new terminal price by those same two edges. This costs at most \(2+2c\) in (1) per test. Coincident ends and fixed lengths up to two may be charged by \(O(m)\) directly. Distinct selected components are still required. Endpoint choices from different tests are used together only with a separate verification of compatibility.

## 2. Geodesic bins

It suffices to show there is an absolute \(\gamma>0\) such that when \(d=\sum d_i\to\infty\),
\[
               z=o(d),\quad (1+h+m)n^2=o(d^3)
             \quad\Longrightarrow\quad \sum E_i\ge\gamma d       \tag{2}
\]
eventually. Indeed take \(c<\gamma\) and restrict to positive losses. Each is at most \((1+c)d_i\) since \(E_i\ge-d_i\). Unbounded ratios in (1) force the hypotheses of (2) on this subfamily, a contradiction. With \(h=0\) we may add one isolated dummy label for the proof or use the [undeleted estimate](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) on the components. A dummy label need not be added to a graph already of order \(2N\), as it is used only in individual small bins.

Work under (2). As in [apex tiles §§2,8](apex_tiles.md#2-a-disjoint-list-of-tests-with-one-common-exterior-vertex), choose integral scales
\[
      1+n/d=o(H),\qquad H^2=o(J),\qquad J=o(d/(1+h+m)).
                                                                  \tag{3}
\]
In each component take the distance from its first terminal and one geodesic. Use bins of H successive distance levels with total boundary sizes \(O(n/H)\) by averaging the shift. Keep full bins on each geodesic. The uncovered geodesic length, including edges between bins, is \(O(mH+d/H)=o(d)\). Each bin contributes the component on these levels containing the geodesic segment of length \(H-1\). Mark both ends, the boundary levels and the original low sites. Restore incidences to Y **only for the auxiliary tests**, folding all the actual labels at one temporary vertex in each bin. The charged orders \(n_j\) of the folded bins, even counting the extra vertex once per bin, sum to \(O(n)\), and their marks \(z_j\) sum to \(o(d)\).

Retain bins with \(z_j=o(H),\ n_j=o(H^2)\), using uniform tolerances tending slowly to zero. All but \(o(d/H)\) satisfy these conditions by the two sums and (3). Any failed fold supplies a power-priced path between distinct labels, including price two for a duplicate edge. For each price the projected graph on Y is simple by doubling and dyadic-free by lifting, since the interiors are disjoint. It has at most \(2h\) edges by the order comparison \(h=o(d)\), so there are \(O(h\log(2H))=o(d/H)\) failures. Every good single test with its one temporary vertex is below N by \(n_j=o(H^2)=o(n)\). No comparison is made at the union order.

## 3. Interpolation and projection

Use the good bins with successful folds. Retain their actual terminal menus **without** the temporary label. Their minima are \(H-1\). The following inputs are exactly the per-bin conclusions of [apex tiles §§3,7–8](apex_tiles.md#8-the-stronger-deletion-result).

* The difference gcd g lies in \([1,1999]\). If the maximum is b, the diameter is \(\gtrsim b\) and the excess cardinality is \(\gtrsim b^2/H^2\).
* A bin with any restored contact is armed. There is an actual terminal traversal and an arm meeting that traversal only at one site and going to an actual member of Y, with cost a for which \(2a\bmod g\) is a recurring dyadic residue. At \(g=1\) the residue is automatic. The discrepancy in taking this arm and a portion of this traversal at one endpoint instead of the reference costs \(O(n_j)=o(H^2)\).
* Each remaining unarmed bin has \(g=1\) and \(b-2(H-1)\ge\lambda H\) for an absolute \(\lambda>0\).

For any list of \(u\gtrsim J/H\) good successful bins of one gcd, arbitrary individual maxima are allowed. The unequal interpolation in that §8 realizes the grid of step g from within \(o(J)\) of the sum of minima to at least \(c_0Hu\) above the sum of minima less \(o(J)\), for an absolute \(c_0>0\). More precisely all but \(o(u)\) terms contribute their full diameters apart from an initial loss of \(o(J)\) and the summands left at their minima. This is the version used for the unarmed list. Its proof groups individual maxima into dyadic classes and uses a reserve of cost between a growing multiple of \(H^2\) and \(o(J)\). It needs (3) and the stated bounds for the individual good bins. No part of this interpolation requires touching a label on an interior bin.

Suppose a positive fraction of all \(d/H\) bins are armed. Choose a common g, a common arm residue and a common residue for the prefix up to the armed site, on a positive fraction. Here prefixes are measured separately from each geodesic's first end, with all earlier bins at their minima and the endpoint bin on its chosen armed traversal. Partition each geodesic's length axis into J-intervals. Discard partial last intervals, costing \(O(m(1+J/H))=o(d/H)\) starts. By the H spacing there are \(\gtrsim d/J\) full intervals containing \(\gtrsim J/H\) chosen starts apiece. One may discard a start whose bin crosses the end of the interval.

Use the [spacing argument of apex tiles §§5,8](apex_tiles.md#5-payment-by-a-dyadic-at-the-common-vertex) **within** each such interval. Its hypotheses are the same with J as extent. The start density has a fixed positive lower bound on the H scale, errors are \(o(J)\), and dyadic residues recur with fixed bounded gaps in the exponent. Thus two chosen bins have a starting difference slightly below one of a common fixed finite list of dyadics \(D\asymp J\), with enough strictly intervening chosen bins to cover D by the preceding interpolation. The test uses the first arm and suffix, intervening geodesic with the selected inner variations, then the last prefix and arm. The prefix residues cancel, the first traversal has its bin minimum residue, and the two arm residues add to the required recurring residue.

Equal final labels close a forbidden cycle. Otherwise this is a real D-path between distinct labels. The interiors across intervals are disjoint, also across distinct components, since each test uses just the bins and intervening reference portions from its own interval. The fixed-price projection as in §2 bounds these intervals by \(O(h)\), contradicting \(d/J\gg h\). Thus the armed count is \(o(d/H)\).

## 4. Returning to the separate terminal menus

The omitted length, counting every bin except the good unarmed ones, is \(o(d)\). In any component with fewer than \(\lceil J/H\rceil\) good unarmed bins keep the whole reference geodesic. Their total length is at most the prior loss plus \(O(mJ)=o(d)\).

In each remaining component with \(u_i\) good unarmed bins, interpolate **only its own** list of these bins. The losses \(o(u_i)\) in the number contributing their full diameters and \(o(J)\) in interval cost are uniform by (3) and the cited construction. Keep every omitted bin at its actual minimum. The resulting interval for this one terminal pair has signed excess at least
\[
          \lambda H u_i-o(Hu_i)
                        -\big(d_i-(H-1)u_i\big).
\]
Indeed each contributing bin adds its diameter less its minimum to the signed excess, and every fixed segment costs its length. The initial endpoint erosions are \(o(J)=o(Hu_i)\). Summing, with \(E_i\ge-d_i\) on fully omitted components, gives (2). The construction never assumes that a grid from different terminal pairs yields a consecutive interval for an individual pair.
