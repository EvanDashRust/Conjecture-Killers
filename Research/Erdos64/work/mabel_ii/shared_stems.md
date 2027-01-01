# A chord or rung with a shared last segment

1 January 2027 UTC. This is the additional physical test needed when many routes stop at a label outside a reference cycle. Replacing each route by an independent passage all the way to the label's mate on the cycle would duplicate a stem. The duplicate is never used in the proof.

## 1. Layout

Take the setting of [two rails](two_rails.md) or [one rail](shortcuts.md). There are distinct starts x on the first rail and different labels y **off** the rails. From each start there is one private arm to its label, with true price menu \(A_i\), maximum \(p_i\to\infty\), a unit difference, and
\[
        |I\cap A_i|\ge |I|/2-o(p_i)
                   \quad\text{on every } I\subseteq[1,p_i].              \tag{1}
\]
Several arms may end at the same label. From each label there is one fixed private stem to its anchor \(z_y\) on the receiving rail, which is the starting rail in the one-rail case. Anchors are distinct, and in the one-rail case separate from all starts. Its length \(u_y=o(p_i)\) uniformly among arms going to y. All open parts avoid the rails, the labels and each other, apart from the allowed alternatives on a single arm. The physical union is dyadic-free. One may also take all stems trivial, meaning the original ordinary rungs or chords.

The conclusions remain valid in this layout.

* For two disjoint rails of length at most L and \(p_i\le C L\), there are \(o(L)\) starts.
* For one rail of length L and \(p_i\le C|x_i-z_{y_i}|\), there are \(o(L)\) starts.
* For one simple cycle of length L and \(p_i\le CL\), there are \(o(L)\) starts. In all cases C is fixed.

