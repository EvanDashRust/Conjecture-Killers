# Escaping a dyadic endpoint by a second real cycle

1 January 2027 UTC. This finite lemma is one way to avoid a strict proportional gain over doubling. When the available interval is only \([d+o(d),2d-o(d)]\), a lower endpoint close to a power of two is dangerous. Two genuine cycles with an intermediate ratio eliminate that issue. Only the individually chosen cycle will be lifted.

## 1. A weighted graph lemma

Let G be a finite connected simple graph with positive real edge weights. Assume its weighted diameter and each edge weight are at most D. Let C be a simple cycle of price l at least \(10^6D\). There exists a simple cycle of price \(l'\) satisfying
\[
                 \boxed{\tfrac12+10^{-5}\le l'/l\le1-10^{-5}.}    \tag{1}
\]
One can use edges from C and one shortest path in G. In particular no weak ratio comparison for closed walks is needed.

Rescale the circle to length one, so \(D\le10^{-6}\). Give it an orientation and coordinates modulo one starting at one of its vertices u. Choose a vertex v with coordinate between \(1/4\) and \(1/4+D\). Take a shortest u,v path P and split it at every visit to C. A section between visits is either a common edge of C or a proper ear with open part off C. The sections have total cost at most D. Distinct sections have disjoint open parts and can share an end only at a consecutive visit.

Let \(e=10^{-4}\). The span of a section is the shorter circular distance between its ends. If a span lies in \([e,1/2-e]\), the section is an ear. Replace that shorter arc by the ear. The resulting cycle has length between \(1/2+e\) and \(1-e+D\). It is simple. We may assume every span is either below e or above \(1/2-e\), called small and large respectively.

### Two large ears

Map each position x on the circle to
\[
                  f(x)=\operatorname{dist}(x,\tfrac12\mathbb Z)
                        \in[0,1/4].
\]
For consecutive P visits the change in f has absolute value at most e, including for a large ear, since its endpoints are nearly opposite. Use the two closed intervals
\[
                    I_1=[1/32,1/16],\qquad I_2=[3/32,1/8].
\]
Suppose each contains the f-value of the start of a large ear. Their two starts are separated modulo \(1/2\) by a shorter distance \(s\in[1/32,3/16]\). Indeed the representatives on that smaller circle are the two signed values of f. Each other endpoint is within e of the antipode of its own start. Hence all four endpoints are distinct and interlace. Up to rotating the circle and exchanging the two ends of either ear for purposes of reading the order, their coordinates have the pattern
\[
                   0,\ s,\ 1/2,\ 1/2+s
\]
within e per coordinate, by comparing with the two exact antipodal pairs. Use the two real ears and the two opposite longer gaps in this pattern, deleting the two gaps near s. The lift consists of one simple cycle, since each ear joins opposite entries and all four endpoints and both ear interiors are separate. Its cost is between \(1-2s-4e\) and \(1-2s+4e+D\). These bounds imply (1).

### An interval of small steps

Otherwise choose one \(I_j\) containing no such large start. Along P the f-values go from 0 to at least \(1/4-D\). The intervals joining successive values therefore cover the middle half of \(I_j\), of length \(1/64\). Every transition contributing there starts in \(I_j\), hence has small span. Its interval of f-values lies in the image of its shorter C arc by continuity. Since f is 1-Lipschitz on the circle, the union of these arcs has length at least \(1/64\). Remove the common edges of P and C, losing at most D in length.

Among the remaining closed short arcs greedily take a longest, discarding all others meeting it, and repeat. Every discarded arc is contained in the concentric triple of the arc that eliminated it. The disjoint chosen arcs have total length at least \((1/64-D)/3\). Stop the list when the total first reaches \(1/500\), with overshoot at most e. Replace precisely those disjoint arcs by their sections of P. The sections are genuine ears, and the disjoint closed arcs ensure distinct contacts even if the visits of P were out of circular order. Replacing each arc in its original position gives **one** simple cycle, with cost between \(1-1/500-e\) and \(1-1/500+D\). This proves (1).

## 2. A cycle whose doubling interval contains a power

Return to the original price units, taking \(l\ge10\) if the weights are integral. Of the two costs in (1) at least one, say w, has a power of two in
\[
                   [(1+\eta)w,(2-\eta)w],\qquad \eta=10^{-6}.   \tag{2}
\]
If this failed, each cost would lie within relative error \(2\eta\) of some power. Indeed the first power at or above \((1+\eta)w\) is less than \(2(1+\eta)w\), and failure places its half above \((1-\eta/2)w\). The ratio of the two costs could then differ from 1 or \(1/2\) by at most \(5\eta\), or would be outside \((1/2,1)\), violating (1). At integral costs in the large-length application the power is at least four.

A later substitution argument may therefore use a true price interval containing the window in (2) on the selected circuit. This requires **no positive linear signed excess**. The existence of sufficiently many consecutive lengths is still a separate hypothesis. The application to a projected heavy cycle uses just the minimum weights of the actual available links.
