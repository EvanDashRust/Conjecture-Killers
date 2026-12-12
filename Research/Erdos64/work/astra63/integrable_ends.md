# Uniformly integrable degrees and the number of ends

This uses the written [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
with its **absolute** bivalent tolerance \(\epsilon>0\),
and the hereditary linear edge bound from
[Liu and Montgomery](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf).
It does not use a degree cap in the input or a routing
argument in an ambient 3-connected graph.

**Theorem.** Let \(G_i\) be 2-connected finite simple
dyadic-free graphs. Let \(U_i\subseteq V(G_i)\) have
\(n=|U_i|\to\infty\). Assume

* only \(o(n)\) vertices in \(U_i\) are bivalent in \(G_i\)
  or have neighbors outside \(U_i\),
* the degrees **within** \(G_i[U_i]\) are uniformly
  integrable at a uniform vertex. That is, the limsup
  of the normalized degree sum above \(D\) tends to
  zero as \(D\to\infty\).

Then the induced sequence is hyperfinite. For any
\(\eta>0\), at most \(\eta n\) edge deletions suffice
to leave components of order bounded independently of
\(i\). Every local weak limit at uniform vertices in
these induced graphs has almost surely at most two ends.

## Splitting and counting contacts in blocks

Write \(C\) for a fixed constant such that every subgraph
has at most \(C\) times as many edges as vertices.
For any small \(t>0\), delete at most \(tn\) edges to
bound degrees by a fixed \(D\), by uniform integrability.
In the remaining graph split recursively across cuts
with fewer than \(a s/\log^2(2s)\) edges for smaller
side \(s\), taking \(a>0\) small enough that all splits
together cost at most another \(tn\). Indeed each vertex
pays at most \(a(\log 2)^{-2}\sum_{j\ge1}j^{-2}\) under
uniform charging to the smaller side, since its charging
sizes at least halve. Split disconnected parts as well.

Mark as damaged the initially exceptional vertices and
the endpoints of all deleted edges. Their number \(d\)
is at most \(4tn+o(n)\). Every final connected component
\(W\) has the stated cut profile. Each 2-connected block
\(P\) in it inherits that profile up to an absolute
constant. Indeed each component outside the block attaches
at exactly one vertex of the block, all edges of \(W\)
between its vertices are in the block, and a cut extends
by assigning all attachments to their base sides. The
smaller side cannot shrink and the crossing count stays
the same. Use
\(\inf_{v\ge s}v/\log^2(2v)\ge c_0s/\log^2(2s)\)
for an absolute \(c_0>0\).

Represent the blocks in \(W\) by stars and bridges
by ordinary edges. This incidence graph is a tree.
In it, at a block center of degree \(s\), exactly
the private corners are neighboring leaves. Every
nonprivate corner leads into a component after deletion
of the center containing damage. Otherwise the sites
beyond that corner, nonempty by nonprivacy, would have
no way in \(G_i\) to reach any other corner of \(P\)
after deleting the first corner. This contradicts
2-connectivity of the ambient graph.

Fix \(M\) large enough that the expander theorem
applies to every block of order at least \(M\), and
take \(M\ge4/\epsilon\). Let \(L\) count these large
blocks over all final parts. Their total number of
nonprivate corners, with multiplicity, is at most
\(2L+d\). In each tree take the minimal subtree spanning
the damaged vertices and all large centers, omitting
empty trees. At each large center this subtree includes
every direction to a nonprivate corner. The sum there
of degree minus two is at most the number of damaged
vertices, since leaves other than large centers must
be damaged. A singleton satisfies the same inequality.

A private corner of degree two is damaged and can
be charged only once. Thus writing \(S\) for the sum
of the large block orders, the expander theorem and
dyadic exclusion give
\[
                  \epsilon S\le 2L+2d,\qquad S\le4d/\epsilon .
\]
Delete all edges in these blocks at cost at most \(CS\).
Here using \(C\) instead of the degree bound is important,
since \(D\) was chosen after \(t\).

The remaining components have blocks of order below
\(M\) and degree bound \(D\). In each incidence tree put
weight one on physical vertices only. Root the tree
and, while possible, choose a deepest vertex whose
current descendant subtree including itself has weight
at least an integer \(R\). Cut that subtree off
and remove its root from further consideration. It
costs one selected vertex per at least \(R\) physical
vertices. All remaining pieces of the tree after
deleting selected vertices have weight below \(R\),
by the choice of deepest vertex. Delete physical edges
incident to selected physical vertices, and all edges
of blocks at selected centers. This costs at most
\((D+CM)n/R\). Each surviving physical component is
isolated or lies in one of the remaining tree pieces,
since each retained edge has its incidence connection
there. Choose \(t\) small in terms of \(\eta,C,\epsilon\),
then \(R\) large after \(D,M\). This proves hyperfiniteness.
Finitely many early indices can be absorbed into the
component size bound.

## Counting separations into at least three infinite sides

For clarity we give the end deduction. Suppose a uniform
root limit has at least three ends with positive probability.
Then at some fixed radius \(h\) the closed ball about the
root separates at least three infinite components with
positive probability. Indeed a finite separating set can
be enlarged to such a ball, since an infinite connected
locally finite graph still has an infinite component after
any finite deletion.

Choose an integer \(K\) so that the same event together
with the radius-\(2h\) ball having size at most \(K\)
has probability \(\xi>0\). Choose \(\eta\) sufficiently
small that \(2\eta<\xi/(2K)\), and take the hyperfinite
cuts. Keep cut edges flagged in the local convergence,
passing to a further subsequence. The physical limit
is unchanged. Its components using only uncut edges
have bounded size, and its expected cut degree is at
most \(2\eta\). The probability of being within distance
\(h\) of a cut edge endpoint with
radius-\(2h\) root ball of size at most \(K\) is below \(\xi/2\) for small
enough \(\eta\), uniformly. For example restrict the
root ball of radius \(2h\) to size \(K\). Each affected
such root in the finite graph can be charged to a cut
endpoint within distance \(h\), which can be charged by
at most \(K\) such roots since all are within distance
\(2h\) of any one of them. Thus we can use the bound
\(2K\eta\) on this restricted event.

Call the remaining successful balls clean. Give all
vertices independent continuous labels and retain a
clean center only when it has the smallest label in
its radius-\(2h\) ball. The retained closed balls of
radius \(h\) are disjoint and the probability of a
retained root is at least \(\xi/(2K)\).

In each finite uncut component contract each retained
ball there. Each resulting center separates at least
three groups of cut endpoints in that component. From
each of three infinite sides follow a path out from
the ball until first meeting a cut edge, possible
since the uncut component is finite. Its near end is
in that side, by cleanliness. A path between these
ends avoiding the ball, even after contracting other
disjoint connected balls, would contradict separation.
In a spanning tree pruned to the cut endpoints each
center must therefore have degree at least three.
Their number is at most the number of cut endpoints,
also when there are no such centers.

Average this inequality using mass transport within
each finite component, sending the indicator at each
vertex uniformly over the component. Unimodularity
holds with the cut flags by the same local convergence
argument and with labels by integration. Thus the
retained root probability is at most \(2\eta\), a
contradiction.
