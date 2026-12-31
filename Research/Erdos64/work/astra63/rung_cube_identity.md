# A binary subcube identity for the complementary traversal determinant

31 December 2026 UTC. Written finite algebra on an arbitrary undirected simple graph. We use the [complementary traversal theorem](complementary_rungs.md) to specialize to the inversion graph of any two orders. The conclusion is a necessary structure if every large simultaneous traversal fails. It gives a different criterion from [low diagonal rank](diagonal_rung_rank.md).

## 1. An exact identity

Let A be the binary adjacency matrix on n names, and use binary column vectors and addition. For a set S write s for its indicator. For any binary target t put
\[
 f_t(S)=\det(A[S]+\operatorname{diag}(t|_S+(As)|_S)).
\]
The empty determinant is one. Use \(f=f_{\mathbf1}\). To S associate the coordinate subcube
\[
                B_S=As+\{u:\operatorname{supp}u\subseteq S\}.
\]
Then the symmetric difference over all S with \(f_t(S)=1\) of \(B_S\) is the **single point t**. Moreover, the indicators of all these subcubes, allowing every S regardless of the determinant, form a basis for binary functions on the points.

In particular for the ordinary test f there is an induced passing set S for which every outside site sees an **odd** number of neighbors in S. More precisely an odd number of passing sets have this property, and the number of passing sets satisfying \((As)_i=z_i\) at all \(i\notin S\) is even for every other target z. No graph minimum or ordering assumption is needed.

## 2. Proof by squarefree substitution

Use the binary algebra with commuting variables \(x_i\) subject to \(x_i^2=0\). Set \(y_i=1+x_i\), so the monomials \(y^u=\prod_{i:u_i=1} y_i\) multiply by addition of labels and are another basis. Define
\[
                  u_i=x_i\prod_{j\sim i}y_j .
\]
The monomial \(u_S=\prod_{i\in S}u_i\) equals \(x_S y^{As}\), hence is the sum of the \(y^z\) over \(z\in B_S\). Also \(u_i=x_i+\) higher degrees, so the \(u_S\) form a basis by triangularity.

To find the coefficient of \(u_S\) in \(y^t\), set the variables outside S to zero. This leaves the same substitutions in the induced graph and the desired coefficient is the top coefficient in the new variables. Write J for the Jacobian of the substitution on this smaller set. For any polynomial P on these variables,
\[
                  [x_S]\,P(u)\det J=[x_S]\,P(x).                \tag{1}
\]
Here ordinary differentiation descends because \(\partial x_i^2=0\). For \(P=x_S\) identity (1) follows from the linear terms. For \(P=x_T,\ T\subsetneq S\), pick \(j\in S-T\). Replace row j of the Jacobian by the derivatives of \(u_j u_T\); by the product rule its determinant is \(u_T\det J\), as each extra term repeats a row. This determinant is a sum of ordinary derivatives: expand in row j and move each derivative outside the corresponding product, including the cofactor. Contributions differentiating another row cancel in pairs by swapping its column with the column used for the first differentiation, using equality of mixed partials. No ordinary derivative has a top coefficient. This proves (1) without requiring a characteristic-zero division rule.

Factoring \(\prod_{j\sim i}y_j\) out of each Jacobian row leaves \(I+X A[S]Y^{-1}\), with X and Y the diagonal matrices of x and y on S. Since \(x_i/y_i=x_i\), its determinant is \(\sum_{T\subseteq S}\det A[T]\,x_T\) by the principal-minor expansion. The prefactor is \(y^{As}\) restricted to S. Consequently the coefficient of \(u_S\) in \(y^t\) is
\[
 [x_S]\, y^t\det J
       =\sum_{T\subseteq S}\det A[T]\prod_{i\in S-T}(t_i+(As)_i)
       =f_t(S).
\]
The identity follows by expanding back into the y basis.

## 3. Generators with small neighborhoods modulo two

Use the graph on the passing sets \(f_t(S)=1\) that joins two of them when their subcubes intersect. This graph is **connected**. In fact the subcube unions of different components are disjoint. The symmetric difference in each component must be nonempty by the basis property. Their disjoint sum is a single point.

Let
\[
                    m=\max\{|S|: f(S)=1\}.
\]
Every binary vector on the n names is a sum of indicators u of sets U with
\[
                  |U\cup\operatorname{supp}(Au)|\le2m.         \tag{2}
\]
Indeed for \(t=\mathbf1\) all singletons and the empty set pass. Along a chain of intersecting subcubes from the empty set to a singleton, consecutive S and T give \(u=s+t'\) where \(t'\) denotes the indicator of T. Its support lies in their union, and the intersection says \(Au\) vanishes elsewhere. Sum along that chain and then take arbitrary sums of singleton vectors. This argument also proves the weighted version: put nonnegative weights on the names, use the largest weight of a passing set for m, and measure the left side of (2) by weight. Every induced subgraph has its own such description using the same m as an upper bound.

