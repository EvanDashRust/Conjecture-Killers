# A rank parameter for all nested two-contact sets at once

1 January 2027 UTC. This uses the [cycle-space estimate](expander_basis_moment.md), without assuming a degree cap or a bound on the number of layers of one decomposition. A single number r measures the dimension of the required passage tests on **actual** cycle coordinates. We first give an exact graph statement.

## 1. Simultaneous supports in arbitrary laminar families

Let G be simple and 2-connected. Consider a finite laminar family \(\mathcal A\) of distinct nonempty connected open sets U with exactly two distinct exterior neighbors \(x_U,y_U\), and at least one more site outside U. Laminar means disjoint or included. Keep the edge set \(D_U\) of all edges having at least one end in U. Its only possible exterior contacts are x and y. The parity test
\[
      f_U(Z)=|Z\cap D_U\cap \delta(x_U)|\bmod 2
                             \quad(Z\in\mathcal C(G))
\]
can equally be taken at y by summing parities over U. Here \(\delta(x_U)\) is the star of x. On a simple cycle this test is exactly one when it traverses U between its contacts and has an exterior return. Such a cycle exists. Every component on the remaining sites off \(U,x_U,y_U\) has both contacts by 2-connectivity, and U itself touches both. The joining paths have disjoint interiors.

Write \(r=\dim\langle f_U:U\in\mathcal A\rangle\). For **any** simple-cycle basis, there are r members \(C_1,\ldots,C_r\) such that
\[
                  |\mathcal A|\le2\left|\bigcup_{j=1}^r V(C_j)\right|
                                   \le2\sum_j |C_j|.              \tag{1}
\]
For one nested list the factor two is unnecessary. This accounting allows the cycles to overlap.

Use r columns spanning the image of the map with coordinates \(f_U\), on the given basis. Every nonzero coordinate test is nonzero on some one of them. In the inclusion forest, for each minimal U choose one actual site of U on a selected traversing cycle. For each parent V with sole child U choose a site of \(\{x_U,y_U\}\) inside \(V-U\). Such a site exists by connectedness of V and the inclusion of U. Any chosen cycle with \(f_U=1\) visits this site. All the leaf and unary charges are distinct, since the portions of a parent outside its children are pairwise disjoint in the forest. Branching parents number at most the number of leaves. This proves (1). For one chain the factor two can be removed.

More precisely let \(b_U\) be the shortest length of a simple cycle with \(f_U=1\). It is the sum of two actual minimum distances across the separated sides with their two contacts, including a possible direct edge only in the exterior. For a **chain**, all but at most one of these costs can be charged as
\[
                 \sum_{U\text{ except the largest}} b_U^s
                                    \le \sum_j |C_j|^{s+1}
                             \qquad(s\ge0).                       \tag{2}
\]
Indeed each nonlargest U has its own contact site in its parent's difference and a selected cycle containing the site and witnessing U. In a forest one may charge this way all children of unary parents, and can charge leaves separately using their inside sites. A branching parent need not have a child contact unique to that child. In contrast, on **any linearly independent subfamily** the costs \(b_U^s\) can be charged to distinct basis members to power s. Use a square nonsingular minor on these rows. One nonzero permutation term gives the assignment. This last conclusion needs no laminarity.

## 2. Rates at the two minima

Put \(q=1+1/(1-\delta)>2\) and \(b=(q-1)/q=1/(2-\delta)\) as in [the basis moment theorem](expander_basis_moment.md#1-statements). In either actual 2-connected minimum of order n,
\[
            |\mathcal A|\ll n\left(\frac rn\ln(2+n/r)\right)^b
                          \quad (r>0).                            \tag{3}
\]
Indeed take the [minimum connected representative](expander_quotient_support.md#1-the-support-bound) for the same vector of tests. Every leaf and unary charge is carried on a nonbridge edge of that representative, by decomposing an actual preimage into simple cycles and taking one with the prescribed nonzero coordinate. Its cyclic edge count bounds the number of such sites. Use \(n/N\le2\) and at most one low site. For \(r=0\) the family is empty. The [shortest basis](expander_basis_moment.md) in (2) gives
\[
            \sum_{U\text{ in a chain}} b_U^s\ll_s n
                                       \qquad(0\le s<q-1).
\]
The largest cost is bounded separately by any witnessing basis member. For \(0\le s<q\) the same bound holds on any linearly independent subfamily.

At an ordinary minimum with a cutvertex the argument applies to each of the two true lobes separately. For a chain of connected sets of the stated form directly in the whole graph one may instead use [the restriction to the two lobes](../../astra63/true_nested.md#3-if-g-has-a-cutvertex) before the estimate. A test that has no exterior through path in one lobe is not asserted to be nonzero.

## 3. Two-edge shores and physical series classes

Take connected proper shores of two-edge cuts in a bridgeless graph. On cycles the two edge coordinates of such a cut agree. A series class is the set of edges sharing a given nonzero binary coordinate functional. Any two distinct members form a two-edge cut, since if deleting them left a connected graph one could find a cycle through the first avoiding the second. Conversely such a cut forces equality by parity.

For a single class C, contracting the components after deleting all of C gives a cycle of exactly \(|C|\) edges, allowing a single loop or parallel pair. Indeed the cycle projection is onto the even space of the contraction by lifting odd sites within each connected piece. It has dimension one since every coordinate agrees, with no bridge. In a strictly nested list of shores whose two edges belong to C, each shore is a union of complete contracted vertices. Hence that class contributes at most \(|C|-1\) shores, even with intervening other classes.

Take any list of distinct classes and one coordinate per class, with joint rank r. Surjectivity on these r dimensions forces the cyclic support to contain **every** edge of each class, since some simple cycle has the required coordinate one. Consequently
\[
                \sum_{C\text{ listed}} |C|
                        \ll n\left(\frac rn\ln(2+n/r)\right)^b     \tag{4}
\]
at the actual 2-connected minima. Also, for every \(0\le s<q\),
\[
                          \sum_C |C|^s=O_s(n).                   \tag{5}
\]
For \(s\ge1\) assign each class to one shortest-basis member containing it, and use disjointness of the classes within that member. At smaller s the total number of edges suffices. The maximum individual class has size \(O(n^{1/q}\ln^b(2n))\) by (4), a strict power below a square root. This last conclusion also holds at a cutvertex since the lobes share no cycle.

In particular for a strictly nested chain with h changes of physical series class, \(r\le h+1\), so (4) improves the first estimate in [the all-nesting calculation](../../astra63/all_nested_depth.md#1-statement) to \(O(n(((h+1)/n)\ln(2+n/(h+1)))^b)\). The earlier sublinear bound on h in its actual scope still applies. No step assumes that the different class coordinates are linearly independent. Without a bound on the new dimensions, (3) alone could pay one test per site.
