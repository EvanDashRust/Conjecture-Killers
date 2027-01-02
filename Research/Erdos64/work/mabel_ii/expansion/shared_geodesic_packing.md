# A linear bounded-cycle packing away from every shortest path

2 January 2027 UTC. The [geodesic forest calculation](shared_geodesic_core.md) survives deletion of arbitrary further vertices with **no charge for their degrees**. Thus one genuine shortest path, even if selected to meet very many cycles, leaves a linear feedback vertex requirement. A separate layer argument then gives linear packing at a fixed bounded cycle length.

## 1. Further vertex deletion

Take G finite simple dyadic-free on n vertices and a genuine shortest path Q in G. Count \(z_Q\) sites of Q below degree three and \(z_0\) off Q in G, \(z=z_Q+z_0\). Let Y be any y vertices off Q. Write r for the binary cycle rank of
\[
                         H=G-(V(Q)\cup Y).
\]
Use a constant c bounding the edge-to-vertex ratio of every simple dyadic-free projection on a subset of the sites. The [common-order argument](radial_cut_power.md#2-a-family-induction) permits \(c=8\) for hosts of order at most \(2N\). Indeed when \(N\ge 11\), every pair of five almost equal classes has strict order and hence is 2-degenerate. For smaller N one can use the same argument as soon as \(2\lceil2N/5\rceil<N\), and otherwise use simplicity at order at most 17. More explicitly \(N=9,10\) meet the pair test, and \(N\le8\) uses simplicity. With no order guard, take the absolute c of [marked girth density §4](../../astra63/marked_girth_density.md#4-passing-to-arbitrary-degrees) as an additional input.

The finite bound is
\[
\boxed{ n\le108108(2r+z_0)+4z_Q+(2501928c+9)y .}               \tag{1}
\]
For example at \(n\le2N\), every feedback vertex set off Q has at least
\[
                        \frac{n-108108z}{20015433}
\]
vertices. One may choose Y after choosing Q. The path must be shortest **before** the deletion. Edges at Y might otherwise have no relation to the positions on Q.

### A forest with arbitrary labels

Let F be an ordinary forest accompanied by incidences to an arbitrary set of t actual labels in a dyadic-free host of the stated projection type. Let b sites in F have degree below three counting those incidences. Then
\[
                              |F|\le6b+9ct.                    \tag{2}
\]
Each site of ordinary degree zero or one with full degree after restoring labels gives a two-edge path through that site between two different labels. All these paths have disjoint open parts. At one fixed power their projection is simple and dyadic-free. Repeated endpoints at both ends give a cycle at the doubled power, and a projected simple dyadic cycle lifts by the common multiplier. Thus there are at most ct such sites.

Mark the b losses and all ordinary vertices of forest degree different from two. By the leaf count at most \(2(b+ct)\) vertices are marked. The remaining degree-two runs number at most the mark count. Partition each run into successive triples of sites, leaving at most two per run. At the first and last sites of each triple take one real incidence to a label. A common label gives a square. Otherwise the triple supplies a genuine four-edge path with private interior. Projecting this second price separately gives at most ct triples, proving (2).

### Charging all sites touched by Y

Set \(m=2r+z_0\). Delete r edges of H to obtain a spanning forest. Record all their endpoints and the original off-Q losses as marks, using at most m sites of H. For every component of G meeting Q take the integer potential \(\phi\) equal to distance from its first site on Q in the Q ordering, thus from \(q_0\). Set it constant zero on components missing Q. It is 1-Lipschitz on every edge and gives Q its true coordinates.

For \(h\ge1\) let \(W_h\) consist of vertices of H whose potential differs by at most h from that of some vertex in Y. All vertices of H adjacent to Y lie in \(W_1\). On the induced forest on \(W_h\), retain actual incidences to Y and Q. At \(h\ge2\) every unmarked vertex of \(W_{h-1}\) remains full. All the Q labels used have coordinates within \(h+1\) of a Y potential. The **distinct** labels, including Y, therefore number at most \((2h+4)y\). With \(w_h=|W_h|\), (2) implies
\[
             w_h\le6(m+w_h-w_{h-1})+9c(2h+4)y ,
             \qquad
             w_{h-1}\le\tfrac56 w_h+m+\tfrac{3c}2(2h+4)y.
\]
Since \(w_h\le n\), geometric summation from \(h=2\) gives \(w_1\le6m+162cy\). No metric expansion of a ball was used. The recurrence pays only for vertices on the current potential layer.

In the graph \(G-Y\) the path Q is still shortest. Its new low sites number at most \(z_Q+2y\) on Q, since a site sees at most two Q neighbors by the square and distance tests. The ordinary low count is at most \(z_0+w_1\) elsewhere. The [full order bound](shared_geodesic_core.md#1-bounds) thus yields
\[
              n-y\le15444(m+w_1)+4(z_Q+2y),
\]
which is (1).

## 2. Bounded-length packing without a maximum degree

Use the absolute c above and the additional [short-cycle hitting bound](../../astra63/marked_girth_density.md#1-results) of Astra, including its finite dependencies. Its constants \(C\ge1\) and \(g_0\) mean that whenever X meets every cycle of length at most \(g_0\) in a simple dyadic-free graph J, one has
\[
                           |J|\le C(|X|+z_J)
\]
for the true low count in J. The following transfer allows the whole geodesic **for free**.

Let
\[
       C_1=\max(108108,2501928c+9),\quad
       K=\max(C_1,2C),\quad
       L=\lceil4K\rceil,\quad D=\lceil\max(g_0,2CL)\rceil .
\]
If Y meets all cycles of length at most D in \(G-V(Q)\), then
\[
                                \boxed{n\le2K(y+z).}            \tag{3}
\]
In particular the shortest path is allowed to be arbitrarily long and encounter an arbitrary number of bounded cycles. A maximal vertex-disjoint packing of cycles of length at most D **avoiding Q** has at least
\[
                               \frac{n/(2K)-z}{D}
\]
members, since its physical vertex union is a hitting set. These are ordinary simple cycles of allowed lengths. The moving quantities n and d have no effect on D.

To prove (3), split G by its integer potential into strips of L consecutive levels. Delete only edges crossing between strips. Choose the residue of the strip boundaries so the total low count after the cuts is at most \(z+2n/L\). Indeed each vertex can lose an incidence for at most two residues, regardless of multiplicity. For a strip S use its induced graph and write \(z_S,y_S\) for its low count and Y count. The part \(Q_S\) of Q inside it is either empty or a genuine shortest path in the strip of at most L vertices.

If \(|S|\le D\) and \(Q_S\) is nonempty, deleting \(Q_S\) and \(Y\cap S\) leaves a forest. Hence \(|S|\le C_1(z_S+y_S)\) by (1). If \(Q_S\) is empty use the original short-cycle hitting bound with \(X=Y\cap S\). In the remaining case \(|S|> D\) use it with \(X=V(Q_S)\cup(Y\cap S)\), giving
\[
                        |S|\le C(z_S+y_S)+CL
                              \le C(z_S+y_S)+|S|/2 .
\]
The strip orders therefore sum to at most \(K(z+y+2n/L)\). Absorb the last term to get (3).

The packing conclusion is order-free with the stated order-free inputs. At an actual minimum it supplies a linear family of short disjoint cycles outside any chosen shortest path. It does not give a way to thread the choices on many such cycles into one common simple circuit. No expansion bound is assumed or proved in this step.

[Finite arithmetic and graph tests](shared_geodesic_packing_check.py) and [receipt](shared_geodesic_packing_check.txt) cover labelled forests, layer recurrences, strip residues and the coefficient computations. The separate [80-state check](shared_geodesic_check.py) supplies the finite geometric input.
