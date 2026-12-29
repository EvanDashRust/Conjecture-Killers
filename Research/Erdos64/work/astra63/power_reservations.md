# Vanishing local changes on cycles approaching a prescribed power

29 December 2026 UTC. A consequence of [small-edit descent](small_edit_descent.md). Its use of the small-edit result is essential to keeping the **same physical reservations** while changing the price in either direction. The two neighboring routes need not present an adjustment in opposite directions at first.

## Setup and result

Work with a sequence of finite simple dyadic-free physical graphs G of order at most N. Use an edge e whose largest cycle length p tends to infinity. Let \(o(p)\) sites have degree below three. Take a power D with \(\min(D,p-D)=\Omega(p)\), for example the largest power at most \(p/2\).

There are actual simple cycles \(C^+,C^-\) through e, with lengths \(D+o(p)\), one above and one below D, and differing in \(o(p)\) edges, with the following property. On either of these cycles C the maximum number of **vertex-disjoint** supports with a unit change is \(o(p)\).

Such a support consists of a closed nonempty proper arc A of C with distinct ends and a subgraph furnishing paths of two consecutive prices between the same ends. The support includes A. Its other vertices miss C. Its two offered paths need not be disjoint or avoid the interior of A. The consecutive prices need not include \(|E(A)|\) and may be unbounded. We only require that the support meets C in precisely the vertices of A. Thus offers in distinct supports can be made simultaneously. The conclusion also holds for any actual simple cycle differing from \(C^+\) in \(o(p)\) edges.

## Prices on the crossing path

