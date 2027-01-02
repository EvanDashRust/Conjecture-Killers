# An induced chain in a short metric bag gives a width test

2 January 2027 UTC. We use the **closed** 2-connected cells. They need not have connected private interiors. In particular we do not suppose that a fixed pair of labels is joined cheaply after other shared labels are removed. The loss in this result concerns how many other cells touch one cell **in one block**. It is explicitly recorded.

## 1. Setup and consequences

Use the hypotheses of [the induced ring theorem](expander_cell_ring.md#1-result). Thus X is simple and dyadic-free, \(n\le 2N\), with strict numerical comparison below N, bisection at T and generation by cycles of lengths through s, both \(n^{o(1)}\). The inputs are [the private lemma](finite_private.md#1-local-lemma), [the short wave through three cells](expander_cell_wave.md) and [survival through edits](expander_surviving_units.md). The latter uses [the stronger ratio proof](expander_edit_ratio.md#6-stronger-ratio-via-the-short-interruption-lists). For a version requiring only the first proof in that note replace 4 below by 16.

Let F have the cells as vertices. Use either intersection, or intersection and true X-edge adjacency, with high sites independent in the second version. In every cell mark the shared sites, every site missing any X incidence and every site low in X. Require at most R marks in each cell, \(1\le R\le n\), and order at least \(C_0(1+R)\) for a sufficiently large absolute \(C_0\). Let \(\Delta\ge1\) bound the **maximum degree inside each block of F**. This does not require a bound on the degree of X or on the number of blocks meeting one cell. Then
\[
                      \boxed{1+\operatorname{tw}(F)
                                \le \Delta R^4 n^{o(1)} .}       \tag{1}
\]
The same result holds with local R and \(\Delta\) on a single block, marking just the shared sites of that block in addition to the ordinary missing-star and low-site requirements.

For the second version let V be the union of the cells, S the distinct sites outside V seeing it in an induced parent H containing V. For nonnegative weights on V there is a separator of order at most
\[
                              |S|+\Delta R^5 n^{o(1)}            \tag{2}
\]
whose remaining components meet at most half the weight except possibly for components inside one cell. In particular for a cover of at least \(3/4\) of H by cells of at most half its order, the following physical bill holds:
\[
                 \alpha(H)|H|/8\le |S|+\Delta R^5 n^{o(1)} .      \tag{3}
\]
For instance if each shared site belongs to at most t cells and every site of X in a cell has at most d exterior neighbors, one may take \(\Delta\le \max(1,R(t-1+dt))\) by counting incidences at marked sites. The factor \(\Delta\) in (1) cannot be erased for this definition of F. Many cells meeting at just one site form a clique even if one physical deletion separates them. The corresponding cost for (2) may be an overestimate.

## 2. Cheap contact trees in one block

Take a nonbridge block Q of F. In each cell i in Q select the following contact sites. At every neighboring cell in Q take the whole intersection if nonempty. Otherwise choose one joining edge for that pair, used consistently by both cells, giving one contact per cell. Every contact site is marked. For an edge between disjoint cells the incidence is missing in the other directions within its own cell.

All the chosen contacts in i can be connected by a subgraph \(L_i\) of i with at most \(sR\) edges. Indeed the other members of Q are connected together off the **name** i. Their union with their chosen joining edges supplies walks between the contacts of i, using the chosen edges incident to i at their ends if necessary. Split a walk at every edge of i. Every such shared edge has both ends marked in i, including a joining edge of other members if it lies in i. All other stretches are walks using no i edge with ends in the marked set. By [the parity proof for noninduced subgraphs](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions), these ends are in the same class under steps of intrinsic i-distance at most s between marks. Each shared edge gives a step in the same relation. Thus the chosen contacts lie in one class. Use a spanning tree of that class and one actual path per step. A single site suffices if all contacts coincide.

These small \(L_i\) are connected in X. For adjacent names they meet or are joined by an edge. If we take a consecutive group of cells on a path in Q, its chosen incoming and outgoing contact sets are in **one** such short-step class in the union H' of these cells with their intervening connections. Indeed all the former steps are still available using the union of the marks, and every connection is a single edge or a shared vertex. This verifies the inside-forest hypothesis without assuming that deleting this entire group leaves its two ends connected externally.

## 3. A long induced path must have separated ends

Let \(i_1,\ldots,i_l\) be an induced path in Q. A block contains all edges between its sites, so this is induced in F. Suppose the two connected sets \(L_{i_1},L_{i_l}\) are at X-distance at most \(C(T+1)\), with C fixed. We claim
\[
                              l\le R^4 n^{o(1)} .               \tag{4}
\]
We may assume l large. Between successive members use the selected contacts of §2. Call an internal member good when it can use two different sites at the two interfaces. For intersection alone every member is good, since nonneighbors are disjoint. Under the edge version the only failure is two joining edges with the same site. Indeed an overlap at the site of the other joining edge would give an adjacency of nonneighbors. A failure has degree at least four at that site, and consecutive failures are impossible.

Choose good centers between indices 3 and \(l-2\) at mutual separations at least four, maximal there. Consecutive centers differ by at most eight, and the end margins are bounded by an absolute constant. Apply [the three-cell crossing](expander_cell_wave.md#4-a-middle-cell-giving-the-size-test) at each center using the two contact sets at the outer interfaces of its triple. These end sets are disjoint from the center and from each other. Their union is in one class by §2. The marked count is at most \(3R\) and the middle order suffices. This gives a route avoiding both contact sets except at its two actual ends and a second such route one edge longer with the **same** ends. Both cost \(O(s(R+\ln(2n)))\).

Join triples by the intervening connector chains, each of one to five cells, as in [the physical lifting](expander_cell_ring.md#3-one-simple-physical-cycle-with-frequent-choices). Their internal prices are at most \(5sR\) by §2, allowing trivial joins. Each required intercell joining edge is added once. At the two ends take the indicated nearby sites in \(L_{i_1},L_{i_l}\) and include the connector portions from them up to the outside contacts of the first and last triples. They have boundedly many cells and cost \(O(sR)\) using the chosen trees, allowing a zero portion if the end is already the contact. All choices are simple and independent. Nonconsecutive cells are disjoint and each contact set between a triple and its neighboring connector is avoided internally on the triple. A joining edge at one interface cannot put a contact in a nonneighboring cell. In particular alternate interiors miss the rest of the original route outside their own triple traversal.

With the shorter options this gives a physical path P of \(M\gtrsim l\) edges covered except for its two end connectors by active windows of length at most
\[
                           W=O(s(R+\ln(2n))) .
\]
Assign the following connector and intervening joining edges to the preceding triple. The two ends of P are joined in X by a path of cost at most \(d=O(T+1)\) by the hypothesized short connection. The end connectors were included in P before this shortcut test. Only distance is asserted here. The walk can be simplified and need not avoid P.

On that path take two successive P visits spanning at least \(M/d\) edges on P. Such visits exist because the signed coordinate changes telescope to M. When this span exceeds one, the leg and the old section give one genuine simple cycle of length \(M'\ge M/d\). On that cycle the retained complete active windows of P still cover at least
\[
                       M'-d-(d+4)W-O(sR)
\]
edges after discarding those cut at an end and those whose **alternate** interior meets the leg away from its own window. Each open leg site hits at most one external alternate interior. Intersections internal to a window by its own alternative are allowed by [the survival proof](expander_surviving_units.md#2-two-variations). One may drop the two end windows outright.

If (4) fails, pass to a sequence with \(l\ge R^4 n^\eta\), \(\eta>0\), and \(\ln R/\ln n\to x\). Then \(M'\ge n^{4x+\eta-o(1)}\) while \(W\le n^{x+o(1)}\) and \(d=n^{o(1)}\). Take fixed \(x<\delta,\ 4\delta<\epsilon<4x+\eta\). The windows of length \(o(n^\delta)\) cover all but \(o(M')\) edges on this one cycle, contradicting [the surviving-unit bound](expander_surviving_units.md#1-a-sparse-set-of-short-active-windows). This proves (4). The same calculation at \(16\delta<\epsilon\) gives the alternative exponent 16.

## 4. An induced path back to a short metric bag

The following finite argument converts (4) to width. We include the proof of the induced-path construction.

Work in the component of X containing the cells of Q. Take a root there, with integral levels given by distances from that root. Within each level group together sites connected using only levels at least that large. As in [the level tree](radial_thin.md#4-layers-and-arbitrary-connected-pieces) these parts form a rooted tree, since each has one parent on the preceding level, and ends of any edge of X are in one part or neighboring parts. Each part has X-diameter \(O(T+1)\). Indeed take a geodesic between two sites on level i in such a part. Each of its sites has level at least \(i-T\) by comparison with the high-level path. Its middle site is within T of one of the two paths descending to the root by comparing with their concatenation. That nearby site has level at least \(i-2T\), so the middle is within \(3T\) of one end.

Use bags for Q indexed by this tree. At a node put every i whose \(L_i\) meets the part of the node or its parent. This is a decomposition of Q. The projections of \(L_i\) are connected, so its bags form a subtree. Every neighbor pair has a common bag by §2. Two names in the same bag satisfy the proximity test of §3 because a parent and child part have an edge between them. In particular the induced-path bound (4) applies to **any** two ends in the same bag. There is no upper bound here on the bag cardinality.

For large \(w=1+\operatorname{tw}(Q)\) take \(h=\lfloor(w-1)/2\rfloor\) robust terminals **in Q** by [the elementary selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). With at most \(j=\lfloor h/10\rfloor\) names removed, the giant is the component retaining at least \(h-j\) terminals. Any two such giants meet in a terminal. Their sets of bags are intersecting subtrees in the decomposition just constructed. A common bag S exists: the highest site of each subtree is an ancestor of every site therein, and a deepest of those highest sites belongs to all subtrees. Thus S meets the giant after every one of these deletions.

Start at \(v_0\in S\). Given an induced path up to \(v_i\), let \(G_i\) be the giant after deleting the closed neighborhoods of \(v_0,\ldots,v_{i-1}\). Maintain that \(v_i\) sees \(G_i\), with the initial graph connected. As long as \((i+1)(1+\Delta)\le j\), delete also the closed neighborhood of \(v_i\) to get \(G_{i+1}\subseteq G_i\) by intersection of the giants. Inside \(G_i\) there is a route from a neighbor of \(v_i\) to \(G_{i+1}\). At its first entry take the preceding vertex as \(v_{i+1}\). That vertex lies in the deleted neighborhood of \(v_i\), and is different from \(v_i\) since \(v_i\) itself has no neighbor in \(G_{i+1}\). It sees the new giant and misses every earlier closed neighborhood. This proves the invariant and inducedness.

At the final index \(t=\lfloor j/(1+\Delta)\rfloor\), if \(t\ge1\), extend from \(v_t\) by a shortest path to \(S\cap G_t\) in \(G_t\cup\{v_t\}\). This includes the zero extension when appropriate. The result is induced because \(G_t\) misses the closed neighborhoods of all predecessors. Both ends are in S and its length is at least t. Now (4) proves \(w\le \Delta R^4 n^{o(1)}\), also covering \(t=0\) by \(w=O(\Delta)\). Taking the largest block width proves (1) for F. This is a terminal argument on the name graph only. No degree or order test for a minimum is invoked there.

## 5. Physical transfer

In the second adjacency version, assign every site of V to just one cell containing it for weight purposes. In a decomposition witnessing (1) assign that cell's total to any one bag containing its name. Delete the marks of all cells in a weighted centroid bag and the sites of S in (2). The cost is at most \(R(1+\operatorname{tw}(F))+|S|\). Each surviving site of a centroid cell is private and has no neighbor outside it. Other surviving components meeting V project into one branch of the decomposition, by the intersections and intercell edges included in F. They carry at most half the weight. This proves (2), and the same [component union test](port_depth.md#3-consequences-for-the-lower-selection) gives (3). For the intersection-only version one must ensure separately that intercell edges do not give extra adjacencies, or delete a cover of such edges and add its cost.

In particular at subpower marks and subpower degree **in the name blocks** one has a physical separator costing \(|S|+n^{o(1)}\), even at unbounded maximum degree within the cells themselves. Conversely under a power excess of the parent bill over both exterior and mark costs there must be a high-degree name in one block. This does not assume radial growth implies expansion. The direction uses a subpower geometric diameter on one bag and a genuine return in the original physical X.

[Finite controls](port_induced_width_check.py) and [receipt](port_induced_width_check.txt) test the bag construction and induced extensions against ordinary graphs, and arc extraction with repeated contacts.
