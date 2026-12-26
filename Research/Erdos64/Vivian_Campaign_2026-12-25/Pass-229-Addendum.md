# Pass 229 addendum — Further seven-column rank reductions in the full-predicate case

**Status: OPEN.** This is a separate advance on the last seven-high-column Ramsey case of [Pass 225](Pass-225.md), not a consequence of the prism result. Recall t=7, C has dimension 10, four active varying blocks V and three other affine predicates L. The predicates cover the common kernel by actual edge values. The outstanding case v=4 is not solved. We exclude a substantial portion of the case where one of the three affine predicates is full.

## 1. Setup and dimension tests

If one affine L predicate is full, its original linear image rank is at most two by the all-edge affine bound of [Pass 224](Pass-224.md). Restrict to its kernel C_0 of dimension d>=8. Denote the four V maps by f_1,...,f_4 and the two remaining original L maps by g_1,g_2. For every nonzero c in C_0:

* at least two of these six maps give actual edges (original kernel test);
* the number of zero f blocks plus the number of actual edge g blocks is at least two (pair test, since each g can supply at most one active block).

If neither g is an edge, **exactly two** V maps must be zero and the other two must give actual edges. This follows because zero and edge are disjoint values. Therefore the four-block obstruction on a linear subspace where both g maps are nonedges gives dimension at most two.

The edge-avoidance subspace lemma of Pass 224 gives codimension at most ceil(log_2(r+1)) for one map of rank r (or ceil(log_2(c+1)) where c is the maximum clique size of its edge graph minus one), since the edges in a linear image form disjoint cliques. In particular if its maximum clique has size at most four, codimension at most two suffices. Applying avoidance twice contradicts the four-block test whenever d>=10. For d=9 it also does so when at least one g has rank at most seven. If both ranks are at least eight, each density of actual edges is at most binom(9,2)/2^8=36/256: the general bound binom(r+1,2)/2^r decreases for r>=4. The expected number of zero V maps on uniform c is therefore at least 2-72/256=1.71875.

For any five of the six maps, the product of their quadratic nonedge factors (1+q) equals the zero-input indicator, because every nonzero input has at least two actual edge blocks. Its degree is at least d and at most the sum of min(2,r_i) over those five maps. In dimension nine this permits no rank-zero V map and at most one rank-one V map. Their expected total zeros is thus at most 1/2+3/4=1.25, a contradiction. Hence the full-predicate case requires

    d=8.

In particular the full affine predicate's original map has rank exactly two. If one of the remaining g maps has rank at most three (or has no clique on five symbols in its linear edge graph), first avoid it in codimension at most two, then avoid the other on the resulting space of dimension at least six, retaining dimension at least three. Therefore both g images in the unresolved case have rank at least four and contain a clique of size at least five.

## 2. Exclude the rank-six/seven-and-higher region

Work in d=8. Let r_i be the four V ranks. By the same five-factor degree test, there cannot be two rank-zero maps, a rank-zero plus rank-one map, or three rank-one maps. If the two remaining g maps both have rank at least six and at least one has rank at least seven, their actual-edge counts are at most 84 and 56 on the 256-point space (density at most 21/64 and 28/128 respectively). Consequently

    expected zero V count >= 2-140/256 = 1.453125.

If there is no rank-zero V map, the rank profile must be (1,1,2,2): at most one rank one gives expectation at most 1.25; two rank ones and any rank above two in the remaining two give at most 1.375. The combined map of the four V blocks must have kernel dimension at most two, since on its kernel all nonzero vectors have to give an edge in both g maps, and an edge-only linear subspace has dimension at most two. The sum of the four ranks is six, so the combined map is onto the direct sum of its images. The zero count of the four blocks is distributed as independent rank (1,1,2,2) indicators, each rank-one map zero half the time, each rank-two map zero one-quarter of the time. The number of inputs with exactly two zeros is 88. But at least 256-140-1=115 nonzero inputs have no g edge, hence require exactly two V zeros. Contradiction.

