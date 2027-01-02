# A short ordinary path between saturated diagonal cells

2 January 2027 UTC. Use [Vivian 929](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab21524a86ddc1e0227eb42c75ce00c25f2b5d85/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-929.md) and [930](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab21524a86ddc1e0227eb42c75ce00c25f2b5d85/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-930.md). Here the selected cells are the five- and six-site cells obtained after setting aside the possible doubly collared one. Carry out the following test **before** contraction in the true dyadic-free graph.

## 1. At most four exceptional cells

Suppose there are at least 14 selected cells. In the graph missing just the two hubs s,y one can set aside at most **four** of them so that any two of the remaining cells have distance at least 11. The distance test allows a path to visit the set-aside cells. In fact the short connectors use at most one of two separate price tests as follows.

An ordinary connector means a path of positive price d between different cells, otherwise avoiding its two endpoint cells and missing both hubs. The only possible end types are the contacts \(p,c,w\) and the respective tips \(u,z\) of the two kinds of single triangle. At price at most ten a third selected cell can be taken completely disjoint from the path and its endpoint cells, since the path has at most eleven sites. It supplies both a three-edge arm and
\[
                              s-v-p-w-c-b-y
\]
of length six. Use either one for a closing via the two opposite hubs. All other legs have the true contact-to-hub prices of Pass 929. With the new option the **only** entries surviving the power test through price ten are
\[
                         (p,p,3),\qquad(c,c,3),\qquad(u,z,10)
\]
and their reflections. Indeed the former mixed p,c price four closes with \(3+6+3=12\), and the w,w prices three and four close with \(3+6+4=13\) and \(3+6+3=12\). The original table excludes all other entries. These are necessary patterns; none is presumed to occur.

Every one of these remaining connectors misses every third selected cell. A first approach to such a third cell would have price strictly smaller than the whole connector, and in the case of cost ten its starting tip u or z admits no such shorter price to **any** other cell. The same observation applies to a connector of price three.

### Price three

A p,p connector of price three supplies a simple s,y path of length eight by the 2- and 3-edge endpoint costs. Similarly for c,c. Two such connectors on disjoint pairs of cells have disjoint interiors: each of the two open sites of a three-edge connector sees one of its endpoint cells, and no other cell can use that site as a neighbor. Their s,y lifts therefore close to sixteen. Thus after picking one such connector, its two cells meet the support indices of every other one. If a spare single-triangle cell is available, it supplies a seven-edge return; a p,p connector closes to sixteen already by \(3+2+7+4\), and similarly c,c.

### Price ten

Two u,z connectors at price ten on disjoint pairs of cells must also miss one another internally. Orient both u to z. At a common open vertex let their two incoming lengths be a,b. The two u tips could be joined at cost at most \(a+b\) and the two z tips at cost at most \(20-a-b\). One cost is at most ten. Loop erasure gives a forbidden same-tip-type connector, since all open parts miss the four endpoint cells. Thus two such connectors on disjoint pairs would instead give disjoint s,y routes of length \(3+10+3=16\) and close to 32. Pick one pair to meet all of them if present.

Setting aside at most four cells as stated is now sufficient. For an actual shortest path between remaining cells the interior misses the two endpoints' cells. Any price at most ten would be one of the excluded configurations on that very pair. This proves the distance claim.

## 2. A stronger separation for the price-three pair

In fact at most one unordered cell pair can carry a price-three connector. If two pairs share just one cell, their other ends either have the same type, or have types p and c. For a common end contact concatenate through that contact. At the other two cells this gives a walk of cost at most six. If the two approaches meet before that contact, the only possible common internal site is the first neighbor from the common contact, by the no-shared-neighbor property across cells. With this common site use the two shorter tails. The resulting connector costs four or six, impossible.

If the two contacts in the shared cell differ, one is p and the other c. Go between them inside the common cell via its w. The two connectors cannot meet off the shared cell at their first neighbors, since a single outside site cannot see two different contacts of the same saturated cell. The other possible meetings are excluded by the same restrictions. This gives a true p,c price of eight between the other two cells, also impossible. Finally two three-edge connectors of the **same** type between the same cells need not be excluded here. Nothing in this proof counts distinct paths as distinct pairs.

## 3. Consequence for the signed contractions

Apply Vivian's signed hub deletions only to cells remaining after this selection, retaining the original hub-degree guard. In any resulting simple cycle of length T with \(k_0\ge2\) contracted visits, each intervisit portion avoiding the hubs costs at least eleven. There are at most two portions via the hubs. Every such portion costs at least two by the absence of direct cross-cell edges. Thus
\[
                         T\ge11k_0-18.                         \tag{1}
\]
In particular with \(k_0\ge3\), the sum U of all maximum turn prices is at most \(5k_0\le T\). Equality would require \(k_0=3,\ T=15\), which is not a power of two. At a dyadic T with three or more visits every genuine lift with any positive turn is then strictly between T and \(2T\). This is an important **limitation** on trying to close the signed contractions by reaching the next power with internal cell menus alone. The original S and Y degree rules and the separate one- and two-visit tests still apply.

For a simple path meeting distinct cells successively off both hubs the same proof pays eleven per intermediate portion. It is a lower bound on physical length, not a power-free conclusion for an arbitrary auxiliary graph.
