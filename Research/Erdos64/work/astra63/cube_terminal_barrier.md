# Linear treewidth and linear longest path need not give a linear expander subdivision

31 December 2026 UTC. An obstruction to a purely graph-theoretic inference after [the subdivision exclusion](subdivision_expansion.md). This is a family of comparison graphs, **not** counterexamples to Erdős–Gyárfás. The versions with large minimum degree contain ordinary dyadic cycles. The version with all dyadic cycles excluded has many bivalents.

## 1. Claim and variants

There are sequences of finite simple graphs with parameter M tending to infinity such that

* treewidth is \(\Omega(M)\), even with the separator demand supported on just M prescribed vertices,
* every simple path has length \(O(M)\),
* there is no subdivision of a graph of order \(\Omega(M)\) and fixed positive vertex expansion, with no bound on its degree or on its edge-subdivision lengths.

They may simultaneously be required to be 3-connected, have minimum degree three and degeneracy at most three. One can instead open a real edge with trivalent ends in that example, leaving two bivalents, all other sites full, and the same conclusions on paths, separators and topological models. A different variant is 2-degenerate and avoids **all** dyadic cycles, with an unbounded number of deficient sites. The construction will also give a dense expanding ordinary minor of linear order, distinguishing such a minor from a topological model.

## 2. Two elementary cube facts

Let \(s\ge2\) be integral. Pick two uniform words \(y,z\in\{0,1\}^d\) by making their coordinates independent across positions, with joint law at a position given by an identical fair bit with probability \(1-1/s\) and two fresh independent fair bits with probability \(1/s\). For subsets A,B of the cube with uniform measures a,b we claim
\[
                       \Pr(y\in A,\ z\in B)\ge (ab)^s.          \tag{1}
\]

Here is a proof needing no external inequality. For nonnegative two-point functions f,g, with bit arguments coupled as above, we have
\[
                    \mathbb E[f(y)^s g(z)^s]
                             \ge(\mathbb Ef\,\mathbb Eg)^s .
\]
By continuity and scaling take strictly positive f,g of mean one, with values \(e^{\pm u}/\cosh u\) and \(e^{\pm v}/\cosh v\). Reversing the order in one pair if necessary decreases the expectation, so use \(u,v\ge0\) and opposite signs. Put \(a_0=\cosh(u-v), b_0=\cosh(u+v)\). After clearing the denominator we need
\[
      (1-1/(2s))\cosh(s(u-v))+(1/(2s))\cosh(s(u+v))
                       \ge ((a_0+b_0)/2)^s .
\]
For \(A=\cosh w\ge1\), the binomial expansion gives
\[
   \cosh(sw)\ge A^s+\tbinom s2 A^{s-2}(A^2-1)
                   \ge 1+s(A^s-1).
\]
Indeed \(1-A^{-s}\le(s/2)(1-A^{-2})\) by convexity. The last lower bound for the two summands in the preceding test gives at least \((a_0^s+b_0^s)/2\), which suffices. For (1), induct on d using the two-point functions of conditional densities in the two last-bit sections, with the empty word as the base case.

We also use a crude distance bound. On any subcube with at most d free coordinates, distance f to a set of conditional density at least \(\theta>0\) has variance at most d, since successive conditional means after exposing one bit at a time have orthogonal increments bounded by one. The mean is at most \(\sqrt{d/\theta}\) since f vanishes with probability at least \(\theta\). In particular the probability the distance exceeds r is at most \(\sqrt{d/\theta}/r\).

## 3. The incidence graph with many common neighborhoods

Let
\[
     d=2^{60s},\quad M=2^d,\quad L=2^{12s},\quad
     r=2^{35s},\quad \theta=25^{-s}.
\]
Use M original terminals, one per word of the d-dimensional cube. For each of \(ML\) other vertices h, independently choose a uniform center x and a mask S in which each coordinate is included with probability \(1/s\). Join h to all words differing from x only in S and in at most r positions. The minor change to the masks specified below ensures at least three neighbors at every h.

