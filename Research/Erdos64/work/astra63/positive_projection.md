# A forest of zero coefficients and a positive projection

Use the [whole-circuit hypotheses](whole_circuit_width.md). Keep the assigned sums p. There is an assignment with **all individual coefficients nonnegative**. One may contract the zero-price edges of Q. They form a forest, and the remaining positive multigraph has no subdivision of \(K_4\). Each of its simple circuits still has exactly a power as its assigned sum.

## Class totals

For edges on circuits, partition by equality of the families of simple circuits containing the edge. For a class X fix an edge e. In the chain of blocks of \(Q-e\) between its two ends, the bridges are exactly \(X-e\). A loop is instead a singleton of prescribed positive price. In each other block choose two internally disjoint passages, as in [the interpolation estimate](turn_cost_interpolation.md#recovering-a-single-coefficient), using the bridges unchanged. Denote the two full complementary circuits by A,B and the cycles inside the nonbridge blocks by \(C_i\). Then
\[
             2p(X)=P(A)+P(B)-\sum_i P(C_i).
\]
Every circuit containing e uses X entirely. Each \(C_i\) is wholly contained in the symmetric difference of A and B. Again take the two complementary alternating full choices. At a junction of two consecutive nonbridge blocks use the sum of the four cross distances to pay both separate turn lengths. At a chain end or a junction with a bridge, use the two full choices through its fixed incidence to pay the one local turn. Thus \(\sum j(C_i)\le4h\) with h the largest shortest cost of these four full circuits.

Each full circuit meets all the block cycles and all the full circuits. Thus their smallest power M satisfies \(M>10h\) by the width hypothesis. The displayed equation gives \(p(X)\in(M/2)\mathbb Z\) with
\[
                  -2h\le p(X)-\ell(X)\le h.
\]
In particular \(p(X)\ge0\), and if it vanishes the lower cost of this entire class is at most \(2h\). One representative can receive that full p-value, with zero on the other edges. Bridges receive zero. All sums on projected even sets are unchanged.

## Topology after contraction

There is no cycle wholly among zero edges. Every projected simple circuit in the multigraph obtained by contracting them lifts by the unique tree turns to a simple circuit before contraction with the same assigned value. Thus its value is a power. If there is a subdivision of a four-clique, name its four triangle sums \(P_1\le P_2\le P_3\le P_4\). Each pair of triangles has one shared positive branch, so the quadrilateral obtained by symmetric difference has sum strictly below the two triangle sums added. Being a power it is at most the larger individual one. The three distinct quadrilaterals therefore have sums at most \(P_2,P_3,P_3\), using pairs 12,13,23. Their total is strictly below the total of the four triangles, though both use every branch twice. This contradiction proves the assertion.

These are arithmetic coefficients, not single available prices. The newly contracted links would be bridges of the enlarged light graph by the forest condition. A later upper switch on such an edge would still need actual prices with the correct gap bound.
