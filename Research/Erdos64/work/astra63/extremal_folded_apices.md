# A pair of giant three-contact chambers at the least sparse-prefix ratio

31 December 2026 UTC. This is a conditional extremal argument in the class of ordinary raw bodies. It does not use a parental upper bound on the **order** of a new minimum and does not identify different deficiency classes. The actual two turns must have a common sparse test of the stated parity, or separate ordinary sparse tests. The terminal witnesses used to test sparsity never need to be mutually disjoint. The two large prices used at the very end do have to lift together.

## 1. Minimum ratio and the threshold loss

Suppose there is a sequence as in [sparse rigid sealing §1](sparse_rigid_sealing.md#1-setup-and-conclusion). Thus each X is a simple dyadic-free ordinary raw strictly below the one-defect minimum N, with two bivalent terminals, all remaining sites full, and 2-connectivity. Its maximum terminal price \(p_X\) satisfies \(cH\le p_X\le CH\) for some fixed positive constants and \(H\to\infty\). The number of terminal lengths through H of one parity is \(o(H)\).

Let \(\rho\) be the infimum of the **limits** of \(p_X/H\) over all such sequences with a positive finite limit. Passing to subsequences is allowed. Then
\[
                              1\le\rho<\infty .
\]
A positive limit less than one contradicts [linear raw parity](linear_raw_parity.md#1-theorem) on the complete price menu. By choosing one sufficiently late example from each approximating sequence with growing H and error ratios tending to zero, obtain a sequence at limit \(\rho\) itself. A varying sparse parity poses no problem since there are just two choices. Fix this extremal sequence.

For any constant \(0<\gamma\le1\), suppose we have a connected simple dyadic-free two-terminal physical graph F of order strictly below N, full except possibly at its two poles. Write \(L_F\) for its entire path menu between the poles, and suppose
\[
 \min L_F=o(H),\qquad \max L_F=O(H),\qquad
             |L_F\cap[1,\gamma H]\cap(\sigma+2\mathbb Z)|=o(H).        \tag{1}
\]
Then
\[
                  \max L_F=o(H)\quad\text{or}\quad
                  \max L_F\ge(\gamma\rho-o(1))H                      \tag{2}
\]
in the subsequential sense. More precisely on any family with uniform hypotheses, all members with maximum at least \(\tau H\), for any fixed \(\tau>0\), satisfy the second inequality uniformly.

To prove this, use the [block-chain comparison](general_pole_geometry.md#physical-bodies-and-decomposition). Off-chain parts at a single joint are impossible by the one-defect argument after pruning a possible leaf there. A nonbridge block is an ordinary raw with bivalent end contacts. Each is an actual graph strictly below N. The possible leads and all bridges are counted at their real prices, so
\[
                        L_F=u+\sum_j A_j ,
\]
where u counts edges and \(A_j\) are the genuine raw menus. The number of terms and u are \(o(H)\), by the minimum. If \(\max L_F\ge\tau H\), one raw must have maximum bounded below by a positive fraction of H after subselection. Otherwise take raw terms in order up to first reaching total maximum \(\min(\gamma,\tau)H/4\), fixing all others at minima. The overshoot and the fixed costs are \(o(H)\). In each chosen term use the parity with the required total after adding the fixed costs. This means choose a parity for each term with the prescribed **sum** of parities. Both choices exist in each. By linear raw parity, the number of resulting sums is at least a constant times the chosen total minus the number of terms, by ordinary integer addition. This contradicts (1).

For such a macroscopic raw, fix all other terms at minima. The common shift \(w\) is \(o(H)\), and all prices of parity \(\sigma-w\) through \(\gamma H-w\) in the raw are sparse. Its maximum is \(O(H)\) and \(\Omega(H)\), so the definition of \(\rho\), using the new threshold **\(\gamma H-w\)**, applies. This gives (2). In particular a genuine price loss \((1-\gamma)H\) is paid as a factor \(\gamma\) in (2). It cannot be dropped as a small shift unless \(\gamma\to1\).

## 2. Chambers in the same rigid opening

Use an actual rigid occurrence Y inside X, with completed simple 3-connected logical graph R, incoming marker e, and honest private slots on the other edges. Every simple cycle of R through e lifts, on omitting e, to a terminal path of X with all independent slot choices. In particular its price cannot exceed \(p_X\). Assume the usual hypotheses that all simple logical paths avoiding e have true maxima \(O(H)\), and paths of \(o(H)\) logical edges have true minima \(o(H)\), as in [sealing §2](sparse_rigid_sealing.md#2-a-large-raw-in-a-short-expensive-passage).

Fix two logical sites y,z. Consider **pairwise disjoint** nonempty connected logical open regions \(D_i\), all disjoint from y,z and the ends of e. For each \(D_i\) its entire neighborhood in R is \(\{x_i,y,z\}\), these three distinct. All \(x_i\)'s are outside every open region, possibly repeated, and all contact edges are restored. Keep the full physical expansions of the edges internal to the region and those from it to the three contacts, with no edges between the contacts themselves. Assume the stars of all open sites are full, including every physical interior site. For two contacts u,v let \(A^i_{uv}\) be the set of lengths of proper passages, with their interiors inside the expanded open region. Thus no such passage visits the third contact. Put
\[
                  M_i=\max \big(A^i_{x_i y}\cup A^i_{x_i z}\big).
\]

Fold y,z of this single region to a new terminal r. Declare failure on a duplicate or a dyadic cycle. There are at most \(O(\log(2+H))\) failures. Indeed each failure gives a y,z path of power length, including two, in its actual region. **This path may visit the joint \(x_i\)**. It has length \(O(H)\) since logical endpoints force traversal of whole slots. Two at one power with different joints would give an actual cycle of twice that power. For any common triple of contact sites x,y,z there are at most six regions. The real logical graph with e omitted is 2-degenerate, since a subgraph of minimum degree three would expand on its whole slots to a forbidden physical subgraph below N. In an order with at most two later neighbors per site the earliest site in each region has degree at least three, so has an earlier neighbor among x,y,z. Each of these three contacts can pay for at most two regions. This proves the failure count also with repeated joints. The fold does not insert a slot or impose an extra edge.

At every success we have the following facts.

* The folded graph F is simple, dyadic-free, connected and strictly below N. It uses only a subgraph of the original physical X, followed by the identification that saves one vertex. All its interior sites are full since there were no duplicates. At r there are precisely two physical incidences, one from each original contact. There are at least two, and more would violate the one-defect test, pruning a possible leaf \(x_i\) first. In that pruning the neighbor is an interior site and the degree of r is unchanged. The same one-defect argument bounds the degree of \(x_i\) by two. This uses the physical degrees, not the logical ones.
* The true menu \(L_F\) from \(x_i\) to r is exactly \(A^i_{x_i y}\cup A^i_{x_i z}\). A path to r terminates at its first visit to either original contact. The expansion of any of its proper lifts uses only complete slots and does not return to \(x_i\).
* Already in the logical graph on \(D_i\cup\{x_i,y,z\}\) retaining just the indicated edges the only possible lost stars are its three contacts. The [sparse logical detour](sparse_logical_detour.md#statement) and \(O(H)\) path maximum imply logical distance \(o(H)\) between these contacts. A shortest route from \(x_i\) to the **set** \(\{y,z\}\) is proper and has true minimum \(o(H)\). Thus the minimum and maximum requirements of (1) hold uniformly.

Suppose for the successful regions the two proper menus have only \(o(H)\) prices of **the same parity** through \(0.9H\), uniformly. This is automatic when both have sparse ordinary counts there. It also holds if each proper passage, using the same outside cost for each option at one destination, can complete to a sparse ordinary test with this much budget left. In the parity-only version the two translation parities must coincide after accounting for the target. The criterion is on the prices in the actual region. It permits, for instance, outside costs up to \(H/10\) in tests with original budget H.

Then for any fixed \(\tau>0\), at most **eight** successes can have \(M_i\ge\tau H\) eventually. In particular on deleting a bounded number of successes the maxima tend uniformly to \(o(H)\). The same conclusion applies to the greatest price between any two contacts, since a proper y,z passage has length at most \(2M_i\) by joining \(x_i\) to its first interior hit. The open region including slot interiors is connected: removing an outer contact from its incident slot leaves every retained part attached to the inner pole, by the whole-slot structure.

## 3. Two simultaneous turns

By (2), every such large success has \(M_i\ge(0.9\rho-o(1))H\). Group the indices by which of y,z attains \(M_i\), calling that contact y after exchange if necessary, and by whether
\[
                  T_i=\max A^i_{yz}\ \ge\ \rho H/4.
\]
In any one of the four groups three indices are impossible.

If \(T_i\ge\rho H/4\), specify a y-incidence in each of three different regions. Some two lie with e on a simple cycle in R by [the three-edge criterion](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Indeed each first choice has at most one incompatible third edge. For these two regions the cycle enters from y and exits at \(x_i\) or z. There is one detail here. The cycle may use **two consecutive excursions** in the same region, through the intermediate contact \(x_i\). Only \(x_i\) can be intermediate, because each of y,z has only one incident edge into this region. Compress such a pair to one proper y,z transit. The omitted site is then not needed elsewhere on that simple cycle. With three contacts there is no further visit. Now at least one selected region uses the turn from y to its \(x_i\), since two y,z transits would already close a circuit without e. Replace both used transits by their true maxima between the indicated contacts. This gives a combined price at least \((1.15\rho-o(1))H\), impossible.

If \(T_i<\rho H/4\), both \(x_i,y\) and \(x_i,z\) have proper maximum at least \((0.65\rho-o(1))H\). To see this join z to a longest proper \(x_i,y\) transit at its first interior hit. The portion toward y plus the approach is a proper z,y passage of length at most \(T_i\), while the other portion plus the approach is a proper \(x_i,z\) passage. Now the incidence criterion alone is insufficient, since a forced incidence at \(x_i\) could be the internal link between two consecutive excursions, leaving only a short y,z turn after compression. Instead use the following structural fact directly. It gives a combined price at least \((1.3\rho-o(1))H\), again impossible.

### A structural fact for three chambers with two common contacts

Let three of these chambers have high turns from their \(x_i\)'s to **either** y or z. In R some cycle through e can use two of those high turns, one per region. Only the three **actual** chambers, their three-contact geometry, 3-connectivity and the logical degree three of the marker ports are needed for this fact.

The contacts y,z are not incident to e, since each has three neighbors in the indicated interiors. Remove y,z and the three interiors. The remaining graph T is connected and contains e: deleting y,z left a connected graph in which each chamber could attach only at its \(x_i\). All the \(x_i\)'s remain. Let B be the block of T containing e, allowing a bridge. Each \(x_i\) projects to its first site of B, using itself if on B. If two projections differ then there is a simple path in T between the corresponding \(x_i\)'s through e. Indeed use separate accesses and a path between their B sites through e, possible by 2-connectivity or immediate for a bridge. Complete it by the two high turns via y.

Suppose therefore that all three projections coincide at a. We will use the following observation. If a vertex r of T is not incident to e and two \(x_i\)'s are r or in components of \(T-r\) away from e, join those two \(x_i\)'s by a simple path through just their components and r, allowing length zero. In \(R-r\), which is 2-connected, take a simple y,z path through e. This is possible by disjoint approaches to the endpoints of e, or by subdividing e. Its open part lies entirely in the component containing e after also removing y,z. That component misses the two chosen \(x_i\)'s, their joining path and both chosen interiors. Indeed after y,z are removed a chamber could only attach to its own \(x_i\). Thus complete a cycle using both high turns, one to y and the other to z. In particular the observation applies to \(r=a\) unless a is incident to e.

Finally take a incident to e. At most two of its incidences other than e are available. Each index with \(x_i=a\) consumes one of these. Each component of \(T-a\) away from the other end of e containing some \(x_i\) consumes at least one as well. Thus some such component C contains at least two indices. If only one edge joins a to C, its end r in C satisfies the observation, as does a repeated projection to the same \(r\ne a\) on any block at a inside \(C+a\).

The remaining possibility is that both edges from a other than e enter C and all three \(x_i\)'s project to **distinct** vertices \(u_i\ne a\) of the block of \(C+a\) at a. This block is unique since C is connected, and it is 2-connected since two edges to C lie on a common cycle. By the two disjoint paths theorem inside this block there are disjoint paths between \(\{a,u_1\}\) and \(\{u_2,u_3\}\), in some pairing. Thus a can reach one \(x_t\) while the other two \(x_i,x_j\) are linked disjointly. Append the accesses in their separate branches. From the other end of e go in \(R-a\) to the first hit of \(\{y,z\}\). Its open part stays in the component on the e side, by the same component argument. The path through e to a and on to \(x_t\) can continue through chamber t to the opposite one of y,z. Close through the other two high turns and their joining path. This is a simple cycle through e with those two proper transits, as required.

In all these forms, true slot expansions of different chambers and of the remaining path are private except at explicitly joined contacts. The comparison does not claim that a cycle containing two arbitrarily selected edges of the chambers would keep two expensive directions.

## 4. Scope

The proof counts at most eight macroscopic successful chambers in the same opening at the two common labels, in addition to the logarithmic failed folds. The estimate for failed folds includes the six-region charge for repeated joints, added on review on 31 December. It works uniformly over a forest of simultaneously disjoint chambers even when their attachment sites \(x_i\) repeat. It does not apply (1) to an artificial body larger than or equal to N. It does not assert that a blocking set of \(o(H)\) such chambers can simply be ignored in a passage through the obstruction. Their removal must still be charged as real damage or their actual prices paid elsewhere.

[Finite controls](check_extremal_folded_apices.py) and [receipt](check_extremal_folded_apices.txt) check both incidence conclusions by enumerating actual cycles on small trivalent-chamber graphs, including the marker-bridge child-block case. They do not verify the extremal argument.
