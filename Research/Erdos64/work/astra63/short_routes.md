# One small subgraph for short routes after deletions

Use sequences \(G\) satisfying the hypotheses of
[the connecting forest theorem](short_forests.md), with
orders \(n\to\infty\). All paths and cycles here are simple,
and lengths count physical edges.

**Theorem.** Delete any \(o(n)\) vertices and \(o(n)\) edges
to obtain \(H\), and fix any \(o(n)\) sites \(T\) in \(H\).
For any fixed integer \(k\ge1\) there is a single induced
subgraph of \(H\) of order \(o(n)\) containing \(T\) with
these properties.

1. After at most \(k\) further vertex or edge deletions,
   all surviving sites of \(T\) are connected in the subgraph
   exactly when connected in \(H\), pair by pair. This part
   even permits arbitrary changes to edges with both ends
   in \(T\), made in both graphs.
2. For all disjoint or overlapping subsets of \(T\) as starts
   and targets, existence of \(j\le k+1\) vertex-disjoint
   paths between them is preserved, pairing free and allowing
   trivial paths. One may simultaneously make \(k+1-j\)
   additional deletions as in part 1 and the same changes to
   edges within \(T\).
3. In \(H\) itself, every attainable parity of a path between
   distinct sites of \(T\) is attained in the subgraph.

In particular, for **any two distinct prescribed edges** in
\(H\) on a common cycle, the shortest cycle containing both
has length \(o(n)\). The bound is uniform, even after the
initial deletions. For any sublinear family of prescribed
edges, take \(T\) to contain all the ends. All attainable
pairs then have representatives within one common subgraph
of order \(o(n)\). This allows incident edges and does not
require \(H\) to be 2-connected.

## From forests to simultaneous connectivity

First the connecting forest theorem still holds inside \(H\)
with any further \(o(n)\) deleted vertices. To handle the
initial deleted edges, include all their surviving endpoints
with the requested forest terminals in a set \(X\) after all
vertex deletions. On \(X\), retain the actual edges and make
a clique on the neighbors of each outside component, namely
each component after removing \(X\). These components are
unaffected by the edge deletions. This finite auxiliary graph
has the correct connectivity on \(X\), by compressing
excursions into those components. Choose a spanning forest
of the auxiliary graph. For each virtual edge used, take one
witnessing component and two sites in it adjacent respectively
to the pair, possibly a single site. Connect all the selected
sites in each component by the forest theorem with \(X\)
also deleted. This costs \(o(n)\) in total since only \(O(|X|)\)
sites were selected. Restoring the contacts realizes the
needed connectivity physically and proves the assertion by
taking spanning trees.

