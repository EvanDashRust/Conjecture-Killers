# Assigning opposing physical passages to distinct basis cycles

2 January 2027 UTC. This makes [OwnerRank](OwnerRank.md) constructive at full stars. There is one charge per basis cycle across all selected nodes, including nested ones. Every assigned cycle carries both a real interior request and a real exterior request for its region. For disconnected exteriors the exact deduction in §4 permits one global connecting forest, regardless of how often names recur. There is no forbidden-cycle assumption in the graph argument.

## 1. Inside and outside measurements

Let X be finite simple with a basis \(\mathcal B\) of its binary cycle space consisting of simple cycles. For an actual connected region Z take its whole boundary \(M=N_X(Z)\) of at least two vertices. Keep **all** edges with an end in Z on the inside and all other edges outside, so the shared sites are in M. Group M into nonempty categories in any fixed way. No actual identification is made in X.

At a simple cycle C record the parity of all its inside incidences in each category, obtaining an even binary vector \(f_Z(C)\). This equals the parity vector of the outside incidences because every physical vertex has even degree on C. Split C at **every actual visit** to M. The vector is the sum of the two-end vectors of its proper inside passages between different categories, and separately the analogous sum for its outside passages. Outside passages may have one edge. Segments with both ends in one category give zero. A cycle meeting just one boundary site has zero vector. This use of the two sides cannot be made after simply deleting some of the incidences at Z.

Choose a tree on the category names. Its edge vectors (ones at the two ends) are a basis of the even vectors, by leaf stripping and dimension. The coefficient of edge e in a vector is parity on one side of the split at e, since exactly one tree edge crosses that split. Denote this functional applied to \(f_Z\) by \(l_{Z,e}\).

## 2. The common assignment theorem

For each member of any finite list of regions choose the tree just described and retain a subset \(K_Z\) of its edges. Suppose the functionals
\[
                             \{l_{Z,e}: e\in K_Z\}
\]
over **all** regions are linearly independent on the cycle space. The regions need not be disjoint. Then the following choices are possible.

* Partition a sublist of exactly \(\sum_Z |K_Z|\) different cycles of \(\mathcal B\) into lists \(\mathcal B_Z\) of size \(|K_Z|\). Each list is a basis on the indicated coordinates at its own Z.
* In each list one can match the retained edges to the cycles bijectively so that for the matched cycle there is an actual inside passage across the split at e and also an actual outside passage across the **same split**.
* Alternatively, choose one actual inside passage and one actual outside passage on every assigned cycle so that the inside pairs, together with the unretained tree edges, form a spanning tree on the categories. The same is true of the outside pairs and the same unretained edges.

The last two selections need not be identical. In either one a designated inside and outside passage on a cycle are edge-disjoint and their open parts miss M. They need not have identical physical endpoint pairs. Different basis cycles might share many physical edges.

**Proof.** Form the binary matrix with one row per retained functional, evaluated on the actual basis cycles. Independence gives a nonsingular square minor on a selection of columns and all rows. Expand the determinant by row blocks, one block per Z. At least one partition of the columns has nonzero product of square block determinants. This gives the first assertion. A nonzero term in the ordinary determinant at a block matches each row to a column on which it is one. The two descriptions of its parity in §1 give the second assertion.

For the third, expand each column in its own block as the sum of projected inside-passage vectors. By multilinearity some choice of one summand per column has nonzero determinant. These chosen vectors are independent modulo the unretained tree vectors. Together with those vectors they form a basis of the even space, which for two-end vectors is exactly the condition of being a spanning tree. Apply the same argument again with the outside-passage sums on these same columns. The two choices can be read on each original cycle because the lists of inside and outside portions were fixed before choosing. This proves the theorem.

## 3. Quantitative and nested consequences

For a split e let \(d_e\) be the minimum inside passage price across that split and \(h_e\) the analogous minimum outside Z. On the chosen rows both are finite. For any nonnegative increasing real function F the second selection gives
\[
                        \sum_{Z,e\in K_Z} F(d_e+h_e)
                                    \le\sum_{C\in\mathcal B} F(|C|).        \tag{1}
\]
When all edges at Z are retained, write \(a_1\le\cdots\le a_r\) for the sorted inside minimum spanning tree weights on the categories, using least actual prices per category pair, and \(b_1\le\cdots\le b_r\) for the corresponding outside weights. Incomplete graphs of available pairs are allowed; the assertion guarantees connectivity. With the third selection, for every \(q\ge1\)
\[
                   \sum_{i=1}^r(a_i+b_{r+1-i})^q
                             \le \sum_{C\in\mathcal B_Z}|C|^q .             \tag{2}
\]
Indeed in any spanning tree the sorted weights dominate the minimum spanning tree weights termwise (count the threshold components). For two lists the sum of powers of their paired sums is smallest in opposite orders, by the two-element exchange inequality for increasing increments of a convex function. On each actual cycle the two chosen costs sum to at most its length. The same reasoning works for a partial block by making the unretained tree edges free on both sides and contracting them for this numerical comparison.

To apply §2 in the full-incidence tree of OwnerRank, use its maximum forest on categories at each node and extend that forest to a tree by any extra pairs. Retain precisely the forest edges. The real closing cycles constructed there give an identity diagonal block on these coordinates and zero blocks at descendants or incomparable nodes. Thus independence holds. The cycles of \(\mathcal B\) used to pay are **arbitrary** basis cycles, possibly completely different from the ones used to prove independence. Formula (1) therefore permits all qualifying nested transfers in one physical bill.

## 4. One global forest for disconnected exteriors

Let \(Z_1,\ldots,Z_m\) be disjoint nonadjacent connected regions with full stars, and let F be the remaining induced graph. Use physical contacts as singleton categories. At each Z choose any tree \(T_Z\) on its contacts, for example a minimum spanning tree for their inside prices. Form a multigraph J on components of F, retaining for each edge of each tree a distinct edge between the components holding its ends, allowing loops. Take **any spanning forest A of J**. Then §2 applies with all edges except A retained, taking the unretained edges where they originated.

To verify, for each cycle of J select actual inside passages for its tree edges and connect their odd ends in each F component by ordinary paths. The sum modulo two is an actual even edge set in X. Its coordinates on the trees are exactly the chosen J edges by §1. Passages may meet and cancel in this argument; only the parity assertion is being made. Fundamental circuits off A therefore realize the identity on the retained coordinates, including the one-edge loops. Conversely any even edge set of X projects to an even edge set of J, since each F component has even total outside-boundary parity. Thus exactly \(|A|\) directions are lost, counting all components jointly. Nothing in this argument traverses an entire contracted component at zero physical cost.

When using minimum trees, a cut at an edge of such a tree has cheapest inside crossing equal to its weight. Thus (1) charges every weight outside A **plus** its least exterior crossing cost. The choice of A can optimize the deduction. For example a minimum spanning forest in the original weights leaves the expensive omitted-from-forest edges to be charged. When F is connected A is empty.

This result complements the bounded-ratio signed exterior tests in V951 and Mabel radial_exterior. No comparison at smaller order and no price-ratio condition is used. A single genuinely expensive minimum can still be paid by a single very long basis cycle. A large maximum with a small minimum on its split does not itself incur a large charge.
