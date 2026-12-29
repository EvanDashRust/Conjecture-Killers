# Simultaneous ladder charges without paying for unused larger scales

29 December 2026 UTC. A weighted version of [the ladder quotient](heavy_slot_quotient.md) which removes both the charge for unused caps and the short-gap requirement. This uses a **single** actual circuit and independently variable genuine slots. The term "bridge" below refers to the indicated quotient, not the original graph.

## Statement

In the [ordinary model](general_pole_geometry.md) of order below N, on a simple logical cycle C in one opening take any family of disjoint ordered ladders of chord slots. All rail intervals are mutually disjoint, each ladder has two rails and at least two rungs, and the corresponding rung tips are in exactly matching order after choosing directions. Prices below are true extrema. Write \(K_C=\sum_{e\in C} d_e\) for the cost of C at minimum prices. No bound on individual horizontal gaps is assumed.

Take the physical C at these minima. Keep its connectors outside the rail intervals and a union E of b other real edges, meeting the full ladders only at their end pairs. Here a full ladder includes its two physical rail intervals and **all** its chosen slots. E can meet any other parts of C, but meets neither the interior nor the edges of any chosen ladder. An additional logical network can be used with its slots at fixed minimum prices if realized this way. In particular \(b=0\) is allowed.

As before a quotient collapses each end pair to one cap vertex and replaces each ladder by one new edge joining its caps. All C connectors and E remain, with their incidences at the caps. Let I index the ladders whose new edges are **not bridges** in this quotient. For ladder i and dyadic D write
\[
               k_{iD}=\#\{e\text{ a designated rung of }i:
                                                     D\le p_e<2D\}.
\]
There are absolute constants \(C_0,D_0\) such that
\[
     \boxed{\displaystyle
         \sum_{i\in I}\ \sum_{\substack{D\ge D_0\\
                                   k_{iD}\ge C_0\log_2(2D)}}
                         k_{iD}D=O(K_C+b).}                  \tag{1}
\]
The sum uses all sufficiently populated shells on each ladder. **Each ladder included when forming the quotient must have at least one such shell.** Other ladders can be left out before that operation, retaining their C rail edges. In that case compute I **after** this omission. Arbitrary intersections between the additional exterior paths whose union is E cause no problem. The bound uses the total cost of this union.

