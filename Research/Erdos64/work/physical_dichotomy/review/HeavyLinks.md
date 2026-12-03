# Consecutive weight-three links

Let a finite simple triangle-free cubic graph have a fixed global maximum cut, crossing graph T and monochromatic matching M. Suppose T is obtained from a simple cubic kernel by subdividing each edge to length one, two or three, using private internal vertices. The degree-three kernel sites have no mate and the internal sites of the links have exactly one.

Consider two weight-three links at x, written x–a–b–p and x–c–d–y. The set S={x,a,b,c,d} contains four matching sites. Its crossing boundary consists of the third crossing edge at x and the edges bp, dy. A maximum cut has at most three monochromatic edges leaving S, since otherwise flipping S gains crossing edges. Therefore at least two of its four marked sites are matched together. The only possible same-color pairs are {a,c} and {b,d}. The first makes a triangle through x. Thus bd is forced. In particular three weight-three links cannot meet at x, since two different pairs of links would force different mates for the same far subdivision site.

Suppose a third distinct weight-three link y–i–j–q follows the central link x–c–d–y. The same argument at y forces cj. The cyclic order

$$
x,\ a,\ b,\ d,\ y,\ i,\ j,\ c,\ x
$$

gives a physical C8 with exactly the two matching edges bd and jc. Its eight vertices are distinct because the three links have private subdivision sites and x≠y. This remains true if p=q. Independently, an all-weight-three triangle in the kernel would lift to a length-nine cycle in the bipartite T.

Consequently, if the specified maximum cut has no C8 with two matching edges, every component formed by the weight-three edges and their incident kernel vertices is a single edge or a path of two edges.

# Flipping alternating cycles simultaneously

Let C be a simple cycle alternating crossing and monochromatic edges of a global maximum cut of a simple cubic graph. The number q of crossing edges on C is even, since every closed walk crosses a cut an even number of times. The q crossing edges partition the vertices of C into q two-vertex intervals. Each interval has two incident monochromatic boundary edges on C and two further crossing edges exiting the interval. Indeed, each endpoint is already matched on C and has one remaining incident edge, which must cross the cut. Simplicity excludes a second edge between the two endpoints. Flipping either both interval vertices or neither retains the interval's crossing edge. Flipping both has net gain zero on the full graph.

Choose one of the two alternating classes of intervals of each of any family of vertex-disjoint alternating cycles. The selected intervals are disjoint and no monochromatic edge joins two of them: each selected vertex's unique monochromatic edge joins its interval to an unselected interval on the same cycle. Summing the individual interval gains gives zero. For the simultaneous flip this sum double-counts a loss of one for each crossing edge between selected intervals, while such an edge keeps its crossing status if both ends flip. Consequently the simultaneous gain is twice the number of such edges. Maximality makes this number zero. The simultaneous flip is therefore tied, preserves every previously crossing cycle edge, and changes each previously monochromatic cycle edge into a crossing one. The new cut is a global maximum making all the specified cycles crossing.

The initial global maximum assumption is used to prohibit a positive simultaneous gain. The choices on different cycles are independent. In particular, two vertex-disjoint alternating cycles in a global maximum cut cannot even be adjacent by an edge, since intervals containing the two ends of any such edge could be selected simultaneously.
