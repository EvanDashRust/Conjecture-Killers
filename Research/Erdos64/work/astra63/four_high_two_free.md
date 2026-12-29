# Up to four high branches at a two-free cut

29 December 2026 UTC. A finite exclusion at the **two-defect minimum** M with three monochromatic edges in a maximum cut, using the setup and prior inputs of [tight incidence](tight_two.md). The binary edge calculations are adapted from [the two-column proof](high_opposite.md) and [the first cases of the three-column proof](three_high.md), with an extra compulsory bad block here. No use is made of their computational case distinctions.

**Theorem.** If one part of the crossing graph has at most four high sites, then every high site of the other part has degree four. No upper bound on the order or the degrees in the first part is needed.

In particular, if each part has at most four high sites then all high degrees are four. On equal parts the two high counts then agree by equality of total degree excess. The [four-even case](even_star_spread.md#when-e-is-four) is automatically balanced; in that case, unless there are just two high sites in each part, both parts have at least five high sites.

## Deleting one high middle

Call the part with at most four high sites A the branches. Let t be its high count. There are at least two, and with two the assertion follows already from the [simultaneous star test](tight_two.md#application-to-a-maximum-cut-at-m). Suppose \(t=3\) or 4 and a middle z has at least five neighbors. Select any five of them with indices 0 through 4. They are cubic with two further contacts each, neither of which goes to a high middle. Trim all other high middles arbitrarily to three contacts. The branch degrees after this trimming are two, three or their original high degrees.

Delete z. Write Y for the remaining middles. Quotient the binary space on Y by the incidence vectors of ordinary branches still cubic. These vectors are independent: a dependence selects whole cubic stars at even middles of degree at most three, giving an impossible projection. Let W be the quotient and let \(s_i\in W\) be the sum of labels of the two remaining contacts of neighbor i. Write U for the direct sum of the incidence words at the t high branches, of total dimension D. Let \(\phi:U\to W\) use the labels of their corresponding middles. If u ordinary branches stay cubic after deletion, the retained incidence count is both
\[
                     |Y|+2|A|-6=2(|A|-t)+u+D .
\]
Thus \(\dim W=|Y|-u=D-2t+6\).

The map \(\phi\) is onto. Otherwise assign nonzero bits to Y, meaning a nonzero bit vector, vanishing on high-branch contacts with even sum at the u ordinary triples. Three of the five distinguished neighbors have equal sum on their two remaining incidences. Restore them as a trim of z and give z that common bit. This would give a nonzero dependence of the middle parity equations when high-branch incidences have their individual variables, ordinary cubic branches use one bit apiece and ordinary bivalents are inactive. Such a dependence is ruled out in [the final-trim calculation](tight_two.md#application-to-a-maximum-cut-at-m). Indeed the variable excess over the number of middle equations is \(2t-4\); a dependence leaves more dimensions than the degree cost of the nonfree high quadratics, with any two high sites free.

Consequently \(C=\ker\phi\) has dimension \(2t-6\). Call a high block bad at weight one or two. We need three conditions:

1. Every nonzero member of C has at least three bad blocks.
2. Every lift of \(s_i+s_j\), for \(i\ne j\), has at least three bad blocks. In particular the five \(s_i\) are distinct.
3. Every lift of \(s_i\), and of every \(s_i+s_j+s_l\) with indices distinct, has at least two bad blocks.

For the first two conditions, select the indicated high incidences and use ordinary cubic triples to correct the parity vector modulo W. In the pair case include both indicated neighbors' two remaining contacts, and pair these neighbors at z. Every used middle is now used twice and all but the bad branches have degree at least three. At most two bad branches would give the [two-free comparison](clarence_review.md#two-free-vertices-down-to-five), since high neighborhoods are disjoint. In the singleton and triple cases include all the indicated remaining contacts and pair two of the three via z in the triple case. Exactly one ordinary branch remains bivalent. One additional bad high branch is impossible. If it were a leaf, pruning it loses one incidence, leaving total deficit at most two. Prune a possible new leaf as usual. These are proper smaller physical projections with simple cycles lifting at twice their length. No condition is asserted on the lift of a sum of four different indices.

Adjoin one dummy symbol to each high block, toggled exactly at odd weight. It is now an even subset of its enlarged alphabet, added by symmetric difference. Bad blocks are exactly two-element sets, called edges.

## Three high branches

Now C is zero. In each of the three blocks the four differences from index zero are distinct edges intersecting pairwise, since their pairwise differences are also edges. They form a star. Indeed an edge meeting two incident edges but avoiding their common symbol completes a triangle, which admits no fourth distinct intersecting edge. Name the five symbols by the five indices, separately in each block. Then the lift of \(s_i+s_j\) is \(\{i,j\}\) in each block.

Fix one \(s_l\) and two of its edge blocks by condition 3. If the two edges, viewed on the indexed sets with possible extra symbols, miss two common indices, shift by that pair of missing indices. Both edge blocks become four-sets. Otherwise the two edges must use four different indices. Shift by the first edge itself. The first becomes empty and the other has size four. In either case the shifted label \(s_l+s_i+s_j\) has at most one edge block, contradicting condition 3 (also if an index cancels).

## Four high branches

Now C is a plane. In a block the projection of C is a linear map \(\psi\) from the binary plane to the even subsets. Its type T,N,O or Z counts three, two, one or zero edges among the three nonzero directions. By condition 1 the four counts total at least nine. Choose representatives \(Q_i\) of \(s_i+s_0\) with \(Q_0=0\). On each distinct pair i,j, each direction c of the plane including zero must give an edge in at least three blocks, using block values
\[
                           Q_i+Q_j+\psi(c).
\]
Thus **any three blocks** have at least two edges at every direction. In that triple call the number of directions giving an edge in a given block its score for the pair. The total score is at least eight.

At type T the image consists of zero and a triangle of edges. Write each block entry \(Q_i\) as \(\psi(a_i)\) plus its outside subset, toggling all three triangle symbols as well when the outside size is odd. These coordinates add linearly. At a pair the edge directions are all except \(a_i+a_j\) when the outside difference has size zero or one, just \(a_i+a_j\) at size two, and none otherwise.

At type N let k be its nonzero nonedge direction. The other two edge images are identical or disjoint, since intersecting distinct edges would give a third edge. In the identical case a score below four is at most two. Score four requires difference of outside parity (symbols outside the common edge), and at score two the two active directions differ by k.

In the disjoint case color each point by the two intersection parities with the two disjoint image edges. A score of four requires color difference 11. Every smaller score is at most two. At score two and color difference 00 the active directions differ by k. At difference 10 or 01 they differ by the direction of the image edge with odd parity. To check this, each toggle flips an even intersection between zero and two, and leaves an odd one at one. At difference 11 a positive score requires no outside symbols and all directions are active. Thus for either type N the score-four pairs form a bipartite graph.

Three T blocks are impossible. More generally take two T blocks with coordinates \(a_i,b_i\) and put \(\rho_i=a_i+b_i\). In a tested triple containing both, if they both score three the inactive directions must differ. Then \(\rho_i\ne\rho_j\), and the third block must cover both inactive directions, separated by \(\rho_i+\rho_j\). Otherwise the two scores must be three and one. The unique active direction of the second must coincide with the inactive direction of the first, so \(\rho_i=\rho_j\), and the third block must score four. There is a repeated \(\rho\) among five points, ruling out TTT.

Two T blocks cannot occur with an N block either. In the identical-image case, across different cosets of \(\{0,k\}\) in the \(\rho\) colors, the N score must be four. A repeated \(\rho\) together with any point in the other coset would give a triangle of score-four pairs. In just one coset there are two possible values, each occurring at most twice by the same triangle prohibition.

In the disjoint-image case take a repeated \(\rho\) pair. Its colors in N differ by 11. A point in either remaining color would have color differences 10 and 01 to those two points. Both N scores must then be two, with different active directions of separation. Yet both required separations equal the same \(\rho\)-difference. Thus only the first two colors occur. Within each color all pairs have the same nonzero \(\rho\)-difference k, so there are at most two points per color.

Finally TNN is impossible. At every pair some N would have to score four since \(3+2+2<8\). Two bipartite graphs cannot cover all pairs of five points: the two color bits would have to distinguish the five points.

If there were exactly two T blocks, both other blocks have at most one edge direction by TTN, giving total at most eight. With one T the required nine forces all three others to be N, contradicting TNN. With none the total is at most eight. This proves the four-branch exclusion.

## Consequence at four even highs

Write h and \(h'\) for the two high counts in that case and \(E_A,E_B\) for the two counts of even highs. As in [the spread result](even_star_spread.md#when-e-is-four), \(h'-E_B=h-2\). If \(h\le4\), all the opposite highs have degree four by the theorem, so \(h=2\) and \(h'=E_B\le4\). Applying the theorem in reverse gives \(h'=2\) also. The other possibilities therefore have at least five highs on **each** side. No argument here forces a cut with just three monochromatic edges, or any specific number of high sites in general.
