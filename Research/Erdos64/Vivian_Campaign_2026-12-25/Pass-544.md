# Pass 544 — A sparse-label obstruction on genuine switch banks, with occupied receivers

30 December 2026 UTC. **Written conditional progress, not an unrestricted ceiling.** Mabel's latest [high-target extension](https://github.com/EvanDashRust/Conjecture-Killers/blob/4edcc07e0e05559e73db33ca96566dbc481a31ce/Research/Erdos64/work/astra63/high_target_extensions.md) and [occupied logical access](https://github.com/EvanDashRust/Conjecture-Killers/blob/4edcc07e0e05559e73db33ca96566dbc481a31ce/Research/Erdos64/work/astra63/occupied_logical_access.md) reduce the growing qualified top-opening obstruction to two repeated sparse-label cases: (i) genuinely adjustable long-price arms to occupied rim sites, or (ii) bounded entire true maximum access to sparse labels, on or off the rim. Her [off-rim price tail](https://github.com/EvanDashRust/Conjecture-Killers/blob/4edcc07e0e05559e73db33ca96566dbc481a31ce/Research/Erdos64/work/astra63/off_rim_price_tail.md) permits arbitrary logical lengths with a small change at the same endpoints. These strengthen the preceding conditional bounds. We target the short-access case using genuinely independent switches. The principal advance over [Pass 541](Pass-541.md) is that **different labels' collisions are useful too**. They yield a fixed-power projection, not just a cycle at a common label. Thus the required number of labels becomes linear, not a small power of the bank size. Occupied labels and bounded conflicts with alternatives are permitted.

## 1. Precise hypotheses and conclusion

Let G be finite simple with no simple cycle of length 4,8,16,... and let N be the one-defect minimum as in the campaign (use infinity if that comparison has no minimum). All physical constructions below lie in G; assume |Y|<N for the label set Y. In the intended application G is a physical body of order at most N and some switch-bank sites lie outside Y, so this strict inequality holds.

Take a real path P with an ordered list of consecutive disjoint switch intervals, each a subpath of P. Adjoin fixed straight gaps to the intervals if needed, so their successive start sites and the final end are v_0,...,v_b. A switch interval has an actual straight passage of price f_i (the original P segment), and two alternative actual simple v_i,v_(i+1) passages of prices d_i,d_i+2. The union of the three supports meets P only within its own interval. Complete supports of different intervals may meet only at their consecutive endpoints. Any concatenation of these choices is an actual simple path. Assume the absolute displacement from straight is bounded:
    |d_i - f_i| <= K_0
for a fixed integer K_0. The interval itself need not have bounded price. Pass 541 §1 has this property, because the alterations to straight consist of a bounded number of bounded-price local cells; the potentially long intervening gaps are left straight.

At some of the switch **start** sites, take one actual simple arm to a site of Y, of length between 1 and a fixed H. Its open interior avoids P and Y. Arms have distinct starts outside Y, and their supports meet only at possibly repeated final labels. Their open interiors may meet the off-P switch supports. Targets may lie on P, or anywhere within the switch supports; they need not be new or free vertices.

Suppose in a growing family the total bill of straight P is O(M), the number of switches is O(M), and there are Omega(M) such arms at switch starts. Then the number of different final labels is **Omega(M)**. In particular a sparse set Y=o(M) cannot accommodate this bank. No assumption on the rate at which |Y|/M tends to zero is needed.

Here and below Omega(M) denotes a fixed positive fraction along the growing sequence under consideration. This does not assert that an arbitrary positive-density family of rim access starts coincides with a positive-density independent switch bank. That extraction is a remaining obligation. The labels are not treated as free vertices in any maximizing-rim comparison.

## 2. Make every switch neutral in parity relative to the original path

Call an original group good if d_i and f_i have the same parity, otherwise bad. A group with a chosen arm contributes one marked start. At least half the marked starts are in one of these two kinds.

