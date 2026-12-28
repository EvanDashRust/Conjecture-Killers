# Sparse labels cannot dominate within two steps

Let G be a finite simple logical graph in the [real weak-interval setting](sparse_label_rank.md). Thus each edge is bare with price one or active with a chosen physical interval \([a,2a+1]\), \(a\ge1\). All simple circuit sums lift independently and avoid dyadics. Work below the one-defect minimum N as in that setting. The order used for the projections is the logical order. The costs used in their lifts count actual edges.

Let H include every site of logical degree below three. It can contain any additional sites, of any degrees. Let R consist of the vertices at logical distance greater than two from H, with infinite distance allowed. There is an absolute constant C such that
\[
                         |V(G)|\le C(|H|+|R|).                   \tag{1}
\]
In particular in any growing sequence with \(o(n)\) labels and losses together, **linearly many sites have distance at least three from all those labels**. No degree cap is made on any site. The result applies to each opened atom at the additive first failure, including when the qualifying widths are bounded but the actual prices are uncontrolled. It does not assume a positive fixed slope on the actual maxima.

Here is one value in terms of the balanced-subdivision constant K of [the connector bound](signed_connector_packing.md), given by
\[
                         C=(4+7(3K+12))^{22}.
\]
K itself is not evaluated here. We prove (1) by enlarging the label set a bounded number of times. This avoids counting the neighbors of an exceptional vertex by a degree bound.

## Eliminating short power connectors

Put \(H_0=H\cup R\). All sites are within two of \(H_0\). For increasing i define the following sets on the original logical graph by
\[
       S_i=N_G(H_i)\setminus H_i,\qquad
       T_i=V(G)\setminus(H_i\cup S_i).
\]
Every site in \(T_i\) has distance exactly two from \(H_i\).

