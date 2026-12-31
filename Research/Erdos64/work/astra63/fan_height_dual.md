# A dual order for repeated fan targets

31 December 2026 UTC. The logarithmic width allowance permits distinct initial heights alone, with free repetition on all other arms. This replaces the additional assignment hypothesis of [the no-logarithm version](fan_height_records.md). The crucial order argument only charges lengths of paths in each individual component **with the contacts restored**. Direct proper paths of those lengths are not required.

## 1. Statement and scale

Use [the fan and full physical hypotheses](all_fan_resources.md#1-the-conclusion) with n different components off the three arms and C. Require \(|C|=o(n)\). Assume
\[
  0<\epsilon<1/4,\quad n\to\infty,\quad
  L\le n^{2-\epsilon},\qquad \log(2+B)=n^{o(1)},\qquad
                    w\log(2+nLB)=o(n).
\]
Here w is the physical interval width between the marker ends, L bounds lengths of logical simple paths and B the individual price maxima. Let f be an integer height varying by at most one on every logical edge off e. Assign each component i an ordinary contact \(x_i\) on X, with pairwise distinct heights \(f(x_i)\), each separated from the heights of C and v by at least \(c n\) for fixed \(c>0\). Each component has a contact on Y or Z, on C, or at v. Neither an order nor a distinctness assumption applies to the latter sites. In particular no nontrivial bound on their degrees is assumed.

For every fixed \(\eta>0\), all but at most \(\eta n\) components have greatest proper physical passage price bounded by a fixed constant eventually. There are \(\Omega(n)\) disjoint bounded crossings to one common other arm. We make no claim for a list of contacts with arbitrarily many starts per height.

Apply [the component comparison](fan_contact_diameter.md) first with D there equal to n, to discard \(o(n)\) components with a boundary contact. Fix the set of occupied arms, two or three, on a linear sublist of any contrary list. Use the second assertion of that result at
\[
                    D=\lceil\max(w,n^{1-\epsilon/32})\rceil .
\]
We have \(D\log(2+nLB)=o(n)\). After \(o(n)\) further losses every retained component has contact diameter at most D in its individual \(H_i\), with \(O(n^{1-\epsilon/8})\) contacts by §2 there. Both conclusions can be taken simultaneously.

## 2. The dual intervals

Delete all sites of C except the three starts. Take those starts as sources supplying one unit each, and v as sink demanding three. No entry to sources or exit from the sink is permitted. Use a split arc \(a^-\to a^+\) of capacity one and cost zero at every nonterminal logical vertex a. Each permissible direction of every original edge goes from output to input with cost one and capacity four. Use the original minimum fan as an integral flow. It is minimizing even with these particular starts fixed.

As in [the two-track dual argument](dual_tracks.md#2-prices-on-internal-vertices-only), its residual graph has no negative cycle: a unit augmentation there would give a cheaper integral flow, hence, dropping circulations, a cheaper fan. Let \(\phi\) be shortest distances in the residual graph from an additional origin reaching every node at zero cost. On every occupied open rail site let
\[
                         I_a=[\phi(a^-),\phi(a^+)].
\]
The interval is nonempty by the backward split arc. Successive intervals on a rail are ordered with gap one by the two residual directions on each used edge. Thus in the dual coordinates their separation is **at least** their rail distance, with no upper bound assumed on the individual interval lengths.


For any proper logical passage of length q through a component between ordinary contacts a,b, both directions are available off the split arcs of its ends. Every intermediate site has its forward split arc. Hence
\[
       \phi(b^-)\le\phi(a^+)+q,\qquad
       \phi(a^-)\le\phi(b^+)+q,\qquad
                    \operatorname{dist}(I_a,I_b)\le q.
\]
Set \(s_i=\min(D,p_i)\), with \(p_i\) the actual proper maximum. Every two contacts in i can be joined in \(H_i\) with at most \(s_i\) logical edges. For the \(p_i\) bound use a proper path, which exists by open connectivity. For the D bound the shortest path may have other contact visits. In particular each contact has f-height within \(s_i\) of \(f(x_i)\). The set
\[
           J_i=\bigcup_{\text{contacts }a\text{ of }i}
                        (I_a+[-s_i,s_i])
\]
is an interval: split the short paths at successive contact visits. The intervening proper portions have length at most \(s_i\), so their enlarged endpoint intervals meet. This argument does **not** sum distances across vertex tolls.

In any linear list take disjoint height intervals of radius \(3s_i\) about \(f(x_i)\), greedily in decreasing \(s_i\). The winning \(s_i\)'s sum to \(\Omega(n)\) by distinct integral heights. Between any two winners i,j, contacts on the same rail have height separation greater than \(2(s_i+s_j)\), hence at least this logical rail separation. Their **enlarged dual intervals on that rail** are disjoint. The intervals \(J_i\) consequently have overlap multiplicity at most three, one possible owner per axis at a common point. Color them with at most three colors, greedily by left endpoints, and retain a color carrying at least a third of the summed weight. This gives
\[
                       \sum_i s_i=\Omega(n).                    \tag{1}
\]
In increasing order of \(J_i\), the boxes of the selected components have disjoint closed contact hulls, ordered the same way on **every** occupied arm. This permits the actual installations even though no monotonicity in f was assumed.

## 3. Prices after ordering

Suppose \(p_i\to\infty\) uniformly on a linear list. We spell out the scale adjustment to [the mixed activation argument](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component).

* If the components and their incident slots have bounded maxima on a linear sublist, marked slot loss gives \(p_i=O(1+h_i)=O(n^{1-\epsilon/8})\), where \(h_i\) counts all contacts. Retain one axis with \(\Omega(p_i)\) contacts on a linear sublist. Order the boxes by §2. In (1) the summed prices are \(\Omega(n)\). The disjoint hulls allow trimming the boundedly many slots above w and rail uplifts exceeding \(\delta_n p_i\) for sufficiently slowly decreasing \(\delta_n\), at loss \(o(n)\) in the price sum. Apply [the geodesic tree count](geodesic_tree_rank.md) and [the five-group argument](all_fan_resources.md#5-components-with-many-contacts) using only that axis, with the other axis for the gap pivots. This is the same bounded-slot argument as in §5 of the mixed activation proof.
* Otherwise take the maximum single slot within each component including incident slots tending uniformly to infinity. If \(p_i\ge D\) on a linear sublist, (1) gives \(\Omega(n/D)\) ordered boxes. Put one separate box with its guards aside as an independent diverging run. Every subsequent triple of boxes gives the mixed menu with arbitrary guard translations as in [the comparison and guard construction](three_arm_boxes.md#3-ordered-boxes-and-independent-guards). In some translated D-window there are \(\Omega(D)\) actual signed differences by partitioning the comparison interval. The [high-frequency estimate](high_frequency_reserve.md) gives width at least
\[
                      c'D\sqrt{(n/D)/\log(2+nLB)}
                         =\omega(D)
\]
on a bounded step, contradicting \(w\le D\) when the independent interval is added. Here \(n/D\gg\log(2+nLB)\) with quotient tending to infinity, and the total diameters are \(O(nLB)\).
* At \(p_i<D\) on a linear sublist apply (1), trim boxes containing an exceptional slot or combined hull uplift exceeding \(p_i\), and keep one initial reserve with guards. The remaining summed price is still \(\Omega(n)\). Use one position modulo three for activations with the other boxes for their private guards. The [mode-selection calculation](mode_reserve.md) applies since \(D\log(2+D)=o(n)\). The connector costs are fixed after the modes are selected. As in §4 of the mixed activation proof this gives width \(\Omega(n)\) on a bounded step with the separate run, impossible.

In the two-arm case, the comparison for the unbounded slots uses the two rails of the box plus the third straight throughout. The two options are a same-rail substitution and a cross passage or just one cross passage. The guards switch by one crossing or pass straight, always leaving that same third rail in place. This verifies the same mode choices with two participating arms.

Finally, from a linear list with \(p_i\le K\) taking a common second axis, each target occurs at most \(2K+1\) times since the assigned heights are different and each of them is within K of that target's height. This yields the asserted disjoint bounded crossings.


[Finite controls](check_fan_height_dual.py) and [receipt](check_fan_height_dual.txt) exercise the helper-prefix rule, the overlap and coloring calculation, and the [minimum-link operation](weighted_fan_sources.md#2-a-comparison-allowing-omitted-path-segments). They check 83,590 helper accesses, 28,754 interval rows and 1,000 small bridge selections. They do not certify the asymptotic or physical results.
