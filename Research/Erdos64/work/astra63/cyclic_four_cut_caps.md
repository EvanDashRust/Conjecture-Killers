# Two-site minor caps for an actual cyclic four-edge cut

**Theorem.** Let G be a finite simple cyclically four-edge-connected cubic graph. Let a four-edge cut have connected shores W and Z, each containing a cycle. For either shore W there is a strictly smaller simple 3-connected cubic minor that retains all of W and caps its four original sockets with two adjacent new vertices. If W is not just a square, the cap may be chosen cyclically four-edge-connected. Thus both cap graphs can simultaneously have this stronger property when neither shore is a square; their socket partitions are chosen independently. Treewidth cannot increase in either comparison. There is no assertion that a dyadic in one cap automatically lifts through the other side.

Every socket is distinct on its shore. A repeated socket would have at most one neighbor in the shore and could be moved across, leaving both original cycles and dropping the edge cut below four. In particular each socket has internal degree two. Cyclic four-edge-connectivity implies 3-connectivity here, since a 1- or 2-edge cut would have a cycle on each side and cubic edge-connectivity three implies vertex-connectivity three as in [the cubic reductions](three_cut_treewidth.md).

In fact W is 2-connected. For a component of W-y after deleting an articulation y, at least two of the four surviving sockets belong to it: it must meet Z by at least two edges, since G-y is 2-connected and any sole such edge would be a bridge. Thus there are exactly two components, each containing two sockets, and y is not a socket. One component uses just one of y's three edges. With its two original seams this gives a three-edge cut in G whose one side has at least two vertices and whose other includes Z. A cubic acyclic shore with three boundary edges consists of a single vertex, by the forest degree sum. This contradicts cyclic four-edge-connectivity.

For a partition of the four seam labels into two pairs, suppose Z contains two vertex-disjoint physical paths joining its paired sockets. Extend their disjoint connected vertex sets to partition Z by continually adding adjacent unassigned vertices to either part. The two final parts meet by an edge, so contracting them separately, deleting loops, and keeping a single connecting edge gives the desired two-vertex cap as a minor of G. Each cap vertex has two distinct neighbors in W and one cap neighbor. The cap is simple and cubic, and its order is |W|+2<|G|. Each 2-connected Z realizes at least two different pair partitions. Indeed for any source pair and complementary target pair, Menger gives two vertex-disjoint source-to-target paths with distinct endpoints, realizing a partition different from the grouping into sources and targets. Thus no single partition accounts for all possibilities.

Whichever realized partition is chosen, the capped W is 3-connected. After deleting two true vertices of W, model passage through the intact outside of G by the connected cap. Removing the two cap vertices leaves W connected. When one cap vertex and one W vertex y are removed, W-y is connected, and the remaining cap vertex has at least one of its two distinct sockets left.

If the two cap vertices lie on the same side of a cyclic three-edge cut in the capped graph, replacing them with all of Z would give a cyclic three-cut in G. If they lie on opposite sides, their edge crosses. The W vertices cannot all be on one side because the other side must contain a cycle. Since W is 2-connected, at least two edges of W cross. Thus exactly two cross and the two terminal pairs chosen for the cap are separated in W by that two-edge cut.

Unless W is a square, there is at most one 2+2 terminal partition coming from a two-edge cut in W. Suppose two different partitions are induced by cuts at S and T. The four corners of those cuts have exactly one socket apiece. With A=S intersect T, B=S minus T, C=T minus S, D the complement of S union T, the cut identities are

    4 = |delta(S)|+|delta(T)| = |delta(A)|+|delta(D)|+2 e(B,C)
                              = |delta(B)|+|delta(C)|+2 e(A,D).

Every nonempty corner has W-boundary at least two; all four must have exactly two. Including the one exterior seam, each has G-boundary three and its complement contains the cycle in Z. Every corner is a singleton by cyclic four-edge-connectivity and the forest count. The connected W then has just four vertices of internal degree two, hence is a square. For a nonsquare W avoid the at most one forbidden partition by choosing one of the at least two available in Z. Its minor cap has no cyclic three-edge cut, establishing the stronger conclusion.

**Physical information from the cap.** The unchanged W may already contain the sought cycle. Otherwise any cap dyadic of length D supplies one of the following witnesses, all on real W edges.

* A simple path of length D-2 joins two sockets of one selected pair, using just one cap vertex in the comparison cycle.
* A simple path of length D-3 joins sockets in opposing pairs, if the cycle traverses the new central cap edge.
* Two vertex-disjoint paths have combined length D-4 and a socket matching different from the selected partition, if the cycle visits both cap vertices while avoiding their central edge.

These cases exhaust simple crossings: every used cap vertex has precisely two used edges, and the same socket cannot appear twice. A theorem giving a dyadic after deletion of the central cap edge confines the alternatives to the first and third cases. A minimum-order assumption for ordinary graphs alone gives all three. For physical assembly using all four seams, the two shore matchings must differ and the sum of both paired-path costs plus four must be a power of two. Neither independently chosen cap guarantees that arithmetic synchronization. The two-site minor construction preserves four sockets and their labels and makes that the explicit remaining recovery problem.

This is a written proof with no Lean claim.
