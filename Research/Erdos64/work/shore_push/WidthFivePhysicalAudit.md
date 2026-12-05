# A physical certificate at carving width five

**Theorem.** Let `G` be a finite nonempty simple triangle-free graph of minimum degree at least three and carving width at most five. For every vertex `v`, `G-v` contains a physical simple 4- or 8-cycle. In particular this applies to simple cubic cyclically 4-edge-connected graphs of order at least six in that width range, which are triangle-free: a triangle would have precisely three outgoing edges and the opposite side, having at least three cubic vertices, could not be a forest of boundary three. The four-vertex tetrahedron is an exception to dropping the triangle hypothesis in the vertex-deletion statement.

A carving is a subcubic tree on the individual vertices as leaves; its width measures the maximum number of actual graph edges crossing a displayed cut. The singleton cuts bound every vertex degree by five. For disconnected inputs restrict the carving tree to the leaves of the component containing `v` and suppress degree-two nodes. Every resulting cut has width at most the original width, and minimum degree is unchanged in the component. Root the carving at the leaf of `v`. Proper open regions of the connected graph have positive boundary; the binary merges immediately below `v` are the final three-to-five-end request.

Use a labelled marker for every outgoing true incidence of an open region. For each pairing on two or four distinct boundary labels record **all** costs through eight that can be paid by one or two simultaneously vertex-disjoint simple paths of the indicated pairing. Cost is total number of physical sites, counting both endpoints, so a path between incident stubs of the very same vertex has cost one. An unused marker at a path interior has no effect. In a closed circuit assembled from different regions, sum of these costs is its number of vertices and equals its number of edges. These banks may be replaced by lower bounds only in the direction of deleting options, and the comparison is up to a single common relabelling of all sockets. Each actual family of disjoint paths thereby retained is still available in the larger bank. When two regions are glued, a cycle through both consumes the same crossing links from each side, and splits into at most two paths per side since each boundary has at most five sockets. The same holds for any cost-through-eight parent path system: removing the opposite child leaves disjoint segments with different incident child labels and no closed leftovers. Empty child support is allowed. Thus any short forbidden circuit or represented open option discovered in the glued lower models lifts with the same vertex count. All incidences used by the two child path unions must match along the actual joins.

## Nine finite physical models suffice

The following models constitute a post-fixed list of lower banks. At ordinary sites of the five nonsingleton cubic models assign exactly `3-internal_degree` socket labels. These labels are distinguishable even when two are at one physical site.

| Boundary | Physical representative |
|---|---|
| 3 | Single vertex with 3 sockets |
| 4 | Single vertex with 4 sockets, or two adjacent cubic vertices each with 2 sockets |
| 5 | Single vertex with 5 sockets, or one edge with 3 sockets on one end and 2 on the other |
| 5 | Three-vertex path with all sites cubic after adding sockets |
| 5 | A pentagon with one socket per vertex |
| 5 | Theta with three internally disjoint branches of lengths 2,3,3 |
| 5 | The preceding theta with a further private path of length three between opposite inner sites of its two length-three arms |

Explicitly, the theta has branch vertices `0,1` and paths `(0,2,1)`, `(0,3,4,1)`, `(0,5,6,1)`. Its extension uses `(3,7,8,6)`. No other representative is required. `width_five_physical_banks.py` is independent of `width_five_cycle_closure.py`. It constructs these ordinary finite graphs explicitly. For every unordered pair of models and every legal count of joins, it tries every choice of left sockets, choice of right sockets and bijection. It deduplicates identical multisets of resulting real endpoint pairs, which leaves identical graphs and differs only by a permutation of surplus labels hosted at the same site. The graphs are searched directly for parallel links, triangles and simple 4- or 8-cycles by physical adjacency. For those passing, it explicitly enumerates simple paths up to eight sites and tests disjointness by intersecting their vertex sets. It checks that some labelled lower model embeds componentwise into every resulting open bank. The test includes arbitrary allowable positive cut sizes through five and even permits zero joins, should the exposed sizes allow them. At a closed cut every surviving graph would require its own rejection. No representatives of widths one and two were needed.

```
physical distinct-endpoint glues at boundary      0     1     2     3     4    5
all tested                                    871   131  4347   257  4545  193
rejected by physical C2/C3/C4/C8              871   131  4347   257  4544  174
open lower-bank inclusions                      0     0     0     0     1   19
```

All 10,344 physical attachments were accounted for. The singleton leaf banks are explicitly present. By induction these post-fixed lower banks cover all unmarked proper subtrees below the nominated root, provided they have no forbidden internal cycle. At the last junction, every one of the 20 unrejected partial graphs either has two remaining socket labels at the same real site, or has two at sites joined by a true edge. These conditions are themselves witnessed in its corresponding lower bank by paths of one or two sites. Restoring `v` through all these sockets would force respectively parallel edges or a triangle in the original graph. Therefore a simple triangle-free graph meeting the stated hypotheses already has a forbidden cycle strictly below `v`. It cannot be a double edge or a triangle anywhere, leaving length four or eight, physically avoiding `v`.

## A sharp marked-vertex control at width six

Take the 7-site theta and a disjoint copy of its 9-site extension, numbering the latter by adding 7 to each of its local labels. Join the two bodies by `(3,11),(5,15)`. Attach vertex `16` to all six remaining sockets at sites `2,4,6,9,12,14`. `width_six_marked_vertex_control.py` certifies that the result is simple, triangle-free and 3-connected, with sixteen cubic sites and the single degree-six vertex `16`. It has an explicit carving of width six with only the leaf separation at `16` exceeding five. Degree six supplies the matching lower bound on its carving width. In the complete graph the exhaustive physical counts at lengths 4, 8 and 16 are respectively 4, 28 and 42. All of these cycles use vertex `16`. The actual lengths after deleting it are precisely

```
5, 6, 7, 9, 10, 11, 12, 13, 14.
```

In particular **every** possible dyadic is absent after this vertex deletion, although the complete graph satisfies the Erdős–Gyárfás property. The example refutes even the proposed relaxation in which only the nominated root may have singleton carving width six. It does not refute the unmarked width-six existence question or the full conjecture.

Replay `python work/shore_push/width_five_physical_banks.py` and `python work/shore_push/width_six_marked_vertex_control.py`. The original paired-table implementation can also be run as `python work/shore_push/width_five_cycle_closure.py --any-degree --all-cuts --marked`. This is a written induction with independent exhaustive finite checks, without a Lean claim.
