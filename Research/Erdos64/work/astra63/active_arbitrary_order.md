# No dense matching of far bare edges or short active ears

29 December 2026 UTC. Written synthesis under the actual least [(W) failure](bounded_gap_singleton.md) assumptions. This removes all ordering and individual price requirements for the indicated classes. The main additional inputs are [active ordered closure](active_ordered_windows.md) and [the two-order theorem with only a total gap budget](total_flexible_pair.md). It does not include all rigid paths of length two or more.

## Statement

In an opening attaining the maximum logical circumference M take any simple logical cycle C. Put \(L=\lceil\log_2(2M)\rceil\). For \(P\ge L,\ \ell=\log_2 P\), assume
\[
                         \ell^{12000}=o(\log M).
\]
Put \(D=\lceil 2^{\ell^{12000}}\rceil\). Take a vertex-disjoint family of C-ears (the tips are also disjoint) of shorter cyclic **logical span** at least D. Each is either a direct bare edge or a genuine path of at most P logical steps having a nonbare slot. The open interiors miss C entirely. Then the size of the family is \(o(M/P^a)\) for every fixed a. Connectors competing for the same internal sites do not meet the hypothesis.

Suppose a contrary family exists with at least \(M/P^a\) records, increasing a for margins. Keep one of the two classes. We retain the scales
\[
           B=\lceil2^{\ell^{100}}\rceil,\qquad
           b=\lceil2^{\ell^{300}}\rceil,\qquad D.
\]
Throughout, losses by any *fixed* powers of P are allowed. In particular the displayed exponents do not vary in a single limit.

## Private bin pairs at two scales

Split C at the \(O(L^2)\) exceptional slots of [the trim](route_trim.md) and once to open it. Use the actual weak lows elsewhere, of total \(O(M)\). Make bins of at most \(s\) physical sites by cutting before a step would overflow, resuming at its next site. The bins are disjoint, with \(O(M/s+L^2)\) members. Every ear goes between different bins for \(s\le D\).

At \(s=\lceil P^{10(a+5)}\rceil\), [the parallel-ear estimate](rim_ears.md#parallel-ears-at-two-bins) with logical length bound P costs \(O((M/s+L^2)(s^{2/3}+P))=o(M/P^a)\) ears of chosen low above \(32s\). Every active path provides a consecutive pair of actual prices \(p,p+1\), \(p\le32s\), and an interval of signed cost at most P. The bare direct price is one. These price bounds on selected choices do not bound any true maxima.

At bin size z equal to D or b, consider only the ears of bin pairs of multiplicity at most \(h=\lfloor z/P^A\rfloor\) with fixed A. The [power projection](SignedTripodSaving.md) for bare records or [Vivian 429, Section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/452d8835/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-429.md) for increment one gives
\[
                        O(t z P^{-.001 A})                      \tag{1}
\]
records on t bins. Both choices use the same private feet, and all test prices are at most z. The condition \(\log_2(2z)\le (z/h)^{.0001}\) holds eventually for every fixed positive A, since \(\log z\) is polynomial in \(\ell\). We apply (1) first to the D bins with \(A>1000(a+3)\).

Take a maximal disjoint selection of the heavier bin pairs. Each choice accounts for at most \(2D\) records, by distinct tips. Thus we have \(\Omega(M/(D P^a))\) disjoint parent pairs, each carrying at least \(D/P^A\) records. Within each pair subdivide the two rails separately into \(O(D/b)\) bins of size b at the same physical prices. Apply (1) **inside this one parent pair** with a larger fixed exponent \(A'>1000(A+3)\) to retain at least \(D/(2P^A)\) records. Take another maximal disjoint selection there. It gives \(\Omega(D/(bP^A))\) disjoint child pairs with at least \(b/P^{A'}\) records each. All child rails across the parent pairs are disjoint.

## The two kinds of child

Use [the flexible-site dichotomy](FlexibleSites.md) and [its independent variant](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site), with P in the role of the local growth parameter, and \(B,b\) as its two scales. Here is the scope check for actual longer active ears.

The cheap, monochromatic reduction already has the price bound \(P^{O_a(1)}\) here. Pass to a majority parity of the sum of the two tip coordinates and the chosen price at each child. All actual elementary layouts use separate ear supports, or one such ear at one of two alternative prices. Thus the pivot, quadrants and crossing formulas using a nonbare edge remain valid for the indicated active paths. An active version of the two-role equation can use any one passage with its unit change twice as a role; the two changes in a paired sum occur at different visits on private choices. For the phase on each passage use its basic price before that change. The failure-of-pivot proof uses only the elementary variation, actual low prices, genuine closures by untouched rungs and the refinement \((\log B)^2=o(\log b)\). The 200-subinterval construction of independent passages through each matching uses whole disjoint sets of rungs. No second path through a selected ear is assumed. In particular the dichotomy gives either

* \(b/(B P^c)\) disjoint pairs of intervals with \(B/P^c\) ordered rungs apiece, increasing a fixed c for constants, or
* the full four-port site with fixed compatible colors and independent variation on **each** of the two visits of any prescribed matching, prices at most \(21b\).

Use global coordinates along each parent pair for the majority parity above. This merely changes which colors label the end ports and will let different children use a common coloring. Single unused rail tips inside a child are not needed as junctions later.

If in every parent at least half of the specified number of children give the first alternative, select just the guaranteed numbers (rounding down) in every such child and take a fixed lower number of parents and children. This produces \(O(M/B)\) mutually disjoint ordered windows with total rung count at least \(M/P^{O_a(1)}\), contradicting [active ordered closure](active_ordered_windows.md). The trimming of the parent and child counts before this application is harmless since each of the displayed scales dominates all the smaller loss factors.

In one parent we therefore have \(\Omega(D/(bP^A))\) flexible sites. Keep the sites using a common parity relative to the parent coordinates, losing at most a further factor of two. At every omitted pair use the two unchanged rail portions at their earlier physical lows, with no rung. Trim outside the extreme retained sites separately on each rail. This leaves two spanning paths in the compressed graph. Reference colors are ordinary coordinate parity on the first rail and coordinate parity offset by the common bit on the other. Each remaining gap has bit zero. The gap interiors are private, and no open support of a selected rung meets a gap or another site. In particular a double visit to a site lifts by the very matching prescribed by the trail; no restriction on the order in the other rail was used.

There are \(n\gtrsim D/(bP^A)\) sites and total intersite gap bill at most \(2D\). Thus \(W=b^2\) works eventually in [the total gap theorem](total_flexible_pair.md), since \(2D/n=O(bP^A)\). It gives
\[
                \ell^{12000}\asymp\log n
                         \le O((\log W)^{34})=O(\ell^{10200}),
\]
impossible. The contradiction establishes the stated exclusion. In particular no dense matching of the indicated separated contacts remains even if arbitrarily large prices occur on gaps skipped by other choices of the crossing system.
