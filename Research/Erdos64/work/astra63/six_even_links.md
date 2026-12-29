# Closing the six-even case by pairing length-four links

29 December 2026 UTC. Finite argument completing the [six-even profile calculation](six_even_cut.md). Subject to its hypotheses and earlier inputs, there are **at least seven high vertices of even degree**. No equality between the two-defect and unrestricted minima is used.

Assume a minimum-order dyadic-free graph of minimum degree at least two and at most two bivalents, with fewest edges second, has three monochromatic edges in a maximum cut. Suppose there are exactly six even high sites, counting degrees at least four. We use the necessary list in the cited calculation. There are n sites per side with six highs on each, and the following possibilities:

* On both sides the high degrees are \(4,4,4,5,5,5\) with \(37\le n\le41\).
* On both sides they are \(4,4,4,5,5,7\) with \(39\le n\le40\).

The new argument below is elementary. The earlier comparisons deriving this short list have computer-assisted dependencies.

## A physical projection

Let A and B be the cut sides. Make a graph Q on the \(N=n-6\) low sites of A. Every high vertex in A has only cubic neighbors in B, and those neighborhoods are disjoint by [the cut tests](tight_two.md#application-to-a-maximum-cut-at-m). For each such neighbor b use its other two incidences to give one Q edge, labeled by its high neighbor. The other ends are low on A. Q is simple by physical square exclusion, has maximum degree at most three, and has no square since that would lift through distinct B sites to an eight-cycle.

At any site the incident edge labels are distinct by physical square exclusion. Pair adjacent Q edges, allowing a Q edge in at most one pair. Each pair supplies a four-edge path between different high labels, using the two B sites and the common A site. All such open interiors are disjoint at once: two pairs at one common A site would need degree four in Q. Thus the graph of paired labels is simple by physical eight-cycle exclusion, and has no square by physical sixteen-cycle exclusion.

A square-free graph on six vertices has at most seven edges. To see this take eight edges if possible. At most fifteen pairs of neighbors can be counted over its vertices. If there are fewer than fifteen such pairs, the degrees summing to sixteen must have multiset \(3^4 2^2\), since the sum of squared deviations from two is at most four. Then every cubic site has a bivalent neighbor, since its neighbors together can have degree sum at most \(5+3=8\) by square exclusion. This exhausts the bivalents' four incidences and leaves a square on the four cubics. If all fifteen pairs were counted then every pair has a common neighbor. In particular the neighbors of each vertex pair off by adjacency, since each has exactly one neighbor among that set. This contradicts odd degree.

Write m for the edge count of Q and o for its number of components having an odd number of edges. In every component it is possible to pair all edges into adjacent pairs except for one if the edge count is odd. Choose a spanning tree and assign nontree edges to either endpoint. Process vertices up the tree, assigning the parent edge to the current vertex exactly when needed to make its number even. Assign it to the parent otherwise. Pair arbitrarily at each site. Only the root can have one leftover edge. Thus
\[
                              (m-o)/2\le7 .                         \tag{1}
\]

## The odd components

There are 27 or 29 edges, the sum of the six high degrees on A. At most four Q sites can have degree three. Indeed \(N-m\) low A sites are not adjacent to a high of B, by the identical opposite profile. These include all four bivalents on A. Only the remaining \(N-m-4\le4\) can have degree three in Q.

Charge a component with v vertices and e edges the number \(p=2v-e\). This is always positive. If b of its vertices have degree three then
\[
                              e\le p+b ,                          \tag{2}
\]
by summing the deviations of its degrees from two. Equality means every site has degree at least two.

An odd component costs at least three, with equality only at a single edge or a triangle. For \(e\ge9\) this follows from \(p\ge e-4\). At seven edges there must be at least six sites: seven edges on five sites would have more than ten pairs of neighbors. Five edges on four sites give a square. Smaller odd sizes give the two stated equality cases directly.

In the 29-edge profile (1) needs at least fifteen odd components, but the total cost is at most \(2\cdot34-29=39\), impossible. In the 27-edge profile the total cost is at most \(2\cdot35-27=43\), so (1) and parity give exactly thirteen odd components.

Call a triangle in an odd component free when the rest of that component, after deleting the three triangle edges, can be fully paired. Then any two of its three edges can be paired, giving **any one of three edges** on the three distinct labels, while keeping all remaining pairs fixed.

There must be two different components with free triangles. Let t count triangle components and r count the other odd components except single edges. We have \(r\le2\) because each costs at least five and \(43-3\cdot13=4\). Also
\[
  14=m-o
        \le 2t+2r+(2N-m-3o)+\sum b
        \le 2t+2r+8.                                             \tag{3}
\]
Here count two at each triangle, zero at each single edge, \(e-1\le2+(p-3)+b\) on each remaining odd component and \(e\le p+b\) on each even one.

Unless \(t\ge2\), equality is necessary throughout with \(t=1,r=2\). Both remaining odd components have cost five. All four cubic sites are present and (2) is exact on these components. Indeed their cost excess already exhausts four units, leaving no even component. Choose such a component with positive b. It has minimum degree two, even positive b, and \(e=5+b,\ v=5+b/2\). Thus \(b=2\) or 4. In either case there is a triangle: the number \(v+2b\) of neighbor pairs exceeds \(\binom v2-e\), while without triangles and squares these pairs would be distinct nonedges.

Remove the edges of this triangle. Every remaining component containing an edge uses at least three vertices outside the triangle. If it attaches at a single triangle vertex this follows by minimum degree two at its outside sites and the single possible extra incidence at the attachment. If it attaches at two or more, a path between successive attachments with interior outside the triangle has length at least four. Length two gives a square with the other triangle arc and length three gives a square with the direct edge. There are only three or four vertices outside the triangle. Hence all remaining edges lie in one component, and their count is even. This gives the second free triangle in (3)'s equality case.

## Two freely chosen edges on six high labels

Take the seven pairs from (1), using the two free triangles just proved. The five fixed projected edges are disjoint **as edges** from both projected triangles. The triangles themselves have disjoint edge sets. Otherwise selecting the repeated pair of labels twice gives a physical eight-cycle. No disjointness of the two triangles' high vertex sets is assumed.

If the triangles have disjoint vertices, the five fixed edges all run across them. Two independent cross edges exist, since a pairwise intersecting family across the two triples lies in a star and has size at most three. Choosing the two within-triangle edges joining their respective ends makes a square.

Otherwise the triangles share one vertex x, with the remaining pairs denoted by A and B and the unused sixth site by y. The fixed edges are either across A and B or incident to y. There are at most two cross edges: two independent ones again give a square using the two free choices. The site y cannot see both an A vertex and a B vertex since the two free edges from those vertices to x would give a square. Thus to attain five, y must see x and both members of one of A,B, and two cross edges must occur. Any one cross edge then makes a square with two fixed edges at y and the free edge from its other endpoint to x. Each square lifts to a genuine sixteen-cycle, the final contradiction.

The [small check](check_six_even_links.py) and [output](check_six_even_links.txt) verify the six-label cases by finite graph enumeration, the small components at equality and the arithmetic. These checks are supplementary to the pairing argument.
