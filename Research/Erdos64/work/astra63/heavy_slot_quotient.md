# A costly matching of true two-contact slots forces separating ladders

29 December 2026 UTC. A physical application of [heavy power ladders](heavy_power_ladders.md), [the sharp word lemma](sharp_even_word.md), [ordinary margin and joining](general_pole_geometry.md), and the [explicit sum loss](route_trim.md#an-explicit-interval-loss). Only the interval-loss section of the last reference is invoked, not the trimming under the extra comparison. All logarithms below are base two. No (W) hypothesis is needed.

## Matching upgraded to true maxima

Work on any simple physical cycle C in a finite simple dyadic-free graph G of circumference c and order at most the one-defect minimum N. A matched slot between sites a,b of C has only those two sites on C, uses no C edge, and has private interior off all other matched slots. All tips are distinct. Assume its interior together with the contacts and all slot edges is 2-connected after adjoining the pole edge if absent, every nonterminal has degree at least three there and the slot graph has order below N. Alternatively take a genuine nonbare ordinary series slot, with its actual leads and identifications. The physical price \(p_i\) is the largest simple a,b price of the slot, with no fictitious pole edge.

The first version is an ordinary series slot by [the block-chain proof](general_pole_geometry.md#physical-bodies-and-decomposition). All sites are on a terminal passage, by the edge-completed connectivity. The actual slot before adding the edge has no consecutive bridges meeting at a nonterminal. Each nonbridge block has bivalent contacts by the strict one-defect comparison since no other vertex there can be bivalent. At growing maximum the slot is nonbare. Every such slot also offers a power price. Take 1 for a direct edge and 2 for a common neighbor. Otherwise identify the two tips. The result is simple, all other sites have degree at least three, and the merged site has at least two incidences. Therefore a dyadic occurs. It must open at the merged vertex to a genuine passage between its two old tips.

The conclusion of [heavy power ladders](heavy_power_ladders.md#statement) holds unchanged when requiring only \(p_i\ge K\), **even if the power prices are much smaller**. Group by powers \(D\le p_i<2D\), thus \(D\ge K/2\). Use each largest price in every count involving \(A=c/D\). Only for applying the power-bin theorem at capacity \(2D\) use the actual power price, on the same tips. The later use of an original link from another scale is again through its own slot, private off this class's designated rungs. The powers D in these bins can be taken arbitrarily large, starting sufficiently far out. The gap threshold R in the final mixed-scale calculation can still be \(K^{1/100000}\).

## Bills for a single scale

For any large D retain the single-class ladders from that proof, directly after splitting the lists into runs and before the mixed-scale calculation. Their rails are disjoint, their successive rung gaps at most \(D^{.2}\) on **each** rail, and all rungs have \(p_i\in[D,2D)\). The number of runs is \(O(cD^{-.1})\) and \(O(cD^{-\rho})\) rungs of that class have been omitted with \(\rho=2/100000\). Omit all runs of length below
\[
                           r_0=\lceil C_0\log(2D)\rceil
\]
for a sufficiently large absolute \(C_0\), charging \(O(c D^{-.1} r_0)\). We may also subdivide these ladders into disjoint consecutive subladders with at least \(r_0\) rungs apiece, omitting any further specified ranks. Denote the final number by q. The bill below concerns whichever family is retained. Only comparability of true maxima and short rail gaps enter it.

For any such ladder of r rungs take a path from either site of its first pair to either site of its last, visiting rungs in order, switching rails at every interior rung up to one parity omission. Leave the two end rungs unused. The intervening horizontal portions cost at most \(2rD^{.2}\) along C. Every rung used is a whole slot passage, and these choices are independent. For some absolute \(\beta>0\) the resulting lengths include an interval \([l,u]\) with
\[
                              u-2l\ \ge\ \beta rD.                     \tag{1}
\]
Indeed each chosen slot satisfies the [true slot margin](first_body_pressure.md#a-simultaneous-small-term-allowance) \(p_i-2d_i\ge\gamma p_i-(1+\gamma)\) for its actual minimum \(d_i\) and some absolute \(\gamma>0\). It offers a unit change. The explicit sum loss for independent menus with \(H=2D\) costs \(O(D\log(2D))\) including twice the lower endpoint loss. Thus (1) follows from \(r-3\) or more selected rungs and the horizontal bill by taking \(C_0\) large, then D large. This argument does not use a price trimming theorem for any other slots.

In particular any proper outside passage connecting those two chosen end sites and otherwise avoiding the entire ladder has cost **at least** \(\beta rD\). Otherwise it would close with (1) to an interval containing a dyadic. The same applies between any two ranks with \(r\ge r_0\) intervening rungs, using their subladder and adjusting \(\beta\) if needed. This test concerns passage length, including when the outside path is the shortest one.

## A simultaneous bridge bound

Keep a physical exterior graph E, consisting of any real edges avoiding all these ladders internally. More precisely E meets the union of the retained ladders only at their end pairs and uses no ladder edges. Include both rail portions and the entire traversed slots in each ladder's support. Write \(b=|E(E)|\), counting distinct edges. For instance take the C edges outside the rail portions, with \(b\le c\). Form a quotient graph by identifying each end pair to one cap vertex, then adding one new edge per ladder between its cap vertices. The different ladders still have disjoint cap vertices. Allow loops and parallel edges. Retain a ladder edge even if there is no incident edge of E on one side.

Let I index the new edges which are **not bridges** of this quotient. Then
\[
                       \boxed{\displaystyle
                         \sum_{i\in I} r_i\le
                                  (2/\beta)(b/D+4q).}          \tag{2}
\]
To prove this, first unmerge all cap vertices. Restore a cap edge between the two old sites on each side, using the first or last actual rung at a fixed price at most \(2D\). Attach the new ladder edge to any one of the two sites on each side. Its status as a bridge is unchanged by this operation since the restored cap edges connect the original pairs. The contact choices in (1) can be made at exactly these designated ends. They do not touch the other end site of either cap since the first and last rungs were omitted. Thus this ladder option remains valid even on a circuit visiting the other site of the same cap independently.

Take a uniform random even edge subset of the unmerged graph. Every nonbridge has inclusion probability one half, by toggling along any circuit through it. Decompose the subset into edge-disjoint simple circuits, allowing multigraph circuits. Use each separately. A circuit carrying new ladder edges lifts to a genuine simple cycle with independent substitutions from (1) and all other prices fixed. No chosen open rung, ladder track, cap edge interior or outside edge is repeated. The expanded cycle has length at least three. Hence
\[
                    \beta D\sum_{\text{ladder edges}}r_i
                         \le \sum_{\text{other edges}} \text{price}
\]
on this circuit, by dyadic exclusion on an integer interval. A circuit carrying no ladder edge needs no comparison. Summing the inequality over the edge decomposition costs at most \(b+4Dq\) in total, even at high-degree cap vertices. Expectation gives (2).

For the unsubdivided family after the short-run discard, take E to consist of the C connectors alone. The nonbridge ladders contain only \(O(cD^{-.1})\) rungs in all. With the original omitted class-D rungs included, the total exception is \(O(cD^{-\rho})\). One can instead subdivide into lengths in \([D^{.04},3D^{.04}]\), dropping just the ladders shorter than \(D^{.04}\), and augment E by any additional exterior of at most \(cD^{.9}\) edges. The bound remains \(O(cD^{-\rho})\), since then \(q=O(cD^{-.04})\). This distinguishes **one simultaneous exterior** from a separate choice of exterior for each circuit. To test whether an individual edge of the base quotient lies on a cycle after adding any one outside ear of length at most \(D^{.9}\), take one such ear per successful test. Their union already fits this budget, with no disjointness between the extra ears needed.

## Short departures, even at arbitrarily repeated tips

Now assume the slots are **closed at their tips**, so no outside edge meets their open interiors. Use the unsubdivided long runs in the D class. Put \(s=\lceil D^{.04}\rceil\). Interpolate common coordinates between consecutive rung tips on the two rails. A start is counted at its rung coordinate or, for a point strictly between two tips, at the integer part of its coordinate. Call a proper C-ear a distant departure if it starts on one of these rails and ends outside the same ladder or at coordinate distance at least \(2s\) there.

Only \(O(cD^{-.04})\) positions can have any distant departure of cost at most D. Endpoints for these tests may repeat arbitrarily. There is no assertion here about a similar number of edges incident to a cut set.

Split each long run into blocks of exactly s consecutive rungs, dropping a final incomplete block. Allow also each of the s choices for the initial offset, losing at most s further ranks per run, and ignore starts outside the trimmed block rails. The positions lost for this reason number \(O(cD^{-.06})\) per offset, except for gaps between blocks. We count just positions in the middle third of blocks. A position at least s from the outer ends of its run is in the middle third for at least one quarter of offsets, by the consecutive rank spacing. It suffices to bound the number of blocks with such a middle-third departure by \(O(cD^{-.08})\) for each offset.

Choose one witnessing departure per successful block. The other endpoint is outside the block by separation. A witness cannot use any of these closed slots in its interior: a proper C-ear entering one would use it between its two contacts and could not be a distant departure. Activate successful blocks independently with probability one half and keep those activated whose witness ends outside all activated block rails. Unsuccessful blocks are passive. Some outcome retains at least a quarter of successful blocks. Make all other blocks passive.

For each retained block split its rails immediately before and after the source position. Keep two subladders of at least \(s/5\) rungs apiece, one strictly before the source coordinate, the other strictly after. Take the maximal such consecutive intervals in the given block, omitting a rung at the source coordinate if necessary. Use (2) on just these subladders, with E the union of the C portions outside their rails and all retained witnesses. This is admissible since the starts are outside both new rail pairs and no witness ends on a retained block. If w blocks have been retained, \(q=2w\) and \(b\le c+wD\).

At least one of the two new edges for each retained block is a nonbridge. Indeed in the base quotient with C connectors only, the source can leave in either direction through one of these two edges. Between the two edges the remnants of the block consist of two connector paths between their facing caps, with the source on one. If both edges were bridges they would isolate exactly this central part upon their deletion, and their two other sides lie in distinct components. The endpoint of the witness belongs to an outer component. The witness therefore supplies an alternative across one of the two bridges, as claimed. Contacts in different retained blocks cannot cause identifications in this central part, since all their rail portions are disjoint. Nothing on the other side of the bridge is required to have bounded diameter.

Consequently (2) gives \(ws/5=O(c/D+w)\), hence \(w=O(c/(Ds))\). Thus per offset all successful blocks together contain \(O(c/D)\) positions. Average over the offsets and add the end losses to get the stated bound. In fact the sum is \(O(cD^{-.06})\) with the displayed exponents. One can increase D as a departure threshold to \(\epsilon sD\) for a sufficiently small absolute \(\epsilon\), by absorbing the extra \(O(\epsilon ws)\) term in the last comparison.

This argument uses true interval costs inside a ladder and the **total** edge count of any one simultaneous outside network. It leaves open long genuine departures and a strip having no local distant contact at any price. A formal marker was never used as an available edge.

The [controls](check_heavy_slot_quotient.py) and [receipt](check_heavy_slot_quotient.txt) exercise cap restoration, the central departure test and zigzag end choices. They test finite instances of the graph operations.