For any two disjoint terminal sets A,B each of size at least \(M/5\), a random h has center in A and at least one neighbor in B with probability at least \(\theta^2/100\) for sufficiently large s. To see this work first with an untruncated mask. Conditional on the subcube obtained by fixing the nonmask bits of x, the center x is uniform. Call the two conditional densities a,b. By taking two independent points in this subcube and applying (1), \(\mathbb E(ab)\ge\theta\). Thus with probability at least \(\theta/2\) both densities are at least \(\theta/4\). On such a subcube the probability of a center in A within distance r of B is at least \(\theta/4-4d/r^2\). Indeed the mean distance to B is at most \(2\sqrt{d/\theta}<r/2\) for large s and its variance is at most d. Thus the error term in this assertion is \(o(\theta)\) by Chebyshev. This gives the claim before truncation. The chance \(|S|>2d/s\) or \(|S|\le1\) is \(O(s/d)\) by Chebyshev. This is \(o(\theta^2)\). For these exceptional masks simply replace S by a fixed two-element mask. This is the only repair and gives every h at least three neighbors.

We have \(\theta^2 L=(4096/625)^s\to\infty\) and \(Lr=o(d)\). The mean count for every prescribed A,B now exceeds \(100M\) eventually. The events over h are independent. If X counts them, then \(\Pr(X\le M)\le 2^M\mathbb E\,2^{-X}\le2^M\exp(-\mathbb EX/2)\). There are at most \(3^M\) ordered pairs of disjoint sets. Thus we may fix an incidence graph in which for **every** A,B there are more than M such h.

Partition the d coordinates into s groups as evenly as possible. At each terminal x add three extra h's for each group, centered at x with that group as mask. The total number of h's is now \(M(L+3s)\). The mask bound still holds and every hypercube edge between terminals has at least three distinct two-step realizations. Each terminal has at least \(3s\) neighbors. The resulting bipartite graph B is 3-connected. After any two site deletions the remaining terminals are connected by the 3-connectivity of the hypercube and the two-step realizations, and every remaining h still has a neighbor. The cube fact also follows by induction starting with dimension three: two half-cubes after the losses remain connected for dimension at least four and a surviving edge crosses between them.

## 4. Treewidth, path length and the ordinary minor

Every simple path in B has at most \(2M+1\) sites since the original terminals form a vertex cover. No cut of fewer than \(M/10\) vertices can leave every component with at most \(2M/3\) original terminals. Otherwise select two disjoint unions of components with at least \(M/5\) terminals each. If some single component has that many, the rest suffice for the other union. If none does, accumulate components until the threshold is first reached. More than M different h's have neighbors in both unions, impossible. Thus the treewidth is \(\Omega(M)\), since any tree decomposition gives a bag balancing prescribed vertex demands by assigning each demand to one of its bags and taking a weighted centroid.

Contract each h onto its own center x and simplify. For any two disjoint A,B as in §3, some contracted h centered in A touches B. The resulting graph on M terminals therefore has no cut as above either. It has a fixed-rate expanding subgraph of linear order. Otherwise, starting with this graph and while its order exceeds \(2M/3\), peel sets of at most half the remaining order with exterior ratio below \(1/20\). Record their outside neighbors, keeping them in the graph for the moment. The total neighbor count is at most \(M/20\). Their union separates the successive peeled sets and the residue into pieces of size at most \(2M/3\), a contradiction. Thus even an expanding **ordinary minor** of linear order is present.

## 5. Excluding the topological model

Suppose a graph J on \(m\ge cM\) vertices has a subdivision in B for some fixed c. We show a separator of order \(o(M)\) in J **provided \(m=O(M)\)**. The upper bound is automatic for fixed positive expansion, by the linear DFS stack applied before lifting a path. Give each branch site its terminal word or, at h, the word of its center. A word occurs at most once as an original terminal but could in principle have many h's with this center. To avoid any multiplicity assumption, we choose the random instance in §3 with an additional event.

