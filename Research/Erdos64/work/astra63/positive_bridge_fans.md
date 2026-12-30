# Long runs of large bounded-ratio slots force a larger minimum elsewhere

29 December 2026 UTC. This applies the [charged-arm exponent](charged_hub_fan.md) and [high-price cut](return_price_bridges.md) to genuine physical supports. It uses the [polynomial bound](polynomial_logical_prices.md), [logical paths in proper openings](unrestricted_paths.md), [the section price theorem](section_prices.md), [optimal donors](optimal_raw_trim.md) and their comparison inputs. The numerical strictness in the exponent is by [the rational cone certificate](cone_capacity.md).

## Statement

Use a growing sequence of ordinary derivations below the one-defect minimum N. As usual M bounds opened logical circumference throughout each derivation, and K is the greatest true-minimum sum on any opened logical circuit, increased to at least three. Work on any one simple logical circuit C in a **proper rigid opening**. Suppose a subpath has m consecutive slots of class P in [the ratio classification](logical_heavy_order.md#1-two-classes-of-true-slots), with true maxima in \([J,C_0J]\) for a fixed \(C_0\). Suppose
\[
                       m=M^{1-o(1)},\qquad J\ge M^{1/2+\delta}
\]
for fixed \(\delta>0\), with \(M\to\infty\). No upper bound on the logical degrees is assumed. Then
\[
                   \boxed{\displaystyle
                      \frac{K}{mJ}\ \ge\
                           M^{\,(\ln 2)/.684-1-o(1)} .}        \tag{1}
\]
In particular such a run cannot carry \(K/M^{o(1)}\) of the minimum bill. The ratio conclusion is one-way: K could come from a different opening.

In this proof \(L=O(\log(2M))\) bounds the logarithms of all physical simple path lengths by polynomial pricing. Since the sequence has unbounded order below N we have \(N=\infty\). We rely on this for the fresh donor comparisons, without making a claim on any unknown finite minimum.

## 1. A private branch at almost every position

Use the [high-price cut](return_price_bridges.md) at J, adding the marker ends. This costs
\[
                       h_0=O(M^2 L^6/J^2+L^4)
\]
sites, written Z. In the return core on surviving C sites after deletion of Z, every surviving run edge is a bridge. There are at most \(q\le 1+h_0\) surviving C components. Except for \(O(1+h_0)\) junctions between successive run edges, both edges survive and the junction has no third incidence in this core.

For this last assertion remove all b surviving run edges. There are now \(q+b\) components of the surviving C and at least \(b+1\) components of the core when nonempty. Each core component still meets C since every core site lies on C or on a path between two C sites with no other C visits. Thus at most \(O(q)\) of the C pieces are grouped with another in the same new core component. A junction between two surviving run edges is a singleton such piece. A third core incidence there would begin a route to another C site without using an old C edge. This follows by the return-core property: the nonrail edge lies on a path between two surviving C sites, which can be trimmed at consecutive C visits. Thus this singleton is among the grouped pieces.

At each remaining junction x choose a third incident logical edge, possible by 3-connectivity off the marker. It can lead directly to a label of Z. Otherwise it enters a component U outside the return core and outside Z with unique attachment x in the core. Indeed two different core sites have disjoint approaches to different surviving C sites, so a connection between them would be in the core. Different junctions get different components U. Each U has at least two labels in Z as neighbors by 3-connectivity of the completion.

## 2. Arbitrary lengths within the branches

For each chosen U keep its incident edges and expand them by their full slots. Merge all Z contacts to one new site z. A parallel incidence gives a two-edge power path between distinct actual labels. A simple dyadic in a fold also opens between distinct actual labels, possibly passing through x, since all cycles at a single old label were already physical. The opened paths have private interiors off Z. At a single power they give \(O(h_0)\) paths by the physical projection on Z (parallel paths double the power; any minimum-degree-three subgraph gives a forbidden cycle). Discard all such failures at a total cost \(O(h_0L)\) junctions.

On success z has degree exactly two. Indeed the two labels supply at least two incidences. If there were three or more, only x could be deficient, with a possible leaf pruned first, contrary to the one-defect comparison. Designate **one** of these incidences as the actual last edge to its actual label. Remove z and work between x and the inward end of the designated edge. The remaining graph is connected by connectedness of U and the actual serial slots. Other than x and that inward end, only the other inward site can be deficient, and it still has degree at least two. The two inward ends are distinct by simplicity. Each inward end was full before z was removed.

The resulting x-to-label menu, with the last edge appended, satisfies [donor service (1)](charged_hub_fan.md#1-an-interval-and-arm-criterion) with additive error \(O(1)\), **independent of the logical length**. For detail, peel a possible terminal leaf, moving that terminal inward, and do so again if needed. There are at most two such moves, since only one further bivalent could continue a terminal lead. If the ends meet, the fixed short price with the appended edge suffices by \(\rho>2\). Otherwise the remaining terminals have degree at least two. Join them cyclically with m copies of the fixed optimal donor with a unit edge at every join. The ring has all degrees full except at most one bivalent. Its dyadic must traverse the entire composite. If d counts the peeled steps and the last edge, and a is the charged minimum of the optimal donor, the difference D minus the resulting actual arm price lies between \(ma+1-d\) and \(m\rho a+1-d\). Taking \(m=\max(3,\lceil(r+d)/a\rceil)\) proves the required service at r. The direct logical edge choice at x instead uses the original single-slot donor test. The two-pole activation hypothesis has not been imposed on the unchosen branch.

The arm choices at x are real simple passages from x through its own branch to the one specified label, missing C and all other labels internally. They project to whole logical slot passages, since both endpoints are logical sites. Different choices in one arm are never required simultaneously.

## 3. Only polylogarithmically many frequent labels

For \(r\ge 8\) let \(h_r\) count labels each having at least r assigned stations. We show
\[
                         h_r=O\!\left(
                            (ML^2/(rJ)+L^2)^2\right).         \tag{2}
\]
Take one pair of stations for each such label with mutual separation at least \(r/4\) in the run. If the label itself is on C choose both on the same side of its site in the run, possible by the count and the fact that a label is not an assigned start. The connecting horizontal segment then misses the label. Each horizontal slot of the pair has an interval of excess at least \(\beta J\) by [the class P estimate](logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess). Therefore the **sum of arm minima** is at least \(\beta Jr/4\): otherwise the two arms at minima together with that segment make a cycle interval of positive excess.

Fix any actual logical path of each selected arm. At a label off C use both paths together as a proper C-ear. At a label on C keep just the arm with the larger minimum and use the label itself as the far tip. This gives vertex-disjoint C-ears with true maximum at least \(c rJ\) each, for \(c=\beta/8\). The supports are disjoint since each station has its own branch, avoiding all labels apart from the chosen terminal, and we have used each label just once. A label lying on C never coincides with an assigned start.

For such an ear Y write \(b(Y)\) for its logical length plus the summed maxima of **class H** slots on it. Split at \(b(Y)\ge \epsilon rJ\), for sufficiently small fixed \(\epsilon>0\).

* On a simple path the logical length and summed H maxima outside \(O(L^2)\) exceptional edges total \(O(ML^2)\) by [open-path control](unrestricted_paths.md). Thus a path can include only \(O(ML^2/(rJ)+L^2)\) whole ears in the first class. The [one-base quadratic estimate](return_price_bridges.md#2-price-payment-on-cycles-and-on-disjoint-ears) applies to these disjoint ears as it uses just a path traversing a fraction of a monotone list, so it gives the square of this bound.
* For each remaining ear use its class P intervals. On every other slot of that ear use an arbitrary fixed price. The price total of the latter slots is \(O(\epsilon rJ)\), since non-P slots outside H have bounded price. Thus the P maxima sum to at least \(crJ-O(\epsilon rJ)\). The resulting full interval has excess at least \(c' rJ\) for some fixed \(c'>0\). By [the positive-interval projection](logical_heavy_order.md#4-all-large-chords-of-class-p), using \(O(L^2)\) exceptional H slots on C at the present logarithm bound, these ears number \(O(M/(rJ)+L^2)\).

This proves (2). Take \(r_*=\max(8,\lceil M/J\rceil)\), so only \(O(L^4)\) labels have at least \(r_*\) stations. Discard the other stations. This costs at most \(8h_0\) for the smallest groups and, by summing \(2r h_r\) on dyadic \(8\le r<r_*\), at most
\[
                     O\big((1+M^2/J^2)L^4\big)
\]
additional sites. With the earlier deletions all but \(O((1+M^2/J^2)L^7)\) junctions still have arms.

## 4. Applying the exponent

Choose a subrun avoiding the \(O(L^4)\) frequent labels and the slots containing the \(O(L^2)\) exceptional raw terms of [optimal trimming](optimal_raw_trim.md#uniform-comparison-on-arbitrary-subfamilies). It may be taken of length
\[
                            m'\ge c m/L^4=M^{1-o(1)} .
\]
The discarded station count is \(o(m')\) even before restricting to this interval. Use the cumulative true minimum as coordinate, writing H for its span. Each slot has minimum between \(J/(2R)\) and \(C_0J\), so \(H\asymp Jm'\). We have \(h=O(L^4)\) labels, all off this subrun. The mesh condition with \(G=C_0J\) in the [charged-arm estimate](charged_hub_fan.md) holds except on a set of length \(o(H)\) from the missing stations. This is sufficient: the argument uses the mesh only when selecting a remaining station within G of almost every center in Section 4 there. Missing stations play no role at all in the other hypotheses. The arm test is available by Section 2 above. The horizontal bill hypothesis follows from the raw exclusions, since \(M=o(H)\).

The maximum price P of the retained arms satisfies \(P\le O(K M L^{C'})\). In fact each is a passage in a logical circuit at full slot choices. At a label on C use the arm and a C arc. At an off-C label use another station originally assigned to it, and one of the C arcs, since every remaining label was frequent in the original list. The other station need not be in this subrun. Apply [the section price theorem](section_prices.md).

Now \(H/(hG)=M^{1-o(1)}\). Thus the charged-arm lower bound gives
\[
               1+O(K M L^{C'} h/H)\ \ge\
                     M^{(\ln 2)/.684-o(1)} .
\]
Since \(H=mJ M^{-o(1)}\) and \(h=M^{o(1)}\), this proves (1).

This is a result on a **consecutive run** of comparable bounded-ratio slots of price well above square root scale. It does not claim that such a run exists, or that the minimum bill has to be concentrated there. The crucial strict constant in the numerical step has a finite arithmetic certificate. The remaining claims use the written graph and price theorems cited above.
