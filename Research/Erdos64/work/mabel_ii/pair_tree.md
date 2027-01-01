# All the designated edges of a triple-free block lie in one bond

1 January 2027 UTC. This describes the zero case of the triple packing in an **actual** block, including after arbitrary deletions. It provides a single tree whose paths carry real independent choices on the exterior of *every pair*. Besides the [prescribed-edge theorem](path_packing.md#the-prescribed-edge-fact) it uses only elementary connectivity and parity. For the general two-mark packing without the zero assumption see [the outside forest](pair_outer.md).

## 1. Statements

Let X be finite, simple, 2-connected. Designate \(F\subseteq E(X)\) of size at least two. Suppose no simple cycle uses at least three designations.

1. There is a bipartition \(V(X)=U\sqcup V\) into nonempty connected sides with **every** designation crossing. Equivalently, F is contained in a bond. Additional unmarked edges may cross the same cut.
2. Choose any tree in each side spanning the endpoints there of F, and trim off unused leaves. A one-site tree is allowed. Call them \(T_U,T_V\), and write \(x_i,y_i\) for the ends of designation i in the two sides. There is **one tree T on the labels of F**, permitting additional unlabeled vertices, with each of its edges representing a distinct edge of the two trees. For every \(i\ne j\), the edge list on its i,j path represents exactly
\[
                         T_U[x_i,x_j]\ \cup\ T_V[y_i,y_j]          \tag{1}
\]
as an unordered set. Every edge of either trimmed tree is represented once. The order of a physical traversal need not equal the order on T.
3. Every even subset of F can be paired on edge-disjoint simple cycles using exactly that subset and just two designations apiece, with outside edges in the two trees. In particular the integral two-designation optimum for nonnegative weights is the total, less the lightest weight if the count is odd. For unit capacities the fractional optimum covers all designations to load exactly one, including at odd cardinality, by [the forest theorem](pair_outer.md).

More generally, **in any graph with such a connected cut**, take the two trees. If two of their edge splits on F cross, one simple cycle using four different designated edges is supplied immediately. Otherwise 2 and 3 hold for these trees, with the integral assertion about exact optimum reserved for the zero case. This dichotomy is a sufficient witness test for a four-edge circuit, without a connectivity condition on the deleted graph.

## 2. A connected cut in the actual block

Use [the separation tree](cut_chains.md#2-blocks-and-pairs-of-vertices) of X, with real edges in one node each and paired virtual edges on the two-site interfaces. In a node mark the real designations there, and mark a virtual edge if the side behind it has a designation. Any local simple cycle through three such marks lifts to an actual simple cycle with three designations. Indeed each used virtual edge is expanded on its own side, by one passage through a chosen designation there if marked, using 2-connectivity of that side completed at the interface. The expansions are private off the local vertex set. When two consecutive ones share a pole, the cycle turns there just once.

Take the minimal subtree containing all nodes with real designations. In each of its nodes there are at least two local marks, counting both required directions at an internal unmarked node. There is a connected bipartition in that node separating the ends of **all** its local marks.

* At two marks take a simple cycle through both. Cutting those edges on the cycle gives two disjoint connected vertex sets, possibly single sites. Extend them to the remaining vertices one at a time by adjacency without joining the sets.
* At a parallel node separate the two poles, regardless of mark count. A triangle cannot have three marks.
* At a simple 3-connected node with three marks, absence of a triple forces a common end or a three-edge cut by [the Lovász criterion and adjacent-edge case](path_packing.md#the-prescribed-edge-fact). Separate off the common end or take the two shores. A three-edge cut is minimal, so these shores are connected. At four or more marks, every four have a common end by the same criterion and symmetric difference. The common end is global since two incident edges of a simple graph specify it uniquely. Delete it to get the connected other side.

Across every subtree link the interface edge was marked on **both** sides. Flip one bipartition to match the other at the two different endpoints. Deleting the virtual edge costs no internal connectivity on either side of the bipartition since the edge went across. Glue, keeping each common site just once. Vertex occurrences are connected in the separation tree, so no conflicting assignment arises even at a persistent label.

For a virtual edge leading outside this subtree there is no further designation. If its ends have the same color, give the whole side that color. The side with the virtual edge removed is connected between its poles. If the ends have different colors, extend outwards from these two singleton sets by adjacency within the side. Both colored parts stay connected to their prescribed ends. This accounts for all remaining sites and proves 1.

## 3. The two trees have compatible edge splits

An edge of either tree separates the label set according to the two components on deleting it. Multiple labels at one endpoint are kept together. Trimming makes both sides nonempty. Splits in the same tree are compatible, meaning at least one of their four pairwise intersections is empty.

Suppose an edge in each tree gives a crossing. Choose four distinct labels, one at each corner, denoted \(00,01,10,11\) according to their sides. In the first tree join 00 to 01 and 10 to 11. The paths lie on opposite sides of its selected edge and are vertex-disjoint. In the second join 00 to 10 and 01 to 11. Again the paths are disjoint. A path with coincident tips is a single site. The two trees are disjoint and the four joining edges give **one** simple cycle, since the pairings on the two sides are different. This contradiction proves compatibility.

For a direct construction of T fix a root label r. Orient every split to its part missing r. The resulting nonempty sets form a laminar family by compatibility. Use one node per distinct set and the full label set as root. Join each proper set to its minimal strict container. Replace its incoming edge by a chain with one edge for each occurrence of the split in the two trees. Place each label at the smallest set containing it. Two different labels are separated on at least one side by simplicity of X, so their sites differ. An edge of this tree lies on the i,j path if and only if its split separates the labels, exactly the condition for its real representative to belong to (1). This proves 2, including repeated splits in the different trees.

## 4. Disjoint pairs and exact tolls

For an even chosen subset of labels use each edge of T if an odd number of chosen labels are on its far side. The sites of odd degree in this subforest are precisely the chosen labels. Pair its incident edges at each vertex leaving just one unpaired at an odd vertex. This gives edge-disjoint paths pairing all chosen labels. They lift individually by (1) and the two corresponding designated edges. The two true paths on disjoint sides give one simple cycle, and they cannot both be trivial since X has no parallel pair. Different lifts share no edge by the distinct assignment of tree edges. This proves 3.

For the coverage alone there is an even shorter argument. Put the chosen designation edges into the real graph of the two trees and correct the odd incidences on each tree by the unique parity subset. Every simple cycle in this even graph crosses by a positive even number of the designations, since the remaining graph is a forest. Under the triple-free assumption that number has to be two. An arbitrary decomposition now works. The explicit T also lets us place path length and price tests ahead of pairing.

For actual slot menus \(A_e\) on X, write \(M_t=A_e\) on the representative edge t of T. For **each pair** of designations i,j the following integer sumset is realized on one real cycle, with every adjustment simultaneous:
\[
                   A_i+A_j+\sum_{t\in T[i,j]} M_t .             \tag{2}
\]
The cycle is the two true paths and the designations. The tree alone is an index. In particular there is no cost for returning to a hub that is already the common end. For any nonnegative outside toll the sum of all the edge tolls on T is bounded by the total available outside toll Q. If each pair of some list of labels needs path toll L, doubling T and reading first visits gives at most \(1+2Q/L\) labels, or use the disjoint pairing proof directly. The same holds inside any connected part of T using just its local total.

At scale s with the [moving-pair hypotheses](outside.md#2-meaning-at-a-star-or-a-serial-slot), let d bound the combined reflected deficit. If two labels have tree distance at most \(s/4\) in the true negative toll, then on their entire T path
\[
                   \sum_{\text{nonbare }t,\ \max M_t\le s}
                                       \max M_t\le 2d/\beta .
\]
Use [the third-adjustment lemma](outside.md) on (2), including all units and fixing any unselected slots as specified there. This holds on **every choice of the two trees** in the connected cut. In particular it constrains the union of eligible physical paths well beyond any one prechosen fundamental cycle.

## 5. Scope

In a partial graph first use its actual blocks. A bridge is paid separately. In each block the conclusion applies when its triple LP has value zero, even with only unit edge capacities, since any witness would itself be a positive feasible column. When some triple is available it is also possible to apply the argument to a subset of designations having no triple, retaining all other edges without designating them.

Being contained in a bond alone does not exclude triples. A cube with four vertical designations has a simple cycle using all four, and the two horizontal cycles are connected shores. A nonstar independent cut of size three gives a different kind of obstruction from a large hub. The tree conclusion in the zero case does not assert that all cycles of X go along the two chosen trees. For all possible exterior prices of a given pair use [the exact turn factorization](real_anchors.md#1-exact-factorization).

[Checks](check_pair_tree.py) and [receipt](check_pair_tree.txt) enumerate every triple-free designation set of size at least two in the 2-connected atlas graphs through order seven. They find a connected cut by enumeration, build both spanning trees, test the split hierarchy, verify each lifted cycle against an independent list of simple cycles, and pair every even request.
