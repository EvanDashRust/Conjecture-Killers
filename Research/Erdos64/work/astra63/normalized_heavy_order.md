# Minimum-scale normalization and simultaneous contact order

29 December 2026 UTC. This is an application of [the heavy matching geometry](heavy_power_ladders.md), [the true-slot version](heavy_slot_quotient.md), [circuit counts by price shell](rigid_ladder_load.md#unrestricted-true-prices) and [simultaneous ladder charges](stacked_ladder_charges.md). It does not assume W or V anywhere, including at the starting root.

In an [ordinary derivation](section_prices.md) let K bound every minimum-price sum on a logical circuit and take \(K\ge3\). Use one logical circuit C with \(K_C\le K\) its minimum-price sum. Write T for a matching of chord slots on C, all with true maxima at least J. Use \(\eta=1/100000\) and \(H=\min(J,K^{.99})\). There exist
\[
                              O(KH^{-\eta})
\]
ordered ladders with mutually disjoint closed rail intervals of C comprising all but \(O(KH^{-\eta})\) matched chords. On each ladder the matching is exactly monotone up to orientation and all matching tips on the intervals belong to that ladder. At the physical **minima** of the original C slots, successive gaps on the two rails are at most \(H^\eta\) actual edges. Chord prices themselves need not fit these gaps. In particular in a matching with \(J\to\infty\) this cover requires only \(o(K)\) intervals and exceptions across all the scales present.

To see it, lift C at its actual minima. Every counted circuit formed from portions of this cycle and entire chord slots is still a genuine simple logical circuit, since all cuts and joins occur at distinct logical sites and C slots are used in whole segments. For the power-bin projection one can split a physical C portion **inside** a slot as such a bin is only a physical path used for the separate power test; no chord has an internal tip there.

Group the chords in dyadic shells \(D\le p_i<2D\) for \(D<K^{.99}\), plus a single top class of all remaining shells. Use scale \(U=D\) in an ordinary shell and \(U=K^{.99}\) in the top class. Every simple cycle made in the above way contains \(O(K/U)\) of the class. Indeed the individual shell count \(O(K/D+\log(2D))\) applies on any logical circuit. For the top class sum that estimate over \(O(\log(2K))\) possible shells by [the polynomial bound](polynomial_minimum_prices.md), absorbing \(O(\log^2(2K))\) in \(O(K^{.01})\). No compatibility test with chords at a different scale is necessary for this bound.

Repeat [the single-class argument](heavy_power_ladders.md#cutting-at-nonmonotone-triples), replacing the length budget c by K, the scale by U and the cycle bound by \(O(K/U)\). For ordinary shells use the guaranteed power prices at most \(2U\) in the projection only. For the top class no such price bound is needed. Indeed after the first cuts there are \(t=O(KU^{-1+\rho})\) pieces, \(\rho=2/100000\). The pairs of multiplicity at most \(U^{.9}\) cost at most
\[
                     t^2 U^{.9}
                       = O(K^2 U^{-1.1+2\rho})
                       = O(K U^{-.08})
\]
since \(U=K^{.99}\) here. This replaces the sparse-pair projection in that class.

Everything after this projection uses just the \(O(K/U)\) cycle count and total baseline length at most K. In particular the gap test for every link of the original matching uses switches made from C portions and entire logical chord slots, so this budget still applies irrespective of the price of that link. It produces class runs with spacing \(U^{.2}\), separation \(U^{1-\rho}\), and \(O(KU^{-\rho})\) exceptional tips. The [mixed-class argument](heavy_power_ladders.md#interactions-of-widely-different-powers) now applies with all scales \(U\ge H/2\) and gap cutoff \(H^\eta\). The single additional top class does not affect the geometric sum. This proves the stated normalization.

## Treating small shells separately where needed

For all classes **before** combining different scales one has \(O(KU^{-.1})\) disjoint ladder runs and \(O(KU^{-\rho})\) exceptional tips per class. In each ordinary class with \(D=U\) take \(s=\lceil C\log(2D)\rceil\). Discard the end s ranks of each run. This costs \(O(K U^{-.1}\log(2U))\). Then by [the single-shell departure estimate](stacked_ladder_charges.md#4-a-use-on-repeated-departures), outside \(O(K/D)\) ranks, every logical C-ear from one of these sites to a site outside its run or at displacement at least \(2s\) has minimum cost greater than \(\epsilon sD\). This includes arbitrarily repeated targets. In the top class use \(s=\lceil C\log^2(2K)\rceil\), with J replaced by \(K^{.99}\). Summing these **exceptional counts** over all classes leaves \(O(KH^{-\rho})\) exceptions. This step tests each class in its own layout. It does not assume that the different class layouts on C are disjoint.

If \(H^\eta/\log^2(2K)\to\infty\), the combined ladders can instead all be treated on one quotient. Discard runs shorter than \(C\log^2(2K)\), choosing C large. Take as exterior the C connectors at minimum prices together with any fixed additional real network of at most b edges satisfying the support test in [simultaneous charges](stacked_ladder_charges.md#statement). Then apart from
\[
                 O\!\left(KH^{-\eta}\log^2(2K)+(K_C+b)/J\right)
\]
original matched rungs, every rung is on a **bridge ladder of this same quotient**. This uses the threshold on H only to make the displayed short-run loss sublinear in K. No maximum physical circuit count is substituted for \(K_C\), and none of the ignored rungs is charged its true maximum as an unused option.

These consequences do not control the number of sites at a hub with repeated incidences, or exclude the presence of bridge ladders whose only exterior departures are very expensive.
