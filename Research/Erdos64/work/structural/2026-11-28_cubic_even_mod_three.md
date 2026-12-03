# Every finite cubic graph has an even cycle of length 2 or 4 modulo 6

Throughout the theorem the graph is undirected and simple. Temporary cubic completions may have parallel edges. Suppose toward contradiction that all even cycles have length divisible by three. The following arguments prove the statement for arbitrary connected cubic graphs, including those with bridges.

## A bipartite density bound

If a 2-connected subcubic graph X has every cycle length divisible by three and is not a mere polygon, then

    5|E(X)| ≤ 6|V(X)| − 3.

Suppress the degree-two vertices to a 2-connected cubic multigraph K with b branching vertices and 3b/2 edges. In K, write m for the number of series classes (edges have identical membership in simple cycles). For a class of r edges, deleting the edges leaves their circular arrangement of r components. Each component is nontrivial: an empty place between adjacent class edges would be a degree-two vertex. Therefore its number of edge-containing blocks is at least r. The cosimple-matroid block budget of 2026-11-28_series_budget.md is Σ_C (b_C−1) ≤ (m−3)/2. Hence 3b/2−m≤(m−3)/2, giving m≥b+1. Each of these classes is subdivided to a class of size divisible by three in X by the cycle-indicator argument in that same note. Thus |E(X)|≥3(b+1). Since |E(X)|−|V(X)|=b/2, this is the desired inequality. A polygon itself satisfies it when it has length at least three.

For any connected bipartite subcubic X all of whose cycles have length divisible by three, one also has

    4|E(X)| ≤ 5|V(X)| − 4.

Delete all bridges. Nontrivial components are 2-connected because their maximum degree is three. A polygon has at least six vertices. A nonpolygon component has at least two branching vertices and n=e−b/2≥(5/2)b+3≥8 by the previous proof. Thus 5n−4e≥4 for each component: this follows from 5e≤6n−3 when n≥8, and by direct evaluation on polygons and singletons. Adding the bridges costs four per edge, one fewer edges than components.

## Real triangles

Suppose a triangle has outgoing spoke paths of positive lengths p_A,p_B,p_C ending at three distinct vertices A,B,C in a 2-connected complement. The paths and the triangle are otherwise disjoint from one another and from the complement. Suppose one spoke, say B, has length 1. In the complement take a path A–B–C, which exists by a two-fan from B to {A,C}. For each of the three subpaths between ports, write t for its length plus the lengths of the endpoint spokes. The triangle provides cycles of lengths t+1 and t+2, so t mod 6 must belong to {4,5}. But t_AC=t_AB+t_BC−2p_B, which belongs to {0,1,2} mod 6. Contradiction. It suffices that such a path exists in a subdivision of a 2-connected complement with the same ports.

## Cubic torsos

Let K be a 3-edge-connected cubic graph on at least four vertices. It is simple and 3-vertex-connected. In fact parallel edges give a two-edge cut, and a two-vertex cut in a bridgeless cubic graph forces either a two-edge cut or a cut-vertex after allocating the three incidences at either boundary vertex to each component. In K every triangle contracts to a simple 3-connected cubic graph, except K4. The outgoing neighbors are distinct (a diamond in a cubic 3-connected graph forces K4). The contraction preserves 3-edge connectivity since every edge cut in the quotient was a cut of the original.

Three types of realizations are needed:

1. K is an actual subgraph.
2. K with a marked edge e subdivided exactly once is an actual subgraph.
3. All edges other than a marked e=xy are actual. There are both even and odd paths from x to y, internally disjoint from K, to replace e.

In all three cases, if K has a triangle whose three edges are genuine, its contracted complement is 2-connected by the preceding observations. If e lies in the complement, replace it by any one physical realization, subdividing it. If it is a spoke, extend that spoke and use one of the other two as the middle spoke in the triangle argument. K4 has a 4-cycle avoiding any one edge. Hence no genuine triangle exists.

Take a maximum cut of ordinary or signed K, with h satisfied edges. Ordinary edges ask for opposite sides; a signed exceptional edge may ask for the same side. The spanning graph H of satisfied edges is connected: flipping a component otherwise gains all previously unsatisfied edges leaving it. H has no bridge because flipping one side of a bridge would gain all but one edge of the corresponding edge cut in K, which has size at least three. Thus H is 2-connected, subcubic, and has minimum degree two.