At step i take a maximal family of paths between **distinct** sites of \(H_i\), internally disjoint from \(H_i\) and one another, of lengths three through eight, whose chosen through intervals contain a power. Here the interval of a path is the sum of the designated edge intervals. All endpoints may be reused. Each path has signed cost at most eight, and the paths are private since their open logical supports are disjoint. The [packing bound at B equal to eight](signed_connector_packing.md#interval-connectors) gives at most \((3K+12)|H_i|\) paths. Put all their internal sites in \(H_{i+1}\) together with \(H_i\) and all sites outside it with at least two neighbors in \(H_i\). The last set has size at most \(3|H_i|\) by [two-step projection](sparse_label_rank.md#dealing-with-unbounded-degree-centers). This gives the required factor per step.

**Clean test at i.** For a path of three through eight edges with ends in \(H_i\) and every internal site outside \(H_{i+1}\), its chosen interval misses the dyadics. Otherwise we could add it to the family. If the endpoints coincide and it is a simple circuit, this follows directly. Short tests with distinct labels and with repeated labels will therefore use exactly the same price arithmetic. In particular a four-edge path of this kind is impossible. With no active edge it has price four. With one or more active edges its signed cost is at most two, enough for a dyadic. The same four-edge exclusion holds on every logical simple circuit.

## Persistence through a bounded number of layers

The sets \(T_i\) decrease. At \(v\in T_{i+1}\) there is exactly one neighbor in \(S_i\). Existence uses distance two, and two such neighbors give a four-edge test through v, since neither neighbor is in \(H_{i+1}\). At \(v\in T_{i+2}\) this same neighbor remains its unique \(S_{i+1}\) neighbor. It cannot have entered \(H_{i+1}\), since v misses that set and all its neighbors. Thus v has at least two other neighbors in \(T_{i+1}\). In particular all its neighbors in \(T_0\) are in \(T_{i+1}\), by following the unique contact across the intermediate layers.

For \(v\in T_j\), \(j\ge2\), denote its unique \(S_0\) neighbor by \(f(v)\) and choose an \(H_0\) neighbor of \(f(v)\). The site \(f(v)\) lies outside \(H_j\). Distinct \(T_0\) sites with these assignments at the ends of any simple two-edge path in \(T_0\) have different f-values, since a common neighbor would make a logical square.

## The five and six tests force bare edges

For \(v,w\in T_3\) joined by an edge with \(f(v)\ne f(w)\), extend the edge on both sides through the assigned sites and their chosen labels in \(H_0\). This gives a five-edge test at zero. All internal sites are distinct and outside \(H_1\).

There cannot be two or more active edges, since then the signed cost is at most one. With just one active edge of price interval \([a,2a+1]\), the five-edge interval is \([a+4,2a+5]\), of signed cost three. Avoidance requires \(a+4=P+1\) for the preceding power P, so the top endpoint is \(2P-1\).

Extend the middle edge by one more \(T_0\) edge, keeping that one active edge in the test. If it is on an end arm extend at the opposite end. If it is the middle edge extend at either end. An extra neighbor other than the previous vertex is available in \(T_2\). Its assigned site is distinct from that of the opposite endpoint by the square exclusion. So this is a valid six-edge test, using the two **endpoint** arms only. If the new test gained another active edge the signed cost is at most two. Otherwise the interval just moved up by one and reaches \(2P\). This proves that the entire five-edge test was bare.

If \(f(v)=f(w)\) the triangle through that site forces all three edges bare, since even one active edge would have signed cost at most one on the triangle. Also, any \(v\in T_4\) has two neighbors in \(T_3\) with distinct f-values, at least one different from \(f(v)\). Thus both edges of its chosen arm are bare as well.

Consequently on **any simple four-edge path in \(T_4\)**, the f-values at the ends must agree. Otherwise the two assigned arms give an eight-edge bare test at zero. The result concerns the intermediate sites in \(S_0\) themselves, not just their outside labels.

## The surviving deep component would have to be a triangle

Suppose \(v\in T_{20}\). Every walk of at most ten edges from v within \(T_0\) stays in \(T_{10}\) by persistence. There is no simple path of nine edges in \(T_4\). Indeed for consecutive sites \(v_0,\ldots,v_9\) on one, choose \(i=0\) or 1 with \(f(v_i)\ne f(v_{i+1})\), possible by the two-step distinction. Write these two distinct f-values as A and B. The four-step equality gives \(f(v_{i+5})=B,\ f(v_{i+8})=A\). The simple circuit
\[
 A,v_i,v_{i+1},B,v_{i+5},v_{i+6},v_{i+7},v_{i+8},A
\]
has eight bare edges.

The entire component of v in \(T_0\) therefore lies within eight steps of v and in \(T_{12}\). It has minimum degree two and contains a cycle. On any cycle of length at least five, the four-step equality propagates cyclically. Unless its length is divisible by four this violates the two-step distinction. Four and eight are excluded, and longer multiples have a nine-edge path. Thus all cycles in the component are triangles.

If a triangle has an edge from one of its sites x to an outside neighbor y in this component, take a further step from y to a neighbor z other than x. Square exclusion keeps z off the triangle. Starting at either other corner of the triangle, traverse both edges through the other corner to x and then take \(x,y,z\). The four-step equality makes both starting f-values equal to \(f(z)\), impossible. The component is precisely a triangle.

## The triangle has no legal continuation

Write \(v_1,v_2,v_3\) for this component and \(A_j=f(v_j)\). The three sites \(A_j\) are distinct by the two-step distinction, and pairwise nonadjacent by square exclusion. They lie in \(S_5\) outside \(H_{12}\) and have exactly one neighbor in \(H_6\), their assigned \(H_0\) neighbor. Indeed a second such neighbor would put the site in \(H_7\).

Call a neighbor of \(A_j\) in \(S_5\) a mate. It lies outside \(H_6\) by the preceding observation. The path from the assigned label through \(A_j\) and its mate to a label of that mate in \(H_5\) is a three-edge test at level five. It forces all three edges bare. Two different \(A_j\)'s cannot have a common mate by the four-edge test between their labels at this same level. Nor can they have distinct mates. Taking both mate arms, the edges \(A_jv_j\), and the **two** triangle steps between the chosen corners would give a bare eight-edge test at level five. All its internal sites are distinct and outside \(H_6\). Thus at most one of the three sites has a mate.

Choose one without a mate, say A at corner x. It has a neighbor w different from x in \(T_5\) since it has degree at least three, only one neighbor in \(H_5\), and none in \(S_5\). The neighbor w has \(f(w)=A\) and lies outside the triangle by uniqueness of its three assignments.

Now w has two neighbors in \(T_4\) with different f-values. Choose z among them with \(f(z)\ne A\). Choose another triangle corner y with \(f(y)\ne f(z)\). These choices give the eight bare edges
\[
     H_0,\ f(y),\ y,\ x,\ A,\ w,\ z,\ f(z),\ H_0
\]
where the two endpoint symbols denote the actual chosen labels. The \(T_0\) sites w,z cannot meet the triangle since it is an entire component. The three indicated \(S_0\) sites are distinct. This contradicts the clean test at zero.

## Closing the count

We have \(T_{20}=\varnothing\). If v lies outside \(H_{22}\), it belongs to \(S_{20}\) and has exactly one neighbor in \(H_{21}\), its \(H_{20}\) contact. Otherwise it would have entered \(H_{22}\). At least two other neighbors are outside \(H_{21}\), hence in \(S_{20}\). They give a four-edge test via v at level 20, impossible. Thus \(H_{22}=V(G)\). Multiplying the enlargement bounds proves (1).

The use of uniform short comparisons stops here. In particular this does not say that sparse labels have only sublinearly many neighbors. It forces a positive population outside their two-neighborhood. The next issue is whether the same mechanism can force arbitrarily deep regions or bound the access to such labels from the particular optimizing rim.


## Finite controls

Run `python -B check_signed_labels.py` with assertions and compare the [receipt](check_signed_labels.txt). The local controls test the three- through six-edge price calculations, all equality partitions consistent with four-step repetition and two-step distinction on the short path, and the distinctness of the contacts in the final triangle tests. The same run checks the [parallel connector](signed_connector_packing.md), [four-position](signed_arm_access.md) and [complement placement](arm_complements.md) calculations. It does not certify the balanced subdivision theorem or the arbitrary-order graph deductions. The results here are written proofs under the stated inputs, with no new Lean claim.
