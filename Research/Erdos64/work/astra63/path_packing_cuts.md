# A capacity bound on shared sites near many disjoint paths

31 December 2026 UTC. This localization uses the [long-cycle packing bound](polynomial_cycle_packing.md) **for arbitrary degree**. The argument requires only that bound in the given graph. It does not require the bound in any graph with rescaled parameters. The same localization is available if one has the stated packing hypothesis by some other method.

## 1. Data and statement

Consider a sequence of finite simple graphs G on n sites. Call a quantity small if it is \(O(n^{1-\gamma})\) for some fixed \(\gamma>0\), which can change at different uses. Assume for every fixed \(\theta>0\) that the number of sites covered by **any** family of vertex-disjoint cycles of length at least \(n^\theta\) is small, with constants allowed to depend on \(\theta\).

Use \(k=n^{1-a+o(1)}\) disjoint paths called rows, each on \(T=n^{a+o(1)}\) sites for a fixed \(0<a<1\). We give a small set S such that each component of \(G-S\) meets at most one row. For each i put \(A_i\) equal to the union of the components meeting row \(P_i\). The \(A_i\) are disjoint even when S cuts every row.

There are sets
\[
 H\subseteq S,\qquad X_i\subseteq A_i,\qquad Y_i\subseteq S
\]
with
\[
                T|H|+\sum_i (|X_i|+|Y_i|)\quad\hbox{small}.       \tag{1}
\]


Every component of \(G[A_i-X_i]\) meeting \(P_i\) has **all** its G-neighbors among its own vertices and \(H\cup X_i\cup Y_i\). In particular to keep a row we may keep these components, the indicated boundary and \(S\cap P_i\). Except at the boundary and \(S\cap P_i\) we retain full original stars. H can be reused for any collection of rows at the cost of one copy for the collection, even if all of its sites have arbitrarily large degrees.

## 2. First separation

Take any vertex-disjoint links between different rows, missing all rows internally. Their number m is small. Otherwise pass to a sequence with \(m=n^{1-o(1)}\). Put
\[
                        D=\lfloor m/(10k)\rfloor=n^{a-o(1)}
\]
in lower-bound notation. Greedily thin to contacts D edges apart on every row. Each retained link discards at most \(4D\) links including itself, since all ends are distinct. The multigraph on k rows of retained links, allowing parallel pairs, has at least \(5k/2\) edges and maximum degree at most \(1+T/D=n^{o(1)}\).

Take disjoint cycles of this multigraph until the remaining graph is a forest, allowing two-edge circuits. Together they use at least \(k/n^{o(1)}\) rows by the degree bound. Each lifts to a simple cycle in G using row intervals of at least D edges and the given links. Different lifted cycles are vertex-disjoint. The resulting coverage is \(n^{1-o(1)}\) at lengths at least \(n^{a/2}\), impossible.


Use distinct binary names of length \(\lceil\log_2 k\rceil\) for the rows. For each bit separate the unions of the rows on the two sides using Menger, permitting cuts of the terminal sites. A vertex-disjoint linkage gives as many links of the preceding type by trimming each path to a section between consecutive visits to different rows. Thus the union S of the bit cuts is small, and it gives the required separation. This part of the penalty does not depend on T times the number of labels in S.

## 3. Local colors

We will also need the following elementary form of the properly colored cycle principle. In a simple bipartite graph on x left and y right vertices, color the incidences independently at each left vertex, with at most D in each single color there. If
\[
                             |E|>Dx+y
\]
there is a simple cycle using different colors at each visited left vertex. There is no color requirement on the right.

Here is a proof. Choose a subgraph with both parts nonempty, of minimal order subject to
\[
                          |E|>D(x-1)+y
\]
using its own part sizes. Neither part can have size one. Left degrees exceed D and right degrees exceed one by minimality. The subgraph is 2-connected. Indeed splitting at a cutvertex or into distinct components gives two smaller graphs with nonempty parts, counting no edge twice. The sum of their right hand sides is at most that of the whole graph. In the split at a right vertex this uses \(D\ge1\).

Give each right incidence its own color, so each vertex v now has at least two colors. Introduce two sites \(u_v,w_v\) joined by an edge, and for each local color c at v two sites \(r_c,s_c\) joined by an edge, with \(s_c\) adjacent to \(u_v,w_v\). All these sites are private to v. Represent each old edge by one edge joining the two \(r_c\) sites specified at its ends. Use the perfect matching comprising the \(u_v w_v\) and \(r_c s_c\) edges.


