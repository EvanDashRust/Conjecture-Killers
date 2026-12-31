# Two prescribed boundaries and an exact matching polynomial

31 December 2026 UTC. A finite method independent of any minimum order. It extends the [two-color quota](support_quota.md) to two arbitrary site boundaries, with a direct formula which explains its limits at cubic density. The desired power-of-two filter cannot be obtained merely by repeating the two-color split.

## 1. Finite formula

Take a finite simple graph G. Write \(\partial A\) for the set of sites of odd degree on an edge set A. Over \(\mathbb F_2\) put \(y=1+x,\ z=xy\), and for any two sets of vertices T,U put
\[
 Z_{T,U}(x)=
     \sum_{\substack{A\cap B=\varnothing\\
               \partial A=T,\ \partial B=U}}x^{|A|} y^{|B|}.
\]
The empty choices are included when appropriate. Let \(D=T\triangle U\). For a matching M write V(M) for its vertices. Then
\[
 Z_{T,U}(x)=
     \sum_M z^{|M|}
           x^{|(T-U)-V(M)|}y^{|(U-T)-V(M)|},                  \tag{1}
\]
with the following exact restrictions on the matching.

* \(G-M\) is a spanning forest, allowing isolates. Only the edges in M are removed.
* \(T\cap U\subseteq V(M)\).
* Each component of the forest has even intersection size with \(V(M)\triangle D\).

In particular if the cycle rank r exceeds the matching number then **all boundary pairs** give zero. This holds in every connected cubic graph or graph with just one bivalent and the rest full, since then \(r>|V(G)|/2\). There is also a direct zero assertion at equality in §2.

### Proof

Use commuting group symbols \(g_i,h_i\) at the vertices, each squaring to one, with no further relations. Set \(b_i=xg_i+yh_i,\ c_i=g_i+h_i\). Thus \(b_i^2=1,\ c_i^2=0,\ b_ic_i=1+g_i h_i\). The coefficient at \(g^T h^U\) of
\[
 \prod_{ij\in E(G)}(1+xg_i g_j+yh_i h_j)
       =\prod_{ij\in E(G)}(1+b_i b_j+z c_i c_j)
\]
is the left side of (1). On the right the z terms can only occur at a matching. The product of \(1+b_i b_j\) on the remaining edges vanishes if they include a cycle, by toggling those cycle edges in the expansion. On a forest the expansion contains once each product \(b^W\) for which W has even size on each component, by solving from the leaves. At a matched vertex with unequal prescribed bits, use \(c_i\) alone. If the bits agree use \(b_i c_i\). At an unmatched vertex two ones are impossible, and exactly one one requires the corresponding term of \(b_i\). These choices force \(W=V(M)\triangle D\) and the indicated powers of x and y.

## 2. The exact threshold for the degree argument

For every pair of boundaries one has
\[
    (xy)^r\mid Z_{T,U}(x),\qquad
              \deg_x Z_{T,U}(x)\le |V(G)|-c(G),              \tag{2}
\]
where \(c(G)\) is the number of connected components. In particular for a connected graph of order n, \(2r\ge n\) suffices for uniform vanishing. Thus a connected graph of minimum degree two and at most two bivalents has uniform vanishing. The threshold does not preclude the seven-site, three-bivalent comparisons.

Divisibility follows from (1) since a decycling edge set has size at least r. For the degree bound group by the union S of the disjoint choices. For given S the possible B form either the empty collection or an affine translate of the binary cycle space of S, since \(\partial S=T\triangle U\) is required. The contribution is
\[
                    x^{|S|}\sum_B(1+1/x)^{|B|}.
\]
For each fixed list of j edges required in B, its number of occurrences in the sum is even when \(j<r(S)\): the linear constraints, if consistent, leave a positive-dimensional affine space. Thus the degree is at most \(|S|-r(S)=n-c(S)\le n-c(G)\). This proves (2) including at disconnected S, with isolated sites counted. Bounds on the degree refer to nonzero polynomials only.

## 3. Allowing a change of color at named sites

Given any site set L, sum (1) over \(T=U\subseteq L\). The right side becomes
\[
   \sum_{\substack{M:\ G-M\ {\rm forest},\ V(M)\cap L=\emptyset\\
          |V(M)\cap C|\text{ even for every component }C\text{ of }G-M}}
                                          z^{|M|}.             \tag{3}
\]
Indeed the sum over T cancels if even one matched vertex belongs to L. In particular it vanishes whenever \(r>(n-|L|)/2\). This can also be tested after **arbitrary edge erasures**, with r recalculated.

