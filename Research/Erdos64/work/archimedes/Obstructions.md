# Stress tests for the radial bridge

**These are counterexamples to graph-theoretic implications. None is a counterexample to Erdős–Gyárfás.** In particular, retaining any fixed finite list of cycle prohibitions is weaker than avoiding all dyadics.

## 1. Exponential growth at every center with uniformly small separators

**Theorem A.** There are finite simple cubic 3-vertex-connected graphs of unbounded order with the following simultaneous properties, for absolute constants \(c,C,L>0\).

* For every center and every completed R, \(|B_R|\ge c2^{R/2}\).
* If \(R+L\) is completed, \(|B_{R+L}|\ge 2|B_R|\). In particular these graphs license a common fixed multiplicative gain over additive radius blocks.
* Every induced X of order \(u\ge2\) has \(\alpha(X)\le C/u\). The whole graph has no low sites. No pair of edges is a cut, so every ambient series class has size one.

Take a tree of height h with three children at its root and two at every other internal vertex. Join the leaves in their cyclic plane order. Call the resulting Halin graph \(H_h\). It is cubic. Deleting two edges cannot disconnect it. If both are tree edges each tree component still contains a leaf, since a connected set of m internal vertices has \(m+2\) tree edges leaving it. If only one is a tree edge the surviving leaf path suffices. If neither is, the tree remains. A simple 3-edge-connected cubic graph is 3-vertex-connected. Indeed a cutvertex has too few incident edges to supply three per component. Two separating vertices would have two components with three edges each, neither vertex adjacent to the other. Each component meets both vertices and adding its double neighbor to it gives a two-edge cut.

For a center x at height a **above the leaves**, put
\[
                 f_a(R)=\min(R,(R+a)/2).
\]
We show
\[
                   2^{f_a(R)-1}\le |B_R(x)|\le 128\,2^{f_a(R)}
                   \quad (R\le\operatorname{ecc}(x)).             \tag{1}
\]
If \(R\le a\), descend R. Otherwise ascend \(\lfloor(R-a)/2\rfloor\) and take every leaf below that ancestor. This is possible since \(\operatorname{ecc}(x)\le 2h-a\). For the upper bound, a tree-only path ascending i then descending uses one ancestor and at most \(3\cdot 2^{\min(a+i,R-i)}\) descendants including that ancestor. Sum the geometric tails on either side of the intersection, costing at most \(12\cdot 2^{f_a(R)}\). There is nothing else to count for \(R\le a\).

For paths using the leaf rim write b for the final height and \(r=R-a-b\ge1\). The initial tree part ends at a leaf after \(a+2i\) steps. Between successive rim steps use tree parts of lengths \(2j_t\), and the last tree part uses \(b+2k\). Take shortest paths so all tree parts are simple. With l rim steps,
\[
                     2(i+k+\sum j_t)+l\le r.
\]
Fix one descendant leaf of x. The entire descendant leaf interval of the endpoint is in a circular arc about this leaf of radius at most
\[
              2^{a+i+1}+l+\sum_{j_t>0}2^{j_t+1}+2^{b+k+1}.
\]
Indeed any subtree of height s has at most \(2^{s+1}\) consecutive leaves, and every intervening tree segment joins leaves of one such subtree. Since \(\sum_{j_t>0}2^{j_t}\le 2^{\sum j_t}\) and \(l\le r\le2\cdot2^{r/2}\), the radius is at most \(8\cdot 2^{\max(a,b)+r/2}\). Distinct endpoints of height b have disjoint descendant intervals of size at least \(2^b\). Their number is at most \(17\cdot2^{\max(a,b)-b+r/2}\). For \(b\le a\) the exponent is \(f_a(R)-3b/2\), for \(b>a\) it is \(f_a(R)-a-b/2\). Summing both geometric series gives (1). Since \(f_a(R+L)-f_a(R)\ge L/2\), one may use \(L=18\).

For any induced region weight the original tree nodes by membership in X. Remove a centroid of this weighted tree. There are at most three branches, each containing at most half of X, each with a cyclic interval of leaves. Delete also the endpoints of the at most three rim edges passing between these branches. This removes at most seven selected vertices and leaves components of order at most \(u/2\). If \(u\ge28\), group components to get a union of order between \(u/4\) and \(u/2\), taking one such component if available and otherwise accumulating smaller ones. Its exterior in X is at most seven. For smaller orders increase C, for example to 56. This works for disconnected X as well.

Thus even an exponential rate can coexist with the minimum possible **order** of outside expansion throughout the induced hierarchy. Deleting arbitrary boundary sites and taking any further induced subgraph does not help. The lower exponent 1 from connectivity is sharp in this geometric class.