For each word the random count of h's centered there has mean L. The probability this count is at least \(2d\) is at most \(\exp(L)2^{-2d}\) by the generating function at 2. A union over \(M=2^d\) words still gives \(o(1)\). This is simultaneous with the events already used, so every multiplicity including the deterministic additions and original terminal is at most \(3d\) for large s.

Choose a uniformly random branch site of J. Its word has binary entropy at least \(\log_2(m/(3d))\ge d-O_c(\log d)\) by the multiplicity bound. By the sum of coordinate entropies, all but \(O_c(\log d)\) coordinates split the branch sites with each part of size at least \(m/4\). This calculation needs no independence of the coordinates.

For each coordinate i charge the following deletions in J.
* Remove every branch site represented at h whose mask contains i. The total charge over all coordinates is at most \(2md/s\).
* At each **nonbranch** h used internally by some edge path of the model, compare its label with the one or two adjacent terminals of that visit. At each coordinate with a difference, remove an endpoint of the corresponding model edge. Each visit costs at most \(2r\) in total and belongs to just one edge path by the subdivision condition. Thus the total second charge is at most \(2r M(L+3s)=o(Md)\).

Every edge left in J has equal coordinate at both ends, since every step of its physical path with unequal coordinate was treated at the h of that step. Some balanced coordinate incurs \(o(M)\) deletions by averaging. Both remaining sides have linear size and no edges between them. This proves the claim, and in particular excludes a fixed expansion floor. If the larger side has more than \(2m/3\) vertices, the conclusion here is a bipartition with smaller side at least \(m/4-o(M)\), sufficient for expansion.

## 6. Two modifications

Replace every incidence edge of B by a private three-edge path. The resulting graph is 2-degenerate and every cycle length is a multiple of three. To obtain a graph of minimum degree three, instead add **one** site z adjacent to every new interior site. This latter graph is 3-degenerate since all new interior sites have degree three and what remains after deleting them is independent. Every original site has degree at least three. The new graph is 3-connected. With z present after at most two deletions, every remaining interior site reaches z and every old site has at least one such neighbor. Deleting z and at most one further site leaves a connected graph by 2-connectivity of the subdivision. One can also remove the middle edge of one chosen three-edge path from this latter graph, as a marker. This leaves exactly two bivalents, with no other degree losses. Here a 3-core still exists after dropping the two newly bivalent sites, since the old ends of that one original incidence originally had degree at least four. To ensure this last degree qualification, open one of the deterministic added incidences with a mask of size at least two. This variant has degeneracy three.

The width lower bound survives as a minor, or by the same argument on the original terminal demands. For the marked edge version fewer than M labels cannot destroy all common-neighborhood witnesses even after omitting the one broken incidence. A path in the subdivision projects to a path in B, apart from at most two unfinished portions at the ends. Using z can join at most two such pieces. Thus the longest-path bound is still \(O(M)\).

