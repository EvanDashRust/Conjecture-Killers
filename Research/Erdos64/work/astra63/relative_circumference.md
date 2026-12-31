# A relative circumference bound with arbitrary ambient order

31 December 2026 UTC. Written deduction using [the local metric](relative_metric.md), [one microscopic progression](relative_probe_step.md), [short menu projection](relative_small_projection.md), [relative occupation](relative_occupations.md) and the fixed-width placement below. No ambient logarithm appears. The one-defect comparison is retained as a cutoff, in particular on small graphs formed by actual identifications.

## 1. Statement

Let N be the least order of a finite simple graph avoiding all dyadic cycles, with minimum degree at least two and at most one bivalent. Allow \(N=\infty\) and put \(1/N=0\) then. There are absolute \(C,\eta>0\) such that in **any** finite simple dyadic-free graph G of order n with z sites below degree three,
\[
             \operatorname{circ}(G)
                  \le C n\left( \frac{1+z}{n}+\frac1N\right)^\eta .
                                                                  \tag{1}
\]
Equivalently one may take any scale \(1\le Z\le\min(n,N)\) with \(z\le n/Z\) and use the bound \(C n/Z^\eta\), after an absolute change of constants. This removes a global order restriction and the assumption that the fractional damage decays as a power of n. It does not establish \(N=\infty\), nor does it compute a threshold at any particular finite N. At a small finite cutoff the estimate can be vacuous. The comparisons in the argument, including those that may depend on fixed qualitative constants, are described separately below.

