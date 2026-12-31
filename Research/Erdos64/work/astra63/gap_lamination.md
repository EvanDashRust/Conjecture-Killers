# Shortcuts forced by a large ordinary price gap

31 December 2026 UTC. This combines [the held-link calculation](held_links.md) with [thinness on a fixed terminal route](fan_thinness.md) and the minimum bills in [Vivian 654 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/95b3b9ae/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-654.md). It requires neither ambient isometry of a punctured cycle nor simultaneous use of all proposed shortcuts.

## 1. A finite threshold at a rigid opening

Use an ordinary derivation strictly below the one-defect minimum. Let M be its maximum opened logical circumference, w the consecutive width at its initial raw, n its physical order and h an upper bound on its full binary height as in [the physical minimum test](physical_width_minimum.md). Fix \(0<\eta<1/2\). Use sufficiently large absolute constants depending on \(\eta\) in
\[
  U=C_\eta(1+w+M^{1/2+\eta}),\qquad
  V=C'_\eta(1+w+M^{1/2+\eta}+\min(h,\log(2+n))).
\]
They may be taken integral with \(U\le V\), by rounding up. Then at every opening, a logical terminal route of length m has true minimum cost in \([m,m+V]\). This is (5) of the cited pass, using the [sparse-distance upgrade](ViseRestart62.md#1-main-result-at-2fe42215). Also a geodesic subpath of an actual terminal route after deleting the rest has every site within logical distance U in the opening of the deleted sites or its own ends, by [thinness](fan_thinness.md). Both logical distances and logical path lengths here exclude the marker.

Consider a gap G between consecutive elements of the original raw terminal menu. If \(G>10^8 V\), there is a rigid opening and a logical terminal path P of length \(m\le C(M+w+1)\) with the following properties, taking \(g\ge G-V\) integral and \(r=6U\).

1. No terminal path in that opening saves from 1 through \(g-1\) logical steps relative to P.
2. Every r-edge section of P has a tip of an open P-ear of logical length at most r, with span at least g more than that length.
3. There are at least \(\sqrt{g/(10^6r)}\) such ears with disjoint open interiors and all tips mutually more than \(10r\) apart on P. More precisely any maximal family satisfying those separation and privacy conditions reaches that size.
4. Remove at most \(2\lceil 10(m+1)/g\rceil^4\) from such a family and no two remaining spans have interlacing ends.

The additive reduction from G to g is only paid once, even in an arbitrarily deep derivation. Item 3 still holds when a short ear might have gone to a site receiving arbitrarily many other ears.

## 2. Local geodesicity at the first upper route

Descend until one reaches an occurrence with a gap \(G'\ge G\) and no child raw having any gap that large. One can, for example, always keep the largest gap seen and descend to a child at or above it if possible. At that occurrence put \(\alpha<\beta\) for the two actual prices at this gap. On a single logical route all slot and raw choices are independent and the price moves from minimum to maximum by changing one raw price at a time through its sorted entries. Each change is smaller than \(G'\). Therefore all prices on each one route are on **one** side of the gap. Both sides occur on the full menu.

The opening cannot be parallel: both alternatives would have minimum at most \(1+V\). In the rigid opening take a route P with **fewest logical edges among all upper routes**. Write m for that edge count. Its minimum is at least \(\beta\), so \(m\ge\beta-V\). Every lower route has logical length at most \(\alpha\). This proves item 1 for \(g=G'-V\). The bound on m is [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw).

Take any r-edge section X. Let F consist of the remaining P vertices, excluding the X ends. A shorter path between those ends in the graph off F would save at most r, contrary to item 1. Thus X is geodesic off F. Its middle h has distance \(3U\) along X to both ends. Since F is covered by at most two paths, the thinness bound gives a path of length at most U from h to F or an X end. It must hit F, since otherwise it would contradict the geodesic property. Stop at the first F hit. At the last X site x before this hit, the X-distance to h is at most U, also by geodesicity. The remaining ear has length at most U and span greater than \(2U\). This proves item 2 by item 1. Items 3 and 4 follow from [the finite rerouting argument](held_links.md#2-a-gap-and-a-family-of-short-links).

## 3. Which layouts still matter

For example suppose
\[
                  G/\max(V,(M^8 U)^{1/9})\to\infty .
\]
Then \(w=o(M)\) along such a sequence: indeed \(G'\le m+V\), \(m=O(M+w+1)\), and \(w\le V\). Thus \(m=O(M)\) and \(g^9/(rm^8)\to\infty\). By [the nested consequence](held_links.md#3-few-disjoint-interlacings), one point of P must see at least
\[
                       \Omega\left(\frac G M\sqrt{G/U}\right)
\]
different nested short ears across it. Two bins of diameter at most \(g/10\) have at least \(\Omega((G/M)^2\sqrt{G/U})\) such ears between them. Each such ear has **logical** length \(O(U)\) and physical minimum at most \(O(V)\) by the arbitrary-path version of the minimum bill. A bound on its maximum price has not been assumed.

The short links here supply a necessary configuration for a large gap. They do not give a terminal path visiting all the nested links. The generator estimates alone are insufficient, as illustrated by [the distinction between global and conditioned isometry](isometric_gaps.md). A way of using the full stars on the separated intervals, or another means of extracting a small strict saving, is still needed.
