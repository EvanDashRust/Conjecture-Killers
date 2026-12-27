# A single forbidden turn from a maximal tree

**Finite theorem.** Let B be a finite simple bipartite graph with parts U and X, with U nonempty. Every u in U has degree at least three. At each x in X let \(F_x\) be a triangle-free graph on its neighbors in U, every component of order at least three. Call a pair at x good when it is an edge of \(F_x\). There is a simple cycle of B which uses exactly **one** nongood pair at its X sites. There is no condition on the turns at U. Isolated X sites can be dropped.

This gives power-of-two cycles in systems with unbounded degree at the U sites and incomplete pentagons on the other side. The graph lemma itself has no length hypothesis.

## The tree proof

Assume there is no such cycle. Take a tree T on vertices of U with every tree edge \(uv\) labelled by an x for which \(uv\in E(F_x)\), and with **distinct labels** on different edges. Each tree edge expands to the two-edge passage through its label in B. Begin with a single vertex and grow until no edge with an unused label can bring in another vertex.

For any such tree, a label x unused on its edges sees at most two of its vertices. Indeed any two of its neighbors on the tree are joined by a unique path using distinct other labels, giving a simple cycle in B on closing at x. The two neighbors must be a good pair. Now use triangle-freeness of \(F_x\). This argument applies to trees smaller than T too.

Consequently every label touching T occurs on T. Otherwise at most two of its neighbors are in T, so a component of \(F_x\) meeting T has an edge from T to a new vertex. Using that label would enlarge T.

For each edge e with label x, let \(k_e\) be the number of neighbors of x in T beyond e's two endpoints. On each side of \(T-e\) the label x is unused. Thus \(k_e\le2\), with at most one extra neighbor per side. For an extra neighbor w of x let \(R(e,w)\) be the nonempty tree path from the endpoint of e on its side to w. Its ends are a good pair at x by the unused-label argument.

Here is the exchange. If f is any edge of \(R(e,w)\), add the good edge to w with label x **in the component of \(T-e\) containing w**, then drop f. This produces a tree on all the sites of that component using distinct labels, with f's label now unused. It contains both endpoints of f. Hence **all extra neighbors for f lie on the other side of e**. That other side is contained in just one component of \(T-f\), so \(k_f\le1\). If \(k_f=1\), the path from the appropriate endpoint of f to its unique extra neighbor must traverse e. Repeating the argument with the roles exchanged gives \(k_e\le1\).

