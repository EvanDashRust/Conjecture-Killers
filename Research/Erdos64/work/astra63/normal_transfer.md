# An exact transfer over all lengths for normal partitions

This is an all-scale version of [the short completion](short_completion.md), with a consequence at every prescribed vertex in a cubic minimum. It uses the [full-edge identity](full_partition.md) but does not assume that an individual edge can be deleted in a minimum-order argument.

## Normal partitions and groups of roots

Let W be any finite simple graph of maximum degree three. Its **roots** are all its degree-two sites. Ignore isolates. A normal partition splits its entire edge set into simple paths of lengths
\[
               1,2,3,6,7,14,15,30,31,\ldots                     \tag{1}
\]
with every odd-degree site an endpoint once and every root internal. No endpoint other than these odd sites occurs. Count the parity \(N(W)\) of such partitions. This symbol is used only in this note for a count. Write \(C(W)\) for the parity of packings of simple dyadic cycles in W. Empty choices are counted when permitted.

**Theorem.** \(N(W)\) is the parity of the vertex-disjoint families of dyadic cycles and simple paths pairing **any subset** of the roots, with lengths in
\[
                        2,3,4,7,8,15,16,31,32,\ldots .            \tag{2}
\]
A path or cycle can pass through an unused root internally. There is no requirement to cover W in this latter count.

A matching set of prescribed singleton paths in a cubic graph G can now be tested by removing all its edges, computing (2) on the resulting W and restoring the prescribed edges as singleton paths. Each affected vertex is a root with exactly one reserved endpoint. No other vertex changes role.

### Consequence for a prescribed singleton in a cubic graph

Take \(W=G-e\), \(e=ab\), where G is cubic and has no dyadic cycles. The roots are a,b. By (2) the singleton count at e has parity
\[
       1+\#\{\text{simple cycles through e of length }2^j+1,\ j\ge1\}.
                                                                    \tag{3}
\]
Indeed \(C(W)=1\) and root paths of lengths \(2^j-1\ge3\) are unavailable, since they would close a dyadic at e. The remaining root paths have power lengths, including two. There is no need for these cycles to use the same exponent.

At **every** vertex v, the number of normal partitions in which v belongs to a singleton path is odd. Sum (3) over its three incident edges. Each near-power cycle through v is counted twice and the three constant terms give one. The singleton events at v are mutually exclusive. In particular the graph of edges of odd singleton count has odd degree at every site and meets every odd-order cut. This is a statement about counts of individual edges. It does not prescribe an entire matching in one partition.

## Proof by adjoining leaves

Write \(R\) for the root set. Attach one pendant leaf at each root, so that every nonisolated site is odd. At each added leaf independently append a chain of \(j\ge0\) further edges, with variable z for that leaf and monomial \(z^j\). Call the original added edge the base edge. The [full two-color partition count](full_partition.md) in every such extended graph is \(C(W)\), since appending these trees does not change the cycle packings. Thus the multivariate generating series of those parities is
\[
                         C(W)\prod_{v\in R}\frac1{1+z_v}.          \tag{4}
\]
At an odd site endpoints are automatically distinct, since there is exactly one in total. Only sites in the newly appended chains can involve consecutive pieces ending together. At each such break the two pieces must have opposite colors. This is important for (4).

Use the binary formal series
\[
      R_z=z+z^3+z^7+\cdots,\qquad B_z=z^2+z^6+z^{14}+\cdots .
\]
They encode the two colors of (1), with \(B_z=R_z^2,\ R_z=z(1+B_z)\). Write \(D_z=1+R_zB_z\). Starting just after a red piece, the series counting any alternating list of further pieces, including the empty list, is \((1+B_z)/D_z\). After blue it is \((1+R_z)/D_z\). This follows by taking the first permitted piece or stopping.

Truncate the paths at the ends of their respective base edges by removing all appended-chain edges. Each base edge now lies on one **open piece**, which can have just one of the added leaves at its ends, or can join two such leaves. The length i of an open piece in this truncation is positive and need not itself be in (1). All pieces without a base edge already have allowed lengths. The internal sites of each open piece in the truncated graph are unchanged. In particular the color of a one-leaf piece is unrestricted at its opposite end by odd degree. Different pieces can meet as an endpoint of one and an internal site of another, allowed in both the truncation and the extension.

Multiply (4) by \(\prod_v D_{z_v}\). For each variable z express the result in the basis \(1,B_z\) over rational functions in z, with the other variables treated independently. This is valid term by term below. The sole relation needed is
\[
                    B_z^2=1+z^{-2}B_z .
\]
The series \(B_z\) is not rational over any constant extension field, since a rational series satisfies an eventual recurrence of bounded width whereas the gaps between its nonzero coefficients are unbounded and it does not terminate. Thus the basis decomposition is unique. Equivalently use iterated Laurent series over the other variables. Take the coefficient of the product of all \(B_{z_v}\) in that basis, then the coefficient of the product of all \(z_v^{-1}\) in the rational coefficient. The terms contributing to this latter step will be Laurent polynomials. At each factor on the right of (4) this procedure gives one, since
\[
               D_z/(1+z)=1+(1+z^{-1}) B_z.
\]

