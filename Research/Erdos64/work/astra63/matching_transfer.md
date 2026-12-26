# Matchings distinguish circuits on a power layer

This is a finite refinement of the [power-sized support calculation](dyadic_support.md). The exact upper-layer selector works at arbitrary degree. At maximum degree three there is also a relation to all smaller supports and an exact test through successive powers. The lower-layer correction can be nonzero even on an actual cubic graph having no simple cycle at either tested size.

## Exact isolation of the upper size without any degree bound

Let \(G\) be any finite simple graph. Use the binary cycle space, identifying words with their edge sets. Write \(m_{e,k}(S)\) for the parity of the number of \(k\)-edge matchings contained in \(S\) and using a prescribed edge e. It is the restriction of the polynomial
\[
                         \sum_{M\ni e,\ |M|=k}\prod_{f\in M}x_f
\]
over such matchings, of degree at most k on the cycle space.

If \(S\) is even and \(|S|=2k\), then
\[
                m_{e,k}(S)=[S\text{ is a simple cycle containing }e].       \tag{1}
\]
Indeed a matching of size k uses \(2k\) vertices. The even support has at most \(2k\) nonisolated sites, with equality only if every positive support degree is two. Thus the matching forces disjoint simple cycles and is perfect on their union. Odd cycles prevent it. On an even cycle containing the prescribed edge its alternating choice is unique. Each other even cycle has two choices, giving zero parity.

In particular let \(p\ge2\) be dyadic, allowing \(p=2\). On any support family with weights less than \(3p\), the product
\[
                    {\bf1}_{p\mid |S|}\ m_{e,p}(S)                         \tag{2}
\]
is exactly the indicator of a single \(2p\)-cycle through e. It vanishes even on connected branching supports.

## Width and the top coefficient

For (3) and (4) allow any positive integer p. Let \(a+V\) be an affine family of even edge sets of dimension d, with maximum weight \(W\ge 2p\), and let \(h=W-2p\). There is no cap on W here. On this family the following polynomial has degree at most \(p+h=W-p\) and indicates a single \(2p\)-cycle through e.
\[
       m_{e,p}(S)\sum_{j=0}^h [z^j]\,(1+z)^{|S|-2p}.                         \tag{3}
\]
Use the power series for negative exponents. Each coefficient is a binary polynomial of degree at most j, by multiplying the elementary symmetric expansion for \((1+z)^{|S|}\) by the fixed series \((1+z)^{-2p}\). For \(|S|<2p\) the matching vanishes. Otherwise the sum is the sum of all binomial coefficients for \(|S|-2p\), which is odd just when that difference is zero. For \(W<3p\) and even-cardinality words, (3) improves the degree \(2p-2\) of (2) whenever \(W<3p-2\).

