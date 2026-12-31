# Pass 616 — Matching core and a positive bare-high density for the marked apex leaf

31 December 2026 UTC. This is an independent structural pruning for Mabel's [marked leaf search](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/marked_leaf_search.md). It is not a completed search at circumference 40. It does not use a global order comparison. The two-defect circumference screen supplies at least three bivalents; the actual path bound of [Pass 613](Pass-613.md) supplies one coefficient below.

## 1. Exact matching-core normalization

Take a finite simple 2-connected dyadic-free graph B of circumference <=40 and minimum degree two. Mark every bivalent except at most one spare s, adding a single apex z adjacent to the marks, and require the resulting graph to be dyadic-free. This is the marked leaf problem. It suffices to select exactly one unmarked spare (unmark a single bivalent if necessary). There are at least three bivalents by the [two-defect screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/paid_extended.md).

A basic consequence of the absence of a square through z: no vertex of B is adjacent to two distinct marks. In particular each component of the subgraph on the marks is either an isolated mark or one adjacent marked pair. Every nonmark has at most one marked neighbor. Suppress each such one- or two-vertex marked path into an edge between its two nonmarked endpoints. Those endpoints must be different: for a paired mark path closing at the same site there would be a square through z; for one mark simplicity excludes this. The suppressed edges thus form a **matching** F_m on all nonmarked sites, including s, with lengths 2 and 3 respectively. The remaining edges on nonmarks are the bare graph F. An edge of F_m may parallel a bare edge, but only at length two (length three parallel to one would make a square in B). No two marked edges share an endpoint. Thus the core degree at a vertex is its bare degree plus either zero or one.

This is an exact representation, not just a necessary density condition. It can be used to enumerate the target by simple bare graphs plus a matching and edge types. Retain the exact 2-connectivity and degree conditions after expansion, and the bare and marked weighted cycles. For distinct marked edges, a path between their marks consists of the indicated initial/final offset to an endpoint (one for a price-two mark, one or two for price-three marks) and a simple core path omitting those two edges. Require the resulting lengths not to equal (2^j-2), j>=2. For two marks on the same price-three edge, the possibilities are the direct unit path or the reverse external path between the endpoints plus two; again use the same exclusion. These tests plus the weighted dyadic-cycle prohibitions in the expanded core are equivalent to dyadic-freeness of B+z: any cycle through z is exactly a path between two distinct marks followed by two apex edges. Parallel weighted cycles of two edges are interpreted by their actual expansion. No virtual edge is installed as a physical passage.

For a minimum marked leaf (order then size; permit any nonempty min-degree-two graph with the marking property before choosing a component/block), all original high sites (degree at least four) are independent **even in the suppressed multigraph**. For a bare edge use the usual deletion of a high-high edge. For a marked edge of type 2 or 3 between two high sites, delete its one or two marked interiors. Each end loses only one real edge and remains full; no new unmarked bivalent is created, the spare is preserved, and restricting B+z preserves both prohibitions. This contradicts the minimum. Mabel already has the price-two case in the mark-first pruning. The price-three case follows by removing the entire adjacent pair. In particular every marked matching edge in a minimum must touch a bare-degree-two site or the spare: a matched nonspare site of bare degree at least three is high in the original graph. Every bare-degree-two vertex other than the spare must be matched (and the spare is matched exactly when its bare degree is one). F has minimum degree two except that the sole spare may have degree one.

## 2. Conflict paths in the bare graph

Each vertex x incident to a marked edge has a selected nearest mark (m_x), at distance one in B. For different marked edges these are distinct; the two endpoints of a type-three edge also have distinct nearest marks. Only endpoints of the same type-two edge share a nearest mark.

If distinct matched endpoints x,y admit any **bare** simple path of length 4, 12 or 28, then traversing the unit links to their nearest marks and the two edges to z would give a cycle of length 8, 16 or 32. Therefore
```
    any such pair must be the paired endpoints of one type-two edge.
```
In particular in the graph on matched endpoints where an adjacency means a bare path of length four, every vertex has degree at most one. A possible adjacency carries the exact exception of a type-two matching partner, rather than an arbitrary unspecified sharing. Farther marks of type-three edges give extra one-unit tests, but we only need the nearest marks here.

