# Arbitrary crossing prices with repeated targets and two injective signs

31 December 2026 UTC. Extension of [the nonlinear price descent](unpriced_rail_count.md). It is the **target-wise** injectivity test only. There is no condition comparing offers at different receivers.

## 1. Setting and result

Use the same two rails X,Y and the same ordinary crossing count K and X-end bill Z. Keep distinct X tips, allowing repetitions of Y tips, but require that at each individual target y both lists
\[
                              x_i+p_i,\qquad x_i-p_i
\]
are separately injective. Costs are positive integers. All open rungs and all their edges are private. We have
\[
                     K/m\ge 10^{-100}(1+Z/m)^{-2} .             \tag{1}
\]
The X direction may change during the proof. This is why both signs are assumed.

The cutoff conclusion of [§6 there](unpriced_rail_count.md#6-a-cutoff-version) holds with the additional assumption that the largest multiplicity at a Y tip is \(o(m)\). The same conclusion holds without that assumption if all individual prices are at most \(H/8\). For instance on a linear list at just one target the relevant sign gives the assertion by single-rung passages. This cutoff claim uses \(m=\Omega(H)\) and \(Z=O(H)\).

## 2. The weakly ordered list estimate

Direct both axes from their prescribed ends. Every list of r rungs with x increasing and y **weakly increasing** has
\[
                                 r^2\le 10^4 K(m+Z).            \tag{2}
\]
The point is that a long run of tied tips need not be a legal zigzag.

Group the r rungs at equal y. For each group j write \(n_j\) for its size and \(h_j\) for its largest price. If there is only one group its r distinct single-rung lengths give the result. Otherwise the sum of the \(h_j\) is at most \(2Z\): choose one maximizer at each different target and use all or all but one in a simple X-end detour along consecutive pairs. When the number of groups is odd one can omit the first and then separately the last. Write \(A=1+4Z/r\). Discard groups with \(h_j>A n_j\). They account for at most \(r/2\) positions.

Put \(u_i=x_i+y_i\), strictly increasing integer coordinates. A crossing using just that rung realizes \(u_i+p_i\). Inside each surviving group those values are different. Those at most the last coordinate \(v_j\) of their group belong to the corresponding disjoint base intervals, so there are at most K such positions. We can assume \(K<r/8\), since otherwise (2) is immediate.

In any group the remaining positions and their prices lie in \([v_j-A n_j,v_j+A n_j]\). Keep only groups with at least \(n_j/8\) such positions, losing at most \(r/8\) more. Take disjoint such closed intervals greedily in decreasing order of length. A chosen interval of radius \(A n_j\) pays at least \(n_j/8\) distinct prices, and all paid sets are disjoint. Its threefold enlargement covers every earlier retained position charged to it, at most \(6A n_j+1\) different integers. Thus \(r/4\le 56 A K\), which proves (2). There is no summation of actual detours at repeated tips in this argument.

## 3. Descent with no tied-end penalty

Write \(\epsilon=K/m,\ b=Z/m\) again. Suppose
\[
                     \epsilon\le10^{-100},\qquad b\sqrt\epsilon\le10^{-10}.
\]
The deletion of prices below \(D=\epsilon^{-1/2}\) in [the original descent](unpriced_rail_count.md#2-a-descent-step) works unchanged, since fixed-price crossing permits repeated targets. Each strictly monotone list of surviving rungs has size at most \(1+Z/D\le10^{-7}m\). When both rails are directed from their prescribed ends, (2) shows that even a weakly increasing list has size at most \(10^{-7}m\).

The four collections and pivot blocks still exist by [the order selections](power_rails.md#selection-and-induction), with their stated sizes. A tie group has size at most K by single-rung injectivity. Keep the original strict separation between the blocks themselves, using decreasing X rank to break Y ties **in the ordering lemma**. A pivot can have tied partners. The pivots in different blocks are strictly ordered, as required.

* For [the prescribed Y end last](unpriced_rail_count.md#3-when-the-specified-y-end-is-last), all the paired U and V choices remain simple. At a tie the Y turn through the pivot and the partner has length zero; the two rungs meet there only. The paired differences still distinguish all partner X coordinates. No change in the loss is needed.
* For [the prescribed Y end first](unpriced_rail_count.md#4-when-the-specified-y-end-is-first), all **weak** prefix maxima in the scan form one weakly increasing list and cost at most \(10^{-7}m\) records by (2). All other records are strict inversions against the chosen earlier maximum, which is the exact test used there. Also discard from the linkage construction those partners tying a pivot in Y. Together these form a weakly increasing list across blocks, with cost at most \(10^{-7}m\) by (2). The new partner ranges avoid both pivot tips. A singleton partner crossing menu can have **no repeated target** by the sign condition. The decreasing-triple test and X-end charging of its two monotone lists therefore still apply.

After both discards the summed size of the smaller instances is still at least \(10^{-5}m\), and their counts and X-end bills have exactly the old upper bounds. All changes of X orientation interchange the two signs or translate them, so every child inherits the hypothesis. As before one can choose a child with \(\epsilon'\le10^{11}\epsilon^{3/2}, b'\le10^6b\). These estimates preserve both displayed descent conditions. The infinite descent proves (1).

For the cutoff claim under the multiplicity assumption, make the same \(3l\) ordered rectangles and allow no tie to split between Y bins. In the rank binning with \(8r\) as divisor one can close a Y bin when it reaches \(m/(8r)\) incidences. Each then has at most \(m/(8r)+o(m)\), and there are at most \(8r+1\) bins. The lower threshold \(m/(256r^2)\) for a cell still allows r disjoint choices. The two guards and the split at the farthest X hit use true ranges only, and deliver a group of bill at most \(H/8\). Its own crossing count is linear by (1). This is [the same test](unpriced_rail_count.md#6-a-cutoff-version) with repeated Y tips restricted to one group each.

## 4. Sparse-window application and an obstruction by affine signatures

Take the setting of [all matching bands](all_matching_bands.md). Use private rungs from different P sites to Q, allowing repeated Q sites only. Suppose the largest load at any one Q site is \(o(H)\), and choose one actual price per record, with both signs injective within each Q group. Then the list is \(o(H)\). No upper bound on individual prices is required here.

First the number of different receivers is \(o(H)\), by [the matching result](all_matching_bands.md) on a transversal of receivers. Of the receivers with an offer above \(H/64\), there are only \(O(1)\), by the monotone zigzag on one such record per receiver. Their total load is negligible. Thus consider just prices at most \(H/64\).

Use the order of [the displacement argument for repeated targets](dense_receiver_concentration.md#2-choosing-the-ordered-records-at-the-cutoff), with P as X and with **increasing** P rank within ties. A displacement of linear size would have that many strict inversion partners. Apply §3 at the opposite corners of this partner problem. Its multiplicities are sublinear, so the affordable crossing conclusion applies. Together with the pivot these give linearly many true affordable linkage totals, a contradiction.

Every remaining pivot block of positive displacement has positive Q span. Take alternate blocks to keep disjoint closed ranges on both axes; use both alternations separately. There are \(o(H)\) blocks since the Q receiver count was sublinear. Their X-end bills sum to \(O(H)\) on either alternation as before, and the maximum pivot-plus-crossing bills sum to \(O(H)\) on either alternation. The bounded number of excessive blocks consequently cost only \(o(H)\) records. The [batch calculation](all_matching_bands.md#3-summing-the-other-blocks) now applies using (1) in place of the distinct-Y result, and gives only \(o(H)\) partners in total. Hence a contrary linear list leaves a linear nondecreasing family, with the same sublinear load and both signs injective at each receiver. The [interference, rank and final ordered tests](dense_receiver_concentration.md#3-shared-resources-without-a-bound-on-the-lengths-of-the-rungs) apply directly. Those tests after sign selection use only the fixed affordable prices, the sign injectivities, and the sparse-window structural assumptions. The menus which originally gave those signs by power or density are not needed. This proves the assertion.

The following is a necessary structure **without** either sign hypothesis. In a list with sublinear maximum receiver load allow any genuine offers on each record, with supports private off the fixed Q tips. There are \(o(H)\) exceptional records and two sets \(D_+,D_-\) of pairs (actual receiver, integer), of total cardinality \(o(H)\), such that on every other record at P coordinate x with receiver y, **every offered price** p obeys
\[
                    (y,x+p)\in D_+
           \qquad\text{or}\qquad
                    (y,x-p)\in D_- .                           \tag{6}
\]
Indeed choose a maximal list of record-price choices, one per record, distinct in each of the two corresponding signature coordinates. Its size is \(o(H)\) by the preceding result. Discard these records and take their used signatures. An uncovered price would extend the list. This uses neither an independent copy of a common receiver nor a count of nominal terminal labels.

For a fixed-price list in (6) one can in particular retain groups sharing one sign at an actual receiver. Inside each such group prices change by exactly the signed difference of the P coordinates. The opposite sign is injective there. By choosing one witnessing sign per record and discarding groups smaller than a sufficiently slowly diverging threshold, only \(o(H)\) more records are lost.

[Bounded checks](check_repeated_unpriced.py) and [their receipt](check_repeated_unpriced.txt) exercise the ordered-bill estimate, the interval cover and the two-sign obstruction (6). They do not check the asymptotic rigidity inputs.
