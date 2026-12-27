# Adjustable access to a failing fold with fixed true slots

This is a version of [arbitrary gate](arbitrary_gate.md) for the actual longest path of the fixed-slot skeleton argument. It uses [true slot partner](true_slot_partner.md), including [paired gap rate](paired_gap_rate.md), and the cited fixed-end, projection, arithmetic and moving-crossing inputs. All comparisons are under the growing regime of [nested success](nested_success.md). No folded-interval hypothesis or absence of smaller route violations is used. This is a written implication with those earlier dependencies, not a proof at one arbitrary fixed graph order.

## Result

Use the same X, full true slots, P, A, m and C as in [true slot partner](true_slot_partner.md). Use distinct sources \(a\in A-C\), private approaches off P to logical joints x, and sides V at x as in [weighted failed descent](weighted_failed_descent.md). V is connected outside \(A\cup C\), with all its original logical stars counted and only possible exits x and C. The approaches avoid C and meet their own \(V\cup\{x\}\) only at x. They meet P only at a. Supports including their choices, joints and sides are disjoint off C. A trivial approach permits \(a=x\). Failure of an actual fold means a duplicate or a dyadic in the physical graph on identifying the indicated C ends.

Each of the following types occurs on \(o(m)\) different records.

1. The approach to x offers a translate of a price menu of fixed bounded diameter, difference gcd one or two, and the side fails. There is **no price bound** on the approach.
2. There is a block of the logical rooted block tree of \(V+x\), bridges included, whose side fails and whose entry-to-every-other-block-site passages offer such a menu. A side keeps the entry and all the open descendant sites and their C links, excluding C contacts at the entry itself.

In particular a nonbare slot on an approach, or within any failing block, suffices. This removes the smaller-violation alternative from the **failure assertions** of [weighted failed descent](weighted_failed_descent.md). An isolated nonbare slot ending directly at C is not necessarily an adjustable access to both tested exits. Nor does this result exclude a large successful side when no failure is present.


The proof is local. Choose a deepest failing block B below or equal to the first tested failure. Write u for its entrance. Each child side directly below B folds successfully. The failed opening of B is a price \(P_0\), a power of two including two, between distinct actual labels. A duplicate supplies two. A simple dyadic avoiding the folded vertex was already impossible; at an opening the two actual labels cannot agree. Its endpoints are reached from sites \(v_y,v_z\) of \(B-u\) by a direct final logical slot or through a successful child. They cannot both be supplied by one child, since a path leaving that child and returning repeats its joint, and an opening contained in that child contradicts its success. The base sites may agree. There is at most one B passage between the bases and no excursion into another descending branch.

For each chosen exit use all passages in B to its base, its entire specified final branch to that actual label, and the common earlier approach family to u. The latter can include all earlier block turns independently. For the proof it suffices that **both** source-to-exit families contain the indicated translated menus. The two menus may use different choices. This condition holds in either case of the statement by block composition. In a nonbridge block a chosen nonbare slot can be used between the entry and any other site: use disjoint links to the two ends of that logical edge, allowing a trivial link at coincidence, and then the edge. The varying price on that complete slot gives a unit change by the ordinary-pole formula and [spare unit](spare_unit.md). At a logical bridge the price change on that slot already suffices.

At each \(P_0\) the openings project to a simple dyadic-free graph on C. Its edges are private off C and any equal pair or projected dyadic would give a physical dyadic. Thus it is 2-degenerate by the comparisons. Retain a fixed positive fraction with distinct oriented tails at each price. Write y for the tail and z for the other end. The price-two case and any other fixed finite collection cost \(O(|C|)\) times a fixed constant. On a contrary positive family arrange \(P_0\to\infty\) uniformly by thinning. All arguments below can be taken on a positive subfamily, using subsequences for the bounded or diverging alternatives.


## Main costs and high direct slots

For nonbridge B let c be the physical circumference of its 2-connected expansion. For an entrance-to-base passage the maximum \(b_i\) lies between \(c/2\) and \(O(c^2)\). For a bridge absorb its actual maximum into the common prefix maximum F, putting \(c=1\) and \(b_i=0\) thereafter. In either case use F for the common prefix maximum, allowing zero. Let \(q_i\) denote the actual maximum from the nonentrance base to the chosen label i in its final branch. This is a whole-slot maximum if the branch is direct. For the two source arms use
\[
             p=F+b_y+q_y,\qquad p_z=F+b_z+q_z.
\]
In particular \(c\le 2p\) and \(P_0=O(c^2+q_y+q_z)\). The last bound uses the actual physical vine estimate inside B. The arm of price p dominates its fixed-diameter menu, but the menu need not be near a minimum.

Here are two controls used below.

