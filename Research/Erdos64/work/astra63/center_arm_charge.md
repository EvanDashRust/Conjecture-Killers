# Paying for the third arm with the two sides of its own ladder

The arm may have only one parity and it can end at a repeated vertex of a packing. This does not require a virtual connector, a projection of a repeated label to distinct copies. Use [the simultaneous signed cycle theorem](signed_graph_cover.md) on the actual packing. All graphs in the physical assertions are finite and simple. All lengths are edge counts and all paths and cycles are simple.

## A finite test

Take h disjoint paths with m vertices in a dyadic-free graph. Mark disjoint positive-length closed intervals on those paths, in pairs \(X_i,Y_i\), called rails. All intervals are vertex disjoint across pairs as well. Cut each of the two rails at an interior vertex, \(x_i\) and \(y_i\), into two nonempty halves. Pair the halves of X with those of Y in either bijection. Write these halves \(X_i^-,X_i^+,Y_i^-,Y_i^+\) in matched order. Make the following assumptions.

1. For each half one may replace the whole half between its own ends by a path with any even length gain in \([u_i,v_i]\) over that half, with \(0\le u_i\le v_i\) even. On the packing only that half and the **strict interior** of its matched half may be used. No two half replacements in the same pair i need work together.
2. One further arm goes from \(x_i\) to a target \(z_i\) on the packing outside **all** rails. The target may repeat. Internal vertices of each arm avoid the packing. The chosen arm length menu \(A_i\) is nonempty, of one parity, with extremes \(a_i,b_i\). Successive prices in sorted order differ by at most \(v_i-u_i+2\). The menu may be a singleton.
3. Off the packing the arm supports are private across i. The replacement supports off the packing are private across i and miss **all** the arm supports, including their own. One may ignore any other edges of the physical graph.

Use the score
\[
                     \sigma_i=b_i-2a_i+v_i-2u_i .
\]
Discard arms of nonpositive score. Add one edge \(x_i z_i\) per retained arm to the disjoint paths, with bit the parity of its price. Path edges have bit one. The graph is simple since the centers are private and their two path neighbors lie in their own rail. Call an arm active if some bit-zero simple cycle in this graph uses its edge.

**Then**
\[
                 \sum_{i\ {\rm active}}\sigma_i\ \le\ 33 (m-h).     \tag{1}
\]
If there are g disjoint source intervals in the packing, each containing the X rails assigned to it and missing their assigned targets, at most \(2g+2(h-1)\) retained arms are inactive (for \(h\ge1\)). In particular the number with score at least \(w>0\) is at most \(33(m-h)/w+2g+2(h-1)\).

## Proof

On a bit-zero cycle containing arm i, exactly one X half at its center is traversed, since there is just one more cycle edge there. It is traversed all the way by degree two internally. The Y rail is either traversed in full or unused in edges. Thus **exactly one** of the two matched pairs of halves has exactly one member traversed. If Y is unused take the traversed X half. If Y is used take the Y half opposite the unused X half. The latter is the reason to prepare both rails on both sides. The opposite half's interior is completely absent from the cycle, even when its center is on the cycle. No assumption about which way the route turns at a target is necessary.

Replace that half and realize the arm independently, for every arm edge of the cycle. These operations preserve a single physical simple cycle. In fact all the changed segments meet the retained cycle only at their retained ends, including when two meet at a center. Their new interiors are mutually disjoint by the two privacy requirements and use of only one half at i. The set \(A_i+[u_i,v_i]_{\rm even}\) fills the step-two interval with extremes \(a_i+u_i,b_i+v_i\) by the gap hypothesis. If the cycle uses l packing edges, all even prices between
\[
                    l+\sum (a_i+u_i),\qquad l+\sum(b_i+v_i)
\]
occur. The lower end is at least four by simplicity and parity. Hence \(\sum\sigma_i<l\), since otherwise this interval reaches twice its lower end. Test use of each arm edge in the signed theorem, multiply this inequality by its circuit weights and sum. The total load on path edges is at most \(33(m-h)\). Positivity allows extra occurrences, giving (1).

To count exceptions extend the packing by a maximal forest of arm edges between its components. There are at most \(h-1\) such tree arms. Each remaining inactive arm has odd fundamental cycle. The tree paths of two such arms are edge-disjoint. Otherwise the two odd cycles have a common nonempty tree path as intersection, and their symmetric difference is a single balanced simple cycle containing both. Here the intersection of two tree paths is connected if nonempty, including their common vertices. Every remaining interpath arm uses at least one tree arm on its fundamental path. Of those within one physical path, a fundamental path from a given source interval to outside it uses one of at most two boundary edges. This proves the count.

