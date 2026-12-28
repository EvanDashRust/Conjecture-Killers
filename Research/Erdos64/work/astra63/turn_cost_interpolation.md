# Rounding by the total turn cost on a circuit

Here is a price lemma on an arbitrary finite multigraph Q. A simple circuit may also be a loop or two parallel edges. Give each edge a real value l, and a nonnegative toll t. At each vertex give the incident half-edges a pseudometric d. For a simple circuit C write
\[
                 j(C)=\sum_{e\in C} t_e+\sum_{v\in C}d_v(i_v,k_v)
\]
where \(i_v,k_v\) are its two incidences there. Suppose each simple circuit has prescribed value \(D(C)\in P\mathbb Z\) with
\[
           0\le D(C)-l(C)\le j(C)\le h,\qquad P>10h.
\]
Then **there exist coefficients** \(p_e\in(P/2)\mathbb Z\) on the original edges with \(p(C)=D(C)\) on every simple circuit. There is no dependence on the order or longest path of Q. Only the total cost along each simple circuit matters.

## Recovering a single coefficient

Suppose a solution exists and e is on a circuit with no different edge belonging to exactly the same family of circuits. Then
\[
                         -2h\le p_e-l_e\le h .                  \tag{1}
\]
A loop is immediate. Otherwise \(Q-e\) has no bridge separating the ends of e, since such a bridge would be its series partner. In the block chain between those ends choose two internally disjoint paths in every block, allowing parallel edges. Each block is a nonbridge. Form two complementary full circuits A,B by using e and concatenating the first paths or the second paths respectively. Let \(C_i\) be the individual block cycles. Then
\[
    2(p_e-l_e)=(D-l)(A)+(D-l)(B)-\sum_i(D-l)(C_i).
\]
Although the number of blocks is unrestricted, \(\sum_i j(C_i)\le4h\). Use A,B and two further full circuits choosing the paths alternately in successive blocks in the two complementary ways. All edge tolls and internal turns on the block cycles are covered by the sum of these four costs. At an intermediate junction the turns of the two block cycles use the pairs on the left and on the right. Their total distance is no greater than the sum of the four cross distances, by averaging the triangle inequalities through the opposite pair. Each cross distance occurs once in the four full circuits. At the two extreme sites use the triangle through the incidence of e. This proves the estimate and (1).

## Gluing across a separation

Induct on edge count, treating the blocks, loops and bridges separately. For a separation into sides with only two common vertices u,v and at least two edges on each side, choose one simple u,v path \(X_0,Y_0\) on each side. We use such separations in 2-connected blocks where each side joins u,v. Complete each side by one marker representing the fixed path on the other side. Give it the sum of the l-values on that path. Copy its two end incidences for the local pseudometrics and assign the marker toll equal to all edge tolls and **internal** turn costs of the path. The smaller circuits now have exactly their lifted data, including j. Thus the induction applies to both sides.

For any two side paths X,Y, the quartet identity
\[
       D(XY)=D(XY_0)+D(X_0Y)-D(X_0Y_0)
\]
holds, since this is exact on l and the discrepancy is a multiple of P of magnitude at most \(2h\). Let a,b be the assigned marker coefficients. Keeping all nonmarker values gives the right answer on each crossing circuit after adding a common adjustment \(c=a+b-D(X_0Y_0)\). If either marker has a series partner, add c to that partner. This adjusts each crossing once, and no internal circuit. If neither marker has a partner, (1) gives \(-5h\le c\le2h\). Since c is a multiple of \(P/2\), it vanishes. This glues the two assignments.

Parallel edges in a 2-connected block on at least three vertices give such a separation by taking the parallel family on one side. A genuine vertex pair cut in a simple 2-connected graph gives one by grouping its components and arbitrarily assigning the edge uv if present. A triangle is immediate. For two vertices and at least three parallel edges use the usual three-arm formula on a triple. The value at any one edge is independent of the other two, since each such formula is a multiple of \(P/2\) and differs from its l-value by between \(-h/2\) and h. This also assigns each pair correctly. The parallel digon alone requires only one equation.

## The simple 3-connected case

For any path A that is one arm of a theta with other arms B,C, define
\[
                  p(A)=\tfrac12(D(AB)+D(AC)-D(BC)).
\]
As in the parallel case this is independent of the other arms by the error bound and modular spacing. Every edge belongs to some theta as a whole arm by 3-connectivity. One way to see this for e is that deleting e leaves a 2-connected graph, so there are two internally disjoint alternate paths.

Every theta arm of length at least two splits into two shorter theta arms. With ends u,v, use connectivity after deleting u,v to join an interior point of the arm to an interior point of the other arms, one of which has an interior by simplicity. Stop at first and last relevant hits so the connector is internally off the theta. If it meets B, use two internally disjoint alternatives to each half of A. One follows the appropriate prefix or suffix of B and the connector. The other uses all of C with the remaining half of A. These also miss that half internally. The values assigned to the two shorter arms sum to the value on A. Indeed l is additive there, and the discrepancy is a multiple of \(P/2\) of magnitude at most \(5h/2\). Induct on arm length.

Finally every cycle has an ear, allowing a single chord. An outside component has at least two attachments, and for a spanning cycle the minimum degree forces a chord. Its two arcs are theta arms and by definition their assigned values sum to the cycle value. This completes the proof.

In a physical projection the natural d's are shortest distances within each unit component, including coincidences. The tolls are needed only for the two-vertex separation proof, and can initially be zero.


## Why simultaneous metric control matters

Uniformly small independent rounding errors alone need not suffice. Take a cycle of 33 sites with every edge doubled, and put l equal to 31 on each occurrence. Prescribe 64 on each parallel pair, and 1024 on each complete circuit around the cycle. These are all the simple circuits. Both discrepancies are in \([1,2]\) and the prescribed values are multiples of 64. An additive assignment would give equal coefficients on parallel occurrences by switching on the full circuit. It would therefore give 32 on every occurrence by the digons, hence 1056 on the full circuit, impossible. This is only a numerical countermodel when the shared metric-and-toll assumption is omitted. It does not meet the stated physical interval hypothesis of a link model.
