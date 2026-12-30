# Scattered positive slots use the same fan comparison

29 December 2026 UTC. Written extension of [the positive-bridge argument](positive_bridge_fans.md). We describe specifically where a station can be located when two successive large slots are separated by a nontrivial two-end region. The prefix to a branch can have arbitrarily large physical price.

## Statement

Use the same hypotheses and notation of the positive-bridge result: M is the largest opened logical circumference increased to at least three, K bounds all logical circuit sums at actual minimum prices, and C is a logical circuit in a **proper rigid opening** below the one-defect minimum. Let \(M\to\infty\). In one subpath of C suppose that

* at least \(m=M^{1-o(1)}\) slots belong to class P and have true maximum at least \(J\ge M^{1/2+\delta}\), with fixed \(\delta>0\);
* except for \(M^{o(1)}\) slots, every class P slot on this subpath has true maximum at most \(J M^{o(1)}\).

No restriction on the maxima of class H slots or on the spacing between the indicated P slots is imposed. The [same conclusion](positive_bridge_fans.md#statement) holds:
\[
                     K/(mJ)\ \ge\ M^{(\ln2)/.684-1-o(1)} .
\]
This admits in particular density tending to zero slower than every fixed negative power of M. It does not imply a comparable bound when many much higher scales interrupt the subpath.

## 1. Extracting private gaps

Use \(L=O(\log(2M))\) to bound price logarithms as before. Cut the tested subpath at the exceptional \(M^{o(1)}\) P slots, the \(O(L^2)\) H exceptions of [donor trimming](donor_trim.md#trimming) on C and the slots containing the \(O(L^2)\) exceptional raw terms of [optimal trimming](optimal_raw_trim.md#uniform-comparison-on-arbitrary-subfamilies). Some remaining arc I still contains
\[
                                  m_1=M^{1-o(1)}
\]
of the tested P slots. All class P maxima on I are at most \(G=J M^{o(1)}\), where G may be enlarged to J. The sum of all maxima outside P on I is \(O(M)\). The sum of all minima on I of raw terms exceeding the fixed optimal-maximum threshold is \(O(M)\) as well.

Use
\[
                       J_0= J\,m_1/(M L^{20}).
\]
This has \(J_0\ge M^{1/2+\delta/2}\) eventually. Select **every** P slot of maximum at least \(J_0\) on I, including the m1 tested slots. The total price of all intervening slots is \(O(M+MJ_0)\), without the G factor. Use [the return cut](return_price_bridges.md) at \(J_0\), adding the two marker ends, to get labels Z with
\[
                         h_0=|Z|=O(M^2L^6/J_0^2+L^4).
\]
Thus \(h_0\) is smaller than M by a fixed power. Let B be the return core on surviving C sites. Each surviving selected slot is a bridge of B.

Call the closed C portion **between** two successive selected edges a gap, including its two adjacent tips, possibly a singleton. Omit gaps meeting Z or having an adjacent selected edge meeting Z, losing \(O(h_0)\). Delete from B all surviving selected bridges for the moment. As in [the count on the surviving pieces](positive_bridge_fans.md#1-a-private-branch-at-almost-every-position), all but \(O(h_0+1)\) gaps are the entire C intersection of their respective new components, and these components are distinct. Indeed if b bridges were deleted from B, the original \(O(h_0+1)\) C pieces become at most \(O(h_0+1)+b\) pieces; the new core components number at least \(b+1\) and each meets C. Only \(O(h_0+1)\) pieces can share a component with another piece.

## 2. A station in the gap

For each such private gap with its component D take also all parts hanging at a single D site outside the return core and outside Z. The resulting set has an incidence to Z. Otherwise its only leaving edges would be the two adjacent marked bridges in the 3-connected completion. Every removed bridge has both ends on C, and only those two can have an endpoint in D. The completion edge has both ends in Z. Thus we may choose a joint v in D having a direct logical edge to Z, or an open part U off the return core with that single joint and actual label incidences. Different gaps give disjoint data off Z. Each chosen U has at least two different labels by 3-connectivity. Use Section 2 of [positive bridge fans](positive_bridge_fans.md#2-arbitrary-lengths-within-the-branches) at every such U. Remove all failures, losing \(O(h_0 L)\) gaps. On success there is an actual passage to one designated label with the one-spare donor construction at v.

When v is on C take it as the gap's station. Otherwise v is on a simple path between surviving C sites, by definition of B. Trim to the consecutive C visits bracketing v. This passage still lies in D, since it cannot use any selected C edge, and the endpoints are both in the private gap. Take one contact as station and the segment from it to v as prefix. The sum of the logical lengths of all chosen prefixes is at most M. Indeed in each gap with a nontrivial prefix replace the corresponding C portion by the **entire** trimmed passage through v. The passages have disjoint closed supports and meet the rest of C only at their ends, so one simple logical circuit contains every prefix. Discard all prefixes longer than G, costing \(O(M/J)\) more gaps.

Concatenate each surviving fixed logical prefix with the branch to the designated label. Keep all physical choices inside its prefix slots. The arms meet C only at their own stations and possibly at their actual labels, and miss every other label internally. The [single-arm test](charged_hub_fan.md#1-an-interval-and-arm-criterion) now holds at every scale \(r\ge G\) with additive error \(O(G)\). Here is a check of the fresh comparison.

* For a direct edge from v the whole arm is a logical path of length at most \(G+1\), and the [path donor](charged_hub_fan.md#5-supplying-the-hypotheses-in-a-genuine-derivation) applies.
* For a private U use the one-spare piece after peeling at most three terminal edges counting the final label edge. Unpack the prefix slots. The full arm prices include the sum of k ordinary raw menus, at most one extra two-terminal menu with at most one internal bivalent and degrees at least two at the terminals, and u unit costs with \(u\le k+G+3\). The zero-extra-term case includes the meeting of the peeled ends. Keep all the indicated nonconstant or one-spare menus as their own copies. With q their total count take \(\ell=\min(q,u)\) and \(m'=\max(3,\lceil(r+u-\ell)/a\rceil)\), a the optimal donor's charged minimum. Insert \(m'\) donor copies and use exactly \(\ell+m'\) unit interfaces in the ring. There is still at most one internal bivalent, so a dyadic is forced through all pieces. The resulting power deficit on the real arm belongs to \([r,\rho r+O(G)]\), as required. Only the menu of the prefix was used, without requiring its true maximum to be small.

## 3. Broad label classes

Order the resulting stations along I. Between successive stations there is at least one selected P slot. Count as tax on such a segment the sum of maxima of slots outside class P. The total tax is \(O(M)\). Discard every station that is an endpoint of an interval of rank length l of tax greater than \(\beta J_0 l/2\), where \(\beta\) is the fixed interval-excess constant for P. At most \(O(M/J_0)\) stations are lost. Take disjoint witness intervals by decreasing length. Their total rank length is \(O(M/J_0)\), and every other endpoint lies within that length of a selected interval of no smaller size, using the individual sizes in the covering. Therefore on every segment between retained stations at **new** rank separation l the available horizontal prices have an interval of excess at least \(\beta J_0 l/2\). Use all P intervals and any fixed prices for the other slots.

Consequently the [frequent-label count](positive_bridge_fans.md#3-only-polylogarithmically-many-frequent-labels) applies with \(J_0\) in place of J. In that proof only this positive segment excess was needed, not adjacency of the tested slots. Each arm still has private support including its prefix, and the chosen logical ear prices and lengths are controlled by the same two-case argument. Remove all stations outside the \(O(L^4)\) frequent labels. Including the costs above, only \(O((1+M^2/J_0^2)L^7)\) original gaps are now without a retained station, smaller than M by a fixed power.

Split I at these frequent labels, retaining one subinterval with at least \(\Omega(m_1/L^4)\) of the original tested slots. Its width H in cumulative minimum prices satisfies
\[
                  H\gtrsim m_1 J/L^4 = mJ M^{-o(1)} .
\]
Shorten at its two ends if necessary to take just surviving station positions as ends. Indeed before this shortening the G-neighborhoods of the stations already cover the coordinate span outside \(o(H)\) length. Each selected slot has coordinate length at most G, and except for slots touching a lost gap or at a boundary, it has a station in each neighboring gap. At most twice the total intervening coordinate length is thereby charged for uncovered tails of covered slots. The missing gaps cost at most
\[
                  O((1+M^2/J_0^2)L^7\,G) = o(H),
\]
and the intervening length is \(O(M+MJ_0)=o(H)\). The loss at the two ends is therefore \(o(H)\). No uniform bound on the size of each intervening logical gap has been used.

The horizontal bill for [charged-arm activation](charged_hub_fan.md#an-adequate-horizontal-bill) is \(O(M)=o(H)\) by the original trimming, and the possible additional bad stations in that test have G-neighborhood of length \(o(H)\). The arm maximum P is again \(O(KM L^{C'})\) by [section pricing](section_prices.md), since every choice of a surviving arm can be closed using its actual label as in the consecutive case. All its labels are outside this subinterval. Now \(H/(hG)=M^{1-o(1)}\), \(h=O(L^4)\), so the [charged-arm exponent](charged_hub_fan.md) gives the stated result.
