# Half-integral circuit weights lose at most half the alternating rank

31 December 2026 UTC. A finite argument for mixed turn costs. It is independent of any minimum graph, bounded search or asymptotic comparison. It uses the [cycle deletion identity](dyadic_slack_rank.md#2-the-deletion-identity). The additional ingredient is a determinant for **unrooted** forests over the binary field.

## 1. A valuation on the cycle space

Let G be any finite loopless undirected graph, allowing parallel edges. Work over the binary field. Write \(\mathcal C(G)\) for its cycle space of even edge sets, \(r=\dim\mathcal C(G)\). Assign each edge a half-integer \(w_e\in\frac12\mathbb Z\), negative or zero allowed, such that \(w(C)=\sum_{e\in C}w_e\) is integral on every circuit. A parallel pair is a circuit. Put
\[
     D=\{e:2w_e\text{ odd}\},\qquad
     B_D(X,Y)=|X\cap Y\cap D|\pmod 2\quad(X,Y\in\mathcal C(G)).
\]
D is a cut since it has even intersection with every circuit. Indeed two-color each component along a spanning tree, changing color exactly at tree edges of D, and use each fundamental circuit. The form is alternating, of even rank \(2k\). Write \(\operatorname{ord}_1\) for order of vanishing at 1, allowing infinity at zero.

**Theorem.** The Laurent polynomial of the weights of even edge sets satisfies
\[
          \boxed{\displaystyle
       \operatorname{ord}_1 \sum_{X\in\mathcal C(G)} t^{w(X)}
                              \ \ge\ r-k .}                    \tag{1}
\]
This is hereditary in the following sense. On deleting edges, take the rank of the restriction of the same form to the smaller cycle space. It can only decrease. When \(k=0\) no rank is lost, even though the individual weights can be half-integral.

Set \(t=z^2,\ x=1+z\). It suffices to prove order \(2r-2k\) in x. On each edge outside D with \(a=2w_e\) even, write its factor on X as
\[
                      z^a+(1+z^a)[e\notin X].
\]
The second option deletes the edge and pays at least two orders in x. For a set W of such deletions the remaining even-space sum is on \(G-W\) and depends only on the edges of D. If the remaining edges outside D contain a cycle this sum vanishes, by toggling that cycle. Otherwise contract their forest. The resulting H is bipartite, since all contracted edges preserve the two colors and the remaining edges are in D.

Projection of even sets to H is bijective. Within each contracted tree the required parities have even sum precisely by the even condition at the contracted vertex, and can be met uniquely by peeling leaves. Thus \(r_H\ge r-|W|\). The ordinary edge dot product on \(\mathcal C(H)\) represents \(B_D\) restricted to this subspace. Write its rank as \(\beta\le2k\). It will suffice to get order at least \(2r_H-\beta\) on H, since the deletion terms add \(2|W|\). The reduction never substitutes a path of a different physical length into G.

## 2. An unrooted forest determinant

Give each edge of a loopless graph H a formal weight y, possibly different on every edge. Use the weighted Laplacian \(L(y)\) and the zero-diagonal adjacency matrix \(A(\sqrt y)\) with entries summing one square root per incident pair of vertices. In characteristic two
\[
              \sum_{F\text{ forest}}\prod_{e\in F}y_e
                   =\det\!\left(I+L(y)+A(\sqrt y)\right).          \tag{2}
\]
Forests are spanning here with isolated vertices permitted and no roots chosen.

For an elementary proof, in the determinant of a symmetric matrix all permutations with a cycle of length at least three cancel by reversing the first such cycle in a fixed order. Every transposition contributes the square of its entry. Thus the right side of (2) is a sum over matchings M, with factor \(\prod_{e\in M}y_e\), times the principal minor of \(I+L(y)\) off the vertices covered by M. This identity handles parallel edges by additivity of squaring.

Expand the identity diagonal in this minor. For each additional set U of roots outside the matching, the remaining principal minor of \(L(y)\) sums forests in which each tree has exactly one root among U and all the individual matching endpoints. To check this write \(L(y)=D_0\operatorname{diag}(y)D_0^{\mathsf T}\) for the binary incidence matrix. Cauchy–Binet takes square column minors after removing the root rows. A cycle makes the corresponding columns dependent. Any rootless tree gives a row dependency and the edge count then forces one root per component in every surviving forest. With just one root in each, leaf elimination gives determinant one.

Restore the matching edges. Each resulting tree has either one marked vertex or one marked edge. Conversely splitting at a chosen edge of a tree gives the two rooted trees used in the minor. Thus each tree of order a is counted \(a+(a-1)\) times, odd, proving (2).

## 3. Bipartite cancellation

We are left with H on v sites and m edges, with each edge carrying \(t_e=z^{a_e}\) for **odd** \(a_e\). Put \(y_e=t_e/(1+t_e)\). The even-space sum is
\[
 \sum_{X\in\mathcal C(H)}\prod_{e\in X}t_e
            =\prod_{e\in E(H)}(1+t_e)\,
                          \sum_{F\text{ forest}}\prod_{e\in F}y_e . \tag{3}
\]
Indeed on each edge expand \(t_e+(1+t_e)[e\notin X]\). For a surviving edge set F of first choices, all other edges are absent and the even sets of F have odd count just when F is a forest. Factoring the outside product gives (3).

The product in (3) has order m in x. Write L and A for the unweighted binary Laplacian and adjacency of H. At \(x=0\) one has \(y_e=x^{-1}+O(1)\), since each exponent is odd. Work over formal Laurent series in \(\sqrt{x}\), where the square roots exist. Multiplying the matrix in (2) by x gives
\[
                   L+\sqrt{x}\, A + O(x).
\]
For \(f,g\in\ker L\), one has \(f^{\mathsf T}A g=0\). In fact with bipartition \(I,J\), diagonal degree matrices \(D_I,D_J\), and incidence between parts T,
\[
       f_I^{\mathsf T} D_I g_I
            = f_I^{\mathsf T}T g_J
            = f_J^{\mathsf T}D_J g_J.
\]
The sum of the two outside expressions equals \(f^{\mathsf T} A g\) by \(L g=0\), and is zero.

Choose a constant basis ending with a basis for \(\ker L\) and apply the same change to rows and columns by congruence. The rows and columns of the last block now each contribute a factor \(\sqrt x\). The corner block permits both divisions because it is \(O(x)\) by the previous identity. Consequently the determinant in (2) has order at least \(-\operatorname{rank} L\), giving order at least \(m-\operatorname{rank} L\) for (3).

Finally the radical of the edge dot product on \(\mathcal C(H)\) is its intersection with the cut space. It is the image under \(D_0^{\mathsf T}\) of \(\ker L\), with kernel consisting of the functions constant on each component. Its dimension is \(v-\operatorname{rank} L-\kappa(H)=r_H-\beta\). Thus \(m-\operatorname{rank} L=2r_H-\beta\), as required in §1. This proves (1).

The graphic restriction matters. For example the binary linear code with generator columns all seven nonzero three-bit vectors has zero Gram matrix and all seven nonzero words of weight four. At weight one half per coordinate its enumerator is \(1+t^2\), of order two at one despite dimension three. An argument using only an abstract binary alternating form would not prove (1).

## 4. The physical rank test

Suppose G is a simple quotient graph with physical cycles priced as follows. On each simple cycle C there is an independent physical realization of **every integer** in
\[
                  [a_C,\,2a_C-b_C],\qquad a_C=w(C)\ge3
\]
with the interval nonempty. Here “independent” requires that all terms used to make each one cycle are compatible. Different cycles are separate tests. Let \(d_C\) be the largest power of two at most \(a_C\). Under dyadic avoidance \(a_C>d_C\) and \(2a_C-b_C<2d_C\). Put \(s_C=a_C-d_C>0\). Then for some two edge-disjoint families F and W, disjointness required within each family only,
\[
      \sum_{C\in F}(b_C-1)\ \ge\
           2r-2k_{G-W}-2\left(\lambda(W)-\sum_{C\in W}d_C\right), \tag{4}
\]
where \(\lambda(W)=r-r(G-E(W))\) and \(2k_{G-W}\) uses the restricted alternating form. In particular the sufficient tests of [the integer version](rank_intervals.md#1-from-actual-intervals-to-a-dyadic) have a variant with \(r-k\) in place of r in the rank budget.

Indeed use the polynomial \(\sum_F t^{\sum_{C\in F}s_C}\). Its degree is at most half the maximum left side since \(2s_C\le b_C-1\), and its constant coefficient is one. In the deletion identity use \(t^{a_C}\) as the principal cycle factor. Its product over a decomposition is the weight of that even set, independent of decomposition because the circuit sums are sums of fixed edge weights. Thus (1) on the residual graph applies and each correction costs \(d_C\) orders as in the integer proof. Minimize the resulting lower bound on order at one over W. This gives (4).

In particular suppose \(b_C\le |C|\) and \(2a_C-b_C\ge2\lambda(C)-2\) on every cycle, and \(2(r-k)\ge M=\sum_v\lfloor d(v)/2\rfloor>0\). Then a physical dyadic is forced. Otherwise \(d_C\ge\lambda(C)\) and subadditivity gives a lower bound M on the right in (4), whereas a nonempty family has left side at most \(M-1\), and the empty family cannot attain M.

## 5. Cubic mixtures

On a connected simple cubic quotient with three turns at each vertex let the integer start for each turn be \(a_{ij}\), including one outgoing seam. Require all prices in \([a_{ij},2a_{ij}-1]\) at each turn, independently along a cycle. For the main application all starts are at least two. Set
\[
               \alpha_i=(a_{ij}+a_{ik}-a_{jk})/2
\]
at each incidence and assign each edge the sum of the charges at its ends. Then \(a_C\) is the sum of its turn starts, and the cut D consists exactly of edges between vertices of opposite parity of the sum of their three starts. The resulting cycle has \(b_C=|C|\), and at starts at least two it passes the required \(\lambda(C)\) test. Thus, for n vertices,
\[
              2r=n+2,\qquad M=n,\qquad
        \operatorname{rank}B_D\le2\quad\Longrightarrow\quad
                       \text{a physical dyadic}.
\]
This allows one vertex of different parity and, more generally, any cut with at most three edges, including cuts separating two large regions. Indeed on the space of even subsets of three coordinates the dot product has rank at most two. At one vertex the cut has at most three edges. The test can also handle starts one subject to the actual \(\lambda(C)\) condition. Even if a quotient vertex represents a single site, prices must be charged only once per visited turn.

The [two numerical examples](mixed_turn_rank.md) have alternating rank four. Indeed it is at least four by the preceding test and at most four since their cycle ranks are four and five. Thus this rank cutoff cannot be increased even by one pair **for arbitrary numerical turn data**. These are not actual graph counterexamples.

For another application, take a bipartition of V of any graph and assign weight one half on every crossing edge, zero on the others. Formula (1) controls the binary polynomial enumerating even sets by **half** their number of cut edges. At an arbitrary parity pattern the precise cost is a matrix rank on the actual cycle space, computable on any fundamental circuit basis.

[Finite controls](check_half_cut_rank.py) and [receipt](check_half_cut_rank.txt) test (1) on signed examples and (2) independently of the valuation. These checks are separate from the general proof.
