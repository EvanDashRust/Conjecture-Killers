# Near-total power access on a long passage of large difference gcd

29 December 2026 UTC. Written finite argument. This is the large-gcd part of [the physical chain refinement](small_gcd_chains.md). In particular the power supplies below use the **actual maximizing passage**, with no hypothesis on a common raw interval.

## Data and conclusion

Use a bare simple two-terminal network B, 2-connected upon adding its terminal edge, allowing a single edge. At every bivalent internal site prescribe one complete private physical arm to the same site z off B. These meet B only at their individual bases and one another only at z. An arm may be a direct edge. More generally it has at least one incidence at either end and degree at least three at each internal site. Assume the union is simple, dyadic-free and of order **strictly below** the one-defect minimum N. The comparisons need no bound on the order of a private arm. A simultaneous successful fold has these hypotheses when its original order test is strict.

Suppose all simple terminal lengths in B agree modulo \(g>2\). Choose any maximum-length terminal path P, with \(\ell\) edges. Then except for at most
\[
                                  100\ell/g                         \tag{1}
\]
of its internal positions, **every internal position** can be given a power arm, a path from that site to z of positive power-of-two length, allowing one and two. These meet P only at their own bases. They use either a given arm or part of B followed by one given arm. They can be divided into singletons and pairs so that different classes are disjoint outside z, with no joint claim on the two arms of one pair. In fact each paired choice will belong to the same unused parallel alternative and have different bases. No uniform bound on their prices is asserted.

At exact terminal length take g arbitrarily large to obtain every internal position. If the through lengths vary, g may be the true difference gcd. Consequently a difference gcd exceeding 1,000 already gives the density needed for a strict two-image bound on the path.

## Through expansions and their pole incidences

Use the [rooted reduced series, parallel and rigid decomposition](clean_strands.md#decomposition-and-clean-pieces). An occurrence is either an actual unit link or a subnetwork with two poles, disjoint from the exterior away from those poles. Congruence passes to every child by substitution on a terminal path. Every visited occurrence on P is itself traversed at maximum length. At a series node all children are visited, at a parallel node one, and at a rigid node those on a simple path in the opened skeleton.

Every nonpath subnetwork has at least three internal bivalents. Otherwise a nonbridge block on its pole chain would have at most two bivalents apart from its chain ends. The [two-spare step](fixed_two_spare_step.md) gives lengths differing by one or two, which extend with all other chain passages fixed. No part lies off that chain since completion at the two poles is 2-connected. Thus in a nonpath subnetwork restoring the arms at its internal bivalents gives degree at least three at z. Each pole has degree at most two in the subnetwork, since otherwise at most the opposite pole could be deficient, pruning a possible leaf there. Consequently each parallel decision has just two alternatives with one incident edge each at both poles.

Call an occurrence variable if it has at least two distinct passage lengths. A variable child implies a variable parent. At a rigid node the real skeleton is simple and 3-connected with its marker. Use its ordered bands as in the cited decomposition. Every internal edge of a band, with weight w equal to the maximum of its expansion, satisfies \(g\mid2w\) by the [interior-link identity](two_differences.md). In particular \(w\ge g/2\). This identity over the integers excludes a rigid node inside any exact occurrence. There is always an internal band edge, since each band has at least two sites inducing a connected subgraph.

## Assigning the arms

At every internal bivalent on P one can take a power in its decoration. Use the direct edge, take two through a common neighbor, or identify its endpoints when nonadjacent with no common neighbor. Every site but the merger is full. A forced dyadic opens to the required path.

At each traversed parallel decision, call the decision productive if the unused alternative has maximum length at least three. A productive one offers a power arm at **either** of its poles, missing the opposite pole. Indeed the unused alternative has at least two internal bivalents by its length when it is a path and by the nonpath test otherwise. Keep it and its internal decorations. From one pole remove the opposite leaf. The chosen pole still has degree one, z degree at least two, and only the former neighbor of the removed leaf can have lost an incidence elsewhere. There is no direct edge from the chosen pole to z here. Take two through a common neighbor or identify the pole with z, as in [the parallel argument](exact_line.md#parallel-parts-and-the-unused-branch). The latter comparison has minimum degree at least two and at most one bivalent, and the forced dyadic gives a power. This uses only one incidence per original decoration at z.

Assign one such offer wherever available on the interior of P, taking just one source at a position. Unused alternatives are private away from their poles, since every further traversed parallel decision is in a used alternative or a disjoint piece. Their internal decorations are likewise disjoint. Two positions taking opposite sides of one unused alternative make the permitted pair.

An internal position not yet assigned must be a pole of an unproductive parallel decision or a vertex of a traversed rigid skeleton. Indeed a bare incidence there outside P exists unless that site was bivalent. Trace the extra edge toward the root until the first expansion where it lies off the chosen route in a traversed skeleton. The common position is then a pole at a parallel decision or belongs to a rigid skeleton. A series operation omits no child. This also covers an articulation on P with nontrivial pieces on either side.

Every unproductive parallel decision is variable. Exact equality with an unused alternative of maximum one or two would contradict simplicity or give a square from two genuine two-edge paths. At any such variable decision the selected maximum is congruent to **one or two** modulo g. The remaining proof counts these decisions and all rigid skeleton sites on P.

## The selected tree

If no variable node occurs we are done. Otherwise retain only traversed variable nonseries nodes and join each to the nearest such ancestor. This is a tree since any ancestor of a variable node is variable and an initial series node can be retained as an extra virtual root. Use such a root unconditionally, with the whole passage below it. All node intervals on P are nested or disjoint in edges. Each nonvirtual node interval has length at least g. Put \(D=\ell/g\), so \(D\ge1\).

There are at most D leaves and at most D branching nodes, with sum of their child counts at most \(2D\) for the branching nodes. The nonvirtual unary nodes form at most \(2D\) runs. To see the last count, a run ends above a different leaf or branching node. Write m for a node's length and \(m'\) for its child's length at a unary node. The advances \(m-m'\) are positive. At a rigid node the through path has at least two links. At a parallel node a chosen alternative containing a nonseries descendant starts and ends with a single edge on its series chain, by the single pole incidence. In fact an immediate nonseries child occupying both poles would have at least two incidences at each pole. Thus the descendant has strictly smaller length.