If the good kind wins, keep all good groups, taking the intervening omitted groups straight. If the bad kind wins, pair consecutive bad groups, ignoring the last if necessary. Use either of the two offsets in that list. At least half the marked starts of the bad kind, up to two end losses, occur as first members in one of these pairings. In each pair use the lower option in both groups, or the upper option in the first and lower in the second. The two prices differ by exactly two. The discrepancy from taking both straight has even parity, since two odd discrepancies were combined. All intervening material is taken straight.

Keep only the marked starts of the retained groups (or their pairs), rather than requiring a mark inside a new switch interval to remain accessible. Adjoin straight gaps between retained groups to the preceding group. Discard any initial or final unused straight part as necessary. We have lost at most a constant factor of the original marked starts and O(1) end losses; in particular their number is still Omega(M). Every group now supplies the original straight passage of length f_i and two independent choices of prices d_i,d_i+2 with
    d_i = f_i (mod 2),    |d_i-f_i|<=K
for K=2K_0 (increase to a fixed larger constant if the lower option was relabelled). Complete supports remain disjoint off consecutive boundary sites, including the straight paths. Each group's off-P support is a subset of the original one or two altered groups. The sum of new midpoint bills is O(M), because the straight bill is O(M), the discrepancy from straight is bounded, and at most O(M) groups were retained. We use the new starts as v_i henceforth. This parity-neutral regrouping is essential: deactivating a group can now never change the parity of an available cycle.

Write
    x_0=y_0=0,
    x_(i+1)-x_i=d_i+1,    y_(i+1)-y_i=d_i,
and L=x_b for this new bank. These are increasing integer coordinates. For a fixed A>=1 discard boundary i when some j>i satisfies x_j-x_i>A(j-i). At most L/A boundaries are lost: greedily cover the earliest such uncovered index by a witnessing interval [i,j) of gaps, and repeat. Those intervals are disjoint, so A times their total number of indices is bounded by their total bill L. In the above growing application take A sufficiently large fixed that the remaining marked starts still have positive linear count. For a regular pair i<j of surviving starts,
    j-i >= (x_j-x_i)/A.                                    (1)

Below we bound the regular contacts by a power law in the *number of distinct labels*, without requiring them to share a label.

## 3. Local dyadic comparisons survive bounded conflicts and occupied labels

Let a_i<=H be the actual length of the arm at i. Partition contacts by the bit
    y_i+a_i (mod 2).
For a fixed dyadic D, consider a pair i<j of regular contacts in the same bit class with
    |x_j-x_i-D| <= D/(8A).                                  (2)
We will take D>=D_0, where D_0 is a sufficiently large fixed power of two depending only on A,H,K.

Mark any group whose complete support contains a site of Y. A label belongs to at most two groups, by complete support privacy (including straight). A label not in the bank marks no group. At this scale we may delete at most O(D |Y|) contact starts to ensure that every remaining candidate pair has its whole segment support avoiding Y. Indeed a candidate satisfying (2) spans at most 2D in x coordinates. If its segment includes a marked group g, its first index i has coordinate in [x_g-2D,x_g]. Remove all contact starts in these intervals for every marked g. Coordinates are distinct integers. This cost includes the case of a label at a boundary, as both adjacent groups are marked. Labels at the initial or final boundary are handled by the incident group. The removed starts do not have to be deleted from the ambient graph. In particular a label may be on the original P outside the proposed segment, and can be used there as a genuine endpoint. We never ask a tested path to visit its own label twice.

For a surviving pair, turn **off** each group in its segment meeting an open vertex of either arm, replacing both of its choices by its straight passage. At most q=4(H+1) groups are turned off: each arm has at most H+1 sites and any one belongs to at most two groups. Since the arms are off P internally and the test segment avoids Y, nothing on the straight path conflicts with either arm. The true center of the remaining set of consecutive even-step prices for the bank part differs from x_j-x_i by at most q(K+1); the radius is at least j-i-q. Both actual arms together cost at most 2H. Hence the center of the full path between their labels differs from D by at most
    D/(8A)+q(K+1)+2H.
