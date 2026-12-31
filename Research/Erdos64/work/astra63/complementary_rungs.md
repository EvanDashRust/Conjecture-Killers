# Complementary traversals of two ordered paths

31 December 2026 UTC. This finite note concerns the [permutation-rung problem](permutation_rungs.md) with arbitrary lengths, no graph minimum and no degree or cycle exclusion. It identifies the exact paired meaning of the earlier [matrix test](RungMatrix.md), handles odd sets too and gives a support obstruction to a linear-rung counterexample. All the tests are on the two original orders.

## 1. Two routes, separately

Let P and Q be two disjoint paths, each with a start and a finish. Between them take n disjoint rungs with distinct contacts, open interiors off the rails. On a nonempty subset S renumber each order from 1. On a rail write A for the pairs \(12,34,\ldots\), B for \(23,45,\ldots\), using only available positions. For even size include the formal last-first pair in B. For odd size A leaves the last free and B the first.

Use the two matching systems
\[
                B_P\cup A_Q,\qquad A_P\cup B_Q .
\]
A double edge is allowed. Call a system connected if it has just one component including all the selected rungs, allowing a single isolated vertex in the one-rung case. In the even case the first system gives a simple P-start to P-finish traversal of **all** selected rungs exactly when connected. The second is the same test for Q. For odd size the two paths would run from P-start to Q-finish, and Q-start to P-finish. These are separate alternatives, with the selected rungs used in each.

Indeed, at the first chosen rung on a rail entered from its start, the initial rail interval is compulsory. Subsequent contacts require alternating occupancy of the successive gaps. A rail missed at its start has the complementary pattern. Thus the indicated matching is necessary using only the rails and selected rungs. Conversely use the actual selected rungs, the intervening rail sections and the indicated end sections, replacing the formal pair by two free ends. Connectivity gives the single simple path. If a rung meets a rail end a required end section can be trivial. The same descriptions work after omitting all the unselected rungs.

## 2. A factorization

For the inversion graph of the two orders restricted to S let A now denote its adjacency matrix over \(\mathbb F_2\), and write
\[
                 H=I+A+\operatorname{diag}(A\mathbf1).
\]
The exact test is
\[
       \det H=1\quad\Longleftrightarrow\quad
          \text{both matching systems are connected}.          \tag{1}
\]
For an order R let \(L_R\) sum the entries strictly before a position, and \(T_R=L_R+\operatorname{diag}(L_R\mathbf1)\). Then \(H=(I+T_P)+T_Q\). Write \(U=I+T_P,\ V=T_Q\). In the P order the outputs of U are the prefix sums ending at positions \(1,1,3,3,5,5,\ldots\). In the Q order those of V end at \(0,2,2,4,4,\ldots\). Consequently, for \(s=|S|\),

* \({\rm im}\,U\) consists of all vectors constant on \(A_P\). Its dimension is \(\lceil s/2\rceil\). The kernel imposes equality on consecutive \(23,45,\ldots\) of P and zero at its first position, leaving the last free if s is even.
* \({\rm im}\,V\) imposes equality on consecutive \(23,45,\ldots\) of Q and zero at its first position, leaving the last free if s is even. Its dimension is \(\lfloor s/2\rfloor\). The kernel imposes equality on \(A_Q\).

The factorization is \(x\mapsto(Ux,Vx)\mapsto Ux+Vx\) through the direct product of the two images, of dimension s. It is invertible exactly when the kernel intersection and the image intersection both vanish. For the first intersection the vector is constant on the components of the first system and zero on the component of the first P position. In the even case the wrap pair is absent from those equations, but removing that edge from its alternating cycle does not split a component. The image intersection has the second system and the first Q position in the same roles. This proves (1). In particular singularity does not rule out just the requested P traversal.

For the objective of a linear P traversal, a linear lower bound on the greatest size passing (1) with **either parity allowed** suffices. Indeed retain the first half of the rungs on P and orient Q so that at least half of those are in its first half too. Using floors in the P half and a ceiling in the Q half leaves at least one rung in the opposite quadrant for \(n\ge4\). Test the retained quadrant. To an odd solution add one opposite-quadrant rung. It is isolated in the inversion graph on that selection, so the new determinant is still one. The even solution gives the requested path. The loss relative to the quadrant theorem is only a constant factor.

