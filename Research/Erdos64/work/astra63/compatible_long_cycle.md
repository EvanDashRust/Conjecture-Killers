# Long simple cycles with a compatible turn everywhere

**Theorem.** At each vertex of a finite simple graph, prescribe an arbitrary graph of allowed unordered pairs on its incident edges. Suppose every \(t+1\) incidences at the same vertex contain at least one allowed pair, with t a fixed positive integer. Then for large D, if the graph has at least D times as many edges as vertices and is nonempty, it has a simple cycle of length at least
\[
                    c_t\,D^{1/t^2}/\log^3(2D)                 \tag{1}
\]
taking an allowed turn at **every** vertex it visits. No assumption on maximum degree, or independence between the prescriptions at the two ends of an edge, is imposed. All logarithm conventions differ only by constants. In particular for \(t=2\) the forbidden pairs at a vertex need only be triangle-free.

The logical length bound is useful for simultaneous routing. We give its physical application separately. This proof is a written argument and is independent of the probabilistic walk argument for [ordered turns](ordered_turn_fraction.md). Here a cycle can have no bad turn, while in that result the condition depends on two successive turns at opposite ends of one edge.

## An almost regular selection

The local graph on a list of k incidences contains a clique of order at least \(c_t k^{1/t}\). Indeed the elementary two-color Ramsey recurrence gives \(R(t+1,s)\le {t+s-1\choose t}\), by testing neighbors and nonneighbors of one vertex and using Pascal's identity. By repeatedly removing such cliques we can partition the list into at most \(C_t k^{1-1/t}\) cliques. For \(t=1\) use a single clique, and for \(t>1\) sum the removals while the number remaining is in each successive dyadic range.

In a simple bipartite graph of maximum degree at most B, these prescriptions permit retaining at least
\[
                        c'_t B^{-1+1/t^2}
\]
of the edges so that **all** remaining pairs at every vertex are allowed. At each left vertex independently select a uniformly random color class in such a partition padded with empty classes to the same size \(q=\lceil C_t B^{1-1/t}\rceil\) everywhere. This retains a fraction \(1/q\) in expectation. Conditional on the survival of an edge, the mean of the remaining degree of its right endpoint is at most \(1+B/q\). Here simplicity is essential. Discard all edges at right endpoints now exceeding \(2(1+B/q)\), losing at most half in expectation by Markov's inequality. For a choice attaining at least that many surviving edges, take a largest class at each right vertex in its new partition. The further cost factor is at most \(O_t(B^{(1-1/t)/t})\), proving the claim. Any graph with e edges on n sites with \(e/n>1\) contains a simple cycle of length at least \(e/n\). Peel to minimum degree at least \(e/n\), then join the end of a longest path to its earliest neighbor on the path.

## A polynomial maximum degree suffices

For any fixed positive \(a,C\), suppose an n-site graph has \(e\ge a Dn\) edges and maximum degree at most \(C D^2\). We prove (1) here with constants depending also on \(a,C\). Split into two sides retaining at least half the edges between them. Sort sites on each side into dyadic classes by their original positive degrees. There are \(O_C(\log^2(2D))\) class pairs, so one pair supports at least \(c_C e/\log^2(2D)\) crossing edges. Write U and B for the respective lower class bounds with \(U\ge B\). Then \(B\ge c_{a,C} D/\log^2(2D)\) by counting on the smaller-degree side, with a constant adjusted for the upper bound \(2B\). The class orders are at most \(2e/U\) and \(2e/B\).

Independently keep each vertex on the **smaller-degree** side with probability \(B/U\). At every vertex of the larger-degree side discard its edges if the new degree exceeds \(6B\). Conditional on retaining the far end of an edge, this degree has expectation at most \(1+2B\). So the expected edge count remaining is at least \(c_C eB/(2U\log^2(2D))\), while the expected number of sites is at most \(4e/U\). By subtracting a sufficiently small multiple of the latter from the former, some nonempty outcome has ratio at least \(c'_C B/\log^2(2D)\) and maximum degree at most \(6B\). Apply the preceding selection. This gives length at least
\[
         c''_{a,C,t} B^{1/t^2}/\log^2(2D)
        \ \ge\ c'''_{a,C,t} D^{1/t^2}/\log^3(2D)
\]
for \(t\ge2\). The case \(t=1\) of the theorem follows already by peeling in the original graph.

## Concentrated degrees

Take D integral, rounding down and adjusting constants when needed. Fix \(t\ge2\). Suppose the conclusion fails and take a counterexample on the fewest vertices n, keeping D fixed. By deleting edges if necessary it has exactly Dn edges. Each nonempty proper induced subgraph has fewer than D times its order in edges. All restrictions inherit the local hypothesis.

Let H be the vertices of degree above \(100D^2\). Then \(|H|\le n/(50D)\). If the complement spans at least \(Dn/4\) edges, we are done by the polynomial maximum-degree result. Otherwise let S consist of vertices outside H with at least \(D/8\) neighbors in H. The graph between S and H has more than \(Dn/2\) edges, since H spans at most \(D|H|\) and all the other crossing edges cost at most \(Dn/8\). Therefore \(|S|+|H|>n/2\) by minimality, also when their union is the whole graph.

Match sites of S to **distinct unordered pairs** of sites of H, using any maximal matching. A site s can take a pair if it has the two edges to that pair and their turn at s is allowed. Make the matched pairs the edges of a simple graph J on H. At its sites use the original turn prescriptions on the corresponding incidences to the matched sites. They are distinct. A compatible simple cycle in J lifts to a compatible simple cycle of twice the length, using different matched sites outside H for all its edges. Thus by minimality every subgraph of J has at most D times its order in edges, and J admits an ordering with at most \(2D\) later neighbors per vertex.

There are at most \(D|H|\le n/50\) matched sites, leaving more than \(n/3\) unmatched. For any such s let A be its set of k neighbors in H. By maximality every allowed pair of these incidences projects to an edge of \(J[A]\). Counting the \((t+1)\)-sets they cover gives
\[
               |E(J[A])|\ge k(k-1)/(t(t+1)).
\]
For large D this is at least \(2\eta k^2\) with \(\eta=1/(4t(t+1))\). At least \(\eta k\) sites of A each have at least \(\eta k\) later J-neighbors in A, since the later-neighbor counts sum to the edge count and are at most k each.

Summing over unmatched sites, some \(v\in H\) is such a site for at least \(\eta Dn/(24|H|)\ge D\) different s, for large D. Choose D of them. Each has in the original graph at least \(\eta D/8\) neighbors among the at most \(2D\) later J-neighbors of v. Those two sets form a bipartite subgraph on at most \(3D\) sites with at least \(\eta D^2/8\) edges. Apply the polynomial maximum-degree argument there. Choosing the theorem constant below both fixed lower bounds gives the contradiction. The lift through J, if used, is only on distinct actual sites and edges at every stage.

The maximum-degree reduction is needed. Just selecting a single local clique independently at every vertex in the original graph can lose essentially all contacts at a very sparse set of hubs. A subgraph witnessing all the compatible transitions need not have the same degree pattern as the host.