* Any chosen arm with a diverging maximum and the bounded translated menu ends on P outside \(o(m)\) records. This is the fixed-end off-path estimate in [on path labels](on_path_labels.md), with [variable projection](variable_projection.md). It applies also to either exit of a successful child when that exit's maximum diverges, by the unit change of [true slot partner](true_slot_partner.md). The estimate retains the \(O(|C|)\) term once, not at every scale.
* For actual logical paths between distinct P sites, private off P with no P edge, use
\[
              \sum_R\bigg(\sum_{e\in R}p_e/L_0-|E(R)|\bigg)_+
                  \le |E(P_{\rm logical})|\le m                \tag{1}
\]
from [nested success](nested_success.md). Ends may repeat. For a direct exit i on P take a route through the common prefix and a short B arc to that base, of at most \(F+c+1\) logical steps including the direct exit. All approaches are between logical sites and project simply; fixed physical options bound their own logical step counts. No other P edge occurs, since the base is off P. Thus a direct exit with \(q_z/(1+p)\to\infty\) costs \(o(m)\). If y is direct and \(p\to\infty\), discard also the records with \(q_y>L_0(F+c+1)+p/2\), using (1). On the remaining records \(p=O(F+c^2+1)\) and \(p_z\gtrsim\sqrt p\). The latter statements also hold if \(q_y\) is bounded. This handles large direct terminal slots, which have no second actual label of their own.


## The oriented three-tip ranges

First take \(p\to\infty\), so y can be required on P. Suppose \(q_z\le p^{7/4}\). Then \(P_0=O(p^2)\). We produce a third tip different from a,y and on P with distance from a at least a constant times \(\sqrt p\). The other two passages are alternatives of total price at least p, with neither exceeding \(O(p^{7/4})\).

* When \(q_y\to\infty\) in a successful child, take its **other** label. Its source arm maximum is \(\gtrsim\sqrt p\) by the common prefix, the available maximum B passage and the two exit bounds of [true slot partner](true_slot_partner.md). Require the label on P by the unit test. Take the other exit slot and a central arc toward the main passage, stopping at first hit. This costs \(O(q_y+1)\), including the possible single-site case. Continuing separately along the two halves of the main passage gives the required prices.
* Otherwise use z. By (1) and the preceding estimates \(p_z\gtrsim\sqrt p\). The off-path test uses **its** given menu. From z traverse its last branch to \(v_z\), then follow a B arc toward \(v_y\) avoiding u, of cost at most c, stopping at first hit of the main passage. For a bridge or coincident bases the arc is trivial. The two final branches are private except at a possible common base. Thus the hit is strictly inside the main passage, even if \(u=a\). This costs at most \(q_z+c\) and gives the two other prices by following the halves separately.

The remaining moderate range is
\[
                  p^{7/4}<q_z\le p^{2+\gamma}.
\]
The direct case was excluded by (1). The successful z child has both exits on P by its two diverging maxima and their unit changes. Use the common prefix and a short B arc to \(v_z\) of total cost at most \(3p\). Apply [true slot partner](true_slot_partner.md) to the **specified** z exit of that child. Its full arm scale is comparable to \(q_z\), and the access is \(O(q_z^{4/7})\). The partner proof therefore permits fixed damage exponent, say \(1/20\). It gives a passage from \(v_z\) to z costing \(O(q_z^{1-\xi})\) with a fixed \(\xi>0\), except for the summable partner loss. Take \(0<\gamma<\min(\xi/4,1/100)\), chosen before distinguishing this range from the next. Use this cheap passage for the first hit from z, never for the lower bound on its span. The two other prices are \(O(p^{2-\gamma})\), since \((2+\gamma)(1-\xi)<2-\gamma\). Also \(P_0=O(p^{2+\gamma})\).


In all these cases apply the oriented three-tip count of [source reserves](source_reserves.md), with the exponent adjustment in [bounded difference gate](bounded_difference_gate.md) and the fixed-end check in [two path targets](two_path_targets.md). Here the main scale is dyadic p up to a factor two. The third tip is on P by the stated discards, its span from a is \(\gtrsim P_0^{1/4}\) and also \(\gtrsim\sqrt p\). Keep one common label coloring to separate the main tails from the third labels. For each main scale the oriented tails have logarithmic multiplicity since at most \(O(\log(2p))\) opening powers occur. Split into that many matchings on the tail side. The outer-bin estimate with logarithmic exponent at least five and the light-pair and source-bin fine counts are summable even with this factor. For a third tip in the main target bin use the individual-site overlay once, using the globally private a ends, as in [successful block](successful_block.md). The sum condition is exactly the first-hit inequality. Each invocation of the larger-bin proof uses \(D^{2-\gamma}\) in the endpoint costs and the enlarged bins of [bounded difference gate](bounded_difference_gate.md), so the initial costs are still below the required \(D^2\) divided by any fixed power of its logarithm. All these cases are negligible.

