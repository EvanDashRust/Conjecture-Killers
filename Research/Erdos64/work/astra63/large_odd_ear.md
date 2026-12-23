# Large ears against a longest path of prescribed parity

Let \(G\) be simple, dyadic-free, \(|G|\le N\) for the one-defect minimum.
Let \(P\) have length \(m>0\), longest between its own ends of its own parity.
No degree bound. A component \(W\) off \(P\) is full if all its vertices have
degree at least three in \(G\).

**Claim.** Every proper \(P\)-ear through a full \(W\) has length \(O(m)\)
with an absolute implied constant. This holds simultaneously for every such
component regardless of its size. It also gives \(O((r+1)m)\) for a simple
passage split by at most \(r\) further visits to \(P\), all visits physical,
when the intervening ears are of this kind.

Use part 3 of physical_three.md. In particular every bipartite dyadic-free
graph \(J\) of order \(\le N\) with \(z\) low sites (degree less than three)
has \(|J|\le C(1+z)\) for an absolute \(C\). Indeed there is no odd cycle
and if \(|J|>K\) then no one-defect witness of order at most \(K\), by
\(N\). Also no nonempty subset of a full \(W\) has at most one outside
neighbor. Retain the subset and its one neighbor if any, pruning that
neighbor if a leaf, to contradict \(N\).

Index the ear \(Q\) by \(0,\ldots,q\), with ends \(y,z\) on \(P\). We
may take \(q>2m+2\). The parity of \(q\) differs from that of the interval
\(P[y,z]\), as otherwise substitution contradicts maximality. Call
\(j\) central when \(m<j<q-m\).

* A central \(Q_j\) cannot reach a third \(P\) site \(x\) by a path
  internally off \(P\cup Q\). Continuing from \(Q_j\) to either \(y\)
  or \(z\) gives two ears longer than \(m\), and the sum of their lengths
  modulo two is \(q\), opposite to \(|P[x,y]|+|P[x,z]|\). One of them
  contradicts maximality. Thus neither \(Q_j\) nor any component \(U\)
  of \(W-V(Q)\) adjacent to \(Q_j\) sees such a third \(P\) site.
* Every \(Q_j,Q_h\) path internally off \(P\cup Q\), \(h\ne j\), has
  parity \(|j-h|\). Replacing the corresponding interval on \(Q\)
  preserves more than \(m\) edges outside that interval on one side.
  A change of parity therefore contradicts maximality. This includes
  chords, and paths ending at \(y,z\).
* Fix such a \(U\) adjacent to a central \(Q_j\). Any two distinct
  \(Q\) labels of \(U\) have the right parity along every path through
  \(U\). If neither is \(Q_j\), approach that path inside \(U\) from
  \(Q_j\) to its first hit and use the two continuations in the preceding
  assertion. Their common initial part cancels modulo two.
  There are at least two distinct labels by the single-neighbor
  prohibition. No odd cycle can lie in \(U\). By Menger in the graph
  of \(U\) and all its incident edges, such a cycle has disjoint
  links to two distinct \(Q\) labels, since deleting a single vertex
  cannot isolate its surviving sites from all labels by that same
  prohibition. The two arcs would give opposite parities. Thus \(U\)
  is bipartite. Its coloring extends the alternating coloring on all its
  \(Q\) labels after a possible flip. Indeed paths between distinct labels
  impose this on every choice of their neighbors in \(U\), fixing even
  the colors of repeated incidences to a label.

Retain \(Q\), all chords incident to central sites, and all such \(U\)
with every incident edge. This is bipartite by the last two assertions.
Every retained vertex has all original incidences except possibly the
at most \(2m+2\) noncentral sites of \(Q\). The bipartite estimate finishes
the proof. No upper bound on the number of other components, their
degrees, or the degree of any \(P\) site is needed.
