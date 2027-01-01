# No terminal restriction on the initial root under hereditary tests

1 January 2027 UTC. This is an alternative sufficient condition to the **one-opening** result in [layers](layers.md). Its hypotheses concern occurrences lower in the actual derivation. The first result needs only a condition on opposing branches of parallel openings. It is useful separately.

## 1. A linear price bound from the opposed alternatives

Suppose throughout a class of physical derivations below N, at a plain parallel step on any maximizing descent the **opposing** whole branch of maximum p satisfies one of these tests.

* It is bounded by a fixed J, or has an actual interval of excess at least \(\gamma p\), for fixed \(\gamma>0\).
* Its prices have at least half density up to error \(\epsilon p\) on every integer subinterval of \([1,p]\), for a sufficiently small fixed \(\epsilon>0\). The error is subtracted in the **count**. It does not have to vanish with p.

Then \(R=O(K)=O(M)\) in this class, with the [ordinary definitions](../astra63/cardinality_prices.md#1-statement) on each derivation. No terminal condition at the original root is needed. This applies separately to the derivations rooted at any actual descendants, with their own logical scales, if the same hypotheses hold there.

Indeed, if no such fixed tolerance worked, choose a family sequence with \(\epsilon\to0,\ R/K\to\infty\), keeping J and \(\gamma\) fixed. Use [the plain-segment reduction](../astra63/half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). There are n plain steps in a segment, n tending to infinity, with intervening nonplain maximum advances totaling \(o(n)\). Outside \(o(n)\) steps all opposite maxima are \(o(n)\). At the fixed reference advances in [the parity calculation](../astra63/plain_parity_images.md#1-data-and-claims), the coordinates lie in an interval of \(2n+o(n)\) sites, are spaced by at least two, and **every** forward pair of opposite prices plus the coordinate difference avoids dyadics on actual simple cycles.

That parity calculation also gives, outside \(o(n)\) omissions, nonunit opposing branches whose maxima tend uniformly to infinity, by their odd offers one above diverging powers. Two branches offering positive relative excess must be separated by more than the sum of their excesses, by using their intervals in the pair test. Thus only \(o(n)\) remaining positions can pass the positive test, by spacing. All others now contradict [the simultaneous-radius result](many_scales.md#1-statement).

An alternative premise suffices in the second bullet. It is enough that some prefix with length tending uniformly to infinity as p grows have density at least \(1/2-\epsilon\) **on that prefix alone**. Use [the sharper exclusion on this particular row](../astra63/half_prefix_exclusion.md#1-statement) at the linear family of remaining positions. That result uses the special primary power images of the plain row, which are not assumed in the general rail theorem.

## 2. A ceiling under tests at qualifying descendants

Fix J, positive \(\gamma\) and a star allowance as in [layers §5](layers.md#5-where-exact-arithmetic-may-still-be-needed). Assume §1, with fixed constants, throughout the actual derivations. Suppose the [rigid-opening tests](layers.md#1-setup-and-conclusions) hold at the maxima of descendant derivations whenever the **maximizing opening** also has \(E_{\rm root}\le C_1 n\), where \(C_1\) is a sufficiently large fixed constant chosen after §1. It is enough that they hold at one maximizing opening of each subderivation which has such a maximizing opening. Include the original derivation in the list. Use the short-scale and star conditions of that theorem, with a uniform choice of parameters. One may just impose the tests at all rigid openings to avoid the selection rule.

Then M is bounded even when the original maximum occurs at an unqualified root. Here the input on the other openings is genuine. There is no inference from the arithmetic at the single original opening to that at different ones.

Suppose otherwise. At an opening realizing a diverging M, there are real slots with
\[
                          p\to\infty,\quad E^+/p\to0.           \tag{1}
\]
To see this, if every slot passed a fixed cutoff or had a fixed positive proportional excess then [marked slot loss](../astra63/marked_slot_loss.md) would bound n. Apply that statement at cutoffs j and fractions \(1/j\), taking successive terms of the contrary sequence large enough to exceed each resulting constant, and choose one failing edge each time. This does not charge any marker.

For such a slot take the family of actual raw derivations constituting its serial list. Let L be the largest logical circumference in that family, raised to three. By §1, every raw has physical circumference at most \(C_2 L\). Indeed any physical simple cycle is internal to one descendant or projects to a single logical circuit with actual prices bounded by R there. A cycle inside the whole slot stays in one raw block, so the same bound holds for the slot. Now [linear omission](../astra63/linear_omission.md#1-statement) for the entire slot yields
\[
                            E\ge c p-C_3(L+1).
\]
There are at most two deficient pole sites in the slot. Thus \(p\le C_4 L\) and \(L\to\infty\). Choose the constituent raw attaining L in its own derivation. The maximum opening there is rigid. If it is proper, its terminal excess is at most \(O(L)\) from its immediate parent closure using [linear minimum pricing](../astra63/cardinality_prices.md) within that constituent. If it is the constituent root itself, its entire through maximum is at most p by the serial formula, so its terminal excess is also at most \(C_4L\). Since its anchor count is at least L, a fixed \(C_1\) covers these cases. The [layer theorem](layers.md#6-closing-the-price-budget-and-the-ceiling) now bounds L, impossible.

The order of thresholds is important. First choose the parallel test and its bound. This fixes \(C_1\) through the omission constants. Choose the rigid-test tolerance and bottom threshold last. No estimate on the marked comparison constant as a function of a growing cutoff is invoked.

## 3. Stronger transfer without the parallel premise

In fact the conclusion of §2 holds **without** the premise of §1 when the rigid tests are imposed at the relevant qualified descendants. More generally an unbounded sequence of arbitrary ordinary derivations would give an unbounded sequence of actual subderivations with a qualifying opening **attaining their own maximum**. The scale retained need not be comparable to that of the initial root. Here is the proof.

Start again with (1) of §2 and the family of raw derivations in that slot. Let K and R be their true circuit min and max parameters. If \(R=O(K)\) on a subsequence, §2 applies as written, with the fixed bound for this ratio. Otherwise pass to \(R/K\to\infty\). Then use the actual opposed alternatives of [the plain segment](../astra63/half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). As in §1, there are \(\Omega(n)\) distinct positions in an interval of \(O(n)\) sites with whole opposed slot maxima \(b_i\to\infty,\ b_i=o(n)\) uniformly. For position order \(i<j\), the two whole slots and the coordinate difference are actual simple cycle prices, including in a fixed parity reference.

All but \(o(n)\) of these slots have \(E_i^+=o(b_i)\), uniformly after a slow diagonal, by the spacing argument of §1. The [individual signed estimate](../astra63/signed_global_tradeoff.md#4-closing-the-terms) gives \(d_i=o(b_i)\), and [vanishing gaps](../astra63/vanishing_gaps.md) gives internal gaps \(o(b_i)\) for these actual connected arms of at most two deficient sites. In fact all but \(o(n)\) have **width** \(w_i=o(b_i)\) as well. To see this fix \(\epsilon>0\) and consider only slots of width at least \(\epsilon b_i\). At one dyadic range \(D\le b_i<2D\), two such positions cannot have gap at most \(\epsilon D\). Use the interval at the smaller maximum with the whole larger menu, as in [the repeated-hub inequality](middle.md#3-forcing-many-narrow-descendants). The excess is at least \(2\epsilon D-\epsilon D-o(D)>0\). Thus their total count is \(O_\epsilon(\sum_D(1+n/D))=o(n)\) since \(D\to\infty\) and \(D\le n\). Decrease \(\epsilon\) slowly.

Write \(L_i\) for the internal logical scale of the opposed slot i, over all its raw terms. A positive fraction have \(L_i\gtrsim b_i\). Indeed otherwise \(L_i+w_i=o(b_i)\) on a positive linear list, so [uniform windows](../astra63/uniform_windows.md) gives the moving lower half condition of [many scales](many_scales.md#1-statement) on their **own** price ranges. Their coordinate system gives exactly the forbidden list there. One could also invoke [the special prefix exclusion](../astra63/half_prefix_exclusion.md) here. At such a retained slot choose an actual raw occurrence with opening attaining \(L_i\). Its terminal width is at most \(w_i=o(L_i)\) by translation. This is a qualified maximum of its own derivation, and \(L_i\to\infty\).

For the quantifier on the fixed qualification constant one can avoid any dependence on the unknown ratio in the first case. There (1) gives \(E^+=o(p)=o(L)\) and the [signed slot estimate](../astra63/signed_global_tradeoff.md#4-closing-the-terms) gives \(d_{\rm slot}=o(p)=o(L)\). At a raw root of the list its excess is at most \(E^++d_{\rm slot}\) by fixing every other term at minimum. At a proper maximizer use the absolute minimum-price coefficient of its immediate return. Thus a single sufficiently large absolute qualification constant works in both cases. This also removes potential dependence of the layer thresholds on the contrary subsequence.

In particular [the intermediate-price necessity](middle.md#1-statement) applies on a growing subfamily of **any** proposed unbounded ordinary derivations, measuring M on the selected subderivations. This is not a claim about every unqualified opening at its original scale.

## 4. Scope

This provides an alternative to paying for an arbitrary marker-end passage of a root. The rigid tests themselves remain hypotheses. Section 1 is a separate linear price criterion. The [finite first-failure distinction](../astra63/finite_scope.md) still applies. The statements above concern actual ordinary derivations, and say nothing about the other research fronts on radius or radial growth.
