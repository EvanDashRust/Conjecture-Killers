# A price calculation using only lower and upper choices

This variant of [the damaged dual proof](damaged_offsets.md) needs neither a one-defect comparison nor a bound on actual passage prices outside the chosen options. It instead uses a three-neighbor condition and a supply of short logical circuits. It is designed for a logical graph **after** its local deletions.

## Statement

Take a finite simple graph G with a marked set Z of size z. Require every nonempty set missing Z to have at least three distinct neighbors outside the set. There is no complement exception here. In applying it to a larger graph with a three-site complement exception, pad its initial marks to three sites before taking the surviving pieces and mark every surviving vertex losing an incidence.

Designate m edges as links F. On every other edge e choose costs \(d_e,b_e\), either \(d_e=b_e=1\) (bare), or \(d_e\ge1,\ b_e\ge2d_e\). Set \(L=G-F\). Contract each component of L to a vertex and keep just the links in the multigraph Q. For a simple circuit D of Q, including loops and pairs, let \(B(D)\) be the sum of the maximum **b-costs** of the simple turns in L between successive actual incidences, taking zero at identical contacts. Assume real \(r_e\) on F obey
\[
 \begin{split}
        r(C\cap F)&\le d(C\setminus F)
                        &&\text{for every simple circuit C of G},\\
           2r(D)&\ge B(D)+|D|+1
                        &&\text{for every simple circuit D of Q}.
 \end{split}                                                    \tag{1}
\]
Letters applied to edge sets denote sums. For a positive integer s let l count **bare edges** on no simple circuit of at most s logical edges meeting F. Then
\[
                        m\le(311+189s)z+63l .                  \tag{2}
\]
The linear dependence on s multiplies the number of marks, not the number of links. In particular a large weight on a single light edge costs no extra charge.

## Work within blocks

For every nonbridge block U of G containing links, mark in it the sites of Z there and all its articulations towards other blocks of G. Denote this set by \(Z_U\), of size \(z_U\). Every nonempty subset avoiding \(Z_U\) still has three outside neighbors in U, since no vertex of the set has an exterior incidence. Thus \(z_U\ge3\), including when every site is marked.

