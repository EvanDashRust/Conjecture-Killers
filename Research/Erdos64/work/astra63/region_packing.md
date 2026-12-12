# Packing dyadics short in the size of the external neighborhood

In any finite simple graph let a nonempty vertex set \(U\) have
size \(m\), with \(h\) distinct external neighbors and \(b\)
sites of ambient degree below three in \(U\). Suppose \(G[U]\)
has treewidth at most three, or is triangle-free of treewidth at
most four. There are absolute \(c>0,C\ge1\) such that if
\(h+b\le cm\) then the edges incident to \(U\) contain
edge-disjoint physical simple dyadic cycles of total length at
least \(cm\), each of length at most \(C\log^8(h+2)\).
Thus there are at least \(cm/(C\log^8(h+2))\) cycles. Logs
are natural.

In particular this proves #64 when deleting a sufficiently small
fixed fraction of the vertices attains either class. The host
can have triangles, unbounded degrees and unbounded treewidth.
A few vertices may account for many incident edges.

## Length in the total order

Take the larger constant \(K\ge1\) from [external expansion](external_vertices.md)
and its [triangle-free extension](triangle_expansion.md).
For \(m>K(h+b)\), those proofs on the incident edges actually
give a dyadic of length at most \(C_0\log^8(m+h+2)\).

Indeed the only potentially long cycles occur in bounding
private links at one dyadic length \(D\le L\).
At sufficiently large fixed average degree,
[Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf)
supplies all even lengths in \([\log^8\ell,\ell]\), with
\(2\max(4,\log^8\ell)\le\ell\). The largest such even length
gives \(\ell\le |Z|+2\) in a simple link graph on \(Z\).
So it has a dyadic of length at most
\(2\max(4,\log^8(|Z|+2))\). Its lift multiplies length by
exactly \(D\), with \(|Z|\le m+h\). Parallel links close at
\(2D\). Choose \(A\) in the link bound at least half the fixed
average degree threshold. Without these short witnesses the
same linear link bounds apply and the remaining argument
uses only cycles of length at most \(L\). This proves the test.

## Cutting down to size

Take \(T=\lceil8K(h+21)\rceil\). Use a binary decomposition
with empty root, bag size at most five, identical bags at joins
and single changes on unary edges. Copy bags and pass through
consecutive intersections to realize this convention. Assign
each vertex to its highest bag, the child of its unique forget
step. Each node receives weight zero or one.

Working up, cut off a connected piece as soon as its remaining
weight reaches \(T\). Each full piece has weight between \(T\)
and \(2T\), by the two child bounds. One residual root piece
may have weight below \(T\). With \(r\) full pieces the quotient
tree has at most \(r\) edges, so at least half the full pieces
have at most four incident quotient edges.

For each such good piece take \(S\) to consist of vertices whose
**entire** occurrence subtree lies inside it. At most 20 assigned
vertices are lost, since each lost vertex occurs in a bag
intersection at a cut. Every neighbor in \(U-S\) of a vertex
of \(S\) also crosses a cut, since it occurs inside by edge
coverage and outside by definition. Thus
\[
             T-20\le |S|\le 2T,\qquad |N_G(S)|\le h+20.
\]
This argument is essential when a site can have many incidences.

If \(m\ge2T\) then \(r\ge m/(4T)\). If \(b\le m/(32K)\),
some good set has at most \(T/(4K)\) deficient vertices by
averaging over disjoint good sets. Its size exceeds
\(K(h+20+T/(4K))\). The short witness test therefore gives
a length at most \(C\log^8(h+2)\) since \(T=O(h+1)\).
For \(m<2T\) apply the test to the whole region if
\(h+b<m/K\). Increasing \(C\) includes \(h=0\).

## Iteration

Take \(c=1/(128K)\). After deleting the edges of such a packing
of total length below \(cm\), the number of deficient sites has
risen by at most twice this length, and the external neighborhood
cannot grow. We still have \(b\le m/(32K)\) and \(h+b<m/K\)
with the new parameters, and the width and triangle hypotheses
persist. Another short cycle exists with length bounded in terms
of the original \(h\). Iterate to obtain the claim.
