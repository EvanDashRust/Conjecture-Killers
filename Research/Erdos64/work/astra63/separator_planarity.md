# The simple-cycle separator is a minor invariant with an exact planar threshold

30 December 2026 UTC. This explains the very small degrees in the first separator tests. In particular, high cycle rank alone cannot force degree above three in a plane graph. [The separate construction](cycle_subspaces.md) shows the degrees are unbounded even in simple 3-connected cubic graphs at arbitrarily high fixed girth.

## 1. Definition and dual description

For a finite graph G use the binary cycle space V of dimension d, consisting of edge sets of even degree everywhere. During reductions allow loops and parallel edges, and count a loop or a pair of parallel edges as a circuit. Define \(\sigma\) to be the least multilinear degree of a binary function f on V with
\[
                f(0)=0,\qquad f(C)=1\quad\text{for every circuit C}.
\]
Use degree zero on a space with no circuits. Define \(\tau\) to be the least degree of a function q with \(q(0)=1\) and zero on every nonempty even set which is not a circuit. Then
\[
                                \sigma+\tau=d .                    \tag{1}
\]
Indeed \((1+f)q\) indicates the origin alone, so \(\sigma+\tau\ge d\). For the reverse inequality, functions of degree at most k on d bits have as their orthogonal complement, for binary summation of products, exactly those of degree at most \(d-k-1\). The products have vanishing sums since each monomial misses a bit, and equality of spaces follows by summing the binomial dimensions. If \(\sigma>0\), the desired values on zero and the circuits are not attained by restriction from degree \(\sigma-1\). A separating functional supported on those inputs annihilates all restrictions of that degree and is nonzero on the prescribed values. Its coefficient at zero is one because it annihilates the constant. Its coefficients, with zeros elsewhere, give the required q of degree at most \(d-\sigma\). The acyclic case is immediate.

Thus a lower bound \(\sigma\ge r\) can use a binary witness on zero and the circuits of degree at most \(d-r\). An r-dimensional subspace consisting just of zero and circuits is one special case, by taking its indicator.

## 2. Deletions, contractions and gluing

The degree is nonincreasing under minors. Deletions restrict the inputs. To reverse a contraction of an ordinary edge uv, keep the other edge bits and insert the bit on uv needed for evenness at u. It is linear, and evenness then holds at v too. Every circuit lifts to a circuit: a visit at the contracted site either uses just one endpoint or passes across uv. This also covers loops newly created by contraction. Subdivision preserves \(\sigma\) since the cycle spaces and circuit sets correspond linearly in both directions.

A disjoint union or a union through one articulation has degree the maximum on its constituent pieces. Sum their polynomials for the upper bound, since a circuit uses just one. For a cut of at most three edges between two connected shores, take the two cap graphs obtained by contracting either shore to a single site and deleting that shore's internal edges. Write their degrees as \(\sigma_1,\sigma_2\). Then
\[
       \max(\sigma_1,\sigma_2)\le \sigma(G)
                         \le\max(2,\sigma_1,\sigma_2).
\]
For the upper bound add the two cap polynomials and the sum of the products over pairs of cut-edge bits. Every circuit uses either zero or two cut edges. In the latter case its two cap images are circuits and the correction is one. In the former case no correction is needed.

## 3. Small degrees

For finite simple graphs:
\[
\begin{array}{c|l}
\text{bound}&\text{equivalent condition}\\ \hline
\sigma\le1&\text{each edge is in at most one simple cycle}\\
\sigma\le2&\text{no }K_4\text{ minor}\\
\sigma\le3&\text{planar}.
\end{array}
\]

For the first equivalence use the sum of one chosen edge bit per cycle. Two distinct cycles sharing an edge would give three internally disjoint paths between two sites, by a first excursion from one cycle to another. The three circuits on these paths sum to zero and cannot all receive one under a linear form.

