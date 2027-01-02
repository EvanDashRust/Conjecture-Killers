# A degree-preserving diagonal comparison beyond every octagon

2 January 2027 UTC. Use the actual diagonal bank of [Vivian 929–934](https://github.com/EvanDashRust/Conjecture-Killers/blob/29af86807c4197f5e78b044bb994f179bfa62e46/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-934.md). Instead of identifying the whole cell, keep its \(p,w,c\) path, all triangle tips and every ordinary incidence, remove the \(v,b\) pair, and match across different cells. This works even if every bare cell supports the private outside eight of Pass 934.

## 1. The remaining port distances

Take at least 14 of the five- and six-site cells of [DiagonalSpacing](DiagonalSpacing.md). Leave alone its at most four exceptions and the at most one cell with the opposite-hub length-two leg of [Vivian 933](https://github.com/EvanDashRust/Conjecture-Killers/blob/483457a17668b69a5be7ed6001087111fdc3c2d6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-933.md). Keep at least three intact arms in total, counting any already set aside. Select any of the remaining indices. In the **original** graph delete the two sites \(v_i,b_i\) at each selected index to obtain G. Write p,c for the two ports of a cell. In G,

* two ports of one selected cell have distance exactly two,
* two ports of different selected cells have distance at least eight,
* any path between different selected cells avoiding both original hubs costs at least eleven.

The first assertion uses the retained w, and absence of the p,c chord in the original. The last follows from DiagonalSpacing §1. For the middle assertion both selected ports are at distance at least four from the set of hubs. Indeed on a path to its first hub use the last contact of the starting cell. From w or a tip it costs at least three more edges by Pass 933, and reaching that contact from the starting port already costs at least one. For a last contact at either p or c, price two was excluded by the exceptional choice or an old square. Price three from p to s closes to eight with the true price five inside its cell. Price three from p to y closes to eight using p to s at two and a spare s,y arm at three. Use the reflected choices at c. A spare avoiding a three-edge path is available in the original bank. Thus both approaches to the hub set cost at least four. This includes paths meeting another selected cell first, or reaching the opposite port of their own cell before leaving it.

## 2. Arbitrary rings

Partition the selected indices into one or more cyclic lists, each of size at least three. Choose either ordering of the two ports at each index. Join the second port to the first at the next index in its cyclic list by a **new edge**. No index is repeated. In particular every selected port regains exactly its original degree, and the new graph is simple by §1. Only the hubs lose incidences; they each keep at least three. Thus in the true minimum every nonempty selection gives a strictly smaller admissible graph, losing exactly twice the number of selected indices in order. It has a dyadic cycle.

**No such cycle has price four or eight.** Split it at its r new edges, \(r\ge1\). The r intervening paths belong to G. Let j of them have ends of different indices. Since each new edge is on a matching and the cycle is simple, the other paths join the two different ports of one index. Therefore
\[
                   T\ \ge\ r+8j+2(r-j)=3r+6j.                 \tag{1}
\]
If \(j\ge1\) this is at least nine. Otherwise the alternating order of matching edges and visits to opposite ports traces an entire ring, so \(r\ge3\), again giving at least nine. An intervening path can use other selected ports internally. This has no effect on the estimates. The conclusion applies to **every** ordering and orientation, including mixed banks of either kind of collar. It does not assert absence of an octagon for the different surgery contracting a whole cell.

For \(T=16\), if every ring has at least six indices, there is exactly one path with ends of different indices and \(1\le r\le3\). All other intervening paths stay between paired ports. A cross-index path of price at most ten has to meet a hub. A simple cycle of any length with j cross-index paths also satisfies \(T\ge 3r+9j-6\), since at most two of these paths can meet a hub.

## 3. A second family, with two units per new connection

Choose a simple cubic graph of girth at least five. Assign one selected cell to each of its edges, orienting its two ports arbitrarily toward the two ends. This includes the Petersen graph on ten vertices for a selection of fifteen cells. Make a new site for each cubic vertex and connect each assigned port by an edge to its indicated new site. Do **not** add the edges of the cubic graph. With t selected cells the comparison adds \(2t/3\) sites to G, for a net decrease \(4t/3\) from the original. The new sites are cubic, every remaining old ordinary degree is restored, and the hubs have the same guards as in §2.

Split a dyadic at the r new sites. Each occurrence consumes two edges and uses two different cell indices, by simplicity of the cubic graph. Again let j of the interposed G paths join different indices. Then
\[
                              T\ge4r+6j.                       \tag{2}
\]
If \(j=0\), the cycle traces a circuit in the cubic graph with distinct new sites, so \(r\ge5\). Thus the first possible power is again sixteen. At \(T=16\) exactly one of the G paths joins different indices, \(r\le2\), and either

* \(r=1\), with one G path of length fourteen, or
* \(r=2\), with a paired G path of cost two, three or four and a cross-index G path of cost ten, nine or eight respectively, the latter using a hub.

For the two-site case the paired path uses the cell assigned to the edge between those sites. The other two endpoints belong to different cells because a second edge between those sites is unavailable. These are structural necessary conditions, not existence assertions at sixteen.

The argument does not lift a cycle around a new ring or a new cubic vertex to a simple cycle using many copies of the original hubs. Such a lift could revisit a hub. Its force is to restrict the **first possible** witness and the number of new links a small witness can use. An absolute bound on the bank remains open.