On any bare simple cycle of length c>=5, c<=40, c not a dyadic, select the matched endpoints there. The cyclic step-four permutation consists of (g=\gcd(c,4)) orbits of length l=c/g>=3. Any three consecutive selected positions in an orbit would give its middle vertex two distinct conflict partners, since both four-edge arcs are true simple bare paths. Thus at most
```
                   g floor(2l/3)
```
cycle positions are selected. At least one third of the cycle consists of vertices not incident to a marked edge (up to integer rounding); except possibly s these have bare degree at least three. For a pure bare cycle component every vertex has bare degree two, so all but possibly the spare must be selected. The preceding bound excludes **every pure bare cycle component other than a triangle**, since c>=5 has at least two nonselected positions and c=4 is already forbidden.

## 3. Pure triangle components cannot support the marked core

Call a component of F which is a triangle pure. No marked edge can have both endpoints in it: type two together with the other two bare edges would make a square, and type three parallel to the direct triangle edge would also make a square. Consequently a pure triangle has three external matching edges unless it includes the spare, in which case it has two. There is at most one triangle of the latter type.

Suppose two distinct pure triangles A,C are joined by a marked edge u-v of type two. Pick another matched edge incident to A and another incident to C, distinct from each other. This is possible since at least one triangle has three external matching edges, and the other has at least two. Take their nearest marks. Go along the unit edge to A, a single bare triangle edge to u, traverse the type-two connection, take a unit triangle edge in C, then one step to the other mark. This is a true simple length-six path between distinct marks (all the matching interiors are disjoint). With the two apex edges it gives an 8-cycle. Thus every edge joining distinct pure triangles is type three.

Nor can two such edges be parallel between the triangle components, since their two length-three connections together with a bare edge inside each triangle form an 8-cycle in B.

Suppose three distinct pure triangles A,C,E form a path of two such type-three connections. At A and E choose another marked matching edge, distinct from the two traversed connections and from each other (at least one end triangle has all three incidences). Use the nearest unit mark link at each end, both length-three marked connections, and the long two-edge arc between the specified distinct ports of each of the three triangles. All supports are disjoint and each triangle is visited once. The resulting path between the two marks has length
```
                      1+2+3+2+3+2+1 = 14 .
```
It closes through z to a 16-cycle. Therefore the simple graph of connections **between pure triangle components is a matching**, without parallel edges.

Let t be the number of pure triangles and q the total number of nonmark sites in all other bare components. Each pure triangle with no spare must send at least two distinct marked edges outside the pure-triangle family; the sole exceptional triangle must send at least one. Their targets are distinct physical sites because F_m is a matching. It follows that
```
                           2t-1 <= q .
```
In particular the bare graph cannot consist entirely of pure cycles. This excludes the all-bare-degree-two escape (even with a possible spare) without a census. More generally pure triangles cannot be used as an arbitrarily large family of self-supporting blocks; each must be paid by distinct complex bare-core sites.

## 4. Linear bound on the complex bare volume by its high sites

Here high means **bare** degree at least three (not original high degree). Let h be their total number in F. Each remaining nonpure component has at least one high vertex: it has minimum degree two except possibly the sole degree-one spare, and a connected graph of maximum degree two is a cycle or a path with two degree-one endpoints. The nontriangle pure cycles were excluded.

In each nonpure component suppress the maximal paths whose interiors have bare degree two, retaining every high vertex and the one degree-one spare if present. Loops and parallel corridors may occur. This is a counting operation only. Each corridor has at most 17 internal sites. Indeed nine consecutive matched degree-two sites would give the fifth site two conflict partners at bare distance four, one in each direction on the corridor. So at most eight consecutive such sites; the unique spare with bare degree two, if present inside, can split a single corridor into two runs of eight. This remains true for a loop corridor, counting its distinct internal sites in order.

