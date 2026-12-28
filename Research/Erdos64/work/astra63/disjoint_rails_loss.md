# Linear loss by disjoint paths at a fixed degree cutoff

Use a finite simple logical graph with independent real interval passages around every simple cycle. Give each bare edge \(l_e=u_e=1\), and every heavy edge a true integer interval of positive through lengths \([l_e,u_e]\) with \(u_e\ge 2l_e+1\). Require all cycle sums to be lengths of simple physical cycles and to miss the dyadics. Put \(w_e=2l_e-u_e\). Write \(d_v,h_v\) for bare and heavy degrees. A path will be called admissible if no two successive edges are bare.

**Theorem.** Fix \(\Delta\ge3\). Let T be any set of sites such that at every site outside T
\[
     3\le d_v+h_v\le\Delta,\qquad d_v\le2h_v .
\]
There is a constant \(C_\Delta\) such that
\[
                           n\le C_\Delta |T|                    \tag{1}
\]
where n is the logical order. The degrees at T can be arbitrary. The constants from the balanced subdivision theorem are not evaluated here. Neither a comparison order nor a proportion between the price and width of a very expensive slot is needed.

In particular in a cubic rigid skeleton opened at its marker, a fixed fraction of its sites, up to the two marker ends, must have **no nonbare incidence** at all. This strengthens the [logarithmic charge](bare_terminal_count.md#a-logarithmic-bound-with-degree-excess) in that case. In an arbitrary opened skeleton one may take for T the bare-only sites, marker ends and all sites of degree at least four. This alternative counts such a site once regardless of its degree.

We use (i) a seven-cycle calculation, (ii) a matching argument turning fractional admissible walks into paths with disjoint interiors, and (iii) long disjoint paths used as bins. The latter two steps use only the ordinary [balanced subdivision theorem](https://arxiv.org/pdf/2204.12012#page=2) and [Edmonds' matching polytope theorem](https://theory.stanford.edu/~jvondrak/CS369P/lec5.pdf#page=1).

## Seven intervals

For a path or cycle write l and w for the sums of these edge values. On each logical simple cycle C there is a power D with
\[
     l(C)=D(C)+r(C),\qquad 1\le r(C)<w(C)/2
\]
by [the two-sided gap](bare_terminal_count.md). We use D equal to the largest power below \(l(C)\), permitting two. In particular \(w(C)\ge3\), so admissible nonbacktracking walks are simple, there is at most one admissible path between any two vertices, and every such path has signed cost at most one.

It is impossible to have a subdivision of \(K_4\) whose six branches all have \(w\le B\) and \(l\ge2B\), for **any** real \(B\ge1\). Here a branch is a whole path replacing one of the six edges. In the three-dimensional binary cycle space each nonzero element is a single simple cycle. For any three distinct nonzero elements X,Y,Z summing to zero, the largest D occurs at least twice. Otherwise take Z the unique largest. Then \(D(X)+D(Y)\le D(Z)\), so \(l(X)+l(Y)-l(Z)<4B\) from the r bound. But their shared part \(X\cap Y\) includes a whole branch, contributing at least \(4B\) to the difference.

Set \(D(0)=0\). At each positive threshold the strict sublevel set for D is therefore a binary subspace. The four triangles are the odd coset under parity of the number of original edges. The three quadrilaterals together with zero form its even kernel. Each subspace contains at least as many even elements as odd ones. Thus each positive superlevel set has at least as many triangles as quadrilaterals, with one more for the first full level. Summing the level increments gives
\[
          \sum_{\triangle} D -\sum_{\square}D\ \ge\ \min_{C\ne0} D(C).
\]

Each branch occurs twice in either family, so their sums of l are identical. Therefore
\[
            \min_{C\ne0}D(C)+\sum_{\triangle}r
                  \le\sum_{\square}r<6B .
\]
If a triangle gives the minimum, its own lower length is at least \(6B\). If a quadrilateral gives it, its D is greater than \(8B-2B\). Both cases contradict the display.

In particular suppose internally vertex-disjoint admissible paths have endpoints in a set Y and interiors outside Y. For paths of at least two edges this gives at most \(K|Y|\) paths, for an absolute K. The simple projection is legitimate by path uniqueness and every balanced \(K_4\) subdivision of length t per branch would lift to the forbidden configuration with \(B=t\) and \(l\ge2t\) on each branch. Apply [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2), or just the fixed-clique case of the balanced subdivision theorem. The final circuits lift through complete logical paths individually. There is no claim that the Y sites are connected by a separate physical path of any prescribed price.

## Routing to any prescribed set of sites

Let Y contain T. Write b for the number of edges with exactly one endpoint in Y. We show that there exist at least \(b/(8\Delta)\) pairwise internally vertex-disjoint admissible paths between distinct sites of Y with nonempty interiors off Y. End vertices in Y may be reused. Ignore the edges within Y for this step.

Send mass 1 on each orientation of a bare edge and 2 on each orientation of a heavy edge. Outside Y the row coupling in [the entropy proof](bare_terminal_count.md#a-logarithmic-bound-with-degree-excess) has zero deficits by the degree conditions. At Y start all outgoing masses and stop all arrivals. Every walk is simple and no internal directed state is on a directed cycle. Hence the paths so obtained have the required total crossing masses, by induction on directed states. For \(b>0\) their total mass is at least b. The zero case is immediate.

Here are the rounding details. Scale the path masses by \(1/(8\Delta)\). Each internal site has load at most \(1/4\) since arrivals have original mass at most \(2\Delta\) there. Split the Y ends into one separate leaf per boundary edge. Each leaf has load at most \(4/(8\Delta)\) by the two orientations.

At a nonterminal v use one local color for all its bare edges and a different, private color for each incident heavy edge. Use only colors present. For each color i introduce two vertices \(p_i,q_i\) joined by an edge. Introduce two further vertices a,b joined by an edge, connecting each of them to every \(q_i\). Reattach each old incidence of color i at \(p_i\). All gadget vertices are private to v. Take as initial matching \(M_0\) the \(p_iq_i\) and ab edges in every gadget, leaving the terminal leaves free.

A matching covering all nonterminals uses zero or two exterior incidences of each gadget, in the latter case of different colors. Indeed each used \(p_i\) needs its \(q_i\) matched to one of a,b, and one alone would leave the other uncovered. Conversely a single admissible path P gives a matching \(M_P\) covering its terminal leaves and all nonterminals by this rule. Leave the initial pairing everywhere else. If \(\alpha_P\) are the scaled path masses, take
\[
        x=\mathbf 1_{M_0}+\sum_P \alpha_P
                            (\mathbf 1_{M_P}-\mathbf 1_{M_0}).
\]
This vector is nonnegative, of degree one on the gadgets and at most one on the leaves. Each initial edge retains value at least \(3/4\), and each leaf retains unmatched mass at least \(3/4\).

For an odd set U in the matching graph, its deficiency
\[
         |U|-2x(E(U)) = x(\partial U)
                         +\sum_{v\in U}(1-x(\partial v))
\]
started at a positive odd number at \(M_0\), writing \(\partial\) here for the edge boundary. If this was one, no single matching \(M_P\) decreases it. If it was at least three, the old crossing edges and old unmatched leaves alone retain at least three quarters of that value. Thus the odd-set inequalities hold in all cases. By [Edmonds' theorem](https://theory.stanford.edu/~jvondrak/CS369P/lec5.pdf#page=1), x is a convex combination of matchings. Every positive term covers all nonterminals since x saturates them. Choose one covering at least the mean number of leaves, at least \(2b/(8\Delta)\).

Projecting the selected exterior edges gives disjoint paths pairing those leaves. A cycle is precluded by (1) of [the signed test](bare_terminal_count.md), since at each turn a heavy edge occurs. After restoring the original Y labels no path can close at one site, by the same test with just one possibly exceptional turn. Thus the paths give the required packing. By the preceding projection bound
\[
                        b\le8\Delta K |Y|                         \tag{2}
\]
for **every** Y containing T.

## Long disjoint paths

Suppose (1) fails, so \(|T|=o(n)\) along a sequence. If T is empty, the finite walk extension from any edge through active sites already gives a contradiction. Fix an arbitrarily large integer L. The set at distance at most L from T has order \(o(n)\), by (2) at Y equal to T and bounded degree afterwards. At every other site one can start an admissible path of L edges avoiding T, by extending without reversal. Take a maximal packing of such paths, called rails. Every site at distance above L from T is within L of a rail in the graph without T. Hence their union A has \(m=\Omega_{L,\Delta}(n)\) vertices.

There are \(\Omega_\Delta(m)\) internally disjoint admissible links with ends on A and open interiors off A, using no rail edge. To see this count the at least m spare incidences at A. Only \(o(m)\) lead to T by (2). Either at least \(m/5\) direct nonrail edges join A sites, or for \(Y=T\cup A\) the outgoing boundary has size at least \(m/2\). In the latter case use the rounding construction again. Only \(o(m)\) of the resulting links can have an end in T because each would consume a different T boundary edge. In the former case the direct edges themselves work.

No link joins one rail to itself, by uniqueness of an admissible path between fixed sites. Greedily keep links with all tips distinct and at rail distance at least 12 edges between any two tips on the same rail. Each choice costs at most \(46\Delta\) candidates by the degree bound at A. A given pair of rails carries at most four retained links. Indeed any two links and the two intervening rail sections form a simple cycle. Each of the four parts has signed cost at most one. Thus every part has nonnegative signed cost, and at least one of the rail sections has cost one. Record the two prefix costs at each link's tips, orienting each rail separately. For any two tip positions on one rail, their prefix values in order differ by zero or one. Hence each coordinate takes at most two values. The two coordinates together distinguish the links, proving the bound.

Keep one link per rail pair and then a bipartite subgraph with at least half the edges. The resulting simple graph on the rails has average degree \(\Omega_\Delta(L)\), with the implied constant **independent of L**. Take L large enough for a balanced \(K_4\) subdivision. Its common branch length t is at least two by bipartiteness.

Lift the subdivision. At an internal rail turn use the segment between the two tips. On a rail of degree three in the subdivision place the branch vertex at the middle of the three selected tips and use the two disjoint directions to the others. This gives internally disjoint logical branches since the links are private, each rail is used only at its single projected vertex, and its three arms meet only at their branch site. Each lifted branch consists of t links, \(t-1\) internal rail segments and at most two end segments. Thus \(w\le2t+1\), while \(l\ge t+12(t-1)\ge2(2t+1)\). The seven-interval argument is a contradiction. This proves (1).

## Scope

One can take T to be the original marks, the bare-only sites, every site where \(d_v>2h_v\), and those above the fixed degree cutoff, provided the remaining sites have degree at least three. A sequence of unbounded-degree graphs with sublinear T for **one fixed** cutoff is therefore excluded. Sending the cutoff to infinity while keeping \(C_\Delta\) unchanged is not justified. This also leaves the all-bare case open.
