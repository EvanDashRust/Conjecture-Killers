# Removing the number of exit labels from a multiplicative crossing bound

2 January 2027 UTC. A depth-first tree inside **one** actual open component removes the dependence on the number of outside labels when the two ends may be chosen freely. This is a different argument from [the constant-loss slope-two proof](free_label_crossing.md). The additional conclusion is a strict factor **above two**, conditional on the [weighted physical margin](../../astra63/weighted_damage.md#physical-conclusion). A version using only the finite slope-two inputs is included to isolate the new combinatorial step. The transfer to actual terminal gaps and high receiver clusters is in §§5–6.

## 1. The data and conclusion

Let Z be a nonempty connected open graph. Retain its actual incidences to a set L of at least two distinct exterior label sites, each used, with no edges between labels. Assume the resulting graph is simple and dyadic-free. Require \(|Z|+2<N\) at the numerical one-defect comparison N. Write z for the number of sites **in Z** below degree three with their label incidences. A proper passage has different label ends, nonempty open part entirely in Z, and is simple. Suppose every such length lies in \([g,P]\). We can take g and P to be the actual minimum and maximum, but the same conclusions hold with weaker bounds.

The input with slope \(\lambda\ge2\) is the following inequality on smaller tests with u different labels and all proper prices at most P. For a prescribed bipartition into two nonempty groups X,Y with X a singleton, write \(w(\pi)\) for the sum of the two nonnegative integer end-incidence weights on a proper passage \(\pi\) between groups. With at most z low sites in its open part suppose
\[
       \max_\pi(|\pi|+\lambda w(\pi))
                 \ \ge\ \lambda\min_\pi(|\pi|+w(\pi))-E(u,z,P). \tag{1}
\]
Weights are needed only on incidences to Y. Use either of these inputs.

* At \(\lambda=2\) take [the explicit finite crossing estimate (W)](shared_margin.md#3-local-uniform-inputs-before-scale-selection), from [the physical endpoint calculation](../../astra63/weighted_crossing.md#application-to-proper-crossings):
\[
   E(u,z,P)=20+6z+
          24\Big\lceil\log_2\big(1+z+
            (1+\lfloor\log_2 P\rfloor)\tbinom u2\big)\Big\rceil .
\]
* For the multiplicative conclusion use (1) of [weighted damage](../../astra63/weighted_damage.md) at its absolute slope \(\lambda>2\), with
\[
              E(u,z,P)=C(1+z+\ln(1+u)+\ln\ln(2P))
\]
for a fixed coefficient C. This is an additional written input, with the damaged slope and end comparisons discussed in §7. Numerical values for \(\lambda,C\) are not asserted here.

For every integer \(k\ge2\) put \(B=(P+1)(6k^2+1)2^k,\ u_*=B+P+3\). Then
\[
      \boxed{\displaystyle \lambda g\le
              P+\lambda P/(k-1)+2E(u_*,z,P).}                  \tag{2}
\]
We assume \(g\ge3\), since the slope-two estimate is immediate for \(g\le2\) and the other case is also covered by increasing C if necessary. One may then take \(k=1+\lceil\sqrt P\rceil\), obtaining
\[
                    P\ge\lambda g-O(1+z+\sqrt P).
\]
In particular for \(\lambda>2\), any fixed \(2<\mu<\lambda\) gives
\[
                      \boxed{P\ge\mu g-C_\mu(1+z).}            \tag{3}
\]
Absorb the square root into \((\lambda/\mu-1)P\) and an absolute constant. The pair attaining the large price is free. No estimate for a prescribed pair or a prescribed bipartition at this new loss is claimed.

## 2. A tree selecting branches with many different colors

If \(|L|\le B+1\), (1) at zero weight on any singleton cut already proves (2). Otherwise choose a label \(q_0\) and root an ordinary depth-first spanning tree of Z at one neighbor of \(q_0\). Color a vertex by its incident exterior label other than \(q_0\), if present. No site can have two label neighbors since \(g\ge3\). A colored site has tree depth at most \(P-2\): use the tree path from the root with the two actual label edges at its ends. Count colors by distinct labels throughout, however many times the same color occurs.

For a tree vertex v let \(C_v\) be the set of colors in its descendant subtree, counting v as a descendant. Choose a deepest v having \(|C_v|>B\). From v follow a child of greatest color count as long as any positive child count remains. The last vertex is colored, say by \(q_1\ne q_0\). Denote by R the entire tree path from the original root to this last site. Its length is at most \(P-2\). Use as available branches the descendant subtrees of children off R **at or below v**. All have at most B colors by the choice of v. They are disjoint. Each has all its Z-neighbors outside itself on R, since an undirected depth-first tree has no cross edge between incomparable vertices. It has an incidence to R at its parent.

There are either k branches each with at least \(2k\) colors, or \(3k\) branches with representatives of pairwise different colors. To prove this, if the first alternative fails call the fewer than k such branches large. Try matching the remaining branches to colors they contain. If even a maximal matching has fewer than \(3k\) elements, the union of colors on these small branches has at most \(6k^2\) elements. Indeed every unmatched branch uses only colors of matched branches. At a node of R at or below v with b large branches, the color count at the node is at most
\[
             (1+b)(\text{next count on R})+6k^2+1,
\]
using zero for the last next count. The factors have product at most \(2^{\sum b}\le2^{k-1}\), and at most \(P+1\) sites are involved. Iterating would give \(|C_v|\le B\), impossible.

## 3. Separating the ancestor exits without losing the label stars

For a selected branch U, take as labels **all** its exterior neighbors, including the actual neighboring sites of R. Their number is at most \(B+1+|V(R)|\le u_*\). Every site of U keeps its original degree. The graph with just U and these incidences is physically simple and dyadic-free, and \(|U|+2<N\).

All proper passages between distinct labels in this test have price at most P. For two original labels this is immediate. For two R ends, prepend and append the portions of R leading to \(q_0,q_1\) in their path order, including their true end edges. For one R end and one original label, extend on R toward whichever of \(q_0,q_1\) differs from that original label. The extensions are simple with distinct original ends because the open passage is wholly off R. Keeping these other incidences is essential even if they will not be used in the final paths.

In either alternative of §2 take k branches with mutually distinct representative colors. For the k large branches make these choices greedily. For branch i let X consist of just its representative label, and let Y comprise **all** the other label neighbors and the R neighbors. Let \(d_i,b_i\) be the minimum and maximum of proper lengths from that one X label to R in this branch. A passage exists by connectivity of U. Give weight \(w_i=(g-d_i)_+\) to every incidence to R, and zero to every other incidence.

Every tested crossing from X to a true exterior label in Y has ordinary price in \([g,P]\). Its weight is zero. Every crossing from X to R has weighted minimum at least g. If \(\lambda g\le P+E(u_*,z,P)\) we are already done. Otherwise (1) forces
\[
                 b_i+\lambda w_i\ge\lambda g-E(u_*,z,P)>P.
\]
In particular \(d_i<g\), since \(b_i\le P\). Thus
\[
                         b_i\ge\lambda d_i-E(u_*,z,P).          \tag{4}
\]
The incident edges of both paths at X may differ. This choice of weights prevents any other original label from serving the expensive exit while keeping all its actual incidences for the degree hypothesis.

## 4. Two branches give one physical passage

Among the k actual R sites selected at the minima, some two are at R distance at most \(P/(k-1)\), allowing a shared site. Join those two minima along R to get a proper path between different original labels. The representative colors were distinct, and their disjoint open parts meet R only at their respective ends. Hence \(d_i+d_j\ge g-P/(k-1)\).

For these same two branches independently use their two maxima in place of the minima and join the **new** R contacts by the actual R segment between them. The result is again a simple path between two different original labels, so \(b_i+b_j\le P\). This does not use the earlier R positions or any simultaneous realization of a minimum and maximum on one branch. Summing (4) proves (2).

## 5. An actual gap gives the required separation

Take a finite simple connected dyadic-free G of order strictly below N with distinct terminals s,t and z sites below degree three. Suppose the terminal completion is 2-connected. In particular G can be one actual nonsingleton series receiver. Let \(a<b\) be consecutive attained prices and P the maximum. Let F consist of the sites and edges of the union of all simple s,t paths of cost at most a. Every proper passage with different F contacts and open part in one component Z of \(G-V(F)\) has length in
\[
                              [b-a,P].                         \tag{5}
\]
To see this fix the contacts x,y. There are two disjoint links from s,t to x,y, in some assignment, wholly in F and with total cost at most a. A common witnessing low path suffices when available. Otherwise take a low witnessing path through x and another through y. Send half a unit to x from each end of its own path, and similarly to y on the other path. Every vertex has load at most one, since neither destination lies on the other witnessing path. The sum of the paid edge lengths is at most a. Integral minimum-cost flow with one unit vertex capacity gives the asserted real links. Specifically split every site into input and output with capacity one, each real edge in both directions at unit cost, and one unit from each source and to each sink. The endpoint sets are disjoint in this second case. Removing any directed cycles from an integral optimum gives the two paths. This is the [two-link argument](../../astra63/circumference_mesh.md#1-a-finite-comparison) at ordinary prices.

Insert the specified passage between the links. This is one actual simple terminal path and uses an edge outside F, so costs at least b, proving (5). There are at least two different F contacts of each Z by 2-connectivity of the completion, since the added terminal edge has no endpoint in Z. Every Z site keeps its star. The inequality \(|Z|+2<N\) follows because F contains the two terminals.

The condition for this application is simply \(V(G)\ne V(F)\). In particular \(b\ge3a+2\) suffices by [the middle-site obstruction](gap_direction.md#1-finite-statement). Hence under the multiplicative input (3) gives
\[
         \boxed{\displaystyle
             P\ge \mu(b-a)-C_\mu(1+z)\qquad (b\ge3a+2).}       \tag{6}
\]
For example at \(a=o(b),\ z=o(b)\), the tail \(P-b\) exceeds \((1+\xi)b\) for a fixed \(\xi>0\) eventually. This is a lower bound on the **tail of prices** paid for a large isolated gap, not a bound on the physical order. Neither the order of F nor its boundary multiplicity enters.

## 6. Elimination of isolated high clusters with small background

Use the [exact interval bank of Vivian 836](https://github.com/EvanDashRust/Conjecture-Killers/blob/78d1614f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-836.md) in its stated physical ring. Its charged realized interval is \([l,u]\) with \(w=u-l\). Select any nonempty list of remaining receivers whose top prices beginning at \(b_i\) have gaps at most \(w+1\). Let \(a_i<b_i\) be the preceding uncharged adjacent pair. Suppose each such pair satisfies the geometric hypothesis of §5, for instance \(b_i\ge3a_i+2\). Put
\[
       A_i=a_i+1,\quad B_i=b_i+1,\quad C_i=P_i+1 .
\]
Freeze all other receivers at any one actual price each. Add the frozen charged prices to l,u to form \(F_0,U_0\). The whole interval
\[
                  [F_0+\sum B_i,\ U_0+\sum C_i]
\]
is realized on genuine cycles. Indeed each successive menu adds intervals with no missing integer since the initial width is w and can only grow. This is a physical ring of disjoint pieces. For the large ends of interest, dyadic avoidance therefore requires
\[
                      \sum C_i < 2\sum B_i + 2F_0-U_0.
\]
With \(z_i\) measured in each original receiver, (6) implies the necessary inequality
\[
       \boxed{\displaystyle
       (\mu-2)\sum B_i <
             \mu\sum A_i+ C_\mu\sum (1+z_i)+2F_0-U_0.}          \tag{7}
\]
We dropped one favorable charged unit per selected receiver. Thus under the strict slope this rules out **even one** isolated receiver with \(a_i=o(b_i),\ z_i=o(b_i),\ F_0=o(b_i)\). It also rules out any number of receivers with the aggregate right-hand terms sublinear on their sum of B, without a comparability assumption. In particular the widened two-comparable-receiver model with vanishing predecessor fraction and small bank from Vivian 836 cannot meet these physical conditions.

There is a form avoiding any assumption on the individual predecessor ratios. Take (6) on the eligible indices alone. If the other indices fail its sufficient numerical test, they have \(B_i\le3A_i\). Using \(C_i\ge B_i\) there proves (7) for all indices with the coefficient of \(\sum A_i\) increased to \(\max(\mu,3(\mu-1))\). In a true receiver \(z_i\le3\), so this charge can absorb the constant per term as well. The result still permits predecessors comparable to their next high prices, including the near-complete windows of [Vivian 834](https://github.com/EvanDashRust/Conjecture-Killers/blob/e0fec82d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-834.md). A gap much smaller than the maximum can persist.

## 7. Exactly which multiplicative input is needed

The reduction only uses a **single artificial terminal**. Here are the necessary scope checks and the uniformity of the inherited assertion. They keep the dependence of (3), (6), (7) separate from the finite slope-two proof.

For a test of (1) with \(X=\{s\}\), keep s as it is. Retain just one Y incidence where a site sees several Y labels and then merge these labels to t. The graph when t is deleted is physical, and undoing t on the retained edges gives a simple dyadic-free graph. Its order with t is the open order plus two, strictly below N. Artificial weights are only at t. A switched menu after undoing restores one last edge. Passing from this subset of actual passages to all of them can only increase the maximum and decrease the minimum in (1).

In the notation of [the one-terminal argument](../../astra63/weighted_damage.md#one-terminal-and-a-complexity-charge), low sites off s,t not adjacent to t cost at most z. Total low sites off them cost at most \(z+\binom u2\), since a site losing a label incidence determines a pair of original Y labels, and a repeated pair makes a square. Among cycles through t disjoint off t, at most one visits s. All others open to proper passages between distinct true labels, of price at most P, and no two equal powers can repeat the same label pair by dyadic exclusion. Thus the parameter there obeys
\[
   D_{\rm end}\le 2+z+(1+\lfloor\log_2 P\rfloor)\binom u2 .
\]
In particular (3) of that proof, including the additive constant for a connected test, implies just the asserted error term. This calculation requires no estimate on the order of a graph including *all* original labels when the two added sites have passed the order test.

For clarity the following are the inherited dependencies in using that one-terminal assertion.

1. Use [the guarded damaged slope](shared_margin_damage.md#2-uniformity-of-the-damaged-induction) with slope \(\lambda_*>2\) and the finite [ordinary class tests](shared_margin.md#2-the-class-independent-of-n) on each true physical subgraph. In the one-ended proof take \(\lambda\) near enough to two that \(\lambda_*-\lambda\ge(\lambda_*-2)/2\). In particular the estimate on an individual terminal incidence at unit complexity comes from a physical graph with the artificial terminal omitted. Its deficit is bounded independently of the labels. Each recursive test on an arm keeps its one artificial end and genuine label representation, decreasing physical order or edge count. Deleting a high-degree arm at its mark is done before any price shifts.
2. The [logarithmic shift](../../astra63/weighted_damage.md#shift-the-entire-artificial-end) uses disjoint arm interiors and \(\sum_i(D_i-1)\le D_{\rm end}-1\). At most one arm loses the extra quarter-debit. At the disjoint larger end the scaled argument uses the actual uniform [four-port transfer](../../astra63/damaged_fourport.md) and [damaged ends](../../astra63/damaged_ends.md), with the shifted integer arm values used only as lower witnesses for maxima. The extra \(1/4\) in the loss ensures the chosen loss coefficient K is of smaller order than the denial scale T once rigidity holds. The arm price variations are used separately, never simultaneously with another route through the same mark.
3. In [the far-third step](../../astra63/weighted_damage.md#the-damaged-end-proof-with-arbitrary-edge-weights) the impure arms number \(\exp(o(T))\) because every nontrivial complexity is at least \(D_{\rm end}\exp(-o(T))\) and their complexities sum to at most \(2D_{\rm end}\). Each gets its own protected leaf. If there is a pure arm, the same shift bounds the number of genuine labels used there by \(\exp(o(T))\). For a pure arm the fixed larger slope on each eligible incidence forces its ordinary shortest and longest prices to be \(o(T)\). The added weight cancels at that incidence. Restoring the true labels on all these pure arms is therefore legitimate even when there are unboundedly many arms. The old **slope two** crossing comparison is on a physical open group, with at least the two omitted leg or terminal sites paying for the two new comparison sites. The number of external labels costs \(o(T)\) in its logarithm. Its passage bound is \(O(T)\), including between terminal labels by approaching such a passage at a first hit from a retained leg foot. This is the unweighted (W) row using fixed local inputs, without invoking (3) of this note or assuming a margin at an artificial end of unknown order.
4. At [the final join](../../astra63/weighted_damage.md#closing-the-one-end-induction), saving \(K/2\) and paying \(1.5K/4\) leaves \(K/8\) against the fixed error. The connected-test constant is chosen in the initial block and unit-complexity reductions, independently of K. These are the one-end calculations of the cited argument and [its independent review](../../astra63/bouquet_review.md). The two-artificial multiplicative transfer and the bouquet extension are unnecessary here.

These checks specify the mathematical transfer using the written structural comparisons. They are not a formal proof of the underlying physical detour theorems or a replay of their computer-assisted subcases. At slope two the separate [minimal-label proof](free_label_crossing.md) gives a better additive error for its hypotheses.

[Local checks](radial_spine_check.py) and [receipt](radial_spine_check.txt) include 470 colored depth-first trees, 1,258 branch passages, 128 paired minimum or maximum tests, and 1,257 two-contact arrivals including 233 without a common low witnessing path. Rational comparison checks use the hypothesized crossing bound only as an implication. Run `python -B radial_spine_check.py`.