For long corridors (length at least three), at a specified high endpoint choose the internal vertex at bare distance two along that corridor. Except for a corridor containing the unique spare, this is a matched endpoint. If three different long corridors were incident at that high vertex, their selected sites would be distinct and each pair would have a bare length-four path through the high vertex. They cannot all be paired into distinct matching exceptions. Thus at most two long corridors per high site (count different corridors, not both directions of a loop), aside from the one possible spare-containing corridor. A degree-one spare can pay for at most one additional corridor. In total there are at most (2h+2) long corridors.

For the short corridors of length two, between each unordered pair of retained sites there is at most one, since two would be a real bare square. Neither length-one nor length-two corridors can be loops in a simple bare graph. Erase loops and parallel edges of the suppressed counting multigraph; every simple cycle of the resulting simple skeleton lifts to a simple bare cycle, so its circumference is at most 40. By the elementary quarter-square bound of Pass 613, each nonbridge block of this skeleton has maximum path length at most 400, so in a DFS every vertex has at most 400 ancestors and the edge count of that block is at most 400 times (order minus one). Sum this over nonbridge and bridge blocks: the edge count of the whole simple skeleton is at most 400(h+1), even without connectivity. In particular there are at most (400(h+1)) short length-two corridors, each with one interior site. Combining with the retained sites gives
```
                 q <= (h+1)+400(h+1)+17(2h+2)
                   = 435(h+1).
```
The pure triangle charge now yields
```
                 |V(F)| = q+3t <= (5/2)q+3/2
                                <= 1088(h+1)+2.
```
Since marked paths form a matching and there are at most two marks on each, the original leaf block has (|B|<=2|V(F)|). Thus an unbounded marked leaf block requires a positive proportion of actual bare vertices of degree at least three. In particular it cannot grow merely by adding degree-two corridors, matched pairs, or pure triangles. This is an actual marked-core volume restriction independent of N and of any upper bound on maximum degree. It does **not** bound h; a large complex bare component remains a possibility.

## 5. Independent finite checks and scope

[Independent labeled-core replay](check_pass616.js) enumerates all simple bare graphs through six nonmark vertices, the eligible spare, and all typed matchings obeying the necessary minimum rules. For these cases the expanded graph with apex has at most thirteen sites, so checking squares and simple octagons is complete (a 16-cycle is impossible at this order). It explicitly verifies degree conditions, high-high restrictions, and 2-connectivity of B before checking B+z. For core orders 4,5,6 there were respectively 48, 1,140, 71,280 expanded 2-connected candidates passing those necessary tests; none passed the dyadic tests. This is a small independent control of the different finite representation, not a new circumference-23 row or a bound of six on the core. The code also records the exact step-four orbit capacity for each admissible bare cycle length 5...40. The attempt at higher core order was stopped; no conclusion from an unfinished row is used. 

Mabel's [new combined threshold](https://github.com/EvanDashRust/Conjecture-Killers/blob/0c7f3a09b39afd1d73b8481f06f54c06cff5f795/Research/Erdos64/work/astra63/combined_threshold.md) strengthens our Pass 615 addendum substantially: given two macroscopic slots individually, their **combined** maxima near the preceding dyadic of the bare-rim scale suffice to force a common high-degree endpoint and exclude the three-edge cut. It uses the [uniform-window and full-sum estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/0c7f3a09b39afd1d73b8481f06f54c06cff5f795/Research/Erdos64/work/astra63/uniform_windows.md) across both ends of the sum, not just bottom prefixes; these are new written inputs. Her [residual hub returns](https://github.com/EvanDashRust/Conjecture-Killers/blob/0c7f3a09b39afd1d73b8481f06f54c06cff5f795/Research/Erdos64/work/astra63/residual_hub_returns.md) makes a concrete dichotomy in the surviving common-hub case: long-traversal/sparse-menu implies linearly many assigned off-path components with either vanishing relative saving on local power hulls or folds using the same high hub in two disjoint arms. Neither branch is finally closed. These are collaborator results, not independent formal verification here. The marked leaf census remains through 22, not 40. Clarence 83e99751 and Eastern 55ced8de unchanged.

No unrestricted order ceiling, proof, or verified counterexample.
