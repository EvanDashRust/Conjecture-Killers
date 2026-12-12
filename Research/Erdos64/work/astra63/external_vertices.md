# Expansion into distinct external vertices at treewidth three

**Claim.** There is an absolute \(K\) such that the following holds
in every finite simple dyadic-free graph \(G\). Let \(U\) be any
vertex set inducing treewidth at most three. Write \(N(U)\) for its
neighbors **outside** it. With degrees in \(G\), put
\(b=|\{u\in U:\deg_G(u)<3\}|\). Then
\[
                     |U|\le K(|N(U)|+b).
\]
No degree bound, connectivity, triangle or embedding assumption on the
ambient graph is made. In particular a counterexample to #64 would
require **linearly many vertex deletions** to get down to treewidth
three, even when the deleted vertices have unbounded degrees.

## A bounded-length lemma with one merged vertex

Use the [special-set inequality](width_structure.md#computing-packing-constants)
at treewidth four with constants \(L,C\), increasing \(L\) to at least
32 and \(C\) to at least one. We use also the finite ordinary
treewidth-four theorem through 32 and its two-boundary ring consequence
from that proof.

Let \(F\) have treewidth at most three. Add a new vertex \(z\) adjacent
to any subset of its vertices to obtain \(J\), and suppose \(J\)
avoids dyadics through \(L\). Let \(E\) be the set of ordinary vertices
of degree below three in \(J\). We claim
\[
                     |V(J)|\le C(|E|+4).
\]

Indeed \(J\) has treewidth at most four by adding \(z\) to every bag.
After deleting at most two vertices, suppose a component \(S\)
misses \(E\cup\{z\}\). Its vertices all have degree at least three
before deletion and it has at most two external neighbors in \(J\).
Take the graph of its incident edges. If \(z\) is among these neighbors,
one may complete the boundary to a clique in width four by using the
ubiquitous \(z\). If it is absent, the graph before completion has
width at most three, and a single additional edge costs at most one
more slot, by adding an endpoint to every bag.

To apply the two-boundary result, first remove any boundary leaves.
If both removals hit the same interior site and it is now a leaf,
remove that leaf as well. The remainder is nonempty, since a single
interior site could never have had degree three, and the latter
leaf can have only one neighbor, initially of degree at least three
unless it is a retained boundary vertex. Equivalently, the sum
of positive deficits from degree three is at most two after stripping
the boundary leaves and decreases whenever a leaf is removed.
This rules out an isolated vertex. There are at most two bivalents.
If two remain, each is either a retained boundary site or the
neighbor of a stripped boundary leaf. Their completing edge is a
minor of the completed graph above, by contracting the stripped
pendant edges. The ring argument therefore gives a physical cycle
of length 4, 8, 16 or 32 in \(J\), a contradiction.

Thus \(E\cup\{z\}\) meets every component after up to two deletions.
Pad to at least four special sites if necessary. The special-set
inequality proves the claim, with orders below four automatic.

## Recovering the real endpoints

Use a constant \(A\ge2\) such that every simple dyadic-free graph
of order \(m\) has at most \(Am\) edges. This follows from
[Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf).
For sufficiently large average degree their interval of even lengths
from \(\log^8\ell\) to \(\ell\) contains a power of two at least four,
since \(\ell\ge d/(10\log^{12}d)\) tends to infinity. The source PDF
checked on December 12 has SHA-256
`65fdb3bec5a09a13300d7e7c71e918a1b6f7c057ae37b45a86faf00ae9f7663c`.
For a globally least counterexample only, the link count below
uses \(A=2\) without this external result, since the smaller link
graph would otherwise have a nonempty 3-core. Its order is smaller
whenever there are any ordinary interior vertices.

Choose some additional hubs \(Y\subseteq U\). Write
\(Z=N(U)\cup Y\), \(W=U\setminus Y\).
For each power \(D=2,4,8,\ldots\le L\) take a maximal collection of
simple length-\(D\) paths between different members of \(Z\), with
pairwise disjoint interiors in \(W\). Paths in this collection
may share hub endpoints. A parallel pair makes a physical simple
cycle of length \(2D\), forbidden. Thus these links form a simple
graph on \(Z\). A simple dyadic cycle in that graph would lift
to one in \(G\) because the interiors are private and all lengths
are the **same** power of two. Hence there are at most \(A|Z|\)
paths for this length. For the union \(X\) of all their interiors
we have
\[
              |X|\le P |Z|,\qquad P=2AL.
\]
By maximality every such path meets \(X\). In particular every
vertex of \(W-X\) has at most one neighbor in \(Z\).

Use the preceding lemma with \(F=G[W-X]\) and join \(z\) exactly to
the vertices having a neighbor in \(Z\). A short dyadic through
\(z\) would use two distinct ordinary neighbors. Restoring the two
spokes gives a physical cycle of the same length if the hub is
the same, and a link avoiding \(X\) if they are distinct. The
first is impossible in \(G\), the second by maximality. All other
cycles are unchanged.

## Paying for vertices removed on the links

Put \(m=|U|\), \(h=|N(U)|\). If \(m>0\) we have \(h+b\ge1\)
already by the ordinary treewidth-four theorem. Choose \(Y\) to
be the sites of degree greater than \(t\) **inside** \(G[U]\).
Every vertex of \(X\) has at most \(t\) neighbors there. All
ordinary incidences in the merged graph are preserved except
those to \(X\). So \(|E|\le b+t|X|\). This gives for \(t\ge1\)
\[
  m\le |Y|+P(h+|Y|)+C(b+tP(h+|Y|)+4)
    \le Rt(h+|Y|)+C(b+4),\qquad R=1+(1+C)P.
\]
Take an integer \(J_0\ge24R\) and consider the \(J_0\) choices
\(t=2^j\) with \(0\le j<J_0\).
Summing \(t|Y|\) over the choices gives at most twice the internal
degree sum, at most \(12m\) by 3-degeneracy. For some choice
\(Rt|Y|\le m/2\). Rearranging gives the asserted inequality with,
for instance, \(K=2(R2^{J_0}+5C)\). The constants are large.
The proof yields no numerical threshold beyond the finite inputs.

## Scope of the reduction

Only cycles using edges incident to \(U\) were needed. Consequently
if the inequality fails in an arbitrary graph, the subgraph of
edges incident to \(U\) already has a dyadic. At minimum degree
three, taking \(U\) to be the remainder after deleting \(h\) vertices
to reach treewidth three gives \(|V(G)|\le(K+1)h\) under dyadic
exclusion. This applies to arbitrary degrees and all orders.

External expansion on low-treewidth sets need not give expansion
on large sets of higher treewidth. No contradiction at unrestricted
treewidth follows. The lifting step uses exclusion at **all**
dyadic lengths. A single fixed cutoff would not justify the
sparsity of the graphs on \(Z\).
