# Mixed contact payments when a different component spans all three arms

31 December 2026 UTC. Use [the fan setup](all_fan_resources.md#1-the-conclusion), with its small circuit and all its true slot and asymptotic assumptions. This time the open components have contacts on **all three** open arms, none on C or v. Require one assigned tip per arm per component, with each of the three lists of n assigned tips distinct. Components are different, their additional contacts can repeat arbitrarily, and no hypothesis limits their total contact count. With the same definition of \(p_i\) we still have the tightness conclusion: for each fixed \(\eta>0\), a fixed K eventually bounds \(p_i\) on at least \((1-\eta)n\) components.

Again suppose \(p_i\to\infty\) uniformly on a linear sublist, rename n, and decrease \(\epsilon\) slightly. In the proofs positions on an arm increase from C toward v. We will work with two simultaneous paths proceeding through ordered boxes. At each box one arm is available as a spare. This is why visitors to the third arm require an extra argument.

## 1. Localization on every arm

Use [the fresh-contact cut](all_fan_resources.md#2-localizing-all-the-contacts-without-charging-their-degrees) at \(T=\lceil n^{1-\epsilon/8}\rceil\), taking a maximal matching of proper crossings of logical length greater than T for **each** arm pair. The three losses are still \(O(n^{1-\epsilon/2})\). Use their combined tips as S and discard the matched indices and those with any of their three assigned tips in S. The core, approach and one-joint comparisons apply as written: for a same-axis passage take any fresh tip on another axis, and for a deleted label use the fresh assigned tip on that label's own axis to approach the joint. Thus there are \(O(T)\) contacts per surviving component, and on each arm all contacts are within \(o(n)\) logical steps of the assigned tip. Between any two assigned tips of a component there is a proper crossing of logical length at most T.

In fact after \(o(n)\) further losses the maximum radius \(r_i\) of these three hulls from the assigned tips is at most \(8T\). Otherwise restrict a linear sublist to one common axis X witnessing a larger radius. Such a tip b can only be behind a one-joint side D of §2 in the cited proof: a direct last slot from the fresh core has logical length one, after the approach of length at most \(2T\). Keep D with its joint and b after removing the sibling label with its slot. Every path from the joint to b has logical length at least \(r_i-2T\) by substituting on X. The graph has at most three damaged sites. Its price menu of maximum m has \(\Omega(m)\) entries by [ordinary counting](linear_terminal_unbounded.md). It has an interval of diverging width. In detail, [marked slot loss](marked_slot_loss.md) gives a slot of diverging maximum by the growing logical distance. Adjoining the terminal edge makes a 2-connected logical graph: after one deletion each surviving part still sees one of the two terminals since otherwise that deletion and the sibling label separate it in the original skeleton. Every retained slot is therefore on a proper passage between the two terminals. Use [fixed runs](cheap_consecutive_prices.md) on the large one.

Greedily take disjoint X intervals in decreasing \(r_i\), from the assigned site to b. Each winner accounts for \(O(r_i)\) assigned sites, giving \(\Omega(n)\) summed radii. These D menus lift independently with fixed approaches. Using one for the interval and the others for their dense choices gives \(\sum\min(w,r_i)=O(w)\) as in [the ordered list test](all_fan_resources.md#3-placement-using-both-hulls). This is impossible since \(\max r_i=o(n)\) and \(w=o(n)\). This proves the improved radius bound.


## 2. Comparing two actual choices inside one component

Omit the index i. Choose a longest proper passage P between two fixed contacts x,y on different rails, X and Y after renaming, of physical length \(m\ge p/2\). Such a pair is available by reaching a longest proper passage from any contact on another axis at its first interior hit if necessary. Physical coordinates on P run from x to y. Each **mode** below prescribes a pair of occupied arms at entry, a pair at exit and fixed direction of travel, with one occupied arm traversed straight throughout. The price being varied is on the other passage. Write corners for the first and last contacts of the box on each arm. All rail portions within the box have fixed lifts.

One possibility is that the proper x,y menu has \(\Omega(p)\) distinct entries, giving a single mode from the first X corner to the last Y corner. Keep Z straight. Otherwise we give two modes whose price sets A,B satisfy
\[
  \operatorname{diam}(A),\operatorname{diam}(B)\le 2p+J,\qquad
  |(A-B)\cap[t,t+2p]|\ge c p                                  \tag{1}
\]
for some t, with c absolute. Here J is the summed uplift, actual length minus logical span, within the box's three rail hulls. A larger fixed multiple of p in the diameter bound would also suffice. For the single-mode possibility take \(A=B\). We justify the absolute dichotomy.

Delete every contact other than x,y, but keep all open physical vertices, including open slot vertices. In this graph P is longest for x,y and its ordinary menu is just the proper x,y menu. If its size is k, all but \(O(k)\) internal stations a of P have a path to some contact z other than x,y disjoint from P except at a and with no intermediate contact. Indeed the chord ends cost \(O(k)\) by [the ordinary assignment](linear_terminal_unbounded.md#1-statement). Each remaining station lacking such an exit has its full star and can be assigned to an off-P component. That component has no missing incidence into a deleted contact since it is connected and the station has no exit. Hence it is full in the deletion graph. Different assigned components cost \(O(k)\) by the precise assertion of that same theorem and all assignments cost \(O(k)\) by its tree estimate. Thus if k is below a small enough absolute fraction of p, there are \(\Omega(p)\) different a with the stated exit. No simultaneous privacy between these exits is required.

For each such a choose its z and an exit of price q. The x-to-z and y-to-z prices through a are \(a+q\) and \(m-a+q\), respectively. Each is proper, thus at most p. Take a fixed fraction with common z rail and, when needed, common order relative to x or y. Use the following two options.

* For z on Z, go from x or y to z, using the same Z suffix after z. Traverse the unused third rail straight.
* For z on X after x, use the x-to-z passage as an X substitution, or the y-to-z passage as a Y-to-X switch. In each case append the X suffix after z and hold Z straight. For z before x, use the X prefix to z in both choices and traverse the passages from z to x or y. Again hold Z straight.
* For z on Y interchange X and Y.

Every entrance and exit is extended to the relevant corners. In each mode the only varying tail depends on z and it is the **same physical portion** in both options. Thus the difference after all extensions is \(2a\) plus a fixed constant, with a sign reversal harmless. In each individual mode the nonconstant price consists of a proper passage and at most one variable rail portion of logical length at most p. This proves (1). There is no assumption that the two options for a fixed a can be traversed simultaneously.

## 3. Ordered boxes and independent guards

Use disjoint closed hulls ordered simultaneously on all three rails, taking one or two further boxes between successive active boxes as specified below. At any gap the number of occupied rails is two. A single guard box can change **any** occupied pair to any other pair. Leave the common rail straight and switch the other by a proper crossing between the assigned contacts, extending with real rail portions. For an unchanged pair use straight passages. Each active box gets one preceding and one following guard, so entry and exit of the entire three-box group always use a fixed common pair of rails. The active box itself uses its chosen mode of §2. The guards and fixed rail portions depend on the mode only, not on a price chosen later within that mode.

The two paths entering the list from the starts on C follow occupied rails in the forward direction between boxes, and leave along distinct rails to v. They remain disjoint until v. It does not matter which path occupies a given rail later. Join with the arc of C containing the marker and omit that edge. This gives simultaneous addition of the chosen local prices, including all mode-dependent connector costs. If the mode choices are made before addition, they contribute just one fixed global translation. For independent changes of mode in each group, keep the two guards private to that group. Their prices and the fixed portions between the three boxes merely translate the two sets in (1) separately. In particular the lower bound in some translated interval survives.

A fourth, separately held active box with a slot of diverging maximum supplies a diverging interval with the same guards. That slot occurs on a proper path by the formal-contact argument of [the two-axis proof](all_fan_resources.md#3-placement-using-both-hulls). This path is a single-arm substitution or a cross passage and so can be used with the remaining rail straight. All of these operations are physical lifts on one terminal test.


## 4. Components having arbitrarily large slots

Assume the maximum slot price within each open component and its incidences tends uniformly to infinity on a linear sublist. We describe first a selection for either price range below. Write \(s_i=\min(p_i,8T)\). All contact hulls are within logical radius \(s_i\) of their assigned sites by §1 and the geodesic comparison. The assigned crossings have logical length at most \(s_i\). Take intervals of radius \(2s_i\) on all three axes and greedily select in decreasing \(s_i\) with all closed intervals disjoint on each axis. Since assigned tips are distinct, each selected box discards \(O(s_i)\) centers. Thus \(\sum s_i=\Omega(n)\) on the selected list. The orders agree by the fan inversion comparison between any two axes.

Set \(H=\lceil n^{1-\epsilon/32}\rceil\). If \(p_i\ge H\) on a linear sublist, select there. At least \(\Omega(n/T)\) boxes are selected. Reserve three initial boxes for the independent interval and group the remaining list into triples for the two guards and one active box. Use **both modes** as options in each entire triple. By (1), after arbitrary connector translations, at least \(\Omega(H)\) differences of that menu lie in a translated H-window, by partitioning the longer window. The total diameter of all these menus is at most \(O(nLB)\) since each group uses actual logical path portions. Apply [the high-frequency estimate](high_frequency_reserve.md#1-statement) with signed order one and \(\Omega(n^{\epsilon/8})\) terms. It supplies a progression of bounded positive step and width at least
\[
               c'H\sqrt{n^{\epsilon/8}/\log(2+nLB)}
                                \ =\ \omega(n).
\]
The independent interval fills the step, impossible.

In the remaining case select a linear sublist with \(p_i<H\). We need \(\sum p_i=\Omega(n)\), which holds by the selection. On each axis only \(O(1)\) slots exceed w and the smaller nonbare maxima sum to \(O(w)\) by [the independent list bound](width_rank_budget.md#1-bounded-rank-along-a-descent). Take w at least one. Omit the bounded number of selected boxes whose hulls contain an exceptional slot, and then boxes with \(J>p_i\) in the notation of (1). This loses \(O(H+w)=o(n)\) in total p. Use three initial boxes for the reserve. Among the remaining list take one residue class of indices modulo three for active boxes retaining \(\Omega(n)\) total p, omitting a first or last active box if needed to leave a guard on each side.

Use (1) on the active boxes **without their guards**. Their two mode widths have maximum \(u_i=O(p_i)\). Also \(u_i\gtrsim p_i\) since a difference set of cardinality \(\Omega(p_i)\) fits in diameter \(2u_i\). Therefore [the incompatible-mode estimate](mode_reserve.md#1-statement) applies with two modes and signed order one:
\[
                    \sum u_i=\Omega(n),\qquad
           (\max u_i)\log(2+\max u_i)=O(H\log n)=o(n).
\]
It chooses a fixed mode per box and supplies a progression of width \(\Omega(n)\) and bounded positive step. Attach the guards of those fixed modes. The independent interval again contradicts w.

## 5. Bounded slots

It remains to exclude a linear sublist with all slots on the components and their incidences uniformly bounded. Here [marked slot loss](marked_slot_loss.md) with the contacts marked gives logical order \(O(1+h_i)\) for each resource. Thus \(p_i=O(h_i)\). Also \(h_i=O(p_i)\) by the three geodesic span bounds, and \(p_i=O(T)\) by (1) of the two-rail proof with three rails as in §1 here. Fix an axis X receiving \(\Omega(p_i)\) different contacts on a linear sublist.

Use the same selection as §4 with radii \(2s_i\), obtaining \(\sum p_i=\Omega(n)\). Discard boxes containing an exceptional rail slot and those whose rail uplift exceeds \(\delta_n p_i\) for \(\delta_n\to0\) sufficiently slowly, losing \(o(n)\) total p as in [the disjoint placement](all_fan_resources.md#4-discarding-high-prices-and-spacing-the-boxes). Use just X and a lifted tree in the component with X contacts appended as leaves. Each such union has path lengths \(O(p_i)\): there are \(O(p_i)\) logical sites, uniformly bounded prices off X, and total price \(O(p_i)\) on the X hull.

Now [the geodesic tree estimate](geodesic_tree_rank.md#2-signed-rank-on-a-geodesic) and [the five-group end of the two-rail argument](all_fan_resources.md#5-components-with-many-contacts) apply exactly with these X-only choices. In particular, each group uses its own open components, no Y or Z sites, and the spare boxes in each gap have actual X-to-Y crossings. The signed ranks yield \(\Omega(n)\) width at bounded step in every group, and [the single-arm reserve](fan_reserve.md) supplies an independent interval on one of them. This final contradiction proves the assertion.

This proof needs three distinct lists of assigned contacts. In particular, repeated use of the same third-arm site at many boxes cannot be justified by simply taking an ordering with ties. Edges to the circuit or v were also excluded at the outset.


[Finite controls](check_three_arm_boxes.py) and [receipt](check_three_arm_boxes.txt) check 26,910 arm-and-guard layouts with their signed cancellation, 105,271 small cyclic growth cases for the mode argument and 50 sampled residue reserves. They are checks of finite calculations, not a proof of the physical delivery or of the asymptotic bounds.