We use the [sparse certificate argument](compact_spine.md#two-augmentations)
for general fixed \(k\). In a simple graph on \(s\) vertices
one can retain \(O_k(s)\) edges preserving all components
after any deletion of at most \(k\) vertices. Scan edges and
keep one if in the previously kept graph its ends can be
disconnected by such deletions, not deleting the ends.
Every skipped edge can always be bypassed. For
\(s\ge k+1\) at most \(c(s-k)-1\) edges are kept, where
\(c=1+\binom{k+1}{2}\). Induct from \(s=k+1\). Immediately
before the last addition, a separator of size at most \(k\)
puts the two ends on different sides. The two sides,
both including the separator, each have size at most
\(s-1\) and sizes summing to at most \(s+k\). All earlier
edges lie in one side or the other and the retained
subsequences satisfy the same addition rule under restriction.
If both sides have size at least \(k+1\), add the two bounds
and one. A smaller side costs at most \(\binom k2\), paid
for together with the last edge by the size drop on the
other side. If both sides are small then \(s\ge k+2\)
in this induction step, and \(2\binom k2+1\le 2c-1\).

Start with \(X_0=T\) and make \(2k+1\) enlargements. Given
\(X_i\) of sublinear size, make the auxiliary graph on \(X_i\)
of **only** virtual cliques on exterior-component contacts.
Retain its sparse certificate. Realize every retained edge
via one exterior component by connecting chosen sites in
each component, as in the first paragraph. The new set
\(X_{i+1}\) contains \(X_i\) and the vertices of these forests,
so is still sublinear. In the induced graph keep all old
edges, independently of the virtual choices.

For any given \(k\) faults, at most \(2k\) vertices are
deleted or endpoints of deleted edges. Hence some difference
\(X_{i+1}\setminus X_i\) meets none of them. Take a surviving
path in the full graph between the requested sites of \(T\).
Compress its excursions from \(X_i\). Real edges in \(X_i\)
are still present with the same changes on \(T\). Each
virtual step can be replaced by a path in the sparse
certificate avoiding the deleted vertices of \(X_i\). Each
such step in the certificate lifts using only new vertices
internally, and every edge of the lift touches a new vertex.
No further fault or change can affect the lift. The resulting
walk gives connectivity in the final induced graph. The
converse is immediate. This proves part 1.

Part 2 follows by vertex Menger. For each further deletion
of at most \(j-1\) vertices, some surviving start reaches some
surviving target precisely as in the host. Separators are
allowed to include start and target sites.

## Cycles through two edges

For two distinct edges use one endpoint pair as starts, the
other as targets. A common cycle gives disjoint paths by
removing both edges, using a singleton at a common endpoint
if necessary. Conversely a linkage saturating the two pairs
cannot use either edge because each pair's sites lie on
separate paths. A common endpoint must be a singleton.
Restoring the edges gives a single simple cycle regardless
of pairing. This proves the asserted corollary, even with
\(k-1\) further faults. Uniformity follows since any sequence
violating a sublinear bound could choose a violating pair
and its endpoints at each index.

A single prescribed edge can instead be deleted temporarily
and its endpoints linked by part 1. A prescribed edge on a
path between two specified sites is treated as a two-edge
question by temporarily adding an edge between the sites,
or using that edge if present. If it is itself the prescribed
edge, the single-edge path suffices. No added edge is counted
as a physical traversal in the resulting paths.

## A simultaneous parity refinement

Use the [odd cycle argument for paths](../shore_push/ShortParityShorePaths.md)
in a form sharing witnesses for all pairs. In each component
of \(H\) use the incidence tree of blocks, including bridges,
and vertices, with private vertices kept as leaves. Take the
minimal subtree spanning its terminals in \(T\), omitting
components with fewer than two of them. Distinguish all
terminal nodes and all nodes of degree at least three in
this subtree. Select each nonbipartite distinguished block
and one nonbipartite internal block, if any, on each chain
between consecutive distinguished nodes. The number selected
is \(O(|T|)\) by the leaf count. On the tree path for any
terminal pair, if there is a nonbipartite block then there
is a selected one. Indeed the path uses each such chain
wholly or not at all.

The sum of diameters of the selected blocks is \(o(n)\).
Take two diametral sites per block and apply the forest
conclusion inside \(H\). The forest path for each pair lies
in that block since each exterior component attaches at
only one site. The blocks are edge-disjoint, giving the sum
bound. A nonbipartite block of diameter \(d\) contains an odd
cycle of length at most \(2d+1\), by a same-parity edge in
a breadth-first tree and its tree path. Include the sites of
one such cycle per selected block in the starting terminal set
for parts 1 and 2. This still costs \(o(n)\).

If a terminal pair has two simple path parities, its chain
has a nonbipartite block. Otherwise the successive passages
between fixed sites in the bipartite blocks would all have
fixed parity. Use the selected odd cycle on that chain.
There are disjoint links from the terminals to distinct
cycle sites. Indeed the two chain approaches reach distinct
sites of the selected block and extend by 2-connectivity
inside it. By part 2 such links exist in the small induced
graph. Stop at first contacts and use either arc of the
selected odd cycle. This gives both simple path parities.
When there is just one attainable parity, part 1 suffices.

This parity assertion concerns a single terminal path at a
time. It does not control the pairing or parity of a
simultaneous linkage, or the parity of a two-edge cycle.
