# Simultaneous detection with one forbidden edge

Use finite loopless undirected multigraphs, coefficients in the binary field, arbitrary edge signs in that field and the [signed graph theorem](signed_graph_cover.md). Balanced means sign sum zero. Circuits are simple cycles, including the two-edge case with distinct parallel edges.

**Theorem.** One can give nonnegative weights to balanced circuits, with load at most **6375** on each edge, so that the following holds simultaneously for every edge c (also allowing no forbidden edge) and every binary linear test f on the cycle space.

If at least one balanced circuit avoiding c has f-value one, such circuits have total weight at least one.

In particular this pays for any feasible prescribed turn at a trivalent site. Test use of the first edge and forbid the third. The forbidden edge may also be arbitrarily far from the tested edge.

## 1. Making c a chord

Identify the nonzero edge coordinate functionals up to equality, picking one representative of each. There is a distribution on spanning forests in which **each representative** is a chord with probability at least one third. Here a spanning forest has one spanning tree per connected component.

For a subset S of representatives the rank of its coordinate functionals is the binary cycle dimension of the multigraph obtained by contracting all components of \(G-S\), keeping loops. Indeed projection gives just its cycle space. To lift an even incidence pattern, inside each contracted component pair up all odd sites and add their connecting paths modulo two. The contracted graph has no cuts of size one or two, since one would give a zero or repeated coordinate. Each connected component with at least two vertices has minimum degree at least three, hence cycle dimension at least a third of its edge count. For a singleton all loops are independent. Thus the rank is at least \(|S|/3\).

For any nonnegative weights greedily take independent representatives in decreasing order. At each prefix the number chosen equals the rank, so by summing against the successive weight differences the weight is at least a third of the total. Independence of the chosen coordinates means the chosen set can be omitted by a spanning forest, by the same projection formula. Finally take the convex hull of forest omission vectors on the representatives and minimize
\(\sum_i (1/3-p_i)_+^2\) there. If positive, apply the preceding fact to weights \((1/3-p_i)_+\). Moving toward the resulting vector has strictly negative derivative, impossible. This proves the distribution claim.

## 2. Two experiments

Reserve cost 33 for the original signed theorem on G, covering tests with no deletion or with c a bridge. For any other c its representative is avoided by exactly the same circuits, so assume it is the representative. Choose T from section 1. We analyze on the event that c is a chord. Both experiments are run for all T and use no knowledge of c or f.

* Take a uniform binary combination of the even fundamental cycles of T, decompose into edge-disjoint simple circuits and use four times the expected occurrence weights. All circuits are balanced and the cost is at most two per edge. If some even column other than c tests one, the two conditions that the vector tests one and is zero at c are consistent, hence have probability at least one fourth. In that event some constituent tests one and all avoid c.
* Form the full overlap graph F of chords of T, using a common tree edge as adjacency. Mark the odd columns as terminals. Sample U by [terminal disagreement](terminal_disagreement.md). Apply the signed graph theorem to T with **only the chords in U**, at multiplier 64. The cost is at most 2112 per edge.

To justify the second experiment suppose a witnessing circuit exists but the first experiment's even-column condition fails. In its fundamental expansion c is absent. The chords used all belong to one component of \(F-c\), since otherwise the circuit splits into nonempty edge-disjoint even-degree subgraphs. There are an even number of odd columns and their f-values sum to one. Thus some two differently valued odd columns are connected in \(F-c\). With probability at least \(1/64\), c is absent from U and such a disagreement exists in \(F[U]\). This need not be the same pair. The forest T is still spanning, and the overlap graph for the restricted graph is exactly \(F[U]\).

Here we use the constructive direction of the signed graph proof. On any spanning forest, a disagreement between odd columns in the same full overlap component **ensures** the experiments there give weight at least one to balanced circuits testing one. Indeed their failure forces vanishing on even columns and agreement in every component, by sections 1–4 of that proof. Equivalently this gives the existence of a witness in the restricted graph, so the theorem there applies. Restrict f by extending vectors by zero on missing edges. The multiplier now gives at least unit test weight in expectation.

Multiply both experiments by three for the chance that c is a chord. The combined bound including the reserve is \(3(2+2112)+33=6375\). As in the original theorem, components cause no issue. In particular this is **one** family for all tests. Paying separately in each deletion would give a bound depending on graph order.

## 3. Turn availability and physical prices

In a simple 3-vertex-connected graph let a,b,c be the edges at a trivalent vertex. The turn ab is feasible except exactly when the sign functional on G is the coordinate of a or of b. To see this, \(G-c\) is 2-vertex-connected, since deleting any vertex in G leaves a 2-connected graph and deleting one edge from that graph keeps it connected. On \(G-c\) the a-coordinate is nonzero and the full overlap graph connected. Indeed any two distinct chords lie on a common simple cycle by 2-connectivity, and its expansion puts them in the same component. Thus if there is no balanced circuit using a there, the coordinate vanishes on every even column and is constant on odd columns. It must equal the sign functional there. Passing back to G adds at most the c-coordinate and \(a+c=b\) as functionals. Conversely either listed functional rules out the turn.

Distinct edges have distinct nonzero coordinates by 3-edge-connectivity. With length parity as sign in a simple 3-connected cubic graph, there is **no** exceptional edge e. Otherwise \(G-e\) is bipartite and the two ends of e belong to the same side, by considering a return path. The two side degree sums then differ by two modulo three, impossible.

For a physical application allow a trivalent quotient with distinct named ports and disjoint connected regions. Give each unordered pair of ports a menu of paths within its own region between the corresponding actual ends, containing all step-two prices from d to b of one parity. The regions have no other role in the lift. Links have private interiors outside all regions and fixed positive lengths l. Assume the turn parities are sums of port bits within each region (equivalently the three parities there sum to zero). Add the two incident port bits to the parity of each link as its sign. For a simple quotient cycle the sum of signs is then physical parity. Assume every lift is a simple cycle, automatic for a simple quotient and disjoint regions with actual simple paths, allowing a zero path at coincident ends. For parallel links also check that two different links do not give the same physical edge.

For turn ab at v put
\[
           s_{v,ab}=b_{v,ab}-2d_{v,ab}-(l_a+l_b)/2 .
\]
Each balanced simple cycle can vary independently through every even physical price from its minimum to maximum. The minimum is at least four in a simple physical graph. Consequently if the physical graph is dyadic-free, every such cycle has strictly negative sum of these scores. The theorem implies
\[
          \sum_{\rm feasible} (s_{v,ab})_+
          \ \le\ 6375\sum_{\rm feasible}(-s_{v,ab})_+ .
\]
Indeed each feasible turn has weight at least one, at most the load of one of its edges. This also works when only the **bonus** of an available replacement requires using one specified link and avoiding one other, provided all bonuses on one circuit can be realized together and the lower price and grid conditions are checked. The theorem cannot pay for a witness requiring two unrelated edges both present. Nor does edge-sign linearity follow from trivalence alone.

This is a written argument. It does not create positive scores at bare vertices or establish that a region used twice has compatible paths.