In particular no prior test on the number of labels in any band is imposed. We give the modifications to the earlier proofs. Throughout use \(A_i\) on a turn directly between arms of one label. The translated sets \(A'_i=A_i+u_{y_i}\) are available on a passage **through** the stem. They satisfy (1) with upper endpoint \(b_i=p_i+u_{y_i}\), as the loss from translation is \(o(p_i)\).

## 2. Ordered arms

Suppose the anchors on the second rail are monotone in start order. Orient the rails so both orders increase weakly. Put \(v_i=x_i+z_{y_i}\) in their cumulative coordinates. At different labels the two translated menus plus \(v_j-v_i\) give simple cycles for \(i<j\). At one label the **original** menus plus \(v_j-v_i=x_j-x_i\) do so. The equal-label groups are consecutive.

There are only \(o(L)\) starts. To see this, first discard those with \(b_i\le D\) times the v-span of their own group, for any fixed D. On each such group use [simultaneous scales](many_scales.md#1-statement) for the unshifted arms, which meet just at that label. Pay \(o(\text{span})\) uniformly since any participating span diverges. The group spans have disjoint interiors and sum to at most \(2L\). Take D tending to infinity slowly. On any remaining positive-density list every group has span \(o(b_i)\) uniformly at its retained members, using even the original group span.

Run [the simultaneous-radius proof](many_scales.md) on the v positions and the translated menus. There are just two changes.

1. For the local count in a dyadic band \([Q,2Q)\), work in subintervals of \(Q/32\) positions. The first and last label groups cost \(o(Q)\) by the unshifted one-scale estimate. Use the very first and last entries as guards. On every intervening group the disjointness against these guards is available with the translated prices. This is all the binary-color proof needs, including when its three interior centers belong to one group. If there is just one group the first estimate suffices.
2. At the maximal-density interval retain translated maxima at most \(H=o(N')\) as in [§3 there](many_scales.md#3-obtain-saturation-by-choosing-the-interval-before-the-signs). Use a power \(4H<S\le8H+8\) and its double in the comparison of the right and left unions. An equality would require v separation at least \(S-2H>2H\), impossible within one retained group. Thus both disjointness tests apply. All covering, square-sum and final reflection arguments use just these facts and (1).

This proves the ordered case, accounting for the common last segment without using a translated pair at the same label.

## 3. Two rails in arbitrary order

Apply the [local closure argument](two_rails.md#2-a-return-that-leaves-the-other-tips-free) between two guards f,g. When the labels coincide, close immediately through their common label, omitting its stem. Otherwise use the two stems and the joining Y interval. At either kind of closure all labels with anchors strictly outside the closed Y range remain completely free. Write D for the bound on both coordinate ranges and the maxima in this test. Use (1) and the small stem costs throughout.

On the intermediate list with anchors on one exterior side, every simple route between the X ends in the free system has summed arm maxima \(O(D)\). Otherwise the fixed closure, all rail portions and even the used stems cost \(O(D)+o(\sum p_i)\), since each stem on such a route has an incident used arm. The independent arm menus have summed minima \(o(\sum p_i)\), unit differences, linear excess cardinality and largest maximum at most D. [Uneven interpolation](../astra63/uneven_sumsets.md) forces a power of two on the actual closed route. In particular the bound holds for the system with just the bare labels and no stems.

For the band count used in that local argument, take one representative per **distinct label**. The resulting full routes to the distinct Y anchors have disjoint stems. The two-interval transversal, detours on X and projection apply exactly as in [two rails §2](two_rails.md#2-a-return-that-leaves-the-other-tips-free), with arm maxima in \([s,2s)\) and additional fixed costs \(o(s)\). Thus there are \(O(1+D/s)\) labels per band. Apply [the several-label test](several_hubs.md#1-statement) to arms to the actual off-rail labels, with no stems, using this count and the preceding bound on routes. This gives \(o(D)\) intermediate starts on either exterior side. In the trivial-stem case this is the original test at the rail contacts.

The remaining inversion-block proof of [two rails §§3–4](two_rails.md#3-paying-every-inversion-block-on-a-single-simple-cycle) uses this local assertion and the ordered case just proved. We check the charging cycle. Each block uses two strictly inverted anchors. Equality on Y can occur between successive blocks or at a guard. At equality the two consecutive arms meet at the shared label with **no visit to the anchor or its stem**. There is no third occurrence since the two anchors within every block are different and the block ranges are ordered. A nontrivial joining interval uses each of its stems once. Thus there is still one simple cycle with all selected arm choices. The extra fixed costs sum to \(o(\sum p_i)\), so the bound \(O(L)\) on the sum of selected maxima follows by the same interpolation. The local estimates with a neighboring guard then sum to \(o(L)\) inversion partners. This proves the first assertion.

## 4. Chords on one rail

Write \(d_i=|x_i-z_{y_i}|\). In any w consecutive sites there are \(o(w)\) starts with \(w\le d_i<2w\), by subdivision and §3. Under \(p_i\le C d_i\) each span tends uniformly to infinity.

First consider \(a d_i\le p_i\le C d_i\) for fixed \(a>0\). The [geometric sum over comparable distances](chords.md#3-summing-all-distances-without-losing-a-logarithm) uses only this local count and a disjoint-interval replacement inside a parent chord. The replacements can touch neither endpoint of the parent after omitting the two possible boundary intervals. A closed interval always includes the anchor of its label. Thus the retained labels are different from one another and from the parent. The exact same replacements and the parent closure work with \(A'_i\). The price ratios change by \(1+o(1)\). This pays \(o(L)\) starts.

It remains to consider \(p_i=o(d_i)\) uniformly after thinning. Use the [short-chord proof](shortcuts.md#2-a-local-count-and-a-consecutive-interval). For a parent of span w the early segment of length at most \(10^{-4}w\) contains \(\Omega(w)\) strictly interior chords of lengths and maxima \(o(w)\) by regularity and the local count. None can have the parent's label, since its anchor would be an endpoint of the parent. Close the segment by the rest of the parent rail and its own arm and stem. The same argument as in §3 bounds every simple end-to-end route's used arm maxima by \(O(w)\). A route with sum at least \(w/100\) supplies the required early consecutive interval by uneven interpolation, because even all its stems together cost \(o(w)\).

If no such route exists, every route costs below \(w/32\) eventually. Divide into intervals of h sites with \(h=o(w)\) but h much larger than every retained span and maximum. Omit the \(o(w)\) starts whose anchors are in different intervals. Labels of retained chords in different intervals are now disjoint, since their anchors belong to the intervals. The local price set on an occupied interval has a unit change by one arm through its own stem. Its cardinality minus one is at least a fixed multiple of the number t of retained starts there.

* If a fixed small fraction of t labels occur, take one chord per label with the translated prices. Use [the arbitrary-path count](../astra63/dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) at weight one.
* Otherwise use the [conflict selection](reserve.md#2-a-long-route-or-four-separate-groups) on the original arms. A positive fraction admit prices with both signed maps injective within each label, since the expected conflict count for uniform independent prices is \(O(t)\). By [the signed star count](../astra63/signed_star_count.md#1-statement), if the fraction of labels is sufficiently small there are \(\Omega(t)\) excess choices between the interval ends, using only these arms and the rail. This second case is needed just for nontrivial stems. For trivial stems use the original chord estimate with repeated destinations.

The independent sets now add as in [shortcuts §2](shortcuts.md#2-a-local-count-and-a-consecutive-interval), omitting the intervals with maximum above \(\sqrt{hw}\) and fixing those at their rail lengths. This gives the early consecutive interval. In the subsequent price sweep all installed chords have disjoint closed spans, away from the parent ends and the early section. Their labels have anchors outside the early section. Thus all replacements are simultaneous with the early interval, once again using each label at most once. The contraction and geometric sum are unchanged. This proves the one-rail claim.

Finally open a cycle at an edge for its linear order. The one-rail claim pays all starts having \(p_i\le C' d_i\) for any fixed \(C'\). On any remaining linear list take \(d_i=o(p_i)\) uniformly, and select disjoint closed spans greedily in decreasing \(p_i\). One choice of price p blocks \(o(p)\) starts. Hence on a positive-density list the selected maxima sum to more than any fixed multiple of L. Install them simultaneously on the cycle. This retains the opening edge and cannot duplicate a label. Since each maximum is \(O(L)\), the same interpolation gives a power of two. This proves the cycle claim.