The same result applies directly on a physical cycle of length m using private [two-contact slots](heavy_slot_quotient.md#matching-upgraded-to-true-maxima), with m in place of \(K_C\).

## 1. Removing bridge ladders

Suppose a new edge \(L_0 R_0\) in the quotient is a bridge. Restore its two original C rail intervals and unmerge its two cap vertices, changing nothing else. Every other nonbridge ladder edge is still a nonbridge.

Indeed deletion of this edge divides the part with C into two sides. Suppose the nonbridge edge being tested lies on the \(L_0\) side. Any passage on this side not using the tested edge can still be made as a walk, since the two contacts at \(L_0\) can be joined by the restored rails and the outside C portion on the opposite side. More explicitly, on removing the two rail intervals from C the intervening portions join either a left site to a right site or left to left and right to right. The first possibility is excluded by the bridge property. Each other ladder still projects its original rail portions to walks via its new edge. The outside C portion joining the two right sites therefore maps to a walk connecting those sites after restoration. It uses nothing in the left component of the deletion graph. In particular it avoids the tested edge. The same applies with the sides reversed. This preserves connectivity between the ends of the tested edge when it is itself deleted.

Repeat for the bridge ladders. None of the surviving bridges can become a nonbridge because each restoration is a less contracted version of the previous graph: a path replacing another edge after its deletion maps to a walk avoiding it, with the restored rails projected onto the old edge. The final quotient has all the original nonbridge ladders. The total fixed exterior edge count is now at most \(K_C+b\). **No rung price of a bridge ladder** was paid.

## 2. Choosing caps and rungs

For each remaining ladder i call a shell satisfying the subscript in (1) rich. Write \(W_i=\sum_{\rm rich} k_{iD}D\). Trim its two rails to the first and last occurrences of rungs in rich shells. This does not require all rungs **between** them to be rich. Restore the discarded rail portions at their original minimum prices. The ladder edge is still a nonbridge. Indeed in the new quotient the two sites of any old cap are connected through the two shortened rail ends to the new cap without using a single ladder edge. The old nonbridge certificates, meaning alternate paths after deleting the tested edge, therefore lift to walks avoiding that same edge.

Unmerge all new cap vertices, joining the sites of each cap by its actual rung at a fixed price no greater than its maximum. Attach the new longitudinal edge at either chosen site of either end, preserving the nonbridge property. The total cap charge at i is at most \(4\max_{\rm rich}D\). By taking \(C_0\) large enough this will be at most \(\beta W_i/4\), for the fixed \(\beta\) below.

Route a longitudinal traversal by switching at all strictly interior rich occurrences up to one parity omission. Ignore every other rung. At most three rich occurrences are lost per ladder, including the two caps. This path visits neither spare cap site and is compatible with both installed cap rungs if used by the same circuit. The [ordinary slot margin](first_body_pressure.md#a-simultaneous-small-term-allowance) gives \(p_e-2d_e\ge \gamma p_e/2\) on every rich rung for sufficiently large \(D_0\). In each rich shell separately, the [explicit sum loss](route_trim.md#an-explicit-interval-loss) supplies an actual integer interval with total loss in excess \(O(D\log(2D))\) from the sum of the slot extrema. Thus for \(C_0\) sufficiently large that shell contributes excess at least \(\beta k_{iD}D\), with \(\beta=\gamma/4\). All shells used on the *same traversal* are independent. Their intervals add. Counting also the intervening horizontal bill \(h_i\) gives a genuine interval of excess at least
\[
                                  \beta W_i-h_i .
\]
All trimmed horizontal bills and all fixed restored C portions are from disjoint subsets of the original C edges.

## 3. The simultaneous comparison

In the unmerged graph take a uniform random even edge subset. Each nonbridge is present with probability one half. Decompose the subset into edge-disjoint simple circuits, allowing multigraph circuits. A circuit with a longitudinal edge gives an interval of actual simple cycle costs by the preceding construction, independently over its traversed ladders. A second visit to a cap's other site is harmless because the incident longitudinal traversal avoids it. The circuit therefore has negative interval excess by dyadic exclusion. Add these inequalities over the edge decomposition. Each cap edge, each longitudinal edge and each exterior physical edge is charged at most once, including at vertices of high degree. Circuits need not be realized simultaneously; this is a sum of inequalities for **separate** simple cycles. We get
\[
                   \beta \sum_{i\ {\rm selected}} W_i
                          \le K_C+b+(\beta/4)\sum_{i\in I}W_i.
\]
Taking expectation proves (1).

For example on an unsubdivided family of q single-scale ladders of at least \(C_0\log_2(2D)\) rungs with maxima in \([D,2D)\), only \(O((K_C+b)/D)\) rungs belong to nonbridge ladders. There is no \(+q\) term. Another consequence uses the maximum circuit minimum K over the derivation. The [polynomial price bound](polynomial_minimum_prices.md) gives at most \(O(\log^2(2K))\) rungs in nonrich shells per ladder. Thus one can choose any disjoint ladder family with every member exceeding a suitably large multiple of \(\log^2(2K)\) rungs and all maxima at least J. Among the nonbridges of its own quotient the **number** of rungs is \(O((K_C+b)/J)\) over every such scale combined.

## 4. A use on repeated departures

For a single shell, apply the splitting test of [short departures](heavy_slot_quotient.md#short-departures-even-at-arbitrarily-repeated-tips) to any disjoint ladders from this calculation. More generally fix any disjoint ordered ladders with all rungs of maxima at least J, and a scale \(s\ge C_1\log^2(2K)\), for a sufficiently large absolute \(C_1\). Use their common rank coordinates. Consider starts on C at least s ranks from either ladder end, counting integer parts of coordinates, with their ladder identities. Then
\[
                  O(K_C/J)
\]
positions admit a proper C-ear of minimum cost at most \(\epsilon sJ\), ending outside the same ladder or at coordinate distance at least \(2s\), for some fixed absolute \(\epsilon>0\). Use genuine logical C-ears with their slots at minima. Neither endpoint multiplicity nor pairwise disjointness between the extra ears is needed.

Indeed use blocks of s ranks in each of s offsets and starts in their middle thirds, so that every tested rank is included for a fixed fraction of offsets. Choose one departure per successful block and activate blocks at random independently, retaining those activated whose departure ends outside the activated blocks. This retains at least one quarter in expectation. Split each retained block around its source into two subladders each of at least \(s/5\) rungs, keeping all else as C at minima. In particular the source lies between these subladders. With w retained blocks use their w departures together as the exterior. They cost \(b\le \epsilon wsJ\) and avoid the subladders by their logical status and the activation. At least one new edge at each retained block is a nonbridge by the two-facing-cap argument of the cited test. Thus \(ws/5\le O(K_C/J+\epsilon ws)\). Absorb the last term, charge all s positions per successful block, and average over offsets. When all powers are in a single shell D, one may instead take \(s\ge C_2\log(2D)\) using just the single-shell bound.

The estimates require disjoint rail intervals on the same physical circuit. They do not sum the prices of a family whose rails overlap at different scales. They do not preclude a small number of expensive departures or a crossing whose prices are large compared with the number of available rung positions.

The [finite controls](check_stacked_ladder_charges.py) and [receipt](check_stacked_ladder_charges.txt) check examples of simultaneous bridge removal in multigraphs, mixed shell omissions and the guarded localization in [the marked-ear extension](marked_ear_load.md). These support the written argument without certifying the asymptotic comparisons.
