# A polynomial bound for ordinary prices after one apex is removed

2 January 2027 UTC. This strengthens [CleanRate](CleanRate.md). The upper bound on the **minimum** is part of the induction. Controlling only the maximum and multiplying at every full-palette step gives a much weaker estimate.

## 1. Result

In a network under [CleanPrices §1](CleanPrices.md#1-theorem), put \(m=\max\mathcal L,\ d=\min\mathcal L,\ k=|\mathcal L|\). Thus the graph is simple and dyadic-free; its completion at the two terminals is 2-connected or it is an edge. No simple path between different internal bivalents has length \(2^j-2,\ j\ge2\), and the order **plus one** is strictly below the numerical one-defect cutoff N. Then, with \(C=10^{200}\),
\[
                         m\le M_k=C k^{120},\qquad
                         d\le D_k=C k^{118}.                    \tag{1}
\]
We do not optimize the exponents or the starting coefficient. The only extra degrees needed in an auxiliary graph are those licensed by the actual bivalents when a single vertex is restored. There is no interval premise on all smaller ordinary bodies.

## 2. Initial estimates in the simultaneous induction

Use the reduced network decomposition and the exact same-cardinality translation of CleanPrices §§2–3. A node with a child of the same cardinality is called saturated here. For k one the assertion follows from clean strands. Induct on k, and for the same k on the number of nodes in the decomposition. Thus all proper children of a tested occurrence satisfy (1) at their respective counts, whether that count is k or smaller. In what follows \(k\ge2\).

Put \(K=k+10,\ P_k=10^{80}K^{60}\). In any one through route using only children with \(k_i<k\),
\[
                          \sum (k_i-1)\le k-1.
\]
For \(a=118,120\), the sum of \(C k_i^a\) over the nonconstant children is at most
\[
                       C(k-1)^a+\mathbf 1_{k\ge3} C2^a.         \tag{2}
\]
For k two the sum is zero. For larger k this follows by convexity in the positive increments \(k_i-1\): combining two whose sum fits the cap \(k-2\) cannot decrease the sum, and otherwise move mass to the cap. For \(a\ge2\) the first rule follows already at increments one and one and then by increasing differences.

At a node of cardinality k **without** a saturated child the following hold:
\[
                       m\le M_k(1-1/(2k)),\qquad
                       d\le D_k(1-1/(2k)).                     \tag{3}
\]
For a series node use (2) plus at most \(3k\) from constant flanks. A parallel node uses just its greatest alternative for the maximum, and any one for the minimum. For a rigid node use [RigidRemainder §1](RigidRemainder.md#1-an-additive-charge-on-a-maximum-route) on a maximum route. It contributes at most \(m/K^5+P_k\) besides the sum at nonconstant children; first this gives \(m\le2M_k\). Apply the same cost bound on the **same** route for the minimum, choosing independently the minima of all its nonconstant children.

Here are sufficient margins in these calculations. For \(A_k=Ck^a\) with either exponent,
\[
          A_{k-1}\le (1-1/k)A_k,\qquad
          \mathbf 1_{k\ge3} C2^a +P_k+3k+2M_k/K^5\le A_k/(4k).
\]
For the last term use \(2k^3/(k+10)^5<1/16\); the other terms together cost less than \(A_k/(8k)\) by \(k+10\le6k\). This proves (3).

At every **rigid** node of cardinality k the minimum bound of (3) still holds if it is saturated: [RigidRemainder §2](RigidRemainder.md#2-one-saturated-link) gives \(d\le P_k+D_{k-1}\). At every parallel node with **at least one** child of smaller cardinality, \(d\le D_{k-1}\), even if another child has all the prices. At a saturated series node there is a unique saturated child, and the two constant flanks have total length at most six.

## 3. Why the minimum cannot exceed its bound

Suppose \(d>D_k\) at the currently tested node. By §2 this can only happen at a saturated series or parallel node. The maximum at the current node is at most \(M_k+6\) by induction on the proper child: at a parallel node the saturated child has the whole menu, and at a series node one adds the two flanks. If necessary pass through the series flanks to its saturated child. By reduction and the rigid bound on the minimum, this gives a parallel root of maximum \(m_0\le 2M_k\) and minimum at least \(d-6\).

Let \(h=\lceil10^{12}\sqrt{m_0}\rceil\). For the indicated constants,
\[
          6h+20 < D_k/(4k),\qquad m_0>1000h .
\]
Indeed \(h\le 2+2\cdot10^{112}k^{60}\) and \(m_0>D_k-6\). Thus throughout h levels of moves costing at most six per level, even at the last level the remaining minimum is above \(D_k(1-1/(2k))\).

Consider any visited parallel node at that height range. Every alternative must have cardinality k: a smaller one would force the minimum down by §2. Each alternative must be a series node since there is no adjacent parallel node and the minimum excludes rigid nodes. In that series node a saturated child is required by (3), and a further rigid occurrence is excluded even after paying the constant flanks. The continuing node is parallel. There is at least one true step between the two terminal pairs and neither side costs above three. Furthermore each visited parallel node has at least three internal bivalents by the two-exception calculation in [CleanPrices §5](CleanPrices.md#5-at-large-price-only-genuine-double-branches-remain), since its minimum exceeds \((12(k-1)^2+2)(k+1)+3\). This holds also at level h. The same degree argument there makes both movements positive and forces exactly two branches.

Each internal bivalent is on an actual terminal path of its node, by 2-connectivity of the completion. All hypotheses of [SwitchDepth](SwitchDepth.md) now hold for the full binary tree of depth h, impossible. This proves the minimum bound for the tested node. In applying §2 to a deeper node of the same cardinality we only used its immediate structural test and the induction for **smaller** cardinalities, so no use has been made of the desired strict slack at saturated nodes.

## 4. Returning to the maximum

From the current node follow saturated children down to the first unsaturated occurrence of the same cardinality. Each translation preserves the spread. At the final occurrence the maximum bound (3) holds and hence the spread at the current node is at most \(M_k(1-1/(2k))\). Adding the just proved minimum bound yields
\[
                         m\le M_k(1-1/(2k))+D_k\le M_k
\]
because \(D_k=M_k/k^2\) and \(k\ge2\). This closes the induction.

## 5. Scope and checks

The numerical cutoff is used at strict order in the very large parallel comparison. The physical two-sided switch uses an actual path between two subdivision or other internal bivalent sites, missing the original pole wires except where the chosen prefix reaches its common starting site. Its price plus two is the test against a power. A definition of a clean site that excluded only four- and eight-cycles would not suffice. The weighted counting estimate uses the path covering on a simple 3-connected skeleton, not on an expansion with separating pairs.

The conclusion is a cardinality bound with an explicit power. It neither locates the individual lengths nor provides a consecutive interval. For the extra hypotheses when two poles can be blocked, see [the marked argument](MarkedClean.md).