## 2. Avoiding any prescribed finite list of short lengths

Theorem A persists with girth exceeding any fixed g, changing constants with g. Here are details to make both the symmetry and the distance issue explicit.

There exists a finite simple connected cubic arc-transitive graph J of girth greater than g. Start with the tetrahedron and iterate the following cover, taking any connected component. Use copies of each vertex indexed by binary vectors with one coordinate per edge of the old graph. A lift across e changes precisely coordinate e. The projection of any cycle is nonbacktracking and uses each edge evenly often. It contains a simple cycle downstairs, so its length is at least twice the old girth. An automorphism of the base acts also by the corresponding permutation on coordinates. A translation then sends any chosen lift of the initial vertex to the required lift. For arcs in the same component this maps that component onto itself and maps the chosen arcs, proving arc transitivity. J has no bridge by edge transitivity and the existence of a cycle. A minimum-cardinality side of a two-edge cut, of size at most half, would have pairwise equal or disjoint translates. For two distinct overlapping translates their union is proper and cut submodularity gives a smaller side of cut size two at the intersection. The stabilizer of a side is transitive on it by vertex transitivity. Equal external degrees and total two give order at most two, impossible in a simple cubic graph. This proves 3-connectivity as above.

Delete a vertex of J. The resulting module has three distinct ports and a common internal distance d between any two, by transitivity of the vertex stabilizer on the three ports (and therefore on their unordered pairs). Put one copy at each node of \(H_h\), connecting the ports by the original edges according to any bijections. Replacing a vertex by such a module preserves cubic 3-connectivity. With one deletion in each of the two open sides both sides remain connected and at least one of the three links remains. With two deletions in one side every component there still reaches a surviving port by 3-connectivity before removing the replaced vertex. Apply this operation one vertex at a time.

A simple cycle contained in one module has length greater than g. A crossing cycle uses two ports in each visited module, since there are only three links. Its length is at least \(3(d+1)\) and \(d+2>g\). Taking \(g\ge4\) suffices. Cubic connectivity also means that no proper subgraph has minimum degree three. Even the one-defect condition is impossible in a nonempty proper subgraph, since a proper vertex set loses at least three edges and deleting a single edge on the whole vertex set loses two degrees.

Let \(b=|J|-1\), \(D=\operatorname{diam}(J-v)\), \(s=d+1\). Distances between vertices of two modules at base distance j differ from \(sj\) by at most \(2D+s\). For the lower bound each intermediate visit uses different ports, even for a projected walk with repetitions. For the upper bound lift a base geodesic. Thus the inflated ball lies between all modules through base radius \(\lfloor(R-2D-s)/s\rfloor\) and those through \(\lfloor(R+2D+s)/s\rfloor\), truncating the latter at base eccentricity. A completed inflated radius is at most s times that eccentricity plus \(2D+s\). Equation (1), with a bounded adjustment of the two radii and the singleton lower bound at small R, gives
\[
                     |B_R|\asymp_{J} 2^{f_a(R/s)} .
\]
The uniform block gain follows for a sufficiently large fixed additive block. Weighting the base nodes by counts in the modules and deleting the at most seven corresponding whole modules gives \(\alpha(X)=O_J(1/u)\) for every induced X.

This avoids any *fixed* list of dyadics by first fixing g. For any finite J one can require a dyadic in the inflated graph at larger orders by taking J from the construction with a power-of-two cycle disjoint from the deleted vertex. In fact a 4-cycle of the tetrahedron lifts to an 8-cycle after one step and doubles at every step. Each new lifted cycle is simple, because a simple cycle has nonzero parity vector. It occurs in the chosen connected component by lifting from any preimage of a vertex on the cycle. After the first step the component has more sites than the cycle (the changes around three independent triangles give at least eight copies per base vertex). Choose the removed vertex off this cycle. Arc transitivity is unchanged.

## 3. Why these graphs cannot settle the bridge for a genuine minimum

For \(h\ge3\) take two leaves whose least common ancestor is three levels above them and whose rim distance is two. Use the last leaf on one side of a child boundary and the second leaf on the other. Six tree edges and two rim edges give an 8-cycle. The fixed-girth inflation has the explicit longer dyadic just described. The graphs have no genuine two-separations, so at large order they also fail the conditional embedded-loss test S/effective_embedded_loss.md with three padded marks. A path opened along the rim alone visits a fixed positive fraction of all vertices, even after fixed inflation. This fails W with vanishing relative marks and a single long path. Neither global order minimality against auxiliary graphs nor full dyadic avoidance is being modeled.