In each connected component the incidence tree of blocks and sites shows
\[
                                \sum_U z_U\le3z .                \tag{3}
\]
Indeed each branch attached at an articulation and extending out of U contains a global mark strictly off that articulation, by the neighbor condition on the branch. Thus the marks on U are precisely the distinct projections of the global marks in the component onto U. Each two partitions into projection fibers are compatible, since a single part of each in the direction of the other together cover the marks. Use the [compatible partition count](damaged_offsets.md#how-many-exceptional-bridges-can-remain-unpaid) to obtain \(\sum_U(z_U-2)\le z\) componentwise. Now \(z_U\le3(z_U-2)\).

Both price assumptions transfer into U. A light path between sites of U cannot go out of U and come back except by repeating an articulation. Thus different light components within U stay distinct globally, and the available turns for the simple projected circuits of U are unchanged. A simple circuit in G containing one edge of U stays entirely within U, so the classification used for l also transfers.

## Weighted cut comparison

Use local notation in U, writing \(m_U\) for its number of links and \(p\) for the number of blocks of its link quotient, counting each loop as a block. Let R be the sum of its link offsets. As in [the component proof](component_offsets.md#two-comparisons-on-the-same-sum), sign a link by \(-r_e\), sign a light edge by \(d_e\), take the negative set as a minimum join in absolute costs by (1), and retain dual cuts crossing exactly one link. Their total mass \(\Lambda\) is at least R, with load at most \(d_e\) on each light edge.

Use also the twice-normalized uniform even-set cover \(x_D\) in the local quotient, so \(B=\sum_D x_D B(D)\) satisfies
\[
                             2R\ge B+m_U+p .
\]
Every light bridge f contributes at least \(b_f\) to B. In a nonbridge block K of the light graph, let the exits be the sites whose branches in that graph carry a link end, and let \(\Lambda_K\) count retained cuts splitting its exits. There are at least two exits. Each exit has total turn incidence at least one by [the parity argument](component_offsets.md#loads-in-the-light-blocks). For three or more exits the same weighted average over third exits gives \(B_K\ge2\Lambda_K\). In detail its only length inputs are that the minimum d-cost dominates the separating cut weights and the maximum b-cost from i to j is at least the sum of the minimum d-costs from i to a third exit and on to j. The latter holds by a simple path through that exit and \(b_e\ge d_e\).

At a two-exit block K write \(t_K\) for the minimum number of **bare edges** on a simple path between its exits. On any such path P the b-cost is at least twice its d-cost minus its bare count. Hence
\[
                           B_K\ge 2\Lambda_K-t_K .              \tag{4}
\]
This replaces the physical site-deficit comparison. A two-exit K has a site of \(Z_U\) off its exits. In fact its nonexit vertices have no other light branches and no link incidences, by 2-connectivity of U. Their nonempty set would otherwise be behind the two exits. These marked interior sites are distinct for different K.

Write \(l_U\) for the local contribution to l. We have
\[
                             \sum_K t_K\le s z_U+l_U            \tag{5}
\]
over two-exit blocks. If any edge of K is on a tested short circuit using a link, that circuit makes a passage through K between its two exits, since no other site meets any exterior edge in U. Hence \(t_K\le s\). Otherwise every bare edge of K is counted in \(l_U\), and the blocks are edge-disjoint.

For a retained cut splitting no exits, move the nonexit sites of each nonbridge light block to the side of its exits. No bridge or link changes sides. The cut must cross at least one light bridge. If it crosses two or more, their d-capacities together pay twice the cut mass. A single crossed bridge f must be exceptional, meaning that it and a link form a cut in U. Its load needs to be paid twice in this case. If it is nonbare, \(b_f\ge2d_f\) already covers the double payment. A bare exceptional bridge can cost one extra. Using the total count \(b_*\) of all exceptional bridges gives
\[
                     m_U+p\le 2R-B\le b_*+\sum_K t_K .           \tag{6}
\]

## Finish the count

Retain the classes of edges common to exactly the same simple circuits of U as in [the mixed-class proof](damaged_offsets.md#how-many-exceptional-bridges-can-remain-unpaid). Write h for the number of classes containing both kinds of edges, links and light bridges. For any such class, deleting it leaves parts arranged in a cycle with two exterior edges per part. **Every part contains a mark of \(Z_U\)** by the three-neighbor condition. Therefore the unmarked-part term in that proof vanishes. The same compatible-partition calculation gives \(b_*\le h+z_U\). With \(a=m_U-h\) we get
\[
                            a+p\le z_U+\sum_K t_K .
\]

The [removable-edge bound](damaged_offsets.md#removable-edges-at-light-components) and [count of all links](damaged_offsets.md#from-removable-edges-to-all-links) use only this topology, the mark condition on small cuts and the fact that at most a links lack exceptional partners. For a one-vertex quotient use \(m_U=p\). Otherwise these arguments give
\[
              m_U\le63p+9a+40z_U
                    \le103z_U+63\sum_K t_K .
\]

Finally, there are at most \(2z\) links which are bridges of G. Delete just those links in each component and contract the resulting parts to a tree. Every leaf or degree-two part has a mark by the neighbor test. Sum (5), (6) and the last block bound using (3), and add these bridges to obtain (2).

## How to obtain the prices

Suppose the nonlinks offer either the bare price one or **all** integer prices in \([d_e,b_e]\) with \(b_e\ge2d_e\), and that every simple circuit misses dyadics across the independent price choices. Suppose also every link has a genuine interval of excess at least one. Use the [bounded quotient theorem](short_quotient.md) with the nonlinks subdivided to unit paths of lengths \(d_e\). Each simple circuit in the subdivision projects exactly to a simple circuit before subdivision. The price theorem uses no minimum-degree or comparison assumption. If the link widths are sufficiently large relative to the maximum single turn at the d-costs, for the given quotient path bound, it gives additive powers and hence the first line of (1).

For a simple quotient circuit take its lift at the maximum b-cost turns with those same logical paths first priced at d. Increase the nonlink costs to b one unit at a time. The dyadic band cannot change as the available prices form intervals and no choice hits a power. The upper-end inequality at b therefore uses the same sum of assigned powers as at d. This proves the second line of (1), with each link contributing at least one unit of excess. No actual path outside the tested intervals is needed.

## Distance to the marked links suffices instead of short circuits

Retain all assumptions through (1). Suppose every site has distance at most t in G, counting logical edges, to a global mark or an endpoint of F, for some integer \(t\ge1\). Then
\[
                      m\le [311+567(2t+1)]z\le2012tz .          \tag{7}
\]
Indeed, within a two-exit K each site is at distance at most t **in K** from an exit or a projected mark off the exits. Follow the promised path to the first such site. Leaving U would first require an articulation, already marked in U. Leaving K within U, or finding an endpoint of a link of U, would first require an exit. Global marks lying on K are included as well.

If K has g projected marks away from the exits, \(g\ge1\) as proved above. Take a path of minimum bare count \(t_K\) joining the exits. On it the partial counts of bare edges from the beginning realize every integer \(0,\ldots,t_K\). Each subpath minimizes bare count between its ends, since a cheaper walk can be pruned to a path. Thus one radius-t ball in K meets at most \(2t+1\) distinct counts by joining any two hits via its center. The \(g+2\) balls give
\[
                      t_K\le(g+2)(2t+1)\le3g(2t+1).
\]
Use this instead of (5) and sum over U to obtain (7).

In the interval application above the signed upper comparison holds on **each simple circuit** with links, since one can raise all nonlink prices on that fixed circuit one integer at a time after the lower band assignment. In particular the prices still satisfy (1) after deleting sites or light edges, if all surviving incidences lost are marked. A new simple quotient circuit may visit one old component repeatedly, but its new lift remains a simple circuit in the original G.

This yields a uniform small-damage assertion. Fix any tolerance \(\rho>0\) and choose T so that \(\sum_{t=1}^T 1/t>1/\rho\). In a graph with n sites, some level of ordinary distance t from the set of link endpoints, \(1\le t\le T\), has size at most \(\rho n/t\). Keep all sites within t, mark that level as well as the surviving original marks, and drop all other sites. No link is lost. All unmarked sites retain their degree and the three-neighbor condition. The distance property holds on the kept graph, so in the interval application
\[
                            m\le2012(Tz+\rho n).                \tag{8}
\]
The new marks can sit on arbitrarily many deleted edges. The level is counted by its sites only. The same reasoning works if (1) is verified after the restriction. Applying the upper comparison only to the old simple quotient circuits, without any control of repeated visits, would be insufficient.
