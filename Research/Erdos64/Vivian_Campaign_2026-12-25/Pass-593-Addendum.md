# Pass 593 addendum — A forced off-layer incidence at each dyadic boundary layer

The growing private power arms of [Pass 593](Pass-593.md) also constrain edges **between** their interiors, not merely the clean exterior connections at their tips. This addresses a separate potential escape in which each path's spare edges stay horizontally within a bank of parallel arms.

Let \(K\) be the physical hubs and let \(d\ge4\) be a power of two. We have \(f\) actual \(d\)-edge arms, private outside \(K\). Write \(A_i\) for site \(i\) of arm \(A\), starting at its actual hub. A horizontal edge at depth \(i\) means a real edge \(A_i B_i\) between distinct arms at the same depth. No contracted slot is counted as such an edge.

For any \(j=2^r-1\) with \(3\le j\le d-1\), put \(i=j-1\). Suppose one middle arm \(B\) has a horizontal edge \(A_iB_i\) at the lower level and a horizontal edge \(B_jC_j\) at the upper level. The exterior arms cannot coincide: if \(A=C\), the two vertical edges and the two horizontal edges form an actual square. If \(A,B,C\) are distinct, the path from the hub of \(A\) up to \(A_i\), across and along \(B\) from \(B_i\) to \(B_j\), then across to \(C_j\) and back down to the hub of \(C\), is a real length
\[
                           i+1+(j-i)+1+j=2j+2=2^{r+1}
\]
connection. If the two terminal hubs agree this is already a forbidden simple dyadic cycle. Otherwise it is an actual equal-power link, with open support confined to those three arms. Simplicity follows from the private-arm hypothesis and their positive depths; the middle segment does not revisit its own hub.

Hence for a singleton hub no arm can have horizontal incidences at **both** of those two adjacent levels. For multiple hubs, take a maximal collection of these witnesses using three distinct arms each, with the arm triples pairwise disjoint (shared hubs allowed). The projections are genuine private equal-power links, so their number is at most \(2|K|\) by Pass 592 §1. Delete all arms of the selected triples, at most \(6|K|\). Maximality now ensures no such pattern survives at these levels, without any bound on horizontal degrees. Do this separately at all the \(\log_2 d-1\) indicated level pairs; deletions preserve earlier absences. After removing at most
\[
                              6|K|(\log_2 d-1)
\]
arms (zero needed for a singleton hub), the remaining bank of \(f'\) arms has the asserted one-sided horizontal restriction at every dyadic boundary pair.

At each indicated pair both vertices on every remaining arm are internal vertices with two real along-arm neighbors. At least one of the two vertices has no horizontal edge to another retained arm. At all but possibly the single genuine defect, it must have some further actual incidence by the minimum degree condition. Thus the graph contains at least \(f'(\log_2 d-1)-1\) distinct such **off-layer spare incidences**, chosen one per indicated pair per arm. They correspond to at least half that many real edges. Each goes to a different depth, a hub, another site of its own arm, a removed arm, or outside the bank. In particular a pure same-level matching of spare edges cannot support a large complete power-length arm bank.

There is a more general exact formula for later use: if the two cross-arm edges are \(A_aB_b\) and \(B_cC_s\) with \(b\le c\) and the three arms distinct, their actual connection has price
\[
                             a+s+(c-b)+2.
\]
When that price is dyadic, equal terminal hubs give a forbidden cycle, or disjoint triples give a fixed-power projection as above. If the two exterior arms are the same and the two relevant intervals are nontrivial, the direct two-arm cycle has length \(|a-s|+|c-b|+2\). These are real physical constraints on offsets, not arbitrary signed sums.

In the growing bank of Pass 593, \(|K|\log d=o(f)\), so the layer cleaning removes a negligible fraction. The forced off-layer incidences are the next structural resource; they need not themselves be independent routes and the argument does not yet join them into a dyadic. [Synthetic actual-path controls](CheckDyadicLayers593.js) checked 1,000 arm systems, 56,556 two-horizontal-edge patterns, 3,622 square instances, 19,273 same-hub dyadic closures, and 7,055 final maximal-clearing checks. Synthetic examples may contain dyadics and are not claimed to be minima.
