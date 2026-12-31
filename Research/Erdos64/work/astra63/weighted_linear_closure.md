# Weighted expander exclusion at linear physical price and polynomial volume

31 December 2026 UTC. Written result using [the all-bare large block](bare_expander_core.md), [linear prescribed prices](linear_prescribed_anchors.md), [the expensive-arm concentration](weighted_receiver_mass.md), [short terminal activation](cheap_terminal_marker.md) and [its polynomial-order form](polynomial_marker.md). The activated marker can be deeply inside one raw body. Only the actual positions on the selected arm are used on the final cycle.

## 1. The conclusion

Use the [weighted receiver assumptions](weighted_receiver_mass.md#1-data-and-conclusion). Thus the simple logical graph on n sites is expanded by actual private slots at order strictly below N, with at most \(n^{.98}\) logically exposed sites of physical degree below three, and with the stated logarithmic and price-range hypotheses. Require in addition expansion at least a **fixed** \(\alpha>0\), on sets up to half-order. In the conclusions below all constants can depend on \(\alpha\). For clarity the special case of polynomial slot maxima uses \(t=\lceil\log_2^4(2n)\rceil\).

In a growing sequence, for every fixed C,D there are \(\Omega(n)\) different slots with private interiors, each carrying a genuine raw constituent X for which
\[
 \begin{split}
   &p_X\ge c n,\qquad L_X>Cn,\\
   &\text{and either }p_X>Cn\text{ or }|X|>n^D.
 \end{split}                                                       \tag{1}
\]
Here \(p_X\) is the through maximum and \(L_X\) is the longest **arbitrary** simple path in X. The same raw can be chosen for these conclusions. The constant c can be taken independent of C,D. The slots occur in private systems of boundedly many logical steps from distinct central-link positions to actual deleted sites.

In particular there is no growing sequence if any of the following additional conditions holds:

* every individual raw inside every original slot has \(L_X=O(n)\).
* the total physical order is \(O(n^2)\).
* every slot has maximum \(O(n)\) and its individual raw constituents have order bounded by a fixed polynomial in n.

There is no bound on the degree at a deleted site or any other site. Even the second condition can be replaced by a linear bound on the **average longest arbitrary path per slot**, when the number of slots is \(O(n)\). No conclusion that those three conditions always hold is assumed.

## 2. A linear family with long powers

First use weighted pruning as in [the genuine setting](weighted_modulus_three.md#1-setting). After reaching the induced J with all-bare large block, prune once more **from the original logical graph**, using the sites missing from J as the initial exclusions and rate \(\alpha/2\). This costs \(O_\alpha(t^{145})\) sites. The result is still induced inside J, and its large block is contained in the all-bare block by the order test there. Use this graph as input to [linear prescribed prices](linear_prescribed_anchors.md), still with \(R=\lceil3\sqrt t\rceil\). Its order \(n_0\sim n\) exceeds \(R^{1000}\) eventually. The stable E has fixed positive expansion, bounded H, and an interval
\[
                   [R^{40},c_\alpha n_0] .                       \tag{2}
\]
Its central links including hanging parts at their interiors have bounded size. Every E path between distinct anchors stays in the large block of J, so is genuinely bare. Use K for the original logical sites missing in E, of order \(O(R^{325})\).

Take a clean matching of \(\Omega(n)\) links. The argument of [receiver mass Section 4](weighted_receiver_mass.md#4-many-separated-expensive-arms) now pays a fixed expansion rate, since the deleted bad link endpoints are \(O(n^{.98})\). The modulus has odd part greater than one as before. Use the successful individual folds and [the power-spoke theorem](nested_power_spokes.md) on this matching, exactly as in the bounded-H case there. This only needs H bounded, with no significance to the earlier splitting value 1000. The failed fold projections cost \(O(|K|(B+\log n))=o(n)\) positions and the large-order exceptions cost \(O(1)\). In each surviving link fix a position on a genuine through path and an actual logical arm to a site of K, with its whole original slots and with one realized dyadic Q whose double is divisible by the two-part of H.

There is a constant \(\tau_\alpha>0\) such that all but \(o(n)\) of these powers exceed \(\tau_\alpha n\). Indeed choose \(\tau_\alpha\) small enough that between \(4\tau_\alpha n\) and \(c_\alpha n_0/2\) there are eventually more consecutive powers than the maximum period modulo the bounded odd part. For \(Q\le\tau_\alpha n\), \(2Q\bmod H\) is recurrent at large powers. The [two-link test](outside_residues.md#two-slots-and-an-actual-shared-label) with matching label, position, through length, initial potential and Q closes at one such power using (2). There are \(O_\alpha(|K|\log n)\) classes, and \(R^{10}\) occurrences per class would still cost \(o(n)\). No upper bound on Q is needed elsewhere in this step.

## 3. An individual large raw on the selected arm

Keep one specified logical arm per surviving link. Its price menu U is the sum of its actual whole slot menus along that route. Overlaps with unused alternatives give no extra choices. Use the short join argument in [receiver mass Section 5](weighted_receiver_mass.md#5-concentration-at-the-expensive-end) to discard records of interval excess \(E(U)\ge R^5\), with \(E(A)=\max_{[l,h]\subseteq A}(h-2l)\). Indeed two such records at the same label among sufficiently many can be joined at cost \(O(R^3)\), impossible for their two attaining intervals. The total discard is \(O(|K|R^{40})=o(n)\).

Write the actual arm as
\[
                       U=u+\sum_j A_j ,
\]
where the \(A_j\) are the raw menus on its slots and \(u\le k+O_\alpha(1)\) counts real units for k raw terms. We have \(b=\max U>\tau_\alpha n\). Pick a raw X of maximum price p among these terms. Then
\[
                      p\gtrsim b,\qquad \min U=o(b).             \tag{3}
\]
For the first assertion, if \(p=o(b)\), the [uneven sumset test](uneven_sumsets.md) using the linear cardinality, margin and unit pair of every raw gives an interval with endpoint losses \(O(p)\) and excess at least
\[
            \sum_j (2+\gamma \max A_j)-u-O(p)
                       \ \gtrsim\ b ,
\]
a contradiction. Here the total of the maxima is comparable to b. For the second assertion use the individual [signed estimate for slots](short_route_agreement.md#1-the-cost-of-a-circuit-union), summed over the bounded number of original logical arm edges. This gives \(E(U)\ge c'\min U-\epsilon b-O_{\alpha,\epsilon}(1)\) for any fixed \(\epsilon>0\), with absolute \(c'>0\).

## 4. Using the marker without changing the actual label

Fix C,D. Suppose the selected X fails (1). Except for the first conclusion already supplied by (3), this means \(L_X\le Cn\), or both \(p_X\le Cn\) and \(|X|\le n^D\). In either case \(b=O(n)\) and \(\min U=o(n)\). In the first case the [arbitrary-path result](cheap_terminal_marker.md#7-fixed-moduli) supplies all residues modulo H in X at costs \(o(n)\). In the second case [the polynomial-order result](polynomial_marker.md) supplies the same choices since \(p_X\gtrsim n\), allowing a larger fixed order exponent. All these statements hold uniformly on the records in question by passing to a subsequence of individual offenders, fixing H if necessary.

Hold each other raw on this arm at its true minimum, retaining the real joins. Thus the actual arm at the given position and to the original K label supplies all H residues at costs \(o(n)\). Any two records of this kind in suitably separated links at one label close a dyadic. In detail take a common through price, position and initial potential in addition to the label. Choose the two links by [the two-link avoidance test](outside_residues.md#two-slots-and-an-actual-shared-label). Fix one dyadic in \([c_\alpha n_0/4,c_\alpha n_0/2]\). Use the left section on one link and the right section on the other. The two arm prices can be chosen to make their sum congruent to that dyadic modulo H. The total outside cost, including these sections, is \(o(n)\). Since the sections together contribute the full link length modulo H, the remaining price is in the endpoint class and lies in (2). The prescribed anchor path avoids both open link interiors, so the whole test is a simple physical cycle.

Thus only \(O_\alpha(|K| R^{10})=o(n)\) selected raws can fail (1) at fixed C,D. The open slots of distinct records are private, including when the actual receiver is shared. This proves the assertion and its consequences. In particular the bound on total physical order follows by first fixing C arbitrarily large and counting at least \(L_X-1\) open sites per selected slot, with a fixed positive retained density.

The conclusion allows arbitrarily large through prices and superpolynomial orders in the remaining case. It does not permit changing C or D as a function of n inside these tests, assuming fixed-rate expansion on every logical opening, or replacing a maximum between specified poles by a bound on all paths.


## 5. A stronger consequence inside a common ordinary derivation

Suppose in addition the tested logical graph consists of real sites and whole slots from one opening of an [ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition), or from derivations with common parameters in the sense of [clipped routes](clipped_routes.md). All retained raw occurrences in the slots must be proper, with the original comparison conditions. Let the common M satisfy \(M=O(n)\). This holds, for example, for an expanding whole opening containing a circuit of order at least a fixed positive fraction of M. No fixed terminal qualification of the enclosing opening itself is needed for the signed argument below.

Then for **every fixed D**, at least \(c n\) of the private raw bodies selected above have
\[
                              |X|>n^D ,
\]
for c positive independent of D and all sufficiently large n depending on D. In particular such a fixed-rate expanding opening cannot have polynomial total physical order, even allowing the near-linear logarithmic price loss.

Indeed the selected maxima satisfy \(p_X\gtrsim n\). The true-price bound on individual whole slots and their children gives \(n=O(M\log^C(2M))\), so M tends to infinity. For each original slot on one retained arm use [the signed estimate on the logical scale](shadow_prices.md#1-results-and-scope). Adding its attaining interval to those of the other slots and paying the bounded number of errors gives
\[
                          E(U)\ge c'\min U-o(M).
\]
Since \(E(U)<R^5=o(n)\), this forces \(\min U=o(n)\) even when \(b/n\) tends to infinity. If \(|X|\le n^D\), then \(|X|\le M^{D+1}\) eventually for each fixed positive D, and \(p_X\gtrsim M\). Apply [the logical-scale marker](logical_scale_marker.md) to this **proper** occurrence, with h equal to the bounded stable modulus. This gives all its residues at cost \(o(M)=o(n)\). Holding every other price at its minimum now repeats Section 4 without needing \(p_X=O(n)\). The exceptional records at each fixed D have size \(o(n)\), proving the statement.

This conclusion still permits physical order above every fixed polynomial at the selected real slots. Also, the expansion parameter here is fixed. One cannot infer the same conclusion for a vanishing expansion parameter solely by letting D depend on the order.


## 6. Private large cycles in the surviving arms

In the setting of Section 5, fix \(0<\omega<1\). There are \(\Omega(n)\) private selected raw bodies X each satisfying one of the following conditions for any fixed D, once n is sufficiently large:
\[
     \log(2+|X|)>M^{1-\omega},\qquad\text{or}\qquad
     X\text{ contains at least }M^D\text{ disjoint cycles of length }
                                          \ge c' M .
\]
The positive \(c'\) can be chosen independently of D. We give the extra checks needed to apply [the pressure alternative](logical_scale_marker.md#6-a-pressure-alternative-at-larger-order).

At all but \(o(n)\) positions there is another record at the same actual K label with a short connection in E between the two closed links, missing both open portions. Indeed discard singleton labels, and take a shortest path between the closed link sets of the two records. Its length is \(O(R^3)=o(M)\), and its ends must be anchors. From its ends take the two relevant sections of the bare through passages to the stations. Use every raw price at its minimum except for the chosen X. By Section 5 both arm minima are \(o(M)\): explicitly \(c\min U\le R^5+o(M)\), with \(R^5=o(M)\) by \(n=O(M\log^C(2M))\). The result is one true exterior of length \(o(M)\) for X, regardless of its own price, with no second visit to the K label.

Also at all but \(o(n)\) positions X must miss some residue modulo H at costs below \(\epsilon M\), for one sufficiently small **fixed** \(\epsilon>0\). Otherwise the two-link test of Section 4 applies unchanged to those positions, since \(M=O(n)\) and we can make \(2\epsilon M<c_\alpha n_0/8\). Use the independently verified conditions on those X satisfying the displayed order bound in the opposite direction to obtain the large disjoint cycles. Their interiors are private even across positions. Neither a polynomial bound on this large-cycle count nor an unconditional upper bound on the order is asserted.
