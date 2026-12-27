# A finite bound for a chain of connected layers at two-edge cuts

Let H be connected, simple, bridgeless, cubic and dyadic-free. Let
\[
                   S_0\subsetneq S_1\subsetneq\cdots\subsetneq S_h
\]
be nonempty proper shores of two-edge cuts. Assume the cuts are **pairwise edge-disjoint** and each layer \(W_i=S_i\setminus S_{i-1}\) induces a connected graph of order at most B. No bound is imposed on \(S_0\) or the complement of \(S_h\).

Let T be the least power of two at least eight and strictly greater than \(2(B+1)\). Put
\[
                L=15T+6,\qquad M=B+2,\qquad
                D=2^{\lceil\log_2(32M(M+2L))\rceil}.
\]
**Finite alternative.** Either \(h\le D\), or one can construct a connected simple bridgeless cubic dyadic-free graph of order at most \(3B+2<|H|\), using three copies of one explicit two-edge shore inside one layer. In particular \(h\le D=O(B^2)\) at a least bridgeless cubic counterexample. No global one-defect test, growing core, or uncalibrated constant is needed for this bound.

## Two marks in a cubic band

The cuts at the two sides of \(W_i\) have two distinct ends on either side by cubicity and 2-connectivity. The two incoming ends in the layer may coincide with outgoing ends. Add a marked edge e between the two incoming ends, and f between the two outgoing ends. These are *distinct edge labels* even if parallel to each other or to an old edge. The resulting loopless cubic multigraph G is bridgeless. Any old cycle meeting the layer projects by replacing excursions through the two bounding shores with their marked edges, and either marked edge is on a cycle by connectivity of the layer. The argument also follows by lifting any cut of size one to H, placing each omitted shore on the side of its two contacts, or on either side for a split pair.

A cycle through e and f opens into two vertex-disjoint paths, pairing incoming to outgoing ends through the layer, with trivial paths permitted for shared ends. Measure its **through total** by the sum of the two path lengths, leaving out e and f. The paths and their lengths are physical. If both pairs coincide, the two artificial parallel edges are a digon and give total zero.

We need the following classification. Whenever a cubic cap as above has simple physical part without squares or octagons, either

1. two through totals differ by one or two, or
2. the physical part is a ladder. It consists of two disjoint unit rails with an equal positive number of positions, incoming at the first positions and outgoing at the last, up to exchanging the rails. At each position the remaining incidence from each rail site forms a rung, either the edge between the sites or a private connected interior attached by those two edges. Rungs avoid the rest of the rails and all other rungs internally.

Here is a proof including repeated incidences. During reduction allow each unmarked edge of the cubic skeleton to represent a single edge or an expanded link with one incidence at each end and nonempty connected interior. Interior vertices have degree three counting these incidences. Interiors remain private and the represented graph after restoring both marks is bridgeless. An expanded link may itself have bridges. Its internal graph K has two distinct ports, since a common tip of the two incidences would give a bridge or a singleton of insufficient degree. K with an added terminal edge is a bridgeless cubic multigraph by compressing exterior passages, hence 2-connected after simplifying that edge. The blocks of K are therefore on the port chain. There is a nonbridge block and every vertex in such a block other than its chain ends is cubic there. This is because the ports have internal degree two, an off-chain attachment violates completion connectivity, and a chain junction cannot be internal to a different block. The [fixed-pair step lemma](fixed_two_spare_step.md) gives a pair of paths differing by one or two in one nonbridge block. Fix all remaining traversals, including the two attachments. Thus **any cycle through the marks traversing an expanded link gives case 1**. The same argument works whenever a full unmarked two-edge shore must be crossed on such a cycle.

Induct on the order of the cubic skeleton. Every pair of edges of a connected bridgeless cubic multigraph lies on a common cycle. This follows from 2-connectivity or direct inspection on two vertices, allowing digons. Ends on a side of a two-edge cut are distinct by the same argument used for the physical host.

* If a two-edge cut contains a mark, choose a side containing no mark internally. Every cycle through both marks must cross the cut through both edges, so varying the unmarked side gives case 1. Its physical internal graph has the two cut ends as ports after expanding all internal links, and satisfies exactly the block-chain hypotheses just given.
* For a two-edge cut with both marks on the same side, replace the opposite side and the expansions of the two cut edges by a single expanded link. This reduces skeleton order without altering any physical prices or the physical graph.
* If the two marks are internal to different sides, every cycle through them uses both cut edges. A nonbare one gives case 1, so assume both are bare. Split and cap each side with a fresh mark joining its cut ends. The new cubic caps are bridgeless by the same compression argument. Apply induction to each, using one old and one fresh mark. Any through pair on one side combines with any through pair on the other side by the two cut edges. This gives two disjoint through paths, independent of the permutations of intermediate tips. A step on either side therefore persists. Otherwise the two ladders concatenate across the two unit edges, after exchanging the rail names on one side if needed.

