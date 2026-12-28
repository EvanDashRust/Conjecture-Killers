# Sparse high-degree labels cannot carry all the degree excess

This is an application of [one-apex loss](apex_region_loss.md) to genuinely different labels. It replaces a bound on the maximum logical degree by a charge on **how many** sites need deleting for a degree bound. It works on the scale of the order of the logical graph, with no comparison of this order with the length of one path.

## Statement and consequence at first failure

Take finite simple logical G with all slots real as in [bounded-gap marked loss](gap_marked_loss.md#statement-and-comparison-licenses). Use the [one-defect minimum](terminal_comparison.md) N and the physical test at order strictly below N, retaining all logical sites. All the edge menus obey a fixed relative gap bound R, the common price margin, and the bare or weak interval condition. Write \(p_*\) for the largest real through maximum, or one for no edges.

Let H be h designated sites containing all the original damage. Require every nonempty set outside H leaving three sites outside the set to have at least three different exterior neighbors in G. Assume the maximum degree **in \(G-H\)** is at most a fixed \(\Delta\). Degrees at H and the number of their incident edges do not enter the bound. Use the following additional comparison in this result. Every ordinary body of order strictly below the order of the full restoration satisfies the [two-lead singleton condition](bounded_gap_singleton.md), equivalently a raw interval \([l,2l+3]\).

Under the stated written inputs, with \(n=|G|\),
\[
                        n=O_{\Delta,R}(1+h\log(2+p_*)).           \tag{1}
\]
Here the absolute charged margin is from the [physical slot comparison](first_body_pressure.md#a-simultaneous-small-term-allowance). One can instead fix a positive margin separately. The bound is not numerical. No premise on a maximum price at the boundary of a smaller comparison is used.

In a least-order ordinary body failing the singleton test below N, suppose the raw menus throughout the derivation have relative gaps bounded by R. Use any rigid opening of order n, marking its incoming ends. Every nonbare slot qualifies and all its prices are R-bounded by [the first-failure transfer](bounded_gap_singleton.md). Every smaller ordinary comparison required here is strictly below the first failure. If M is the maximum logical circumference anywhere in this derivation, the [exceptional-price theorem](exceptional_price_bound.md) gives \(\log(2+p_*)=O_R(\log(2+M))\). Thus for **every** set H including the two incoming ends with maximum residual degree at most \(\Delta\),
\[
                         n=O_{\Delta,R}(1+h\log(2+M)).           \tag{2}
\]
In particular, at a maximum-scale atom with M growing, removing any fixed number of exceptional vertices cannot leave bounded degree. In fact at least order \(n/\log(2+M)\) vertices must be removed for **each fixed** residual degree bound. The coefficients may depend on that bound.

## Transfer at fixed logical size, with all physical powers

Suppose (1) fails, with \(n\to\infty\) and \(1+h\log(2+p_*)=o(n)\). We may assume H has at least three sites. Indeed if h stays zero the all-real restoration has minimum degree at least three for \(n\ge4\), impossible. If h is positive, padding to three costs at most a fixed factor. Set \(F=G-H\). Suppressing the edges inside H for all local arguments is harmless.

For each fixed k, a maximal family of simple paths between distinct H sites with at least two and at most k logical edges, open interiors in F and pairwise disjoint there, each admitting a **power** price including two, has size
\[
                           O(h\log(2+kp_*))=o(n).
\]
Choose one power per path. At any given power the projection on H is simple because parallel paths would close at twice that power. A dyadic cycle in it would lift by a common multiplier. Its order is below N, so it is 2-degenerate by the one-defect comparison. The complete real supports are private, since the paths have no edge inside H and no common interior vertex. This proves the count. The removed path interiors form a hitting set of \(o(n)\) sites at this k. All fixed neighborhoods of the hitting set inside F are negligible. Contacts at the same H site that would close a simple dyadic were impossible anyway.

A site of F with two H neighbors supplies one such path at k two. Two bare slots give two and an active one gives an interval reaching a power by excess. Thus at all but \(o(n)\) sites we see at most one H contact. Mark any site with such a contact, retaining the full menu data. We use the uniform-site limiting law of F, with edge and contact prices recorded by membership at finite integers, chosen interval ends and compactified extrema. One can delete the edges internal to H before [weak interval tightness](weak_activation.md), since every set tested avoids H. The remaining logical edge bound follows also from 2-degeneracy of G by restoration. Hence the chosen prices are tight by number. The residual degree bound then gives finite chosen prices throughout the limiting component. On any surviving edge, either the full price maximum is finite with all tests retained, or the finite-price limit menu is unbounded. In the latter case for each threshold above the finite chosen low the R bound supplies a price in a fixed finite range above that threshold. Gaps remain R-bounded, and large enough prefixes satisfy the charge at margin at most \(1/2\). These conventions are those of [fixed omissions](arm_chain_bound.md#the-fixed-omission-count).

The law is unimodular by counting in the finite F. No fixed finite neighborhood contains a hitting-set site in the limit, for any of the countably many k. The following statements involving all physical prices are used by finite transfers with the pattern fixed, including those prices which tend to infinity. They are not deductions from membership bits at finite prices alone.

## Sides at one site

Take a fixed finite connected set U in F behind one joint x, missing x, with all its other incidences to H. In particular a component of \(F-x\) is allowed. At least two different H labels meet U by the original three-neighbor condition, since the joint is its only other exterior neighbor. Identify the H ends of just these incidences to one fresh vertex z. Keep U, x, the internal edges, the incidences from U to x, and these H incidences. Leave out any contact directly from x to H. Restore each retained slot **in full**.

This comparison is simple in the typical fixed pattern. No U site has two H incidences, no private interior is shared, and no two original retained edges between the same pair of old sites occur. A dyadic not using z would have been old. A new dyadic through z either uses just one private slot, so was old, or opens between two different actual labels along at most \(|U|+2\) logical edges. Returning to the same label also gives an old simple cycle. Thus at this fixed pattern size the hitting sets prove dyadic avoidance even at arbitrarily large physical prices. The order is strictly below that of the full restoration. The open interiors used are only a subset of the old ones, we keep boundedly many original sites and add just one. All U stars are full. The degree at z is at least two.

If x is a leaf remove that leaf. Its neighbor is not z. Now all degrees are at least two, with at most two possible bivalents. By strict comparison both possible bivalents must actually occur, including z. In particular there can have been at most two H contacts in U. The same last argument applies to the **union** of all finite components hanging from x when the union is nonempty and finite. Use a single identification, the sum of their sizes for the price test and their common joint x. For a fixed finite component with no joint, the identical construction gives a comparison with at most one bivalent, impossible.

After the possible leaf removal the ordinary block chain between the two bivalents has at least one nonbridge block. Use [the chain decomposition](general_pole_geometry.md#physical-bodies-and-decomposition), at this strictly smaller order. Each nonbridge supplies raw interval excess at least three by hypothesis. At most one bridge occurs between successive blocks. Adding the possible lead back, the summed excess is at least two. Thus a single attached component supplies a genuine arm from x of prices
\[
                             [a,2a+1].                            \tag{3}
\]
The actual label at the far end may depend on the price. A direct H contact already gives a unit or such an interval.

Every fixed pattern assertion just used holds almost surely throughout the F limit, by first fixing the pattern and an inspection radius and then taking the limit. For (3) a further tightness argument is needed below. An assertion of existence of an unbounded-price alternative alone would not pass to a finite marked law.

## The graph on double rays

There is almost surely a mark somewhere in the limiting connected component. Otherwise a positive proportion of the finite sites would remain farther from the marks than any fixed radius, on the successive limits. Take a slowly increasing radius retaining a fixed positive proportion beyond it. Among the preceding levels choose one of size \(o(n)\). The graph beyond that level has order \(\Omega(n)\) and at most \(o(n)\) damaged sites by the residual degree bound, marking sites just beyond the chosen level and retaining components with no mark. The unmarked stars are complete in G. This contradicts [real bounded-degree loss](gap_marked_loss.md). Empty levels cause no problem.

The component is infinite by the no-joint test. Almost surely the set B of sites on some double ray is nonempty. To see this, an infinite block already supplies double rays by two disjoint escapes. In their absence all blocks are finite, and the locally finite block incidence tree has only one end, since a double ray in it would lift. At successive joints going to its end the finite sides on the backward side eventually contain any prescribed finite set of vertices. Each side contains at most two marks off its joint by the union test. Thus there are only finitely many marks, impossible by mass transport to the nonempty finite marked set. This is the [one-ended tree argument](apex_limit.md#finite-sides-and-the-number-of-ends).

Use the induced graph on B. It is connected, has no nonempty finite side behind one vertex, and its omitted components are finite and attached at single sites. Indeed any path segment between two sites of B with open interior outside B would put the interior on a double ray by the two-escape test. Each site on that segment can escape after one other deletion toward at least one end of the segment, and one tail of the double ray there avoids the deletion. An infinite omitted component would supply a ray to concatenate with a tail in B through its attachment. The same argument excludes a finite side of B after a single deletion. Condition on rooting in B, with positive probability by visibility. Mass transport restricted to B gives a unimodular law of finite expected degree.

Call a site of B a terminal if it has a direct H contact or an attached component. Every such component has marks and every bivalent in B is a terminal. Some terminal exists. There is an arm of type (3) or a unit at every terminal, **with finite lower price**. Here is the missing compactness check.

Keep the least a possible in (3) in a chosen hanging group, using the union of its actual paths to all H labels, again allowing the limit value infinity. One can record such an integer on every finite attached pattern in the finite approximants. Equivalently use membership tests at fixed finite prices on that pattern, and take the least acceptable a in the limit. Suppose there were terminals with no finite offer. They are an invariant family, so on their occurrence there are infinitely many. For some fixed r there are infinitely many pairs within lower-price distance r in B, on a positive-probability subevent. Indeed some such pair exists for one of countably many radii, and the invariant set of sites in such pairs cannot be nonempty and finite. Choose two such pairs \(1,2\) and \(3,4\) with cross distances greater than \(10r\), possible by local finiteness and positive prices.

Take the four shortest chosen-low paths in B for pairs \(12,34,13,24\). Their lengths \(d_{ij}\) are fixed finite numbers on a further positive-probability finite witness, as are the logical sizes of the attached groups and the entire test. These paths avoid the open groups. Their shortestness need not be tested in the finite graph. Preserve just the indicated lengths and contacts. At the four bases one may require absence of offers through any specified large **fixed** price. In a finite occurrence avoiding the hitting sets all four actual offers exist by (3) and so can be required larger than \(100(1+\max d_{ij})\) at their low ends. Every choice of two offers and their joining path is valid. Equal labels close a real simple cycle, and distinct labels at any power were excluded by the hitting sets at the fixed total number of logical steps, including the two groups. Apply the [four-price comparison](weak_apex_law.md#clusters-with-no-access-price-cutoff). The preceding powers \(D_{ij}\) satisfy
\[
                 (d_{ij}+2)/2 < D_{ij}-a_i-a_j < d_{ij}.
\]
So \(D_{13}+D_{24}-D_{12}-D_{34}\) is strictly positive and at most \(2\max d_{ij}\), while divisible by a larger power. This proves the claimed finiteness.

Choose a unit when available and otherwise a least interval, with invariant tie-breaking. Independent sums on B circuits and on any path closed by two terminal arms now miss every dyadic by finite transfer. Groups at distinct bases are private. Even when the two arms choose changing label names, a fixed test is covered by the preceding projection. Only these tests on a single simple path at a time are needed.

## Excluding the last law

By [the vertex-rooted law](weak_apex_law.md#data-and-conclusions), B is 2-connected, one-ended and has no infinite cluster of terminals at a fixed chosen-lower distance. Apply [the logical-distance transfer](arm_chain_bound.md#logical-distance-between-marks) to conclude the same for every fixed **logical** distance. In this application the terminal accesses take the place of the final apex edges, with signed cost at most one. All R and margin conditions on the B edges hold with the finite-prefix convention. In particular the sets of vertices at logical distance at most r from the terminals have only finite connected components. Otherwise choosing a nearby terminal at each site gives an infinite terminal cluster at distance \(2r+1\).

These increasing sets exhaust B. They supply finite connected sets V with arbitrarily small ratios of outside boundary to order. Indeed for a uniform B root on this law, the expected number of its edges from the radius-r set to the outside tends to zero by bounded degree. Split that number uniformly over the root's finite retained component and use mass transport. The expectation of the ratio of the edge boundary to the component size, counting zero outside, also tends to zero, with retained probability tending to one. Distinct outside sites cost no more than edges. We can therefore choose such V, even in different realizations of this law. They have growing orders by connectivity and infinitude.

For clarity verify all premises of [one-apex loss](apex_region_loss.md#setting) on B restricted to V. Mark as damaged every site of V missing a B incidence. Their number is at most \(\Delta|\partial_B V|\). Keep all terminal offers. Every nonempty finite set in B has at least two outside neighbors by the absence of a finite side behind one vertex. Off the terminals it has at least three, since all its stars agree with the original G at a finite transfer. For every finite U avoiding terminals we have
\[
                         |U|\le C(1+|\partial_B U|).
\]
Take the finite pattern on U and its boundary in B. It occurs in F with all stars at U still present. A missing neighbor there would either be recorded as an H contact or belong to a discarded attachment on the limit side. In the approximant keep just the pattern, marking the boundary, and restore all retained actual slots. This gives a real bounded-degree graph under [marked loss](gap_marked_loss.md) and below N. The argument checks the finite neighbor and order requirements on an actual transfer, even when some maxima in the law are infinite. Its constant is uniform over U and the realizations. The countable family of these finite pattern implications holds simultaneously almost surely.

Thus one-apex loss bounds \(|V|\) linearly by its damage plus one, contradicting the boundary ratios. This proves (1).

## A localized opening budget

In (1) one can replace \(h\log(2+p_*)\) by
\[
             h+\sum_{v\in H}\min\{\deg_G(v),\log(2+p_*)\}.
\]
For each label choose the cheaper payment. A disjoint opening with an endpoint paid by incidence uses one of its actual incident edges, which cannot be shared in the family of paths of at least two logical steps. For the other paths use the power projection on just the labels paid by the logarithm. This is the only use of the logarithmic count, and all fixed pattern exclusions persist.

More generally let \(a_k\) be the maximum number of these internally disjoint power openings of two through k logical steps between different labels. There are finite constants k and C at the fixed data with
\[
                         n\le C(1+h+a_k).                        \tag{4}
\]
Otherwise take a contrary sequence using \(k=C=i\). The disjoint packing count is then \(o(n)\) at every fixed k by monotonicity. The original hitting proof and remainder apply. If fewer than three labels were initially used, one can keep those labels and omit the padding in this version. The neighbor test is only used on bounded patterns with growing complement or on undamaged sets leaving at least three sites in the finite tests. In particular each bounded hanging group still must see two different labels in addition to its joint.

At sparse h, (4) forces a positive fraction of n disjoint openings of bounded logical length, with **no** upper bound on physical price. At any fixed finite set of powers only \(O(h)\) of them are possible. Even allowing power prices of arbitrary size in intervals of bounded signed cost still gives \(O(h)\) by [signed projection](signed_connector_packing.md). The obstruction therefore requires power occurrences outside every such fixed signed bound on a positive fraction of supports. This conclusion concerns genuine power choices and is stronger than just the existence of many large menu maxima.

## Remaining logical distance

The comparison needed for folds used the whole smaller-body test, and never the weaker privilege of a private child only. The factor \(\log(2+p_*)\) pays for **unrestricted powers inside finite logical patterns**. It cannot be discarded merely because [signed-interval projection](signed_connector_packing.md) handles a power lying in an interval of bounded signed cost. The remaining obstruction includes a growing population of intermediate-degree sites. The theorem addresses every logical order at the indicated degree distribution. It gives no numerical threshold, no unconditional ceiling and no Lean certification.