In cases 1 and 2 take all edges ordinary except that in case 2 the edge e asks for equal colors. In case 1, K is triangle-free and the Bondy–Locke cut bound gives h≥4|E(K)|/5=6n/5, where n=|V(K)|. All cycles of H are even cycles of the original graph, giving 5h≤6n−3, impossible. In case 2, the physical graph B obtained by subdividing e is triangle-free since it has no genuine triangle. Given any coloring of K, optimally coloring the subdividing vertex makes cut(B) exactly the signed objective plus one (on the same coloring). Hence h+1≥4(3n/2+1)/5, or 5h≥6n−1. Subdivide e in H if it is satisfied; all cycles become physically present even cycles, so the 2-connected density bound gives 5h≤6n−3+1, again impossible.

In case 3, first exclude a triangle xuy containing the virtual edge. For K≠K4, the remainder K−{x,u,y} is 2-connected and is entirely real. It has three vertices of degree two and all other vertices degree three. If bipartite the connected density bound forces its order s≤2 by 4(3s−3)/2≤5s−4. Thus it is nonbipartite. Any two given vertices in a nonbipartite 2-connected graph have paths of both parities (join them disjointly to an odd cycle). So the outgoing neighbors can be connected through the remainder with either parity. For an even exterior x–y path P write E=|P|. Close P and the short xuy path in turn with a common even x–y path in the remainder plus its two spokes. This gives E≡2 (mod 3). Close xu and P followed by yu in turn with a common odd x–u path through the remainder plus its two spokes. This gives E≡0 (mod 3), impossible.

Now K is triangle-free. Take its ordinary maximum cut with h≥6n/5. Choose a real odd outside path of length O. If e belongs to H, make d∈{0,1,2} extra subdivisions of e so that 1+d≡O mod 3; otherwise put d=0. Every cycle in the modified H has length divisible by three. Indeed every H cycle was even and the replacement by the physical odd path preserves its parity and is simple. The density bound gives 5h≤6n−3+d<6n, impossible.

## Extracting one of the three realizations

A connected bridgeless cubic graph is 2-connected. A connected cubic graph with a bridge has an end component B after deletion of all bridges. A singleton cannot be an end component (it would have total degree one), so B is 2-connected. It has exactly one degree-two vertex r, all others cubic. Suppress r to obtain a bridgeless cubic multigraph D with one distinguished edge e0. In the bridgeless case take D to be the original graph and have no distinguished e0. If D is 3-edge-connected, it gives case 1 or 2 directly. D cannot be the two-vertex triple edge: neither that graph nor its once-subdivided version is simple.

Otherwise choose a smallest shore S of a two-edge cut of D among shores with no e0 internal to S (if e0 is absent this is vacuous). Such a shore exists by choosing one side of any two-edge cut. Both sides of a two-edge cut are connected. The cut edges have distinct endpoints in each shore, since D is bridgeless and cubic. Write x,y for their ends in S. The completion K=D[S]+xy is cubic and bridgeless. It has no two-edge cut: if a cut splits S while keeping x,y together, its shore avoiding x,y is a smaller eligible shore of D. If the cut separates x,y, its nonvirtual cut edge and the outgoing D edge at x bound the part containing x, again a smaller eligible shore. Thus K is 3-edge-connected. The edges in D[S] are real and form a simple graph, so K cannot be the two-vertex triple edge.

We find both parities for an exterior x–y path. Write U for the other shore, interpreted physically with e0 subdivided if internal to U. It has exactly two deficient vertices (the cut-edge endpoints) and at most one additional deficient vertex (the subdividing vertex). Its minimum degree is two. If U were bipartite, every cycle is 0 modulo 3, and the connected density inequality with s=|U| and d≤3 degree-two vertices gives 4(3s−d)/2≤5s−4, or s≤2d−4≤2, impossible in a simple graph of minimum degree two. Hence U is nonbipartite. The graph U completed by an edge between its cut-edge endpoints is 2-connected (all possible cut-vertices separate these two endpoints and the completion bypasses them). Its odd cycle supplies both path parities between them by the two-fan argument for 2-connected rooted graphs, even if U itself has cut-vertices. See Cheng et al., Lemma 3: https://arxiv.org/pdf/2506.08692 . Appending the two outward paths from S, with a subdividing vertex if appropriate, preserves availability of both parities. This is case 3 and completes the contradiction.

Sources: the triangle-free subcubic maximum-cut estimate used above is the result of Bondy and Locke; it is stated with a proof reference in X. Zhu, https://www.math.nsysu.edu.tw/~zhu/papers/simpleproof2008-6-26.pdf . The 3-connected unspecialized result also follows from Gao, Li, Ma and Xie, https://arxiv.org/abs/2210.03959 . The two-terminal completion treated here need not itself be 3-connected in the original graph.