In particular for any e with \(k_e=2\) both extra paths use only edges with \(k_f=0\). In the forest of all zero-extra edges on the sites of T, both endpoints of e therefore belong to nontrivial components, necessarily different since T is a tree. On contracting those components the edges with two extras still form a forest. Writing \(n_j=\#\{e:k_e=j\}\), we obtain \(n_2\le n_0\), since there are at most \(n_0\) nontrivial components of the zero-edge forest. This covers also the case with none.

Write t for the order of T. Every incidence at a site of T has been counted at its unique tree label. Therefore
\[
                3t\le\sum_{u\in V(T)}d_B(u)
                     =2(t-1)+n_1+2n_2
                     =3(t-1)+n_2-n_0
                     \le3(t-1).
\]
This is impossible. The same contradiction holds if the total positive degree deficit on U from three is at most two.

The proof gives a polynomial algorithm. Test unused labels on the maximal tree, its two sides for each edge and each exchanged tree specified above. A failed clique test immediately gives the desired simple cycle. If none fails, the counts are contradictory. An exchange does not require a previously used label outside the component to be preserved.

## Applying it to independent pentagons with missing corners

Take vertex-disjoint pentagons. Use distinct other physical vertices as U. Retain some edges from U to the pentagons with at most one edge at each pentagon corner and no two retained from a given u to the same pentagon. At each used pentagon the occupied corners must be three consecutive, any four, or all five. The total positive deficiency from degree three in the retained incidences at U must be at most two, with U nonempty. There is no bound on how many pentagons a site of U can reach. These requirements are on a subgraph, and unretained edges elsewhere are arbitrary.

Take X to be the pentagons and good transitions to be between consecutive occupied sockets in the **original** five-cycle. This gives a path on three or four sites or the five-cycle as \(F_x\). Hence there is a simple incidence cycle visiting m pentagons, with exactly one diagonal. Here \(m\ge2\). It uses \(2m\) actual incidence edges, one internal pentagon route of length two or three, and \(m-1\) routes of length one or four. Its physical lengths therefore include
\[
                    3m+1+3i+j,\qquad 0\le i<m,\quad j=0,1.
\]
The first power of two above \(3m\) is strictly below \(6m\), since a positive multiple of three is not dyadic. Its residue modulo three is either one or two. Thus it is on this list. All visited physical pentagons and vertices of U are distinct. This proves an unconditional simple dyadic cycle, without a minimum comparison or an order cutoff.

For example in a triangle-free cubic graph take the singleton sites lying outside a system of vertex-disjoint pentagons. If the singletons are independent, each has all three neighbors on the pentagons. A singleton meeting a pentagon twice already gives a triangle or a square. Thus if every pentagon touched by the singletons is touched at three consecutive corners, at four corners or at all five, the claim holds. Direct edges between the pentagons can be ignored under this condition. One edge between singletons can also be ignored by spending the two units of deficiency.

### A more general sufficient price test

Replace each pentagon x by a separate physical piece with an edge to a specified socket for each neighbor in U. For good pairs require internal prices 1 and 4. For nongood pairs require 2 and 3. The same argument works with these lists, and the labels need not all have the same number of sockets. More generally one can prescribe the **whole price including the two incident edges to U** as 3 and 6, or as 4 and 5 respectively. Private intermediate sites can be included in the pieces. Multiplying all four required prices by the same power of two is harmless. The two ends in U must remain distinct on each passage and its interior must avoid U.

### Repeated contacts at a corner

The counting argument extends to a simple bipartite incidence graph B in which several different sites of U can attach to the same corner, still with at most one retained edge from any one u to a given pentagon. Use the same three, four or five occupied-corner condition. For \(Y\subseteq U\) write \(s(Y)\) for the number of **different corners** reached by Y over all pentagons. It suffices that
\[
                    s(Y)\ \ge\ 3|Y|-2\qquad(\varnothing\ne Y\subseteq U).
\]
In fact add two dummy corners adjacent to all copies of the sites of U and apply the marriage theorem to three copies of each site. Discard the dummy matches. Assign every remaining occupied but unassigned corner to any incident site in U, keeping precisely one edge per corner. This yields the preceding hypothesis.

Each occupied corner still has exactly one selected incidence after this choice. In particular the cycle can be expanded without a zero-length turn inside a pentagon.

## Limits

The degree inequality is sharp for the abstract one-turn claim. Use two labels on the same three sites of U, with the identical three-site path on both labels. Total deficiency on U is three. Every simple cycle uses the same pair twice, hence has zero or two nongood turns.

The proof uses the fact that passage at u costs nothing beyond the two incidence edges. A triangle replacing that site may add one or two. For m pentagons with one diagonal and a such triangle passages, \(a\ge1\), the full physical interval is then
\[
                          [3m+a+1,6m+2a-1].
\]
It misses if \(3m+a\) is a power. Thus simply charging an extra triangle without changing the choice of cycle does not extend this argument to arbitrary triangle sites. The degree and contact conditions are also not automatic at a finite least graph.

## Reproducible examples

Run [check_one_turn.py](check_one_turn.py) with Python 3.10 or later and assertions enabled. In the six-site example with five pentagons the specified greedy tree needs the last exchange test and supplies a physical sixteen-cycle. The second example has 31 attachment vertices and 31 pentagons with three to five attached corners. Distinct pentagons have at most one common attachment site. All 31 starting sites are tested and the actual physical lifts are checked edge by edge. The [receipt](check_one_turn.txt) also covers 256 tests on abstract transition graphs. The general argument is a written proof independent of the checks.
