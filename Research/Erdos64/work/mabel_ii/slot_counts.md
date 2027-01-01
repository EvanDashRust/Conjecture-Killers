# How many expensive slots can an opening have?

1 January 2027 UTC. The bounds below are for one actual maximizing length, with no near-half hypothesis. We combine [interior marks](marked_depth.md) with a separate calculation at a hub. Here X is a simple rigid opening below N. Its missing marker has ends s,t. The weights on X are the positive integer maxima of its slots. We write P for the maximum weight of a simple s,t path, b for an upper bound on the weight of **every** simple cycle in X, and \(m(j)\) for the number of edges of weight at least j. It suffices to use either P or b on its own.

## 1. Component accounting

X is 2-connected, 2-degenerate and satisfies the [component bound](transfer.md#1-a-logical-order-bound-before-expanding-any-slot)
\[
       c(X-S)\le 2|S|-2\quad (|S|\ge2).
\]
We also have
\[
                        c(X-S)\le 2|S|-e_X(S)+2 .                          \tag{1}
\]
Take a peeling order with at most two later neighbors at each vertex and direct forward. Every component missing s and t has a first vertex with at least three neighbors and thus an entering edge from S. Edges inside S have already consumed \(e_X(S)\) of the outgoing allowance. In particular if S induces a connected graph this bound is at most \(|S|+3\).

To use the three-connected cycle bound even when the marker cannot be given any price, take a real simple cycle Z of X through s,t. If X has a two-vertex cut, its deletion leaves exactly two components with s and t separated. Both cut vertices lie on Z, by the two arcs between s and t. Split at this pair into the two sides with both cut sites retained. Add the pair edge if absent on either side, and project Z to each side by using this adjacency for the omitted arc. The two new cycles have lengths at least three, and the sum of their lengths minus two **each** is \(|Z|-2\).

Continue splitting the resulting graphs at any cut pair. At every step connectivity between surviving sites of a side after deleting any set S in that side is precisely what it was in the parent minus S. One can shortcut excursions using the pair edge, or replace a new edge by a path through the omitted component. If a cut site is deleted there is no excursion to a different site through that component. In particular every graph is still 2-connected. A separating pair in a side also separates surviving sites of X, so is a cut pair of X. Its two components in X meet that side, one from each, and both cut sites lie on the projected Z since old Z sites retained in the side stay on the projection. The two projected arcs have nonempty interiors on opposite sides. Indeed the cut pair separates the s,t arcs of the original cycle, and if one such arc had no retained interior site it might have projected to just an edge. To rule this out, take any retained vertex in each original component. A path from this vertex to the portion of Z in that component, avoiding both cut sites, projects until it reaches a retained Z site. Every previously omitted part can be entered from retained sites only at an earlier pair on Z. The first such entrance therefore already gives a retained Z site. This proves the claim even when a previous separator shares a site with the current one.

Thus at most \(|Z|-2\le b-2\) final graphs T occur. Each is a triangle or a simple 3-connected graph. A split preserves the sum of the orders minus two. Every real edge of X is assigned to a surviving copy on one side, choosing once if duplicated. For lengths keep the weight of a retained real edge, and give a wholly new edge length one. Each simple cycle of a side lifts to a simple cycle of its parent of at least that weight, by substituting a path on the omitted side for a new pair edge when needed. This substitution uses just one excursion per split. Hence the bound b holds throughout. This procedure uses artificial adjacency only for an **upper bound** on lengths. No dyadic test is performed on a new cycle.

Each T inherits
\[
             c(T-S)\le c(X-S),\qquad e_X(S)\ge e_T(S)-b
\]
on subsets of its sites, since there are fewer than b splits along its ancestry. For connected S the bound on components is at most \(|S|+b+3\). The [one-third depth theorem](third_depth.md) on an unweighted longest cycle of T now gives
\[
        |T|\le L(b):=1+(b-1)3^{\lfloor b/3\rfloor-1},\qquad
             |X|\le 2+(b-2)(L(b)-2).                                     \tag{2}
\]
Indeed remove the cycle and then one elimination level at a time. Each added level has at most \(2|S|-2\) sites, so \(|S|-1\) at most triples. For terminal length, start with a maximizing path, use [the line bound (3)](marked_depth.md#2-two-weighted-settings) in the completion, and similarly obtain
\[
                         |X|\le 1+P\,3^{\lfloor P/2\rfloor-1}.              \tag{3}
\]
The unweighted version of (2) uses just the real logical circumference.

## 2. Marks with both ends off the maximizing curve

For \(j\ge2\) use [marked depth (2)](marked_depth.md#2-two-weighted-settings) on the terminal path in X, or on the longest weighted cycle of one three-connected T. In T mark only **assigned** edges. In both cases write l for the initial number of sites, so \(l\le P+1\) or \(l\le b\). The marks are new subdivision vertices off the curve. Remove the old sites of the curve and then use the partial elimination of height h in that result, in parallel across components.

Here is why subdivisions cost no extra factor in the exponential base. At a stage let S be the old sites removed, W the previously removed marks that were **not** isolated when their components were processed. Ignore isolated marks, leaving them aside. The number of remaining components with an old vertex is at most
\[
                                 2|S|-2+|W|.
\]
Indeed contract each surviving subdivision back to an edge or leave it as a pendant site as appropriate. Deleting one mark can increase the component count on old sites by at most one. The same count uses the inherited bound in T. At most one new active root is chosen per such component. Thus the total of \(|S|+|W|\) at most triples per level. At the end each ignored mark corresponds to an original edge with both ends in the final S. Their number is at most \(2|S|\) by 2-degeneracy of X, since these are distinct real edges. The total number is at most \(3l\,3^h\).

Consequently the edges with both ends off the curve cost at most
\[
 \begin{array}{ll}
       81(P+1)\,2^{P-2j}                    & (2\le j\le P/2),\\
       81b\,3^{\max(0,b/3-j)}                & \text{per T in the cycle case}.
 \end{array}                                                              \tag{4}
\]
In the first line \(h\le(P-2j)/2+3\) and \(\sqrt3<2\). The second uses \(h\le3+\max(0,b/3-j)\). Triangles are handled directly.

## 3. Full stars by growing a connected set

Use the following elementary rule. Start with a connected set S and a set of targets A. Suppose every simple path from S to A with all subsequent sites outside S has length at most D. In each current component containing a target add one vertex adjacent to the connected set, and repeat. Once a component is chosen, every later choice in a daughter component can be made adjacent to its **immediate predecessor**, by connectivity before the split. A chosen site at round i is therefore reached by a simple i-step path of additions, and this path can be continued inside the component before that choice to a target. The part after the initial S site avoids S. Thus D rounds suffice. In X the total number of sites is at most \((|S|+3)2^D\), and in T at most \((|S|+b+3)2^D\), by (1). The rule works also when a fixed forbidden site is included in S, provided each initial component can be entered at a different S site, since the growth can keep that first choice.

**Terminal case.** At a site y other than s,t let A be the tips of the edges at y of price at least j. If there are at least two, take a real simple s,t route using two such edges. This follows by the [adjacent-pair version of the prescription theorem](quartets.md#1-all-individual-triples) with the marker. In the graph with y removed the route gives two disjoint paths, starting at s and t and finishing at different tips. Either path can be trivial. Their total length in steps is at most \(D=P-2j\). Put both paths and y in S. The set is connected, of size at most \(D+3\).

Consider any simple path from a site of either of these two paths to a tip outside S with its subsequent sites outside S. Keep the initial part from its starting terminal and the **entire other path**, and join their new tips through y. This is a simple real terminal route with two prices at least j, so the added path has length at most D. Every initial component can be approached away from y by connectivity of \(X-y\). The rule gives \(|A|\le(D+6)2^D\). At s,t use their real degrees two.

**Cycle case.** At y of T take all tips A of assigned edges of price at least j. Every simple path between two different tips in \(T-y\) has length at most \(D=b-2j\), by closing through y. For at least two tips take a longest such path in steps, of length d, and put it and y in S. From any site of this path an extension off S to another tip has length at most \(\lfloor d/2\rfloor\), by keeping the longer side of the path. Each initial component can again be approached without y. This gives
\[
                            |A|\le(d+b+5)2^{\lfloor D/2\rfloor}.
\]
If fewer than two tips occur, the single possible edge suffices. The argument counts the tips individually without using three edges at y.

## 4. Layer counts

Sum over the sites of the maximizing path or cycle and add (4). For integer \(1\le j\le P/2\) we have
\[
                         m(j)\le128(P+1)^2\,2^{P-2j}.                      \tag{5}
\]
For \(1\le j\le b/2\) we have
\[
             m(j)\le81 b^2\,3^{\max(0,b/3-j)}+8 b^3\,2^{b/2-j}.            \tag{6}
\]
At \(j=1\) use \(|E(X)|\le2|X|\) with (2) and (3). For (6) use fewer than b graphs T, each with at most b star centers under consideration. The estimates are deliberately rounded up. Both bounds also hold for the two-edge dipole with its real parallel positions by inspection, treating each position as one edge.

There are at most **two** positions with price greater than \(P/2\). For a fixed such edge f at most one other edge can fail to occur on a simple cycle together with f and the marker. When f meets the marker the failure must be at their common end of completed degree three. When disjoint, two forbidden partners would give a two-edge cut by symmetric difference. Use [the three-edge theorem](path_packing.md#the-prescribed-edge-fact). A common cycle would give a real terminal path contradicting P. Also at most **one** position can cost more than \(b/2\), since two real edges occur on a common simple cycle by 2-connectivity. In the dipole these conclusions are immediate. They concern different tests and need not pick the same positions.