If \(d>p+h\), the number of such cycles in the family is even. If nonzero it is at least \(2^{d-p-h}\), by the highest monomial argument of [the support theorem](dyadic_support.md#the-parity-and-the-count). For example taking the full cycle space, all degrees odd and \(2p=|V(G)|\), the universal weight bound \(\sum_v\lfloor\deg v/2\rfloor\) gives this evenness for a connected graph. This is the marked Hamiltonian parity statement, derived here from the degree count.

For a set \(I\) of \(k\) edges define \(F_V(I)\) as follows. If the k coordinate forms on V are dependent put \(F_V(I)=0\). Otherwise let \(V_I\) be their common kernel in V. Take the determinant of the Gram matrix of the binary edge-intersection form on a basis of \(V_I\), using one for the empty determinant. These are finite basis-independent tests. At \(d=p+h\) the parity just discussed is exactly
\[
                          \sum_{M\ni e,\ |M|=p} F_V(M).                    \tag{4}
\]
Indeed, for a fixed M impose all p of its edge coordinates equal to one. If the forms are dependent, a nonempty slice has dimension above h and the sum over the slice vanishes. If independent, this affine slice always exists and has direction \(V_M\) of dimension h. Only the degree-h elementary term contributes. Its sum is the sum of maximal minors of the basis matrix, equal to the Gram determinant by binary Cauchy–Binet. This proof includes odd h and affine families whose weights need not be even. In particular (4) is independent of the translating word a.

## A transfer across support sizes

For this section take \(S\) to be a disjoint union of simple cycles, as happens for every even support in a subcubic graph. Let \(m_k(S)\) count all k-matchings modulo two. Let \(u_j(S)\) count the even sub-supports of size j, and \(u_{e,j}(S)\) those of size j containing e, all modulo two. The empty sub-support counts at zero.

If k is a power of two and \(2k\mid |S|\), then
\[
 \begin{aligned}
                    m_k(S)&=u_k(S),\\
                    m_{e,k}(S)&=u_{e,k}(S)
                                +[e\in S]\sum_{j=0}^{k-1}u_j(S).            \tag{5}
 \end{aligned}
\]
The marked and unmarked versions are different. For example a single cycle of length \(2k\) has even unmarked perfect matching count and marked count one at each of its edges.

For the proof let \(M(t),M_e(t)\) be the ordinary matching polynomials by size, with the edge required in the latter. Work over the binary field. With \(t=z/(1+z)^2\), the path on n vertices has matching polynomial
\[
                         \frac{1+z^{n+1}}{(1+z)^{n+1}},
\]
as follows from the two-term recurrence and the cases zero and one vertices. The cycle of length l consequently has polynomial \((1+z^l)/(1+z)^l\), by deleting an edge or using it. Put \(U(z)=\sum_j u_j(S)z^j\) and similarly \(U_e(z)\). Factoring over the cycles gives
\[
 \begin{aligned}
 M(t(z))&=\frac{U(z)}{(1+z)^{|S|}},\\
 M_e(t(z))&=\frac{U_e(z)+[e\in S]\frac{z}{1+z}U(z)}
                       {(1+z)^{|S|}} .                                 \tag{6}
 \end{aligned}
\]
For the marked equation an edge on the cycle of length l forces that edge and leaves a path of \(l-2\) vertices, producing \((z+z^l)/(1+z)^{l+1}\).

For **any** formal power series \(R(t)\) and positive dyadic k,
\[
                      [t^k]R(t)=[z^k]R(t(z)).
\]
For \(0<i<k\), the contribution of \(t^i\) on the right is
\([z^{k-i}]\,(1+z)^{-2i}=\binom{2(k-i)}{k-i}=0\) in the binary field. This uses \((1+z)^{2k}=1+z^{2k}\). Now \(2k\mid |S|\) makes the common denominator of (6) invisible through degree k. This yields (5).

**A normalized test requiring no weight window.** For the same disjoint cycle hypothesis and \(e\in S\), divide (6) to obtain
\[
               \frac{M_e(t(z))}{M(t(z))}
                       =\frac{z}{1+z}+\frac{z^l}{1+z^l},
\]
where l is the length of the component of e. Thus on all even supports of a subcubic graph
\[
     [e\in S]+[t^k]\frac{M_e(t)}{M(t)}
                  =[e\in S\text{ on a cycle of length dividing }k].          \tag{7}
\]
Here k can be any power of two and \(M(0)=1\). Taking the sum of (7) at k and its double selects exactly a cycle of length \(2k\) through e, even if the full support consists of many other cycles as well. The left side uses matching counts up to the specified degrees. This accounts for all sub-support terms without treating a disconnected support as a simple cycle.

### What the normalized coefficient counts at a branch

For **any** even support \(S\), including with higher-degree sites, let \(A\) be its ordinary binary adjacency matrix. For \(e=uv\in S,\ k\ge2\), the coefficient on the left of (7) before adding the edge bit satisfies
\[
              [t^k]\frac{M_e(t)}{M(t)}=(A^{k-1})_{uv}.
\]
Indeed \(H=I+zA\) has determinant \(M(z^2)\). In its determinant, reversing the first permutation cycle longer than two cancels the corresponding term. Forcing \(e\) gives \(z^2\) times the principal minor deleting \(u,v\). Dividing by \(\det H\) gives \(z^2\) times the principal two-site determinant of \(H^{-1}\), by block elimination at the complementary invertible block. Every diagonal entry of \(H^{-1}\) is one. An odd positive power of A has zero diagonal since A is alternating, and the \(i,i\) entry of \(A^{2j}\) for \(j>0\) is the sum of the entries in column i of \(A^j\) by binary squaring, hence zero by even degrees. Thus the ratio equals
\[
                  z^2(1+((I+zA)^{-1}_{uv})^2),
\]
which gives the formula by the geometric series.

The walk interpretation does not extend (7) past the disjoint-cycle hypothesis. In the [four-path control](trace_cycles.md#where-branching-first-matters) of lengths \(1,2,4,5\), take all edges as \(S\). At \(k=8\) the left side of (7) reports one on all edges of the paths of lengths two and four, and zero elsewhere. The actual simple lengths are \(3,5,6,7,9\), so all six reports are false positives. The exact upper selector (1) remains valid for all degrees.

## What the lower size pays at the original rank threshold

Let \(G\) be subcubic, let \(p=2k\) with k dyadic, and let \(a+V\) lie in the even-cardinality subspace of the cycle space. Suppose \(d=\dim V\ge 3k-2\). For a k-set of edges I put \(\Gamma(I)=F_V(I)\) at equality and zero in larger dimension.

At every prescribed edge e there is a **determinant identity** across the two sizes
\[
 \sum_{\substack{M\text{ matching}\\ |M|=k,\ e\in M}}\Gamma(M)
 =
 \sum_{\substack{U\text{ even}\\ |U|=k,\ e\in U}}\Gamma(U)
 +
 \sum_{\substack{U\text{ even}\\ |U|=k-1,\ e\notin U}}\Gamma(U\cup\{e\}).
                                                                    \tag{8}
\]
Here an even U means an edge set even at every vertex of the full G, and does not require \(U\in a+V\).

Indeed sum (5) for the marked edge over members \(S\in a+V\) with \(p\mid |S|\). The divisibility test on this space is the sum of the even elementary symmetric polynomials through degree \(p-2\). For any fixed support requirement \(I\subseteq S\), the sum vanishes for \(|I|<k\). For \(|I|=k\) it equals \(\Gamma(I)\) by the same affine kernel calculation as for (4). Thus on the right of (5) only the whole k-subsets containing e and the \((k-1)\)-subsets missing e can contribute. This proves (8). No cap on the maximum weight is needed here.

Suppose in addition that all weights in \(a+V\) are below \(3p\). The left side of (8) is also
\[
 \begin{split}
  &\#\{S\in a+V:S\text{ is a }p\text{-cycle through }e\}\\
  &\quad+\sum_{\substack{S\in a+V\\ |S|=2p}}
         \left(u_{e,k}(S)+[e\in S]\sum_{j=0}^{k-1}u_j(S)\right)
                  \pmod2.                                          \tag{9}
 \end{split}
\]
Formula (1) gives the first term and (5) the second. Thus (8) can test a smaller simple size only with control of the upper-size sum. For instance if every \(2p\)-support has all components of length greater than k, the second term reduces to the parity of the number of \(2p\)-supports containing e. There is no general permission to drop the second term.

### A cubic countercontrol at exact dimension and full alternating rank

Start on sites \(0,\ldots,6\) with \(K_{3,3}\) with parts \(012\) and \(345\), and subdivide edge \(03\) by site 6. On sites \(7,\ldots,13\) take the triangular prism with triangles \(7,8,9\) and \(10,11,12\), joined at corresponding positions. Subdivide edge \(7,10\) by site 13. On sites \(14,\ldots,19\) take another such prism with triangles \(14,15,16\) and \(17,18,19\) and remove edge \(14,15\). Add edges \(6,14\) and \(13,15\).

This connected cubic graph has order 20, cycle rank 11, \(p=8,\ k=4\). Take V to be its full even-cardinality space. Its dimension and alternating rank are both \(10=3k-2\). The cap is immediate from the order. The two added edges are bridges, so no simple cycle has size eight or sixteen. There are 39 supports of size eight and 294 of size sixteen. The left side of (8) is **one** at each edge of the triangles \(7,8,9\) and \(10,11,12\), and zero elsewhere. Thus the entire nonzero vector comes from the upper-size sum of (9). The example has smaller powers and bridges. It refutes only the inference from a nonzero lower matching test to a simple cycle at one of the two tested sizes.

## A second rank test without the degree threshold

There is also a matching-by-matching test on **any** affine family \(a+V\) of even edge sets of a subcubic graph. For \(M\) of size p, let \(U\) be its endpoints. Impose the following binary linear equations on \(S\in a+V\).

* Every edge of M occurs.
* Every edge outside \(G[U]\) is absent.

A solution has \(2p\) active vertices each of degree two, hence exactly \(2p\) edges. Conversely each support of size \(2p\) containing M meets these conditions. Therefore
\[
 \#\{2p\text{-cycles through }e\text{ in }a+V\}
   \equiv
 \sum_{M\ni e,\ |M|=p}
       [\text{the displayed system has a unique solution}]
                  \pmod 2 .                                      \tag{10}
\]
The solution test is an ordinary binary rank and consistency test, with no cap on W and no lower bound on d. It uses (1), counting matchings only on the target layer. A consistent positive-dimensional system contributes zero.

For the full cycle space, the matching test in (10) is simply that every component of \(G[U]-M\) is a path on an even number of vertices. Indeed this graph has maximum degree two, and solutions correspond to perfect matchings of it. A cycle component gives either zero or two choices. An odd path gives zero, while every even path has just one forced matching.

For **arbitrary** graph degrees and the full cycle space there is a polynomial version of (10) retaining individual edge variables \(y_i\). Write \(A_M\) for the weighted symmetric adjacency matrix of \(G[U]-M\) with these weights. Then over the binary field
\[
 \left(\sum_{J\text{ simple cycle through }e,\ |J|=2p}
                 \prod_{i\in J} y_i\right)^2
 =
 \sum_{M\ni e,\ |M|=p}
       \left(\prod_{i\in M} y_i\right)^2\det A_M .                 \tag{11}
\]
Indeed only transpositions survive the determinant, since reversing a first longer permutation cycle preserves the monomial and cancels the term. Thus the determinant selects a complementary perfect matching, with squared variables. Their union has disjoint even cycles. Every cycle not containing e has two exchanges of its matching colors, so precisely the single cycles survive. This explains why (10) needs the extra rank test when the affine constraints are retained. Individual nonzero summands in (11) need not be connected.

### A sufficient test at the first three scales

Suppose a \(p\)-matching M sits in an edge cut and a complementary perfect matching in \(G[U]-M\) uses none of that cut. Then each component has an even number of M edges by cut parity, hence length divisible by four. If \(2p\in\{4,8,16\}\) and no smaller dyadic cycle occurs, the union is a single cycle of length \(2p\). In fact two components would require at least one to have length at most p, and all positive multiples of four up to eight are dyadic. At 32, the lengths twelve and twenty already defeat this numerical argument.

## A barrier even to arbitrary independent matching coefficients

One way to try to force a nonconstant answer is to use an arbitrary polynomial
\[
                   Q(x)=\sum_{M\text{ matching}} c_M\prod_{e\in M}x_e,
                   \qquad c_\varnothing=1,
\]
with coefficients in any field of characteristic two. In a connected cubic graph on n sites the cycle space has dimension \(n/2+1\), while every matching has order at most \(n/2\). Thus Q sums to zero on that space. If its value on every nonempty support with no dyadic component could be made zero, the contradiction at the zero word would force a physical dyadic. This permits different arbitrary weights for every matching, beyond univariate edge products.

Such coefficients need not exist, even if only vanishing on **individual nondyadic simple cycles** is requested. Use the triangular prism on two triangles \(A,B\) with corresponding sites joined by spokes. In the cycle space take the subspace having even intersection with the three edges of \(A\). It has dimension three since the cycle space has dimension four and \(A\) violates the constraint. The seven nonzero words are

* the triangle \(B\),
* the three pentagons using two edges of \(A\), one of \(B\), and two spokes,
* all three six-cycles.

These are distinct and satisfy the constraint, so the list is exhaustive. All seven are simple nondyadic cycles. The sum of the bits of any matching monomial on this subspace is zero. For matching size at most two this follows from dimension three. For a matching of size three, the three spokes occur together on no listed cycle. Every other perfect matching consists of one spoke and the edge on the other two sites of each triangle. It occurs on exactly two listed six-cycles, those using the indicated spoke and either one of the two other spokes. Thus Q cannot vanish on all seven words.

This obstruction concerns the universal matching-polynomial separator. The prism itself contains squares. Products, quotients and the extra divisibility filter in (2) need not lie in this restricted monomial space.

## Remaining issue

At k equal to p in the matching selector, (2) gives an exact test for \(2p\) without the lower-size interference. But degree \(2p-2\) on the even-cardinality space can still exceed the available dimension. At the smaller matching size \(p/2\), (8) and (9) show exactly which parity survives. Neither formula proves nonvanishing for a physical simple cycle in the full minimum-degree problem.

## Independent finite checks

Run [the checker](check_matching_transfer.py) with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_matching_transfer.py
~~~

The [receipt](check_matching_transfer.txt) includes direct matching recursions and literal enumeration of sub-supports on the 20-vertex control, the triangular prism and \(K_{3,3}\). The determinant sums in (8) are evaluated independently by imposing the coordinates one at a time. The unrestricted-degree test for (1) scans every even support of even size on each complete graph through order six, including 412 connected supports with branching. The four-path test compares normalized matching series to actual walk parities through power 16. The prism test checks each monomial of the separator obstruction. The 277 affine completion tests compare (10) to actual cycles on slices of four small graphs. These include 28 degree equalities for (4), with 23 nonzero marked vectors. These are checks on the stated controls, independent of the written proofs.
