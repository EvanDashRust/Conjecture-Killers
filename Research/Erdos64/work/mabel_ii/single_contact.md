# The singly attached triangles alone have positive density

1 January 2027 UTC. A combination of [the two-hole pentagon theorem](../astra63/three_port_holes.md), [bounded-degree linear loss](../astra63/linear_loss.md) and the [rank calculation on triangle sites](triangle_gap.md#1-result-and-abstraction). It strengthens the conclusion about the sum of two types in [pentagon contact loss](../astra63/pentagon_contact_loss.md). The first input uses computer-assisted finite checks. The constant in the second is unevaluated.

Let G be a finite simple subcubic dyadic-free graph. Choose disjoint pentagons and triangles, the entire collection vertex-disjoint. Count a triangle as singly attached if it sends exactly one edge to a chosen pentagon, counting edges to all chosen pentagons together. Keep the induced graph F on the chosen pentagons and **every chosen triangle except those singly attached**. In particular keep triangles having no edge to a chosen pentagon. Then
\[
               b(U)=3|U|-2|E(F[U])|\ge3
                              \quad(\varnothing\ne U\subseteq V(F)),
               \qquad |F|\le C b(V(F)) .                          \tag{1}
\]
In a cubic spanning factor with \(t_1\) singly attached triangles and \(e_{11}\) edges joining two such triangles, this gives
\[
                   n-3t_1\le C(3t_1-2e_{11}),
                    \qquad t_1\ge n/(3+3C).                       \tag{2}
\]
There is no order license. As in the cited results, (2) concerns a spanning factor, not a claim that every cubic graph has one.

## Whole polygons

First take U consisting of whole retained polygons. If it contains a pentagon, apply the socket test of [pentagon contact loss](../astra63/pentagon_contact_loss.md#whole-sites) to the pentagons in U. Direct seams are private pairs. A retained triangle with three edges to them supplies a triple, one with two supplies a pair with both the three- and four-edge choices. A missing socket costs an actual lost incidence in U or goes to a retained triangle with just one edge to the pentagons **in U**. Such a triangle had at least two such edges before restricting to U, so charge one now missing incidence at the triangle. Only one such socket is charged to any one of these triangles. The triangles with zero original contacts are not needed in the socket test. A total deficit at most two would contradict the two-hole theorem.

If U consists of triangles alone, contract them to sites. The resulting graph is simple, subcubic, and has degree deficit exactly \(b(U)\). Two parallel edges would give a square using the appropriate triangle edges. On every cycle of j sites all physical lengths in \([2j,3j]\) are available. If the total degree deficit is at most two, a component of order m has rank \(r\ge m/2\), by \(r=(m-b)/2+1\) for its own deficit b. Remove leaves successively in this component. The rank remains positive and unchanged, and one may take its nonempty 2-core of order at most m. The [first triangle rank bound](triangle_gap.md#1-result-and-abstraction) with zero rigid sites there gives \(3r<m\), a contradiction. Equivalently apply [mixed ports §3](mixed_ports.md#3-a-rank-inequality) with no supplied edges. This is the extra calculation that permits retaining the zero-contact triangles.

## Partial polygons

An incomplete nonempty polygon contributes at least two missing rim incidences. There is no pentagon diagonal because of square exclusion. If the total were at most two, exactly one partial polygon would occur, all its k used sites sending their other edge to a whole polygon. Deleting the partial polygon leaves a nonempty union of whole polygons with deficit k, so \(k\ge3\). Completing the partial polygon now leaves deficit at most \(5-k\le2\) on a union of whole polygons, impossible.

For completeness, a set of full sites in F with at most two exterior neighbors would yield a violation by restoring the neighbors with two or more incidences and omitting the others. Each contact costs at most one. The deficient sites in F number at least three for nonempty F and each has degree two. Complete them to a clique. The resulting graph is 3-connected at order at least four, since a component of the complement of two sites missing that clique would contradict the three-neighbor property. [Linear loss](../astra63/linear_loss.md) gives the second part of (1), including the small case on enlarging C. For a spanning cubic factor the exact number of incidences to the omitted sites is \(3t_1-2e_{11}\), proving (2).
