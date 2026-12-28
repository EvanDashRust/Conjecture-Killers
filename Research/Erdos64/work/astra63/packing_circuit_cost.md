# The cost of a packing from the costs of circuits

**Finite written theorem.** Let F be a finite simple bridgeless graph, possibly disconnected. Give its edges nonnegative weights p satisfying
\[
                      p(C)\le \Lambda |E(C)|                     \tag{1}
\]
on every simple cycle. For \(1\le h\le |F|\) let \(a_h\) be the maximum number of vertices covered by at most h pairwise vertex-disjoint simple paths, allowing trivial paths. Then on **every** such packing P
\[
                          p(P)\le 88\Lambda a_h.                 \tag{2}
\]
In particular no bound on the largest individual weight is necessary. The right side uses the optimal unweighted coverage, which can greatly exceed the logical number on the particular packing being charged.

The proof constructs a subgraph of at most \(88a_h\) edges in which every edge of P is on a cycle. Taking a uniformly random even edge set in this subgraph proves (2). Indeed each P edge is present with probability one half by toggling a cycle through it, and the other edges have probability at most one half. Decompose each even set into edge-disjoint simple cycles and use (1), as in [the return charge](return_charge.md).

## A forest and its segments

Assume the packing is nonempty. Within each connected component of F meeting P, extend its packed paths to a single tree T containing their edges and vertices. This can be done by extending an acyclic set to a spanning tree and then pruning leaves outside the packing. Use T also for the union of these trees, omitting components missing the packing. The total number of leaves in nontrivial trees is at most \(2h\), since every leaf came from an endpoint. Split T into maximal segments with internal vertices of degree two and endpoints of degree other than two in T. There are at most \(4h\) segments by suppressing degree-two vertices and counting branches in each tree. Singletons need no segments.

A family of at most \(rh\) paths whose open interiors are mutually vertex-disjoint contains at most \(r a_h+rh\le 2r a_h\) edges counted with multiplicity, for positive integer r. Indeed remove the ends, group the remaining paths h at a time and count interior vertices. We have \(a_h\ge h\). Thus T costs at most \(8a_h\) edges.

A connection is an edge outside T with both ends in T, or a connected component outside the vertices of T with its incident edges to T. Its contacts in T are in the same tree. The paths in T between pairs of contacts cover every tree edge, ranging over all connections. Otherwise the two sides of a missed edge would be disconnected in F after its deletion.

## Covering a segment

Project the contacts in its tree to their unique nearest sites of the segment. A connection then covers the interval between its extreme projected contacts. We count only intervals of positive edge length. In particular the paths in T between the original contacts chosen for the extremes cover the indicated segment edges.

Keep a longest such interval incident with each end of the segment, when any exists. These at most two choices suffice for all coverage by intervals touching an end. Record the actual extreme pair for each choice, for a total of at most \(8h\) pairs over T. Handle their cost separately below.

Every remaining edge of the segment is covered by intervals strictly internal to it. Any connection giving such an interval has **all** its contacts in the open segment, since the segment has no internal branch vertex of T. Hence none of these connections can contribute to any other segment or to the previous choices. Take an inclusion-minimal collection of these intervals covering the still uncovered edges. No edge of the segment is in three selected intervals. Among any three containing it, one interval is covered by the other two, using the leftmost and rightmost extremes. Order by left endpoints and color greedily with two colors to give edge-disjoint intervals within each color. Touching at an endpoint is allowed.

Choose a simple path through its own connection for each of these intervals, joining the actual extreme contacts with open interior outside T. For a fixed color make these substitutions simultaneously on every segment. They give at most \(4h\) simple paths with mutually disjoint interiors. Indeed the substitutions occur in order on each segment, and the used connections are distinct with disjoint open interiors. Their total edge count is at most \(8a_h\) by the path observation. Thus the union of added paths for the two colors costs at most \(16a_h\) edges.

## Repeated use of a connection

For the recorded exterior pairs, group the demands by connection. Where the connection is a single edge, retain it. In each other used connection take a tree through its demanded contacts using them as pendant leaves, one attachment per distinct contact and no other vertices of T. Such a tree is obtained by joining their chosen neighbors inside the component and pruning. It realizes all required contact pairs as separate path witnesses. They need not be used simultaneously.

The total number of leaves, counting also two per single edge, is at most \(16h\). There are at most \(32h\) suppressed segments. Their interiors are mutually disjoint, even if different connections use the same T sites. They cost at most \(64a_h\) edges.

The whole union now costs at most \((8+16+64)a_h\). Each T edge belongs to a simple cycle using the actual T path between two contacts and its witness path outside T. If both are single edges they would be different edges on the same pair, impossible by simplicity. This proves the theorem.

## Simultaneous return budget

