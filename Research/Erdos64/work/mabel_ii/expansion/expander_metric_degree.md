# A square-root price gap when short returns cannot crowd one site

2 January 2027 UTC. The global metric-only power \(2/3\) cannot be reduced by [the fan construction](expander_ladder_obstruction.md). Here we use the **amount of covered path**, not the cost of changing every segment. The centers are charged separately in the two bins that requested them. Charging all origins from the entire path to each center would lose the square-root exponent.

## 1. Result

Use the [ambient bisection and price tests](metric_price_power.md#1-statement) with physical P of length m and \(T\ge1\). Put \(r=\lceil100(T+1)\rceil\). Suppose \(\Delta\ge1\) bounds the degree at the actual P sites in the working graph. One can use the potentially smaller parameter D defined next.

Fix a proposed loss g, \(1\le g\le m\), and suppose that no shorter allowed path drops fewer than g old P edges. For ordinary terminals require also \(m-s\ge g\), with s their X-distance. Let D, at least one, bound the following local multiplicity at every P site h. Take P positions lying in one interval of diameter at most \(g/100\), pairwise separated by more than \(2r\). Require an actual allowed link of price through r from each to h, otherwise off P, strictly cheaper than its span. Require the links to be disjoint off h. Bound the number of such positions by D. In particular \(D=\Delta\) works.

Then for an absolute constant C,
\[
                         \boxed{\quad g\le C D T^2\sqrt m.\quad}   \tag{1}
\]
Thus the shorter-path result there can use \(G=C\Delta T^2\sqrt m\). So can the implied bound for consecutive prices, including after restoring a specified edge. At polynomial m with subpower actual low count and the [ambient metric inputs](metric_damage.md#4-application-to-damage), if the relevant working degrees on an upper path are subpower then its gap is at most \(m^{1/2+o(1)}\). Conversely if the gap exceeds \(m^{1/2+\epsilon}\), every upper path has a single actual site receiving \(m^{\epsilon-o(1)}\) such private links from one short donor interval. This is a necessary condition even when the total order is far larger than m.

## 2. Accounting in the selected domain

Suppose (1) fails by an unbounded factor. In particular \(r=o(g)\) and \(mT/g=o(g)\). Take the interval I and \([a,c]\) of [the original coverage proof](metric_price_power.md#2-the-initial-domain), using only the links of price through r. Write \(p=|E(I)|\), so \(g\le p\le m\), and divide I into
\[
                                b=O(p/g)
\]
consecutive disjoint bins of diameter at most \(g/100\). This count uses p, not the full m when the selected interval is shorter. Each site farther than \(50r\) from the ends of I has a link tip within r with both ends in I. Every link with both tips strictly in \([a,c]\) has a robust crossing through r, and a link from more than \(20r\) inside \([a,c]\) ends in I.

In each unordered bin pair separately take the [witness centers](metric_price_power.md#3-centers-and-ordered-lists) in both directions. Include also their own bin ends and the four fixed domain and span ends. There are \(O(1)\) centers per pair. Call a link stellar if **either tip** lies within \(500r\) of a center for that very pair, and paired otherwise. All paired tips are strictly inside \([a,c]\). The disjoint destination ranges in the cited proof still hold. Indeed the two witnesses selected on opposite sides of a proposed overlap use the two relevant pairs' own witness extrema. The interleaving and four-link contradictions use no other centers.

For one ordered bin pair, sources spaced by more than \(2r\) and sending links to one fixed target have size at most D. Their links are automatically disjoint off that target: an open meeting gives a path joining two of the sources through \(2r\) while their P separation is greater but below g. Thus any list of sources spaced by more than \(2r\) in their bin and using stellar links to this target bin costs
\[
                                    O(Dr) .                     \tag{2}
\]
Indeed those near a source center contribute \(O(1)\), and there are \(O(r)\) target sites near centers. The total number of sites of I lying within r of a stellar tip is therefore \(O(b^2 D r^2)\), by taking maximal spaced lists and covering by \(3r\) margins.

## 3. Each paired rectangle must keep issuing stellar links

For each bin pair with paired links sort them by coordinate sum, with the second coordinate in reverse P order. Use the running maxima as recorded coordinates; by the inversion test each changes by at most \(2r\). Use one rectangle for the list, without cuts due to any other pair's centers. The projection interiors of **all** rectangles are disjoint, by the destination ranges. The projected ranges also stay clear of the domain boundaries and bin ends because the gaps to those particular centers were included in every test.

Use anchors at \(R=10^9r\) and \(q=\lceil10^5r\rceil\). Starting at the first record take the next earliest record with both increases at least R, giving full steps and a last tail. A record between the two anchors of a step is within R of its initial anchor in at least one coordinate, except possibly the second anchor itself. This follows by the earliest choice and holds also in the tail.

In **any q consecutive full steps**, there is a stellar origin on at least one of the two projections more than \(100r\) inside that group's span. The length of a step is irrelevant to this assertion. We spell out the application of [the projection proof](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run).

Take a robust crossing E of a middle anchor. Both E tips cannot be inside the two bins, by the within-pair inversion test and robust margins. On one side of the middle as in that proof choose \(\lfloor q/4\rfloor\) consecutive steps strictly enclosed in the group away from its ends. E links the portion between these two opposite subruns to an exterior flank. Its two actual tips miss both closed subrun projections. Each rail has actual anchor tips separated by at least \(R-4r\). One P visit to the next by a walk of cost through r staying in the two rail bins costs at most three anchor ranks by inversion on opposite rails and same-rail displacement otherwise.

If a walk of this price from a central rank leaves the two bins, its last rail hit before leaving is in the indicated group interior by rank displacement. It is sufficiently far from the bin ends, so the leaving leg is a genuine link. Its destination is in I. This link cannot be paired since the source lies in the interior of the original target range with \(2r\) room and other destination ranges are disjoint. Thus it is stellar **for its own pair**, the required charge.

In the absence of these exits, project a geodesic between A tips near the one-quarter and three-quarter subrun ranks to their A segment. Consecutive projections differ by at most \(3(2T+1)\) ranks. A projection near the middle rank is then within \(2T\) of the other return, using the outer and inner bounding rungs if necessary, the two flanks and E. Its route reaches a listed P site for \(2T+r/2\le r\), following a rung or E toward the nearer end. This violates the rank or exit bound, proving the assertion.

Break each list into disjoint groups of q consecutive full steps with at most \(q-1\) steps left over. One stellar origin per full group gives a collection spaced above \(2r\) **within each source bin**: all the group interiors on that rail are disjoint, including for different rectangles, and each selected position is more than \(100r\) inside its range. Sum (2) by actual ordered bin pair of the stellar links. Including the at most \(b^2\) tails, the total number of steps and tails is
\[
                     O\big(q(b^2Dr+b^2)\big)=O(b^2 D r^2).       \tag{3}
\]

## 4. Covering the actual positions

In a step or tail, consider all its records. Those whose first recorded position is within R of the initial one cover only \(O(R+r)=O(r)\) sites by the r-neighborhoods of their first true tips. For the others the opposite recorded position is within R of the initial one, so there are \(O(r)\) true opposite sites. Include at most one final anchor separately. For each opposite site the r-neighborhoods of all its donors on the first rail cover \(O(Dr)\) positions by §2's same-target count, with **no stellar condition needed**. This proves the bound \(O(Dr^2)\) on the positions covered on this first rail by one step, and the same holds on its second. It does not require the step lengths themselves to be bounded.

The domain interior must be covered. By §2, (3) and the preceding calculation,
\[
                   p\ll r+b^2Dr^2+b^2D^2r^4\ll b^2D^2r^4 .
\]
Substituting \(b=O(p/g)\) and cancelling one p gives \(g\ll D r^2\sqrt p\), contrary to the denial. The conclusion uses a true hub in a short interval if the inequality fails at a proposed D. It does not assert that the approaches counted at several different hubs coexist on one cycle.

The [spacing and projection controls](metric_price_power_check.py), [short grouped lists](expander_channel_check.py) and [additional coverage test](expander_degree_check.py) with [receipt](expander_degree_check.txt) test these finite calculations. The metric argument above is a written implication.