Equivalently, if the indicators of U of cost strictly below h in (2) fail to span, some passing set has weight at least \(h/2\). This can use an arbitrary nonzero parity functional zero on every such U as a witness. The support on the left is the union of U with all sites that see it oddly, allowing the neighbors already in U.

## 4. Original orders

For a permutation U in (2) can be read explicitly by selecting the names of U in both orders. At any unselected site, \((Au)_i\) is the sum of the parities of the two earlier selected counts. This is the ordinary incidence definition of inversion. Thus the lower bound by a nonzero parity functional concerns **two turning patterns with identical parity at most unselected positions**, not simple visits through shared contacts.

For a passing set the two genuine traversals exist by [the factorization](complementary_rungs.md#2-a-factorization). They are separate alternatives. At even size these are the P-end and Q-end paths. At odd size one gets the two mixed-end paths. Thus a weight lower bound in §3 always forces an actual simple path with that much rung weight, allowing unspecified endpoints. To insist on the P ends, apply the criterion inside a quadrant with a spare rung in the opposite quadrant as in the factorization. No assertion that every permutation has a linear lower bound in (2) is made.


## 5. Every prefix and an exact recurrence

There is also a simple-path interpretation of the cube identity at each prefix t of **either** order, not just at \(\mathbf1\). Let M count the most whole rungs on any one simple path in the original union of rails and rungs, with arbitrary ends. Then
\[
                         f_t(S)=1\ \Longrightarrow\
             |S|\le \begin{cases}M& |S|\ {\rm even},\\ M+1& |S|\ {\rm odd}.\end{cases}        \tag{3}
\]
In particular one may insist that U in the odd-neighborhood test for this target is the set traversed on one path, up to one additional name. Here the test means \((Au)_i=t_i\) outside U.

First take t a prefix of P and even \(|S|\). Insert one artificial rung z into the P gap after this prefix and **before all of Q** on the other rail. Subdivide the P gap if needed and extend a rail at an end if needed, using new vertices. The inversion graph on S and z has z adjacent precisely to t restricted to S. Its binary spanning-tree count is \(f_t(S)\), by deleting the row and column of z in its Laplacian. Since the total size is odd, this is the complementary test on the *complement* graph by [the tree identity](complementary_rungs.md#3-forest-coefficients). Reverse P to realize this complement. One successful path goes from the start of Q to the finish of the reversed P. Its very first chosen rung on Q is z. Delete this initial passage and trim the artificial P end of z. What is left is a single simple path using every original selected rung. Subdivisions of ordinary rail edges not involved in the trim can be suppressed. The empty set needs no construction. Interchanging P and Q proves the other prefix case.

Here is how to obtain the odd case without assuming a tree-parity statement of even order. Evaluate in the u basis of §2. Put \(F_t=\sum_S f_t(S)u_S=y^t\). Write \(P_i^-,P_i^+\) for the prefixes just before and through name i respectively on P, and use the same notation with Q. Then
\[
 \begin{split}
     F_{P_i^+}+F_{P_i^-}&=u_i F_{Q_i^-},\\
     F_{Q_i^+}+F_{Q_i^-}&=u_i F_{P_i^-}.                          \tag{4}
 \end{split}
\]
Indeed the two earlier-name indicators sum to the adjacency column of i, and \(y_i+1=x_i\). To get the odd part of any P-prefix polynomial, sum the odd parts of its consecutive increments starting at the empty prefix. Each increment uses \(u_i\) times the even part of the indicated Q-prefix polynomial. Consequently a supported odd S has some \(i\in S\) for which \(S-\{i\}\) passes that even test, proving (3). The roles can again be exchanged.

Equations (4) determine the polynomials by induction on degree, since all constant terms are one. They also count the parity of order-alternating lists of distinct names: at each step pick any name in the current prefix and continue in the strict preceding prefix of that name on the other rail. The nilpotent variables discard repeated names. A list in this calculation is a parity computation and need not by itself be a simple traversal. The physical conclusion in (3) uses the matching theorem.

[The finite checks](check_rung_cube.py) and [receipt](check_rung_cube.txt) verify the subcube identity, connectedness and weighted span, and check both prefix recurrences on sampled permutations. These are independent bounded tests.
