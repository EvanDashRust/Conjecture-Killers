# Local diversity of off-path receivers under an interval-width failure

31 December 2026 UTC. Written refinement of [the sparse label budget](sparse_label_budget.md). Count receivers in a neighborhood scaled by the **individual station maxima**. Neither a common upper or lower price class nor a prescribed exponent of the width loss is needed.

## 1. The estimate

Use the setting of [the budget §1](sparse_label_budget.md#1-setting), with \(w=o(M)\). Work only with **off-P** labels and nonbare arms, using the list after the budget theorem's \(o(M)\) deletions. Place the P sites at their integer logical coordinates and for station i put
\[
             q_i=\min(p_i,w),\qquad
             I_i=[x_i-q_i/2,x_i+q_i/2].
\]
Let \(H(t)\) count **different labels** \(y_i\) with \(t\in I_i\). There is an absolute C such that, for every fixed positive integer k,
\[
          \limsup_{M\to\infty}\frac1M
                      \int_{\mathbb R}\min(H(t),k)\,dt \le C .    \tag{1}
\]
The only budget hypothesis used for this list is
\[
                     \sum_y\max_{i:y_i=y}q_i=o(M).                \tag{2}
\]
This holds on the retained list by the cited theorem. No deletion is needed for a list satisfying (2) initially. Station losses alone need not bound the lengths of the lost neighborhoods.

## 2. A weighted shared-tail observation

Use [the shared-tail proof](sparse_label_budget.md#2-a-shared-tail-form-of-the-local-count) with a positive integer weight \(v_i\le p_i\) at each non-anchor station and intervals of length \(v_i\) centered at its coordinate, pairwise disjoint in their interiors. That proof gives excess cardinality at least \(c'\sum v_i\), with the same assumptions there. Indeed the entire [dense rail proof](dense_weighted_rails.md#1-data) is weighted. At a tie in the signed two-path test the moving arm alone still has size proportional to \(p_i\) and weight at most \(p_i\). The anchor is chosen as before, minimizing maximum among that label's available arms. Its own weight is not counted. A set of disjoint logical intervals of this kind gives disjoint intervals of these same lengths at the corresponding physical coordinates on a fixed path lift, since logical gaps can only increase. The counting intervals need no graph-theoretic support.

## 3. Assign a receiver exclusively to one bin

For fixed k split P into at most \(C_0 k\) consecutive bins of \(B=\lceil M/k\rceil\) vertices, allowing a short last one. Here \(C_0\) is an absolute integer by [the logical length estimate](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). Include empty bins up to \(C_0 k\). Keep only stations whose intervals fit in the bin containing their center, with cell boundaries halfway between neighboring integer sites. Lost coverage in the truncated integral of §1 is \(O(k^2(w+1))=o(M)\), since any affected point lies within \(w+1\) of a bin boundary or path end.

Assign each label independently and uniformly to one of the \(C_0 k\) bins. Retain a station only in the assigned bin of its label. For fixed t in a bin, covered before assignment by h distinct labels, the probability that it remains covered is
\[
               1-(1-1/(C_0k))^h\ge c_0\min(h,k)/k
\]
with \(c_0>0\) absolute. We bound the retained union deterministically, for **every** assignment.

In each bin set aside one minimizing anchor per assigned label and remove the anchors' own intervals from the count. The total loss in union length is at most the sum in (2). Among the remaining intervals in the bin take disjoint closed ones greedily by decreasing length. Every rejected interval is contained in the threefold enlargement of a chosen interval. Use just these chosen stations and the anchors they need. Their weights are \(q_i\). If a bin uses any slot above w, on the original rail or on one of these actual star turns, a bin passage can use it. There are only constantly many such bins by simultaneous concatenation and [the clipped nonbare charge](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). Their union lengths total \(O(B)\), even if many stations occur there.

For each remaining active bin use its physical price menu from §2. Each has a unit step and excess cardinality paying the chosen weights up to an absolute factor. The diameters are \(O(B+w)\) with an absolute constant since each passage uses at most B bare rail edges and all nonbare maxima together cost \(O(w)\). The menus still add independently on one genuine terminal traversal, because each label was assigned to only one bin. If K is their summed excess cardinality, then \(K=O(B+w)\). Indeed for K sufficiently larger than the diameter bound, [uneven interpolation](uneven_sumsets.md) gives a consecutive interval of width at least \(K/2-2\), which cannot exceed w. Thus for every assignment the union length is \(O(B+w)+o(M)\), where the last term is (2). Taking the expectation and multiplying by k proves (1). The limit in M is always taken with k fixed first.

## 4. Density of contacts to the very same receiving vertex

For every \(\epsilon>0\) there is a constant \(\delta>0\) such that, outside at most \(\epsilon M\) starts for sufficiently large M, **simultaneously for every integer** \(1\le r\le q_i\),
\[
       \#\{j:y_j=y_i,\ |x_j-x_i|\le 2r\}\ge\delta r .          \tag{3}
\]
This conclusion also holds for the original list, since the initial deletions cost \(o(M)\) and restoring contacts does not reduce the count.

Indeed by (1) the set \(E=\{t:H(t)>k\}\) has measure \(O(M/k)\) for fixed k. Discard centers \(x_i\) at which some centered interval of length at least one has at least half its length in E. This costs \(O(M/k)\) sites by choosing one witness per failed center, greedily taking disjoint intervals by decreasing size and counting the integer sites in their triple enlargements. At each remaining failure of (3) choose its offending r. Use the interval of length r centered at \(x_i\), contained in \(I_i\). For each label separately take disjoint such intervals in order of nonincreasing length. The selected lengths over all labels sum to \(O(kM)\), since at least half each selected interval lies outside E and the multiplicity there is at most k. This also uses that all the intervals lie in a total range of length \(O(M+w+1)\). A selected interval of length r accounts for fewer than \(\delta r\) original failures at its label, since the centers of the rejected intervals it meets are within r. Hence the cost is \(O(M/k+\delta kM)\). Choose k large first, then \(\delta\) small. All claims follow.

A consequence for a local limit is useful. Thin the original list to **any** subfamily of nonbare off-path stations whose \(q_i\) tend uniformly to infinity. Take the preceding argument on that list. For a root chosen uniformly among the P sites when \(|P|=\Theta(M)\), record the order of the line, marked stations, and equality of the actual receiver among pairs of marks. In every subsequential local limit, almost surely only finitely many distinct classes occur on the entire line. In fact their number has bounded expectation. To see this use the retained list; for every fixed radius R the initial deletions affect the rooted window with probability \(o(1)\). In this window every label present contributes to \(H(t)\) throughout the whole root unit cell for large enough M. Bound the expected count truncated at k by (1), pass to the limit with fixed R,k, then let both tend to infinity. The bound may depend on the fixed lower ratio for \(|P|/M\).

This is local concentration at a radius paid by each arm's own price. It gives no single label with a prescribed fraction of all stations in the finite graph. Nor may it be applied directly to occupied labels elsewhere on P. If a different actual terminal route preserves the tested arc and misses the intended labels, it applies there with the same private arms provided they also avoid that new route off their bases.