## 4. Even two-sided polynomial growth and a local power path saving can coexist with failure

**Theorem B.** For arbitrarily large fixed real dimensions D there are finite simple cubic 3-connected graphs, of unbounded orders n, with
\[
 c(R+1)^D\le |B_R(x)|\le C(R+1)^D
 \quad\text{at every center and completed radius},\qquad
 \alpha(X)\le C/u
\]
for all induced X of order \(u\ge2\). Moreover, for every subgraph W of order w with z low sites, any m disjoint simple paths in W cover at most
\[
                C w^{1-\lambda}(m+z)^\lambda
\]
vertices for some fixed \(\lambda>0\). The constants depend only on the chosen dimension in this construction. Thus even uniform doubling and a power saving on paths, of some positive exponent, do not suffice in the unrestricted geometric category.

**A module with three ports.** Take \(H_h\) with fixed \(h\ge6\). In each of its three principal subtrees choose one leaf other than the first or last one, in the same relative position. Substitute a Petersen graph minus one vertex at each of these three leaves by the operation of §2. Delete the root, leaving the three original children as ports of a module A. Its order is \(B=3\cdot2^h+21\). Every pair of ports has distance \(s-1=2h-1\). Indeed the path in the two relevant subtrees straight down, over their common rim boundary and straight up survives. Any path in the original root-deleted graph must get down to the rim and back, using a rim edge. Replacement cannot shorten distances between remaining sites.

No port-to-port simple path spans A. Such a path would have to cross each inserted Petersen part on two of its three edges, in one visit. A spanning passage there would give a Hamilton cycle on restoring its deleted vertex. For completeness the Petersen graph is the outer pentagon and inner pentagram with five spokes between corresponding indices modulo five. A spanning cycle would use two or four spokes. Two require that the corresponding pair be adjacent in both pentagons, impossible. With four, suppose index 0 has no spoke used. The outer edges must be \(40,01,23\) and the inner edges \(30,02,41\), giving two separate 5-cycles.

**Iteration.** Start with \(K_4\). In one generation replace every vertex by A with arbitrary port bijections. By successive 3-connected replacements every result is cubic and 3-connected. A k-level module contains \(B^k\) vertices and is exactly one cell of the partition obtained by looking back k generations. Different such cells are disjoint and the contracted graph is the earlier cubic graph. Set \(s=2h\), \(D=\log_s B\), so D grows without bound with h. Transit through a k-level cell between any two designated exterior links costs exactly \(s^k-1\) internally. At level zero use one vertex, with three exterior links and zero price. At the next step a simple passage cannot revisit a child. Counting its entrance and exit, including the external half-edges for the two terminal children, a second visit would require four of the child's three links. Every route visits at least s children, and equality is attained. Thus the recursion for minimum price plus one multiplies by s. Full disjoint lifts of the minimum route are used for the upper bound.

The internal diameter \(D_k\) satisfies \(D_0=0\) and
\[
                    D_{k+1}\le 2D_k+B s^k .
\]
Join the two endpoint children by a simple route in A, using shortest transits in between. In particular \(D_k\le C_0s^k\) with \(C_0=B/(s-2)\). The whole graph after j generations has diameter at most \(2D_j+1\), using the top tetrahedron.

For \(s^k>R\), no path of length R from a k-cell can pass completely through an intermediate k-cell and leave it. Hence its ball lies in at most four such cells. Taking the smallest such k gives the upper bound, using the whole order \(4B^j\) if \(k>j\). For the lower bound take the largest \(k\le j\) with \(C_0s^k\le R\); if none exists use the center alone. The cell is in the ball. If \(k=j\), use the whole diameter bound and completion to compare \(B^j\) with \((R+1)^D\). Otherwise \(B^k>(R/(C_0s))^D\). All constants are independent of j.

**All induced regions.** Descend through the module partition while a child contains more than half the selected vertices. Stop at a node all of whose children have at most half the mass. The node itself holds more than half, so the outside has less than half. Delete the at most \(3B\) selected internal endpoints of all links leaving its children, including links to the outside. At the top use the four children. No remaining component contains more than half the mass. As in §1 this gives \(\alpha(X)\le O_B(1/u)\). No inherited degree or distance bound was used.