If both parities with the stated gap and score are offered at every arm one can instead choose the bits to make all fundamental cycles balanced. At most \(h-1\) arms need be excepted and the coefficient 33 can be replaced by one. Indeed assign tree-arm bits arbitrarily and the others to balance their tree paths. Give the cycles of an edge-disjoint decomposition of a uniform binary cycle-space vector twice their expected occurrence weights. All cycles are balanced and every nonbridge edge has load one. Use the smaller guaranteed score for the two bit choices.

## Rich rungs with possibly just one parity

Apply the setup of [thin traversals](thin_traversals.md) to a selection at a common large scale \(D\), and write \(L=\log(2D)\). Consider its disjoint matched bin pairs with opposite-ordered private rungs. Require a maximum in \([D,2D]\), a translated bounded menu of gcd one or two and width at most fixed K, and at least \(L^{200}\) prices on every rung. There is **no second parity requirement**. Take
\[
                    r=\lfloor D/L^{30}\rfloor,\qquad W=rD .
\]
Call an interior rank usable if from its X tip it supplies a private arm to A outside its own two bins with a same-parity set of prices \(A_i\) such that
\[
           2a_i-b_i\le W/40,\qquad
           \max{\rm\ successive\ gap}\le W/25 .                  \tag{2}
\]
Include all access costs in this test and count the gap of a singleton as zero. The arm must be internally off A and its support private from other rank supports except for its target, with no restriction on sharing with its own rung. For arms chosen from either tip split by the choice. As usual the label can repeat and no bound on \(b_i\) is imposed.

Suppose there are \(O(m/D)\) bins and \(h=O(m/D)\). Then the number of usable ranks among the matched ladders is
\[
                           O_K(m/L^{30}).                       \tag{3}
\]

For the proof, choose one arm at every usable rank. Color bins independently with two colors and retain ranks whose two bins have color one and whose target bin has color two. Some coloring keeps at least \(1/8\) of the ranks. In each ladder omit the first and last \(r+2\) positions. Greedily select retained centers at rank distance at least \(2r+5\), losing at most \(O(r)\) per chosen center in addition to the boundary loss. Make each pair of rails end at positions \(r+1\) on either side of its center, with the two halves matched by rank. Each half has r strictly interior rungs, none at the center.

On either half the [even-gain construction](active_rail_charge.md#realization-at-different-rung-scales) gives all even gains between \(.005 W\) rounded up and \(.09 W\) rounded down to even. For precision, here r can be below the first stated shorter-ladder threshold there. Use the same two banks of \(\lfloor D/L^{33}\rfloor\) ranks rounded down to even, each \(o(r)\) and diverging. After thinning to one class of the three bits, at least \(r/8\) ranks remain. The first bank gives an even step grid of width \(\Omega_K(D/L^{33})\) by the bounded menus. The second, with same-parity differences between \(L^{50}\) and \(D/L^{40}\), increases that width to \(\gg D\) with jumps smaller than the first width. See [the bank calculation](shifted_spoke_windows.md) for the bits. The initial gain starts at most \(o(W)\) above zero. A possible loss of D in same-rail gaps is harmless. Add pairs at maxima with even changes of size at most \(5D\) to reach at least \((1/8-o(1))W\). These paths use opposite-rail gaps strictly between the ends. Thus each selected center satisfies the finite test with score at least \(W/25\), for D large. Apply (1) with g at most the number of bins. This costs \(O(m/W+m/D)\) centers. Restoring discarded positions gives (3).

In the matched-ladder extraction of thin traversals a contrary scale supplies \(\Omega(m/L^8)\) ranks, so the loss (3) is negligible. Every remaining rank for which the third contact is available as there requires **all** its arms under test to fail (2). In particular every such admissible private route internally off A must have length greater than \(W/40\), even when no uniform upper bound is available on traversal lengths within the attached module. For the remaining cases of section 1 there the access to the spare costs at most \(2D+1\), the target is outside the two bins by optimality, and disjoint assignments from different ranks have the required privacy. Here a passage from the spare stays in the selected module up to its last edge and cannot use any intermediate label. This gives no lower bound on distance in the unrestricted graph. If such a spare-to-target menu in one parity has extremes \(d,b\), with \(b\ge2d\) and all its gaps at most \(W/25\), then prepending the access passes (2). The same holds for a single spare price at most \(W/50\).

The conclusion is a restriction on **actual long approaches and the price gaps of attached arms**, even if the bare rung is bipartite and the individual label folds fail. Large diameter or a large number of prices alone cannot verify (2). This proof does not address all the single-joint records, the rank-sparse bare menus, or the finite-order gap for #64. The proof and the change in bank size received a separate reading. No Lean replay.
