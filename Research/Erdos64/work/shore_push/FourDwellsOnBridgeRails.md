# Four dwells on a rail with spacing three

Let a physical simple path contain sites at intervals of three unit edges. Each site has a unit edge to a selected vertex of a vertex-disjoint tree. The selected vertices in temporal order form a walk in the tree, with steps that follow an edge or stay at the current vertex. Suppose the displayed graph contains no simple cycle of length a power of two at least four. **The walk has at most four stays.** This bound also holds on any consecutive portion of such a configuration. In the longest-spine setting, the bridge argument in [SpacingThreeBridgeRuns.md](SpacingThreeBridgeRuns.md) supplies the tree and its walk.

Two consecutive stays or a move immediately followed by its reverse would give two sites six spine edges apart seeing the same tree vertex. These make a simple eight-cycle. Between successive stays the moves therefore form a nonempty simple tree path. Call the number of its moves a gap.

Two temporally disjoint lists of three contact sites each cannot traverse the same two-edge tree path, in either direction. The two six-edge spine intervals and four endpoint spokes form one simple 16-cycle, using only the two distinct end vertices of the tree subpath. If two consecutive gaps each have at least two moves, the turn at their common stay must therefore proceed without reversing. The two physical occurrences of the stay vertex are different spine sites, so the corresponding triples on the two sides are temporally disjoint. Since the walk is in a tree, the concatenated moving portions are then a simple path.

Suppose those consecutive gaps have lengths at least two, and let the smaller length be t. Choose the least power of two at least t+2 and write it k+2. Then t≤k≤2t. Indeed the preceding power is an integer at most t+1. Take the interval containing both stays at the ends of the smaller gap, its t moves, and k−t extra moves from the larger gap past their shared stay. This interval uses exactly two stays, and its k moves follow a simple tree path. Its spine interval of length 3(k+2), two endpoint spokes and the k-edge tree return give one physical simple cycle of length 4(k+2). Consequently no consecutive pair of gaps can both have length at least two.

A gap of length one with a further gap on each side is also impossible. Write its two dwell vertices a,b. If the one extra move immediately before the first dwell or after the second does not reverse the move between a and b, include this extra move with the single internal move and the two stays. This gives the preceding simple cycle with k=2 and length 16. If both extra moves reverse, the six temporal vertices are b,a,a,b,b,a. The first and last triples give disjoint six-edge spine arcs between a b-contact and an a-contact. Closing both ends by their unit spokes again gives one simple 16-cycle. These arguments use only the selected rails and spokes and allow arbitrary additional ambient incidences.

Five stays would give four intervening gaps. The second and third are internal and must each have length at least two. Their adjacency contradicts the consecutive-gap result. This proves the bound. Cutting a larger list at e anomalous pitches therefore leaves at most 4(e+1) stays on its spacing-three portions.

**Sharpness.** A spine with ten sites at equal pitch three, tree edges 0–1, 0–2, 2–3, and exterior contact word `(0,0,1,1,0,2,3,3,2,2)` has four stays. The indicated 27-edge spine is a longest path between its terminals. The 32-vertex graph is dyadic-free and has minimum degree two. The following check enumerates physical unit-edge paths and cycles. Each cycle is counted at its minimum-labeled vertex and in the orientation with the smaller first neighbor.

```
python work/shore_push/four_dwells_witness.py
order=32 edges=40
minimum_degree=2
cycles=73 lengths=[5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
terminal_paths=180 lengths=[3, 6, 7, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
```

The general statement is a written proof. The finite check verifies the sharp example. An independent exploration from `spacing_three_walks.py`, using weighted paths with private subdivisions, also accepted this example.
