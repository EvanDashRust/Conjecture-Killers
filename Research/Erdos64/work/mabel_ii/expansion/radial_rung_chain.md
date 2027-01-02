# Ordered rungs tested as a new physical chain

2 January 2027 UTC. The [changing-entry proof](../../astra63/apex_end_banks.md) uses small comparison orders for its large minimum case. Here the ordered rows themselves form a much longer path, permitting [the long-chain test](radial_long_chain.md) there. A bound on the **number of disjoint paths** replaces the order restriction. In particular the same proof covers a single genuine deleted vertex of unrestricted degree.

## 1. The local result

Fix \(0<\epsilon<1/100,\ C\ge2\) and \(0<\eta<\epsilon/100\). Work in a simple dyadic-free graph of order \(V<N\), under the strict one-defect comparison. Remove one vertex y and call the remaining graph F. Require two distinct connected terminals in F with minimum price a and maximum b. Take the same inputs as [the long-chain proof](radial_long_chain.md) and [the one-apex proof](moment_apex.md), together with the [positive addition lemma](../../astra63/mode_reserve.md#2-common-modulus-reduction). For a parameter \(H\to\infty\) assume
\[
 \begin{gathered}
       H/2\le a\le b\le H^2,\quad V\le H^C,\quad
       z=o(H),\qquad T=\lceil H^{1-\epsilon}\rceil,\\
                  P_T(F)\le H^{1-\epsilon} .                    \tag{1}
 \end{gathered}
\]
Here z counts vertices other than y of degree below three **before** deleting y. \(P_T(F)\) counts a largest packing of vertex-disjoint simple paths of at least T vertices in F, with arbitrary ends. We may use the component of the prescribed pair alone. Write A for its genuine terminal prices in F.

The following are valid at these parameters.

1. \(b-a\gtrsim b\) and \(1\le g=\gcd(A-A)<2000\).
2. At \(|3A-A|-1\le b^{1-\eta}\), all three assertions of [the end-access result](../../astra63/apex_end_banks.md#1-data-and-conclusions) hold, with the original price bounds. In particular the correcting progression on the indicated approach uses increments of size at most \(bL^{510}\), with \(L=\lceil\log_2(4+V)\rceil\).

The logarithm is comparable to \(\ln(2b)\) at fixed C. The estimate is used only for true local comparisons below N. There is no assumption of a bounded relation between the degree of y and b.

## 2. Two permissible versions of the chain test

We record explicitly the forms of [the long-chain contradiction](radial_long_chain.md#1-chain-statement) needed here.

**A direct supply of offers.** In its proof a piece is already handled if on some transit of length w it supplies at least \(0.92w\) power arms as in §2 of that proof. It need not satisfy the inequality on \(|3K-K|\). Consequently, under the other hypotheses, some piece must have all three properties
\[
     |3K_i-K_i|-1>b_i^{1-\xi},\qquad 1\le g_i<2000,\qquad
                                      b_i-a_i\ge c_0 b_i,         \tag{2}
\]
using the desired fixed exponent \(0<\xi<1/4\) in place of \(\eta\) there. The first two follow immediately from the choice of pieces in that proof. For the third use [near-total service](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service) in a piece of small spread. Pass first to its through core, marking its bivalents with no available full restoration as in §2 of the chain proof. At most \(O(z_i+1)\) marks are needed. The fair-choice proof there loses \(O(b_i-a_i+1+z_i)\) sites, since all stopped passages cost at most 100 times their weight, both paid poles at most four times their charge, and unserved joints are paid individually. In particular \(c_0>0\) can be chosen sufficiently small, since \(z_i=o(a_i)\) uniformly. Equivalently, if no uniform \(c_0\) sufficed there would be a sequence of pieces of relative spread tending to zero with no such transit, directly contrary to near-total service. The price of each offer is bounded by the path cap plus one.

**Individual last vertices.** Each piece may have its own extra vertex \(y_i\) for its local test instead of global y, provided the following holds. Its ordinary subgraph is real and private in the original chain. In each individual simple dyadic-free test of strict order, every power arm to \(y_i\) starting on a through traversal and otherwise missing that traversal, with powers including 1 and 2, is a physical arm to the **same** vertex y on restoring its last edge. Its entire open portion is in the piece. The original chain, with the incidences restored to y for such arms, must be a subgraph of a simple dyadic-free graph. In particular direct pole-to-\(y_i\) edges can be omitted before testing, counting both poles as losses.

To verify this version, the paired-offer image calculation in §3 of that proof uses just these power arms and actual rail passages. In the ordered calculation the two station arms are also powers on true through traversals. Only their **approaches** are changed by the auxiliary increments. All step-clearing computations leave the same final edges in those two pieces. Every other piece is used through its ordinary graph. Thus the cycles in that proof are still genuine. No cycle avoiding some temporary \(y_i\) is inferred from simultaneous identification of several different old labels.

## 3. The matching under a path cutoff

The first conclusion of §1 follows as in [the moment argument](moment_apex.md#2-spread-gcd-and-actual-cardinality). A relative spread tending to zero contradicts [the long-decoration conclusion](../../astra63/narrow_decorations.md#1-the-statement) since \(\Omega(b)\) distinct restorations with true maximum \(\Omega(b)\) would give that many disjoint T-vertex paths after removing y and their bases. Alternatively the near-total service computation of §2 suffices. Large gcd or exact prices give at least \(0.92 w\) offers at some \(w\ge a\), by [damaged service](../../astra63/damaged_gcd_service.md#large-modulus). All but \(O(P_T(F))=o(H)\) have cost at most \(T+1\), since after omitting both ends we can use one expensive arm per conflict group in a disjoint packing. The [two images](radial_long_chain.md#3-a-common-count-of-the-offers) now require more than \(w+O(T)\) different integers, a contradiction.

At \(|3A-A|-1\le b^{1-\eta}\) the [relative-saving matching](../../astra63/strong_apex_matching.md#1-setting) therefore exists. Its proof needs \(V=o(b^2)\) only for the final discard of arms costing above \(b/100\), as detailed in [the power-arm alternative](radial_long_chain.md#2-offers-along-a-rail-or-many-rungs). That discard costs \(O(P_T(F))=o(H)\) here, also allowing two arms at one station from a single group.

Use the [ordered list proof](../../astra63/apex_end_banks.md#2-a-large-ordered-list-at-a-strong-scale). In its third discard replace the upper bound on the order of each rung by the requirement that **every simple path in its open component off the longest path and y has fewer than T vertices**. At most \(P_T(F)=o(b/L^{40})\) rungs are affected, as the components are different. All other discards work unchanged, including the disjoint fresh hulls, failed folds and tripods pointing to a stale position of the longest path. In particular, after those tests, no power passage between two positions of that path exists in a retained component, and no power arm pointing to a stale path site from an internal site of a proper transit at two fresh feet, missing the transit elsewhere, is possible there. The tripod exclusion includes every such transit, not just the chosen shortest one.

Write S for the chosen span scale and J for the common scale of minimum proper prices between matched feet. We have
\[
          b^{\eta/3}\le J\le S\le b .
\]
We obtain the first conclusion on through savings in [the end-access result](../../astra63/apex_end_banks.md#1-data-and-conclusions). In the ordered group there are \(l\ge S/L^{40}\) rows with strictly increasing left coordinates \(x_i\) and strictly decreasing right coordinates \(x_i'\), lying on two disjoint rail intervals. The two fresh hulls of each component on these rails each have span at most \(L^{40}\). Each has at most two fresh feet per side. All proper passages joining fresh sites on the same side have exact price equal to their coordinate difference. The multiplicity of any given minimum price is at most \(S b^{-\eta/3}\) in this ordered group.

Use the [middle station test](../../astra63/apex_end_banks.md#3-getting-the-right-station-on-this-same-list) as there. The open component used here has path cap T, so the power arm ending at y costs at most \(T+1<b\). It uses a real through traversal, avoids the rest of that traversal and has power price c with \(2^{\nu_2(g)}\mid 2c\). Choose the orientation with the preceding rows available on the left access. The case \(J\le\sqrt b\) now follows literally from [the small-minimum calculation](../../astra63/apex_end_banks.md#4-paired-crossings-before-the-station), using the multiplicity just recorded. This gives its progression and simultaneous correction menus. The following paragraphs handle the other case.

## 4. Traversing different rungs consecutively

Assume \(J>\sqrt b\). There are at least \(l/3\) rows before the middle station in the chosen orientation. For **each** take the restriction in [the middle station proof](../../astra63/apex_end_banks.md#3-getting-the-right-station-on-this-same-list), keeping the given matched pair \(x_i,x_i'\) as ordinary poles. Here are its stars and its incidences.

* Use the successful fold at this component alone, merging y and the stale contacts into \(y_i\), with all fresh feet separate. Before using the merged site, take a longest proper passage between the two matched feet. Remove the other fresh contacts and every component off that passage in the open rung that sees one of those other contacts. Discard edges at removed sites and retain the incidences to \(y_i\) of surviving open sites. Omit both pole incidences to \(y_i\) if any. Every retained off-passage site has all its incidences from the folded test. If necessary take just the component of the passage before attaching \(y_i\).
* The losses are at the poles and at \(O(1+L^{40})\) sites on that passage. Indeed any lost interior site there reaches a different fresh foot by an approach otherwise avoiding the passage. Combining with the segment toward the matched foot on that same side gives a proper same-side passage of length at most \(L^{40}\). This argument also applies to an immediate incidence to the additional foot. Such losses are confined to the two end intervals.
* The surviving ordinary portion \(F_i\) has minimum \(a_i\ge J\), and maximum \(b_i\le T+1\) by the path cap on the open component. Any simple path in \(F_i\) has at most \(3T+4\) edges by splitting at its poles. The order including \(y_i\) is at most V. The comparison graph is simple and dyadic-free since the original individual label fold succeeded. The verified losses satisfy \(z_i=o(a_i)\) uniformly.
* Every power arm to \(y_i\) on a through traversal, missing the traversal after its start, ends at y on unfolding. At a pole an alternative endpoint would give a powered passage to a stale position of the original longest path. At an interior site it would give a forbidden tripod, since the whole ordinary traversal is a proper passage at the two fresh feet. Its open arm does not travel through any additional foot. This checks the individual last-vertex rule of §2.

Set \(\xi=\epsilon/100\). Among the earlier rows, all but fewer than \(l/10\) satisfy (2). Otherwise choose the other rows, in their original order, and use **all** their restricted pieces as a chain. Traverse the first from left to right, the second from right to left and so on, joining consecutive ones by the intervening rail portions. These rail connections are simple and disjoint, joining disjoint consecutive pairs on each side separately. Their total length is \(O(S)\) by the two bin lengths of the group. The restricted pieces have their ordinary sites entirely off the original longest path except for their matched poles. All ordinary transits and their variations thereby concatenate on one simple path. Moreover
\[
                \sum_i a_i\ \ge\ l J/10\
                          \ge SJ/(10L^{40})> b/(10L^{40}).
\]
The connectors are negligible. Since \(T=O(H^{1-\epsilon})\le O(b^{1-\epsilon})\), this sum exceeds \(b^{\epsilon/4}(3T+4)\) for large b. Thus the chain test of §2 applies with parameter b in place of h, path cap \(3T+4\), exponent \(\kappa=\epsilon/4\) and sparsity exponent \(\xi\). Its polynomial order assumption follows from (1). This gives a position satisfying (2), a contradiction. This use of the zigzag is different from a transit through the original piece. Only the existence of cycles through its disjoint rungs and their real arms is tested here.

## 5. Correcting just one entry by the dense rows

Use a list of \(\gtrsim S/L^{40}\) earlier rows satisfying (2). Pair consecutive entries disjointly and discard pairs with total gap of their two rail coordinates above \(J/8\). At most \(O(S/J)=o(S/L^{40})\) are lost. In a pair \(i<j\) the left access can go across i at any price of the restriction, along the other rail from \(x_i'\) to \(x_j'\), and back across j at its **original** matched minimum \(p_j\in[J,2J)\), then continue at \(x_j\). Using the original minimum here needs no guarantee that this price survived the restriction at j. All these changes have disjoint open portions and disjoint replaced intervals. No rung or right-rail portion here is used for the middle station, its arm or another detour. The possible increments for this pair are
\[
                     V_i+p_j+x_i'-x_j'+x_i-x_j ,
\]
where \(V_i\) is the actual through menu in \(F_i\). These are positive. Keep a common dyadic class \(B\le b_i<2B\) and common difference gcd \(g'<2000\) for the first rows i. There are \(\gtrsim S/L^{42}\) pairs left. Each increment list is bounded by \(8B\) and has width at least \(c_0 B\) by (2).

For clarity we give the interpolation at this larger rung allowance. Normalize each menu by subtracting its minimum and dividing by \(g'\). The normalized menu A contains zero, generates the integers, and \(|3(A-A)|\ge B^{1-\xi}\) by (2). For every modulus \(2\le v\le 8B\), the latter sum occupies \(\gtrsim v/B^\xi\) residues by its range. By [positive growth for one mode](../../astra63/mode_reserve.md#2-common-modulus-reduction) a subset of at most half the residues grows under addition of the menu by at least a fixed multiple of the smaller of its size and \(v/B^\xi\). Hence any \(O(B^\xi+\ln(2B))\) such lists, with sufficiently large coefficient, reach more than half the residues at **all** these moduli. Two such batches cover every residue. Repeating on two sides and then adding the other terms gives the entire \(g'\)-grid at cost \(O(B^{1+\xi})\) from each endpoint of the sum. Indeed put two batches on each side and distribute remaining lists to balance total widths. Every added menu increases cardinality by at least its normalized width by translating the highest representative of each residue modulo that width. Each side has \(O(B^{1+\xi})\) holes in its hull. When both widths exceed a sufficiently large multiple of this cost, every target at that margin from either endpoint has more representations in the two hulls than the sum of the hole counts.

Use a list of
\[
                     \left\lceil C_1\left(
                              B^\xi+\frac{S L^{502}}B+1\right)\right\rceil
\]
pairs with \(C_1\) sufficiently large. This is available since \(S\ge J>\sqrt b\), \(B\ge J/2\), and \(B\le T+1\). Pass to a sublist omitting fewer than \(g'\) members to make the total residue zero, for example removing a shortest sublist having the original total residue modulo \(g'\). This works by deleting zero-sum strings from the removed sublist until its partial sums are distinct. Take these detours and vary just the i passages. Their increments realize all multiples of \(g'\) in an interval of length \(S L^{500}\) inside \([0,b L^{510}]\). Indeed their total upper cost is
\[
              O(B^{1+\xi}+S L^{502}+B)=O(b L^{502})
\]
since \(B=O(b^{1-\epsilon})\). The summed widths cover the endpoint errors and the requested interval. For the extra residue menus in [the end-access test](../../astra63/apex_end_banks.md#1-data-and-conclusions) one may use zero only, since \(g'<2000\). These positive changes are all on the access before the same fixed arm. We have proved §1.

See [the aggregate consequence](radial_signed_rate.md) and [ordered-rung checks](radial_signed_rate_check.txt). These computations check the restoration, interpolation and scale arithmetic separately from the existence of the ordered rows.
