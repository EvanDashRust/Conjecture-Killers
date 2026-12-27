# Exact power tests for independently usable sets of lengths

This is a finite way to turn compatible choices of path lengths into an exact power. It does not need consecutive lengths, an asymptotic estimate or a graph order comparison. It includes the good affine families in [Vivian's Pass 242](https://github.com/EvanDashRust/Conjecture-Killers/blob/8af86da99a555fcf7c8e314f82a40afcfcf504ea/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-242.md), while allowing the available choices on different parts to have different binary gaps.

## The test

For a finite set A of nonnegative integers, let
\[
 \mathcal H(A)=\left\{\operatorname{ord}_{z=1} F:
    0\ne F\in\mathbb F_2[z],\quad \operatorname{supp}F\subseteq A\right\}.
\]
Here the support lists the exponents with coefficient one. For computation use \(\mathcal H(\varnothing)=\varnothing,\ \mathcal H(\{0\})=\{0\}\). Put \(A_i=\{\lfloor a/2\rfloor:a\in A,\ a\equiv i\bmod2\}\). Then
\[
 \mathcal H(A)=
 \{2j:j\in \mathcal H(A_0)\cup\mathcal H(A_1)\}
 \ \cup\
 \{2j+1:j\in\mathcal H(A_0)\cap\mathcal H(A_1)\}.              \tag{1}
\]
The sets carry actual information about the possible lengths modulo powers of two. In particular \(\mathcal H(A)\) need not be an interval.

Suppose **all** choices of one price in each nonempty \(A_1,\ldots,A_s\) combine with a fixed nonnegative cost c to give a single simple cycle of length
\[
                          c+\sum a_i .
\]
For example use one simple quotient circuit with disjoint modules, fixed entrance and exit sites in each, and actual paths inside. More generally use a family of simultaneous vertex-disjoint paths at each module whose boundary pairing is prescribed and whose external connections give a single circuit. Take any enclosing interval \([L,U]\) for the resulting total lengths, with \(L\ge3\).

For each power D in this interval calculate one integer
\[
     m_D=\max\{m:0\le m\le U-L,\quad (D-L)\ \text{is a bit submask of }m,
                         \quad (m\mathbin{\&} D)=0\}.          \tag{2}
\]
The maximum exists since \(D-L\) qualifies. If
\[
                   m_D\in\mathcal H(A_1)+\cdots+\mathcal H(A_s)            \tag{3}
\]
for any D, a physical simple cycle of length **D or \(2D\)** exists among these choices. When \(2D>U\) this prescribes D itself. Each sum in (3) uses just one element of each indicated set.

In fact \(m_D\) are exactly the missing indices in the interval with the powers removed:
\[
       \mathcal H([L,U]\setminus\{4,8,16,\ldots\})
               =[0,U-L]\setminus\{m_D:D\in[L,U]\text{ a power}\}.        \tag{4}
\]
Intervals of prices denote integers throughout. This is an exact statement about which indices are impossible on the avoided set. Failure of (3) need not imply avoidance in a particular product.

## Proof

Multiplying a polynomial by a power of z preserves its order at one. This proves translation invariance of \(\mathcal H\), also for downward shifts keeping exponents nonnegative. Moreover
\[
                   \mathcal H(A)+\mathcal H(B)\subseteq\mathcal H(A+B)   \tag{5}
\]
by multiplying the two polynomials. Different choices with the same total may cancel, but the leading terms at one multiply and cannot disappear.

For (1), write \(F(z)=F_0(z^2)+zF_1(z^2)\). With just one part present, or different orders of the two parts, the resulting order is twice the smaller finite order. With equal finite orders j the two degree-\(2j\) terms in the expansion at one cancel, and degree \(2j+1\) occurs from the second part. This proves both directions. It also gives \(|\mathcal H(A)|=|A|\) by induction.

To see (2)–(4), write a polynomial supported in the interval in the basis
\[
                  z^L(1+z)^m,\qquad 0\le m\le U-L .
\]
The first nonzero coordinate gives its order at one. On each basis vector evaluate the sum of the two coefficients at D and \(2D\), counting a coefficient above U as zero. The result is
\[
             \binom m{D-L}+\binom m{2D-L}\pmod 2 .
\]
A binary binomial coefficient is one just for a lower index whose bits occur in the upper index, by expanding in powers with one-bit exponents. Since \(0\le D-L<D\), the low-index mask for \(2D-L\) adds exactly the D bit to that for \(D-L\). Thus the result is one precisely on the indices in (2). Their last occurrence is \(m_D\). Any polynomial of order \(m_D\) in the interval has **different** coefficients at D and \(2D\). This proves (3) by (5), using a polynomial for each individual choice of index.

For powers \(D<D'\) in the interval, \(D'-L\) contains the D bit since \(L\le D\). So these index sets are pairwise disjoint. Every \(m_D\) has been ruled out for a polynomial supported away from the powers. The cardinality equality already proved now gives (4).

A further useful property is that \(\mathcal H(A)\) contains every bit submask of each of its elements. To remove a submask j from h, take F of order h, select its monomials with exponents containing j and keep their original exponents. This operation equals multiplying by \(z^j\) after taking the coefficient of \(t^j\) in \(F(z+t)\). On a power \((1+z)^m\) the coefficient is \(\binom mj(1+z)^{m-j}\). Thus the selected polynomial has order \(h-j\). This gives the property even if A is very sparse.

## Consequences for physical routes

**Powers as moduli.** If \(p\ge4\) is a power of two and \(p-1\) is attainable in (3)'s sum, the true lengths cover every residue modulo p. Indeed the product polynomial of that order at one is congruent to \((1+z)^{p-1}=1+z+\cdots+z^{p-1}\) modulo \((1+z)^p=1+z^p\). Thus every residue occurs an odd number of times among the selected combinations. Positive total lengths below \(3p\) give an exact dyadic. For a fixed even parity divide all lengths by two first, removing the fixed parity bits of each summand and adding their total with the fixed cost before halving it. Equivalently it suffices to have index \(p-2\) from sets with fixed parity and an even total.

**Binary capacity.** Suppose we know a single available index \(h_i\) at each site. To obtain \(p-1\) using only submasks of these indices it is necessary and sufficient that
\[
       \sum_i (h_i\bmod 2^j)\ge 2^j-1
              \qquad (1\le j\le\log_2 p).                        \tag{6}
\]
More generally for target m replace the right side by \(m\bmod 2^j\) and test through one power strictly above m. Each one-bit is a coin of that size. The coins below a threshold must supply the indicated low bits in total, which proves necessity. For sufficiency work upward from units. Pay a demanded bit using one coin, then combine the remaining coins of that size in pairs into coins of the next size, discarding a possible last one. Before paying the bit of size \(2^i\), the number of available coins of that size is
\[
         \left\lfloor\frac{\sum_a(h_a\bmod 2^{i+1})-
                                 (m\bmod 2^i)}{2^i}\right\rfloor .
\]
Indeed this holds initially and passes to the next step by integer division and adding the original next-size coins. The tests therefore suffice. With two possible prices \(a,a+d\), the nonzero index is \(2^{\nu_2(d)}\). In this special case the coin test decides membership in the sum of the index sets exactly. Large binary changes can thus take the place of many individual unit changes.

**Affine absorption.** Suppose all weights in one affine family of binary words are attainable prices, up to a constant translation. This includes an actual turn through a physical part with two fixed boundary incidences when every possible internal total in the family can be replaced by one path of that length. The directions need not be nondegenerate. For any nondegenerate j-dimensional subspace of the direction space under intersection parity the menu has index j.

Indeed sum \(z^{|x|}\) over a translate of that subspace in the family, with multiplicities reduced modulo two. In its expansion at one the coefficient at i sums the elementary symmetric function of degree i in the edge bits. It vanishes for \(i<j\) by the missing-coordinate argument. At j it equals the binary Gram determinant by the maximal-minor argument of [the support proof](dyadic_support.md#prescribing-intersections-and-generating-every-even-length-word). The determinant is one. This works also for odd j if the space permits it. If a larger d-dimensional affine family has a weight of odd multiplicity, its polynomial is nonzero and likewise supplies some index at least d even if the Gram form is singular.

An alternating direction form of rank r therefore gives at least \(0,2,\ldots,r\) by splitting off nondegenerate pairs. A nonalternating form of rank r gives all of \(0,1,\ldots,r\). For the latter, quotient by the radical or choose a complement to it. Split off a vector of norm one until only alternating pairs remain. One isolated norm-one vector together with a hyperbolic pair has an orthonormal basis. If the vector is x and the pair is a,b, use \(x+a,x+b,x+a+b\). Repeat. Taking prefixes proves the assertion. In particular fixed-parity directions of total alternating rank at least \(p-2\) and an even total cost cover zero modulo p. The cap below \(3p\) now gives the single physical dyadic in the setting of Pass 242.

One can combine two unrelated good cosets too. If the even and odd price classes supply every *even* index up to \(r_0,r_1\) respectively, with both bounds even, their union supplies every index through \(2\lfloor\min(r_0,r_1)/2\rfloor+1\) by (1). No compatibility between the two cosets is needed beyond realizing either through the same external contacts.

## Two physical examples

In each example take a cyclic list of disjoint simple polygons. Enter and leave each polygon at two different vertices connected on it by arcs of lengths \(a_i,a_i+d_i\). Join the successive polygons by private paths, one per junction. A simple cycle leaving a polygon must go through the ring, so the full list of lengths consists of the local polygon orders and the independently obtained sums. These are controls with bivalent vertices, not minimum-degree-three examples.

* Take four polygons with \(a=(2,1,1,1)\), \(d=(2,3,8,8)\), and joining paths all of length two. The ring prices range from 13 to 34. The forbidden indices are 15 for 16 and 19 for 32. The product supplies \(2+1+8+8=19\). This forces 32, realized by changing the last three arcs. There are only twelve distinct ring prices, so coverage of every residue modulo sixteen cannot prove this hit.
* For every \(p=2^k,\ k\ge4\), take k polygons indexed from zero. Use \(d_i=3\cdot2^i\) for \(0\le i<k-1\) and \(d_{k-1}=p/2\). Set \(a_1=2\) and all other short prices to one. Take unit joins. None of the local cycles has power length. The indices are \(1,2,\ldots,2^{k-1}\) in successive powers of two, of sum \(p-1\). All total prices are positive and at most \(2p+2k-2<3p\). A simple dyadic is forced. Yet the ring prices belong to just two residue classes modulo three, since after subtracting the fixed minimum they are \(3j\) and \(p/2+3j\) for \(0\le j<p/2\). In particular there is no interval of three consecutive prices. The sufficient [cardinality test](uneven_sumsets.md#an-uneven-sumset-test) at modulus p fails on the original separate menus, giving only \(k<p-1\).

An index test can also miss real powers. Take the prices 3 and 8. The only nonzero index of the two-element set is one. With \([L,U]=[3,8]\) the two forbidden indices are three and five. No conclusion follows from those indices for the whole set. When prices are directly enumerable, one can of course inspect the prices themselves or restrict to smaller menus. The point of (3) is to transfer structural information before a joint price list has been constructed.

## Reproduction and scope

Run [check_binary_prices.py](check_binary_prices.py) with Python 3.10 or later and assertions enabled. The [receipt](check_binary_prices.txt) compares recursive indices with binary row elimination, tests (4) directly against the intervals with all powers removed, verifies the carry criterion by enumerating submasks, and checks actual simple cycles in the four-polygon graph.

The remaining obligation for this route is to produce **one compatible circuit** with enough attainable indices in any finite least graph. A power-sized even support occupying several independent quotient cycles is not such a circuit. The [multi-scale obstruction](scale_support_barrier.md) is one reason for keeping this distinction.