In \(G-e\) take the component joining the ends of e. Its largest terminal price is \(p-1\), and its low-site count is \(o(p)\). Its minimum is \(o(p)\) by [the short-cycle result](general_signed_distance.md#short-cycles-through-prescribed-edges-even-after-further-deletions). Use [the monotone descent](small_edit_descent.md) from a longest terminal path to a shortest one and close each path with e. All closures are actual cycles. The lengths strictly decrease and each step changes \(o(p)\) edges in symmetric difference uniformly over the chain.

No length equals D. Take the last cycle above and the first cycle below it for \(C^+,C^-\). For any fixed integer K, the K immediate earlier and K immediate later cycles exist eventually since the two ends of the chain are each a fixed positive fraction of p away from D. These neighboring cycles all differ from \(C^+\) by \(o(p)\) edges and have lengths \(D+o(p)\). By the strict integral decreases the K-th earlier cycle has length at least \(D+K\), and the K-th later one at most \(D-K\).

## Keeping a reservation

Suppose there were \(\Omega(p)\) such disjoint supports on \(C^+\). Discard any meeting e at either endpoint. For each keep a pair of consecutive prices \(u_i,u_i+1\) and write \(a_i\) for the original arc length. Then
\[
                       \sum_i a_i\le p,\qquad
                       \sum_i(u_i+1)\le p .
\]
Indeed the larger choices install simultaneously on a cycle through e. Hence on a linear subfamily we may assume both values bounded by a fixed constant, and by thinning again assume a common a and u.

If a cycle \(C'\) differs from \(C^+\) by \(o(p)\) edges, discard any of these supports missing an arc edge in \(C'\) or hit off the arc by \(C'\). The former cost at most the number of lost edges. The latter cost at most twice the number of gained edges since such a hit is at a vertex outside \(C^+\). Thus linearly many supports remain. Each of their arcs is still traversed as a whole, possibly backwards. All their changes remain independent on \(C'\).

The available changes are \(0,u-a,u+1-a\). They supply, in one direction, either unit changes or the two positive magnitudes \(h,h+1\) for a fixed h. In the latter case every integer \(k\ge h^2\) is a sum of at most k such magnitudes. Divide by h, using one increment on as many terms as the remainder. Thus for \(K=1\) or \(h^2\), according to the case, take the K-th earlier cycle when the changes decrease and the K-th later one when they increase. Its distance to D is at least K and is \(o(p)\). The surviving supports now give an actual cycle of price D. This contradiction proves the claim on \(C^+\). The same disjointness argument, starting instead on any cycle differing from \(C^+\) in \(o(p)\) edges, transfers any supposed linear family back to \(C^+\). It needs no initial bound on the lengths of the offers.

## Several recurring changes

The same crossing sequence rules out finitely many recurring signed changes whose gcd is one. More precisely, for a fixed nonzero integer h call a support an h-change if it permits length \(|E(A)|+h\) on the indicated arc, besides the original arc. Suppose each h in a fixed finite nonempty set S occurs in \(\Omega(p)\) disjoint supports on \(C^+\), with no disjointness assumed between families. Then
\[
                             \gcd\{|h|:h\in S\}>1 .
\]
Indeed in each family keep only a linear number of bounded-length arcs by the circumference of the chosen cycle, and within each such support keep just the two actual paths. Their orders are uniformly bounded. Therefore a linear number from each family can be retained disjointly even across the families. For instance greedily choose a sufficiently small positive fraction of p from each in turn. Each previous choice blocks only boundedly many in any other family.

If all changes have the same sign and the gcd is one, all sufficiently large magnitudes occur as sums with nonnegative coefficients, using at most the magnitude many terms. To see this choose a fixed magnitude m in the list and fix a nonnegative sum for each residue modulo m, possible by generation of the finite group. Pad with m. Use the preceding crossing argument with K above that threshold. If both signs occur, a gcd of one gives nonnegative representations of both 1 and \(-1\). Indeed start with integral representations, then make every coefficient nonnegative by adding positive zero-sum combinations of pairs of opposite signs. The required \(o(p)\) change then uses only \(o(p)\) supports. Either case gives a forbidden dyadic. In the mixed-sign case a gcd h greater than one similarly forbids a cycle with length congruent to D modulo h anywhere within \(o(p)\) edge changes of \(C^+\).

## Consequences

This excludes a positive density of disjoint closed arcs each paying for a full ordinary two-terminal slot of any size on \(C^+\), by [the unit passage theorem](unit_passage.md). It also applies to physical pieces with other degree losses when the corresponding fixed-pair comparison gives a unit step. For example pairwise vertex-disjoint triangles sharing one or two consecutive edges with \(C^+\) and otherwise missing its vertices give at most \(o(p)\) sites on their used arcs. The opposite route through the triangle is enough because the arc itself is in the menu.

In particular a fixed upper bound B on lengths of all proper **contact spans** on such a cycle is impossible. Here this means every chord and every proper path off the cycle with its two ends on it has its ends at shorter circular distance at most B.

Indeed take disjoint arcs of fixed length \(L\gg B\), with one unused edge between consecutive arcs. Include on each arc all chords there and all components off C with all their contacts on that arc, adjoining those incidences. These supports are disjoint. Each is below N, and all arc sites farther than B from the ends retain all original incidences. Each internal off-cycle site keeps every incidence. Apart from \(o(p)\) such arcs missing original degree, the count of low sites, including the ends, is at most \(2B+2\). For sufficiently large fixed L the [physical core bound](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) now supplies a unit pair on each of these arcs, a contradiction.

More quantitatively, for each fixed B any set of edges outside C hitting **all** such paths of span above B has size \(\Omega(p)\). Otherwise delete that set, creating only \(o(p)\) new low sites, and run the same argument. The resulting offers are still offers on C in the original graph. We do not claim an edge hitting estimate for B of a prescribed growing scale. A different conclusion concerns components with two contacts which are close to one another. The number of disjoint closed bounded-span arcs on C each spanning a distinct full two-contact component is \(o(p)\) by the unit variation in that component.

This is a necessary condition on a growing sequence. The proof gives neither a bounded threshold on the individual prices nor an exact cycle in all physical graphs by itself. The downward and upward changes are used on different sides of the target if necessary. Counting scalar gaps alone would not retain a common family of supports.
