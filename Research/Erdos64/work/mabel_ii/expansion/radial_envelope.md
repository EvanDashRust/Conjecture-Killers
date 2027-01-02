# Simultaneous 2-connected enlargements of prescribed connected sets

2 January 2027 UTC. The [metric repair](radial_repair.md) also controls the union of actual 2-connected subgraphs around many chosen supports. At a small total degree there is a stronger direct projection. The general case charges only the order of the seeds, with no bound on attached degrees.

## 1. Statement

Use a 2-connected simple dyadic-free graph K with \(v\le2N\), actual low count z, and the [guarded exponents](radial_contact_layers.md#1-the-two-extension-bounds) \(\beta,\beta_0\) satisfying \(1/2<\beta<\beta_0=1-1/q\). For any list of nonempty disjoint connected sets \(A_i\) of total order s, there are induced 2-connected subgraphs \(B_i\supseteq A_i\) of K with
\[
                   \boxed{\displaystyle
                     \left|\bigcup_i B_i\right|
                       \ll z+v^{1-\beta}s^\beta .}              \tag{1}
\]
The left side counts distinct vertices. Overlap is allowed between all the enlargements, including at original vertices of other seeds. A single seed may be used. Intersecting connected seeds may first be united whenever they meet. Thus (1) also holds with just the size of their union. There is no expansion or previous cycle-cover assumption.

There is also a simultaneous augmentation statement. At each disjoint \(A_i\) take any one of the [residual problems](radial_linkage.md#2-one-augmentation-from-an-actual-packing) with starting lists, target lists and old paths all inside \(A_i\). If every requested single augmentation is feasible in K, the separate augmented path families can be chosen with the **same union bound** (1). The paths are disjoint within each individual linkage. They need not be disjoint between different requests.

## 2. One sparse list of ear requests

For each seed of order at least three take a spanning tree of its actual induced graph. At a vertex a of tree degree d at least two, the tree minus a has d connected parts. Form a graph on those parts, linking two if some actual simple path in \(K-a\) between them has no internal visit to \(A_i\). This graph is connected by 2-connectivity and splitting paths at successive visits to \(A_i\). Use one path for each edge of a spanning tree of these d parts. The result gives \(d-1\) requests, each specifying an actual path between two different \(A_i\) sites avoiding \(A_i\) internally. A direct edge needs no outside support. The sum of these counts is at most \(|A_i|\). For a two-site seed request one outside ear between its sites, available by 2-connectivity. For a singleton include a second neighboring site in its seed beforehand. Such enlargements can merge at intersections, costing a factor at most two in the total order and preserving connectedness.

We can replace any requested ear by **any** other simple path with the same ends, interior off the respective seed, using the original first and last incidences in the nontrivial case. Each seed together with its answered ears is 2-connected. Deleting a seed vertex leaves the rest of its original tree connected via the chosen links across the deleted site. An ear incident with the deleted site retains a connection at its other end. After deleting a site outside the seed every remaining part of every used ear still reaches the intact seed. Taking induced closures keeps these properties.

The augmentation statement has the same form. Record the ordinary portions outside \(A_i\) of one simple residual augmenting path per test, as in [the one-pair proof](radial_linkage.md). There are \(O(s)\) altogether. When an excursion begins and ends at the same seed site its two incidences may still be prescribed. We require just a route between their outer feet avoiding the seed. The residual erasure proof applies after the replacements. We can process all these requests together with the ear requests if the seeds already have order at least two, or make the two selections separately otherwise.

## 3. Replacing all the requested excursions in a common support

Write \(Y=\bigcup A_i\). This proof uses a slight variant of [the pruned graph for ordinary repairs](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites). Contract each **entire** \(A_i\) to a different node and each component of \(K-Y\) likewise, remembering actual edges. Keep all seed nodes, and also each component node containing an outer foot of one of the requests. These are \(O(s)\) retained nodes because there are \(O(s)\) requests. For each omitted component node add edges between its neighboring seed nodes in pairs, with witnesses, before omitting it. Keep one representative per adjacency, discarding loops. This auxiliary graph preserves all connections of retained nodes after any **one seed node** is removed. Indeed its omitted parts are independent component nodes. Paths through them can be replaced by the new edges, and conversely each step lifts to a walk through connected pieces off the omitted seed.

Take a connected spanning subgraph of this graph with \(O(s)\) edges preserving connectivity after deletion of any one node, using [the blockwise selection](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites). Include the real edges or contact incidences representing every chosen edge. For a step through an omitted component include both contact edges. Keep also **all individual requested first and last incidences**, the original direct requests and one spanning tree per original \(A_i\). This costs \(O(s)\) edges so far. If an outer foot lies in another seed its exact site is already present. In each component of \(K-Y\) with chosen contacts, take one minimum tree spanning their actual feet. The trees can have arbitrarily many vertices, but have \(O(s)\) segments in total.

For a request from a particular \(A_i\) with nonempty outside part, its outer feet are connected after deletion of the entire \(A_i\) in this union. Indeed their nodes remain connected by the original excursion off \(A_i\), so the sparse selection retains the connection there. Other seeds can be traversed in their spanning trees, and the required feet of every other component are present and connected. Simplify to one actual path off \(A_i\). Reattach the two specified edges. This produces a genuine ear for distinct ends, and a permissible outside excursion in the augmentation setting.

Every tree edge off Y used in such an answer is **cyclic in the union**. For different ends close the ear by the original seed's spanning tree, and for equal ends the nontrivial outside excursion already closes. A repeated single incident edge in opposite directions would use no off-Y tree edge. By [the cyclic Steiner length calculation](radial_repair.md#3-the-parts-of-the-trees-that-actually-cost-length), all the cyclic off-Y tree edges together number
\[
                               O(z+v^{1-\beta}s^\beta) .
\]
Here the deletion set for the isolated signed tests is exactly Y. The proof of that calculation only uses that the other edges number \(O(s)\) and lie within Y or are chosen contact edges. It allows tree edges which were necessary for auxiliary connectivity but are bridges in the union. Such edges are uncharged and unused in the answers. This proves (1) and the simultaneous augmentation assertion.

## 4. Full stars at the total degree scale

There is a different option when the total number t of **distinct edges incident with the seed sites** is controlled. In this case choose the \(B_i\) so that they include all incident edges at every site of \(A_i\), with
\[
                         \left|\bigcup_i B_i\right|
                      \ll z+v^{1/q}\{t\ln(2+v/t)\}^{\beta_0}.  \tag{2}
\]
Use just the [connected quotient representative](expander_quotient_support.md#1-the-support-bound), for all t edge bits. At an original seed site a and any pair of different incident edges, a simple K cycle contains both by 2-connectivity. Its binary preimage in the representative has **exactly these two incidences** at a. Thus a constituent simple cycle contains both edges. They lie in one nonbridge block. For different adjacent sites their blocks agree by the common edge, so every connected seed together with all its incident edges occurs in a single such block. Take those blocks and induce on their vertices. Every chosen site is incident to a cyclic representative edge, giving (2). For \(t>v\) the whole K suffices. No control of edge lengths on an artificially split vertex was used.

## 5. Simultaneous short-cycle consequence

For example, choose arbitrarily many pairs of vertices or edges and for each one connected original set of sites containing the two objects. The order of the union of all the original sets can be used as s in (1). All the prescribed pairs have witnessing simple cycles in one support of that order bound, since each pair lies in a corresponding 2-connected block. There is no assertion of disjointness among the cycles or of one cycle containing all these objects. A power saving in a small seed order has been proved without limiting how many times a vertex can occur in the family of requests.

[Finite controls](radial_contact_check.py) and [receipt](radial_contact_check.txt) verify 673 prescribed contacts, 4,272 auxiliary deletion connections, 150 cyclic metric repairs, 3,872 lifted ears in 1,114 enlarged seeds and 320 actual two-edge augmentations. Run `python -B radial_contact_check.py` with NetworkX. The synthetic tests check the graph operations independently of the signed and order hypotheses.
