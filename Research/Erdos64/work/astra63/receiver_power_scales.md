# All direct receivers behave as one for short two-arm power tests

31 December 2026 UTC. A no-rate consequence of the [sparse receiver budget](sparse_label_budget.md). In this test a single global deletion pays for **all choices of powers, scales and labels**, including existing labels on the source path. There is no permission to merge labels in a multiple-turn graph.

## 1. Simultaneous exclusions

Suppose a path X of n **physical** sites in a simple dyadic-free graph of order at most the one-defect minimum N has stations at distinct coordinates \(x_i\). Each has a private arm to an actual site \(y_i\) of a label set Y disjoint from the station sites. Labels may lie on X. Each offered arm path is simple and meets X or Y only at its two indicated ends. Its edges are outside X, its open support avoids X and Y, and the supports for different arms meet at most at a common receiving end. Let \(A_i\) be the offered prices, and at each label y put a positive **budget** \(D_y\). Individual offers can even exceed this number.

Write \(\mu=\sum_y D_y\). For \(T\ge1\), after deleting \(O(T\mu)\) station sites, the following implication holds for every distinct remaining i,j and every pair of actual choices \(a\in A_i,\ b\in A_j\):
\[
   a+b+|x_i-x_j|=S,\qquad S\in\{4,8,16,\ldots\}
                \quad\Longrightarrow\quad
                     S>T\min(D_{y_i},D_{y_j}).                 \tag{1}
\]
Only the two separate arms chosen in that test and their connecting interval are used.

To prove it, at each such dyadic S take the high labels \(Y_S=\{y:D_y\ge S/T\}\). Discard stations at distance at most S along X from any member of \(Y_S\) on X. This costs \(O(S|Y_S|)\). Consider every alleged violation on pairs still usable at this scale. The whole rail interval between their starts has length below S and misses \(Y_S\); low labels on it do not matter. The two tested arms and that interval thus form a simple path between distinct high labels with interior missing \(Y_S\), since equal ends would give a dyadic cycle. Take a maximal family with disjoint closed rail intervals, fixing one witness per pair. The paths are internally disjoint and meet only at their high ends. Project them as edges on \(Y_S\). Parallel edges would give a cycle of length \(2S\), and any dyadic cycle in the simple projection lifts at multiplier S. Thus there are at most \(2|Y_S|\) projected edges. Indeed a minimum-degree-three subgraph would contradict the order comparison since any nonempty selection uses at least one further physical site and so has strictly fewer endpoints than N.

Every remaining violation meets one of the selected intervals. Delete every station within S steps of such an interval, again at cost \(O(S|Y_S|)\). The sum of these costs, including the first discards, is \(O(T\mu)\) since
\[
           \sum_{S\ \mathrm{dyadic}} S |Y_S|
             =\sum_{y\in Y}\sum_{4\le S\le T D_y,\ S\ \mathrm{dyadic}} S
             \le 2T\mu .
\]
Taking the union of the deletions gives the simultaneous statement.

## 2. Density at every price scale

Suppose now \(\mu=o(n)\). Choose \(T\to\infty\) as slowly as needed with \(T\mu=o(n)\) and apply §1. For **any** real \(D\ge1\), consider all remaining stations satisfying
\[
               4D\le T D_{y_i},\qquad
               A_i\cap[1,D]\text{ contains a power}.           \tag{2}
\]
A power here may be one or two. In every coordinate interval I of X the number of these stations is at most
\[
                              (|I|+4D)/2,                      \tag{3}
\]
where \(|I|\) counts integer sites. The same upper bound holds for the **number of powers counting each available power at each site once**.

Indeed let S be the least dyadic strictly above \(2D\), so \(S\le4D\). For each offered power P in this range place both \(x_i+P\) and \(x_i-P+S\). A same-sign collision is between distinct origins with different powers and gives the forbidden length twice the larger one, at least four. A mixed collision gives length S with distinct origins because \(S>2D\). These are exactly tests of (1) at admissible prices. The images lie between the first site of I and its last site plus S. This proves (3).

For example, when \(D_*= \max_y D_y\) and \(D_*\ll n\), a nearly fully served path must have at least \(n/2-o(n)\) sites whose labels have \(D_y<4D_*/T\) **or** whose arms offer no power below or at \(D_*\). If every arm price is bounded by its label budget and there is at least one power per station, the latter exception disappears. More generally on an interval of size much larger than D, almost full service by stations having power at most D requires at least half the sites, to vanishing relative error, on labels with budget below \(4D/T\). This interval inference assumes almost full service **after** the global deletions on the interval in question.

The local estimates are independent of the number of scales available on a sequence. One can use separate intervals with unrelated D. For instance, on any disjoint family of intervals \(I_j\) with assigned \(D_j\) for which \(\sum D_j=o(n)\), at most \(\tfrac12\sum |I_j|+o(n)\) original sites satisfy (2) at their assigned scale. This uses no equation involving both endpoints of more than one test.

## 3. Application to width failure

Take a simple logical terminal path P of \(\Theta(M)\) sites as in [the sparse label budget](sparse_label_budget.md#1-setting), with both occupied and off-P labels allowed. Retain the list there, including any bare stations. Use the budget \(D_y=\min(w,\max_{i:y_i=y}p_i)\) at each used label; the sum is \(o(M)\). A rotation of P or redirection of its edges is not needed.

For clarity, a physical path lifting P may be long. [The arbitrary-path bound](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root) shows there are only \(O(1)\) slots on P of maximum above w. Delete those edges to split P into \(O(1)\) paths. The total physical length after choosing arbitrary prices on the remaining slots, plus the number of paths, is \(|V(P)|+O(w)\); each bare step has price one. Use §1 separately on these paths, allowing the list of labels to be repeated in the charge. The actual station edges use their own distinct slots off P and all the hypotheses of §1 hold. The additional loss is \(o(M)\) for \(T\to\infty\) sufficiently slowly.

Every nonbare slot offers at least one actual power, allowing one and two, by [the chain power test](hereditary_fans.md#2-two-consequences-of-a-repeated-hub). Therefore (3) on each path simultaneously bounds the supported starts with \(p_i\le D\le T D_{y_i}/4\). In terms of logical coordinates, on any collection of disjoint subintervals of the split paths with separate thresholds \(D_j\ge1\) and \(\sum D_j=o(M)\), at most half their total logical site count plus \(o(M)\) starts can pass their assigned test. The coordinate conversion costs \(O(w)\) in total because the summed excess physical length of the remaining P slots has that bound.

If all \(p_i=o(M)\) uniformly, use instead the actual maxima as budgets by [the unclipped conclusion](sparse_label_budget.md#1-setting). In particular on a hypothetically fully covered path, up to \(o(M)\) exceptions, no spatial partition with \(\sum D_j=o(M)\) can put more than half the sites on labels within any **fixed factor** of the locally assigned \(D_j\). To see this with factor \(C\ge1\), test \(C D_j\) and use \(T\ge4C^2\). Neighboring intervals need not use the same factor in choosing the thresholds as long as all those factors are bounded by C. This is a restriction on the joint distribution of positions and costs.

This argument applies to actual individual paths, and to separate tests on any disjoint stretches of those paths. With budgets but no lower bound on their ratios to the positions' working scales, it cannot claim simultaneous disjointness between the two images of **all** powered stations. In particular the small total of budgets is not a bound on the maximum budget times the number of labels.
