# Equal powers at two different price scales on a terminal path

31 December 2026 UTC. A cross-scale test for repeated **off-path** receivers under [sublinear width](width_rank_budget.md). It extends [the local target tests](receiver_power_scales.md) from collisions paid by both endpoints to collisions paid by either endpoint, with a logarithmic loss.

## 1. Statement

Take an ordinary derivation strictly below the one-defect minimum N, of maximum opened logical circumference M tending to infinity and root menu width w. In a rigid opening take a logical terminal path P with \(n=\Theta(M)\) sites. At distinct stations x take one nonbare slot each into a set Y of \(h=o(M)\) sites **off P**. Use the true menus of maxima \(p_x\), each with an actual power \(P_x\), allowing one and two, by [the pole comparisons](hereditary_fans.md#2-two-consequences-of-a-repeated-hub).

Suppose \(p_x=o(M)\) uniformly and put \(D_*=\max p_x\), using one for an empty list. Assume
\[
             (w+h)\log(2+D_*)=o(M).                             \tag{1}
\]
Then at most \((1-\delta)n\) sites are stations eventually for some \(\delta>0\). If the \(p_x\) also diverge uniformly, it suffices that
\[
                     w\log(2+D_*)=o(M).                        \tag{2}
\]
Here h is still sublinear. At the [lowest macroscopic opening](arm_access_consequences.md#1-uniformly-small-nonbare-bills) first omit the \(o(M)\) exceptions with macroscopic individual maxima. Thus under \(w\log(2+M)=o(M)\) and divergent maxima no separate upper bound on the station prices is required there.

This result needs the labels absent from the remainder of the terminal path in §2. It is not a bound on all occupied rim contacts.

## 2. Bins, weights and local assignments

Assume the contrary with \(n-o(n)\) stations. By [the sparse label budget](sparse_label_budget.md#1-setting) discard \(o(n)\) stations so the remaining full maxima at each y satisfy
\[
                     D_y=\max_{x\to y}p_x,\qquad
                           \sum_{y\in Y}D_y=o(n).
\]
Discard unused labels. Use [the path charge](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root) to cut P at its bounded number of slots above w. For the tests varying shorter pieces these large steps stay fixed. Inside the remaining paths take one fixed physical lift. They have \(n+o(n)\) physical sites in all by the same charge. From now on x denotes the actual integer coordinate of a station in one such path.

Use disjoint consecutive ranges called bins on these paths, each of physical diameter at most B. Choose at most one bin per label, and keep any subset of this label's stations within its assigned bin. Trim to logical sites as endpoints. Every replacement between its ends using the held path and these arms fits in a true terminal route if made separately or simultaneously in other bins. Each star is used in just one bin and every used arm is a whole slot. A single visit at a label connects two different stations.

If all assigned arms have price maximum at most B, the number of retained stations in groups of size at least two is \(O(B+w)\). Indeed the bin menus have diameters \(O(B+w)\), since at most constantly many steps on any traversal exceed w and all other nonbare steps have summed maximum \(O(w)\). For each label take one arm at a station as anchor and test all other arrivals paired with it. Every paired menu has a unit change and cardinality at least a fixed positive fraction of its maximum by [ordinary slot counting](rigid_width_exit.md#2-a-bounded-number-of-real-splits) and independent sums. The [shared-arm count](dense_star_arms.md#1-geometry) therefore pays for at least half the retained stations by summed menu excess cardinalities. These menus have difference gcd one in nontrivial bins and add independently on one true terminal template. If their summed excess cardinality exceeded a sufficiently large multiple of \(B+w\), [uneven addition](uneven_sumsets.md) would give a width above w, impossible.

In fact if \(d_{yj}\) is the largest assigned arm maximum of label y in bin j, take an arm attaining that price as anchor. The same argument with weight \(d_{yj}\) at **every other** station of that label still works whenever intervals of these lengths about the counted coordinates have disjoint interiors. The paired menu contains all sums with this anchor, giving the required individual maximum and cardinality even at a much smaller second arm. As in the shared-arm proof, a direct turn between two other arms at the same label uses neither the anchor nor its station. This weighted form is used only when \(B\ge D_*\).

## 3. Paying one endpoint of a collision

For any dyadic \(S\ge4\) call a pair of stations a violation if they are on the same lifted path and
\[
                 P_x+P_{x'}+|x'-x|=S,\qquad
                 S\le8\max(D_y,D_{y'}),                         \tag{3}
\]
where y and \(y'\) are their actual labels. Such a pair can never have the same label, by the actual cycle. It supplies a true path of length S between the two labels, using the two arms and a closed rail interval of length less than S. It misses every other label.

Let \(A_S=\{y:D_y\ge S/8\}\). Each violation touches this set. A family of violations on disjoint closed intervals has private paths except at labels. A fixed length S projection on r labels has at most \(2r\) edges. It is simple by doubling and dyadic-free since a projected dyadic would lift. It is strictly below N so 2-degeneracy applies.

For the violations touching exactly one member of \(A_S\), pack **pairs of violations** at the same low label outside \(A_S\). Use disjoint closed intervals for the entire packing and no repetition of the low label between pairs. Two witnesses in a pair join at that low label to a path of length \(2S\) between high labels. Equal ends are impossible by the actual cycle. Different joined paths meet only at high ends. Thus a maximal packing has at most \(2|A_S|\) pairs, now projecting at length \(2S\).

Mark the used low labels temporarily as high. For violations with both ends in the enlarged high set take a maximal packing of disjoint intervals. This has at most \(6|A_S|\) members by the length S test. Remove the stations in or within S of any selected interval of either packing. This costs \(O(S|A_S|)\) at this scale. There is no remaining violation between two enlarged high labels.

At any one remaining low label **all** its residual violation intervals at this S intersect pairwise. Otherwise add a new pair to the original packing. They are on the same rail and their union has diameter at most \(2S\). Thus all offending low stations of this label are in one such window. Apply §2 to charge them together over all low labels. Partition into bins of length \(8S\), allowing truncated end bins, using a uniform random shift. A given label's window lies in one bin with probability at least one half. Choose this bin for the label on that event. Consequently all the low stations in question cost \(O(S+w+h)\), allowing h for singletons. Delete them. There is no use of a high receiver in these variation tests, and different scales need not give compatible traversals.

Under (2) we can omit the h term. At any fixed tolerance \(\eta>0\), first mark at most \(\eta n\) exceptional stations so every other one has another station to the same label within fixed physical distance R depending on \(\eta\). This is [local diversity §4](station_neighborhoods.md#4-density-of-contacts-to-the-very-same-receiving-vertex) on the post-budget list with diverging arm maxima. For precision one may use its proof on the fixed physical lifts, or first take a fixed sufficiently large logical radius there and discard stations at that distance from nonbare rail edges, of which there are \(O(w+1)\). Each label's charged window can include one such companion for a singleton. Use the original post-budget list for companions, even at stations omitted from other tests. All the labels charged here have \(D_y<S/8\), so their companion prices also fit. Their windows now have diameter at most \(2S+2R\). Use bins of length \(8(S+R)\). In this low-label charge there is a label with \(\min p_x\le D_y<S/8\). Thus \(R\le S\) whenever this charge is needed for sufficiently late graphs. The result is \(O(S+w)\), leaving the initial exceptions untested only once over all scales.

Finally sum over all dyadic \(4\le S\le8D_*\). We have
\[
                    \sum_S S|A_S|\le16\sum_y D_y=o(n).
\]
The other S terms sum to \(O(D_*)=o(n)\). Hypothesis (1) pays for every remaining cost. Under (2) use the improved version at each fixed \(\eta\), then decrease \(\eta\) slowly. Thus deleting only \(o(n)\) stations leaves **no** violations (3). All budgets still refer to the pre-deletion list.

## 4. A local maximum price per class

Fix a large integer k. On each lifted rail partition into bins of at most \(B=\lceil n/k\rceil\) consecutive integer sites, with half-site boundaries. There are at most \(2k\) bins in total for sufficiently large fixed k and late graphs. Compute \(d_{yj}\) on the post-budget list of §2 before the deletions of §3, using only stations of y in bin j. For each such station define
\[
                    I_x=[x-8d_{yj},x+8d_{yj}].
\]
On the disjoint union of the lifted coordinate lines let \(m(t)\) count the different labels covering t in its bin by these intervals. We have, with absolute constant independent of fixed k,
\[
                         \int\min(k,m(t))\,dt\le C n .            \tag{4}
\]
As usual extend an integer site's bin to cover its unit cell.

Indeed discard from this argument all stations within \(10D_*+2\) of a bin boundary. Their intervals lie in strips of length \(O(D_*+1)\) per bin, so the truncated loss is \(o(n)\) with k fixed. Keep the old anchors, which may be in those strips. Assign each label uniformly to one of the bins, independently, retaining only its occurrences there. The expected length covered is at least a constant times \(1/k\) times the truncated integral for the retained test set before assignment. This follows at each t from the probability of at least one success in \(m(t)\) independent trials of parameter at least \(1/(2k)\).

For every assignment, intervals of the assigned anchors themselves cost at most \(16\sum_y D_y=o(n)\). Take disjoint other intervals greedily by decreasing length in each bin. Their total length dominates one third of the remaining union. Apply the weighted form of §2 to their centers with the indicated anchors, using \(B>D_*\) eventually. The total weight is \(O(B+w)\), and the selected length is sixteen times this weight. This proves (4). We can keep excluding boundary stations in the rest of the proof, retaining just the old \(d_{yj}\)'s and (4) for their original bins.

## 5. Growth to a more expensive receiver

On the surviving stations form the two coordinates \(F_x=x+P_x\) and \(G_x=x-P_x\). They are injective separately on each rail since an equality would violate (3) at twice the larger power. Remove the \(o(n)\) stations in the boundary strips. Both image sets now occupy all but \(o(n)\) of the integer sites in the bins, since each map has domain of size \(n-o(n)\) and both images stay in their own bins.

For each surviving x put \(d_x=d_{yj}\) and let \(S_x\) be the least power of two strictly greater than \(4d_x\). Consider the point
\[
                            t_x=F_x-S_x .
\]
It is in the same bin. If \(t_x=G_u\) then
\[
                        u-x=P_x+P_u-S_x.
\]
Equality of the stations is impossible. A negative difference would violate (3) since \(S_x\le8D_y\). Hence u is a **later** station with
\[
                       d_u\ge P_u>3d_x,\qquad u-x<P_u .         \tag{5}
\]
It necessarily bears a different label, since the budget is fixed for that label in this bin.

The map \(x\mapsto t_x\) can have collisions across labels. Here is a bound for them. For any finite set E of integer sites, \(1\le l\le k\) and \(0<\tau\le1\),
\[
            |\{x:t_x\in E\}|
               \le C'\bigl(|E|/\tau+n/l+\tau l n\bigr).           \tag{6}
\]

Exclude centers with more than \(\tau d_x\) points of E within distance \(24d_x\), costing \(O(|E|/\tau)\) by the disjoint largest-interval cover and its triple enlargements. Also exclude centers with at least half of \(I_x\) in \(\{m>l\}\), costing \(O(n/l)\) by the same cover and (4). Within each bin and label separately take disjoint \(I_x\)'s greedily among the remaining preimages of E. Each represents only \(O(\tau d_x)\) centers. Indeed they have the same \(d_x\), lie within \(16d_x\) of it and give different points of E within **\(24d_x\)**. The sum of the selected lengths over all bin-label pairs is \(O(l n)\), since at least half of each interval is away from \(\{m>l\}\), and the multiplicity there is at most l. This proves (6).

Choose a fixed positive integer r. Starting with E the holes of G, form the set of failed stations having \(t_x\in E\). Enlarge E by the G images of the failed stations, and repeat r times. With k chosen sufficiently large after r, the number of failures through r steps is at most \(n/2\) for late graphs. Indeed if \(\beta=|E|/n\) is small, take \(l\) near \((\beta+k^{-3})^{-1/3}\) and \(\tau=l^{-2}\). The new normalized bound is at most \(\beta+O((\beta+k^{-3})^{1/3})\). For fixed r the r-fold bound tends to zero on first sending n to infinity and then k to infinity. Only the holes in the original bins enter.

Hence at least \(n/3\) stations begin a chain of r successful steps. By (5) its labels are all different, and the displacement from its first center to any later center is at most \(3/2\) times that later budget by geometric summation. Thus the intervals of all those later labels cover the entire unit cell of the first center. With \(k\ge r\), (4) gives \(rn/3\le C n\). Choose r larger than \(3C\) for a contradiction.

This proves the density gap. The logarithm here comes from counting clusters of the low receiving label at different price tests. The price and overlap estimates after the deletion cost no further scale factor. The hypotheses still involve a genuine terminal path with hubs off it, and do not yet give an absolute width or circumference theorem.

[Checks](check_receiver_escalation.py) and [receipt](check_receiver_escalation.txt) test the two-stage interval packing and explicit chains of up to twenty successive budgets. The artificial chains only test the arithmetic and show why growth alone needs a separate coverage estimate. They do not assert a graph realization.
