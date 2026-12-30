# Scaled two-defect path sets at every pair of bare ports

30 December 2026 UTC. The projection can retain an entire two-terminal system, with at most three steps of fixed overhead at the marked pairs of a thin layer. The resulting offset tests use the order bound N and the absence of **all** physical dyadics. The [large-girth examples](four_loss_chain.md) satisfy the local selection restrictions without providing that last input.

## 1. Single pairs

Let W be bipartite, dyadic-free, of minimum degree at least two, with four bivalents and order at most the one-defect minimum N. Let f and t be two **nonadjacent** bivalents. Put \(\epsilon=0\) for equal colors and 1 for opposite colors. Write A for the side of f, B for the other side, \(a=|A|,\ b=|B|\).

There are a simple dyadic-free graph Q of order u with two bivalent terminals and all other vertices full, and an integer \(l\in\{0,1\}\), with
\[
 \begin{split}
     &u\le a-l,\qquad 3u\le 2b+2-2(\epsilon+l),\\
     &c=\epsilon+2l,\qquad 2P+c\subseteq \mathcal L_W(f,t).        \tag{1}
 \end{split}
\]
Here P consists of **all** simple terminal path lengths of Q. The notation \(2P\) in (1) means pointwise multiplication by two. Every length in (1) has an actual physical lift.