In all uses of a cut we expand the internal unmarked links, so the relevant physical graph is simple even if its skeleton has parallel edges. If there is no two-edge cut left, the skeleton is a triple edge on two vertices or a simple 3-connected cubic graph. Indeed a parallel pair otherwise gives a two-edge cut and a separating vertex pair in a bridgeless cubic graph gives a two-edge cut by the incidence count in [serial reassembly](serial_reassembly.md#the-branch-without-a-bivalent-vertex). The triple edge gives one rung.

In a simple rigid skeleton with marks incident at w, every edge off w lies on a path between the other marked ends in the 2-connected deletion of w. Thus if there is no traversable expanded link, that deletion is physical. It has at most one extra bivalent, since w is cubic, so the [fixed-pair step](fixed_two_spare_step.md) gives case 1. With disjoint marks, every expanded link must form a three-edge cut with both marks by the [three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports). There is at most one such link by taking the symmetric difference of two cuts. If none exists use [the two-mark step theorem](two_mark_step.md) directly on the unmarked physical graph. Otherwise each shore of the three-cut is a physical 2-connected graph with three distinct cut ends, as in [the cubic band argument](pocket_limits.md#excluding-two-ends-in-the-required-laws). Apply the fixed-pair step to the two marked ends on one shore and keep a fixed path on the other. None of these paths uses the third cut link. This finishes the classification.

## How many layers can be inactive

Call a layer active if it supplies the step in case 1. A run of inactive layers concatenates as a ladder, since neighboring layers are joined by two unit edges and there are no other cross-layer edges. Each rung has prices at most \(B+1\). Every nonbare rung has minimum at least three by the distinct-tip observation in the classification. A nonbare rung with price set A such that \(A+A\) misses all dyadics gives the [three-copy cubic construction](pocket_amplification.md#the-strict-cubic-decrease) on at most \(3B+2\) sites. If \(h>D\), then this is strictly smaller since each layer has at least two vertices. In the absence of this outcome the [two-price rung bound](pocket_amplification.md#why-a-sum-of-two-prices-suffices-for-a-rung) gives at most L individual positions over the whole run.

Choose a reference pair of through paths in each layer, with lower total \(t_i\) of a chosen step in active layers and just the two rails in inactive layers. The reference paths are disjoint, so \(t_i\le B\). Let \(F_1=0,\ F_{i+1}=F_i+t_i+2\). An inactive layer with r ladder positions has \(t_i+2=2r\). Thus the clock cost of a whole inactive run is at most \(2L\), even when the rung interiors are large.

## Exact phase closure at three positions

In each layer extend its two reference paths to a spanning tree. Write \(l_i,r_i\) for tree distances between the two incoming and two outgoing contacts, respectively. The tree coloring gives
\[
                        l_i+r_i\equiv t_i\pmod2,
\]
including the case of a trivial through path. For \(i<j\) use the right tree cap at i, the left cap at j, the two links at each transition and any independent through pairs at intermediate layers. The resulting physical cycle is simple, since its two disjoint tracks are joined by a single cap at each end. The reference length is
\[
                H_{ij}=F_j-F_i+r_i-t_i+l_j .
\]
It is even for equal bits \(F_i+l_i,\ F_j+l_j\bmod2\). With a active layers strictly inside the interval, one can realize every even adjustment from zero to at least \(a-1\) on this grid. Use steps of two singly and pair up the unit steps, leaving at most one unused.

Suppose \(h>D\), so \(F_h\ge2D\). Starting at \(i=1\), choose j, then k, by stopping each time at the first clock advance of at least \(D-5M\). Both advances lie in \([D-5M,D-4M]\) since individual costs are at most M, and the indices exist by \(F_h\ge2D\). A clock interval containing q active layers, counting the starting layer but excluding the ending one, has advance at most
\[
                    qM+2(q+1)L\le(q+1)(M+2L).
\]
Each chosen advance is at least \(12M(M+2L)\). Consequently each of the three intervals between i,j,k has at least \(12M-2\) active layers strictly inside. Two indices have equal bits. For an adjacent such pair the even deficit to D is between \(2M\) and \(6M\), since \(-M\le r_i-t_i+l_j\le2M\) and likewise for j,k. For the outside pair the even deficit to \(2D\) is between \(6M\) and \(11M\). In either case the desired adjustment is available, since \(12M-3\ge11M\). This yields the forbidden dyadic and proves the bound.

The connected-layer condition is used for the tree caps. Two disconnected channels can give steps without giving caps. The bound does not cover arbitrary long runs of such disconnected layers. Likewise a chain with unbounded layer sizes is not covered by a fixed value of B.