For the topological exclusion, first avoid z if present. A model can lose at most one branch vertex or one model edge there. Remove that vertex, or an endpoint of that edge, and prune at half rate in the proposed expander. This loses only boundedly many model sites and retains a fixed rate. The remaining model lies in the three-edge subdivision of B. A fixed-rate expander contains a central simple 3-connected skeleton on linearly many anchors with fixed expansion [by the centroid argument](stable_expander.md#the-physical-graph-and-its-skeleton). The linear anchor count follows by deleting the endpoints of a maximal skeleton matching and, if necessary, one further anchor supporting a giant. A quarter-to-half union of the small pieces then forces a linear number of deletions. Pick one private through route on each link. This gives a topological model of that 3-connected graph, whose minimum degree ensures that every branch vertex is an **old** site in the subdivision. Suppress the subdivision interiors to obtain a topological model in B. This contradicts §5.

## 7. Scope of numerical pricing

If prices on the added z edges were allowed to be arbitrary singletons, give each one the same power P greater than twice the largest path length in the subdivision. Leave every other edge at unit price. A circuit avoiding z still costs a multiple of three, and one through z costs strictly between \(2P\) and \(4P\). The same conclusion holds for full integer menus \([P,\lfloor5P/4\rfloor]\) on the added edges. This control keeps all nonbare variable incidences at just one actual label and requires only prices \(O(M)\). It fails the true ordinary positive margin \(p-2d\gtrsim p\) and the cheap-choice results at those edges. It supplies no ordinary slot realization.

The full-degree vertices in the unweighted variant admit squares through z. The other variant with 2-degeneracy has many bivalents. Neither is a candidate graph for #64. The point is to block an implication from path and separator counts even allowing a bounded degeneracy hypothesis and arbitrarily large degrees. A proof for actual qualified openings still has the stronger 2-degeneracy of the marked logical graph, the full-star condition, and the physical menu and order comparisons simultaneously.

## 8. A stronger finite-price control

For any **preassigned fixed** r one can keep the 3-connected version's underlying conclusions while arranging the following numerical data. Every nonbare edge has a power price, a power plus one and a power plus two, a unit change, an interval of r consecutive prices at bounded cost, positive density in its own range, bounded successive gaps, and \(p-2d\ge p/2\) at maximum p and minimum d. All physical sums on every individual simple logical cycle avoid dyadics. The layout uses no ordinary interiors for the nonbare edges, so this is an arithmetic control only. Its constant parameters depend on r.

Take a sufficiently large fixed dyadic R. Replace each incidence of the bipartite graph by a path of \(3R\) bare unit edges. Add the same single z adjacent to every internal site of every path, using numerical menus only on these added edges. The degree-three, 3-connectivity and separator tests still hold. Every route in the graph without z has at most \(D=20 R M\) steps. If two internal positions have coordinates i and j measured along their own paths from a fixed end of each, every route between them in that graph has length congruent to \(\pm i\pm j\bmod R\). This also includes two points on the same path.

Use the [difference set of the growing-modulus control](growing_h_control.md). In the cyclic group modulo R let V consist of the points at circular distance at most \(3R/128\) from some \(sR/16\) for
\[
                         s\in\{7,10,11,12,13,14,15\}.
\]
Then \(V\cap(-V)=\varnothing\). For each i let \(C_i=\{a:a+i,a-i\in V\}\). It contains \(R/64\) consecutive residues since the seven centers generate all differences in the 16-element group. Indeed approximate \(2i\) by a difference with error at most \(R/32\), and intersect the corresponding intervals. Use \(R/64>r+60\).

For every coordinate j modulo R choose a distinct power \(P_j\), consecutively doubling in any fixed order, the smallest being the first power above \(100D\). At station i permit \(P_i,P_i+1,P_i+2\), and initially permit also all \(a\in[R,P_i-1]\) with \(a\bmod R\in C_i\). Call the latter ordinary entries of this numerical test only. Thin those entries as follows. For each dyadic target T with \(T>P_j\), if
\[
                       T-P_j-D-2\le a\le T-P_j-1,
\]
remove a when its residue is one of
\[
                            \pm i\pm j-e,\qquad e=0,1,2 .
\]
At most twelve residues are removed at any position in a band. Indeed the positive differences \(T-P_j\) for these pairs are all distinct by their exact two-part and are multiples of the least chosen power. Thus different bands are more than \(90D\) apart. For any e and any compatible route length the intended price \(a+P_j+e+\text{route length}\) cannot reach a dyadic by construction.

Two ordinary entries yield a residue in \(V+V\), nonzero modulo R, and the sum exceeds R. Two power-type entries at the same power give strictly more than twice that power and less than four times it. At different powers their sum and the route price lie strictly between the larger power and its double. Circuits off z are multiples of three. This verifies the all-power exclusion.

The initial band \([R,3R]\) is untouched. The first price is at most \(2R\). Even within the deleted bands there are at least \(R/64-12\) available residues out of each R. Across all bands the remaining integer gaps are \(O(R)\). All maxima are \(O_r(M)\), and the margin follows. This also supplies every prescribed fixed residue test of size at most r at uniformly bounded prices if R is large enough. The test cannot be diagonalized in r without increasing the ratio of path length to terminal order in this example. In particular the true cheap-consecutive conclusion for **every fixed** run length on one sequence, and the true order comparisons on all omitted interiors, are not supplied.

## 9. Arbitrarily high fixed girth at degeneracy three

For any **fixed** integer \(g\ge4\), we can replace the full-degree construction of §6 by a 3-connected graph of girth at least g, minimum degree three, and degeneracy three. It has the same width lower bound and topological exclusion, with longest path \(O_g(M)\). The maximum degree is still unrestricted.

Here is an elementary supply of gadgets. Take all reduced words of length at most g on three involutions, including the empty word. Reduced means no consecutive equal letters. For each letter pair words that differ by appending that letter with cancellation, whenever both are present, and fix the remaining words for that letter. This gives three permutations of the finite word set. In their generated group no nonempty reduced word of length at most g gives the identity, by its action on the empty word. The Cayley graph for these three permutations is a finite connected simple cubic vertex-transitive graph X of girth greater than g.

For completeness X is 3-connected. In a connected d-regular vertex-transitive graph choose a minimum-size shore of a minimum edge cut. Any translate either coincides or is disjoint: at a proper overlap, the two differences are smaller shores whose boundary sizes sum to at most twice the minimum cut size, by edge-cut posimodularity. Thus the stabilizer of the shore acts transitively there. If internal degree is r, the boundary has size at least \((r+1)(d-r)\ge d\), since \(r<d\). A cubic graph with edge connectivity three has no one-vertex cut. A two-vertex cut would require exactly two components with three edges each to the two deleted vertices. The deleted vertices would be nonadjacent. Enlarging a component by a deleted vertex with at least two neighbors there gives an edge cut of size at most two.

Remove one vertex w of X. Use a separate copy of \(X-w\) for each old incidence edge uv of B, replacing that edge. Connect the three former neighbors of w by one edge each to u, v and a new common site z, respectively. Every new gadget site has degree three and deleting all such sites leaves an independent set. Distances between distinct former neighbors in the gadget are at least \(g-1\), so any cycle using more than one piece has length greater than g. The order of one gadget depends only on g.

If z survives two deletions, every surviving B site still reaches z through some intact incident gadget. If z is deleted, the old B sites still connect, since at worst one more B site is lost or the transit of one other gadget may be disabled. Every remaining component within each damaged gadget still touches a surviving one of its three designated exterior sites. Indeed the deletion of w alone leaves a connected graph, and deletion of w plus one internal site also leaves it connected, with at least two former neighbors left. After two internal deletions every component must contain a neighbor of w by connectivity of X off those two deletions. This proves the 3-connectivity claim, including a trial where the two deletions are exterior. Opening one edge between internal trivalent sites makes only those two vertices bivalent.

After omitting z a simple path moves through a sequence of distinct old B sites, using at most one gadget for each successive pair and possibly unfinished end portions. The longest path bound follows. The argument for the topological exclusion after dropping z and passing to a 3-connected central skeleton is unchanged. A branch vertex inside one of the bounded gadgets would be behind its two old ends, unable to reach a distant branch site by three internally disjoint paths. All branch sites are therefore old B sites. Project each passage between old B sites to its original incidence edge. The projected model is a subdivision: open old sites are private, and two edge routes cannot both use one old incidence edge as that would require the same two endpoint branch sites and a parallel model edge. This contradicts §5. An opening of one edge only removes possible topological models. It loses at most one original incidence transit in the width argument.

The graph with full degree in this section has **no** requirement that it avoid every dyadic. Large fixed girth by itself therefore does not give the missing pure implication.

[Finite controls](check_cube_terminal_barrier.py) and [output](check_cube_terminal_barrier.txt) test the local correlation inequality, all pairs of subsets for the three-dimensional sampling law at five exponents, the constants and both sparse and full model ingredients. The controls do not construct the asymptotic incidence sample at its full stated order.
