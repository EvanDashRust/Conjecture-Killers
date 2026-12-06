# Local closure of seven-cycles

**Theorem.** In a simple cubic graph of girth at least seven, fix a vertex o on a seven-cycle. If every incident edge at every vertex within distance seven of o lies on a seven-cycle, there is a simple cycle of length 8, 16 or 32 in the radius-ten ball about o. No finiteness, transitivity, leastness or assumption about intersections of the covering cycles is needed.

In particular every nonempty cubic graph of girth seven whose edges are covered by shortest cycles has a qualifying cycle. The bound ten controls actual graph distance. The following argument and independently replayed finite certificate establish this restricted statement. It has no Lean kernel replay.

**Certificate semantics.** A node is a connected, labelled simple subcubic graph P with degrees two and three, a distinguished bivalent site v, and its list of children. The root is the cycle on vertices 0 through 6, with o=0. Interpret a node as an injectively embedded edge subgraph of the physical host. Extra host edges between old sites are allowed. The third edge at v belongs to a seven-cycle F by hypothesis. Its other incidence at v is one of the two old edges. Adjoin precisely the edges of F, naming fresh vertices in order along the cycle starting at v on its new edge. Every actual intersection with the old graph is retained, including pre-existing edges, additional old contacts or a new edge between old sites. This gives a child unless the union already has a forbidden simple cycle.

The generator walks through distinct vertices of F, adding edges to the prefix, rejecting degrees above three, loops and duplicate physical edges. An insertion uv creates a forbidden cycle exactly when the preceding graph has a simple u-v path with one fewer edge. Because invalidity survives addition of further edges, checking at insertion is sound. The independently written checker instead splits F at successive old contacts. The fresh ears have pairwise disjoint ends because each old vertex has at most one free incidence. It computes physical path lengths allowing previously inserted ears as weighted edges with disjoint private interiors. It compares the entire set of resulting labelled edge sets with the archived children and checks that every tree node is reached exactly once. Both computations exclude only lengths 3,4,5,6,8,16,32. In particular no assumption about C64 is used.

Every one of the 1,834 nodes has its chosen site within seven of vertex 0 and every old vertex within nine, measured in P. The bounds with distance measured from the entire initial cycle are five and seven. A new seven-cycle through v stays within three more steps. Thus every forbidden cycle found lies in the claimed ball. If none existed, induction on the host embedding would follow a child at every node. The finite tree has 560 leaves with no possible child, a contradiction. The graph need only have girth at least seven inside the ball for this argument. In a host of unbounded degree it suffices that every old site in radius nine have degree three, and the required cover be supplied through radius seven.

**Physical counts.** In a finite simple cubic graph of girth at least seven let m be the number of edges on no seven-cycle. Let h edges hit all physical cycles of lengths 8,16,32. Every vertex is within seven of an endpoint of an uncovered edge or within ten of an endpoint of a hitting edge. Indeed, start from a seven-cycle at the vertex if possible and apply the tree until a required incidence is missing or a forbidden cycle appears. Without an initial ring the vertex is itself incident to an uncovered edge. The radius-r neighborhood of the two ends of an edge in maximum degree three has at most 2(2^(r+1)-1) sites. Hence

    |V| ≤ 510m + 4094h.

In particular above order 4,094 in the fully covered girth-seven cubic class a qualifying cycle can avoid any specified edge. For a counterexample of this girth with no dyadic anywhere, at least |V|/510 physical edges must be outside all seven-cycles. This says nothing about their mutual routing or their shortest longer returns.

**Replay from the research directory.**

    node work/shore_push/heptagon_root_certificate.js ring 13 ring.json
    python work/shore_push/vivian_replay/check_heptagon_ear_tree.py ring.json
    python work/shore_push/vivian_replay/check_heptagon_ear_tree.py work/shore_push/heptagon_ring_closure.json.gz

The uncompressed tree has SHA-256 0b2bfff6ae62f3433598c83899160976374b8d9c4cf5fa5991ccd1f850b785f7. The separate theta(2,5,5) seed has a 298-node certificate and 71 dead leaves. Unit-seam square seeds also all fail a one-incidence extension; neither of these auxiliary tests is required for the C7 root proof. See the ear-checker receipts in vivian_replay. The local proof closes the small closed systems left by the earlier long-strip argument as well as the large ones. It leaves mixed short and long return lengths and the unrestricted conjecture unresolved.
