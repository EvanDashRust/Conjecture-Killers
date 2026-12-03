# Matching extensions in a proper balanced six-deficiency graph

Let G be a globally least dyadic-free finite simple graph of minimum degree three, and suppose G is cubic. Let B be a proper bipartite subgraph, with m≥5 sites in each class, with three distinct degree-two ports in each class and all other sites cubic. Write D_X,D_Y for the respective port triples. The six sites induce a matching in B, possibly empty.

For each x in D_X, delete D_X except x. From the Y class delete any two distinct vertices a,b. The resulting balanced graph has a perfect matching exactly when {a,b} is different from the full neighborhood of x in B. In particular all nine choices deleting two ports in each class have perfect matchings.

To prove the sharpened criterion, take a nonempty violating set S on the surviving X side under Hall's theorem. Its neighborhood in B has size at most |S|+1. If |S|≥3, the regular sites of S give at least two cubic columns with at most two surplus rows in total. The binary codimension-two result from `work/structural/2026-11-28_independent_expansion.md` excludes this. If |S|=2, one member has three distinct neighbors. The other has at least two neighbors, which are both among the first three, creating a forbidden C4. Thus S is the singleton x and {a,b} must coincide with its two neighbors. Conversely such a deletion indeed isolates x.

If some x in D_X has both neighbors in D_Y, apply this criterion with those two neighbors removed. By symmetry the remaining y in D_Y must have its two neighbors among the omitted X ports. These two disjoint stars already contribute four crossing edges among the six ports. Now delete all six ports. The remaining balanced parts have m−3≥2 sites apiece. If e is the number of edges among the ports, the total degree deficiency in each surviving class is 6−e≤2. If it is two, the balanced (2,2) result excludes this graph under leastness. For deficiency zero take all cubic columns; for deficiency one omit its one deficient column and apply the codimension-at-most-one reduction, with the one-site cases impossible by simplicity. Thus the stars cannot occur. The same holds upon interchanging X and Y. This proves the matching assertion and all nine deletions follow from the criterion.

There is a related three-deletion rule. Delete D_X and any three distinct Y vertices T. The remaining graph admits a perfect matching unless T is exactly the three-element neighborhood of a regular X vertex. Indeed a Hall violator with at least two elements would have at most two surplus neighbors in B, and a singleton fails exactly in the stated case. Conversely removing such a neighborhood isolates its column. Square-freeness guarantees that different regular columns have different neighborhoods. Of the binomial(m,3) choices, exactly m−3 fail.

These conclusions use the interior degree condition throughout and do not assume any identification between the two binary Fano label spaces. For an incidence interpretation, assign each Y row its three-bit vector in the cokernel of the regular X columns. The rank of these columns is m−3. The parity of the number of perfect matchings after deleting a triple T is nonzero exactly when its three row labels are linearly independent (the square minor is then nonsingular). A dependent triple which is not a neighborhood therefore has a positive even number of perfect matchings; symmetric difference of two supplies an alternating cycle. This last cycle has uncontrolled length.

## Peeling a matching of size three

If e=3, removal of all six ports leaves m−3 sites in each part with total deficiency three in each. At m−3≥4 there must be three different degree-two ports per side: otherwise a class with at most two deficient sites has at least m−5≥2 regular columns and at most two surplus rows, a contradiction. Thus the remaining subgraph again has the six-deficiency form, and may be analyzed recursively even if disconnected. It has three pairwise disjoint exterior length-three paths, with endpoints precisely its six new ports; their middle edges are the original three-edge matching. With physical mates x1x2,y1y2 and exposed x0,y0, the matching cannot pair x0 with y0: its remaining edges would give a C4 together with the mates. The three matching edges and the two mates therefore form a unique five-edge path between x0 and y0. It traverses every original port exactly once.

Four consecutive such complete layers force C4, C8 or C16 in their crossing graph. Three suffice with the two real outer mates. To check, label the six longitudinal rails 0 through 5, with rails 0,1,2 in one original class. The bipartition swaps across consecutive layers, so each rung matching is a permutation mapping rails 0,1,2 to 3,4,5. Consecutive permutations with a common rung immediately yield a square. Consequently their relative permutation is a three-cycle, and all rung permutations lie in one coset of the alternating group. Label the first matching as identity. All subsequent ones are shifts r=0,1,2, joining j to 3+((j+r) mod 3); adjacent shifts differ. Vertex 6i+j denotes rail j of layer i, with layers starting at zero. The following lists are cyclic vertex orders. Each is checked by `matching_shells.py`.

| Shift prefix | Crossing cycle |
| --- | --- |
| 012 | 0,3,9,8,14,16,10,6 |
| 0101 | 0,3,9,8,2,5,11,7,1,4,10,16,22,18,12,6 |
| 0102 | 6,10,16,13,19,21,15,12 |

Global sign reversal interchanges shifts 1,2, so these prefixes exhaust the purely crossing four-layer case. With two real mates the exposed rails differ in their initial matching; we may fix them as rails 0,4, so the mates are (1,2),(3,5). The extra prefixes suffice without sign symmetry in this labeling.

| Shift prefix | Physical cycle |
| --- | --- |
| 01 | 0,3,5,2,1,4,10,6 |
| 020 | 1,7,13,16,10,8,14,17,11,6,12,15,9,3,5,2 |
| 021 | 0,3,9,7,13,17,11,6 |

More generally an adjacent pair of opposite ports can be stripped alone. Each contributes one edge to the other and one edge to an ordinary site of the opposite class. Removing the pair therefore converts precisely those two ordinary sites to ports and leaves three ports on either side. This applies repeatedly while the induced six-site subgraph is nonempty and the balanced graph stays above the small orders.