## A large successful z child

It remains that \(q_z>p^{2+\gamma}\) with p diverging, or that p is bounded. In the bounded case \(q_z\to\infty\) by the opening bound. In either case the last z branch is a successful child up to negligible losses by (1) and the off-path test. Call its other label \(z'\). Both labels are on P, and the smaller maximum through the child is \(\gtrsim\sqrt{q_z}\), thus uniformly much larger than p. Fix the access from a to \(v_z\) of cost at most \(3p\) as above. This includes no part of the child.

If \(z'=y\), the first target count of [true slot partner](true_slot_partner.md) at that specified long exit makes these records negligible. Indeed for the dyadic scale \(D'\) of this access and exit, \(q_z=O((D')^2)\), so \(P_0=O((D')^2)\). The y multiplicity at this scale is logarithmic by orientation. Its access is polynomially shorter than \(D'\), since \(D'\gtrsim\sqrt{q_z}\) and \(q_z>p^{2+\gamma}\) or p is bounded.


Now y differs from both child labels. Retain a positive fraction with the y labels separated from both child labels by one common coloring over all scales. For y on P use \(w=y\) and keep the short family E from a to y of maximum p. The only still possible y off P occurs at bounded p. In that class choose one reference record for each such hub globally, discard these at cost \(O(|C|)\), and extend the other short arms to the reference source w by the reverse fixed reference passage. This is a constant translation bounded by the fixed price cap in this class, preserving the menu. The w sites are distinct for different hubs and cannot equal any remaining source or child label. Within a matching of w tips, reference supports are private, since at most one extension uses each reference and its hub. The estimates below on p use the translated maximum in this bounded case whenever needed. No bounded-access lemma about bare decorations is required.

Take D the dyadic floor of the larger source-to-child-label maximum including the chosen fixed access. Write \(z_*\) for that target and \(L=\log_2(2D)\). Then
\[
        P_0=O(D),\qquad p\le D^{1/2-\eta}
\]
for some fixed \(\eta>0\) after a decrease of exponent, and \(w\) has multiplicity \(O(L)\) per D. Use the bins of [true slot partner](true_slot_partner.md). All but \(o(m)\) records have w outside the long target bin. Indeed within an ordered bin pair the long targets are weakly decreasing in source order by the two-ear reversal on the fixed-end path. For an interior rank in a constant target run, compare a short arm to w with a long arm on either side at that same target. The tips in either test are distinct. If w were in the target bin the long price alone would beat both small gaps, forcing w on opposite sides of that one target. The number of ends of such runs is negligible by the second target count. In a reference class one comparison uses just one short extension at a time, and the reference record is never a retained long arm.

## Two-scale end adjustments

The remaining use of a long spectrum is that on the **individual actual arm** to \(z_*\). Apply [true slot partner](true_slot_partner.md) before any matching at w. It gives ordinary gaps including the first of \(O(D^{1-\xi'})\) for fixed \(\xi'>0\), with only the partner loss. All options in E start at the same source as the long arm. They may meet their **own** long arm. Intersections with other long supports off P are forbidden and have not been introduced.


Split into \(O(L)\) matchings at each D by w occurrences. Apply the first two arithmetic cases of [two exits full](two_exits_full.md) with logarithmic exponent five in each matching. Here are the dependencies relevant to the change of ambient graph.

* If \(L>\log_2^3(2p)\), use the very different scales test there, including bounded p. The large ordinary gaps just obtained are \(o(D/\Lambda^j)\) for every fixed j at \(\Lambda=2^{L^{2/5}}\). The near-ear savings have a positive element and gcd one or two from the short menu, and a common lower price can be taken at cost at most \(\Lambda\). Remote paired shifts use private tiny bins and the variable-menu projection. The resulting actual connector has the straight parity.
* Otherwise p exceeds every fixed power of L. Use the large shortfall or remote tip test there with \(p\le D^{1/2-\eta}\). The gap requirement is only \(o(D/L^j)\) for each fixed j. The independent packet and paired-detour losses using \(O(p^2)\) are negligible on that scale. No signed lower bound for E is being inferred from the available translated menu.
* Both proofs use only the physical cycle and order tests of [physical intervals](physical_intervals.md) after the partner and bin count. The bin width \(D/J\) here is at most \(D/128\), with fixed J. Finer subdivision and packing counts change only by constants. Use actual rail vertices, including physical sites internal to P slots if needed for these order tests. Distinct source and target bins are disjoint actual path segments. The minimum-plus-coordinates parity filter and the two-spectrum lemma use ordinary gaps only. The order tests preserve the original two ends. The only base path is P, and \(D<m\). In the near test the end arms' own short ears are omitted. For remote paired detours the representatives' own adjustment pairs are omitted. Thus intersections within one record do not invalidate disjointness.

The resulting \(O(m/L^4)\) losses sum to \(o(m)\) over the diverging dyadic tail. The sole remaining case has y on P, \(w=y\), p diverging, and
\[
  0\le \operatorname{dist}_P(a,y)-\min E
       <p/\log_2^{1000}(2p),\qquad L\le\log_2^3(2p).
\]


## Nearly neutral short arms

Regroup at the dyadic floor R of p and let \(L_R=\log_2(2R)\). At this scale there are \(O(L_R^3)\) possible opening powers. If \(m/L_R^3\) records remained at R, keep a matching of the y occurrences with at least \(m/L_R^7\) records for large R. Every offered short price differs from its span by at most \(O(R/L_R^{1000})\) and the span lies in \([R,3R]\) by fixed-end longestness. The short arms are now private rungs.

For each rank the actual module is its successful z child. From **either** a or y one can reach the entry \(v_z\) at cost at most \(3p\). From y reverse the final y branch, then take a B arc to \(v_z\) avoiding the entrance; for common bases take no arc. The access from a was fixed above. Each misses the open module and P except its own initial point. A route to either of its two labels through this module can cost much more than p since both exit maxima exceed p by an unbounded factor. Thus both true labels lie outside the two \(R/128\) tip bins, by longestness from either tip.

Here is the count from the neutral weave in [arbitrary gate](arbitrary_gate.md), recording where the folded module enters. Light bin pairs of bounded multiplicity cost \(O(mR^{-2/9}L_R^{14/3})\) by variable projection. The heavy pairs are opposite-ordered, and the span upper bound \(3R\) gives \(O(m/R)\) pairs. Drop pairs with fewer than \(R/L_R^{10}\) entries. Greedy matching at the bins retains at least \(m/L_R^{19}\) ranks for large R, since the remaining degrees are \(O(L_R^{10})\) and tips are private. Keep spare ranks at both extremes of each ladder. Use the six-terminal forest of [r1](r1.md) with the fixed-end qualifications in [two path targets](two_path_targets.md), on a maximal matching between remaining ranks and their two actual labels. The selected labels are distinct, and every rank has the two long alternatives to its assigned label. This bounds the matching by \(O(m/R)\). Drop those matched ranks. Both labels at each remaining rank belong to the matched set Z by maximality.


Here the forest test is the **filtered** count. On the proposed matching first color bins to separate target bins from all rail bins in the surviving test and choose one common orientation with each target after at least one of its ladder rails, losing only fixed factors as in [r1 switch review](r1_switch_review.md). The spares at both extremes remain available. Thus the estimate is on the size of the original matching; its unfiltered graph need not itself be a forest.

Split ladders at intervening sites of Z on either rail. The total additional list count is \(O(m/R)\), since the retained rail bins are disjoint. Form groups of \(\lfloor R/L_R^{30}\rfloor\) successive ranks in each resulting list. There are \(\gtrsim m L_R^{11}/R\) complete groups. No label of Z lies in a used rail segment. In each group use [neutral weave](neutral_weave.md) at scale R. The cost data are actual.

* At a rank restore the successful child fold as a two-pole. If its entry is a physical leaf prune only the first **physical edge**, adding that unit to the access. The new entry and the folded label are bivalent by the one-defect comparison, and every other site has full degree. The trimmed physical unit, if present, is paid exactly once in the access. No further part of any lead or exit slot is dropped. The labels used on unfolding are precisely the two actual ones. The access cost is at most \(3p+1\le7R\), which affects no estimate in the weave since \(7R=o(R^2/L_R^{45})\). The access can be taken from either tip, as required when the order on P is reversed.
* Each folded maximum is at most \(2D\) and its logarithm is \(O(L_R^3)\). The comparison uses copies of one fixed finite ordinary pole, available from a surviving record under the growing-order convention. The closing prices supplied at its two end ranks come from their own real folded poles. They open to actual labels by the last edge. Each end uses either the access and module or its short rung, never both. Other ranks are private off Z.

The weave yields one actual opening of dyadic price per group. Coincident labels would give a forbidden physical dyadic. These openings are disjoint outside Z, including on the rail segments. Their price logarithms are \(O(L_R^3)\), so the opening projection bounds their number by \(O(|Z| L_R^3)=O(m L_R^3/R)\), a contradiction. The bound \(m/L_R^3\) at main scale R is summable on the diverging tail. This completes the argument.



## Verification boundary

Run `python -B check_true_slot_gate.py` with assertions. The receipt is check_true_slot_gate.txt. The checks cover all open logical sides through five sites satisfying the local three-neighbor test with the given entrance and exit counts, the cycle shapes in 32 two-arm partner topologies, 100 strict exponent choices and 127 wheel controls for incidence loss. They do not test dyadic avoidance of arbitrary weighted sides, the earlier asymptotic counts or the gate theorem itself.