Let \(\mathcal R\) be any family of pairwise edge-disjoint simple paths between different packing sites, in F. Repeated endpoints and internal intersections are allowed. Then
\[
             \sum_{R\in\mathcal R}(p(R)-\Lambda|E(R)|)_+
                        \le 88\Lambda a_h .                     \tag{3}
\]
Adjoin the paths giving positive terms to the same union. Every new edge lies on a cycle, by breaking at consecutive T sites or using the previous cycles in T. The two ends of each path are in the same tree of T. The new union has at most the old edge bound plus the summed lengths of these paths. Apply the even-set argument to their edge-disjoint union, subtracting the length terms. Alternatively use (1) on a random even set of the enlarged graph directly.

## Application to sparse damage with physical prices

Take the logical graphs in the regional test of [Vivian 329](https://github.com/EvanDashRust/Conjecture-Killers/blob/431f82fa9a5597dfc440845a8c021baf1e78f519/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-329.md). For this application assume just the following.

* There are \(n\to\infty\) sites and a set Z of \(d=o(n)\) marked sites, padded to \(d\ge3\). Every nonempty set outside Z has at least three different neighbors outside itself. The qualification of at least three sites in the complement is automatic.
* The graph is 2-degenerate. In the physical application a logical subgraph of minimum degree three would restore a full physical witness smaller than the [one-defect minimum](terminal_comparison.md).
* Each real edge has price \(p_e\ge1\) equal to its **maximum** physical through length. These satisfy (1) with fixed \(\Lambda\ge1\). A simple logical path expands using independent maxima, with actual lengths and joins, as in [physical bodies](general_pole_geometry.md#physical-bodies-and-decomposition).

Remove all logical bridges and add their ends to Z. There are at most \(2d\) bridges by contracting the remaining components. Each node of the resulting forest with degree at most two contains a mark, and the branching nodes are paid by leaves. The remaining graph F has the same n sites, no bridges and the stated neighbor property off the enlarged Z. No physical price is assigned to any deleted edge in this argument.

Put \(h=|Z|\) after that enlargement. Then \(a_h/h\to\infty\). Indeed for each fixed integer r take a maximal packing of disjoint r-vertex paths. If fewer than h paths occur, remove their sites together with Z into a set S of order at most \((r+1)h\). The remaining graph has no such path. In each remaining component take a depth-first tree. There are fewer than r levels, and no edges between incomparable sites. At each stage there are at most \(2|S|\) components outside the current S. To see this, retain the components with all incidences to S but no edges within S. All exterior vertices are full. By 2-degeneracy a vertex of S has degree at most two. Delete it and the at most two components using it, repeating until none remain. A component missing S is impossible. Thus removing one level of roots into S at a time at most triples its size at each stage. It follows that \(n\le3^r(r+1)h\), impossible. This proves the assertion for every r.

Write a for a packing's logical coverage and m for its physical coverage after restoring maximal traversals. Put \(\beta=2(88\Lambda+1)\). Choose up to h paths maximizing
\[
                              m+\beta a .
\]
Since \(m\le(88\Lambda+1)a_h\) by (2) and comparison with an unweighted optimum gives \(m+\beta a\ge\beta a_h\), one has
\[
                   a_h/2\le a\le m\le(88\Lambda+1)a_h,\qquad
                   h=o(m).
\]
Equation (3) now has right side \(O_\Lambda(m)\). This applies to many paths with no physical connection between their endpoints on the reference itself. Such a connection is made only inside a single logical component, in the forest argument.

Concatenate the packed paths in any order and orientations with distinguished **formal** unit edges. Compare any single simple logical path in this augmented graph. On dropping the used formal edges it gives at most h paths in F. If the actual physical length of the augmented path counting its formal edges is D and its logical order is b, then
\[
                          D+1+\beta b\le m+\beta a.              \tag{4}
\]
Indeed each part has actual order at most that at maximal through prices. This is true with any choices, including short actual options in a returning path. In particular inserting disjoint physical routes for sections of the reference with the same set of retained logical endpoints, in any order that yields one simple path, cannot insert more than \(1+\beta\) times the total removed length. Each lost internal logical site costs at most one extra bonus and the number lost is bounded by the removed length. The inserted logical sites have nonnegative bonus. No formal edge, and no bonus, can be counted toward a physical dyadic.

If a simple logical path lies entirely off the packing its expanded order is \(O_\Lambda(m/h)\). Replace a smallest-score member if all h paths are used, or else add the path. For an ear through one slot with no internal logical site this reasoning by itself gives no such price bound. For many edge-disjoint returns between packing sites (3) permits omitting at most \(O_\Lambda(m/T)\) exceptional returns to ensure \(p(R)\le\Lambda|E(R)|+T\) on the rest.

**Scope.** This gives the required proportion of logical sites and an order comparison at fixed loss. It does not assert that the selected physical paths are longest in ordinary units. In particular a bounded physical detour can be longer than its span. Nor does it permit closing an interval through any formal edge. Applying a single-path argument to these data needs a comparison and bin audit, including paths crossing several members and the cost of h bins per scale.
