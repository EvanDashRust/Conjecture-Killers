# All large separations of bounded size have few participants

**Theorem.** For a finite simple graph \(G\) write \(n=|V(G)|\)
and let \(p_L(G)\) denote the maximum total number of vertices
of disjoint simple paths of order at least \(L\). Assume along
a sequence with \(n\to\infty\) that
\[
                 \lim_{L\to\infty}\limsup_n p_L(G)/n=0.
                                                               \tag{1}
\]
Fix \(k\ge1\). Choose up to \(k\) faults, each a vertex or an edge
deletion. Count a fault if **restoring just that one** joins two
components of the damaged graph each of order at least \(s\).
Let \(D_{k,s}(G)\) be the set of all vertices and edges counted
for **any** such choice. Then
\[
                 \lim_{s\to\infty}\limsup_n |D_{k,s}(G)|/n=0.
                                                               \tag{2}
\]
One may even allow one of the two components to have arbitrary
size if it meets a prescribed set \(T_0\) of \(o(n)\) vertices.
All choices in a graph use the same \(T_0\). For vertex failures,
restoration includes the incident edges still available under
the other failures.

Thus all minimal separators of size at most \(k\) between large
connected shores are covered simultaneously. This includes
arbitrary overlaps and nesting. In a connected bridgeless graph
**every** cut of size two or three has both shores connected,
since disconnectedness on one side would cost at least four cut
edges. Therefore (2) bounds the union of the links of all
two- and three-link pieces with both sides large, without any
restriction on degrees. If \(T_0\) consists of the sole bivalent
site we can also include small sides containing it.

The count concerns participating sites and edges. It gives
no estimate on the number of cut sets counted with multiplicity
or the volume of their interiors.

## Uniform small certificates for routes

Fix \(h=k-1\) and any terminal set \(T\) of \(o(n)\) sites.
We need a subgraph with \(o(n)\) vertices **and edges**
retaining the connectivity of every surviving pair of
terminals after any at most \(h\) faults. We detail why the
[simultaneous route proof](short_routes.md#from-forests-to-simultaneous-connectivity)
applies under (1) alone, including for unbounded degrees.

First, connecting any \(t\) terminals within their respective
components, even in an arbitrary subgraph, costs at most
\[
                          p_L(G)+2Lt                         \tag{3}
\]
sites for each \(L\ge2\). In each occupied component prune a
spanning tree to its terminals. There are at most \(2t\)
terminals and branching sites together by the leaf count.
The remaining paths number at most \(2t\), by suppressing
degree-two nonterminals in each pruned tree. Count the long
paths by \(p_L\) and the others at \(L-1\) each. Thus the cost
is \(o(n)\) whenever \(t=o(n)\) by (1), first fixing \(L\).

Use the sparse certificate for at most \(h\) **vertex**
deletions in [the same proof](short_routes.md#from-forests-to-simultaneous-connectivity)
with \(c=1+\binom{h+1}{2}\). It takes at most \(c x\) edges
on \(x\) sites. For \(h=0\) a spanning forest suffices.

Start with \(X_0=T\). At stage \(i\), form the auxiliary
graph on \(X_i\) making a clique on the contacts of every
component outside \(X_i\). Retain only its sparse certificate.
For each retained pair choose one witnessing exterior
component and one neighbor of each end inside that component.
Connect the chosen neighbors within the exterior components
by (3). Enlarge \(X_i\) by the sites of this forest. Thus
\(x_i=|X_i|\) satisfies
\[
 x_{i+1}\le p_L(G)+(1+4Lc)x_i \qquad\text{for every } L\ge2.
                                                               \tag{4}
\]
After \(2h+1\) stages the set \(U=X_{2h+1}\) has order \(o(n)\)
by induction. The cutoff \(L\) in (4) can be chosen separately
at every stage. For instance, always take a smallest connecting
forest, so all the bounds hold simultaneously.

The induced graph on \(U\) retains all the requested
connections. Given the faults, at most \(2h\) sites are
faults or endpoints of edge faults. Some difference
\(X_{i+1}\setminus X_i\) therefore misses them all.
A surviving terminal path can be compressed to its visits
to \(X_i\). Its steps outside \(X_i\) give edges of the
auxiliary graph, hence paths in its sparse certificate avoiding
the failed vertices. Every edge of those paths lifts through
the new forest with new internal sites and with every lifting
edge touching a new site. All such lifts survive. This gives
a walk in the induced graph and thus the required connection.

Finally sparsify the induced graph by taking a vertex-fault
certificate, removing its edges and repeating for \(h+1\)
rounds total. Their union has at most \((h+1)c|U|\) edges
and preserves connectivity even for the mixed faults. In
fact one round misses all failed edges. Each surviving edge
omitted from the union was available in that round and can
be bypassed by its certificate avoiding every failed site.
Call this final subgraph \(J(T)\). Its bound is uniform in
terminal sets of the prescribed size by (4).

## Sampling both sides

Take \(s=s_n\to\infty\), restricting to \(s\le n\) as needed.
For each possible participant \(z\) fix one witnessing fault
set \(F_z\), including \(z\), and two components \(A_z,B_z\)
joined by its restoration. Take \(T\) to contain \(T_0\) and
\(\lceil n/s\rceil\) uniformly sampled sites, independently
with replacement. This has size \(o(n)\). Each component of
size at least \(s\) is missed with probability at most
\((1-s/n)^{\lceil n/s\rceil}\le e^{-1}\).
Hence with probability at least \(1-2/e\) we hit both
witness components for \(z\).

On this event choose a sampled or prescribed terminal in
each. They survive, and are connected under the at most
\(h\) faults \(F_z\setminus\{z\}\). Their connection in
\(J(T)\) must use \(z\), since deleting it separates these
terminals even in \(G\) under the other faults. Therefore
\[
 (1-2/e)|D_{k,s}(G)|\le
 \mathbb E[\,|V(J(T))|+|E(J(T))|\,]
 \le(1+(h+1)c)\,\mathbb E|U|=o(n).
\]
No simultaneous success for all witnesses is needed.
Monotonicity in \(s\) gives (2). Equations (3) and (4) also
give a finite bound in terms of packing numbers by starting
at \(x_0\le |T_0|+\lceil n/s\rceil\).

## Scope for the minimum

[Line exclusion](no_lines.md) gives (1) with the two local
tests there through diverging orders and a vanishing fraction
of bivalents. In finite terms, for each \(k\) and \(\eta>0\)
there are a test order, a positive tolerance on the fractions
of bivalents and prescribed sites, and \(s\), for which fewer
than \(\eta n\) sites and edges are participants. Otherwise
take all order thresholds growing and tolerances tending to
zero and use the preceding sequence proof. The conclusion
holds simultaneously for every subgraph of the given graph,
measuring counts relative to the original order, since (3)
uses its packing numbers. Here each subgraph has its own
participant set.

In particular the result applies to a sufficiently large
[one-defect minimum](terminal_comparison.md), with the local
comparison dependencies of line exclusion. These thresholds
are ineffective. The new restriction on unbounded pieces
does not itself bound the order of a possible minimum.
