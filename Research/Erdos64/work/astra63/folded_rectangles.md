# Common targets, blockers and compulsory rectangles

Use the [donor assignment comparison](folded_pairing.md), with k records, real exterior R, repaired starts \(w_i\), and fixed charges \(c_j\in\{0,1,2\}\) **attached to donors**, with \(\sum c_j\le\sum\sigma_i\). Put \(A_j=L_j+c_j\). This includes the choice of each true lead charge. The menus need not be identical.

Here are two additional deductions. The first applies with no rigid-skeleton hypothesis at all. The second uses the lexicographic robust-set priority when order and size tie.

## A true bivalent center needs both starts

Use H at the one-defect minimum with the edge-count tie-break, and the deletion assumptions on S and R as in [the fresh-center argument](fresh_fold_center.md). Assign the k donors between the \(w_i\) and q with the prescribed charges, one donor per start in **any bijection**. Use the same lead or identification convention. The new graph has minimum degree three. Indeed every \(w_i\) is covered, and the old q receives at least k incidences. Its degree is at least four since \(k\ge2\). The comparison has order and size each changed by \(\sum(c_j-\sigma_j)\le0\).

Delete either of the two old incidences at q. This is a strict one-defect comparison, including at equality of orders by the edge count. Every dyadic therefore either uses two donors or uses one and the other, undeleted, old incidence at q. A two-donor witness uses a simple connector in \(R-q\).

Given a prescribed **surviving** incidence e at q, the following alternative holds.

1. There are different starts i,h and different donors j,l with
   \[
             (P^{R-q}_{w_iw_h}+A_j+A_l)\cap\mathcal D
                                        \ne\varnothing .
   \]
2. There are nonempty sets of starts I and donors J with \(|I|+|J|\ge k+1\), such that for **every** \(i\in I,\ j\in J\),
   \[
             (P^R_{q w_i}(e)+A_j)\cap\mathcal D\ne\varnothing .
   \]
   Here the path must begin with e. Coverage of this rectangle is separate for the two choices of e.

Indeed in the absence of the first case mark the cells of the k-by-k matrix with the indicated hits. The comparison proves that every permutation meets a marked cell. The unmarked cells have no perfect matching, so by Hall's theorem there is a subset I of rows with fewer than \(|I|\) neighboring columns. Its complementary column set J gives the displayed rectangle.

This is a test even when earlier pair-hitting paths all use q. Such paths cannot answer the first case. No separation of the two initial costs by limiting spectra is needed.

## Any other exposed center

Let x be an exposed exterior site outside the starts and q, allowed by [the pairing comparison](folded_pairing.md). Use x as the common target. The same alternative holds with paths in \(R-x\) in the first case and unrestricted \(P^R_{xw_i}\) in the second. Since q remains defective if present, one uses the pairing proof rather than deleting an additional incidence at x.

When q itself is additionally exposed with the stated total site budget, one may instead use **all \(k+1\) starts** \(w_1,\ldots,w_k,q\), omitting any one of them. This works in the genuine-defect branch. Each bijection of the donors to the remaining k sites repairs all but the omitted bivalent and leaves x full. In the absence of the pair alternative for these \(k+1\) sites the forced rectangle now has
\[
                               |I|+|J|\ge k+2 .
\]
Indeed in the unmarked bipartite graph the k donor sites cannot all be matched, so choose the failing subset J there and use the complementary set I among the \(k+1\) roots.

A weaker conclusion does not require absence of pair hits. Draw an ordinary graph on the \(k+1\) roots and x, using a root-x edge when some donor permits the single hit and joining two roots when two distinct donors permit the first hit. No single root covers all edges by the corresponding omission. If there is no edge at x, there are two disjoint root pairs or a triangle of root pairs. This is disjointness of names only. It does not permit arbitrary simultaneous use of the representing paths.

## Physical labels are still needed

At the identity assignment and true charges, a two-donor hit with a connector avoiding all actual labels would force a dyadic in H if both prices could be sent to the same original label. Thus, when the pair uses the same two original labels throughout and the connector avoids both, its two choices must be exclusive to opposite labels. With the other bijections the two donors may be placed at different starts from their original ones. The rectangle conclusion records feasibility of whole simple cycles in the comparisons, not disjointness or common exponents across cells.
