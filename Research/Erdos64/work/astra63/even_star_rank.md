# Even-star rank at exact physical capacity

29 December 2026 UTC. A finite degree restriction from the [weighted capacity comparison](capacity_stars.md). The new part is to test **all the directions of a high middle at once** using a multilinear form. No comparison between logical and physical cycles is used.

## The restriction

Use disjoint sets A of branches and B of middles with chosen incidences in a simple dyadic-free graph. For bits on the incidences, call a state admissible if each middle uses zero or two and at most one branch uses one or two. We require that **zero is the only admissible state**. As recalled below this holds at either the unrestricted order minimum or the one-defect order minimum. It does not require an edge tie-break.

Omit middles of degree below two. All degrees are in the chosen relation. Write \(m_i\) for middle counts by degree, and assume exact capacity
\[
                   m_2+2m_{\ge3}=2|A|-2 .
\]
Suppose \(|A|\ge2\). All branches have degree at least two. Indeed if a branch has degree at most one, dropping it loses at most one unit in the weighted total, contradicting the [capacity inequality](linear_pocket.md) on the remaining branches.

For any branch f,
\[
 \boxed{\displaystyle
       \sum_{\substack{b\in B\\d_b\ge4}}
                 \big(d_b-4+\mathbf1_{d_b\ {\rm odd}}\big)
       \ \le\
       \sum_{\substack{a\in A-\{f\}\\d_a\ge4}}
                 \big(d_a-2-\mathbf1_{d_a\ {\rm odd}}\big).}             \tag{1}
\]
In particular discard the **largest** branch contribution. A high middle of degree five or six costs two, one of degree seven or eight costs four, and these charges add without needing any independence or cubic-neighbor assumption on the high sites.