### One-leaf pieces

Let \(r_i,b_i\) be the coefficient bits of \(R_z,B_z\). Use shifted series \(R_i(z)=\sum_{j\ge0}r_{i+j}z^j\), \(B_i(z)=\sum_{j\ge0}b_{i+j}z^j\). After absorbing its factor \(D_z\), the contribution of a one-leaf piece of length i is
\[
  R_i(z)(1+B_z)+B_i(z)(1+R_z)=r_i(1+B_z)+B_i(z).
\]
Here \(R_i(z)=r_i+zB_i(z)\) for \(i\ge1\). The coefficient of \(B_z\) in the basis is \(r_i+z^{-i}\), so the extracted value is \([i=1]\). The corresponding base edge is a singleton, leaving its adjacent root internally occupied by the rest if that root has any other remaining edges.

### Two-leaf pieces

A piece of length l joining two base leaves has \(l\ge3\). Before truncation it can be extended arbitrarily at both ends with further alternating lists behind those extensions. Use variables x,y for the two leaves. After multiplying by \(D_xD_y\) its series is
\[
    (1+B_x)(1+B_y)\frac{xR_l(x)+yR_l(y)}{x+y}
   +(1+R_x)(1+R_y)\frac{xB_l(x)+yB_l(y)}{x+y}.                    \tag{5}
\]
The first divided difference, for instance, is \(\sum_{a,b\ge0}r_{l+a+b}x^a y^b\).

Put \(J_l=\{0\}\cup\{2,4,8,\ldots\}\cap[0,l+1]\). For clarity this includes zero and all powers between two and \(l+1\). The coefficient of \(B_xB_y\) in (5) is
\[
 r_l+\sum_{d\in J_l}
   \frac{(1+y)x^{d-l}+(1+x)y^{d-l}}{x+y}
      +xy\frac{x^{-l}+y^{-l}}{x+y}.                              \tag{6}
\]
To check, write \(B_l(x)=x^{-l}(B_x+P(x))\) with \(P(x)=\sum_{m<l}b_mx^m\).
The coefficient of \(B_x\) in \((1+B_x)B_l(x)\) is \(x^{-l}(1+P(x)+x^{-2})\). In \((1+R_x)B_l(x)\) it is \(x^{-l}\) plus x times that expression. Insert these and \(R_l(x)=r_l+xB_l(x)\) and the corresponding y identities. The powers entering \(x^2(1+P(x)+x^{-2})\) are exactly the sites of \(J_l\).

All divided differences in (6) are Laurent polynomials. Their \(x^{-1}y^{-1}\) contributions have parity
\[
                    [l-1\in J_l]+[l-2\in J_l]+[l=3].
\]
Indeed the symmetric part with numerator \(x^{-m}+y^{-m}\) contributes at \(m=1\), the part with \(yx^{-m}+xy^{-m}\) at \(m=2\), and the last term at \(l=3\). For \(l=3\) the two contributions cancel. Thus the extracted value is one exactly when the length \(l-2\) **in W itself** belongs to (2).

### Inversion

Let \(\mathcal Q\) range over all vertex-disjoint path families with ends among R and lengths (2). Truncated pieces joining two leaves give such paths in W. Distinct such paths cannot meet, since both their endpoints at the old roots and their internal sites use two edges of the enlarged graph. At every remaining leaf the adjacent base edge is forced to be a singleton by the one-leaf calculation. The remaining components therefore contribute exactly a normal partition on \(W-E(\mathcal Q)\). A root that was internal on a chosen path becomes isolated there. A root end or a cubic internal site becomes a leaf. Every other old root is required to be internal. The factorization over the distinct leaf variables justifies all extractions simultaneously. Hence
\[
                         C(W)=\sum_{\mathcal Q} N(W-E(\mathcal Q)).
\]
The same summation operation is its own inverse. After a deletion the only remaining roots are the original roots not on any selected path. A next path cannot meet the first ones, because every old path site has degree at most one after deletion and none is an available root. Thus a fixed combined family appears \(2^{|\mathcal Q|}\) times under two summations, leaving just the empty one. This gives the claimed formula for N, since the remaining dyadic cycles also cannot meet the selected paths.

## A limitation

The argument supplies parity, not positivity, of every prescribed test. Formula (3) forces a choice at any one site but need not make two such choices compatible. A nontrivial dyadic-free cubic graph meeting all these restrictions has not been constructed here. The [finite tests](check_normal_transfer.py) check the equalities even in graphs which do contain dyadics. Run `python -B check_normal_transfer.py` and compare the [receipt](check_normal_transfer.txt).
