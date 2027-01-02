# Protecting a bounded residue choice through the whole edit

2 January 2027 UTC. The [near-price activation](activation_band.md) can use an arbitrarily small fixed exponent on the number of newly introduced edges. We use its bounded network **once**. A specified edge in that network protects a whole set of consecutive correction prices until the last step in [the coarse edit](edit_prices.md). This permits bounded gcd, including a different gcd in every private window.

## 1. Asymmetric activation

Take X and the original path test of [activation at a polynomial price](activation_band.md#1-result-and-dependencies). At length m assume its stated input estimates \(1+z+\tau_s=o(m)\), \(R,T=m^{o(1)}\). Fix \(h\ge1,\ 0<\eta<1/4,\ \nu>0\). We can require the activated path P' in that result to satisfy, at all h changes in the single private network,
\[
        \boxed{\quad
               |E(P)-E(P')|\le\eta m,\qquad
               |E(P')-E(P)|\le m^\nu .
                         \quad}                                  \tag{1}
\]
Every edge count is undirected. The same statement holds on a cycle by opening at a prescribed edge and restoring it.

Here are the transfer details. Use price-band parameter \(\eta'=\eta/4\) in the original proof. It suffices to check its use of a denial under the extra restriction of at most \(m^\nu\) new edges. Indeed this and the price-band lower bound imply the first inequality of (1) for large m, reducing \(\nu\) below \(1/2\) if needed.

* In [the localized wave](shared_anchor_local.md#2-the-localized-wave) immediate adjustment changes a bounded number of edges. In [the sparse loss off P](activation_parity.md#2-a-sparse-loss-off-the-path) a collision of starts close on P and attached to the same forbidden group uses only edges of that **one** group. Stop at the first time any group receives more than \(1+1/\eta'\) offers, or at the earlier first close pair. Each group at that time has cost \(O_{\eta'}(R)\), since it starts with one original forbidden site and each new offer attaches to just one group. The number of all groups does not enter the new-edge count. Thus the same expansion toward available ears holds.
* In [the screening argument](activation_screen.md#2-keep-the-original-matchings), put \(D=\lceil1000(T+R+1)\rceil\). Only links through D are needed as exits, and through \(2D\) in the rank test, including comparisons via a meeting of two exits. In [open-support separation](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports) prove separation only through \(20D\) by the same proof, adding at most \(22D\) new edges. The old-bin span \(d=\eta' m/100\) remains unchanged. The order, same-rail and opposite-rail reversals, four-link test and [two-direction test](shared_anchor_return.md#1-one-alternative-per-outside-bin) now use only \(O(D)\) new edges each. All deny a path in the smaller price band. A link through \(2D\) still meets at most one matched open support. The projection of a walk uses only the short-leg rank bounds for walks through D before first exit, never a rank inequality for a longer link. Thus the repeated destinations and the shortest interval selection apply at this allowance.
* In [the multiset division](activation_bins.md#1-uniform-counts-and-order-of-choices) take all the finitely many exponent ranges sufficiently small that \(10\delta<\nu\) for every candidate \(\delta\). Geometrically decreasing them from such a smaller first range preserves their number and all strict ratios. The expansion constants, number of steps in a tuple, and constants in the successive coordinate thinnings are fixed before this choice. The proof may reserve many unused options. Only the chosen links count as part of the resulting path.
* For [the last change at a departure](activation_band.md#2-a-departure-with-a-reserve) use its exclusion only at a path with \(O_K((1+m^{2\delta})D)\) new edges, both in the one-primary test and at the final lift. The [landing operation](shared_anchor_landing.md#1-two-pieces-on-the-new-path) adds at most two active ears and one backup. Where the opposite B interval was absent, the intervening B portion now used between matched tips consists of **old P edges**. Thus the extra new-edge cost against P is \(O(D)\) in either case. The one-primary test meets this allowance. In [the final assignment](activation_band.md#5-lift-once-then-use-the-reserve) there are \(O_K(1+m^\delta)\) requests, each costing through D, and all other portions are original edges. Thus the final lift also meets the allowance. This verifies the last use of the denial.

All these costs are below \(m^\nu\) eventually, with h fixed. This proves (1).

## 2. Keeping the correction until the final cycle

Work in a simple 2-connected dyadic-free X with the inputs of §1 and [the price-window proof](edit_prices.md#1-a-test-on-a-cycle), at a cycle of length M polynomial in n. The same applies in a connected host with the usual strict \(n\le2N\) comparison and subpower original low count, by restricting to the block of the cycle. Its low count is at most \(z+4\) by [the one-joint charge](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). Its short-span codimension is at most the original one by projecting cycles to this block, and bisection restricts since every simple path between its vertices lies in it. A later cycle containing a specified edge of the block is still there.

Use (1) with \(h=g\), any fixed positive integer, \(\eta=1/100\), and with \(\nu\) small enough for the bounds below. The resulting cycle has length between \(0.99M\) and \(M+M^\nu\). Its traversal of the bounded private open network U can be replaced between the same two true contacts to give at least g consecutive prices. Pick any edge incident with an open site of U on this cycle. Require this edge in **every subsequent shortening**. A current cycle of length at least \(M/3\) cannot lie entirely in U and its two contacts. It must traverse U between both contacts, exactly once. Thus even if it now uses a different route there, the correction choices remain legal. If its present crossing price is a and its available interval is \(c,\ldots,c+g-1\), the possible length changes include
\[
                      c-a,\ldots,c-a+g-1 .
\]
These are \(O_g(1)\) in absolute value. There is no need to keep the edge after the final substitution.

For a family of disjoint windows of the **original** cycle with private options as in the price-window proof, apply the intact-window count against that original cycle. The new edges since the start number at most \(M^\nu\) plus the later edit insertions. Discard also the windows whose options including old parts meet U or its two contacts. This costs \(O_g(1)\) whole windows since their open supports are disjoint and each shared endpoint occurs at most twice. The retained options are now independent even of the final correction.

## 3. A private window of any bounded gcd

In [the original private test](edit_prices.md#1-a-test-on-a-cycle), replace the condition \(\gcd(A_i)=1\) by
\[
                             1\le\gcd(A_i)\le g ,              \tag{2}
\]
allowing a different divisor at every window. Keep the other hypotheses, in particular the assumption that each old option is longest and the individual excess cardinality. Then the same strict upper bound \(0.7M\) on total covered length holds.

Use §2 before the coarse edits, with \(\nu<\chi\). Take the same dyadic D through \(4M/5\), edit cap \(G=\lceil M n^{-2\chi}\rceil\) and first stop \(m\le D+3G\), always preserving the specified edge. The initial length exceeds the stop threshold and is at most \((1+o(1))M\). Thus the [tunable edit](edit_target.md#1-a-tunable-edit) still applies with ratio at least \((1-o(1)) M n^{-7\chi}\), and with \(G\) fixed through this stage. In the borderline lower-length check \(M\ge n^{12\chi}\) gives \(M^{1/3-\chi} n^{-2\chi}\to\infty\) for \(\chi<1/12\). We obtain
\[
        2G<m-D\le3G,\qquad |E(C_{\rm last})-E(C)|=O(n^{7\chi}),
\]
where C is the original unmodified cycle, and \(\nu<\chi\) also pays the initial activation. Compared to C the number of original edges missing is exactly \(M-m+|E(C_{\rm last})-E(C)|\), including every change made at the start.

If the covered length was at least \(0.7M\), the intact-window argument leaves at least \(M/11\) edges of full windows, after clearing U and both contacts as well. Indeed all further partial-window, intersection and reserve losses together cost \(O_g(n^{7\chi}M n^{-10\chi})=o(M)\). The total excess of the surviving menus is at least \(M n^{-\chi}/11\). One class of common gcd d contributes at least \(M n^{-\chi}/(11g)\). Keep only that class for substitution. Let K be its total excess, W its summed maximum savings, \(H_*\) its greatest individual saving. The normalized sets \(A_i/d\) have common gcd one individually. [Uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) after multiplying back by d gives every multiple of d from loss
\[
                         12H_*W/(dK)=O_g(M n^{-9\chi})=o(G)
\]
to W minus this loss. Here \(W\ge K\gg G\). Select a reserve change u in §2 with \(d\mid m-D+u\). The indicated multiple is attainable, since \(u=O_g(1)\). The final length is \(m+u-(m-D+u)=D\), a genuine simple cycle. This proves the assertion.

In the [one-path and cheap-return version](edit_prices.md#2-one-path-with-a-cheap-return) it therefore suffices that the **difference gcd** of each window menu is positive and through g. This is invariant under taking longest options and reflecting. The initial near-price change of §2 is made on the cycle **after** selecting an interval, removing interfering windows and maximizing all remaining private options. No earlier price placement of the reserve is needed.

## 4. Private windows mixed with repeated labels

In [the mixed savings test](mixed_savings.md#1-setup) keep the physical and cost hypotheses and replace the private-window unit condition by (2) on differences. Keep the two unit-separated choices **unchanged at each arm**. The same impossibility holds using §1 in the ambient X.

Close by splitting the cheap return as there and maximize the private windows. This gives the cycle of length \(H/P^2\le M\le H P^{o(1)}\). Use §2 now with \(M^\nu\le P\), possible since \(P=H^\xi\) at fixed \(\xi>0\). At every [stopping distance](mixed_savings.md#2-three-stopping-distances) require the chosen edge retained. The stopping distances and dyadic are still computed from M. At the first stage take the tunable edit exponent small enough that \((M+P)^{\nu'}\le P/2\), allowing the slightly larger initial length. The total new-edge costs against the original cycle are as there up to fixed factors, including the initial P. Thus at the first stop at least \(0.39M\) edges are in intact windows, even after discarding the \(O_g(1)\) private windows meeting the reserve or its ends.

In the private case at the last stop the excess of one class of common gcd is at least \(0.17 M/(g P^{7B})\). Removing other classes from the test gives the endpoint loss of §3 bounded by
\[
                     O_g\big((H/P^{180B-o(1)}) P^{7B}\big)
                                               =o(G_{10B}) .
\]
Total width dominates \(G_{10B}\) by a diverging factor. Correct the residue with U as in §3. The arm case uses the old proofs exactly, **without** changing the reserve at the final substitution. In particular the arm losses from all newly occupied sites or labels in the first comparison are at most
\[
                    O(P^{151})(1+H/P^{10^9}) .
\]
Already on the original cycle all open arms and labels avoided its sites, except for the indicated starting positions. Only a visit on the current cycle matters when the reserve is no longer used. Neither the same-label changes nor the [integer batches](colored_savings.md) need new modular conditions. This proves the mixed assertion.

## 5. Which transitions can therefore be counted in the clocks

Use the hypotheses of [the one-path clock](timed_focus.md) with the activation input of §1 for polynomial cycles in the ambient X. In particular the geometric edits and §1 are applied in X even for a linkage in a subgraph G. Keep \(p,B,L,q,K_0,W\) there, the same \(r_0=p^{o(1)}\) for the initial arm packing and all first-hit tests. Allow r through \(O(L^{1/3})\), at least \(10r_0^2\), as in [the longer transition calculation](timed_hanging.md#2-excluding-all-inexpensive-adjusted-connections-between-ordinary-tips). All costs count true edges.

Add these ordinary active records on one length-L time interval I.

* For different rails at two fixed tips, take any family of at least two different prices through r on simple paths internal off all rails, all sites inside I, with positive difference gcd through g.
* On one rail use any family between two fixed tips through r with the same price condition. As for a loop in [the original update](timed_linkage.md#2-time-intervals-rails-and-local-connections), the replaced portion is through r and wholly inside I. Each alternative is simple, avoids every other rail and meets the old rail only on that portion. In particular one can use paths internally off all rails, in which case the old span bound follows from minimality.

The old crossing record for a different-rail pair remains available separately. A new active family is used in the matching with the old internal weight \(\min(x_i,x_j)\), and \(x_i\) on a loop. On a matched choice install just **one** of its paths, using its reverse in the opposite direction of a swap, and serve the indicated nonidle mass as in the old active update. This does not require a simultaneous use of its different prices. Any one candidate path is available on that individual trajectory with the same two tips.

All ordinary transitions and arms from the original clock are still present. Thus the cover, the bounds on squared weights and the weighted lengths hold exactly as there. The growth test needs only the old activations, and the integrations charge a new active record only when the level is below its internal weight. The price increase bound in the total length calculation concerns only the realized path of cost through r. A later move cannot intersect any other candidate of this record, since its open sites have durations wholly inside this I. A replacement using sites of its own old portion has both flanks clear and encounters no other part of that trajectory. The new records do not use auxiliary vertices, so the remembered-visit and recorded-ear test is unchanged.

Here is the full new private price check in [the closing step](timed_focus.md#6-one-vertex-on-each-retained-trajectory-test). For a retained trajectory of length at least \(H/p\), ignore additionally windows whose physical length is below \(W/p^{10}\). This costs \(O(H/p^{10})=o(H/p)\), since there are at most \(H/W\) full time windows. In a remaining window of length l with a quarter of its length first-type served, take one such record per served block. Their number is at least \(l/(16K_0L)\), with \(K_0L=L^3=p^{3B+o(1)}\).

* If at least half are actual active updates, keep \(\lceil l/p^{4B}\rceil\) of them. These are independent portions. Use the sum of their price lists, fixing all other realized parts. Its excess cardinality is at least their number by the ordinary sumset inequality in the integers. Its difference gcd divides each contributing difference gcd, so is positive and at most g. The maximum cost is at most \(l+r\lceil l/p^{4B}\rceil=(1+o(1))l\). Indeed \(l\ge W/p^{10}\gg p^{4B}\) and \(r=O(p^{B/3})\).
* Otherwise use just the recorded ears of the original proof, each still with a unit pair and price through \(r_0\). The [distinct-tip count](edit_prices.md#3-private-ears-are-enough) gives the required excess with room, because the number of ear prices is \(p^{o(1)}\). These paths cost at most \(l p^{o(1)}\). There is no need to use the ears simultaneously with the ordinary marked changes.

Thus in both cases the excess is at least \(l/p^{6B}\). The private families avoid the other windows and the recorded disabled arms there by the same actual time and owner rules. In particular a disabled rail site straddling a window cannot lie on a new alternative that is confined to one short interval and otherwise avoids the rails. The remaining arm-window charges and the loss at raw straddlers are unchanged. Section 4 applies, so the full conclusion of the one-path clock is retained.

At a localized exclusion as in [the long-gate arm proof](timed_hanging.md#2-excluding-all-inexpensive-adjusted-connections-between-ordinary-tips), this permits ruling out **all** such ordinary active records. Consequently each remaining individual allowed price list at the indicated fixed pair is exact or has difference gcd greater than g. In either case no signed sum of any number of differences at that pair has absolute value from one through g. This is a numerical assertion about one pair, not a common modulus across different pairs. The reserve size g is fixed before the thresholds.

[Controls](shared_edit_reserve_check.py) and [receipt](shared_edit_reserve_check.txt) check the activation and edit exponents, the lost-window bills, and the final residue correction on finite sums of actual menus.