A version with a **prescribed** initial reserve holds for a cycle in a damaged F. Use the hypotheses of [the probe](relative_probe_step.md#1-setup), replacing its near-linear cycle assumption by any length and its growing reserve width by a sufficiently large absolute constant. Then the length of that cycle is \(O(n/Z^\eta)\) for some absolute \(\eta>0\). Indeed failure over all fixed required widths and exponents would give a sequence with \(Z\to\infty\), with reserve width tending to infinity and length \(n Z^{-o(1)}\). This contradicts [the two occupation exclusions](relative_occupations.md). For the unrestricted circumference it remains to obtain a genuine reserve on *some* cycle of the indicated scale. We give the argument to avoid relying on a comparison at the order of the whole graph.

## 2. A bounded-order piece on an unmarked set

Fix an integer r. In a growing sequence of finite simple dyadic-free graphs X suppose the number of marked sites is \(o(|X|)\), including all sites below degree three. Use the following fixed-order input of [edge fragmentation after high-site deletion](hyperfinite.md#uniform-rooting-off-the-deleted-vertices): for each fixed size B the small one-defect tests there are excluded outside the marks eventually. We will also use the individual one-defect comparisons at fixed sizes. These order checks will all be licensed when \(Z\to\infty\) and \(Z\le N\), independently of \(|X|/Z\).

Then on a subsequence there is a bounded-order **closed** support off the marks with a connected nonempty interior U, precisely two actual outside contacts x,y, and r consecutive through prices using U and the edges to x,y. Its open sites have all their original incidences inside the support.

To see this, take the [fixed-order terminal run lemma](consecutive_linear.md) for r. Choose a fixed J large enough that any candidate of price greater than J in [the closed-support matching theorem](terminal_scale_matching.md#1-fixed-price-matching-theorem) provides such a run when its order is bounded and licensed. Indeed in its open network the interior is full, and the two poles are the only possible low sites. The order of the union of the terminal paths is at least the maximum transit price plus one. We may apply the general connected-pair version directly. Take \(C_J,D_J\) from the matching theorem for that J.

Enlarge the marked set to Y, still of order \(o(|X|)\), by [the sequence form of fragmentation](hyperfinite.md), passing to a subsequence with convergent degree frequencies. For fixed \(0<\epsilon<1/(100(C_J+1))\) the graph \(X-Y\) can be split into components of order at most a constant b by deleting at most \(\epsilon |X|\) edges, for all sufficiently large members on that subsequence. The order b can depend on the chosen tolerance. Mark every endpoint of such a removed edge as a loss.

In each of the components W add the original edges from its sites to Y, identifying **only the exterior ends** at one fresh vertex when any are present. A duplicate or new dyadic opens to a power between distinct actual Y sites of price at most \(b+1\). The interiors of the openings are in disjoint W, and fixed-power projection with the absolute linear edge bound costs \(O(|Y|\log(2+b))\) tests. Even charging all their sites costs \(o(|X|)\).

In a successful test the only sites possibly below three are the losses and the possible fresh vertex. There must be a loss in W. Otherwise use the test itself, pruning the possible added leaf, to obtain a one-defect witness of order at most \(b+1\). Mark every loss and the added vertex in the successful test. Pad the list to three where possible. A test on fewer than three sites can be counted directly at cost twice its loss count. Every other such test has order at most \(b+1\), below N when needed. Apply the closed-support matching theorem there. A candidate disjoint from these marks is a **true candidate in X**. All its interior stars have survived the edge cut. No original incidence to Y at its interior is possible because the added vertex is excluded from the closed support. The two outside sites remain actual distinct sites of X. Thus the candidate, including both ends, gives the desired bounded-order support outside the original marks.

If there are no candidates, the empty maximal family in each successful test gives
\[
           |W|\le C_J(1+\#\text{padded marks in the test})
                    \le 5(C_J+1)\#\text{loss sites in W}.
\]
The sum of the right sides is at most \(10(C_J+1)\epsilon |X|\), impossible. This proves the assertion. The order b is used **after** fixing the tolerance. There is no requirement such as \(\epsilon b\ll1\). The small failure cost uses the separate \(o(|X|)\) estimate on Y, with b already fixed.

## 3. Placement and finish

If (1) fails choose a sequence with \(Z\to\infty\), \(Z\le\min(n,N)\), \(z\le n/Z\) and a longest cycle of length \(m=n Z^{-o(1)}\). For instance in testing the equivalence take \(Z=\min(N,n/(1+z))\), dropping bounded values. Its two-connected block X has \(O(z+1+n/N)=o(m)\) bivalent sites by [the single-contact count](relative_metric.md#3-an-entire-block). The [no-linear-path-packing theorem](no_lines.md) gives \(m=o(|X|)\). It uses only tests through a fixed bound at each fixed positive density. Those tests, including the fixed-size through margin and change gcd as in [the original placement](exterior_reserve.md#1-a-reserve-away-from-a-prescribed-longest-cycle), hold eventually at that fixed bound. It makes no whole-order comparison.

Mark the longest cycle and the bivalent sites in X. Apply §2 for any fixed required reserve width plus one. The bounded closed support is completely off that cycle. In X take disjoint paths from the two outside contacts to two distinct sites of the cycle, trimming at first hits. These exist by vertex Menger and two-connectivity. Neither path can enter the open support, since its only possible exit besides its own terminal is the terminal of the other path. The longer arc between the cycle hits together with the two approaches gives an exterior path of length at least \(m/2\). Any one reserve choice now closes a cycle of length \(n Z^{-o(1)}\). The reserve uses at most \(D_J\) sites, so it is small enough for §1.

Taking the fixed width in §1 proves the contradiction. Equivalently choose successive fixed widths tending to infinity and take a diagonal sequence with the support order at most \(n/Z^\beta\). The arithmetic proof always tests actual independent traversals in a single physical graph, including when all the supports in (1) of §2 were initially detected in auxiliary folds.

## 4. Comparison scope

In the metric, the growing tests occur inside fixed-power-of-Z sections or on lists trimmed before reaching the comparison order. The microscopic progression and local obstruction count use the absolute projection bound and short physical pieces. The placement uses the qualitative theorems at fixed tolerances, followed by the matching and terminal run lemmas inside **bounded-order** successful components. Thus orders greater than \(2N\) do not require an unlicensed one-defect comparison on their whole blocks. The argument is still asymptotic. If N is actually finite, a purely existential constant in (1) could already be made arbitrarily large using N itself. One must not infer an effective test at that N or an upper bound on N from (1) alone.
