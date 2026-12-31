# A polylogarithmic loss for the prescribed circuit of a tuple

31 December 2026 UTC. This improves [the endpoint estimate](paid_tuple_walks.md) by summing **closed** walks with the same repeated labels and supports exposed as two kinds of matrix indices. The trace controls only the count. The forbidden cycle at the end uses a single simple traversal and each real support at most once.

## 1. Statement

Use the [physical setup and notation](paid_tuple_walks.md#1-setup-and-bound) of the tuple lemma. Each record gives q distinct labels in a specified order, one available price for each successive pair, and an available price on a chord chosen by the proof. The cyclic price sum D is dyadic. The prices are fixed across the records, at most P, with paths private between records and open interiors off all K labels. We do not require any compatibility between two traversals of one record. Put
\[
    L=1+\lceil(q+1)\log_2 K\rceil,\qquad
    B=L^{q+\binom q2},\qquad \Gamma=4qB .
\]
Then the number m of records satisfies
\[
                 \boxed{m\le4096 q^q B\Gamma^5 (14qP)^2 L^2 K.}    \tag{1}
\]
In particular the loss is polylogarithmic in K at fixed q and P. There is still a price-grouping factor if the profiles differ. The proof also gives a concrete bound on the dyadic length needed, since all traversals below have the specified prices.

## 2. Inputs and normalization

We recall the conclusions from [§§2–3 of the tuple argument](paid_tuple_walks.md#2-distinct-neighbors-of-a-small-role). They precede any endpoint decay iteration.

* There is a sublist of \(M\ge m/(2q^q B)\) records with disjoint label sets between roles. There were at most \(K^{q+1}\) records originally, since q copies of the same ordered tuple would give the forbidden cycle. We may suppose the list nonempty.
* At role i with \(n_i\) labels, the frequency distribution \(\pi_i\) in this list lies between \(1/(\Gamma n_i)\) and \(\Gamma/n_i\) at each label. A chord joining a smallest role j and another role k has pair frequencies at most \(\Gamma^2/M\). Its price p is at most P.
* We have a closed word on the roles, cut at j, of \(\ell\le14qP\) transitions and dyadic total price W. It starts and ends with a chord transition and every segment avoiding designated chord transitions has distinct roles. Indeed take several copies of the cyclic order split into its two j,k arcs and insert positive even counts of chord steps between consecutive arcs. The arithmetic there gives \(W<4p(D+4p)\).

At each role i let \(d_i(u)=M\pi_i(u)\) be the number of records with that label. Use the matrix \(E_i\), with rows indexed by the role's labels and columns by all M records, given by
\[
     E_i(u,a)= [\text{record }a\text{ has label }u\text{ at role }i]
                                               /\sqrt{d_i(u)}.
\]
Its rows are orthonormal. A transition from role i to role j is represented by \(E_iE_j^\top\). Every factor has Euclidean operator norm at most one. A single transition is the row-stochastic matrix of choosing a uniform record from the current label and moving to its next label, conjugated on the left by \(\operatorname{diag}(\sqrt{\pi_i})\) and on the right by \(\operatorname{diag}(1/\sqrt{\pi_j})\). Consecutive normalizations cancel. Transposition reverses the word.

Write \(\rho=\Gamma^5K/M\). Any product of whole transitions containing a designated chord has all row and column norms at most \(\sqrt{\rho}\). To check this, a chord from role a to c gives conditional probabilities at most \(\Gamma^3 n_a/M\) by the pair bound. This gives domination after the chord by \(\Gamma^4 n_a n_c/M\) times the next marginal from every initial distribution. All further transitions take the corresponding marginal exactly to the next one. Hence at any final role i, each entry of the stochastic product is at most
\[
                     \Gamma^5 n_a n_c/(Mn_i)\le \rho ,
\]
because j minimizes the support size. The same calculation holds in reverse. For the normalized product, the square of one entry is the product of the forward and reversed probabilities there. Summing along a row or column gives the claimed norm bound. Independently, a row of \(E_i^\top\) has squared norm \(1/d_i(u)\le\rho\); so does a column of \(E_i\). These will pay even the shortest distance between two uses of the same record.

## 3. Collision estimates on a closed walk

Let P' be the matrix product for the specified closed word, and put
\[
                    H=P' (P')^\top .
\]
Thus one period goes forward then backward. H is positive semidefinite with eigenvalue one: each transition takes the column vector of square roots of the next marginal to the corresponding current vector. Let t be the smallest power of two at least \(8\log_2(M+K)\), so \(t<16L\), and put \(T=\operatorname{tr}(H^t)\ge1\).

Expand the trace over the circular word of t periods. It has \(2\ell t\) label positions and \(2\ell t\) record positions, one record between each pair of labels. A position at the seam is counted only once. All summands are nonnegative. If a summand is positive and has no repeated label and no repeated record, select the corresponding physical passage at each step. Different roles have different labels. Different passages are private, so they make one simple cycle of length \(2tW\), impossible. In particular it would be insufficient here merely to avoid repetitions at the label positions.

If \(\rho\ge1\) the required bound already follows, so assume \(0<\rho<1\). Fix two positions testing a single collision. They are either label positions of one role, or any two record positions. The mass of summands in which the two indices agree equals
\[
                         \sum_x U_1(x,x)U_2(x,x),                  \tag{2}
\]
where the two products \(U_i\) follow the two complementary segments of the circular matrix sequence. For record positions this really uses the same index among the M records, including when the roles at those transitions differ.

Write \(l_i\) for the length of segment i in individual factors E or their transposes, so \(l_1+l_2=2t(2\ell)\). Each diagonal entry in (2) is at most \(\rho\). For two label occurrences, each nonempty segment from that role to itself contains a chord: arc boundaries in the doubled word are still separated by designated steps. Thus use the forward probability bound on the diagonal. For record occurrences, the first factor is of the form \(E_j^\top\) and the last is of the form \(E_k\). Their row and column norms give the bound by contraction through the intervening factors.

Now put \(l_0=4\ell\), the number of individual matrix factors in one period. In each segment retain \(a_i\) whole consecutive aligned periods, leaving at least one whole period between them and either endpoint. Take as many as possible, with zero permitted. Then
\[
                     a_i\ge l_i/l_0-4,\qquad
                    1-8/t\le\lambda_1+\lambda_2\le1,\qquad
                              \lambda_i=a_i/t .
\]
Indeed a loss of less than one period aligns each end, then a further period at either side suffices. When \(a_i>0\), write
\[
                     U_i=A_i H^{a_i}B_i.
\]
Rows of \(A_i\) and columns of \(B_i\) have norm at most \(\sqrt\rho\). At a record endpoint use the first or last factor as before. At a label endpoint the respective product starts and ends at label positions and contains a whole aligned period, so use the chord estimate. The operator norms are still at most one.

For the row and column vectors \(v_x^\top,w_x\) just used, Cauchy–Schwarz for the positive semidefinite power and Hölder on its eigenvalues give
\[
    U_i(x,x)
      \le \rho^{1-\lambda_i}
           (v_x^\top H^t v_x)^{\lambda_i/2}
           (w_x^\top H^t w_x)^{\lambda_i/2}.
\]
In detail \(v^\top H^a v\le\|v\|^{2(1-a/t)}(v^\top H^t v)^{a/t}\), by applying the weighted power inequality in an orthonormal eigenbasis. Each of the two families of bracketed quantities sums over x to at most T, since \(A_i^\top A_i\) and \(B_iB_i^\top\) are bounded by the identity. At \(a_i=0\) just use the earlier bound \(\rho\), omitting both brackets.

Apply Hölder to (2), using 1 for the remaining exponent \(1-\lambda_1-\lambda_2\). The mass is at most
\[
    \rho^{\,2-\lambda_1-\lambda_2}
    T^{\,\lambda_1+\lambda_2}
    (M+K)^{1-\lambda_1-\lambda_2}
                  \le 2\rho\,T ,
\]
since \(T\ge1\) and \((M+K)^{8/t}\le2\). The bound is for the **whole collision**, including arbitrary repetitions elsewhere.

## 4. Summing the mass

There are fewer than \((2\ell t)^2\) pairs to consider, counting both types. Every positive summand has one of these collisions, so
\[
                      1\le 8\ell^2 t^2 \rho .
\]
Using \(t<16L\), \(\ell\le14qP\) and the sublist bound proves (1).

Only dyadic avoidance up to \(2tW<128 Lp(D+4p)\), and the initial D test on fully repeated tuples, was needed. The projection used in the proof is an accounting device. No cycle in it is lifted unless all label indices and all record indices are different.

The [exact arithmetic controls](check_tuple_trace.py) and [receipt](check_tuple_trace.txt) include 1,050 price words and 4,608 direct checks of diagonal collision masses against closed tours on 256 small record arrays. The arrays test the counting identity independently of graph avoidance. These computations do not verify the spectral inequalities in general.
