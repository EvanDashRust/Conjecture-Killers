# Physical parity adjustment at a four-edge visit

Use the actual one-defect order minimum N, allowing \(N=\infty\). Thus every smaller nonempty graph of minimum degree at least two with at most one bivalent vertex has a dyadic. The following uses only this comparison and finite graph structure. It addresses the parity of the independent-step test at an arbitrary finite set of visited four-edge shores. It does not place the resulting progression at a predetermined power.

## A split has both parities

Let K be a 2-connected cubic-interior four-pole as in [every feasible pairing](every_feasible_steps.md). Its four ports are distinct and bivalent. Every other vertex has degree three. Every nonempty set missing the ports has at least three edges leaving. Assume K dyadic-free of order at most N.

For **every** split of the four ports into two pairs, the totals of two disjoint paths connecting the two sides have both parities. The pairing between sides may depend on the parity. This is additional to the step of one or two guaranteed on a fixed minimizing pairing.

First recall the following consequence of [tight capacity with subcubic branches](capacity_rainbow.md). In a bipartite physical subgraph with no isolates, both parts of order at least two, and maximum degree three, the total deficit \(\sum(3-d)\) is at least six. Indeed on the middle side with b vertices the left side of the strict inequality there is \(2b\) minus its deficit. Add the two orientations. The order license holds since any smaller unrestricted example would itself be a smaller one-defect example. In particular there is no bipartite physical graph obtained by removing two edges from a simple cubic graph of order at least four, inside our K. Such a graph has at least four edges, no isolate, both parts of order at least two if bipartite, and deficit four.

Add one **marked** edge between the two ports of each side of the split, allowing a parallel to a real edge. The resulting loopless cubic multigraph F is bridgeless. Every cut of size two is disjoint from the marks by 2-connectivity of K and separates the two marks by the port-free cut condition. No length in the claim charges either mark.

Here are the details of reducing this graph, including any parallel edges. Given a bridgeless loopless cubic multigraph with two marks and this cut property, split along any two-edge cut. On either side add the edge between its two seam tips as a new mark while retaining the old mark on that side. The tips on either side are distinct. Otherwise the common vertex would have one edge into its own side, necessarily a bridge. A singleton has cut size three. Each side is connected and its completion remains bridgeless. A cut crossing neither new seam tip separately lifts to the old graph by placing the other shore with both tips. A cut separating the tips lifts by placing the other shore on either side, exchanging the new edge of the cut for one old seam edge. In particular a new two-edge cut cannot use the new mark, since a lift containing an old seam edge need not separate the two old marks if the other shore is placed on the side of the old mark here. Consequently every new two-edge cut still avoids the two marks and separates them. This proves the invariant.

Before and after the split, cycles containing both marks exist by bridgelessness and cubicity, allowing a digon. To combine any two cycles using both local marks, erase the new seam mark of each and restore the original two cut edges. The result is one cycle using both old marks. Its length is the sum of the two selected lengths. Thus a parity choice at even one final piece suffices.

At termination each piece has no cut of size one or two. It is either the two-vertex graph of three parallel edges or a simple 3-connected cubic graph. Indeed a double edge in a larger cubic graph gives a cut of size at most two. For a two-vertex deletion disconnecting a simple cubic graph with edge-connectivity at least three, each remaining component would have at least three edges to the deleted set. There must be just two such components, each using three edges of the set, whose two vertices are nonadjacent. Each component meets both, by absence of cut vertices. Adding to a component the deleted vertex sending two edges to it gives a two-edge cut, impossible.

At least one final piece is simple. Otherwise undo the last split, whose two children would each retain two parallel edges before joining by two seams. The two retained edges in each child include an unmarked one. Choosing those two unmarked edges and the two seams gives a square in K. All unmarked edges at every stage were original edges of K. Without any splits a three-edge dipole is impossible since K has at least four vertices.

In a final simple piece give every edge negative sign. Deleting the two marks leaves a physical subgraph of K, of deficit four and without isolates, hence nonbipartite by the initial capacity test. When the two marks share a vertex, deleting that vertex instead also leaves a nonbipartite graph, since the vertex has become a leaf on deleting just the marks. A mixed-sign parallel class is absent. Therefore [DeVos and Nurse, Theorem 1.1](https://arxiv.org/pdf/2306.05574#page=2) gives cycles of both signs through the marks. Splice as above. Removing the two original marks from a cycle in F gives precisely the two disjoint physical paths across the prescribed split, with two units subtracted. This proves the claim.

## An even progression at every exterior

Let a physical cycle meet k mutually disjoint eligible shores, none containing the whole cycle. Allow three-poles satisfying the three-edge conditions of [the transfer](fixed_shore_transfer.md) and the four-poles above, all dyadic-free and of order at most N. At single visits both parities are available. For four-poles this follows by nonbipartiteness as above and two disjoint approaches to distinct sites on an odd cycle, then use either arc. The same proof works in a three-pole, which has deficit three. A bipartition there would have both sides of size at least two by minimum degree two. At double visits the split parity theorem just proved applies.

Choose the fixed-pair steps as in [every feasible pairing](every_feasible_steps.md), changing one shore at a time. Keep any one shore back for parity correction, after the other \(k-1\) steps are installed. If the lower total on the installed steps is odd, change the reserved shore to an opposite-parity option. In the double case keep its *current exterior* unchanged. Its pairing, which must be different from the exterior pairing to give one circuit, may change. No other shore's pairing changes. If the lower total was even keep the reserve as it is. In either case a single cycle results and the other steps are still independent. Thus an **even** physical L is available with
\[
                     L+\{0,\ldots,j\}+2\{0,\ldots,k-1-j\}
\]
entirely attainable, where j counts unit steps among the other shores.

No reserve is needed if one of the k installed steps is already a unit and only an even start is wanted. Use the interval starting at the first even price. Also, when the mark switches of some one shore have step two with an even lower total, no reserve is needed in that installation. For a physical dyadic, the sufficient test with the reserve is
\[
       2^{\lceil\log_2 L\rceil}-L\le 2(k-1)-j .
\]
When \(j=0\) the left side is even and every even increment in range occurs, so there is no hidden parity qualification. L includes every actual exterior edge exactly once. The theorem asserts existence of an even progression and permits an exact hit check. It does not bound the distance of that progression to the next power.

The [bipartite control](check_minimum_matching.py) of the earlier theorem shows why excluding bipartite physical deficit-four subgraphs matters here. For its four-port graph all simultaneous totals are even and all structural hypotheses except the full dyadic comparison are present. The proof is compatible with multiple visits in the theorem above and does not infer both parities on each individual fixed pairing.