In a subcubic graph the same polynomial is
\[
       \sum_{\mathcal C}\prod_{C\in\mathcal C}
                  \ \prod_{j\in\operatorname{gaps}(C,L)}
                              (x^j+y^j),                       \tag{4}
\]
where the collections consist of vertex-disjoint simple cycles. Gaps are lengths between consecutive visits to L in cyclic order, taking the full length once when there are no visits. This follows at once since an even edge set in this graph is a disjoint union of cycles. Colors are constant through each site outside L and chosen freely on the separate gaps.

For arbitrary degree use the [binary-code partition identity](support_trace_product.md#a-binary-code-identity) in each fixed even union S, on the code of edge sets inside S having even degrees off L. Its minimal nonempty supports are simple cycles with at most one L site and simple paths with different ends in L missing L internally. Indeed a cycle with more such sites contains a smaller permitted path, and an acyclic nonempty member has leaf ends in L. Both kinds of minimal supports are themselves valid. Each color class has an odd number of partitions into the minimal supports it contains, by that identity. Thus replace the objects of (4) by edge-disjoint families of these cycles and paths, **requiring their whole union to be even**, and take one \(x^j+y^j\) per member at its actual length j. The individual paths need not be disjoint at interior vertices in this version.

In particular for a connected subcubic graph with at most b sites of degree two and all others cubic, after deleting any d edges with \(2d\le |L|+1-b\), there is a genuine simple cycle every one of whose gaps at L has length **not divisible by three**. Indeed the surviving rank is at least \((n+2-b)/2-d\), so (3) vanishes. At a primitive cube root of unity, \(x^j+y^j\) is one exactly for such j. The empty family has weight one, so some nonempty family survives. When there are vertices of higher degree the same rank condition forces a nonempty family in the extended statement. It does not automatically yield a single cycle with the prescribed gaps at repeated vertices.

There is an alternative subcubic verification. On an uncut cycle, \(x^j+y^j\) is the matching polynomial over the binary field with weight z per chosen edge. On an open gap of length j it is the matching polynomial of the path on its \(j-1\) internal vertices, by the recurrence \(p_{j+2}=p_{j+1}+z p_j,\ p_1=p_2=1\). Thus (4) weights each even union by the matching polynomial on its edges avoiding L. Interchange the two sums. Requiring a matching M inside an even set gives odd parity exactly if the remaining graph is a forest and every one of its components sees an even number of matched sites. This recovers (3).

## 4. Barrier to iterating the split

A single cycle of length j has \(x^j+(1+x)^j=1\) as a polynomial exactly for j a power of two. One might try to iterate the two-color operation using several independent variables. With independent complementary splits the resulting cycle weight would be
\[
               \prod_{i=1}^k \big(x_i^j+(1+x_i)^j\big).
\]
If the vanishing on collections held for every k, each nondyadic length j up to the order could be killed by one split (take \(x_i/(1+x_i)\) of odd order dividing j and greater than one). A surviving nonempty collection would then settle the subcubic problem.

Even the **first** split need not preserve the original vanishing order under uniform dilation. For the concrete cubic graph in [the controls](check_two_boundaries.py), of order 12 and rank 7, the polynomial
\[
               \sum_{\mathcal C} (1+u)^{\sum_{C\in\mathcal C}|C|}
                     \prod_{C\in\mathcal C}
                            (x^{|C|}+(1+x)^{|C|})
\]
has order only four at \(u=0\). The two-variable split on this first graph happens to vanish. On the second cubic graph of order 12 in the checker, the dilation order is five and the two-variable split is nonzero (the coefficient at degrees 3 and 4 is one). Thus a fresh application of the endpoint multiplicity proof after arbitrarily modifying the weights is not licensed. Both graphs contain dyadic cycles. The question whether an added **dyadic-free** hypothesis supplies a missing multiplicity or an appropriate weaker substitution remains separate.

[The checker](check_two_boundaries.py) and [output](check_two_boundaries.txt) compare all boundary pairs on small graphs, the arbitrary-degree gap formula and the countertest. These are finite parity checks. The new identities alone give neither an unrestricted proof nor a verified counterexample.
