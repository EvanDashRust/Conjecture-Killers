# Removing the initial-access bound from the changing tests

Use the [whole-tree gate](all_t_gate.md) setting but allow an arbitrary initial logical access from each distinct source on A to its own hanging component. Retain the full initial accesses and all the components privately outside C. Require access interiors off A and avoiding C. As before test the **individual** failure of each initial component. No hypothesis of a bounded approach will be used.

**Conclusion.** For any fixed positive K and any fixed order bound in the second test, both [changing tests](all_t_gate.md#which-openings-will-be-tested) have negligible counts, \(o(m)\). In particular all the structural conclusions of that note hold, with no assertion bounding the original bare approach. This statement does not yet bound a tree made entirely of rigid turns and rigid last occurrences.

The extra ingredients are [the component separation](component_ladders.md) and [pooled signed growth](pooled_slot_growth.md). These deductions are conditional on the same written ingredients as the whole-tree gate.

## Two uses of the scale bounds

First record how the moderate part of [all t gate](all_t_gate.md) changes if the initial access has arbitrary length s. As there it must be bare outside a negligible family by the [true-slot gate](true_slot_gate.md). Use the scales
\[
         P=\max_B (a_B+c_B),\qquad Q=\max(2,\text{all successful maxima}),
\]
where \(a_B\) includes s. The estimates on paths and available accesses still hold. We need this special case:

*If P diverges, \(s\le P^{1/8}\) and \(\log_2(2Q)\le \log_2^4(2P)\), such failures have negligible count.*

Indeed repeat the moderate proof with \(a_B+c_B\ge P^{1/8}\). For a chosen changing test the unreferenced maximum p may now be paid mostly by s. If \(s=o(a_B+c_B)\), or more generally the bare maximum **after s** is at least \(P^{1/8}/4\) and at least a fixed positive fraction of the bare maximum including s, the [pooling step](all_t_gate.md#pooling-across-the-original-sides) is unchanged. For the remaining uses increase the late threshold from \(2P^{1/8}\) to
\[
                           8(P^{1/8}+s).
\]
At a late test, or any descendant test inherited from it, the bare maximum after s is then at least half the corresponding maximum including s. No bound on the initial stem was used for the gate itself. The pressure argument of [failed area](failed_area.md) for a last block of diverging circumference still holds. The no-patch argument uses the arbitrary-access gate and the patch is internal to the failed tree. The bounded initial access in that note is used to deduce growth of T from a bounded-witness test. Here the needed growth is already given by that last circumference.

For the last-nonlate width estimate of [all t gate](all_t_gate.md) we will use the special case **only with** \(s\le P^{1/8}\). This makes the revised threshold \(O(P^{1/8})\) and the estimate literally unchanged. An arbitrary \(o(P)\) bound alone need not control the square of the last-nonlate circumference.

For the original changing tests with arbitrary s, the high-price argument of [all t gate](all_t_gate.md) already excludes \(\log_2(2Q)>\log_2^4(2P)\). If \(a_B+c_B\) were bounded, so would be s and the previous bounded-access result applies. We give a direct argument for the remaining tests whether or not the earlier stem dominates their maximum.

## The residual rung family

Suppose a positive family of changing tests remains. First discard adjustable terminal incidences to off-path labels when the stem length diverges, by the unit-arm estimate. Their actual source price maxima diverge and the contacts are private off the label. Only then choose cheapest off-path references among the remaining rigid routes, so the reversed paths used in the clipping argument are bare. Use the orientation, off-path references and local W of [all t gate](all_t_gate.md) in the original records. Take s positive, since bounded s has already been handled. No assertion here about the whole-tree width is made at the chosen role.

Use the same proof through [the local scale restriction](all_t_gate.md#scale-check). Its use of a terminal block of diverging circumference is justified by the preceding pressure check. For a bounded last circumference a local W must diverge by the bounded opening and direct-contact tests. The same is true in the local W versus rigid test. We can require all the following on one positive family, with dyadic R at the price of a main ear.

1. The physical path A has fixed ends, integer coordinates and order m. The source x of each record is distinct, off C. The other tip w is on A, either the actual label or the endpoint of the chosen off-path reference. It is separate from the retained sources.
2. We have a main x,w price set E including two prices at a fixed positive difference f and a maximum \(p\in[R,2R)\), with R diverging. The span is at least p and at most \(3R\). The main price spread and the span minus its least price are \(O(R/\log^{J}(2R))\) for any required fixed J, chosen before the fixed-difference tests. We will use \(J=1100\).
3. The selected long W exit at scale D has a fixed access from x of cost \(O(p)\). Both actual W labels can be required on A. The exit price scale obeys \(D>p^2\log^j(2p)\) for every fixed j needed below and \(\log(2D)=O(\log^3(2p))\). At any D, w multiplicity is \(O(\log(2D))\) by the opening-power bill. At a given R this gives \(O(\log^3(2R))\) multiplicity as the same opening powers are all bounded by \(2^{O(\log^3(2R))}\). Only one fixed orientation and one reference per off-path label were used across the whole family.
4. The surviving main terminal incidence can be taken to be the rigid choice D or the bare pair in R (the one-site decoration). Indeed a main terminal offering a unit would permit choosing the fixed difference one initially, with the off-path case excluded by the private unit-arm test. In the near-neutral range use the ordinary final weave of [true slot gate](true_slot_gate.md) on these private rungs with the selected **local** W. Its hypotheses there are a step-one main choice, shortfall below the fixed logarithmic cutoff, multiplicity \(O(\log^3(2R))\), huge W with both labels far, fixed \(O(p)\) accesses from both main ends, and the stated logarithm bound. All of them were checked in the local restriction, which also removes coincidence with either long label. This final use is a sumset and placement argument, not a requirement that the other incidence of the original opening have a unit. Thus the chosen main maximum is realized by a bare logical path, as are its other original options and the reversed reference. The bare access to the long W starts with the same nonempty initial stem.

The nonneutral bounded test at the source is insufficient in this regime. Instead keep the **full** main-price family for the later replacement.

## Global separation and widths

A common reverse reference has cost at most each retained pre-reference price there. The original accesses to its off-A label are disjoint away from that label, including their source ends. Thus the main maximum paths satisfy the hypotheses of [the global list](component_ladders.md#exterior-contacts-and-the-global-list). Use that construction with \(T_R=\lceil\log^{20}(2R)\rceil\), dropping negligible records. Adjoin all omission ends to S and omit any further sources in it. The remaining bare rungs have pairwise disjoint interiors globally, with no repeated off-path reference. Keep the sections \(B_i\) and their two clipped terminals.

At each rank enlarge E by **all** terminal prices in \(B_i\) plus the unchanged two tails. This gives simple ears to w. Each section is private from all other rungs, other retained main options and other long arms. For the latter two checks, off A their used supports are connected to their own rung along the initial stem and avoid every other rung. They miss the omitted off-A sites since all those sites were in C and no such reference remains. Any intersection with another section would give the prohibited link from that middle to a different rung. No section choice must coexist with its **own** long arm. There is no need to use the f pair on the particular new route under test.

The enlarged maximum is still at most the span, hence \(O(p)\). The same long arm now supplies [fixed-difference windows](fixed_difference_windows.md) with this enlarged set. Its dyadic scale, ordered-bin bound, long runs, target locations and w multiplicities are unchanged. A violation at shortfall \(p/\log^{1000}(2p)\) gives a violation of that test with a slightly larger fixed exponent, since the new maximum is comparable to p. Use the fixed logarithmic surplus in D large enough for this application. Consequently, outside negligible exceptions, the actual terminal price width in \(B_i\) is \(O(R/\log^{1000}(2R))\) and the minimum there is at least \(R/2\).

## Trimming the price logarithm

Write \(\lambda=\log_2(2R)\). Call a section affected if its logical simple path maximum exceeds \(2^{\lambda^4}\). In each affected section take the multi-terminal core K of [the contact construction](component_ladders.md#a-core-for-the-short-and-long-contacts). Its logical path maximum is polynomial in R. A simple path uses off-K components only at its two ends, since each has one joint. Thus in an affected section choose one off-K component U with a simple path of at least \(2^{\lambda^4}/3\) steps. It is a whole side at its joint and the only other possible neighbors are in S. Its access from x is private, misses S, and costs at most \(O(R^5)\) even physically. The sections and accesses used in these choices are disjoint off S **over all dyadic R**. We claim the number of affected sections is \(o(m)\).

Suppose first that we get a positive family with a successful U. Its larger exit maximum Q is at least a constant times \(2^{\lambda^4/2}\) by the central-block and vine bounds. Otherwise take a positive family with U failing. The true-slot gate makes its initial access and all its failed edges bare. Form the failed tree scales \(P_U,Q_U\) as in [all t gate](all_t_gate.md), including that actual initial access in \(P_U\). The global logical path bound gives
\[
               2^{\lambda^4}/3\le O(P_U^2+Q_U^2).
\]
When \(P_U\ge R^{100}\) and \(\log_2(2Q_U)\le \log_2^4(2P_U)\), the moderate special case above applies directly since the initial cost is at most \(P_U^{1/8}\). This is negligible. Otherwise choose a successful child attaining \(Q_U\). Set \(Q=Q_U\). If \(P_U<R^{100}\), then \(\log(2Q)\gtrsim\lambda^4\) and the access through the failed tree costs \(O(P_U)\). If \(P_U\ge R^{100}\), then \(\log(2Q)>\log_2^4(2P_U)\), again with access of cost \(O(P_U)\).

In every remaining case we have an actual successful W with both exit maxima at least a constant times \(\sqrt Q\). Their labels are on A after the off-path unit test, since S is sparse even when pooled. Choose an exit different from w. Let \(D_*\) be the dyadic floor at this exit including its access from x. We have
\[
 \log(2D_*)\gtrsim \log(2Q)\gtrsim\lambda^4,
 \qquad \text{access cost }\le 2^{O(\log^{1/4}(2D_*))}.
\]
Its price tests use the original main ear to w as the short ear, with its fixed difference f and maximum at most \(2R\). Those short supports avoid the new module and access of every other record by global separation. Indeed a short-support interior is connected to its own rung off A. The new access before its middle section uses only its owner's initial clipped segment. Within a rank the supports can intersect.

At \(D_*\) the total multiplicity at w is \(O(\log(2D_*))\). In fact it is at most the sum of \(O(\log^3(2R))\) over dyadic R with \(\log(2R)=O(\log^{1/4}(2D_*))\). This argument is uniform across the old scales. Use the end-of-run removal at the chosen exit and split at these w multiplicities. Apply [the very-different-scale calculation](all_t_gate.md#very-large-maximum-somewhere-in-the-record), with the quantitative partner at this actual W and short-price loss parameter \(2^{(\log_2(2D_*))^{2/5}}\). This is exactly its fixed-difference and matching situation. No opening at U, or at the chosen W, is needed in this last application. The opening power in the cited proof was used to obtain the multiplicity bound just established directly. The contradiction proves the claim.

## Width contradiction

At each R pool the h remaining sections at that scale. All exterior sites lie in A, Z or the clipped tails, so at most \(O(m+h\lambda^{20})\) distinct exterior labels suffice, disjoint from these sections. There is no damage at the internal sites. All sections have terminal maximum \(O(R)\), and their logical path cap has logarithm \(O(\lambda^4)\). Hence [pooled growth](pooled_slot_growth.md) gives
\[
        hR=O\big((m+h\lambda^{20}+hR/\lambda^{1000})\lambda^{812}\big).
\]
Absorb the two h terms for large R and sum \(O(m\lambda^{812}/R)\) over the diverging dyadic tail. This contradicts a surviving positive family.

In particular, for the changing tests the initial length can be unrestricted. Reapply the [finite block argument](all_t_gate.md#applying-the-two-restrictions-to-a-block) **without** any scale threshold. Every block has bounded circumference, every nonbridge is a clean exact transition with its unique possible continuing site, and terminal failures are bridges. This proof only uses the earlier moderate *small-relative-access* implication inside the contact sections. It does not invoke the present arbitrary-access conclusion there.