Use the [one-incidence response](identified_four_response.md#1-one-external-incidence) at t with f free. For equal colors t uses two internal contacts. For opposite colors t is a middle with one selected internal contact. Remove this unmatched incidence in the latter case, retaining the branch v it met as the new terminal. Since f and t are nonadjacent, \(v\ne f\). In the equal-color case simply put \(v=t\).

Pair the used incidences through each remaining middle. The result is simple and dyadic-free by square exclusion and exact doubling. Before pruning it is nonempty: v retains at least two edges. Only v and f can be low. Neither can be full or absent, by the one-free comparison after possible leaf removal, so v has degree two and f has degree one or two. If f is a leaf, delete it and set \(l=1\). Its neighbor must be cubic and different from v. Otherwise there would be at most one deficit after removing another leaf if necessary, contrary to the one-defect order comparison. There is a full vertex before this pruning since v has two neighbors and the projection is simple. The neighbor of f becomes the other terminal. For \(d(f)=2\) keep both terminals and set \(l=0\).

The remaining graph Q has at most \(b-\epsilon-l\) edges, giving (1) by the degree sum. Expand each path by the distinct physical middles assigned to its edges. If f was pruned, restore its leaf edge by its private two-step path. For opposite colors restore the single contact from v to t. None of these sites conflicts with the expanded terminal path. This gives precisely the declared overhead.

If one can activate the two external bits at f and t with **no** low branch in this orientation, one can take \(l=0\) by dropping the external bit at f. Conversely, a response with \(l=0\) gives just such a full selection. Thus a pair closed to full selection in this orientation in the sense of [the incidence controls](four_loss_chain.md#1-responses-at-a-pair-of-ports) uses \(l=1\).

### One adjacent pair

For adjacent f and t let \(f',t'\) be their other neighbors and delete f,t. The resulting graph is still bipartite with total deficit at most four. It has more than one edge, for example by the high sites forced in [the rainbow comparison](capacity_rainbow.md). The [four-deficit bound and pruning](capacity_shores.md#physical-scope-and-degree-slack) give exactly four bivalents and no lower degree. The two neighbors therefore are bivalent. They are distinct by bipartiteness and nonadjacent by square exclusion. Applying (1) there and restoring the two end edges gives a path menu of the same form with an extra two steps, in addition to the original unit edge. The two deleted marks of a simple rigid skeleton cannot themselves be such adjacent pairs in its bare graph.

## 2. What a single donor forces

For powers in this paragraph allow two. There exist, possibly at different powers, three elements of P of the forms
\[
                              D_0,\qquad D_1-1,\qquad D_2-2,
                   \qquad D_2\ge4 .                               \tag{2}
\]
For the first, use a common neighbor if present, or identify the terminals. If adjacent, discard the resulting loop. The degree of the merged site is at least two, and any forced dyadic switches from one original terminal to the other. For the second, use the existing edge or add it. For the third, join the two terminals through a fresh bivalent. All these comparisons are below N, since \(u+1\le a+1<a+b\le N\).

Consequently every nonadjacent pair of like color in W has a power and a power minus two among its actual lengths. Every nonadjacent pair of unlike colors has **both a power minus one and a power plus one**. In the latter case the minus-one witness has power at least four by nonadjacency. More precisely the three forms in W are
\[
                      2D_0+c,\qquad 2D_1+c-2,\qquad 2D_2+c-4.
\]
A closed pair in particular has a power plus two at like color or a power plus three at unlike colors. The powers used in the last display are the actual doubled powers from (2).

## 3. Two or more projected donors

For each of \(s\ge2\) choices take data as in (1), with path set \(A_i=\mathcal L_{W_i}(f_i,t_i)\), donor set \(P_i\), order \(u_i\), and overhead \(c_i\). The following is a sumset statement, so for this purpose the graphs and even the pairs may be repeated. Suppose \(\sum_i u_i+1<N\). Then
\[
             A_1+\cdots+A_s+t\quad\text{contains a power at least four}
\]
for **each integer** t satisfying
\[
                   \sum_i c_i+t\in\{0,2,4,\ldots,2s+2\}.          \tag{3}
\]
Indeed take disjoint copies of the projected donors and use [the folded-spacer comparison](folded_spacers.md#four-exact-offsets) with total offset \((\sum_i c_i+t)/2\). It gives a power in the sum of their P sets with that offset. Even the possible answer two at zero doubles to four. Now use (1).

If the selected W's occupy disjoint pieces of one simple circuit in a physical graph, with connectors of total length t, (3) forces a dyadic there whenever the chosen passages use disjoint interiors and the successive identifications preserve distinct joints. For two pieces sharing a single port this permits a zero connector. For overlapping copies not known to have simultaneous physical lifts the conclusion is only numerical.

For two choices on the **same** W of order n the order assumption in (3) is automatic. Indeed \(a,b\le(n+1)/2\) by capacity, so \(3u_i\le n+3\), and \(2(n+3)/3+1<n\) since \(n\ge10\). The latter follows from a high site on each side, minimum degree two and square exclusion: four neighbors of a high site need four distinct further neighbors besides that high site. Three choices on the same W are allowed if \(n+4<N\). This holds at the [actual thin junction with a single raw child](half_linear_prices.md#6-the-only-possible-parity-change): the parent contains W and the child, sharing only the identified port. The child has order at least five, since two bivalents and all other sites full on four or fewer sites are impossible in a dyadic-free simple 2-connected graph. On four sites the candidate with degrees \(2,2,3,3\) contains a square.

## 4. Consequences for physical joins

Consider two disjoint bare layers or two with a single shared vertex, each providing its marked pair. Assume the actual union with connecting tracks is below N. For a circuit using both pairs joined by two paths disjoint except at their respective ends, (3) forbids the following total connector lengths, with zero allowed when it represents valid identifications.
\[
\begin{array}{c|c|l}
 \epsilon_1+\epsilon_2 & l_1+l_2 &\text{forbidden nonnegative totals}\\\hline
 0&0&0,2,4,6\\
 0&1&0,2,4\\
 0&2&0,2\\
 1&0&1,3,5\\
 1&1&1,3\\
 1&2&1\\
 2&0&0,2,4\\
 2&1&0,2\\
 2&2&0
\end{array}
\]
The orders fit since the donor copies each use at most \((n_i+3)/3\) vertices. In particular two unit seams between two same-color pairs are impossible regardless of which projections the responses yield. For opposite-color pairs joined by two unit seams, both pairs must be closed to a full selection in the indicated orientations. These latter are exactly the kinds of end pairs used in [the lower-scale construction](four_loss_chain.md).

For two exceptional thin steps separated by r plain steps, the two bare endpoint pairs facing one another have two actual connecting tracks of total \(1+2r\), using one identification and one lead at the upper g and two leads at each intervening plain step. These tracks are the two sides along the chosen continuing branches, with no use of the opposing caps. If the layer types differ, then \(r+l_1+l_2>2\). At \(r=0\) this is impossible, as found by [the direct response](identified_four_response.md). At \(r=1\) both facing pairs must be closed to a full selection, and at \(r=2\) at least one must be closed.

For a single bare layer a private outside return of length d is impossible whenever \(c+d\in\{0,2,4\}\) and it forms a genuine simple circuit with each lifted passage. This is (2). In particular a same-color g pair cannot face a unit opposing rung in the next plain step, as that gives a return of length two. An opposite-color e pair immediately below a plain step with a unit opposing rung must be closed, since its return has length three.

These are finite restrictions on actual joins. They do not prohibit an arbitrary repeated sequence of a single layer type.
