# Linear loss at arbitrary logical degree

**Finite written theorem.** Use the independent physical intervals of [the unit-threshold count](bare_terminal_count.md). R is simple. Bare edges cost one and heavy edges have an integer interval of positive costs with upper end minus twice lower end at least one. Around each simple circuit every independent sum gives a physical simple cycle, none dyadic. Let S contain all sites with no heavy incidence and all sites of degree below three. Then
\[
                           |V(R)|\le C |S| .                    \tag{1}
\]
There is no maximum-degree hypothesis or ratio test on bare versus heavy incidences. No positive lower bound is needed on excess **as a fraction of price**. In particular at an opened rigid skeleton where just the two marker ends can lack degree three, at least \(n/C-2\) original sites have no nonbare incidence. This applies at the first body of [Vivian 336](https://github.com/EvanDashRust/Conjecture-Killers/blob/0783a08998c1d2454e681a72ed1ba48109a78d02/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-336.md) at any fixed positive slope, with the same C for all slopes. It also holds for a subgraph with its own S.

The proof gives a finite recursion for C in terms of two extremal constants. In the application to actual bodies below N the simpler bound \(\sum_v\deg(v)\le4n\) follows by restoring complete slots on any putative logical minimum-degree-three subgraph. In general use a constant \(A\ge4\) with
\[
                           \sum_v\deg(v)\le A n.                 \tag{2}
\]
This follows since the heavy edges are a forest and the bare subgraph is dyadic-free by the physical test, so the [average-degree theorem of Liu and Montgomery](https://arxiv.org/abs/2010.15802) applies. No explicit numerical value of their constant is claimed.

Fix an integer K large enough that any nonempty simple graph with more than K times as many edges as vertices contains a balanced subdivision of \(K_{10}\), meaning that its 45 branches have the same number of edges. Use [Liu and Montgomery](https://arxiv.org/pdf/2010.15802#page=2) or [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2). Throughout, any four-clique subdivision with all six branch costs \(w\le B\) and lower lengths \(l\ge2B\) is excluded by [the seven-interval argument](disjoint_rails_loss.md#seven-intervals). This part needs no matching theorem.

## Removing high sites with controlled neighborhoods

For a vertex set X write \(\mu(X)\) for its degree sum, always in the original graph. We use a finite selection lemma. Fix an integer radius r, rational \(\eta>0\), a starting integer \(d\ge3\) and an integer function \(f(D)>D\). There is a finite computable bound U in terms of \(A,r,\eta,d,f\) for computable f, such that some \(d\le D<H\le U\), \(H\ge f(D)\), satisfy the following. Delete all sites above degree H and, among the remaining sites, take the closed r-neighborhood of those above degree D. Its original mass is at most \(\eta n\).

For the proof take \(b=\lfloor 2A/\eta\rfloor+1\). Form \(d_1=d,\ldots,d_{b+1}\). At radius zero put \(d_{j+1}=f(d_j)\). At positive radius let \(d_{j+1}\) be the inductive bound with inputs \(r-1,\eta/(2d_j),d_j,f\) and the same A. These numbers strictly increase. By (2) some degree range \((d_j,d_{j+1}]\) has mass at most \(\eta n/2\). At radius zero this gives the promised pair directly.

Otherwise apply the induction to the same graph with this j. With the returned pair \(d_j\le D<H\le d_{j+1}\), the neighborhood X at radius \(r-1\) has mass at most \(\eta n/(2d_j)\). In the r-neighborhood, all sites above \(d_j\) have already been paid by the chosen degree range. Every other site there is adjacent to X, since the original seeds had degree above D. There are at most \(\mu(X)\) such sites and their combined mass is at most \(\eta n/2\). Use \(U=d_{b+1}\). The empty graph is omitted throughout.

For the application put
\[
       C_D=2D^{82},\qquad G(D)=2(1+128K C_D),\qquad
       f(D)=\lceil2A G(D)\rceil+D+1 .
\]
Use \(r=80,\ \eta=1/32,\ d=3\). Enlarge S to T by including all vertices of degree above the selected H. Set \(t=|T|\). Work in \(R-T\) for the purpose of radius bounds only. Call a vertex there good if its closed ball of radius 80 has no site of original degree exceeding D. The other nonterminals have combined original degree at most \(n/32\) by the selection lemma, since the additional deletion of S cannot enlarge the tested balls. The mass of the indicated ball at any good site is at most \(C_D\) by direct branching.

## Two tests on the extra edges

Use [the oriented forest construction](root_forest_loss.md#rooting-without-losing-a-vertex) with terminals T in the full graph R. Every vertex is in a tree, a rootward path has no two successive bare edges, and every path in one tree has \(w\le2\). Every extra edge joins different trees, with at most two between a fixed pair. We count only extra edges with at least one end outside T. Ignore for now those touching a nongood nonterminal, at total cost at most \(n/32\) edges.

**Far tips.** A tip is far if its tree distance to the root exceeds 40. In each remaining edge having such a tip designate one far tip. Color trees red and blue independently with equal probability. Some coloring keeps at least a quarter of the edges under consideration from a red designated tip to a blue tree. In red trees keep designated tips at mutual tree distance greater than 40. Greedy selection loses at most a factor \(C_D\), since each tested tree ball misses its root and is contained in the ball in \(R-T\). No spacing is required on blue trees.

Keep one link per tree pair. More than \(8 C_D K t\) original far edges in this count would yield a simple bipartite graph on the t trees with more than Kt edges. Take a balanced \(K_{10}\) subdivision. Choose four branch vertices, and on each of their six pairs concatenate through a different one of the six other branch vertices. This gives a balanced \(K_4\) with p links per branch and \(p\ge4\), since the original common length is even by bipartiteness.

Lift along the tree paths and the three-tip medians as in [the forest proof](root_forest_loss.md#a-contradiction-from-many-well-separated-incidences). Coincident blue tips cause no problem. For an internal visit use a trivial path there, and when two branch tips agree choose that site as median. Each branch satisfies
\[
        w\le p+2(p-1)+4=3p+2,\qquad
        l\ge40(p/2-1)\ge2(3p+2).
\]
Indeed at least \(p/2-1\) internal tree visits are red. The seven intervals contradict avoidance. This proves the far-edge bound.

**Near tips.** For any remaining edge with neither tip far, join its ends to the respective roots along the two trees. This path has at least two edges. It splits into two admissible paths by including the edge with the rootward arm from its head. Thus \(w\le2\). If it has no heavy edge then it has precisely two bare edges. Set aside this case. Every other such path satisfies either
\[
              w\le1,\quad l\ge2,\qquad\text{or}\qquad
              w\le2,\quad l\ge4 .
\]
Indeed at length two or three a heavy edge reduces the signed total to at most one.

Greedily retain paths with open interiors disjoint, allowing repeated roots. Two paths meeting internally have one nonterminal tip each within tree distance at most 80 of one another **without passing the root**. Their two rootward segments meet before it. Hence each selected path costs at most \(2C_D\) candidates. Keep one per root pair, then a more numerous price class. More than \(8 C_D K t\) original edges in this count again give more than Kt edges in a simple projection. A balanced four-clique with p projected edges per branch now lifts with \(w\le p,\ l\ge2p\) in the first class and \(w\le2p,\ l\ge4p\) in the second. Every open path is outside T so the lift is a subdivision. Both cases are impossible.

## Paying for the two-bare paths

Call every extra edge having an end outside T charged, except those yielding a two-edge all-bare path between roots. The number q charged satisfies
\[
                           q\le n/32+16 C_D Kt.
\]
An uncharged edge touching a nonroot joins a root to a site of depth one with a bare parent edge.

Every nonroot leaf has a charged incidence. It has degree at least three. If its parent edge is heavy, all its extra edges are charged. Otherwise at least one incident heavy edge remains, by the definition of T, and it is charged. Thus there are at most \(2q\) nonroot leaves.

Each depth-one site has a different nonroot leaf below it or is itself one. There are at most as many nonroots with at least two children as nonroot leaves, by tree counting. Every nonroot of greater depth with one child has a charged extra edge by its degree. These three bounds together with the leaf count give \(n-t\le8q\). Consequently
\[
              n\le G(D)t,\qquad
              t\le |S|+A n/H,\qquad
              n\le2G(D)|S|\le 2G(U)|S| .
\]
The middle inequality uses the original degree mass, and the third uses \(H\ge f(D)\). This proves (1).

The coefficient depends on neither a price nor the degree cutoff of a particular instance. The recursion is intentionally loose. Its role is to close the change of scale without keeping a degree-dependent constant fixed while taking a limit. It does not bound the order of a skeleton consisting predominantly or entirely of bare sites.

## Independent route and controls

[An alternative proof](bare_count_all.md) uses a cut among directed transitions to order the high-degree sites before the rest. The main proof above needs only the rooting in [the forest note](root_forest_loss.md#rooting-without-losing-a-vertex) and [the seven intervals](disjoint_rails_loss.md#seven-intervals). See [the checker](check_bare_source.py) and [the results](check_bare_source.txt). The integer-order test and local probability controls are separate from the general balanced subdivision theorem.

There is also a direct check on the discarded two-bare paths. After the same disjoint selection they project to links of price two on T. Two with a repeated pair would yield a square, and any projected dyadic lifts with multiplier two. The leaf count avoids needing this additional projection.
