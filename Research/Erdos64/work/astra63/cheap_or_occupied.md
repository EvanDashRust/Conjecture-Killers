# The two ends either use the rail or have uniformly cheap supports

30 December 2026 UTC. This addresses all lengths in [the far-prefix reduction](far_prefixes.md). A direct nonbare slot at the first inner site is used with its actual one-step approach. It is never rounded to a power.

## 1. Scope and result

Work at the common stopping section, with d and \(V_j=2^{(\log_2 d)^{10^{-j}}}\) of [the two-end selection](far_prefixes.md#3-selecting-both-ends). Use the resulting matched records with a designated option at each end, and the full common label set H of size \(O(m/V_{30})\). One option at either tip gives a genuine power to H, with the allowed possible visit to the opposite tip. The other case gives a bare edge to a site with a direct nonbare slot to H. In that case the original edge is fixed when using the two prices of that slot differing by one. Reaching a label on A counts as reaching an **occupied** label. Discard any use of an exterior contact outside a nonzero stopping domain at the bounded cost in [long bare stations](long_bare_stations.md).

Keep the connected open support per record of [the exterior comparison](cross_power_receivers.md#7-impact-on-the-narrow-stopping-case), consisting of the open return between the two tips plus its two private prefix regions, with the indicated slots. It meets neither A nor H in its open vertices, and different records are private there. It is permitted to enlarge this connected support within the original domain, provided these disjointness conditions, including whole-slot privacy, persist. Include the indicated tip and label incidences, with no direct edge between contacts. Exclude protected slots and other permanent damage. All statements below are on **one simultaneous family** of such supports.

Except for \(o(m/V_{41})\) records, at least one of the following holds.

* One of the two designated options uses a label on A.
* **Every** proper passage through the support, with distinct ends in the two tips and the exterior labels, costs less than \(2V_{39}\). This includes the original bare return. Each simple path in the open part of the return core on those contacts has length \(O(V_{39}^2)\).

In particular this is an upper bound at a selected subpower scale even on regions of unbounded order and degree. It does not include passages that reach another occupied site. The same estimate applies if we first choose any admissible pair of exterior options fitting the specified private supports. Hence all but the indicated small number of expensive records require at least one end with **no** such exterior option inside those supports.

## 2. Which prices suffice

For the proof restrict to records with both options exterior. Forget on-rail labels in these tests. Write \(T=V_{39}\). For each record let L be the greatest proper price from either start to an exterior label in this support. Include all such genuine paths, with ends disjoint from their own interiors. All x,t prices are at most \(2L\) by a first-hit approach from an exterior label inside the open connected graph. Likewise an exterior-label pair price is at most \(2L\) by approaching from one tip. Different physical paths can be used in these estimates. A path through slots projects to a simple logical passage because its endpoints are logical and the slots have private interiors. There is no restriction to the previously designated power prices.

We count the records with \(L\ge T\), taking the tip attaining L as the start. If its designated option is a power P, we have \(P\le3L\) by [the extra-tip argument](cross_power_receivers.md#5-meaning-at-a-bank-of-long-bare-returns). The rung may be short. In this application the actual old **span is at least** \(d\gg T\), independently of the rung price. Between tips on one unprotected section actual length dominates logical span.

Use [the full projection proof](cross_power_receivers.md#6-finishing-even-when-the-power-must-use-the-opposite-tip) unchanged. It required a proper path of score at least a fixed fraction of \(\max(T,P)\), a positive alternative to the power label avoiding the extra visit, a link between the two labels when different, and spacing of at least T or an intervening protected break. We have each of these. The result costs
\[
                       O(|H|\log(2n)+nT^{-10^{-8}}\log^2(2n)).
\]
It is immaterial which option was available at the other end.

Suppose instead the selected option uses an initial edge and a nonbare slot. It gives one pair of prices differing by one from x at a fixed exterior label u, with no other A visit. Both prices are at most L. On a dyadic class \(D\le L<2D\), use [the robust comparison](cross_power_receivers.md#3-the-physical-comparison) with these as the first paths, and the maximizing path to its actual label v as second path. When needed the u,v connection runs within the same open support. As before the three types of paths can overlap on a single record. One insertion pays at least D while the other insertions may have arbitrary positive costs. This gives the opposing orders and noncrossing heavy pairs at bin diameter \(D/128\). The only change in the physical projection after sampling is to keep **one actual unit change** at one of the two x,u arms joined at a label, fixing any option on the other. These private links have prices at most \(4D\). The [adjustable projection](adjustable_projection.md) costs \(O(t' D^{7/9}\log^{14/3}(2D))\) on \(t'\) selected bins. Hence the same expectation argument and sum over multiplicities and price classes cost
\[
                   O(|H|\log(2n)+nT^{-2/9}\log^7(2n)).
\]

Both costs are \(o(m/V_{41})\) since \(n\le m\log^{O(1)}(2m)\). This proves the proper-price assertion.

## 3. Path length in the relevant core

Take the union of all proper physical passages on these contacts in one cheap record. Its open part is connected. To see this, join the interiors of two such passages by a shortest path in the connected open support if disjoint. The join lies in a proper passage, using a tail to a different contact on either side. We bound the longest simple path in that open part. Use the block tree of the connected open core, and as anchors use all its neighbors of contacts. Each edge of the core is on a passage between anchors linked to different contacts. A path between any two distinct anchors has length at most \(4T\). If their labels can be taken different, append the two incidences. If they both see only the same label, approach at first hit from a different label, and bound both tails by the two resulting proper passages. This argument uses actual contacts, including x and t.

For any prescribed path in this open core, consider its chain of blocks. A leaf block of the open core contains an anchor away from its joint, by the property of each edge. Thus the two outer blocks of a nontrivial chain can be approached from anchors on their outer sides. Take an anchor off the inward joint or follow an outward branch to a leaf. In a single block use two distinct anchor positions or entries, which exist because its edges lie on anchor paths. Take the maximum through passage between the chosen two positions in each block. These lengths sum to at most \(4T\), since all their choices are simultaneous on an anchor path. A block of through maximum p has simple path length \(O(p^2)\) by two disjoint approaches to any cycle and the [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits), with a bridge counted directly. Summing proves the claim. A singleton open core is immediate.
