# Four-dimensional radical prescribed at the two exceptional turn sites

31 December 2026 UTC. A finite test of the remaining pair of exceptional vertices in [the exact turn spectra](two_turn_table.md). It uses **only incidence weights modulo two** after an integral change of the two local price triples. This is another order-free necessary condition on a quotient with independent turn offers.

## 1. Statement

Use the simple connected cubic quotient Q, cycle rank r, and turn starts including the outgoing seam as in [the two-site test](two_turn_table.md#1-statement). There are exactly two exceptions x,y to the common parity of the three-start sums. Assume that all starts are at least two, and each simple cycle C on j sites has an independently available interval of physical prices \([A_C,2A_C-j]\) with \(A_C\) the sum of the starts. Suppose no such cycle yields a dyadic.

Subtract one from all three starts at x and also at y. This alters only accounting. All triple sums now have common parity. Write \(w_e\) for the **integer** charges obtained by adding the two incidence charges on e, using the [three-incidence formula](half_cut_rank.md#5-cubic-mixtures) at these changed starts. Write \(\mathcal C\) for the binary cycle space of Q and L for the subspace using no edges at either x or y. On \(\mathcal C\) use the form
\[
                     B(X,Y)=\sum_{e\in X\cap Y} w_e \pmod 2 .
\]
This is not the alternating form of the original fractional cut.

**Theorem.** Necessarily \(\dim L=r-4\), the restriction of B to L is nonsingular, and
\[
        \mathcal C=L\oplus\operatorname{rad}(B),\qquad
                     \dim\operatorname{rad}(B)=4 .              \tag{1}
\]
Hence every prescribed pair of local states, including nonvisits, is realized by a **unique even support** whose odd-weight edges form a cut in Q. This support need not be one circuit.

## 2. Three orders of precision

An even support determines at each of x,y one of the four local states. The local even patterns at each of the two vertices form a two-dimensional binary space. The map to the pair of patterns is linear with kernel L and is onto by the nonzero entries of [the turn table](two_turn_table.md#2-proof-by-changing-one-chosen-turn-at-a-time). Thus \(d=\dim L=r-4\).

For a linear space V with \(L\subseteq V\subseteq\mathcal C\) write
\[
                  Z_V(t)=\sum_{X\in V} t^{w(X)} ,\qquad u=1+t .
\]
Since Q is cubic, X has a unique partition into disjoint circuits. Replace the exponent on each circuit C by \(w(C)-D_C\), with the **original** preceding dyadic \(D_C\) before subtracting the two units. Let the resulting Laurent polynomial on V be \(P_V\). In each cell of the table the subtraction took exactly one unit per visited exceptional vertex. Thus every complete cell contributes \(u^d\) after subtraction. In particular \(P_L=u^d\) and \(P_V=0\) for \(V\supsetneq L\).

For every V as above,
\[
                        Z_V=P_V\pmod {u^{\dim V+3}} .           \tag{2}
\]
To see this, the price bounds imply
\(D_C\ge (3j+1)/2\), so \(D_C-j\ge3\) for \(j\ge5\) and also for \(j=3,4\) since \(D_C\ge8\) there. In the [correction expansion](dyadic_slack_rank.md#2-the-deletion-identity) index the changed circuits by an edge-disjoint family W. Each costs \(D_C\) orders because
\[
                    t^{w(C)-D_C}+t^{w(C)}
                       = t^{w(C)-D_C}u^{D_C}.
\]

Once W is fixed, the residual supports are an affine binary space or absent. Indeed they are obtained by imposing ones on all edges of W in V and removing those edges. At each visited vertex no residual incidence is possible by trivalence. This gives exactly the choices with W among the components. Their dimension, if nonempty, is at least \(\dim V-\sum_{C\in W}|C|\). For an affine binary space of dimension m, the principal sum of integer edge weights vanishes to order at least m by expanding the edge tests. Any consistent system of fewer than m prescribed incidence bits has even multiplicity. Hence every nonempty W costs at least \(\dim V+3\), proving (2).

## 3. The determinant

In a binary basis of an m-space V let \(c_e\) be the column representing the coordinate at e. Directly
\[
                    [u^m]Z_V
                      =\det\left(\sum_e w_e c_e c_e^{\mathsf T}\right)
                      =\det(B|_V).                             \tag{3}
\]
Indeed in the degree-m coefficient of the edge expansion only bases of m coordinates can contribute. All m bits can then be set to one uniquely, and the product of the first-order coefficients is the product of their integer weights modulo two. Cauchy–Binet gives the displayed determinant, including value one at dimension zero.

Thus (2) makes \(B|_L\) nonsingular and **every proper enlargement of L singular**. Take the four-dimensional orthogonal complement R of L in \(\mathcal C\), which is a direct complement by nonsingularity. For each nonzero \(f\in R\), singularity on \(L+\langle f\rangle\) gives \(B(f,f)=0\). For each two distinct nonzero \(f,g\in R\), singularity on \(L+\langle f,g\rangle\) now gives \(B(f,g)=0\). So R is the whole radical, proving (1). A vector in the radical meets every cycle evenly on its odd-weight edges, exactly the cut condition.

## 4. The residual spanning tree and precision filters

In fact \(H=Q-\{x,y\}\) is connected, since x and y are nonadjacent and dropping the six incidences and two sites has reduced rank by exactly four. Its cycles form L. By (3) the number of spanning trees of H containing **every even-weight edge in H** is odd. Indeed the complement of a coordinate basis is a spanning tree, and the weight of a basis is one precisely if all its edges have odd weight. In particular the even-weight edges of H form a forest. This conclusion uses the new weights after the turn subtraction.

The remaining two coefficients after the determinant in (2) are extra tests, valid for **every** subspace containing L. On the full space the required order is at least \(r+3\); on L one requires \(Z_L=u^d\bmod u^{d+3}\). If the graph avoids five-cycles one can replace 3 by 4 throughout (2), using \(D_C-|C|\ge4\) on all remaining lengths. In general the replacement
\[
                  g=\min_C\left(D_C-\lambda(C)\right)
\]
also works in place of 3 by counting the actual rank of the prescribed edge tests on each W. It is a necessary condition, with no requirement that a prescribed even support be a physical simple cycle.

[Finite controls](check_two_turn_radical.py) test the coefficient, rank and affine correction identities by independent cycle-space enumerations and test the radical implication on small binary forms. [Receipt](check_two_turn_radical.txt). The examples test the mathematics of the filter separately from satisfying all its hypotheses.