Its radius is at least
    (D-D/(8A))/A - q.
For D_0 sufficiently large these inequalities place D strictly inside the attainable price range, for example take D_0>=64 A(q(K+1)+2H+q+1). Its lower parity is even: adding the two arms to the original lower axis gives y_j-y_i+a_i+a_j, even by the bit condition; every deactivated group preserves parity by §2. The residual independent choices of difference two fill every integer of this parity within the centered interval. Thus there is an actual simple path of length exactly D between the two labels, or a simple cycle of length D if they coincide. Its open interior avoids Y and consists of the actual two arms and a legitimate choice in the bank segment. The latter case is impossible in the dyadic-free graph, so the two labels differ.

This construction does not require a global choice of which switches are turned off. It uses only two arm paths in a pair, then will thin the pairs to make the resulting chosen paths simultaneously private. It works even when an arm hits the off-P support at many places, provided its actual length is bounded as prescribed. No high-label incidence count is used.

## 4. Different labels are paid by the same fixed-power projection

At the fixed scale D, after the label-group deletion, take an inclusion-maximal family of candidate pairs whose closed bank index intervals are mutually disjoint. Denote its size by k. Their whole bank-segment supports are disjoint. Arms of different pairs are disjoint off Y by hypothesis. The only remaining potential conflicts are from one pair's arms to another pair's bank support. Make a directed edge for such a conflict. Each pair has at most 2(H+1) arm vertices; each can lie in at most one other selected segment because their complete supports are disjoint. The outdegree is therefore at most 2(H+1). The underlying simple conflict graph is 4(H+1)-degenerate by the same edge bound on all induced subgraphs. Color greedily in at most 4(H+1)+1 colors and keep a largest class. This gives at least k/(4(H+1)+1) records with no cross-conflicts.

Perform §3 separately on each of them. Their interiors are now simultaneously disjoint off the actual labels and miss every label. Project each actual D-edge path to one edge on its two distinct labels. No loops or parallel edges can remain. A parallel pair would give a simple physical 2D-cycle. Nor can the projected simple graph have a dyadic cycle, since every one would lift to a simple physical cycle with the same power multiplier D. This graph is strictly below N since it has at most |Y| vertices. If it had any nonempty subgraph of minimum degree at least three, that subgraph would be a smaller dyadic-free one-defect candidate, impossible by definition of N. Consequently the projected graph is 2-degenerate and has at most 2|Y| edges. This proves
    k <= 2(4(H+1)+1)|Y|.                                   (3)
The common multiplier D is used only on this one fixed scale, and no assumption is made that arbitrary sums of dyadics are dyadic.

By maximality, every surviving candidate pair has a closed index interval meeting one of the k selected intervals. All their x spans are <=2D. Delete contacts in the x interval of each selected interval enlarged by 2D on both sides. Its length is <=6D, and integer coordinate spacing gives at most 6D+1 contacts per selected interval. This hits all candidate pairs. Together with the earlier marked-group deletions, this proves:

For each fixed dyadic D>=D_0 there is a set of O_H(D |Y|) regular contacts whose removal destroys **every** same-bit pair obeying (2). This only pays for pairs of close-by starts at the tested scale. There is no summation over all possible scales or over all incidences at labels.

## 5. Finite-scale density decay: a linear label count is necessary

Let P_0 be the least power of two >=max(32,16A), a fixed integer. Test j dyadic scales D_0 P_0^(j-1),...,D_0. Delete the union of the preceding contact sets at these scales. Total deletions are O_H(|Y| D_top) with D_top=D_0 P_0^(j-1), by the geometric sum. For any fixed number j, this is o(M) if |Y|=o(M).