**All local path families.** Let \(m>0,\ r=m+z\). Every nonempty partially present k-cell in W contains a low site, since it is internally connected and the ambient graph is cubic. A full cell with an omitted edge incident to one of its sites can also be charged to a low site. Thus at any k at most \(3r\) touched cells contain a low site or a path end. There are at most \(w/B^k\) fully present k-cells. In a cell without any path end there is at most one visit by the family, because two visits need four links. Its projection through the children is a port-to-port path in A as above. It consequently misses at least one of its B children.

Take \(k=\min(j,\max(0,\lfloor\log_B(w/r)\rfloor))\). At this scale \(O_B(r)\) cells are touched. At each subsequent refinement the number X of touched cells increases to at most \((B-1)X+3r\). After k refinements the path mass is at most \(O_B(r(B-1)^k)\). This proves the claim with \(\lambda=1-\log_B(B-1)>0\), using the trivial estimate if \(r>w\). The proof works even when W is disconnected. No deletion in the new scale is charged by edge multiplicity.

The countermodel has genuine three-edge interfaces at every positive scale and trivial series classes. A nested string of three-cuts can have unbounded depth with full branching and regular polynomial ball volumes, without giving the required induced expansion. These graphs have 8-cycles, for example inside the Petersen insertions (choose a cycle avoiding the deleted vertex), and fail the embedded-loss restriction. They also have bounded treewidth for fixed B. A decomposition uses the link endpoints between children and the parent boundary at each node of the substitution tree, and one-site leaves. A vertex exposed to the outside of a cell remains exposed in every smaller child containing it, giving connected occurrences. This obstruction identifies exactly why a proof using only the displayed volume, path and connectivity conclusions needs a further input.

## 5. Other distinctions

* For the square torus \((C_m)^2\) with Cartesian edges, the balls have order comparable to \((R+1)^2\) at all completed radii. Two cyclic strips give the upper rate \(O(1/m)\) and §4 of [BridgeTheorems](BridgeTheorems.md) gives the lower rate. For **any induced subset** of order u, delete the least populated column and row, costing at most \(2u/m\le2\sqrt u\), to open a square grid. A grid region has a separator of size \(O(\sqrt u)\). One elementary construction takes a median column and searches left and right at most \(\lceil\sqrt u\rceil\) steps for light columns of size at most \(\sqrt u\), using a virtual empty column past the edge if necessary. Delete them and the median row of the intervening strip, of width at most \(2\lceil\sqrt u\rceil+1\). Each outer part and each half strip has at most \(u/2\) sites. This proves \(\alpha(X)=O(u^{-1/2})\) even after arbitrary deletions. Rectangular grids obey the same upper bound. In dimension \(D\ge3\) equal-side tori have \(\alpha=\Theta(u^{-1/D})\) by the same transitivity and a coordinate cut. They meet the lower test, while Theorem B does not. The standard grids and tori all contain squares.
* A pair of large high-expansion graphs connected by a few links has poor global expansion and retains the induced expansion of each side. Cubicity and 3-connectivity can instead be preserved by joining the three port pairs after deleting a vertex on each side of two 3-connected cubic graphs. The cut costs three, and each side loses only three degrees. At a tree of such modules an expanding module of growing order with this damage still suffices for E. Fixed modules need not suffice. In Theorem B all the module sizes grow through a nested hierarchy and none gives such a witness.
* Even a large completed ball can have just one vertex in the next sphere. Join two complete graphs on m vertices by one edge and root at its first endpoint. The radius-one ball has m vertices and the next sphere has one. For an example also having radii tending to infinity, join two copies of §1 at distinguished roots by a path of **one edge**, with the root of the ball at a leaf of the first copy. That leaf has eccentricity at least h to the first root, but the rest of the first copy need not yet be exhausted. Instead take the ball at the root of the first copy and join at a leaf. At radius h all of the first copy has been seen, the next sphere is one site, and the ball is half the graph. For radii beyond the local eccentricity the two-copy family still has an all-center exponential lower bound with a smaller exponent, since the diameter is at most \(4h+1\). Thus cumulative growth neither lower-bounds a particular next sphere nor enforces large expansion even of every ball. A uniform block gain controls the **sum** of the next L spheres and retains the failure for arbitrary cuts in §1.
* In a star, edges to many leaves have a one-vertex cover. A wheel has cubic rim vertices and a single high center. On deleting that one vertex every rim vertex is below degree three, while ambient distance two turns into intrinsic distances up to half the rim length. The same loss at many neighbors occurs at a hub of three or more incident edges even without a bound on incidence multiplicity. A cut should be measured by a physical cover, a matching, or the actual low count in the restored closure. Iterative deletion of low sites can erase the entire remainder of a connected cubic graph after one initial vertex deletion. These examples have a small diameter or forbidden short cycles.