## 3. Forest coefficients

Use an arbitrary graph G on the indices for this part. Let \(f(S)\) be the determinant in (1) on its induced graph, with \(f(\varnothing)=1\), and let \(\tau(S)\) be its number of spanning trees modulo two. The one-site tree counts. In
\[
       R=\mathbb F_2[x_1,\ldots,x_n]/(x_1^2,\ldots,x_n^2)
\]
put \(x_S=\prod_{i\in S}x_i\). Then
\[
   F=\sum_S f(S)x_S
       =\prod_{T:\,|T|\ {\rm odd}}(1+\tau(T)x_T).                \tag{2}
\]
In fact H is \(I+D D^{\mathsf T}\) for the incidence matrix D of the induced graph. Apply Cauchy–Binet to \([I\mid D]\). Columns from D must describe a forest, since a cycle sums to zero. On each tree its incidence columns have rank one less than its order by removing leaves. A full independent selection therefore has one identity column per tree and every such selection works. There are as many choices of that column as vertices in the tree. Only odd trees contribute modulo two. Partition by tree vertex sets to get (2).

For odd s one also has
\[
                    f_G(S)=\tau_{\overline G}(S).              \tag{3}
\]
Indeed the Laplacian of the induced complement is \(H+\mathbf1\mathbf1^{\mathsf T}\). It vanishes on the constant vector and agrees with H on the complementary space of even vectors. A principal Laplacian cofactor is the tree parity by the same incidence proof. Equivalently, adding \(\mathbf1\mathbf1^{\mathsf T}\) back changes the zero determinant by the sum of all cofactors, each the same tree parity since the row and column sums vanish (all zero at rank below \(s-1\)). As \(s^2\) is odd this proves (3).

Let \(F=E+O\) be the even and odd parts, and \(U=\sum_{|T|\ {\rm odd}}\tau(T)x_T\). Each factor in (2) squares to one. Ordinary partial differentiation is well defined since the characteristic is two. The product rule gives
\[
    F\,\partial_i F=x_i+\partial_i U,\qquad
    E\,\partial_i E+O\,\partial_i O=x_i,\qquad
    U=EO .                                                      \tag{4}
\]
The first identity includes the singleton's contribution \(x_i\). For every larger odd T the term \(x_T\partial_i x_T\) vanishes. Take odd parts for the second. Multiply the first by \(x_i\) and sum over i for the last, using \(O^2=0\).

For example, (4) implies
\[
       (\partial_i+x_i)E=U(\partial_i+x_i)O,\qquad
       ((\partial_i+x_i)E)((\partial_j+x_j)E)=0                \tag{5}
\]
for all i,j. Multiply the middle equality of (4) by E and use \(E^2=1\) for the first claim, and \(U^2=0\) for the second. The operator in parentheses toggles membership of one index on the coefficients. These are support constraints even on the even selections alone.

A quantitative consequence is that if \(d=\deg F\), no odd induced subgraph of order greater than \(2d\) in either G or its complement has odd tree count. For the complement this is (3), and for G use \(U=EO\). Conversely for a family closed under taking induced graphs and complements, a uniform linear lower bound for the greatest order with odd order and odd tree count **in one of the two graphs** would give a linear bound for d. A linear d gives an odd subgraph of comparable size in the complement if a largest selection is odd. No general converse for even maxima is needed for the implication toward routing.

The support bound alone is still open here. In particular one should not assume that all vertices can be partitioned into two passing sets. The seven-vertex graph with edges
\[
               01,\ 05,\ 06,\ 16,\ 23,\ 26,\ 34,\ 36,\ 46,\ 56
\]
has no such partition, with largest passing size four. It is a permutation graph (two three-vertex paths and their common universal vertex). The [finite replay](check_complementary_rungs.py) checks the example and the two systems through eight rungs. The matrix and counting claims above are written proofs. No asymptotic traversal or circumference bound is inferred from the finite test.
