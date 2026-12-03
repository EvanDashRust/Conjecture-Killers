# Width of a cubic two-pole with a 3-connected cap

Let H be finite, connected and simple, with two distinct nonadjacent vertices s,t of degree two and all other vertices of degree three. Suppose F=H+st is 3-vertex-connected and H contains no simple cycle of length a power of two ≥4. Write d,b for the shortest and longest lengths of simple s–t paths in H. Then **b≥2d+1**. This excludes the strict-ratio ring construction from a single pole with these cap hypotheses. It does not assert that the intermediate lengths occur.

### Rooted linkages

In a simple cubic 3-connected graph mark the edge lr. Call its other neighbors the left and right parents. Assume the parent sets are disjoint and that no proper cyclic 3-edge cut contains lr. There are three channels (paths in the graph minus l,r) with pairwise disjoint interiors, no parent internally, and three distinct parent pairs. Among such charts the possible pairs of singleton parents include a perfect matching between the left and right parent sets. The singleton parent on either side has incidence one in the chart, the other has incidence two.

To see this, remove lr and take maximum edge flow of unit capacities between the two three-site stars. Trimming tracks at their last left and first right parent produces channels. Interior vertices of edge-disjoint channels cannot coincide by cubicity. A cut of at most two separating the stars would become a cyclic 3-cut on restoring lr. Both shores contain at least three vertices and a cubic forest shore on m vertices has boundary at least m+2. A triangle containing l and its two parents, or the analogous right triangle, already gives this excluded cut.

In flow four every parent has two tracks. If all four pair types occur, omitting any one gives the four possible singleton patterns. In the aligned case the double tracks of the two groups have a joining path in the graph minus l,r, internally off both groups and with neither endpoint a parent by saturation. Splice a half track of each group using the join, retaining one untouched track per group. The two orientations of this splice give complementary singleton pairs.

In flow three choose a minimum edge cut and split its three joining edges into half edges with temporary degree-one tips labelled 1,2,3 in each shore. The two sides can choose their fans independently and glue equally labelled tips across the original edges. Suppose one side has twin paths L1,L2 from u to tips 1,2 and Q from v to tip 3. It admits another fan with single parent u ending at 1 or 2. Otherwise, retaining L1 and deleting l and its vertices (that is, deleting l and the vertices of L1), the two-fan from v to tips 2,3 is blocked by a single vertex p1 on Q different from v, by Menger. Retaining L2 gives a blocker p2 on Q in the other deletion. Relabel to put p1 weakly before p2 along Q from v. A path from v to a first twin contact on L2 must meet p1, by appending the tail to tip 2. A first contact on L1 must meet p2 by the same argument. Its prefix up to p2, followed by the Q-tail to tip 3, avoids L1 and hence meets p1 on the prefix when the blockers differ. First contact cannot be u, whose two incidences off l are saturated. A path to tip 3 missing both twins also meets p1. Therefore deleting l,p1 disconnects v from the far star. If p1 is a temporary tip, delete the real far endpoint of that cut edge instead. The far root is not that endpoint since all its neighbors except l are in its star. This contradicts 3-connectivity. Thus switching the single parent can change the label as claimed.

For each possible single parent take its nonempty set of singleton labels. The two sets on one side cannot both be the same singleton by the switch. A pair of parents is good if labels at its two ends can be chosen different, since this realizes three distinct types. Bad pairs form at most a matching, so the good pairs contain a perfect matching as required. This edge version includes channels of length one, cuts incident with parents, and coincident immediate feet. Concatenating the three channels in the order of the path they form on the four parents always gives one simple physical path.

### Chain of cuts

Suppose b≤2d. The weighted adjacent-edge circumference bound and the archived exhaustive ordinary-pole census give d≥9, as derived in [WeightedTerminalRails.md](WeightedTerminalRails.md). In the absence of a proper cyclic cut through st the rooted linkage gives b≥3(d−2)+2>2d. Hence there are k≥1 such cuts. Orient their shores toward s. Two nonnested shores A,B would satisfy

    |δ(A−B)|+|δ(B−A)| = 6−2|E(A∩B,V−(A∪B))| ≤ 4

by the marked edge, contradicting 3-edge-connectivity. For successive strictly nested shores A⊂B, the only edge from A to the exterior of B is st, since |δ(B−A)|=6−2|E(A,V−B)|≥3. The k pairs of actual cut edges therefore join consecutive pieces, with no overlap of the cut edges. A middle piece is connected because its boundary is four and each separately connected part would need three exits. At a proper cyclic cut the three ends on either side are distinct, since moving a repeated end across the cut gives a cut of size at most two with nonempty shores.

Contract each outside shore of a piece to a vertex. Each end piece acquires one hub. A middle piece acquires two hubs connected by the retained st. The caps are simple cubic 3-connected graphs. Simplicity follows from distinct ends at each cut, and cuts of size below three would lift to F. A simple cubic 3-edge-connected graph is 3-vertex-connected. A proper cyclic 3-cut of a piece cap containing its marked edge would lift to another cut strictly between the cuts used to form it, or before the first or after the last. All these cuts were already included. In particular the end piece is 2-connected by deleting its hub from its cap.

### Local inequalities

For an end piece write a0,a1 for its two exit sites and d_i,B_i for its shortest and longest paths from its physical root to a_i, allowing the unused exit as an interior vertex. Then

    B_i ≥ d_i+2d_(1−i)−2.