For one bit class partition [0,L] into half-open consecutive intervals of length 2D_top with dyadic integer endpoints relative to zero, padding the last interval. (If the last endpoint equals a division boundary include its extra unit cell.) In any parent of length 2D at a tested scale, subdivide into P_0 equal consecutive cells of integer length 2D/P_0; choose D_0>=P_0 to ensure the final cells have integer length. Pair cells in the first half with their translates by D in the second half. By the deletion result, at most one of each pair can contain a surviving coordinate: two coordinates in paired cells have difference within 2D/P_0<=D/(8A) of D. Only half the cells can survive. Apply the next test in each surviving cell, which has exactly the parent length at that next scale. After j stages the total occupied integer-cell capacity for one class is at most (L+1+2D_top)2^(-j). Sum over the two classes and restore the deleted contacts. If k_reg is the regular contact count we obtain the finite inequalities
    k_reg <= 2^(1-j)(L+1+2D_top) + C_H |Y| D_top
for every positive integer j, with constants also allowing the fixed binning choices. This argument is valid even if D_top exceeds L (padding may then dominate).

As a quantitative form, with theta=1/log_2(2P_0)>0, optimize the displayed bound by taking P_0^j 2^j of order (L+1)/(D_0(|Y|+1)), using the trivial k_reg<=L+1 when that ratio is bounded. It gives
    k_reg <= C_(A,H,K) (L+1)^(1-theta) (|Y|+1)^theta.        (4)
In the intended growing bank k_reg>=cM and L<=C_1 M, so (4) forces |Y|>=c' M for sufficiently large M. Equivalently, choose a large **fixed** j so the angular density term is below cM/2; the sparse-label cost is then o(M), contradiction. This last description explains why there is no required rate of growth or polynomial sparsity.

The constants in the finite-scale deletion can be taken O(H+1) multiplying |Y|D: the conflict loss is at most 4(H+1)+1 and the interval cover costs at most 6D+1 per kept interval. One may take D_0=O_A((H+1)(K+1)) after increasing to the next dyadic. Thus for fixed A,K, the same optimization works with (H+1)^2(|Y|+1) in place of |Y|+1 in (4), with a constant independent of H. In particular, even slowly diverging chosen arm lengths are allowed when (H+1)^2(|Y|+1)=o(M). This is an additional conditional small-arm regime, not a claim about the arbitrary diverging long-price branch.

This improves the common-tree bound of Pass 541 from a count for each exterior hub, which gives only power-law many labels, to a simultaneous sparsity obstruction by using different labels on the fixed-power projection. It uses the extra hypothesis of private arms between different stations; a tree resource with intersecting arm interiors at multiple sites need not satisfy it.

## 6. Scope and the still-open extraction

All proof hypotheses are met by a Pass 541 switch bank with Omega(M) of its original group starts sending bounded physical price private arms to Y, even if the receivers are old occupied rim sites and even if those arm supports hit a bounded number of switch choices. In the Mabel bounded-price branch a chosen physical route per arm already supplies that bounded length and privacy. The missing input is that a positive proportion of those actual access starts lie on an independently variable switch bank (or a version of it aligned to those starts). It cannot be inferred merely from two linear subsets of a rim, since their locations may be disjoint. Long adjustable arms to sparse occupied sites with no bounded chosen price still also require a different test. No top-opening absolute M ceiling, numerical or unrestricted N ceiling, or end-to-end Lean proof is claimed.

Mabel's latest [cut orientation](https://github.com/EvanDashRust/Conjecture-Killers/blob/4edcc07e0e05559e73db33ca96566dbc481a31ce/Research/Erdos64/work/astra63/cut_orientation.md) may help derive that alignment: at almost every joint of a sparse-cut return core the actual loss-plus-outdegree bill is at most two; the positive-loss sites form a forest. We have not yet shown it forces the needed switch-bank overlap.

[Independent controls](Pass-544-controls.js) and [receipt](Pass-544-controls.txt) test parity grouping, arithmetic under turning off groups, conflict-graph coloring, greedy interval covers, and angular cell counts. They are synthetic auxiliary checks, not a verification of the extraction dependencies or an unrestricted proof.
