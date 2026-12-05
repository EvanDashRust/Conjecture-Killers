# A sharp six-socket lifting criterion

Let a simple cubic graph have a 2-factor. Contract its cycles to form a multigraph and discard loops. Let `H` be a connected spanning subgraph of the resulting multigraph with positive even degrees. A fixed-link lift uses exactly the matching edges of `H` and paths contained in the physical factor cycles. Ignored matching chords are unavailable for such a lift. Every socket is a different physical vertex of its rim, also when two links are parallel after contraction. Lengths below are unrestricted. Obtaining an exact dyadic requires an additional length argument.

The candidate for `H` in the campaign uses two edge-disjoint spanning trees of a sparse factor. Every proper union of factor rims of a cyclically 4-edge-connected host, and its complement, each contain a cycle, so its matching-edge cut has size at least four. For a quotient with at least two vertices, Hasanvand's Corollary 5.4 with `m=2` gives a factor with two edge-disjoint spanning trees and vertex degrees at most `ceil(d_Q/2)+2`. At one freely prescribed vertex the bound improves to `floor(d_Q/2)`. Keep the first tree and add the unique subset of the second with odd-vertex boundary equal to that of the first. This gives an even connected `H` within the bounds. [Hasanvand, Spanning tree-connected subgraphs with small degrees, Corollary 5.4](https://arxiv.org/pdf/2205.05044)

## Local states and merging

On a rim of positive even selected degree, the parity equation at each vertex determines the complete set of rim edges once one initial rim edge has been fixed. The selection bit stays constant across unused sockets and toggles at a selected socket. Thus the two choices pair consecutive selected sockets in the two alternating ways. Each chosen arc is a genuine simple path and all chosen arcs of one state are vertex-disjoint. Together with the stated matching links these form disjoint physical simple cycles. At a degree-two rim the states have the same endpoint pairing but use opposite physical arcs. At a degree-four rim the two pairings differ. If its two transitions are in different circuits, the other state merges the circuits. The same operation merges a closed circuit into an open trail or switches the ends of two different open trails.

**One six-socket rim.** Suppose `v` has degree six in `H` and every other vertex has degree two or four. Then an all-edge fixed-link lift exists unless `H-v` has exactly three components, each attached to one pair of the six sockets, and the three attachment pairs have the following form up to rotation of the rim:

```
(0,1)  (3,4)  (2,5).
```

In that exceptional case an all-edge lift is impossible. A physical simple cycle still retains at least two thirds of any nonnegative total weight assigned to the links of `H`.

**Proof.** Leave the six incidences at `v` open and fix states elsewhere. The decomposition has three paths between distinct open ends and possibly some closed circuits. In each component left after splitting `v` into six leaves there is an open path. The connectedness of the original component implies that its trails have connected intersection graph at quotient vertices. Switch at ordinary four-valent sites to merge a closed component into another closed or open component until only the three open trails remain. A trail here has a physical realization by private rim arcs, so simultaneous lifts of the three open trails avoid shared physical vertices.

Call their pairing `M` and the alternating rim matchings `E=(01)(23)(45)` and `O=(12)(34)(50)`. For either of `E,O`, its union with `M` is one alternating six-cycle precisely when it has no pair in common with `M`. To block both states `M` needs one pair in each. Given its chosen pair in `E`, there is exactly one disjoint pair in `O`. The third pair joins diametrically opposite socket positions. This yields precisely three bad matchings. No two distinct bad matchings share even one pair.

If two open trails meet at any ordinary rim, it is four-valent. Its alternative state rejoins their four ends into two different pairs, preserving the third open trail. Starting at a bad matching, the new matching is good. With at most two components of `H-v`, two of the trails lie in the same component, where the intersection graph is connected, so a switch exists. If there are three components, each has an even positive number of attachments, hence exactly two. Their pairing is forced. Conversely, the exceptional case has no lift for either state at `v`. To obtain the weight bound, retain the two heaviest open trails. With four surviving sockets at `v` there are two distinct rim pairings, at least one of which joins the two trails into a single cycle. The three outside trails partition all link weights.

**Many high-degree rims.** Let `S` contain all `H`-vertices of degree greater than four. If `H-S` is nonempty and connected and `H[S]` is a forest, one true simple cycle lifts all matching links of `H`. Freeze either alternating state at every member of `S` and split each such vertex accordingly. All ordinary vertices remain connected. A split component containing only high-vertex states would give a nonempty closed edge-trail in `H[S]`, impossible in a forest. Now merge at ordinary degree-four vertices. More generally, under the same forest assumption at most `c(H-S)` physical cycles suffice, by the same argument separately in each split component. Parallel edges count as cycles of order two for this forest condition.

## Explicit nonplanar square-free control

Double every edge of `K4` on `v,x,y,z`, then add a third `vx`. Its degrees are `7,7,6,6`. Expand the four quotient vertices to rims of those true lengths. Put their distinct matching sockets in these cyclic orders:

```
v: vx0 vx1 vz0 vy0 vy1 vz1 vx2
x: vx0 xy0 xz0 vx1 xy1 vx2 xz1
y: vy0 xy0 yz0 vy1 xy1 yz1
z: vz0 xz0 yz0 vz1 xz1 yz1
```

The host is simple and cubic. A cut splitting at least two rims includes at least four rim edges. If it splits just one rim and there are complete rims on both sides, the quotient edges among the other three rims add at least four edges to the cut. If all other rims are on one side, a separated subset of the split rim contributes at least two rim edges plus one matching edge per vertex of the separated subset. A cut splitting no rims has size at least six. Thus every cut of size at most three isolates a single vertex, and the graph is cyclically 4-edge-connected. It is 3-connected as well. In a simple cubic graph satisfying that edge-cut condition, if deletion of two sites `a,b` disconnects, each component needs at least three attaching edges, hence exactly two components with three attachments each. The three-edge cuts force those components to be singletons, impossible for cubic vertices with neighbors in `{a,b}`. The corresponding single-site argument uses degree three directly.

Take `H` to consist of the first two copies of `vx,vy,vz`, the union of two edge-disjoint spanning stars. Thus `H` itself can be the initial two-tree factor followed by the parity construction. Its remaining three components after deleting `v` have exactly the displayed bad matching. An independent full enumeration of the 16 physical parity subgraphs returns exactly two simple cycles in every case. The graph has a `K5` minor with branch sets the complete `v,y,z` rims and the two contiguous `x`-intervals `0..2` and `3..6`. It contains no square and does contain edge-disjoint simple octagons. In particular it fails the marked obstruction hypothesis. The negative result concerns an arbitrary fixed qualifying `H`. An alternative `H` can use a simple four-cycle of the quotient.

Replay with `python work/shore_push/six_rim_transition_control.py`. The script uses only the Python standard library. Actual output:

```
order 26, size 39, cubic; K5 minor by five explicit branch sets
all 16 fixed-link physical even subgraphs give exactly two simple cycles
square-free
edge-disjoint physical C8: v2 v3 v4 v5 z3 z2 z1 z0 | v0 v6 x5 x4 x3 x2 x1 x0
```

Status: written combinatorial proof and independent finite physical check. No Lean claim. The unrestricted existence of a qualifying factor with favorable high-node structure and control of the lifted length are still open here.
