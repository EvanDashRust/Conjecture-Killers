# The width itself bounds every list of small movements and all but constantly many large ones

31 December 2026 UTC. Written consequences of [movement counts](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus), [the mixed-window argument](mixed_run_windows.md#2-a-lower-bound-on-movement-at-any-large-slot-of-a-large-rigid-opening) and [uneven interpolation](uneven_sumsets.md). Here the scale in the clipping is the **longest integer interval** w in the starting raw's terminal menu. No polynomial loss in w versus circumference is assumed.

## 1. Bounded rank along a descent

Take an ordinary body X of order strictly below N and let \(w\ge1\) be the maximum difference of the last and first terms of a consecutive integer interval in its price menu. One can start also with a genuine nonbare chain and choose a raw in it. Fix an arbitrary physical derivation and any downward chain. At each step keep the whole menu U of added costs conditional on using the indicated child, and write \(t=\max U\). The child need not be maximizing. Plain steps with one raw in a parallel alternative and two exterior leads have fixed cost two. Then for an absolute C,
\[
 \boxed{\quad
      \sum_{\text{nonplain steps}}\min(t,w)\le Cw .
       \quad}                                                    \tag{1}
\]
For one proof, take any number of nonplain steps not offering a unit change. Their movements have bounded maximum by [the bare reduction](half_linear_prices.md#2-the-total-cost-of-small-movements), and each offers a change of two. Fix a unit pair in the final raw of the chain, which supplies such a pair by [the unit theorem](spare_unit.md). Thus k such steps give an ordinary interval of width at least \(2k+1\). This accounts for \(O(w)\) total maximum of these steps.

For every other nonplain step the menu has a unit pair and excess cardinality \(|U|-1\ge c t\) with an absolute c. The proof of [the expensive encounter calculation](logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent) applies without using an upper scale, a price bound on the parent or a bound on the minima for this **count**. This is because it uses only the two-track movement at the chosen slot and its flanking terms, or the independent cut shores and flanks.

Use the following elementary list test. For any independent family of menus having these unit and count properties with maxima t whose translated sum lies inside the root menu, the members with \(t\le 4w\) have summed maxima \(O(w)\), and only \(O(1)\) others are possible. On the first part add all menus using [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) with height \(4w\). The combined width of the hull is at least c times the sum of maxima and the endpoint losses are \(O(w)\), proving the assertion also if the guaranteed interval was empty. On the second part pair up terms. From the first of each pair, take all actual prices in an interval of \(4w\) consecutive integers containing \(\gtrsim w\) prices by averaging from the top down. If the chosen set is a singleton its sum with the second term's fixed unit pair still has excess cardinality \(\gtrsim w\) after decreasing the constant. Use just the unit pair of the second term in every case. This pair of actual sets has summed diameter at most \(4w\), unit difference and excess cardinality \(\gtrsim w\). Too many pairs would give width greater than w by the same sumset estimate. This proves the test. Apply it to the remaining movements, all of which add independently on that one descent. This proves (1).

## 2. A uniform logical-path consequence without enclosing the root

At **any** rigid opening in this derivation, for **every** simple logical path Q off its marker,
\[
                       \sum_{\substack{e\in Q\\e\ {\rm nonbare}}}
                              \min(p_e,w)\le C'w ,                \tag{2}
\]
where \(p_e\) is the entire slot maximum. Indeed first take a terminal route. Its nonbare slot menus have the linear count with unit step by [ordinary slot counting](rigid_width_exit.md#2-a-bounded-number-of-real-splits), and all combinations are genuine with the remaining choices fixed to the root. The preceding list test applies. On a logical circuit take disjoint approaches from the marker ends to the circuit and use each complementary arc in a terminal test. This covers each slot even if both approaches are trivial. Finally apply [the ten-cycle cover](path_price_cut.md#other-paths) in the restored simple rigid skeleton. On a covering circuit through the marker use the terminal result, and otherwise the circuit result. The marker contributes no weight in the test. On a dipole take the two alternatives separately.

This controls \(\#\{\text{nonbare slots in }Q\}\) by w times a constant. More importantly, only a constant number of slots of maximum above w can occur, and all other nonbare slots together cost \(O(w)\) at their true maxima. This bound even holds when the full root has no known closing return.

## 3. A movement lower bound at every rigid scale, with at most two exceptions

At one rigid opening let L be the length of a longest marker-free logical cycle **here**. For any nonbare slot g take the movement outside g as a whole, of maximum t. There are absolute constants \(C_1,C_2\) such that
\[
              L\le C_1(1+t)+C_2(d_g+d_h),                        \tag{3}
\]
where h is the possible bridge after deleting the marker and g and a missing term is zero. Each d is the true minimum of the indicated slot.

Use the [two-track removal argument](mixed_run_windows.md#2-a-lower-bound-on-movement-at-any-large-slot-of-a-large-rigid-opening) at this opening. Before the use of any signed slot estimate it gives, on closing the remainder interval merely by the minima of g,h,
\(c(L-2)-C(t+1)-d_g-d_h\le0\) if the circuit uses g. If g is missed, \(L\le7t\). This proves (3). Consequently, for L above a fixed constant,
\[
     t\ge c_0 L\quad\text{for all but at most two nonbare slots g}.      \tag{4}
\]
Indeed if all slot maxima are less than \(c_0L\), (3) suffices for small enough \(c_0\). Otherwise fix any slot f with maximum at least \(c_0L\). For every g distinct from f and individually compatible with f, its movement has \(t\ge p_f\) by actual substitution. At most one further g is incompatible with f, by uniqueness of the third edge of the cut with the marker and f.

In fact (3) proves the stronger restriction that if even one \(t<c_0 L\), then, for \(c_0\) small and L sufficiently large, at least one of g,h has true minimum \(\gtrsim L\) and **negative** interval excess of magnitude \(\gtrsim L\). To see this first use the two best intervals as in (3) to get \(E_g+E_h\le-c'L\). The singleton at a minimum bounds \(-E_i\le d_i\) individually. A bare present h contributes only \(-1\). In particular no exception in (4) is needed if all proper raw descendants satisfy even the V condition \([l,2l+1]\), because a whole slot then has excess at least \(-1\) by the count of joins. Also, by [the common-scale proof](mixed_run_windows.md#2-a-lower-bound-on-movement-at-any-large-slot-of-a-large-rigid-opening), these exceptional steps have \(L=o(L_*)\) along any sequence of unbounded L, where \(L_*\) is the maximum logical circumference **in the subtree rooted at this occurrence**, if the threshold \(c_0\) is taken below the absolute constant in (3). More explicitly the signed slot bounds give \(c'L\le o(L_*)\); otherwise take a subsequence with \(L/L_*\) bounded away from zero.

Combining (1) and (4), for each descent the sum of \(\min(L,w)\) over the nonexceptional rigid steps is \(O(w)\), since the chosen movement still contains the movement outside the entire slot with fixed translations. Every rigid step whose own circumference equals its subtree maximum may be included as well, at a uniform constant cost. Indeed (3) and the signed slot proof give t proportional to L once L is sufficiently large, with bounded L absorbed by the positive nonplain cost in (1). Thus the number of such steps with \(L\ge w\) is absolutely bounded.

## 4. Consequence for a hypothetical width failure

Suppose \(w=o(M)\) where M is the maximum opened logical circumference in the whole derivation. After passing to a subsequence there is a rigid occurrence of local circumference \(L=\Omega(M)\) such that every strictly lower opening in that occurrence has logical circumference \(o(M)\), uniformly. Start at an opening attaining M. Whenever the largest strictly lower ratio to M has positive limsup, pass to a subsequence achieving a positive lower bound and move to a strictly lower opening attaining that maximum. Each earlier selected occurrence was maximal in its own subtree, and has contributed to (1) at a count above the w cap. So only boundedly many moves are possible. At the final occurrence some approximating subsequence has the claimed uniform smallness.

The proof does **not** give \(p_e=o(M)\) for every remaining slot, since the true price theorem on lower subtrees still loses a polylogarithmic factor, and a whole slot may be serial. The bound on a single logical path in (2) makes a uniform exception for only constantly many large prices on that path.

## 5. Even an unqualified root now has a linear logical bound in \(M+w\)

At every opening let L again be its **local** maximum marker-free circumference. Then
\[
                  \# E(Q)\le C''(L+w+1)                          \tag{5}
\]
for every simple logical path Q of that opening, without an enclosure, even when the largest physical price requires a different bound. It suffices by the ten-cycle argument to check terminal paths, since a cycle excluding the marker already has length at most L.

Take such a terminal path P. Partition into complete tiles of \(B=\lceil C_3(L+w+1)\rceil\) edges and one shorter remainder. In each complete tile keep its section, chords and components off P confined to that section, assigning boundary ties once. Restore the whole slots of this tile. Any omitted component with a contact on the section must have it within L steps of a section end, by closing a passage between extreme contacts with the old P segment. The same holds for chords. Thus there are at most \(2L+6\) possible low sites per complete tile. Distinct tile choices between their respective ends concatenate to a true terminal route. The projection of a tile passage is a logical route using the visited slots in full.

A tile admitting **some** end-to-end use of a slot with maximum above w costs at least w in (2), simultaneously one such witness on every indicated tile. Consequently there are at most \(C'\) such tiles. On each remaining tile take its physical through core between the tile ends. Its low-site count is at most twice the previous bound: every component hanging at a single joint away from that core must contain an old low site, or pruning the joint if a leaf gives a forbidden smaller comparison. All physical edges in the through core occur on tile-end passages, so only slots of maximum at most w can contribute. Every simple cycle traversing whole slots has length at most \(L+C'w\) by (2) and the logical circumference. A cycle internal to one slot costs at most twice that slot's maximum by the independent block and cycle approaches. Thus the circumference in this core is \(O(L+w+1)\).

By [linear omission](linear_omission.md#1-statement) the core has a true interval of excess at least
\[
                     c B-C_4(L+w+1).
\]
The original section gives maximum at least B. For sufficiently large absolute \(C_3\) this gives width greater than w, lifting through the untouched path and ancestors to a contradiction. Thus **every** complete tile was one of the bounded number of exceptional ones. This proves (5).

## 6. Two-rail crossings with no rate of width loss

Now assume \(w=o(M)\) as \(M\to\infty\). At any one opening take two disjoint simple logical rails. For a proper crossing off the rails write P for its true maximum including bare units and let N' denote the sum of its nonbare slot maxima. Fix \(A\ge1\). A vertex-disjoint family of crossings satisfying \(P\le A N'\) has size \(o(M)\). In particular this applies to crossings of bounded logical length with at least one nonbare slot. No global cap on individual nonbare prices is imposed.

Put \(H=\min(\lfloor\sqrt{M/w}\rfloor,\lfloor\sqrt M\rfloor)\), tending to infinity. By (2), any simple logical path using whole crossings in a class with \(D\le P<2D\) can contain only \(O_A(1+w/D)\) of them. The crossings with \(P>w\) altogether thus number \(O_A(1)\): an increasing or decreasing sublist gives a simple zigzag path with that many members by Erdős–Szekeres. For prices at most H, one simple path can contain \(O(w)\) of them by the single nonbare step. In particular a path using two distinct crossing arms together with rail portions is charged for both.

Use [the two-interval cut at each scale](two_rail_tails.md#2-cut-at-every-scale-before-projecting) on each class. Use just one class through H, at upper price H; then doubling ranges up to w. The cost of this first cutting is \(O_A(1+w/D)\) sites in the doubling classes and \(O(w)\) through H. Beyond the hit tips, at most one crossing remains per pair of rail pieces. Subdivide each rail further at slots exceeding w and at physical price D, or H on the bottom class. By (2) and (5) this leaves \(O_A(M/D)\) bins per doubling class, and \(O(M/H)\) on the bottom class since \(wH\le M\). Take any true physical realization of the rail bins. Each crossing independently offers a unit change by one of its nonbare slots, with the prices bounded by the class upper endpoint. [Adjustable projection](adjustable_projection.md) now gives
\[
                      O_A(M H^{-2/9}\log^{14/3}(2H))
\]
in total over the remaining crossings. The dropped tips cost \(O_A(w+\log(2M))=o(M)\).

## 7. Every terminal path has few dense private returns

Still under \(w=o(M)\), let P now be any simple logical terminal path of an opening. Consider proper P-ears with \(p_i\) the maximum true price on the indicated logical ear and \(N'_i\) its nonbare bill. Suppose \(p_i\le A N'_i\) for fixed A. If all ears have disjoint closed supports, then their number is \(o(M)\).

First all but a bounded number of these ears have \(p_i\le w\). For any fixed \(\delta>0\), at most \(O_A(1)\) pairwise disjoint ears can have \(p_i>\delta w\) since at most \(O_A(1+1/\delta)\) of them occur on any arbitrary simple path, by (2). To see this, disjoint spans can be substituted simultaneously, and across one stabbing point of the spans either monotone suborder weaves into an arbitrary path. Use the greedy interval transversal and Erdős–Szekeres. Next, for each fixed positive fraction \(\tau\), split P into \(O(1/\tau)\) vertex intervals of length at most \(\tau M\). The preceding two-rail result costs \(o(M)\) ears between different intervals. By diagonal choice, outside \(o(M)\) records the remaining ears have **both** span and maximum \(o(M)\).

The local argument also permits repeated ends. Namely take proper ears with distinct designated starts, possibly repeated other tips, private open interiors, a unit step, \(|A_i|\ge c p_i\) at their given logical ends, and span and maxima uniformly \(o(M)\). Here \(A_i\) denotes the offered menu and the price bound must cover the whole menus on all traversed slots. For our original ears the cardinality follows by adding the nonbare slot counts. Pass to vertex bins of length \(B=o(M)\) chosen much larger than the largest span and price. A random shift loses \(o(M)\) starts to straddling spans. In each bin use the whole path with the indicated local returns. Keep the section itself at one fixed choice on its original slots. The [dense weighted rail count](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) with unit weights gives terminal excess cardinality at least a constant times the number of retained starts. Its difference gcd is one if there is a record, by the two alternatives on one of them.

To check the necessary upper price, cut P additionally at all original slots with maximum above w, losing starts only within the maximum span of those boundedly many cuts. Keep such slots as fixed connectors outside the bins. On any one simple bin passage the bare part along P has at most B steps. In the original \(p_i\le A N'_i\) case the total bare part on the used ears is at most A times their nonbare bill. By (2) this bill is \(O_A(w)\) apart from boundedly many slots, each costing \(o(M)\) on such ears. Thus the bin menus have diameter \(o(M)\). For the repeated-tip version take this same \(p_i\le A N'_i\) condition as well, or explicitly require this \(o(M)\) diameter bound on the restricted bin menus. Without it cardinality by itself is insufficient.

With a linear number of starts these independent menus have summed excess cardinality and hence summed diameter \(\Omega(M)\). Their summed diameter is also \(O_A(M)\) by the same bare and nonbare estimates applied to the **single terminal path** using their maxima simultaneously, excluding the fixed connectors. In the general repeated-tip formulation with a separate diameter hypothesis one can instead use the uneven sumset bound directly: the relative endpoint loss is \(O(\max_i \operatorname{diam}(A_{\mathrm{bin},i})/\sum_i(|A_{\mathrm{bin},i}|-1))=o(1)\). Either way [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) contradicts \(w=o(M)\).

Thus the surviving contacts in a width failure, at scale M, cannot include a linear matching of such nonbare-dominated returns. For a linear family meeting the same price-to-nonbare condition with repeated endpoints, choose a maximal set of disjoint endpoint pairs. Their endpoints form an \(o(M)\) cover by the matching assertion. Discard the \(o(M)\) designated starts themselves in this cover. The other ends all lie in this sparse set. On any subfamily with maxima \(o(M)\), only \(o(M)\) have span \(o(M)\) along the given terminal path. This last conclusion can equivalently be used by subsequences to find a fixed macroscopic separation on a positive proportion. It does not exclude concentration at those sparse, far, occupied labels.
