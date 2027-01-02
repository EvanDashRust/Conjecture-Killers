# A strict slope for free pairs of labels

2 January 2027 UTC. This is a separate transfer beyond [the finite constant-loss calculation](free_label_crossing.md). It uses the uniform hypotheses of [the damaged slope audit](shared_margin_damage.md#2-uniformity-of-the-damaged-induction), including the four-port and larger-end proofs there, with the change to one folded terminal detailed here. Keep (1) of the finite calculation separately if those stronger inputs are unavailable.

## 1. Claim and reduction

Under the hypotheses of [the free-label test](free_label_crossing.md#1-the-statement), there are absolute \(\epsilon>0,C<\infty\) such that the minimum D and maximum P over **all** proper distinct-label prices satisfy
\[
                             P\ge(2+\epsilon)D-C(1+z).          \tag{1}
\]
The constants are unevaluated. The graph with its actual labels and incident edges must be simple, dyadic-free and of order strictly below the one-defect comparison N.

We may assume \(D\ge3,\ P<3D\). Make the [same minimum-label choice](free_label_crossing.md#2-a-minimal-set-of-labels-with-room-for-one-root), with \(Z_0=z+1\) allowed low sites. Here and below this choice is over physical subgraphs with **free** pairs of actual labels. Keep one real label s and coalesce all others to t. Write F for that graph. Every t edge specifies its unique old label. Every F path with t as one end and s as the other is a genuine passage on opening t, so its maximum is below \(3D\).

A crucial fact is stronger than the absence of short cycles lying wholly in the open graph. In \(F-s\), two approaches to t from the same ordinary site v, with open parts off t, which can end at **different** labels have combined length at least D. Indeed open the last edges and erase repetitions in the walk through v. The result has distinct ends and interior in the original open graph. This will localize the use of the only artificial terminal. The analogous fact holds in every subgraph in which s has been omitted.

## 2. The smaller comparisons

Take 2-connected subgraphs Y of F with prescribed ends chosen subject to the following rules.

* If s or t occurs, it must be one of the two ends.
* The maximum price between the two ends is at most \(3D\).

A subgraph with t is mixed if it uses t-incidences from at least two original labels. Other subgraphs are physical after restoring the single label if necessary. Let j count bivalents off the two ends in Y. Use the adjusted count
\[
                 J=j+\mathbf1_{\{s,t\}\subseteq V(Y)} .
\]
Every mixed Y has \(J\ge1\). Indeed when s is absent, taking \(Y-t\) with its t-incidences restored gives a test with fewer labels than initially chosen. It is connected, and the other end costs at most one low site. So \(j\ge Z_0\). The same reasoning applies to a proper two-contact piece with one end t, the other ordinary, and all its sites on through paths. In particular an undamaged private piece at t not containing s is physical. We only use this conclusion in the absence of s.

We claim, for \(\lambda=2+\epsilon\) with \(\epsilon>0\) sufficiently small and K sufficiently large, that every mixed Y has
\[
                         b\ge\lambda d-KJ                        \tag{2}
\]
at its own maximum b and minimum d. Physical cases use the [ordinary and damaged estimates](shared_margin_damage.md) throughout at an at least equally strong slope and with K enlarged. A physical undamaged nonbridge block has gain at least \(5/2\) by the [interpolation there](shared_margin_damage.md#2-uniformity-of-the-damaged-induction), including its separate additive input. Minimize a violation first by order, then size. It has \(KJ<\lambda d\le9D\).

For clarity the private-piece calculation of [damaged margin (1)](../../astra63/damaged_margin.md) applies to a proper two-contact piece used on a terminal route which omits at least one original end. All its internal losses are counted. Every nonbridge block in its through chain is either physical, or contains t as an end but does not contain s. It is a strictly smaller test in the latter case, with maximum at most \(3D\) by extending with the rest of a fixed route. Disconnected parts off the chain do not occur for an arm or a private piece completed by its end edge. Thus the original bridge count gives
\[
           B+1-\lambda m\ge -(K+4)j'-\epsilon ,
\]
with at least one on the right for an undamaged nonbare piece, and right side \(-(K+4)j'\) at positive internal damage \(j'\). In particular the stronger **undamaged** estimate at a fixed slope in [larger ends (b)](../../astra63/damaged_ends.md) is available for the arms. If Y has no s, all mixed proper blocks charged by induction must still have t as a prescribed end.

If deleting the ends of Y disconnects it, retain a side of least interior damage, adding the ends and their incidences to that side. The ends cannot be adjacent in a violation with \(KJ\) large. Each side is a through chain by 2-connectivity. A side that is itself 2-connected already satisfies (2) by minimization: its adjusted count is at most J, even when both original ends remain. If the side is not 2-connected, no single block contains both ends, so use the preceding chain estimate with \(j'\le j/2\). This gives \(b-\lambda d\ge-(K+4)j/2-2\ge-KJ\) for large K. No fictitious charge at s has been requested on two smaller arms.

## 3. Where folding could matter

Use the [four-arm and ordered-interface argument](../../astra63/damaged_margin.md#cases-outside-the-disjoint-mark-chain). We detail the scope checks; that argument, including its interval and finite movement inputs, is an external mathematical dependency of this proof.

* Core pruning is topological. Only separate terminal paths in Y are being compared. The two estimates there use actual arm minima and maxima, hence remain valid with J in the violation and j in the sum of the actual four arm damages. Taking \(J\ge j,\ J\ge1\) preserves the contradictions for the shared marks and the two charts. The high-degree mark deletion still gives a smaller admissible test with both prescribed ends unchanged, and can only decrease the maximum and the adjusted count.
* In the remaining disjoint-mark core every interior interval, gap, active step, and three-contact comparison omits both original ends. These are physical subgraphs. Their losses and comparison orders are unchanged. Use [the uniform four-port input](shared_margin_damage.md#2-uniformity-of-the-damaged-induction) as there, including its additive fallback. All arm bounds are the ones in §2. In particular a loss-free t-arm is a true physical single-label arm. At a two-mark initialization only these arm bounds are used. The [shared larger-end construction](../../astra63/damaged_ends.md#shared-larger-end) uses them and one actual contact away from the terminal, also physical.
* A disjoint larger end at the ordinary terminal is entirely physical, since it misses t. At t, the [larger-end calculation](../../astra63/damaged_ends.md#disjoint-larger-end) uses just the initial arm bounds, the actual simple charts, and tests in the end graph with the arms removed, until the last rigid-leg comparison. These comparisons are physical after removing t, and do not use a cycle through it. The remaining check is §4.

## 4. A thin strip next to the folded end uses just one actual label per crossing test

We specify the change to [the contradiction at the far third](../../astra63/damaged_ends.md#a-contradiction-at-the-far-third-of-a-rigid-leg). Here t is the initial terminal in that proof, denoted there by s. Denote its normalization by T and its common arm offset by R. In a denial of the initial estimate (d) with \(\epsilon\downarrow0,\ K\to\infty\), one has
\[
                               T\le C_* D                         \tag{3}
\]
for a fixed constant. Indeed the two clean prices, minimum and maximum, to either interface site are at most b by extending with a clean approach from the other side. Each arm price is bounded by b by using the arm on a terminal path. The definition \(R=(F_x-f_x)/(\lambda-1)\) then gives \(0\le R\le b\), and \(|Z|,|P|,\max |r_i|\) in the definition of T are each at most \(2b\). The remaining damage charge is at most \(KJ\le9D\). Thus \(C_*=40\) suffices. This uses the bound on the actual maximum in every minimized subproblem.

The comparisons through (f) and the rigidity test there give the same positive limiting leg length Z, using the notation of that proof after division by T. If R/T stays bounded below, every arm has an internal loss by the fixed undamaged slope, and the proof uses the physical arm-free end only, excluding t completely. Otherwise \(R/T\to0\). The actual clean maximum \(F_x/T\) tends to Z. Choose a fixed
\[
                 0<\omega<\min(Z/12,1/(20C_*)).
\]
Use a closed positive-width substrip of \((Z-2\omega,Z-\omega)\) on the rigid x,d leg. This is strictly inside the allowed far third; the untouched-interval and four-bin tests there work on **any** such fixed substrip, with room on both sides inside \((2Z/3,Z)\).

For an off-leg component W examined at that substrip, the two protected vertices are t and w (the unused exit). Take a foot of W on the substrip. Every t-incidence of W can be reached by a path from this foot with open part in W. Concatenation with the leg prefix from x gives a clean x,t path missing w. Hence **every such passage** costs at most
\[
                         (2\omega+o(1))T .
\]
If two of the incidences represented different original labels, the two approaches from this foot would give a proper passage between different labels of length \((4\omega+o(1))T<D\), by (3) and §1. They avoid the original s, since they lie in the end at t before the opposite terminal. This contradiction proves that all the t-incidences on this W restore to a single actual label.

In the untouched-interval step, every component not using the protected t was physical already. On the chosen strip the direct contacts to t are impossible by the clean minimum, as in the cited argument. Each remaining component requiring [weighted crossing (10)](../../astra63/weighted_crossing.md#price-near-a-prescribed-gap) now has the literal physical graph on that component, its leg contacts and the indicated protected sites. In particular its cycles using the restored terminal are safe, the terminal still counts as only one label, and the lost-vertex ledger and the \(O(T)\) bound on its proper prices used there are unchanged. A component at which t does not occur needs no restoration. The reversal comparisons not using that crossing theorem are individual paths in Y, so they too are allowed. The last contradiction of (d) follows exactly with this strip. It was not necessary to rule out dyadic cycles through t elsewhere in Y.

## 5. Order of choices and conclusion

Thus the [corrected transfer](../../astra63/damaged_margin.md#corrected-transfer) and its join hold with the true charges j. The sum of the charges there is at most j. More explicitly the join has the form
\[
 2(b-\lambda d)\ge
          -(1.2+C_1\alpha)K(z_L+z_R)
                -(K+C_1)z_1-C_1 z_0-C_1 .
\]
Here \(\alpha\) is the transport coefficient and the four loss counts are on disjoint interiors. The proof of the larger-end estimate just verified uses the uniform constants of [the damaged audit](shared_margin_damage.md#2-uniformity-of-the-damaged-induction) away from the one disputed terminal and the additional **fixed** bound (3). To see the quantifier, any failure to have those constants on the candidate violations as the slope decreases and K increases gives the same denial sequence in §4, and \(\omega\) there is fixed on its final subsequence. Choose \(\alpha\) small enough that \(1.2+C_1\alpha\le1.5\) and the positive step terms remain nonnegative. Then choose the slope increment sufficiently small compared with \(\alpha\), and K sufficiently large as in the ordinary argument. The displayed bound gives \(b-\lambda d\ge-KJ\) because \(j\le J,\ J\ge1\). This proves (2).

Finally trim the original F between s,t to its block chain. As in [the free-label proof](free_label_crossing.md#3-the-inductive-estimate), all new losses at internal joints are charged to different old losses. At most \(Z_0\) low sites occur off the ends. Each nonbridge block has maximum at most \(3D\) by extension, and it is eligible for the comparison. A charge for containing **both** original ends is used at most once. With u undamaged physical blocks and v other nonbridge blocks, the latter consume at least v of the \(Z_0+1\) allowance by §2. There are at most \(u+v+1+Z_0\) bridges, paying successive bridges by internal low sites. The gain \(5/2\) per undamaged block pays for its unit connector at loss \(\lambda-1\). Adding the minimum and maximum comparisons gives
\[
             P\ge\lambda D-(K+10)(Z_0+1).
\]
The original path calculation proves (1) on adjusting C. This proof uses no assumption of bounded label count, degree, order-to-price ratio or common permitted power. Its numerical constants beyond the finite [factor-two estimate](free_label_crossing.md) are not evaluated.