In the disjoint-star case choose a chart of the capped end with a_i the singleton on the hub side. Remove the two artificial hub edges from consideration. Each channel ending at a_j has length ≥d_j−1 and one real initial root edge is added. If a_j is a neighbor of the root, the inequality towards the other parent is immediate. Towards a_j, use a cycle containing the root edge to a_j and the other exit. Such a cycle exists in the 2-connected end, by subdividing the specified edge and taking a common cycle through two vertices. The alternate arc has length at least d_(1−j)+dist(a_j,a_(1−j))≥2d_(1−j)−1.

In a middle piece let d_ij,B_ij be its shortest and longest paths from left exit i to right exit j. For identical endpoints use only the trivial path. Some permutation π satisfies for both i and j=π(i)

    B_ij ≥ d_(i,1−j)+d_(1−i,1−j)+d_(1−i,j).

With four distinct ports this is the rooted linkage bound, without either hub. If there is a unique overlap w, write x,y for the other left and right exits. Vertex w has a single physical neighbor z. The triangle of the two hubs with w is separated from the remainder by a proper 3-cut with distinct exits x,y,z. Indeed the complement has at least three vertices, since x≠y and its order is odd. Its cap is 3-connected by contraction, hence deleting the hub leaves a 2-connected graph. In that graph there is a path from z to y through x (a fan from x to z,y), and likewise from z to x through y. Prepending wz proves the inequalities for the two cells w→y and x→w. If both ports overlap, the middle consists of one edge between the two overlap sites. Otherwise its physical remainder would have boundary at most two. Call this middle a rung. The cross permutation realizes the displayed inequalities there.

### Global lengths

Every simple terminal path uses exactly one edge of each two-edge seam, by parity and simplicity. Conversely any choice of one edge per seam and a simple connecting path in each visited piece gives a simple path since pieces have disjoint vertices. Two tracked choices need not be disjoint from each other. For each middle write A for the sum of its two distances on π and C for their sum on the opposite permutation, m=min(A,C), q=max(A,C). Write D=d_0+d_1 for each end. By tracking two complementary seam states through arbitrary independently selected permutations, one obtains

    2d ≤ 2k + Σ_ends D + Σ_middles m,
    2b ≥ 2k + Σ_ends(B_0+B_1) + Σ_middles B^π,

where B^π sums the two longest lengths on the good permutation. Set E_end=B_0+B_1−2D and E_mid=B^π−2m−2. Then

    2(b−2d) ≥ −2 + Σ_all E.

Here E_mid≥q−2 because B^π≥A+2C. It is zero for a rung. For four distinct ports q≥3, since q=2 would force the four cross edges of a physical square. For a single overlap q≥4 since the two paths from w to x,y have length at least two. Thus each nonrung costs at least one unit. Two consecutive rungs make a physical square, as do a triangle end and its neighboring rung.

At an end E≥D−4 by the end inequalities. A triangle has E=0. Every other end has E≥2. It suffices to consider D≤5. At order at least nine the three-defect theorem gives a physical 4-divisible cycle of length at least twelve in the dyadic-free end. Any two distinct sites of a 2-connected graph with such a rim have a path of length at least six, by joining them disjointly to the rim and using its longer arc (a site already on the rim can have a zero-length join). Hence B_0+B_1≥12. The only smaller dyadic-free cubic three-poles apart from the triangle are the two seven-vertex types, for both of which every port pair has longest length six. The finite classifications and spectra are in [three_pole_networks.md](../reviewer/three_pole_networks.md). [Choi, Chu, Kim and Park](https://arxiv.org/abs/2605.02731)

### Spending at most two units

Narrowness implies ΣE≤2. If there is a nontriangle end then the other end is a triangle and all middles must be rungs. None can adjoin the triangle. Therefore k=1 and at the nontriangle D≤6, so d≤1+1+3=5.

With two triangles there are at most two nonrungs. With zero or one there are no rungs, k≤2 and m≤4 at a middle, giving d≤6. With two nonrungs both have E=1, four distinct ports and q≤3. With no intervening rung k=3 and d≤8. With one intervening rung k=4 gives d≤9, attaining nine only if both nonrungs have m=q=3. In such a middle each permutation has distances 1 and 2. The two length-one cross edges share a port, say a1 joined to b1,b2. There is no third edge among ports. Three port edges would leave at most two incidences to the nonports, violating 3-edge-connectivity of the cap if any nonports exist. With only four ports all physical degrees are two, making a square. Thus a2's paths of length two to b1,b2 have distinct internal vertices p,q (a common one creates a square). The resulting six vertices have only two unused physical incidences, at p,q. They must join each other since any further vertices would have cap boundary at most two. There is a four-edge path between either pair of same-side ports, explicitly a1,b1,p,q,a2 or b1,p,a2,q,b2. The same holds with sides or indices interchanged. At a triangle end its two-edge internal arc and the two actual seam edges now close a physical eight-cycle. This excludes the sole remaining possibility d=9 and finishes the proof.

The graph-level argument is written mathematics. Its finite search dependency is the complete two-port search through order 28 reported in [the census log](../physical_dichotomy/atom_replay/two_port_check.log), together with the classification through seven used at the ends. The proof has no Lean graph-level replay. Arbitrary degrees, more general caps and density of the terminal spectrum are separate questions.