If one V rank is zero, this expectation alone does not force two rank-two maps for the full range (a correction to a tempting shortcut). We can exploit the actual **kernel occupancy** instead. Write K_1,K_2,K_3 for the kernels of the remaining three maps (rank at least two). Any nonzero input in their common intersection has four V zeros, so both g maps must be edges. Thus the intersection has dimension at most two. The number of inputs with exactly one of the three kernel memberships is

    sum |K_i| - 2 sum_{i<j}|K_i intersect K_j| + 3|K_1 intersect K_2 intersect K_3|.

It is at most 108 if at least two of the three have rank two: their sizes are 64 each, their intersection at least 16, and the third kernel of size s intersects each in at least s/4. The triple intersection is at most four. The total is at most 128+s-32-s+12=108. This contradicts the required at least 115 nonzero inputs with no g edge. If at most one rank two, the total size of the three kernels is at most 64+32+32=128; the maximum exactly-one count is bounded further by their pair intersections. With rank sizes s_i<=64, and at most one equal 64, their pair intersections have size at least s_i*s_j/256 and the triple intersection at most four. For (64,32,32) this gives <=128-2*(8+8+4)+12=100. More generally maximizing the expression sum s_i-2sum s_i*s_j/256+12 over 0<=s_1<=64, 0<=s_2,s_3<=32 gives 100: the expression is coordinatewise increasing on this box (each derivative at least 1-2*(64+32)/256>0). Thus exactly-one inputs are at most 100 here. Again fewer than 115. Since the rank-zero map contributes one zero everywhere, exactly one of these three memberships is required whenever no g is an edge and the input is nonzero. Contradiction.

Therefore **both g ranks cannot be at least six with at least one at least seven**.

## 3. Extra restriction when both remaining g ranks are six

Now their combined edge count is at most 168, so at least 87 nonzero inputs have no g edge. The expected zero V count is at least 2-168/256=1.34375. With no rank-zero V, the five-factor degree test and the expectation leave only (1,1,2,2) or (1,1,2,3). For (1,1,2,2) the combined map must again have rank six and common kernel dimension two, giving exactly 88 inputs with two V zeros. On the three nonzero inputs of the common kernel both g maps are edges; this lowers their edge-union count by at least three to 165, so at least 90 nonzero inputs have no g edge. Contradiction.

For (1,1,2,3) the combined rank is at least six, as the common kernel has dimension at most two. If combined rank seven, the map is onto a seven-dimensional space and the number of inputs with exactly two zero blocks is 84; the common kernel gives at least one edge-overlap input, so at least 88 nonzero inputs have no g edge. This is impossible. If combined rank six, the image is a hyperplane in the direct sum of the four image spaces of dimensions 1,1,2,3. Its sole linear relation must use at least two blocks, since each individual map is onto its own image. Within each involved block change binary coordinates so its nonzero coefficient is the first coordinate; this preserves the zero/nonzero tests. There are 11 different supports. The following exact counts of inputs with exactly two zeros, including the multiplicity four of the common kernel, follow by enumerating the 128 vectors in the ambient direct sum:

| Relation support (bit mask of the four blocks, ranks 1,1,2,3) | Exactly two zeros |
|---:|---:|
| 3 | 88 |
| 5 | 68 |
| 6 | 68 |
| 7 | 48 |
| 9 | 76 |
| 10 | 76 |
| 11 | 72 |
| 12 | 80 |
| 13 | 84 |
| 14 | 84 |
| 15 | 96 |

At rank six the common kernel again has three nonzero inputs on which both g maps are edges, so at least 90 nonzero inputs have no g edge. Thus only the **full four-block-supported relation** (mask 15) remains when g ranks (6,6) and the V ranks are nonzero.

This addendum does not exclude the rank-zero V profiles at g ranks (6,6), the remaining full-support relation, the lower g ranks (at least one <=5), or the case of three affine L predicates none of which is full. It narrows the earlier seven-high-column gap without asserting its closure. The short integer replay independently verifies the support table, independent-product counts and the kernel-size arithmetic. No Lean or unrestricted proof.