None of these matching edges is a bridge. For \(u_v w_v\) use a triangle. From \(r_c\) there is a way out and back to \(r_{c'}\) of a different color, avoiding the internal edges of v, since the old graph minus v is connected. Now reach \(s_c\) through \(s_{c'},u_v\). A different perfect matching exists by the elementary argument below. It must use a represented old edge because the specified matching is forced if no such edge is used. At each vertex using such an edge it uses exactly two represented old edges of different colors. Indeed for every \(r_c\) going outside the corresponding \(s_c\) must use \(u_v\) or \(w_v\), leaving an even number of those two sites. This gives the desired cycle.

For completeness, in any nonempty loopless multigraph with a perfect matching having no bridge edge, choose a longest simple alternating path starting and ending with matching edges. At its last site use a different edge, possible by the nonbridge hypothesis. Its other end must be earlier on the path, since a site outside the path would have its mate outside too, allowing extension. If the resulting cycle is even, including a possible parallel pair, flip the matching along it. If odd, contract this cycle and drop loops. There is exactly one matching edge leaving it, at the earlier endpoint of the closing edge. The surviving matching is perfect with no bridge edge, since any bypass of a surviving edge still yields a bypass after contraction. The graph remains nonempty and smaller. Inductively a second matching there lifts, using the unique exit it chose at the contracted site and matching the even remaining path around the odd cycle. The lift differs on a surviving edge. This proves the assertion.


## 4. One flow with local and global copies of the labels

Use a network with source connected to every site of \(P_i-S\) in its own \(A_i\). In \(A_i\) use all edges in both directions. From an \(A_i\) site adjacent to a label \(y\in S\) go to a local copy \((i,y)\), then to the global y, then to the sink. There are no other directions out of the label copies. Give unit vertex capacity to every \(A_i\) site and every local copy, and capacity T to each global y. Implement these by splitting the sites and give all other arcs capacity greater than n.

Take a maximum integral flow. Discard circulations. Trim each path from its last row site through to its indicated label, retaining the terminal and omitting the formal network arcs. These are true paths, disjoint outside S. Their starts are distinct, the interiors miss all the rows, and they give a simple bipartite graph between rows and S, by the capacity of a local copy. Its degrees on both sides are at most T. This is also valid when an exit label lies on a row.

Suppose the flow has size \(n^{1-o(1)}\) on a subsequence. Discard paths whose label is on their own source row. There are at most \(|S|\) such paths since a label lies on at most one row. Choose independently a random half of the rows, keeping paths from these rows to labels not on any chosen row. Each remaining path survives with probability at least \(1/4\). Fix a choice keeping \(m=n^{1-o(1)}\) paths.

Set \(D=\lfloor m/(10k)\rfloor\) as before. Split the chosen rows into bands of D consecutive sites, with a possible final shorter band. Keep the odd or even bands on each row so that at least half its paths remain. Give each retained band its own local color. Different colors on that row have separation at least D. Every color has at most D incidences.


By §3 we can choose disjoint cycles obeying the colors until at most \(Dk+|S|\le m/5\) edges remain. Each cycle using j rows and j labels removes at most \(2Tj\) edges in the choice process. Thus \(\Omega(m/T)\) rows are used. Lift each cycle by its chosen paths, **one visit at each global label**, and the intervals between its two different bands in each chosen row. The lifts are genuine disjoint simple cycles since no chosen row contains a chosen target, no connector interior meets such a row, and every connector interior avoids S and all the others. The lifts have lengths at least D and total length at least \(\Omega(mD/T)=n^{1-o(1)}\). This contradicts the packing hypothesis at threshold \(n^{a/2}\).

So the flow is small. A minimum cut gives H from the global labels, \(Y_i\) from the local copies, \(X_i\) from the original sites of \(A_i\). Its exact cost is (1). Any neighbor of a surviving component in §1 is either an \(X_i\) site or in S, by first separation. Reaching a label in \(S-(H\cup Y_i)\) would give an uncut source-to-sink path. This proves all assertions.

A shared vertex may be copied into an arbitrary number of the local boundary lists, but those copies are paid individually unless the actual vertex is in H. No simultaneous test on artificial copies has been used.


[Finite controls](check_path_packing_cuts.py) test the two-color case on three left and four right sites and explicit cuts in 120 randomly generated networks including occupied S sites and high-capacity exits. [Receipt](check_path_packing_cuts.txt). They do not verify the packing input or the asymptotic estimates.
