# A near-doubling window without a multiplicative detour bound

1 January 2027 UTC. This is an independent use of the [finite-test armed-bin proof](expander_armed_only.md) at the final cycle. The [finite-test expansion transfer](expander_finite_test_rate.md) uses only one sparse link and the cardinality conclusion there. The present variant instead obtains an interval of genuine consecutive cycle lengths. It addresses the exemption at a power endpoint by a second physical cycle.

## 1. A terminal test

Let N be a numerical cutoff through which the strict one-defect tests hold. Consider a simple dyadic-free graph of order at most \(u\le2N\), with h vertices Y deleted. Let the chosen distinct terminals have distance D in one remaining component, with z sites below degree three there **before** deletion. For every fixed \(0<\epsilon<1/10\), suppose
\[
        z+u^{1/2+\epsilon}(1+h)^{1/2-\epsilon}=o(D).              \tag{1}
\]
There is a full interval \([a,b]\) of actual terminal lengths after deletion such that either
\[
     b-2a\ge D/10,\qquad\text{or}\qquad
                    a=D+o(D),\quad b\ge2D-o(D).                 \tag{2}
\]
The estimates are understood as finite-test transfers under the [local inputs](expander_armed_only.md#2-which-price-results-are-actually-used), the [terminal core unit test](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [the site-deficit inequality](../../astra63/site_deficit.md). For the unit test one may use the [effective bare coefficient](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound). No strict multiplicative gain, quantitative circumference power or all-scale packing exponent is needed.

Here are details of the orders and the interval endpoints. Take \(X=u/(1+h)\), \(H=\lceil X^{1/2-\epsilon/2}\rceil\), \(L=\log_2(4+H)\), \(\xi=\epsilon/20\), \(M=\lfloor H^\epsilon\rfloor\). Then
\[
               uH^\xi=o(DH),\qquad
                      (1+h)ML^{1000}=o(D/H).
\]
Indeed \(D\gg u X^{-1/2+\epsilon}\) with a growing ratio, and \(X\to\infty\). These are precisely [the two bin inequalities](../../astra63/near_square_signed.md#2-the-good-bins). Choose nonoverlapping H-level bins of one actual geodesic of length D, paying \(O(z+u/H)\) markings by averaging the cut levels. Keep just the connected part with the indicated geodesic. The good-bin test can demand \(o(H)\) marked sites at uniform tolerance, and order \(V\le (H-1)^{2-\xi}\) **including the folded vertex**. These discards cost \(o(D/H)\) bins. In particular all these orders are \(O(u^{1-\epsilon})=o(N)\) under the actual cutoff. There is no whole-graph comparison in constructing the intervals. Every failed fold opens to a real power path between different Y labels. Their disjoint interiors at each common power give a simple dyadic-free projection of order at most h, strictly below N by (1). This costs \(O(hL)\) additional bins.

The [armed-only calculation §§2–3](expander_armed_only.md#2-which-price-results-are-actually-used) now supplies all but \(o(D/H)\) of the geodesic bins with few internal bivalents in the actual through core after deletion, a positive relative spread, and ordinary price sets \(A_i\) with
\[
    |3A_i-A_i|-1>b_i^{1-\xi},\qquad H-1=\min A_i,\qquad b_i=\max A_i.
\]
For this application the parameter t of that proof is unnecessary. Its counting and ordered spacing use just the two displayed bin inequalities, \(V\le(H-1)^{2-\xi}\), \(z_i=o(H)\) and the strict local tests. The sparse-bin join uses at least a fixed power of H bins per block. The nonsparse armed count uses \(H^{4\xi}=o(M)\). The menu of the retained through core is unchanged by removing parts not used by a terminal route. Its order is at least H, strictly below N, with \(o(H)\) bivalents. The cited unit test gives gcd one for the differences. For this step the effective coefficient can be chosen once **independently** of the test cutoff by its finite search. The [site-deficit bound](../../astra63/site_deficit.md) gives
\[
                         b_i\ge 2(H-1)-o(H).
\]
Here the total deficit is at most three times the low count plus four. This is the only comparison to twice the distance.

In dyadic classes \(B\le b_i<2B\) having at least \(H^{4\xi}\) members, use [nonsparse interpolation](../../astra63/near_square_signed.md#4-the-bins-of-greater-signed-cardinality). Its endpoint losses are \(O(B H^{3\xi})\) per class, uniformly \(o(\sum b_i)\) by the class minimum size. The aggregate geodesic distance in smaller classes is \(O(H^{1+4\xi} L)=o(D)\). In omitted bins and connecting steps fix the original geodesic. With \(P_*\) the sum of b over the used bins, we therefore obtain an actual interval with
\[
                 a\le D+o(P_*),\qquad b\ge P_*-o(P_*),
                 \qquad P_*\ge2D-o(D) .
\]
At \(P_*>3D\) this gives the first alternative of (2), otherwise the second. Every price is realized on one simple terminal path through the original bins. The order qualification is essential. Testing in larger graphs would require its own guard.

## 2. A separate way to close the marked cycle

Suppose we are in the setting of [the finite-test rate](expander_finite_test_rate.md#1-estimate-and-scales), \(2/3<\theta<\gamma<1\). Assume either the bounded request fails with the proposed bound tending arbitrarily slowly to infinity, or the request in \([A,B]=[t^x,t^y]\) fails for fixed \(0<3x<y<1\). Keep exactly the preliminary exceptional deletion and fresh comparison pruning used in [the signed request](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). Do not yet reoptimize the light portions.

In the fresh comparison graph take the old anchors that survive and all old links represented by a surviving transit. Price these edges by their **original** minimum. The resulting component containing the long projected cycle has weighted diameter \(O(t\log(2u))\). Indeed the fresh physical graph has this diameter by expansion, every path between old anchors projects through whole old links, and replacing each cost by its original minimum can only shorten it. Every edge price is \(O(t)\). The projected simple cycle has at least \(c k\) edges with \(k=u/t\gg t\log(2u)\). Use [the two-cycle lemma](phase_route.md#1-a-weighted-graph-lemma) here. Select the resulting cycle of cost w whose doubling window contains a dyadic at relative distance at least \(10^{-6}\) from both endpoints.

In the growing gap case every light stretch of this cycle has **weight** \(O(A^3)\). For clarity this is the last comparison of [the finite light-diameter proof](expander_geodesic_gap.md#5-light-components-and-one-long-path-or-cycle) in its weighted form. A shortest light path between the stretch ends has at most \(100A^2\) steps. Successive visits to the stretch by this path skip at most A in **weight** there, by the simple cycle of that departure or by the retained single edge. These skipped intervals cover the stretch. Thus the total light weight is \(o(w)\), since \(3x<y\) and every heavy price exceeds \(B/2\). In the bounded request every edge is heavy and the same assertion is immediate. The number of anchors on the selected cycle is \(o(w)\).

The initial weight is \(\gg k\) with diverging ratio by the long projected cycle, the same light charge, and the diverging heavy threshold. Both costs in [the ratio proof](phase_route.md) are comparable, so \(w/k\to\infty\) also for the chosen one. All heavy endpoints avoid the preliminary exceptions. Take the actual trimmed chain as in [the single-cycle argument](signed_shift_gap.md#4-a-single-physical-cycle-and-one-distance-measurement), leaving out one closing link of minimum price \(f=O(t)\). The restored graph with the old external labels Y has order at most u and is a literal subgraph of the original X. Before deleting Y the low count on the measured chain is \(o(w)\), and afterwards its terminal distance is exactly \(D=w-f\). Since \(u\gtrsim t^{2+\gamma}\) and \(1+h\le t^{\theta+o(1)}\), we can choose \(\epsilon>0\) so small that \((1/2-\epsilon)(2+\gamma-\theta)>1\). Thus (1) holds.

Closing (2) by f gives a dyadic immediately in its first case, since \(f=o(D)\). In the second it includes \([(1+10^{-6})w,(2-10^{-6})w]\) at large order and hence the chosen power. The closing transit is private. This supplies both arithmetic requests independently of the final ordinary-cardinality argument in the chain proof, without using a signed slope stronger than doubling. It still uses the finite arming analysis.

For the rate under the expanded range \(2x<y\) use [the actual-chain proof](expander_chain_scale.md). That argument does not need a second cycle, whereas here the restriction \(3x<y\) ensured the original cycle and its modification both had negligible light *weight* before any rerouting.
