# Testing a spanning tree with local degree lower bounds

31 December 2026 UTC. An alternative sufficient condition for the finite problem, with an exact reduction to rotations in the subcubic case. The universal existence assertions below are **questions**, not proved facts. All graphs here are simple, finite and connected unless otherwise qualified.

## 1. Forest condition

Call a spanning tree T admissible if
\[
                  d_T(v)\ge \lceil d_G(v)/2\rceil
                                  \quad(v\in V(G)).              \tag{1}
\]
Equivalently one can delete edges F incident at most \(\lfloor d_G(v)/2\rfloor\) times at each v and leave a forest. Indeed, given such a forest, add back enough edges to connect it. At maximum degree three this is exactly the [matching-decyclability problem](https://arxiv.org/abs/1707.02473). In that case the equivalent tree formulation just forbids leaves at vertices of degree three in G.

If every dyadic-free connected graph admitted (1), the conjecture would follow: a tree has a leaf and (1) requires degree at least two at every vertex of original degree at least three. A strengthened question asks also that any **one specified bivalent** can be made internal in such a tree. If so, the [rounded demand](rounded_demand.md) of every connected dyadic-free graph of minimum degree at least two would be at least three: without a bivalent the basic assertion is already impossible, and with one the tree has a unit of slack there. Conversely the numerical inequality by itself supplies no tree.

Consider a dyadic-free graph failing (1), with order and then size minimized in this new class. It is 2-connected: trees work, and the union of admissible trees at a common vertex is admissible because the separate ceilings sum to at least the ceiling after addition. There is no even-even edge. Such an edge could be removed, preserving connectivity and leaving the degree demands unchanged. If all degrees are odd then all are at least three. Delete any edge uv. The demand total falls by two and the resulting graph has an admissible tree. Therefore the original demand total was exactly \(2n\) and G is cubic. Moreover this tree has degree one at u and v and two elsewhere: **every edge lies on a Hamilton cycle** in this particular cubic case. This conclusion is for a minimum failure of (1) with all degrees odd. It need not hold at the actual one-defect or unrestricted order minimum.

If there is an even vertex, delete an incident edge. The demand total falls by one, so \(c(G)=2n-\sum_v\lceil d_G(v)/2\rceil\ge1\). Some vertex is bivalent. On deleting any edge xy at a bivalent y the admissible tree in the deletion is short by exactly one unit at x in the original graph. In particular y is a leaf and x is odd.

## 2. Rotating one missing unit

Start with that tree, calling its unique deficient vertex x. Use any nontree edge xw. Let z be the neighbor of w toward x along their tree path. Replace zw by xw. The result is a tree and z becomes deficient: otherwise (1) holds. Thus z had exactly its demand in the old tree and has degree at least three in G, since its old tree degree was at least two. The move is reversible by using zw with the new deficient end z. All vertices with positive slack retain their exact slack, and no bivalent can be the moving end.

For the rest of the section take a subcubic minimum of failure, either as above or minimal among just subcubic graphs. The cut and deletion arguments remain valid by heredity. Each moving end has two nontree edges. The reached graph of states is a cycle since there are two different choices and each has its inverse. Use **all** moves in this component. Let U be the graph of edges changing status, with just their endpoints. It is connected since consecutive swaps share the moving vertex. It contains both edges at y, by taking w equal to y in the first state. Thus both neighbors of y are possible deficient vertices.

Every U vertex has exactly one incident changing edge absent from the tree, except the present moving end which has two. Each pivot exchanges one omitted edge for another, and is a tight trivalent or a bivalent leaf. A trivalent with slack would have all edges present. Every edge absent at a moving end changes since either move can be made. This covers all vertices by the definition of U. No permanently absent edge meets U. Each site has degree two or three in U. Counting absent incidences shows U has odd order and hence an odd number b of bivalents.

Every edge of U belongs to a matching missing exactly one site of U, and each pivot can be the missed site. Indeed use a state omitting the edge and drop one of the two omitted edges at the moving end, keeping the specified edge. To miss a chosen pivot drop the edge used for its move. In particular the fixed-tree edges must connect the \((b+1)/2\) components of the current forest on U. This count follows by subtracting its \((|U|+1)/2\) omitted edges from the \((3|U|-b)/2\) edges of U. A bivalent of U has either one permanently present edge or none, according as it is trivalent or bivalent in G. A trivalent of U has none.

If G has more than one bivalent, \(b\ge3\). Indeed U itself cannot satisfy (1) when \(b=1\), since no tree can have just one possible leaf. By minimality this forces \(U=G\), impossible in that case. For \(b=3\), exactly one U site is bivalent in G, namely y. The other two bivalents of U have permanent edges because the two forest components on U require a fixed-tree connection. These two permanent incidences belong to a fixed path between the two, internally outside U. In particular any full credit at trivalent sites outside the rotational component still has to work with this connecting path. This is a constraint on possible rotations, not a contradiction. See [the earlier path version](rotation_core.md) for the separate case of a fixed starting point in a longest path.

## 3. Numerical tests

We sampled connected graphs beginning with paths or trees and attempting the remaining edges in shuffled order. An edge is forbidden if its ends have a simple path of one less than a dyadic. All degrees are kept within the trial cap. The first test uses a maximum degree of three. The others alternate caps of three, four, six and the order. These are random searches, with possible repetitions and no exhaustive coverage claim.

| program and arguments | orders | trials | result |
|---|---|---:|---|
| [forest](demand_tests/forest.cpp) 25000 32 | 6–32 | 675,000 | [all admitted a decycling matching](demand_tests/forest.txt) |
| [bforest](demand_tests/bforest.cpp) 18000 30 | 5–30 | 468,000 | [each individual edge could be kept](demand_tests/bforest.txt) |
| [bfpath](demand_tests/bfpath.cpp) 15000 26 | 5–26 | 330,000 | [each individual bivalent could be made internal](demand_tests/bfpath.txt) |

The last two samples overlap in seeds. Within a trial each additional prescription is tested separately. The printed graph on a completed row uses the largest number of search calls for the **basic** condition found there, with no extra prescription. No search result here implies that any pair of graph orders is equivalent, or that the predicates hold above or even throughout a sampled order.

The tree decision searches for a deleting family within the capacities. At a node where fixed edges already give a cycle it fails. An edge closing a path in those fixed edges must be deleted. Otherwise choose a site with an available edge on the surviving 2-core and try each available deletion there, then the case that no further deletion is allowed there. Edges outside the 2-core can always be kept. After the remaining graph is acyclic, restoring edges to form a tree can only help the demands. The first implementation uses a bit set of exhausted capacities and the others use integer residual capacities.

[An independent Python check](check_degree_forests.py) with [receipt](check_degree_forests.txt) uses edge sets and explicit cycle enumeration on the stored graphs. The C++ programs are exploratory, not formal or exhaustive. They use C++17, optimized compilation, and the shown arguments. The runs used Zig 0.14.1 on Windows. The precise shuffles can vary by standard library. They write to the respective base name with suffix `.out` in the working directory.

The [rounded-demand search](demand_tests/half_evo.cpp) with arguments `200 450 25` also tried local edge removals followed by greedily refilling, favoring even ends. No connected cyclic input of value at most two appeared in the [saved output](demand_tests/half_evo.txt). The column labeled min there is the value at the best penalized sample of the row. It need not be the smallest value seen. A separate test stops on any value at most two. The count called tight includes proposals of value three even if not accepted.
