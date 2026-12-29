# A uniform size bound at fixed circumference on the finite-side branch

29 December 2026 UTC. Written argument under the hypotheses of [patch enlargement](weak_all_pairs.md#where-enlargement-can-fail) for actual openings. The first assertion below is finite and uses the existence of actual replicas. It is not a relabeling of the true physical graph.

Let \(F=G-Y\) where \(Y\) includes both marker ends and \(G\) is a genuine opened logical atom below \(N\). Suppose \(B\subseteq F\) is a 2-connected block with one possible attaching site \(x\), all its sites other than \(x\) having complete stars counting spokes to \(Y\). No such site has two neighbors in \(Y\). Let \(H\) be the set of actual labels at those spokes, not counting direct spokes from \(x\). Each pair of distinct sites in \(B\) admits a menu of simple through prices with difference gcd one or two. This is supplied by [the one-joint lemma](leaf_gcd.md) if the arm tests hold. Actual passage choices within a repeated copy may use any one of these menus. Use only the chosen weak intervals and bare steps.

**Claim.** Fix \(b\ge3\) and suppose the logical circumference of \(B\) is at most \(b\). Suppose there are at least \(\max(1,\binom{|H|}{2})\) copies of this pattern with the **same actual label assignment** and chosen interval data, disjoint off the labels including at their joints. There are explicit functions \(h_b,v_b\) independent of all the prices and of the number or degrees of the labels such that
\[
                         |H|\le h_b,\qquad |B|\le v_b.            \tag{1}
\]
It actually suffices to have that many copies for any \(h_b+1\) distinct labels. Both bounds therefore hold throughout the local limit of the finite-side branch. An order bound on each individual occurrence fixed before taking a limit is not an input to the constants.

## All label pairs at once

Put \(s=b^2+2,\ U=5s\). Every simple path in \(B\) has at most \(b^2\) edges. Its two ends have distance at most \(b\) by 2-connectivity. Between consecutive intersections with a shortest path, the displacement on the original path is at most \(b\) by the simple cycle or common-edge test. Sum these displacements.

Choose one incidence inside \(B-x\) for each name. The chosen sites are distinct. For each unordered pair of names take a private replica, using just the two spokes and a path between their sites in that replica. All the paths under consideration have at most \(s\) logical steps. Different pairs have fully private interiors, not only separate menus. Every simple projected circuit therefore lifts with its independent real choices. This is the clique case of [Vivian 416, second addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/052cb389/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-416-Second-Addendum.md). Here is a quantitative proof for these cliques that avoids a palette count exponential in the number of possible prices.

Color a pair red if **some** path above has sum of chosen lows at least \(2s\). Four mutually red names give the [seven intervals](disjoint_rails_loss.md#seven-intervals) with bound \(s\), since each path interval has signed cost at most \(s\). Otherwise the Ramsey recurrence gives \(k\) mutually blue names whenever the total count is at least \(\binom{k+2}{3}\). On blue pairs the entire chosen menu of all paths is inside \([1,U]\), since every lower price is below \(2s\) and the total upper is at most twice lower plus \(s\).

## The parity and the numerical threshold

Keep half the blue names, all with a bare representative spoke, or all with an active one. If every selected spoke is active, each pair has difference gcd one. If the spokes are bare and the block has an active edge, this is again true, by a simple passage through that edge. If the block is entirely bare and nonbipartite, each pair admits both parities by disjoint first-hit links to an odd cycle. The assumed difference gcd then gives one. In the remaining bipartite case every pair has difference gcd two and the sum of the minima on every projected cycle is even, by the bipartition of the **same** labeled block. The fact that the actual copies are different does not affect these parities.

Here is an elementary interpolation calculation. For \(j\ge 4U^2\) such menus, subtract the minima and divide by the common difference gcd \(d=1\) or 2. Each normalized menu contains zero, has gcd one and has positive width at most \(U\). Reserve \(2U\) menus of one common width \(w\), available by pigeonhole. Use \(w-1\) further menus modulo \(w\). Their sum fills every residue. Indeed adding a menu to a nonempty proper residue set increases its size because the menu includes zero and generates the group. A residue representative costs at most \((w-1)U\). The \(2U\) equal widths give all multiples of \(w\) up to \(2Uw\). Thus the two groups together cover \([(w-1)U,2Uw]\) and lose at most \((w-1)U\) at either end of their aggregate range. Every unused menu now adds its entire width by its extremes alone. In original units a loss \(E=2U^2\) at each end is sufficient.

Take \(j_0=8U^2+8U,\ k=8j_0,\ h_b=\binom{k+2}{3}\). If there are at least \(h_b\) names, take \(4j_0\) blue names with the common spoke condition. In any cyclic order let \(L_j\) be the sum of pair minima on its first \(j\) names closed to the first. For \(j_0\le j\le4j_0\) every even price in \([L_j+E,L_j+j-E]\) is realized since each width is positive. Each insertion changes \(L_j\) by at most \(2U\) in absolute value, so these even intervals overlap. Rotate the full order so its first \(j_0-1\) consecutive edges have total at most \(L_{4j_0}/4\), by averaging. Then
\[
                    L_{j_0}+E\le L_{4j_0}/4+U+E<L_{4j_0}/2
\]
because \(L_{4j_0}\ge4j_0\). Hence the union hits a dyadic, impossible. Thus \(|H|<h_b=O(b^{12})\).

## One actual occurrence and the limit

On one original occurrence order a depth-first tree of \(B\) from \(x\). It has at most \(b^2\) edge levels. Delete \(H\), \(x\), and all the levels already counted as a boundary of size \(s_0\), where \(x\) is counted once. All remaining components have full stars counting this boundary. Distinct unexplored subtrees cannot have cross edges by the depth-first property. There are at most \(2s_0\) components. Indeed keep them with the boundary and just the edges incident to them. Some used boundary site has degree at most two, since otherwise full restoration gives a graph of minimum degree at least three below \(N\). Remove that boundary site and all components incident to it, at most two, and continue. Use a separate deletion of any unused boundary sites. Thus the next level at most triples the accumulated bound, and
\[
                             |B|\le v_b=(h_b+1)3^{b^2}.
\]
This uses actual stars and the true restoration. Nothing is contracted or repriced in that comparison.

For the limiting assertion in [the enlargement alternative](weak_all_pairs.md#where-enlargement-can-fail), fix a finite occurrence first. For each fixed pattern size, ambient degree bound in \(F\) and chosen price bound, the [replica argument](leaf_label_recurrence.md#1-a-finite-pattern-can-be-repeated-with-its-actual-label-names) gives arbitrarily many simultaneous copies in the original finite graphs. The argument also works for occurrences that are not preselected, since at bounded ambient degree each intersects only boundedly many occurrences. Fix also the distance to the uniform site before transfer. Every finite occurrence in the limiting locally finite graph has some such finite bounds. Countable exhaustion applies. The bounds \(h_b,v_b\) obtained **after** transfer are independent of all those preliminary cutoffs.

A separate consequence is that each such block has exactly two incidences at \(x\) inside the block, even after physical expansion, when recorded with those incidence flags. This follows from the [repeated-joint comparison](repeated_leaf_groups.md#2-two-incidences-at-a-repeated-joint). The argument does not bound the number of copies of a label, the diameter of a tree connecting blocks, or a price outside the chosen intervals.
