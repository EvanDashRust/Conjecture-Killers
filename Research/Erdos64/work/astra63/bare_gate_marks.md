# The bare side must repeatedly meet its own occupied site

30 December 2026 UTC. Further reduction of [the isolated case](isolated_occupied_tails.md), under exactly its hypotheses. Fix one surviving side and write \(v,y,E,S\) as there. Write X for the **bare** graph on \(E\cup\{v\}\) with all E edges and all edges from v into E. Mark a vertex of E if it has an incidence to y, regardless of the price of that whole slot. Let k be the number of marks. The old last step guarantees \(k\ge1\). We may discard another \(o(M)\) sides so there is no power opening of price two or four between labels. A closed four-step simple opening is already forbidden.

**Claim.** Every nonbridge block of X contains its own distinct mark, of degree two in the block, with **no other attachment there except its one edge to y**. The number of bridges of X is at most \(6k-1\). In particular
\[
       |E|\ \le\ 6k-1+\sum_{B\text{ nonbridge block of }X}(|B|-1).
\]
Thus boundedly many incidences at the one occupied site force a diverging nonbridge block on every growing family of these sides of diverging order. A tree or bounded-block escape of diverging order forces a diverging collection of real incidences **to that very y** on each side.

## Proof

Root the blocks at v. In a nonbridge block B let a denote the entrance from v, allowing \(a=v\). Since B is an actual physical bare subgraph strictly below the one-defect comparison N, it has at least two bivalents. By [arbitrary movable entrance](arbitrary_movable.md), there is a bivalent \(w\ne a\) in B with two simple a,w paths differing by one or two. Prepend a fixed v,a approach. A direct S exit at w would now give the prohibited change from the gate to that s. The same holds for any child branch at w. Indeed that branch has an S neighbor, as otherwise deleting w and y separates its interior from the remaining rim in the completed logical graph. Follow the branch to such a neighbor with no further block visit. The switch lifts in both cases.

Consequently there is no child at w and no S exit there. Its full logical degree requires a y incidence. There can only be one by logical simplicity. This proves the first assertion and gives different vertices w for different blocks since each w belongs to just one block.

Contract every connected component of the nonbridge edges of X, retaining the other vertices, to get a tree. Each nonsingleton node contains a mark. A nonroot leaf which is a singleton must also be marked, since it has just one neighbor in X and two different S neighbors give a two-step opening. Every unmarked nonroot node of tree degree two is a single site with at least one S neighbor. There cannot be three consecutive such nodes, since the outside incidences on the first and last would give a four-step opening or a square.

For a nontrivial tree there are at most k nonroot leaves, hence at most \(k-1\) vertices of degree at least three by the tree degree sum, allowing a root leaf. Retain the marked nodes, the root and all vertices of degree at least three, at most \(2k\) nodes. Suppressing the others removes at most two per edge of the resulting tree. Thus there are at most \(2k+2(2k-1)\le6k\) nodes, also true for a trivial tree. Counting the original vertices by adding \(|B|-1\) per nonbridge block proves the bound.

The order-divergence premise is important. A large old score alone may be supplied by the last slot or by the stem before the gate. The argument does not bound the size of a single nonbridge block, nor replace the actual y slots by artificial equal prices.

## Finite controls and a question

**Update.** [Two movable sites](two_movable_sites.md) now gives a written proof under the strict order hypothesis and requires **two** exclusive y contacts in each nonbridge block of the isolated side. The numerical controls below are independent of the proof.

[NetworkX controls](check_bare_gate_marks.py) and [receipt](check_bare_gate_marks.txt) check the bridge bound on 47,583 rooted patterns on the 435 unlabelled trees of orders two to eleven. For the worst mark count the test marks the required leaves and tries arbitrary subsets of nonroot degree-two sites. Marking the root or branch sites too can only help the count.

An exploratory test also asked whether in a square-free 2-connected graph with at least two bivalents different from the prescribed entrance one always has **two** different movable bivalents. There were no failures in 62 rooted cases in the graph atlas through order seven. This is not used in the proof. In the peripheral-cycle argument, translation at the prescribed distance still propagates from a movable candidate across a translation orbit with one exceptional position removed. The difficulty is an orbit where the exceptional position is the only bivalent, and the separate issue of parallel strands. No general two-choice assertion follows here.

The second test varies each edge length independently over 1, 2, 3 on the tetrahedron, wheels of orders five and six, triangular prism and complete bipartite graph with three sites on each side. Filter out every subdivision with a dyadic cycle by enumerating the underlying simple circuits, and require at least two bivalents different from the entrance. For each remaining entrance enumerate simple paths until two movable sites are found or the list is exhausted. All 75,210 rooted tests on 4,591 labelled assignments passed. These samples leave arbitrary cores, lengths, multiple strands and 2-separations unresolved.
