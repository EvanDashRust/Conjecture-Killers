# Charging the original rail and the replacement rail separately

31 December 2026 UTC. This concerns the [adaptive fold](adaptive_folds.md) at the remaining [unpowered entrance](wide_unpowered.md). It uses two tests on different actual paths. In particular the original test keeps the power at a P contact even if a replacement later omits that position.

## 1. Consequences at bounded quadratic logical order

Assume the two-slot obstruction with one maximum at least \(D-o(M)\) and the other at least a fixed positive fraction of M, and assume \(n=O(M^2)\) in logical order. Put \(K_*=k\) or \(K_*=\sum k_j\) as in [wide unpowered](wide_unpowered.md), \(R_*=M/(K_*+1)\). With
\[
                      H=2^{\lfloor\eta R_*^{1/4}\rfloor}
\]
for sufficiently small fixed \(\eta>0\), a linear family of the following kind is necessary.

Each W has the [wide unpowered properties](wide_unpowered.md#1-scope), including an assigned x with no proper power to **any** contact. It has no proper P power anywhere and the failed fold through y. Denote by b the maximum of all its proper prices including those touching y. On a linear subfamily one of these assertions holds:

* \(b>H/5\), requiring total physical order \(\Omega(MH)\).
* The full adaptive fold is safe and has **at least three** unmerged local contacts.
* The full adaptive fold is safe with exactly two unmerged local contacts \(x,u\), and all proper powers through W between y and P have **one and the same price Q and one and the same P contact u**. The two u incidences are both active with this price. Every pair of these power paths intersects internally, even for the two tests forced by separately omitting one of those incidences.

The second case has an additional numerical restriction in §3 below, and the third has the ordinary body of [inactive incidence folding](inactive_incidence_fold.md). This conclusion is about the two retained local sites, not all repeated old exterior labels. A power route visiting another local contact internally does not count.

## 2. The simultaneous data

Use the original assignment, up to four distinct sites per W, and the two paths P and \(P'\) in [wide unpowered §§2–4](wide_unpowered.md#2-discarding-the-short-active-records). For this argument take all the losses vanishing, in particular the active cutoff slowly diverging in both cases and the packing cutoff slowly diverging in the service test. Consider the active no-proper failed-fold family **before** requiring an unpowered x or discarding its stations inside replacements. This list has at most \(O(M)\) records. After \(o(M)\) losses its entries have the following properties simultaneously:

1. \(b_W\to\infty,\ a_W=o(b_W)\) and from each assigned site to each other fixed P contact the count of proper prices is \(o(b_W)\). The same count holds on any designated subfamily since the global dense-return test was made before requiring the absence of powers. The common sparse contact set S can be chosen for this entire list. Each W has at most four other P contacts and has \(\Omega(b_W)\) sites adjacent to \(S\cup\{y\}\). This follows exactly by [proper counting in the sparse-set calculation](common_receiver_pressure.md#4-the-incidence-charge), with bin summation in the short case.
2. \(b=o(M)\) uniformly by [the quadratic-order obstruction](macro_hub_volume.md). To check this use, a contrary linear family with \(b=\Omega(M)\) can be restricted to one fixed packing bound by [pooled powers §2](pooled_power_budget.md#2-proof). If \(b_W=\Omega(M)\), [the second pressure argument](second_pressure_step.md) uses only the no-proper condition on P powers, the sparse x-to-P counts and that packing bound. It does not use absence of y powers **at x**. If \(b_W=o(M)\), the long path in [macro hub volume §2](macro_hub_volume.md#2-the-long-internal-path) likewise needs only a large price, transferring its old contact to the assigned x by first hit. Thus both arguments apply here before selecting a particular unpowered site.
3. Run the adaptive fold at the stated threshold using \(K_0=S\cup\{y\}\) and any one assigned site as its designated entrance outside this set. No additional P-power hitting set is needed for this list. The assertion on unmerged local powers holds automatically. The discarded fraction of components can be made arbitrarily small by making \(\eta\) small. All contacts ever placed on one of the four lists together number \(o(M)\). Thus even when retaining **all** the old assignments, only \(o(M)\) positions lie in any of these lists. Discard records carrying any such assigned position. All remaining assigned positions of W belong to its final unmerged U. For \(b\le H/5\) the complete merger is safe, as in [adaptive folds §3](adaptive_folds.md#3-a-long-path-or-a-dense-menu-to-the-sparse-set). Its merged site is full; at least two local contacts have degree one or two.

Keep the adaptive exceptional records separate, at most \(\epsilon M\) sites for arbitrarily small fixed \(\epsilon>0\) chosen in advance. The proper-power and exact replacements do not need these records to provide an offer.

## 3. Two separate counts

For a retained W let h be the number of its assigned positions **remaining** on \(P'\). At each old P contact with a proper power to y, consider the possible distinct pairs (contact, power). On each path separately form the positive and negative images \(i+Q,\ i-Q\) at the current coordinates. **Within W** count the distinct positive and negative coordinates separately and add their counts. If there is a formal marker, count on the two real portions separately.

* Write A for the count on P, using any at most 16 different pairs at any contacts of W, taken to maximize the count.
* Write B for the count on \(P'\), using any at most 16 pairs at the h retained assigned positions, again maximizing. Positions removed from P have no role here. An arm using its own W never visits another assigned position internally.

The cap 16 in these definitions is purely for the arithmetic. Every W has at least one pair by [the two-arm test](residual_hub_returns.md#2-distinguishing-the-two-folds), so \(A\ge2\). On P apply the image count with a dyadic shift larger than twice every price, still \(o(M)\), chosen among a diverging number of options. Each selected group of at most 16 witnesses disallows only a bounded number of shifts by collisions of its own opposite signs. Thus only \(o(M)\) groups need be dropped. Across groups every two-witness comparison is physical. We obtain, writing m for the number of sites of P,
\[
                             \sum A\le m+o(M).                    \tag{1}
\]
This applies even if a chosen pair's contact is an assigned site of another component; the two open interiors are different and any equal powers there would close a genuine doubled power.

On \(P'\) do the same test with an independent shift. The other assignments and the covered parts have at least three halves as many images as the number of positions by [the final image test](unavoidable_hub_fold.md#6-images-on-the-final-path), up to \(o(M)\) and the adaptive exceptions. Repeated origins in that proof give distinct powers and hence both images separately. No conflict can arise between one of the W retained here and an installed record because they come from different components and the W arms touch \(P'\) only at their assigned origins. Therefore
\[
                  \sum(3h/2-B)\ge m/2-O(\epsilon M)-o(M).         \tag{2}
\]
The length change from P to \(P'\) was \(o(M)\).

By (1) and (2), a linear subfamily satisfies
\[
                                A+2B\le 3h .                    \tag{3}
\]
Indeed every violation gives \(3h/2-B\le A/2-1/2\) by integrality. There are \(\Omega(M)\) terms in (2), since \(m=\Theta(M)\) and \(3h/2\le6\); the gap of one half on each of all but \(o(M)\) terms would contradict (1)–(2) on taking \(\epsilon\) small. In applying this argument one may choose \(\epsilon\) below a fixed small multiple of the limiting lower ratio \(m/M\) before selecting the adaptive threshold.

At such a W at least one retained assignment x lacks a proper power to y. Otherwise \(B\ge h+1\) by [the four-offer test](unpowered_assignment.md#2-the-cost-of-four-possible-conflicts) for positive h, and \(A\ge h+1\) as well. For h zero (3) is impossible. This proves the additional restriction, also in the case \(|U|\ge3\). The adaptive choice originally protected only one particular site, but every assignment in h remains outside the chosen list. The newly chosen unpowered x is therefore legitimate in all uses. The dense-menu calculation for a safe adaptive fold can be made at this x, since all its proper P returns have \(o(b_W)\) distinct prices.

## 4. Two unmerged contacts

Suppose \(|U|=2\) and \(b\le H/5\). By [the inactive-edge fold](inactive_incidence_fold.md#2-the-fully-safe-two-local-contact-case), every proper power from y ends at the other contact u, which has exactly two physical incidences, both active. If it had two different prices, then \(A\ge4\). If \(h=1\) this contradicts (3). If \(h=2\) both contacts were retained, so \(B\ge4\) as well, again impossible. Thus there is just one such price. Two such paths with disjoint interiors would make a true cycle of twice that power, while omission of either boundary incidence still forces a path using the other one. This proves §1. The linear subfamily can be required to have one fixed bound on the packing of y-to-P powers by the one-sign count.

The two tests concern different actual rails. In particular (3) does not charge a single physical traversal twice in one path or add the two menus.