The sum of all unary advances is at most \(\ell\) since the removed portions of P are disjoint in edges. In a run, any three unproductive parallel decisions in increasing depth spend at least \(g-1\) between the first and last: the lengths strictly decrease and all are one or two modulo g. In fact the difference between the first and last is at least two and has residue zero, one or minus one. Pair successive gaps in each run. This bounds the unproductive unary parallel count by \(2\ell/(g-1)+4D\le7D\). Together with leaves and branching nodes we may charge at most \(9D\) unproductive parallel decisions.

### A rigid unary step

There are at most \(2D\) unary advances of size at least \(g/2\). At a rigid node with one retained child and smaller advance, let f be the rigid skeleton link through which this child is traversed. Its expansion may include other exact pieces. Let \(w_f\) be the full length of the selected passage on that link, so \(w_f\ge m'\).

Every internal band edge different from f is jointly traversable with f on a terminal route through the skeleton. For three independent edges (the marker and the two indicated links) use [Lovász's three-edge criterion](https://yu.math.gatech.edu/Papers/hajos6.pdf#page=4). No three-edge cut through the marker can contain an internal band edge. A singleton shore would require that edge to be incident to a terminal. For two incident edges and a third missing their common vertex, delete the common vertex, then take a path between the two remaining ends using the third edge in the 2-connected remainder. All three cannot share an endpoint since the internal edge misses the marker. A terminal route thus obtained could take both link maxima, so any additional internal band edge would imply
\[
                          m\ge w_f+g/2\ge m'+g/2 ,
\]
impossible.

Consequently there is just one band, with f its only internal edge, and the capped skeleton is \(K_4\). Every one of its four other real edges is jointly traversable with f, so its weight is below \(g/2\). At the first terminal let the two arm weights be a,b. Compare entering one rung end directly or via f, followed by a common continuation. We have
\[
                           a-b\equiv w_f\equiv b-a\pmod g .
\]
Since \(|a-b|<g/2\), the only possibility is \(g\mid w_f\).

Within one unary run these particular f-lengths strictly decrease. Each is at least the selected child's length, and the next rigid skeleton passage strictly exceeds the length of its own continuing link. They are positive multiples of g in the closed interval from the last child length to the first node length. Hence at most \(\ell/g+2D=3D\) such nodes occur in all runs. Including the large advances, branching nodes and leaves, the number of traversed rigid nodes is at most \(7D\).

### How many links can one rigid passage use?

On the selected through route in a rigid skeleton let t count its internal band links, r the number of bands, and s the number of selected seam links between consecutive bands whose weights are at least \(g/2\). Each two-link seam is crossed exactly once by parity and simplicity. There are at most t bands in which an internal link is used.

If two successive bands are both traversed without an internal link, the seam selected between them has weight at least g. Indeed in each of the two bands the route visits just one site. Join it inside its band to the other end on that side of the seam by a simple route. The two ends are distinct, and the connected band interior gives at least one internal link of weight at least \(g/2\). Change to the opposite seam using these two routes. The new through passage is simple, and maximality of the old one proves the claim. Thus
\[
                  r\le2t+s+1,\qquad
      \#\{\text{selected skeleton links}\}=t+r+1\le3(t+s)+2 .
\]

Summing \(t+s\) over the traversed rigid nodes costs at most \(9D\). Indeed a counted link with a traversed variable descendant uses at least one outgoing edge of the selected tree at its rigid parent. These cost at most \(5D\) from unary rigid nodes and \(2D\) from branching nodes. All counted links with no such descendant are disjoint in edges on P, since any further visited rigid node would be variable. Each therefore charges at least \(g/2\) from a separate portion of P.

The sum of selected rigid skeleton link counts is at most \(27D+14D=41D\). Counting both ends of all these links and both poles of every unproductive parallel decision costs at most \(82D+18D=100D\) positions. This proves (1).

The statement counts coverage of positions by genuine power accesses. It does not give the power sizes, a terminal spectrum interval, or permission to use the two offers of the same unused alternative simultaneously. Its role in the [chain estimate](small_gcd_chains.md) is to put enough separate images on a fixed path.
