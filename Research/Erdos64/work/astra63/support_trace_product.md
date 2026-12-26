# A trace product over the binary cycle space that removes branching

This is an exact finite reduction, with no order or minimum comparison. It gives an alternative to the [unrestricted scalar flow](trace_cycles.md#an-exact-finite-formulation), which can give a nonzero coefficient on four paths with no dyadic cycle. The product works in a square-zero ring and handles arbitrary degrees. A second detector uses ordinary variables and adjugates. In a connected cubic graph its translated part of degree \(n/2-1\) in the edge variables recovers each dyadic cycle weight. A final root-multiplicity test gives a different nonvanishing criterion and a limitation at cubic density.

## A binary code identity

Let \(C\subseteq\mathbb F_2^E\) be any binary linear code and identify a word with its support. In the commutative ring
\[
      R=K[X_e:e\in E]/(X_e^2:e\in E)
\]
over a field \(K\) of characteristic two, put
\[
      W_C(X)=\sum_{S\in C} X^S,\qquad X^S=\prod_{e\in S}X_e .
\]
For \(S\subseteq E\), write \(C[S]\) for the code of the words supported within \(S\), restricted to those coordinates. Call an inclusion-minimal nonempty support in \(C\) a circuit. Then
\[
                W_C(X)=\prod_{\text{circuits }D}(1+X^D).          \tag{1}
\]

For a proof, use a formal derivative. Derivatives are well-defined in \(R\) since \(\partial_e X_e^2=0\). In
\[
                    W_C\,\partial_e W_C
\]
for \(S\in C\) and \(e\in S\) the coefficient on \(X^{S-\{e\}}\) is the number of words supported in \(S\) containing \(e\), reduced modulo two. The remaining word is its complement in \(S\), which is automatically in the code. That number is \(2^{\dim C[S]-1}\), as the coordinate at \(e\) is a nonzero functional on \(C[S]\). Non-code supports are impossible. The part still containing \(X_e\) is \(X_e(\partial_e W_C)^2\), zero when the unit word \(\{e\}\notin C\). For a unit word the derivative of its factor gives the extra \(X_e\) on both sides, or simply split off that coordinate first.

After splitting off unit words we have proved
\[
              W_C\,\partial_e W_C
                       =\sum_{D\ni e\ \text{circuit}}X^{D-\{e\}}.
\]
Both \(W_C\) and the right side of (1) square to one. The latter has the identical logarithmic derivative by the product rule. Consequently their product has every derivative zero, and in this square-zero ring that forces a constant. The constant is one, proving (1).

In particular the number of partitions of a nonempty codeword into disjoint circuits is odd. A graph with unrestricted degrees uses its **binary** even-subgraph code, whose circuits are precisely the simple cycles. A support with several degree-four sites may have many cycle partitions. There is no assumption that the partition is unique.

## Exact dyadic extraction

Take \(q=2^s,\ s\ge2,\ K=\mathbb F_q\), with \(q-1>|E|\), and let
\[
               H_1=\{x\in K:\operatorname{Tr}_{K/\mathbb F_2}(x)=1\}.
\]
Apply (1) at each reciprocal scale. The [trace moment identity](trace_cycles.md#two-identical-reciprocal-moment-lists) gives
\[
 \begin{aligned}
   \mathcal N_C(X)
      &=\prod_{x\in H_1} W_C(x^{-1}X)\\
      &=\prod_{D\ \text{circuit}}
           \left(1+X^D\sum_{x\in H_1} x^{-|D|}\right)
        =\prod_{\substack{D\ \text{circuit}\\ |D|\text{ a power of two}}}
                   (1+X^D).                                    \tag{2}
 \end{aligned}
\]
The middle equality uses \((X^D)^2=0\). The same assertion holds for the set of nonzero elements with trace zero. For positive integer edge weights \(a_e\) replace \(x^{-1}X_e\) by \(x^{-a_e}X_e\) and require \(q-1>\sum_e a_e\). The criterion becomes a power of two for the total weight of the individual circuit.

In a finite simple graph the powers one and two cannot occur. Thus \(\mathcal N_C=1\) is **equivalent** to the absence of simple dyadic cycles at arbitrary maximum degree. Any individual dyadic circuit contributes coefficient one since it has no smaller circuit. Every nonconstant coefficient witnesses at least one dyadic circuit, even if there is extensive branching in its support. The four-path support of physical lengths \(1,2,4,5\) has coefficient zero here.

The change in the summation matters. On an edge support the new coefficient sums colorings by \(H_1\) with **each color class separately even** at every vertex. This is stronger than requiring the sum of its scalar colors to vanish. Four distinct colors having sum zero are not permitted at a vertex. At a cubic vertex the two tests agree. For higher degrees the stronger test is imposed by the binary code product, without enumerating the partitions into circuits.

## Linear probes and exact rank

Square-zero substitutions \(X_e\mapsto t_e v_e\) into an exterior algebra over \(K\) preserve (2), for arbitrary vectors \(v_e\in K^d\) and independent ordinary indeterminates \(t_e\). A circuit term survives exactly when its vectors are linearly independent, since their exterior product is then nonzero. Its \(t\)-monomial cannot come from any other collection. Thus a nonconstant value now detects a dyadic circuit independent in a prescribed representable matroid. No restriction on degree enters. In particular if \(d\) is the largest tested power and \(v_e\) are columns \((1,c_e,\ldots,c_e^{d-1})^\mathsf T\) with distinct \(c_e\), every circuit of length at most \(d\) is independent by the Vandermonde determinant. This is a dimension reduction on the nilpotent variables. Keeping the \(t_e\)'s or otherwise controlling their cancellations is essential.

For a complementary rank test take a generator matrix of \(C\) of full row rank \(r\), with columns \(p_e\in\mathbb F_2^r\). For a nonzero functional \(z\), the corresponding support is \(S=\{e:z(p_e)=1\}\). Then
\[
           \dim C[S]=r-\operatorname{rank}\{p_e:z(p_e)=0\}.
\]
Indeed these are exactly the free functionals annihilating the indicated columns. Consequently an unrestricted graph has a dyadic cycle if and only if some hyperplane spanned by its contained columns misses a dyadic number of columns, with multiplicity. This is a binary linear condition on a full cycle basis and includes loops in the column representation arising from physical bridges.

## A degree-\((r-1)\) detector using ordinary variables

The hyperplane test can be combined with the trace moments in a single polynomial of degree \(r-1\) in the edge variables, without any nilpotent variables. Assume \(r\ge1\). For a column vector \(z\in\mathbb F_2^r\) put
\[
 S(z)=\{e:z^\mathsf T p_e=1\},\qquad
 H_z=\sum_{e\notin S(z)} t_e p_ep_e^\mathsf T,\qquad
 b(z)=\sum_{x\in H_1}x^{-|S(z)|}.
\]
Here \(b(0)=0\) since the fiber has even size. The \(t_e\)'s are independent ordinary variables. With a vector \(u\) of additional variables let
\[
                R_C(u,t)=\sum_{z\in\mathbb F_2^r}
                   b(z)\,u^\mathsf T\operatorname{adj}(H_z)u.     \tag{3}
\]
The adjugate is defined by minors, also on singular matrices. For \(r=1\) its one entry is one.

For a set \(I\) of \(r-1\) independent columns write \(z_I\) for their unique nonzero binary annihilator. Then
\[
        R_C(u,t)=\sum_I b(z_I)\,
                  (u^\mathsf T z_I)^2\prod_{e\in I}t_e.            \tag{4}
\]
To see this, take the coefficient of \(s\) in \(\det(H_z+suu^\mathsf T)\). By Cauchy–Binet it is a sum over all size-\((r-1)\) subsets \(I\) outside \(S(z)\) of the square of the determinant obtained by appending \(u\) to those columns, times their \(t\)-product. A dependent set contributes zero. For an independent \(I\) the linear determinant in \(u\) is exactly \(u^\mathsf T z_I\), since its kernel is the span and there is just one nonzero binary scalar. The only options for \(z\) are now zero and \(z_I\), proving (4).

Consequently (3) is identically zero **if and only if** the code has no power-sized circuit. The \(t\)-monomials in (4) are distinct. Every power-sized circuit supplies one of them by taking a basis among the columns in its zero hyperplane, and every contributing monomial comes from such a circuit by the rank test. One can require the circuit to pass through an edge \(e\) by setting \(u=p_e\). For positive integer edge weights the same argument uses the corresponding weighted value in \(b(z)\). This detector compresses support size to degree \(r-1\) in the separating variables. In a connected cubic graph that degree is \(n/2\). Computing (3) directly may still need \(2^r\) summands.

For a connected simple graph the complements of the independent \(I\)'s in (4) are precisely the connected spanning unicyclic subgraphs. Indeed each has \(n\) edges and cycle-space dimension one. Conversely those two facts give the required column rank. In particular at \(u=p_e\) and all \(t=1\), (3) is the parity of the number of spanning trees of \(G-e\) for which the tree distance between the ends of \(e\) is one less than a dyadic. Equal tree counts at this specialization can cancel, which is why (4) retains the variables.

For any edge \(e\) on a dyadic cycle, at least \(2^{m-r+1}\) of the \(2^m\) binary assignments of \(t\) give a nonzero answer at \(u=p_e\), where \(m=|E|\). Fix a contributing \(I\), then arbitrarily fix all variables outside \(I\). The coefficient on the product of the \(I\)-variables stays one, since the degree is \(r-1\). Summing over binary assignments inside \(I\) therefore gives one, proving the bound. This is a support guarantee even when the single parity test at \(t=\mathbf1\) fails.

On the [ten-vertex cubic example](trace_cycles.md#a-degree-test-and-its-exact-limitation) the 502 connected spanning unicycles of dyadic cycle size contribute even counts at **every** distinguished edge when \(t=\mathbf1\). Set just \(t_{01}=0\). The remaining subgraphs now have to contain edge 01. At the distinguished edge 04 there are 104 contributions from squares and 19 from octagons, making the coefficient test nonzero. The complete list of distinguished edges giving a nonzero answer here is \(04,07,34,37\).

## A lower homogeneous layer for cubic graphs and a common odd degree divisor

For a connected simple graph of cycle rank \(r\ge2\) whose vertex degrees are all divisible by a common odd integer \(b>1\), the exact degree-\((r-2)\) homogeneous part of \(R_C(u,\mathbf 1+y)\) already detects the existence of a dyadic cycle. This includes all connected cubic graphs. In fact for **each** dyadic cycle \(J\) there is a set \(I\) of \(r-2\) deleted edges and a mark \(e\in J\) such that
\[
                [y^I]R_C(p_e,\mathbf 1+y)=1.                    \tag{5}
\]
For a cubic graph \(r=n/2+1\). The mark may depend on \(J\). This conclusion is about a single homogeneous layer of the translated polynomial.

By (4), the coefficient counts, modulo two, all connected spanning unicycles in \(G-I\) whose unique cycle passes through \(e\) and has dyadic length. Each must avoid \(I\), since its complementary edge set must contain \(I\).

Fix a dyadic \(J\). There is either an odd ear with two distinct ends on \(J\) and interior off \(J\), or an odd cycle meeting \(J\) in at most one vertex. A chord is such an ear of length one. Otherwise every component of \(G-V(J)\) is bipartite unless we already have the desired odd cycle. In the absence of either configuration, all endpoints of attachment edges inside any one component have the same color. Indeed an opposite-color pair would have an odd connecting path. Together with their two attachments it gives the odd ear, or the odd cycle through a single vertex of \(J\) if the ends agree. Within each component the number of attachments is now divisible by \(b\), by subtracting the two color degree sums taken in the full graph. But without chords the total number of attachments is \(\sum_{v\in J}(\deg_G v-2)\equiv-2|J|\pmod b\), nonzero as \(|J|\) is a power of two. This proves the alternative. In a 2-connected graph an odd cycle disjoint from \(J\) also gives an odd ear, by two disjoint links and a choice of arcs.

In the odd cycle case take that cycle, \(J\), and a shortest joining path, which can be trivial. In the ear case take \(J\) together with the ear. Both give connected subgraphs of cycle rank two. Extend to a connected spanning subgraph by adjoining one new vertex at a time by one edge, then take \(I\) to be the omitted edges. Thus \(|I|=r-2\). Every spanning unicycle after this deletion is obtained by removing a single nonbridge edge.

* With two cycles meeting in at most one vertex the only contributing deletions break the odd cycle, giving an odd count at every mark of \(J\).
* With an ear the three arms have lengths \(a,b,c\), where \(a+b=|J|\) and \(c\) is the odd ear length. Breaking the ear gives \(c\) contributions. The two replacement cycles cannot both be dyadic. Otherwise all three pair sums would be divisible by four, forcing \(2c\) divisible by four. Choose a mark on the arm of \(J\) in a nondyadic replacement. At this mark the other replacement does not contribute either, because it misses the mark.

This proves (5). Conversely any nonzero coefficient witnesses a physical dyadic by (4). In particular, some specialization with at most \(r-2\) zero edge variables and all others one succeeds whenever a dyadic exists. Indeed summing \(R_C(p_e,\mathbf1+\mathbf1_S)\) over \(S\subseteq I\) gives exactly the coefficient in (5). Higher-degree terms vanish in that sum since any edge outside \(I\) has \(y\)-value zero throughout.

The lower-layer assertion can fail without the degree hypothesis. On four length-two paths with common ends the rank is three and every pair makes a square. A one-edge deletion leaves three intact paths and one pendant edge. For each square in that graph the third intact path can be broken in exactly two ways, so every marked degree-one coefficient vanishes.

There is a separate possible saving when a connected graph has \(k\) mutually vertex-disjoint odd cycles disjoint from \(J\). Contract these cycles and \(J\), connect all sites by a spanning tree and restore the cycles. The resulting spanning graph has cycle rank \(k+1\). At any mark on \(J\) each odd cycle needs exactly one edge removed for a contributing unicycle, and the product of the odd numbers of choices is odd. The same proof gives a nonzero degree-\((r-1-k)\) coefficient.

## Exact kernel of the first translation derivative

There is a linear version of the preceding result. Let \(G\) be any connected simple graph of cycle rank \(r\ge2\). Give each simple cycle \(J\) an arbitrary weight \(w_J\) in a field of characteristic two. In (4) use \(w_{J_I}\) instead of \(b(z_I)\), where \(J_I\) is the unique cycle left after deleting \(I\). Call the result \(R_w\). This gives a linear encoding of cycle weights because each individual cycle can be extended to a spanning unicycle and the complementary monomials are different.

Write \(\mathcal L w\) for the part of degree \(r-2\) in the edge variables of \(R_w(u,\mathbf1+y)\). Equivalently, this is \(\sum_e \partial R_w(u,y)/\partial y_e\). Its kernel consists **exactly** of the weights satisfying the following two rules.

* For two cycles \(J,K\) disjoint or meeting at just one vertex,
\[
                          |K|w_J=|J|w_K=0 .
\]
* On any theta of three internally disjoint paths \(P,Q,R\) with the same distinct ends, let \(w_{PQ}\) denote the weight of the cycle on those two arms. Then
\[
                  |R|w_{PQ}=|P|w_{QR}=|Q|w_{RP}.
\]

For the proof consider a monomial indexed by deletion of \(r-2\) edges. If the remaining spanning graph is disconnected, there is no contribution. Otherwise it has cycle rank two. After pruning leaves, the total excess over degree two is two. Either there is one degree-four vertex giving two cycles meeting there, or two degree-three vertices giving a theta or disjoint cycles with a connecting path. Conversely every configuration in the rules can be extended to such a spanning graph by adding a shortest connector if needed and then adjoining sites by single edges.

For this monomial the vector of evaluations at the marks \(u=p_e\), indexed by \(e\), is the weighted sum of the physical binary cycle vectors. Each cycle has coefficient its weight times the number of nonbridge deletions retaining it. The marks determine the coefficient polynomial in \(u\), since this polynomial is a sum of squares of linear forms and the \(p_e\)'s span the binary coordinate space. With two cycles on disjoint edge sets their incidence vectors are independent, giving the first rule. On a theta the three cycle vectors have just one linear relation, their sum being zero. Thus the three coefficients must agree, giving the second rule.

In particular, for degrees divisible by a common odd \(b>1\), the map \(\mathcal L\) is injective on the whole subspace of weights supported on
\[
                  |J|\equiv0\pmod4,\qquad b\nmid |J| .
\]
The proof of (5) applies verbatim. The attachment count only needs \(b\nmid |J|\) since \(b\) is odd, and at least one replacement cycle in the ear case has length not divisible by four. Thus for each allowed \(J\) a marked coefficient of \(\mathcal Lw\) actually equals \(w_J\) for every choice of weights on this subspace. This is a recovery statement independent of which allowed circuits receive nonzero weight.

## What survives at the low end of the translation

For a cycle \(J\), let \(P_J(t)\) be the coefficient polynomial formed by its complementary monomials in (4), ignoring the mark and cycle weight. Contract \(J\) to a point, retaining the other edges, with any resulting parallel edges and loops. A spanning unicycle whose cycle is \(J\) contracts to a spanning tree and conversely. If \(V_J\) is a binary cycle basis matrix of the contracted graph, Cauchy–Binet gives
\[
             P_J(t)=\det(V_J\operatorname{diag}(t)V_J^\mathsf T).
\]
Here and below use only coordinates outside \(J\). Indeed the sets of \(r-1\) independent columns are precisely the complements of spanning trees there. The minimum total degree in \(P_J(\mathbf1+y)\) is
\[
                       k_J=\operatorname{nullity}(V_J V_J^\mathsf T).
\]
Choose a row basis beginning with the radical of this Gram form. The constant matrix is zero on the first \(k_J\) rows and columns and invertible on the remaining block. The part of degree \(k_J\) is the determinant of that invertible block times \(\det(B\operatorname{diag}(y)B^\mathsf T)\), with \(B\) the first \(k_J\) rows in the new basis. It is nonzero by full row rank and Cauchy–Binet. For \(k_J=0\) use the empty determinant one.

The same nullity is obtained using a basis of the binary cut space since the radical of either space is their intersection. The incidence rows omitting the contracted point are such a cut basis. In particular for a **cubic** graph with ordinary adjacency matrix \(A\),
\[
                 k_J = \operatorname{nullity}_{\mathbb F_2}
                                  (I+A[G-V(J)]) .
\]
All noncontracted sites still have degree three. Loops at the contracted point do not affect this calculation.

Thus the value at \(t=\mathbf1\) with mark \(e\) is exactly the parity of the dyadic cycles through \(e\) whose complementary induced graph has invertible \(I+A\), for cubic graphs. At an arbitrary minimum value of \(k_J\) among the dyadic cycles through a fixed mark, the corresponding homogeneous part of their marked sum is a sum of basis polynomials of the radicals above. A unique minimizer guarantees a nonzero part. Ties may cancel. This lower-end rank statement concerns contributions of actual simple cycles, unlike a high order of vanishing of the whole weight enumerator.

## A univariate nonvanishing test and where rank alone fails

For \(S\in C\) consider the binary polynomial
\[
        F_S(t)=\sum_{U\in C[S]}t^{|U|},\qquad
        \mu(S)=\operatorname{ord}_{t=1}F_S(t).
\]
Here the ordinary powers of \(t\) are unrestricted. This separate polynomial uses the ordinary multiplication of powers of \(t\).

Say that \(S\) has precisely \(\dim C[S]\) different nonzero columns in a generator matrix of \(C[S]\). These columns then form a basis, so after a coordinate change the shortened code is a direct sum on disjoint nonempty supports \(D_1,\ldots,D_k\), one unit row per group of equal columns. These are genuine circuits of \(C\). For a subcubic graph every \(S\in C\) meets the condition, and it is also available on a union of cycles forming cactus blocks. Then
\[
             F_S(t)=\prod_{j=1}^k(1+t^{|D_j|}),\qquad
             \mu(S)=\sum_{j=1}^k2^{\nu_2(|D_j|)}.                \tag{6}
\]
The order assertion follows by writing each exponent as an odd number times its highest dividing power of two. If \(L\) is the total size of the power-sized circuits (including sizes one and two for general codes) among these \(D_j\), (6) implies
\[
                         L\ge (3\mu(S)-|S|)/2.                    \tag{7}
\]
Indeed the nondyadic sizes contribute at most one third each. Thus \(\mu(S)>|S|/3\) gives a positive witness. For a graph, maximizing this test over the indicated supports is exact, since an individual dyadic cycle has \(\mu(S)=|S|\).

One might try to omit the column restriction. For an arbitrary binary code of dimension \(r\), even without requiring the full support \(E\) to be a codeword, the order at one of \(\sum_{U\in C} t^{|U|}\) is at least \(r\). In the coefficient at \((t+1)^j\), each fixed choice of \(j<r\) coordinates contributes either zero or an even number of codewords containing it, by rank. A connected cubic graph has \(r=m/3+1\), so this bound would meet the target with one unit to spare. But the full edge set of a cubic graph is not an even support. The three-path graph with lengths \(1,2,4\) already has no dyadic cycle and gives \(1+t^3+t^5+t^6\) with order three at one, greater than \(7/3\). Even requiring a fully even support in arbitrary degree does not repair it. Four internally disjoint paths of lengths \(1,2,4,8\) between common endpoints have no dyadic cycle, since every simple cycle uses exactly two distinct lengths. The full support has weight enumerator
\[
              1+t^3+t^5+t^6+t^9+t^{10}+t^{12}+t^{15}
\]
of order seven at one, greater than \(15/3\). This illustrates the cancellation that the independent-column condition in (6) prevents.

The product identity and tests above are exact statements. They do not force a nonconstant value in every minimum-degree-three graph. In particular replacing the original edge weights in the strict total-degree argument is subject to [a separate obstruction](local_trace_barrier.md).

## Small checks

Run the [checker](check_local_trace.py) with assertions enabled, using Python 3.10 or later and the standard library.

~~~sh
python -B check_local_trace.py
~~~

The [receipt](check_local_trace.txt) covers all 464 binary linear codes of lengths one through five, with both unit and increasing integer weights and both reciprocal trace sets. There are 13,130 binary evaluations of (3) against the independent-column test (4), using diagonal cofactors directly. The ten-vertex calculation uses leaf stripping in actual connected spanning subgraphs. It finds 2,172 nonzero pairs of a mark and a degree-four monomial in the translated polynomial. The weight map has rank twelve and each of the twelve dyadic cycle weights is isolated individually. Six cycle exterior matrices have nullity zero and six have nullity one. These nullities are checked against the actual least degrees after translation. The other tests cover the root orders, the four-path controls and the separate local color inequalities. These checks do not prove the general identities or force a dyadic cycle for an arbitrary least graph.
