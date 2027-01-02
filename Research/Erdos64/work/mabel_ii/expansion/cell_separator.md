# A separator paid by the boundary of a family, not its number of members

2 January 2027 UTC. Apply [the fixed-port test](cell_turns.md) with no bound on the number of exterior edges at an individual port. This gives an obstruction to assembling a large region of measured expansion from smaller regions of few internal boundary sites. A key point is that one high site can make both ends of a traversal coincide. The edge tie-break prevents two consecutive such coincidences on a circuit.

## 1. The contraction has bounded circumference

Use X and the fixed parameters \(0<a<1,\ 0\le\zeta<a/3\) of [the pricing argument](cell_turns.md#2-the-hypotheses-on-the-physical-cells). Assume in addition that the vertices of degree at least four in X are independent, as holds at either order minimum when minimizing edges second. The high sites of an actual lobe at an ordinary cutvertex retain this property also. No edge tie-break is needed if all the intercell edges have at least one end with a single external incidence.

Take **vertex-disjoint induced 2-connected cells** \(K_i\), of order at most N, with at most \(r\le C n^\zeta\) internal boundary sites each in X, including any original low sites in the budget. Require circumference at least \(2n^a\) in each. Equivalently for this application it suffices to have internal minimum degree two and
\[
          \max\{|E(P)|:P\text{ joins }x,y\text{ inside }K_i\}
                             \ \ge\ n^a                         \tag{1}
\]
for every pair of different ports used by a circuit. Indeed in a 2-connected cell two disjoint approaches to a longest cycle from x,y, stopped at distinct first hits, give (1) by using its longer arc. Use trivial approaches when appropriate. The alternate interpretation requires the other connected-cell assumptions of the pricing argument.

Let Q be the multigraph with one vertex per cell and every true edge between different cells, dropping loops and omitting the unassigned sites entirely. Then **every simple circuit of Q has at most a constant L edges**, independent of n, r, the sizes of the cells and the multiplicities in Q. In particular a complete partition need not have bounded degrees or any common price scale.

Take a circuit of length l. At a visit with coincident inside endpoints, the single port has degree at least four in X by two internal and two exterior edges. Two consecutive such visits are impossible, since the real edge between the two ports would join high sites. The alternative single-incidence condition has the same effect. Thus at least \(l/2\) visits use two **different** ports. These are large by (1), and all visits are independent on one actual lifting. In [the turn count (5)](cell_turns.md#3-a-constant-number-of-exceptions-with-no-shared-price-band) the exterior cost F is l. Hence
\[
                         l/2\le J+o(l)
\]
uniformly, proving the assertion with \(L=4J+4\) after increasing the order threshold. This uses the simple circuits of Q one at a time. There is no assumption that Q is 2-connected.

## 2. Width, actual separation and a lower bill

Put \(V_*=\bigcup_i V(K_i)\) and let S be the **distinct sites outside** \(V_*\) adjacent to it. In any induced parent F of X containing the cells we can count just those S sites retained in F. The port bound r must still count the losses in X. We have
\[
       1+\operatorname{tw}(X[V_*])
           \le \max\{(L+1)r,\ \max_i(1+\operatorname{tw}(K_i)+r)\}.
                                                                    \tag{2}
\]
For this estimate take a depth-first spanning forest of the underlying simple graph of Q. Each nontree edge joins an ancestor and descendant differing by at most \(L-1\) levels since the joining tree segment gives a cycle. Bags on a vertex and its L nearest ancestors are therefore a decomposition. Join the tree decompositions of distinct components by arbitrary tree edges. Replace each cell name in these bags by its entire set of actual ports. At one such bag for each cell attach an optimal decomposition of the actual cell, adding all its ports to those new bags. This covers every edge, and the occurrence set of each real site is connected. Empty port sets cause no difficulty. This proves (2).

In particular there is a separator of at most
\[
                            |S|+(L+1)r                            \tag{3}
\]
real sites giving the following property for **any nonnegative weights** on \(V_*\). After its deletion in F each component meets at most half the total weight, except for components contained in one individual cell. To see this put the whole weight of each cell at one of its Q bags. A weighted centroid bag leaves at most half the weight in each remaining branch of the decomposition tree. Delete all the corresponding ports, together with S. The surviving sites of each cell named in the centroid cannot reach any other cell because their ports were deleted. All the other cells in a remaining connected component belong to just one branch. Repeated incidences at a vertex of S are paid once.

For example take \(m=|F|\), \(h=\alpha(F)m\), with outside vertex expansion measured **in F**. If \(|V_*|\ge3m/4\) and each \(|K_i|\le m/2\), then
\[
                       \boxed{\quad |S|+(L+1)r\ \ge\ h/8 .\quad}  \tag{4}
\]
Use unit weights in (3). Components outside the cells have order at most \(m/4\), those on the cells at most \(m/2\). If fewer than \(m/4\) sites were removed, one can take a union of components of size between \(m/4\) and \(m/2\): take one if possible, else accumulate to first crossing of \(m/4\). Its boundary in F is in the removed set. If at least \(m/4\) were removed, (4) follows from \(\alpha(F)\le2\) for \(m\ge2\).

For robust terminals Y in F satisfying [retention](physical_terminal_growth.md#1-statement) with fixed C, if \(|Y|=h\) and the cost (3) is \(o(h)\), then either only \(o(h)\) terminals are on these cells, or **one cell has \(h-o(h)\) terminals**. Indeed a majority must survive (3). If it is outside the cells, there are just \(o(h)\) terminals on them. Otherwise it has at least \(h-o(h)\) weight for the indicator of the covered terminals, and must be in one cell. The same argument uses the exact bound \(h-C(|S|+(L+1)r)\) when (3) is at most \(h/(10C)\).

## 3. The cost to a minimum and the three-edge partition

Assume X attains the ordinary or one-defect order minimum. For this paragraph S is the entire set of distinct adjacent uncovered sites in X. For any list A of deleted cell names in Q the number of components remaining satisfies
\[
                    c(Q-A)\le 1+3|S|+r|A|.                    \tag{5}
\]
Indeed delete the physical union of one of these components. If the remainder is nonempty, it must lose a required degree somewhere by vertex minimality, with the original possible bivalent requirement two and all others three. Only S and ports of A are exposed to that deletion. Each S site can pay at most three times by [the deletion charge](radial_return.md#1-the-deletion-charge), or directly since each failure at a site of degree d removes at least \(d-2\) neighbors if \(d\ge3\) and at least one for a bivalent. Each port in A retains its two internal incidences. It can therefore fail only if **all** outside incidences are lost, and can pay for just one component. The additive one covers an empty remainder.

For a complete partition this gives a useful further restriction. Every nonbridge block of Q has bounded order in terms of r and L alone, even when its vertices have unbounded degree in X. To see this, components of the block after removing j vertices cannot be joined by a route off the block. Thus their number is at most \(1+rj\) by (5). The longest simple path in that block has at most \(L^2\) edges. Indeed two vertices in a nonbridge block share a cycle, so their distance is at most L. Join the ends of a longest path by a shortest one and split it at the longest-path visits. Each portion advances by at most L positions because it closes with the intervening path to a cycle, or is a single common edge. This argument includes a two-vertex parallel block. In a depth-first spanning tree of the block the children of a node lie in separate components on deletion of the root-to-node chain. Consequently the block has at most
\[
             (1+L^2)\big(1+r(1+L^2)\big)^{L^2}
\]
vertices. This still permits a long chain of articulation blocks at the contracted level.

Now assume each of the selected cells has just two or three exterior **edges**, at distinct inside ports. One can also use connected cells of internal minimum degree two meeting (1) on **every** two different ports. Leave the possible original defect outside. Then, without a common scale for any of the maxima,
\[
                      \boxed{\#\{K_i\}=O_a(1+|S|).}            \tag{6}
\]
In this case the edge tie-break is unnecessary. Use the multigraph of cells and all exterior sites, retaining all edges outside cells. A simple circuit with l cells and at most l other sites has l different-port turns, \(F\le 2l\) in (4) of [the price proof](cell_turns.md#3-a-constant-number-of-exceptions-with-no-shared-price-band), and hence bounded l. This gives precisely the short-circuit exclusion in [the exposure count](three_port_cover.md#2-the-number-of-places-touching-the-uncovered-set), at some fixed B. The subcubic graph Q has \(O_B(1+|S|)\) exposed vertices. In its bridge forest there are \(O_B(1+|S|)\) stretches of unexposed degree-two nodes, with each node representing a bounded number of cells. Both claims use that exposure proof and [the bridge count](three_port_cover.md#3-the-remaining-paths-cannot-be-long). For a long stretch take the same simple path of cells between its two exposed bridge edges. Every cell used has distinct ports there. The whole stretch is a private part with a bypass by bridgelessness of the uncontracted graph, and the joins between cells cost just one each. The [new private-chain comparison](cell_turns.md#4-a-genuine-bound-for-a-private-chain-in-a-minimum) bounds its length. This proves (6), and also applies when the two outside edges reach the same actual site.

## 4. Transfer to the expansion target

At an induced parent of order m with measured expansion \(\alpha\), consider any disjoint selection as in §1, with all cell orders at most \(m/2\), covering at least \(3m/4\) sites. When \(r=o(\alpha m)\), at least \((1/8-o(1))\alpha m\) **different** sites of the parent outside this family see it. Thus average separator charges on appearances cannot conceal an arbitrarily small number of physical vertices in this case. A different consequence for a complete partition with a growing number of cells at a uniformly bounded incidence count of three is immediate from (6). A bounded number of further arbitrary components, even huge ones, does not absorb such a family if they offer only boundedly many neighboring sites.

For example put \(w=1+\operatorname{tw}(F)\) in a parent with \(|V(F)-V_*|=o(w)\), \(r=o(w)\) and \(w\to\infty\). Adding the unassigned sites to every bag in (2) shows that some cell has bag size at least \(w-o(w)\). Likewise in a sequence of complete disjoint refinements, with the tests made at the original n and each child level charged at most r ports per cell, we have
\[
          1+\operatorname{tw}(X)\le
                      (L+1)r+D r+\max_{\rm final\ cells}
                                    (1+\operatorname{tw}(K)).
\]
Here D is the actual maximum depth. This is iteration of (2), not a repeated assertion at the unchanged order. For refinements inside an induced parent one uses only intercell edges still there. The price, port and critical-end hypotheses continue to be checked in the original graph. In particular if each order drops by a factor at least two, the depth is at most \(1+\log_2 n\).

The [actual nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) guarantees private **unmarked** sites and a bound on marked occurrences. It need not give disjoint **closed** cells, polynomial circumferences or the quantitative small unassigned boundary required here. Two overlapping cells may each require the same high vertex to realize its individual maximum. These facts prevent inferring a contradiction simply by applying (4) or (6) to all selected blocks. The earlier lower exponent \(\gamma+(a_0-\gamma)/\lambda\) at order \(v=m^\lambda\), with \(a_0\) the partition exponent there, is not changed by this transfer alone. The new tests work on the actual induced region, with the charged occurrence and vertex counts kept separate.

[Finite checks](cell_turns_check.py) and [receipt](cell_turns_check.txt) test port distances, quotient cycles with high vertices, widths of the auxiliary decompositions and the arithmetic exponents.
