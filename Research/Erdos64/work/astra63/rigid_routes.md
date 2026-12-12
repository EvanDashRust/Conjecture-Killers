# A local obstruction to constant path lengths modulo four

Let \(L\) be a finite simple 2-connected graph without squares,
with distinct vertices \(x,y\). If all simple \(x\)-to-\(y\) paths
have the same length modulo four, **some two distinct bivalent
vertices outside \(\{x,y\}\) have a common neighbor**. Neither
minimality nor an upper degree restriction is needed.

A consequence for attachments is that the bivalents of such a
block cannot all be repaired by edges to one extra vertex in a
square-free graph. This applies even when the extra vertex has
arbitrarily high degree. A repair by a nontrivial attached graph
does not imply such an edge.

## Suppression

Suppose the conclusion fails. Retain the roots and all vertices
of degree at least three, replacing each remaining chain by an
edge of its actual length. There are no loops by 2-connectivity.
Lengths are at most three since three successive suppressed
vertices would have the first and last at distance two. Edges
of length greater than one form a matching by the same hypothesis
at a retained vertex.

There are no parallel edges. Indeed every edge of \(L\) is on an
\(x\)-to-\(y\) path, by two disjoint connections from the roots to
its ends, allowing zero-length connections at coincidences.
Substitution of a parallel chain would preserve simplicity, so
its length agrees modulo four and hence exactly. Equal nonunit
lengths violate the matching condition and equal unit lengths
violate simplicity. Thus at least one nonroot vertex is retained.
Since it has degree at least three there are at least four retained
vertices in all.

Call the resulting simple weighted graph \(M\). Complete it by
the edge \(xy\) if absent. Its completion is 2-connected since
the original was. We obtain a 3-connected graph \(J\) with an edge
\(uv\) as follows.

* If the completion is 3-connected use it with \(uv=xy\).
* Otherwise choose a smallest component \(W\) disjoint from
  \(x,y\) left by deleting any separating pair \(u,v\).
  Such a component exists because the roots are adjacent in
  the completion. Take \(W\) and its links to \(u,v\), adding
  \(uv\) as a single edge. The result has order at least four
  because every site of \(W\) has at least three distinct neighbors.
  It is 2-connected by the previous 2-connectivity and the
  added edge. A separating pair in it would leave a component
  avoiding both \(u,v\), thus a strictly smaller component in the
  original choice. The original pair cannot do so since \(W\)
  is connected.

In either case all \(u\)-to-\(v\) paths avoiding \(uv\) have the same
weighted length modulo four. In the second case choose one
\(x\)-to-\(y\) path in \(M\) using a vertex of \(W\). It crosses
\(W\) from one boundary vertex to the other exactly once. Substitute
any of the proposed paths there. The other edges of \(J\)
retain their weights, the matching restriction, and the absence
of a cycle of weight four. No route here uses an artificial
edge in the original graph.

## A cycle in the completion

Choose a cycle \(C\) in \(J-v\) through \(u\), maximizing the order
of the component \(R\) of \(J-C\) containing \(v\). Such cycles exist
since \(J-v\) is 2-connected. The contacts of \(R\) on \(C\)
include \(u\) and at least two other sites by 3-connectivity.

Every other component off \(C\), and every chord, has all its
contacts within a closed gap between consecutive contacts of
\(R\). Indeed a path through that component, or the chord, could
bypass any open arc between its ends missing \(u\) but containing
a contact of \(R\). This would enlarge \(R\) while retaining
\(u\) on the cycle. For ends including \(u\) either open arc may
be bypassed. For the other ends use their first and last positions
in the linear order obtained by deleting \(u\) from the cycle.

A gap with a nonempty interior would now make its two ends a
separating pair. Thus every vertex of \(C\) sees \(R\). For each
\(i\) on \(C\) other than \(u\), choose a path to \(v\) through
\(R\) and prefix it by either arc from \(u\) to \(i\). Both paths
avoid \(uv\). With distances taken in one fixed cyclic direction,
the congruence gives

\[
                 2d_C(u,i)\equiv w(C)\pmod 4 .
\]

Subtracting at successive vertices shows that every edge of
\(C\) not incident with \(u\) has even weight. Such edges have
weight two and form a matching. Hence \(C\) must be a triangle
of weights one, two, one. Expanding the chains gives a physical
square, a contradiction.