For the second, \(K_4\) has degree three, as every nonzero word of its three-dimensional space is a circuit. Suppose there is no such minor. Use induction, splitting into components and articulation parts first. A 3-connected simple graph has a \(K_4\) minor by taking a cycle avoiding one site and a three-fan from it to the cycle. On at most three vertices the upper bound is clear. Thus for a remaining 2-connected piece take a separating pair u,v and split off one component together with its edges to the pair. Both sides have u,v paths, so both with uv added if absent are smaller minors. Use an additional virtual edge on each side, placing any actual uv on one side. When an extra edge duplicates an actual one, degree at most two still suffices. Project by combining the parallel bits by addition and add their product for the digon. On the original graph project to each side inserting the virtual bit needed at u, the same bit on either side by parity. Add the two cap functions and that bit. A circuit using both sides traverses a single u,v path on each, and a circuit in one side needs no correction. This proves the induction.

For the third, first consider a connected graph on the sphere with maximum degree three. Use a distinguished face whose bit is always zero. Each other face has a binary bit. The symmetric difference of the face boundaries gives linear coordinates on the cycle space, since zero boundary implies a constant assignment by dual connectivity and the dimensions agree by Euler's formula. An edge with the same face on both sides has zero boundary bit.

Count modulo two the vertices, edges and faces in the union of the closed selected faces. In the physical cell structure, a vertex or edge belongs precisely when at least one incident face is selected. The Boolean disjunction of these incidences is a polynomial of degree at most three, by the degree bound. The total is zero at the empty set. For a simple circuit the faces on its side away from the distinguished face give exactly the coordinates of the circuit. Their closed union is a disk and its Euler characteristic is one. This proves the upper bound. In higher degree replace each high vertex by a planar tree of maximum degree three inside a small disk, respecting the circular order, then use minor monotonicity. Isolates and disconnected graphs cause no change.

Conversely \(K_{3,3}\) has degree four. All nonempty even supports in this four-dimensional space are circuits, since at degree three they split into disjoint cycles, each requiring at least four of the six vertices. For \(K_5\) use as coordinates the six edges of the \(K_4\) remaining after one vertex is set aside. The missing star is determined linearly by parity. Each simple nonempty path on the four sites closes via the star to a circuit, and an ordinary circuit on them is unchanged. Add to a proposed separator of degree at most three the sum of all coordinate bits and all products of **adjacent** pairs of edge bits. This added function has value one on each path and zero on each cycle. The result vanishes on paths and at zero and must equal one on four-cycles. Linear terms and quadratic terms on adjacent edges vanish by the shortest paths. On a path of three edges, its cubic coefficient must equal the quadratic coefficient of its disjoint end edges. Summing over the four triples on a four-cycle therefore gives zero. Its value is just the sum of the two opposite-pair quadratic coefficients. Over all three four-cycles each such pair is counted twice, contradicting the three prescribed ones. Conversely degree four suffices on \(K_5\) by truncating the Boolean disjunction at degree four since no projected circuit uses more than four coordinates. The [Kuratowski–Wagner characterization](https://iuuk.mff.cuni.cz/~ipenev/KG2S2022Lecture04.pdf#page=1) now proves the converse.

## 4. Surface bound and power consequence

For a connected graph drawn cellularly in a closed orientable surface of genus g one likewise has \(\sigma\le2g+3\). Work after the same local degree reduction. The face-boundary subspace has codimension \(2g\) by Euler's formula. Extend its linear face coordinates to the whole cycle space arbitrarily. The preceding degree-three Euler function h gives one on all circuits in that subspace. The union of one side of such a circuit is now a connected orientable surface with one boundary component, hence has odd Euler characteristic. With \(\ell_1,\ldots,\ell_{2g}\) linear equations for the subspace, use
\[
                      1+(1+h)\prod_i(1+\ell_i).
\]
No assertion that this bound is sharp is needed.

For any power p with \(p\ge2\), let G have circumference strictly below \(3p\). If \(\sigma(G)\ge p\), some simple cycle has length p or \(2p\). Otherwise one plus the binary filter for divisibility by p is a separator of degree at most \(p-1\). The filter is the sum of elementary symmetric polynomials in the edge bits through degree \(p-1\), including the constant, as in [the support argument](dyadic_support.md#the-parity-and-the-count). In particular every nonplanar graph of circumference at most eleven has a square or octagon. The same implication holds for positive integer edge prices with the upper bound on the **priced** circumference, by subdividing the edges. This is a circumference-conditioned test. It does not prove the required degree at unbounded circumference.