For a physical bipartite graph of minimum degree two and total truncated deficit four, write \(a=|A|,b=|B|\), and let E count the vertices of even degree **at least four on both sides together**. Applying (1) in both directions gives
\[
 \boxed{\qquad
              d(v)-2-\mathbf1_{d(v)\ {\rm odd}}\ \le\
                 E+a-b\qquad(v\in A).}\tag{2}
\]
and the reflected formula on B. Here \(a-b\in\{-1,0,1\}\). Thus on equal sides the maximum degree is at most \(E+3\), even with arbitrarily many odd high vertices. In particular at two even high sites the maximum degree is at most five. This applies to a bipartite exterior in the [genuine defect comparison](terminal_comparison.md#application-to-the-bipartite-exterior). It does not say that all exteriors are bipartite, or give an absolute bound on E.

## Physical license

An admissible nonempty selection projects to a graph on the used branches with one edge for each used middle. Square exclusion gives simplicity. A simple dyadic cycle lifts along distinct two-step passages, impossible. A possible leaf at the sole exceptional branch can be pruned. The remaining graph is nonempty, has minimum degree at least two, and has at most one bivalent.

At order at most the one-defect minimum N this is already forbidden since at least one middle is omitted. At the unrestricted minimum the projected order u obeys \(u\le|A|\) and \(3u-1\le2|B|\). Hence \(2u\le |A|+|B|\), as in [the free branch argument](capacity_stars.md#physical-license-for-a-free-branch). If a bivalent occurs, identifying that vertex in two copies gives a strictly smaller unrestricted example, with all cycles confined to a single copy. Otherwise use the projection itself. This verifies the license even when the two minima differ.

## Highest differences

All vector spaces and sums in this section use \(\mathbb F_2\). Regard the incidence bits on each branch a as a word \(x_a\) of length \(d_a\). Use
\[
       q_a(x_a)=\sum_i x_i+\sum_{i<j}x_i x_j,\qquad
       P(x)=\prod_{a\ne f}(1+q_a(x_a)).
\]
On any state using zero or two incidences at each middle, P is one at zero and zero everywhere else. Indeed \(q_a\) excludes both weights one and two, and the physical license rules out the remainder except zero. We need no converse description of the zeros of \(q_a\).

Let \(n=2|A|-2\). For directions \(v_1,\ldots,v_n\) on the incidence bits put
\[
              \Omega(v_1,\ldots,v_n)
                   =\sum_{S\subseteq[n]}P\left(\sum_{i\in S}v_i\right).
\]
Since the total degree of P is at most n, expansion in n binary parameters kills every term except the coefficient using each parameter once. This gives a multilinear form. It is alternating, since two equal directions make each argument in the sum occur an even number of times.

At each middle b let \(Z_b\) be the even words on its star. Use one direction at a bivalent middle and two at each larger middle, all in \(Z_b\) on the indicated stars only. There are n directions in total. Then
\[
           \Omega=\prod_{d_b=2}\lambda_b\,
                     \prod_{d_b\ge3}(u_b\mathbin{\cdot}v_b),            \tag{3}
\]
where the single direction is \((\lambda_b,\lambda_b)\) and \(u_b,v_b\) are the two directions. Indeed use \(e_0+e_i,\ i\ne0\) as the basis on each larger star. Two distinct basis directions span just zero and three pairs. Hence when the single directions are nonzero and the two directions in each larger group are distinct basis elements, all the resulting states are physically tested and only zero contributes. This is exactly the dot product rule on those basis pairs. The diagonal terms vanish by alternation. Multilinearity proves (3). Arbitrary even words of weight greater than two have **not** been projected as real paths.

On the branch side \(\Omega\) ignores f and factors through the quotient by constant all-ones words on each odd branch different from f. Indeed the polar form of \(q_a\) is
\[
           q_a(u+v)+q_a(u)+q_a(v)
                   =u\mathbin{\cdot}v+\Big(\sum u_i\Big)\Big(\sum v_i\Big).
\]
An all-ones word in odd dimension annihilates this form. In a highest-degree term each factor of P must supply a pair of distinct parameters through its polar form. A direction in that radical cannot occur. Equivalently, differencing P in such a direction drops its degree by at least two, and the remaining \(n-1\) differences then vanish.

## Injectivity

At each middle retain a subspace \(T_b\subseteq Z_b\). At degree two and at every odd degree take all of \(Z_b\). At even degree at least four take **any** complement in \(Z_b\) to the all-ones line. The dot product is nondegenerate on every \(T_b\) of the two-direction type, since the orthogonal complement of \(Z_b\) is the all-ones line in the full coordinate space.

The natural map by reading the same bits at their opposite ends
\[
 \bigoplus_b T_b\longrightarrow
 \bigoplus_{a\ne f}\mathbb F_2^{d_a}/R_a,\qquad
 R_a=\begin{cases}
       \langle\mathbf1\rangle & d_a\text{ odd},\\
       0 & d_a\text{ even}
     \end{cases}                                                       \tag{4}
\]
is injective. Suppose a kernel vector v has nonzero component at b. In (3) fill one direction at b with v itself and its other direction, if needed, with a partner pairing to one with \(v_b\). At every other middle j fill the directions with local factor one, including \(v_j\) as a direction whenever it is nonzero. Expand the v slot linearly over its middle components. Each term from \(j\ne b\) vanishes by a repeated direction, leaving one by (3). But (4) and the branch-side factorization would give zero.

The source dimension is \(n+\sum_{d_b\ge4}(d_b-4+\mathbf1_{d_b\ {\rm odd}})\), the target dimension is \(n+\sum_{a\ne f,d_a\ge4}(d_a-2-\mathbf1_{d_a\ {\rm odd}})\). This proves (1).

## Consequences and equality

Let A,B now form a physical bipartite graph under the stated license, of minimum degree two with a total of four bivalents. Writing \(z_A,z_B\) for the bivalent counts, the two capacity tests
\[
                     2b-z_B\le2a-2,\qquad 2a-z_A\le2b-2
\]
are both equalities. In particular \(z_A-z_B=4(a-b)\). For \(S_A=\sum_{v\in A}(d(v)-3)_+\) and its analogue \(S_B\), degree sums give \(S_A-S_B=a-b\). In (1) the middle side is \(S_B\) minus the number of even high sites there, while the unshortened branch side is \(S_A\) plus the corresponding count. This proves (2).

Here are additional constraints at equality in (1). Let \(\mathcal E\) be the set of even middles of degree at least four. On the entire even middle space use the kernel K of (4), before taking complements. Thus at every branch other than f, the bits at an even branch vanish and those at an odd branch are constant. Then
\[
              \dim K=|\mathcal E|
\]
and **every** choice of one incidence at each member of \(\mathcal E\) reads out independent bits on K. Indeed take the complement at that middle by making its selected incidence zero. The restricted map is a bijection by (4) and equality of dimensions. In particular no such middle touches an even branch different from f and no two such middles share a neighbor other than f.

Moreover the even middles can be ordered with pivot bits \(\lambda_i\) on K such that every incidence at the i-th of them reads \(\lambda_i\) plus a linear form in earlier bits. Choose one initial set of pivots. Each possible replacement at i has coefficient one on its own pivot by the basis property. Draw an arrow from j to i whenever some replacement at i uses j as well. A shortest directed cycle has no chords. At each of its sites make a replacement containing the preceding pivot. Modulo the outside pivots the sum of these new forms vanishes, contrary to simultaneous independence. This is the triangular argument of [the earlier rank test](capacity_patterns.md#which-degree-four-stars-can-supply-this-rank). Here it applies to the entire output kernel and all even arities.

More generally let \(\sigma\) be the right side of (1) minus the left. Then \(\dim K\ge|\mathcal E|-\sigma\), while every choice of one incidence at each member of \(\mathcal E\) still reads K injectively. Thus if such a choice contains z forced zero bits and the other bits represent at most c distinct nonzero linear forms, then \(\sigma\ge|\mathcal E|-c\ge z\). This includes losses from coincident forms forced by other middles' parity constraints, not only from shared branches.

In the balanced case with just two even high vertices, assume in addition that the high set is independent. By (2) all highs are of degree four or five. By [the simultaneous trim test](capacity_stars.md#application-to-four-units-of-deficit) at least two of them are of degree four. Thus exactly two are four, each other high is five, and equality in (1) holds for **every** choice of high f in either orientation. There is no assertion that such an extremal configuration exists.

The [finite controls](check_even_star_rank.py), with [output](check_even_star_rank.txt), enumerate incidence systems with at most four branches, allowing repeated neighborhoods of different middles, and test the bit condition by direct state search. They check all free branches and pivot choices on the 115 systems that pass. No larger-middle system in the supplementary seeded sample passed the bit condition. The local space checks extend through arity 20. The controls are separate from the physical order descent and do not certify existence of a large extremizer.
