# Allowing both repeated tip sites and parallel passages

1 January 2027 UTC. This strengthens [the square projection](square_ears.md) in two different directions relevant to shared boundaries. Work in its path-bin model, but allow up to \(\mu\) different ears at any pair of bins, and at most \(\Delta\) ears at any individual physical site. Each ear has distinct ends in different bins. Its interior avoids every bin and every other ear. Their edges are all different. The physical graph is simple. Write d for average degree **counting all ears**, and suppose each physical simple cycle uses fewer than L whole ears, \(L\ge3\). Then with an absolute C,
\[
   \boxed{\displaystyle
    d\le C\left(\mu\log_2^{130}(2L)+
       \sqrt{\mu\Delta L}\ 2^{C\sqrt{\log_2(2L)\log_2\log_2(4L)}}\right).}   \tag{1}
\]
Only for the subpower loss we use the quantitative [prescribed-end theorem](../../astra63/almost_linear_rungs.md#1-statement). Using just the [alternative external proof](square_ears.md#1-a-prescribed-return-on-two-paths) gives \(O_\epsilon(\mu\log^{130}(2L)+\sqrt{\mu\Delta}\,L^{1/2+\epsilon})\) for every fixed positive \(\epsilon\). Neither version costs a full factor \(\mu\Delta\). The first term cannot be discarded up to logarithms. Even ordered rungs alone on two bins can have unbounded d and just two passages per simple cycle.

## 1. Weighted extraction with the current order in the denominator

Give each simple bin pair weight equal to the number of ears there. We may assume \(d>\mu\log_2^{130}(2L)\) and L large, since \(d\le 2L\mu\) follows by a longest path in a subgraph of half the original simple average degree. If \(\Delta\ge d/10^5\), this last inequality gives \(d=O(\sqrt{\mu\Delta L})\) directly. Thus we can assume \(\Delta<d/10^5\).

Apply [the subtree extraction and splitting](square_ears.md#2-from-high-degree-on-bins-to-physical-cycles) with weighted degrees, counting each actual tip, using the simple bin graph for the depth-first tree. The circumference bound on this simple graph still holds. If a pruned component is larger than \(3L\), take the same union of child subtrees of total order between L and \(2L\) and its neighbors among the ancestors. This retains weight at least \(dL/4\) since the original weighted degree on each included site was at least \(d/2\). Thus after pruning and splitting as there the order is \(N\le6L\), average weighted degree is at least \(A/2\) and maximum weighted degree at most \(2A\), with \(A\ge d/24\). The pair multiplicities can only decrease.

Prune vertices of weighted degree below \(A/32\). Split a component across any cut of smaller side size b with weight below
\[
                       \frac{A b}{100\log_2^2(2b)} .
\]
At a given vertex the successive b charges at least halve. Each interval \(2^j\le b<2^{j+1}\) occurs at most once so the total splitting cost is below \(AN/50\). Thus a nontrivial final component G remains. At \(n=|G|\) we have \(n>A/(32\mu)\), and for \(l=\log_2 n\) all degrees are between \(A/32\) and \(2A\) in weight. The simple underlying graph satisfies the [linkage hypothesis](square_ears.md#3-linking-sparse-sets-through-a-random-set) at \(1/16,\ c=3,\ q=1/4\). In fact for \(1\le |S|\le2n/3\) the original cut weight is at least \(A|S|/(200\log_2^2(2n))\). Deleting \(s|S|\) distinct edges at \(s=A/(400\mu\log_2^2(2n))\) removes at most half of that guarantee. The surviving exterior has size at least \(|S|/(800\log_2^2(2n))\), enough for large n. Also \(A/\mu\gtrsim l^{130}\), so \(s\ge 2l^{48}/q^{10}\). This time the cut denominator uses the current side to avoid comparing \(\log n\) to \(\log L\) from below.

## 2. Matched exits and separate central contacts

Use the same five roles, probabilities \(q,\ b_0=l^{-60},\ p=l^{-120},\ p,\ 1-q-b_0-2p\) respectively. Order the actual tips at a bin without collapsing those of parallel edges. At least half the edge weight remains central at both ends by the same tie count, since \(2\Delta n<A n/2000\). The complementary case was covered by the elementary estimate of §1.

Every left and right request has weight at least \(A b_0/1000\) into B, and every vertex sees weight at most \(4 A b_0\) into B and \(8Ap\) into all targets, simultaneously with high probability. Indeed at a fixed vertex the weight from each other vertex is at most \(\mu\). Divide by \(\mu\) and apply the bounded-summand Chernoff bound, with error probability at most \(O(\exp(-c_1 A p/\mu))\) per trial at an absolute \(c_1>0\). This is \(o(1/n)\). A target can see a single B vertex on **both lists**. Nevertheless those incidences are all different edges, and summing the incoming weight over **all** requests at a connector counts at most its \(8Ap\) weight to targets. Since \(A b_0/1000>8Ap\), the weighted count gives the ordinary Hall condition with separate requests on the left and right. The connector vertex assigned to each request is different. Choose a witnessing ear on the correct list. The weighted incidence bound at B gives (2) of [the linkage proof](square_ears.md#3-linking-sparse-sets-through-a-random-set), with external vertex count \(\ge(1/(128b_0)-1)|X|\) for \(X\subseteq B\).

The central P-to-Q weight has expectation \(\gtrsim nAp^2\) and variance \(O(n A^2)\) by counting pairs of actual edges meeting in a bin, including parallel pairs. Thus \(\gtrsim n A p^2\) different such ears are available. The linkage event holds with probability tending to one independently of how the terminals are subsequently chosen, since the reservoir is sampled independently across vertices and the conclusion is simultaneous over qualifying pairs. Restoring the assigned ears and choosing one real representative on each simple linking edge gives the two disjoint cycles in [the same construction](square_ears.md#4-two-disjoint-circuits-and-the-final-path). Only now use \(\Delta\) to thin central tips. We retain
\[
                 r\gtrsim n A l^{-240}/\Delta
                         \gtrsim d^2/(\mu\Delta\log_2^{240}(2L))
\]
rungs. No previously chosen edge between targets and B can coincide with a central rung.

Take the prescribed traversal on the two actual rails and close it by its deleted first-rail ear. Its simple cycle has fewer than L rungs by hypothesis, so
\[
           r\,2^{-C_0\sqrt{\log_2(2r)\log_2(2+\log_2(2r))}}< L
\]
at \(r\ge2\). First this implies \(r\ll L^2\), then \(r\le L\,2^{O(\sqrt{\log(2L)\log\log(4L)})}\). Absorb the polylogarithmic loss into the exponent to prove (1).

## 3. A crossing corollary with prices

Take any two logical rails in a rigid opening under the [clipped cost convention](../../astra63/two_rail_tails.md#1-statement). Write M for its global logical scale. Give any disjoint rungs assigned prices in \([D,2D)\), with actual private pairs differing by one or two on the same rungs at prices \(O(D)\). Assume the assigned prices obey the path bill there. Apply [the geometric two-interval cut](../../astra63/two_rail_tails.md#2-cut-at-every-scale-before-projecting), giving \(O(1+M/D)\) bins, at most one rung per bin pair after as many losses, and distinct tips. Thus (3) of [the adjustable calculation](square_ears.md#5-arithmetic-consequence) gives a count
\[
                  O_\epsilon(M D^{-1/2+\epsilon})
                    \qquad(2\le D\le M).
\]
The count above M is bounded by a constant by monotone selection on both orders. Summing dyadically for \(0<\epsilon<1/2\), the high-tail count at threshold H is \(O_\epsilon(1+M H^{-1/2+\epsilon})\). For example one can use a true nonbare slot's unit pair with all other prices fixed. The rung whose assigned cost is counted and the variants used to force a dyadic are separate legitimate tests. For a direct logical edge with no such pair this implication has no premise. This charge concerns a family on two rails, not all the high-priced edges of an opening.

## 4. Controls

Run `python -B check_square_ears.py` with NetworkX. [The script](check_square_ears.py) tries all 840 pairs of orders at sizes five and six with one rail fixed. It checks deletion of every two vertices after the two suppressions, opens actual circuits at the correct ends, and tests the unclosed ordinary ladder as a negative control. In separate systems it matches weighted connector requests, including pairs with a common neighbor, and realizes all binary choices on one final simple cycle in each of 30 layouts with parallel alternatives. [Receipt](check_square_ears.txt). These small tests do not certify the large-order linkage or the matching path theorem.
