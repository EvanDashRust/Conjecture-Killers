# A shorter approach for the sharp third-menu bound

1 January 2027 UTC. This strengthens the sufficient distance in [the deficit lemma](deficit.md#1-sharp-deficit-explicit-approach-length). It also gives the correct leading distance for a sparse third set. The proof uses the general-position property at the zeros of a sparse polynomial. For background, ordinary representability by nonnegative sums at this scale is studied in [Chen, Hu, Mao and Zhang](https://arxiv.org/pdf/2610.32219#page=2). Here we require survival after deleting fewer than k intermediate sites, which is a different assertion.

## 1. Statement

Use \(t,A,B,C,a,b\) of the deficit lemma, with \(0=\min C,\ g=\gcd C,\ m=\max C/g,\ k=|C|-1\). Assume \(k\ge2\), and
\[
              L=(t-a-b)/g\quad\text{is a nonnegative integer}.
\]
For a nonnegative integer \(e<k\), put
\[
    S_k(v)=\sum_{j\ge1}(v-j(k-1))_+,\qquad
    N_e=2 S_k(m-k+e)+2(m-k)+e .
\]
If the combined deficit \(t+1-|A\cap[0,t]|-|B\cap[0,t]|\) is at most e and
\[
                              L\ge \max(m,N_e),
\]
then \(t\in A+B+C\). At \(L=m\) the assertion also holds by direct addition. In particular use
\[
            N_{k-1}= 2 S_k(m-1)+2m-k-1                       \tag{1}
\]
for the full k-unit obstruction, retaining the harmless minimum m. For \(k=1\) one available step suffices at any distance divisible by g with \(L\ge1\), via the direct ray. The exact flow test in [deficit §2](deficit.md#2-exact-optimum-with-endpoint-constraints) can give shorter distances on a specified C.

When the third set occupies asymptotic fraction \(1/2\) of its diameter and has gcd one, (1) is \((5/2+o(1))m\). At fraction \(1/3\) it is \((11/3+o(1))m\). As \(m/(k-1)\to\infty\), it is \(m^2/(k-1)+O(m)\) uniformly. The number of distinct additional choices required remains **one more increment than the deficit**. Nothing in the proof needs a second physical copy of the third menu.

## 2. Integer expansion below the diameter

Let \(D\subseteq[0,m]\) contain 0 and m, have gcd one and size \(k+1\). For every nonempty finite integer set X,
\[
        b_X=|X+D|-|X|<m
              \quad\Longrightarrow\quad |X|\le S_k(b_X).       \tag{2}
\]
We give the proof, including the constant. Translate X to nonnegative integers. Write U for the complex span of the monomials \(z^j\), \(j\in D\). Products of subspaces below mean the span of all products. It suffices to prove (2) for the dimension of any nonzero finite-dimensional subspace V of \(\mathbb C[z]\) with \(b=\dim(VU)-\dim V<m\), since for a monomial span the dimensions are the cardinalities in (2).

### Evaluation at a general member of U

There is a polynomial \(f\in U\) of degree m with m distinct nonzero roots such that the evaluation of U on **any k** roots has rank k. We use [Esterov and Lang, *Braid monodromy of univariate fewnomials*, Theorem 1](https://arxiv.org/pdf/2001.01634#page=2). The support is reduced because \(0\in D\) and the gcd is one. Only its full symmetric action on the m simple roots is needed. The space of coefficient vectors of degree m with nonzero constant and simple roots is connected, being the complement of a complex algebraic hypersurface in the coefficient space. The covering ordering all these roots is therefore connected by that action. On the full root list the evaluation has rank exactly k, since the only vanishing polynomials of U are multiples of f. Thus some k-by-k minor is nonzero somewhere on the ordered covering. A permutation of the ordering gives the same conclusion for every specified k positions. Each nonzero minor has zero set of empty interior by analytic continuation on the connected covering. Avoiding finitely many such zero sets proves the claim. We can also avoid any specified finite set of complex numbers among the roots, by excluding the corresponding proper hyperplanes. This last choice can be made anew at each induction step.

Let Y be the evaluated U in \(\mathbb C^m\) and W the evaluated V of dimension r. Avoid the roots of one nonzero polynomial of V, so W is supported on all m coordinates and \(r\ge1\). For the span of coordinatewise products,
\[
                             \dim(WY)\ge\min(m,r+k-1).          \tag{3}
\]
Choose r pivot coordinates on W and a basis with the identity matrix at the pivots. Since Y contains the constant one, the product projects onto all pivot coordinates. For a basis vector i use only vectors of Y vanishing at its own pivot. Their products vanish on all pivots. If this basis vector has at least \(k-1\) nonzero entries off the pivots, these products have rank at least \(k-1\) by evaluating on any \(k-1\) such positions together with that pivot. Otherwise they generate every vector on its off-pivot support by the same independence for smaller subsets. If every basis vector is in this latter case these supports cover the complement of the pivots, proving (3).

### Dividing out a polynomial

Let \(V'=\{q:fq\in V\}\). Then \(\dim V'=\dim V-r\), by simple roots and polynomial division. The kernel of evaluation on VU contains both \(fV\) and \(fV'U\). Thus
\[
 b\ge\dim(WY),\qquad
       \dim(V'U)\le \dim V+b-\dim(WY).
\]
Since \(b<m\), (3) now gives
\[
                r\le b-k+1,\qquad
          \dim(V'U)-\dim V'\le b-k+1 .                        \tag{4}
\]
In particular \(b\ge k\) when V is nonzero. Iterate on \(V'\) if nonzero. At each step the dimension removed is bounded by the previous gain minus \(k-1\), and the gain on the remainder has that same bound. Summing proves (2).

For example with \(D=[0,k-1]\cup\{m\}\) and X the h-fold sum of D (zero-fold allowed), the bound is attained whenever \((h+1)(k-1)+1<m\). Indeed X is the disjoint union of \(jm+[0,(h-j)(k-1)]\) for \(0\le j\le h\). Its gain is \((h+1)(k-1)+1\), and (2) is an equality. These are tests of the dimension estimate only.

## 3. Cutting from both sides

Use \(D=C/g\). For a miss at a deficit at most e, [the directed-cut argument](deficit.md#1-sharp-deficit-explicit-approach-length) supplies a set U of indices on the progression \(a+g[0,L]\) containing zero with \(L\notin U+D\) and
\[
                 |(U+D)\cap[0,L]|-|U|\le e .
\]
Take \(V=L-([0,L]\setminus(U+D))\). Thus \(0\in V,\ L\notin U+V+D,\ |U|+|V|\ge L+1-e\). Both U and V have truncated gain at most e because the other set reflects to forbidden sites. The argument also works directly if these are just two sets in the normalized progression.

For either list X, at most \(m-k\) of its entries can lie in \([L-m+1,L]\). Indeed the opposite list contains zero and the k different sites \(L-d\) with \(d\in D-\{m\}\) are impossible. Put \(X'=X\cap[0,L-m]\), nonempty. Then
\[
                  |X'+D|-|X'|\le m-k+e <m.
\]
Apply (2) and add back the tail. Combining both bounds gives
\[
    L+1-e\le |U|+|V|\le2S_k(m-k+e)+2(m-k).
\]
This is impossible at the stated distance. In particular the minimum internal cut between 0 and L in the positive-step graph of D is exactly k once \(L>m\) and \(L\ge N_{k-1}\). For the lower bound take the reachable set after a putative smaller cut, for the upper bound delete the k immediate successors.

## 4. Worst-case growth and a sharp sparse test

Set \(D=\{0\}\cup[m-k+1,m]\), \(2\le k<m\), and
\[
           a_0=m-k+1,\qquad j=\left\lceil\frac{a_0-1}{k-1}\right\rceil .
\]
The number \(j a_0-1\) is not a sum of any number of members of D. Indeed fewer than j positive terms give at most \((j-1)m<j a_0-1\), and j or more give at least \(j a_0\). At \(L=m+j a_0-1\) no path can begin with the step m. Deleting the other \(k-1\) initial positions suffices to disconnect it. By the cut characterization this is an actual numerical miss with deficit below k. Consequently the worst uniform distance is at least \(m+j a_0=m^2/(k-1)-O(m)\), giving the sharp leading term of (1).

For \(k=2,\ D=\{0,u,m\}\) one can do better. With \(1\le u<m,\ (u,m)=1\), every \(L\ge u(m-1)+1\) has two internally disjoint paths or a direct arc. Write \(L=au+bm\) with \(0\le a<m\), so \(b\ge1\). If \(a>0\) the two orders consisting of all u steps then all m steps, and vice versa, are internally disjoint. Same-type initial runs can intersect only at a multiple of um, beyond the u-run. The final runs are disjoint by reflection. The other comparisons are between parallel runs in different residues modulo m or u. For the latter comparison when \(u\mid b\) one must ensure the u-runs do not overlap. The second starts at \(bm\ge um>au\), as required. If \(a=0\) and \(b\ge u\), replace one packet of u steps of length m by m steps of length u in the all-m path. To avoid sharing any internal multiple of m when \(b>u\), use instead the path starting with one u step, then \(b-u\) steps of length m, and finally \(m-1\) steps of length u. Only its endpoints are zero modulo m. When \(a=0\) the inequality on L indeed implies \(b\ge u\).

This proves the worst-case cutoff \((m-1)^2+1\) at \(k=2\) for \(m\ge3\), using the previous lower example with \(u=m-1\). The estimate for general k does not claim an optimum additive term.

See [the checks](check_reach.py) for independent split-vertex flow comparisons, the small-gain inequality and the extremal examples. The generic-root argument is a written complex-polynomial proof.
