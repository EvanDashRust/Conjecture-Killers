# Many distinct partners on cheap real cycles through each prescribed edge

1 January 2027 UTC. A further change to [marked access](marked_access.md). The edges to be passed over in searching for a **new** partner stay in the real graph and retain their true costs. The result applies even when every designated edge is incident to the same vertex. Costs below always mean genuine physical minima on the selected logical routes.

## 1. A uniform bound with exceptions

Take the ordinary setting of [marked access §1](marked_access.md#1-statement) with a connected logical subgraph, k damaged sites for fixed k, and fixed parameters for the nongreen slots. We use the following choices of scale P.

* P can be the maximum through price of the starting raw, with no qualification.
* P can be M, the maximum logical circumference of the original derivation, when working at a [qualified opening](../astra63/clipped_routes.md#1-scope). In this case re-root the analytic estimates at the raw of this opening. The qualification constant is fixed.

Permit up to b exceptional slots, of arbitrary genuine menu, in addition to the fixed and green ones. They may occur freely but do not count as green. If a green route exists, and D,H are the minimum costs unrestricted and through green respectively, put
\[
    U=\max\{2,P/(b+1)\},\qquad
            \boxed{H-D\le C P\,2^{-c\sqrt{\log_2 U}}.}          \tag{1}
\]
Here c is absolute, and C may depend on the fixed parameters, k and qualification. In particular \(b=o(P)\) forces \(H-D=o(P)\), with no logarithmic factor on b. This is an existence result about one route. The b slots can all have huge prices, provided they are actual ordinary slots.

For either choice of scale we have:

* All simple logical paths in the opening cost \(O(P)\) at minima. Their maximum bills are \(O(P)\) after removing a bounded number of slots, and every individual maximum is \(O(P\log^C(2P))\).
* The log of logical order is \(O(\sqrt{P\log(2P)})\).
* Star splitting, the signed estimate at a fixed number of damaged sites, the individual slot minimum and the true minimum bypass of any one slot have error or cost \(O(P2^{-c_0\sqrt{\log_2(2+P)}})\).

For the first scale use the [path bill](priced_access.md#2-one-test-and-its-green-ears), [logical order](side_detour.md) and [star splitting](split_mesh.md). For the second use [clipping](../astra63/clipped_routes.md), [minimum pricing](../astra63/cardinality_prices.md) and the [upper price bound](upper_forks.md). Indeed each individual slot lies on a circuit and its minimum costs at most K, where K is \(O(M)\). The raw maximum at this opening is \(O(M\log^C(2M))\) by clipping a terminal route. In the last bullet apply [the true-price estimates](../astra63/signed_global_tradeoff.md#1-result) and star splitting at that maximum. Logarithmic factors are absorbed by decreasing the absolute exponent. Logical order also follows directly from [the two-side bound](side_detour.md).

## 2. Avoid a loss for each exceptional slot

We give the details for \(U\to\infty\), since the minimum path bound suffices for bounded U. Put \(T=P2^{-c_1\sqrt{\log_2 U}}\) with \(0<c_1<c_0\) sufficiently small. On **any** one or two simple logical paths the exceptional slots together obey
\[
                   \sum_{\rm exc}E_e
                         \ge \gamma\sum_{\rm exc}d_e-O(T).      \tag{2}
\]
One may take any subset of them. For a nonbare slot of true maximum \(p_e\) use [its own signed estimate](../astra63/signed_global_tradeoff.md#4-closing-the-terms), with loss \(O(p_e2^{-c_2\sqrt{\log_2(2+p_e)}})\), and pay a constant on a bare edge. The terms below \(\sqrt U\) cost \(O((b+1)\sqrt U)=O(P/\sqrt U)\). Above it the ordinary bill in maxima after clipping is \(O(P)\), so the loss fits for \(c_1<c_2/\sqrt2\). The boundedly many clipped slots individually fit by the polynomial-logarithmic maximum bound, decreasing \(c_1\) further. All constants here are independent of the chosen path and b.

Suppose \(B=H-D\) is larger than \(\sqrt{PT}\) by a diverging factor. Repeat the two-child test of [marked access §2](marked_access.md#2-a-long-enough-starting-path-at-low-price) while the current gap is at least \(B/4\). Choose one path at its current minimum and one costing an additional \(A T+O(T)\) with the addition at least \(A T\), by [first exposure](split_mesh.md#3-two-disjoint-approaches-below-a-gap). A is a sufficiently large fixed constant. The paths contain no green. On the symmetric difference, (2) and the nongreen estimate of [marked access](marked_access.md) bound its total minimum by
\[
                          C'(\#\text{steps})+C''T
\]
since it decomposes into simple circuits. Take \(A>2C''+2\). The longer logical path has \(\Omega(T)\) steps and serves as the reference.

As in [priced access §§2–3](priced_access.md#2-one-test-and-its-green-ears), every green ear costs at least \(B/5\). The disjoint-ear count uses the arbitrary-path **minimum** bound \(O(P)\). The marked transversal plus damage and test ends gives a set Z of size \(O((1+P/B)^3+k)\), enlarged to three as needed. Do **not** include both ends of all exceptional edges in Z. The return core R has no green edge, and hanging parts use labels only in Z. A green joint is defined using green edges, regardless of exceptions. The set-aside count remains \(O(|Z|\log(2P))\) by the maximum bound for arbitrary paths, which suffices to count powers. In particular a large b never multiplies that logarithm.

Use the b edges **only as extra damage in the growth inequality**. For a set S of R missing colored joints, keep its full incidences and attached parts as in [the growth proof](priced_access.md#3-many-close-approaches-even-at-unbounded-order). There is no green edge. Now remove the exceptional slots, marking both ends wherever present. The unmarked three-neighbor condition and full stars persist, as the edges removed only join newly marked sites. Marked loss on the fixed region gives
\[
                     |S|\le C(1+b+|Z|+|\partial_R S|).
\]
Here \(b=o(T)\). Even when b is close to P, the number of approaches required at this step is only \(O((1+|Z|)(1+P/T))=P^{o(1)}\). The set-aside vertices and all previous short approaches cost \(P^{1/2+o(1)}=o(T)\). Hence the same repeated growth from the surviving reference sites yields all these disjoint approaches of \(O(\sqrt{P\log(2P)})\) logical steps. They can use exceptional edges.

Use two selected approaches, the children at their common label and a span of true cost at most T. In [the repeated-label test](marked_access.md#3-pricing-the-approaches-on-the-repeated-label-cycle) use (2) on the two approaches. The true minima of the approaches and of the two children are all \(O(T)\). Each child still has only three possible missing stars because the exceptional slots were removed **only for a growth estimate**. Thus the new gap loses \(O(T)\) per step. Continue for \(\lceil C_3 P/B\rceil\) steps with \(C_3\) large. The minimum-cost arbitrary-path contradiction applies because \(PT=o(B^2)\). This proves (1).

## 3. The neighborhood of a prescribed slot

Work now in the entire marker-free rigid opening X. Fix the designation F by declaring all slots outside the fixed alternatives green. One can enlarge F. Write \(w(e,f)\) for the smallest minimum bill of a simple real logical cycle through the two **distinct** edges e,f. It is finite by 2-connectivity. Let \(w_i(e)\) list these numbers for \(f\in F-\{e\}\), in nondecreasing order, counting slots individually.

For every applicable index i,
\[
                 w_i(e)\le C P\,
                2^{-c\sqrt{\log_2\max\{2,P/i\}}}.               \tag{3}
\]
Delete e, use its two ends as terminals and make the first \(i-1\) partners exceptional. Existence of a route through a remaining green follows again from 2-connectivity **before** deleting e. The cost of e and of the cheapest bypass are each within the error by §1. Apply (1). The resulting cycle may traverse any of the first \(i-1\) partners. It also visits at least one additional one.

In particular at a qualified opening with a real cycle of length at least \(\alpha M\), \(\alpha>0\) fixed, for each fixed \(\epsilon>0\) and sufficiently large M, **every real edge has at least \(c_\epsilon M\) distinct green partners on cycles costing at most \(\epsilon M\)**. In fact the fixed marked bound after deletion of F forces \(|F|=\Omega(n)\) for n logical sites, since \(n\ge\alpha M\). Take \(i=\lfloor c_\epsilon M\rfloor\) in (3), choosing the coefficient sufficiently small. By 2-degeneracy these partners involve \(\Omega_\epsilon(M)\) distinct sites. They need not form a matching. For \(i\le M^{1-\epsilon}\), the cost is \(O(M2^{-c\sqrt{\epsilon\log_2 M}})\).

## 4. Shared types and genuine adjustments

Use the choice of green edges having an immediate raw term above the fixed order cutoff in [section access §6](section_access.md#6-actual-use-on-an-opening). By [bounded children](repeated_sections.md#2-the-bounded-child-test) all other edges qualify as fixed. Choose the internal r repeated sections at each green slot separately, color it by their common type with unordered ports, and keep the specified exterior there. Only a fixed number q of colors is needed. They are inside the open slots, including their own ports.

For different edges f,g which each occur with e at cost at most s, there is a real cycle through f,g at cost at most \(2s\). The two witnessing cycles share e, so their union is 2-connected. A cycle through f,g in the union pays at most its total minimum bill. Consequently **any i partners of §3 inside the indicated radius give at least \(\lceil i/q\rceil\) of a common type with cheap cycles for every pair**. This uses different cycles for different pairs. One such cycle contains \(2r\) disjoint copies of a single ordinary body, split between two different whole slots. Each copy admits every true price and all choices are simultaneous. In addition to the \(2s\) cost at minima, pay just the two actual activation allowances of [section access](section_access.md). When those slots share a hub the r internal copies on each side still avoid the hub. Their full terminal menus remain independent.

There is also a disjoint pairing conclusion at a qualified macroscopic opening. For every fixed \(\tau>0\), all but at most \(\tau |F|\) green slots can be paired, within types, on cycles of **minimum** cost \(o(M)\) along a growing sequence. Indeed fix a large integer i, apply (3) and greedily take a maximal collection of disjoint pairs of one color per pair within twice the bound there. At any edge e there are at most q unpaired partners in that radius before doubling. Each unpaired edge f belongs to at least i such neighborhoods by symmetry, using other green centers. Thus at most \(q|F|/i\) remain unpaired. One may take i up to \(M^{1-\epsilon}\), giving that same estimate on the uncovered fraction. This pairing does not require the cycles themselves to be disjoint. When the two prices satisfy \(p_f,p_g=O(M)\), all the selected activations fit at an additional \(o(M)\) cost uniformly, using a fixed price threshold and then letting it grow. Higher prices require their own activation calculation.

## 5. A separate accounting with no repeated use of an outside edge

At **any** large rigid opening choose a largest type class in F. It contains at least \(c_{J,r} n\) slots by marked loss. Apply [the two-designation packing](../astra63/nonisolated_layer.md#2-disjoint-accounting) to this class in X itself. Edge-disjoint real cycles, each using at least two slots of this one type, cover at least a quarter of the class. This improves to a sharp two thirds with [the new forest](pair_outer.md), and all designations can be charged at unit capacity fractionally. Install the r copies at every covered slot, giving \(\Omega_{J,r}(n)\) independently adjustable sections accounted for on genuine cycles. No physical edge is used twice between the cycles even including the selected copies. Different cycles can have shared skeleton sites. This conclusion is independent of the cheap-pair selection of §4.

For example write m for the total number of selected copies on one such cycle, d,p for their common true extrema, and l for the number of physical edges left fixed in its lift. By [the repeated-menu test](repeated_sections.md#5-cost-and-limits-of-the-packing), \(l>m(p-2d)-Cp\). More generally add the actual best intervals of the other full slots instead of fixing them. For each selected slot f write \(a_f\) for the true cost fixed **inside f outside the copies**. With \(Q_e=(-E_e)_+\) as in [the LP](layers.md#3-the-actual-lp), the necessary inequality becomes
\[
              m(p-2d)-Cp <
                   \sum_{f\ {\rm selected}}a_f
                       +\sum_{e\ {\rm other}}Q_e .               \tag{4}
\]
An empty interpolation interval costs nothing in this implication, since then the left side is negative for the same choice of C. Sum (4) on the edge-disjoint family, charging the activation costs and the outside toll once each. If one tests only the selected slots of a given class in a larger circuit, all remaining slots occur in the second sum. There is no terminal charge on the marker.

These conclusions separate two benefits. One can prescribe any first slot and obtain many nearby partners. Alternatively one can charge outside edges once in a linear packing at the level of the original opening. The copies inside each slot have bounded prices at each fixed J,r. Their total gain need not dominate the actual \(a_f\) in (4). In particular (3) does not imply that partners have comparable **whole-slot maxima**, and being pairwise reachable has never been used to put three *distinct whole slots* on one cycle.

The [finite controls](check_partner_access.py) and [receipt](check_partner_access.txt) enumerate 538 small biconnected graphs. They compare real minimum bills with the exceptional-list formula, check the disjoint pairing and signed path cancellation, and exercise shifted price retention with exact rational probabilities. These finite checks do not test the asymptotic estimates.
