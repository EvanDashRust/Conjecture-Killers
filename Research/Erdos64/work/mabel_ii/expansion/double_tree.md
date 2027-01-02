# Complete short-cycle adjacency can coexist with uniformly small physical separators

2 January 2027 UTC. This is a negative control for [the cycle relation](cycle_neighborhood.md). It also guards against treating a short return at every prescribed pair as a physical expansion estimate in some unspecified induced region. The examples are cubic, have no cutvertex and satisfy minimality against taking proper subgraphs. They can avoid **any prescribed finite initial list** of cycle lengths while having logarithmic cycle prices covering every pair. They do not satisfy the full dyadic exclusion or minimum order among arbitrary graphs.

## 1. Host tree and ports

Take two copies of the complete rooted binary tree of height h, with \(h\ge1\). Join the two roots by one edge e. Pair the corresponding leaves and, at each such pair, add two new sites adjacent to each other and both leaves. Thus that cell is a tetrahedron with the leaf-leaf edge deleted. The graph is simple connected cubic. For every leaf pair take the two root paths, e, and any transit of its cell from one leaf to the other. These are simple cycles of length at most \(2h+4\). They cover every edge, so the graph is bridgeless. A connected cubic graph with a cutvertex has a bridge, since at most three edges are distributed to at least two components. Thus the construction is 2-connected.

## 2. Any fixed finite girth test

Given an integer \(g\ge3\), choose a fixed simple 2-connected cubic graph H of girth above g. The [edge-coordinate lift](opposing_blocks.md#5-why-short-cycle-tests-and-extremality-alone-leave-a-full-power) supplies such a graph for any fixed g. Select an H edge uv, deleting just that edge to make a module with two bivalent ports. Every vertex of the module lies on some simple u,v path, by using a cycle through uv and an edge at that vertex in H. The shortest such path has length at least g.

Substitute one fresh module at every edge of the double tree, including the root edge, replacing the edge by the module with one unit lead at each of its ports. All old vertices and all module vertices now have degree three. Internal cycles of any module have length above g. Every other cycle uses a whole module transit plus both leads, so it too has length above g.

Each old cycle lifts by choosing one simple passage per used module. An internal edge of a module also lies on one such lift, since each edge of \(H-uv\) shares a cycle with uv. Hence we still have a bridgeless connected cubic graph, with no cutvertex. No connected cubic graph has a nonempty proper subgraph of minimum degree three, since each retained vertex forces all its neighbors and edges to be retained.

Write \(v=|H|\). Every site of the resulting graph lies on a cycle of length at most \((2h+4)(v+1)\) containing the **same** prescribed lead of the e module. Two such cycles have a 2-connected union. There is therefore a simple cycle through any two sites, of length at most \(2(2h+4)(v+1)\). This is \(O_g(\ln n)\) since the graph has \(\Omega(2^h)\) sites. In particular every relation \(J_R\) in [the comparison](cycle_neighborhood.md#1-the-scale) is complete at much smaller R.

## 3. Every large induced region has poor expansion

The unsubstituted graph has a tree decomposition with at most six sites per bag. Use the original binary tree as index tree. At each internal node include its pair of sites and both child pairs, and at each leaf include the whole four-site cell. Every edge is covered, and each site has connected occurrences. For a substitution hang a new bag at one old bag containing the endpoints of the edge. Include those two sites and the whole module. Thus \(K=\max(6,v+2)\) bounds bag order independently of h, and also after intersecting with **any** vertex set.

In an induced region of order \(u\ge4K\), assign each site to one containing bag. A centroid bag has size at most K and every component after its removal has order at most \(u/2\), by the connected occurrences. Take one component in \([u/4,u/2]\) or group smaller components up to the first crossing of \(u/4\). The external neighborhood of that set is contained in the centroid bag. Thus \(\alpha\le4K/u\) in every such region, independently of how its degree losses are counted.

For example choose a whole branch below a child of a root pair on both sides and all modules of its internal edges. It has linear volume and only two outgoing edges, the two leads at the parent links. All short cycles between that branch and the opposite branch have to use both of those leads. Thus a linear supply of distinct pairing endpoints can have a constant-size necessary bottleneck. This is where the full dyadic or new-graph minimality hypotheses must make a difference.
