# A binary flow polynomial for exact cycle lengths

This is an independent finite approach, with two countercontrols to shortcuts. It does not use the growing order hypothesis, a least graph or an analytic estimate. A proof still needs to force a nonconstant coefficient.

## Two identical reciprocal moment lists

Let \(K=\mathbb F_q\), \(q=2^s\), \(s\ge2\), and
\[
 T(z)=z+z^2+\cdots+z^{q/2}
\]
where exponents run through powers of two. Use \(H_1=\{x:T(x)=1\}\) and \(H_0=\{x\ne0:T(x)=0\}\). For \(0<j<q-1\) one has
\[
       \sum_{x\in H_1}x^{-j}=\sum_{x\in H_0}x^{-j}
                 = [\,j\text{ is a power of two}\,].               \tag{1}
\]
This particular arithmetic identity includes one and two.

Indeed \(T^2+T=z^q+z\), so on K the polynomial T is binary-valued. Both fibers have \(q/2\) elements by the degree bound and \(T'=1\). Thus \(1+T(z)=\prod_{x\in H_1}(1+z/x)\). Its logarithmic derivative times z is the generating series of the first moments, since signs agree in characteristic two. It equals
\[
       \frac z{1+T(z)}=\frac{T(z)}{1+z^{q-1}}.
\]
The sum over all nonzero field elements vanishes at the stated indices, proving the other equality. This global identity avoids interpreting a closed walk of power length as a simple cycle.

## An exact finite formulation

Let G be a finite simple graph with \(q-1>|E|\). A flow is an assignment \(x_e\in K\) summing to zero at each vertex. Signs are immaterial. Define
\[
  f(z)=T(z)/z=\sum_{i=0}^{s-1} z^{2^i-1},\qquad f(0)=1,\qquad
  Z_G(\mathbf t)=\sum_{x\ {\rm flow}}\prod_e f(x_e)
                                   \prod_{e:x_e\ne0}t_e .
\]
The quotient here is a polynomial. All variables \(t_e\) are independent. In a nonzero summand each used edge has trace one. Hence the support is even at every vertex.

**Subcubic graphs.** If G has maximum degree at most three, then
\[
          Z_G(\mathbf t)=
             \sum_{\mathcal C}\prod_{e\in\bigcup\mathcal C}t_e ,   \tag{2}
\]
where the sum is over collections of vertex-disjoint simple dyadic cycles, including the empty collection. Indeed every even support splits uniquely into vertex-disjoint cycles. On each such cycle the flow is one common value in \(H_1\), contributing the single moment (1). The choices on separate cycles are independent. Simplicity excludes cycles of lengths one and two. Thus **\(Z_G=1\) as a polynomial** is equivalent to dyadic avoidance. In arbitrary degree the same identity holds on restricting the sum to supports of degree at most two. Equivalently, keep only monomials with at most two incidence variables used at each vertex. This gives the literal unrestricted target, in a binary polynomial with no orientation signs.

If all vertices but one have degree at most three, the unrestricted flow sum already suffices for the constant-polynomial test. A connected even support with just one higher-degree site consists of simple cycles sharing at most that site. The degree-two equations fix the flow around each cycle, which contributes twice at the common vertex so that its equation is automatic. The same factorization works whenever every nontrivial block of the support is a simple cycle.

## A degree test and its exact limitation

Write \(r=|E|-|V|+c\) with c the number of components. A spanning forest expresses every edge flow as a linear form in the r free chord coordinates, by solving the tree equations from the leaves. At all \(t_e=1\), summing monomials over these coordinates in K shows
\[
              |E|(q/2-1)<r(q-1)\quad\Longrightarrow\quad
                           Z_G(\mathbf 1)=0 .                     \tag{3}
\]
Indeed every surviving exponent must be a *positive* multiple of \(q-1\). Zero exponent also sums to zero since the field has even order. This gives a sufficient nonconstant-polynomial test when the supports have the factorization above. Even without it, (3) forces a nonempty even support with nonzero coefficient. But for a large cubic graph \(r=|E|/3+1\) in the connected case, so this degree comparison alone is inadequate. At higher degrees the even supports require additional analysis.

The tempting stronger parity assertion \(Z_G(\mathbf1)=0\) for every cubic G is false. Take vertices 0 through 9 and edges
~~~
01 04 07 12 16 25 28 34 36 37 49 58 59 69 78
~~~
There are two squares, ten eight-cycles and no disjoint nonempty pair of dyadic cycles. Thus the value is one although the full polynomial has twelve nonconstant terms.

## A recurrence for an individual coefficient in arbitrary degree

Let E now denote a support under test. Give its edges positive integer weights \(a_e\), with \(A=\sum a_e<q-1\), and choose trace bits \(\beta_e\). Sum \(\prod x_e^{-a_e}\) over **nowhere-zero** flows with these traces, calling the result M. Zero edges of the original graph were already omitted. The original coefficient uses all weights and traces one. The empty support has value one.

Choose any simple cycle D in the support. For each nonempty \(B\subseteq D\), choose a power of two p with \(p\le a(B)\), where \(a(B)=\sum_{e\in B}a_e\). If the bits on B are all zero, **also allow p equal to zero**. On the edges in \(D-B\) distribute nonnegative increments \(h_e\) of total \(a(B)-p\), including the empty distribution of total zero. Delete B, toggle the traces on \(D-B\) by the common bit on B, and increase the remaining weights by the indicated increments. A term with nonconstant trace on B is skipped. Then
\[
                   M=\sum_{B,p,h}
                   \left(\prod_{e\in D-B}\binom{a_e+h_e-1}{h_e}\right)
                   M_{B,p,h}                                     \tag{4}
\]
over the binary field. If a support is nonempty and has no cycle the answer is zero.

For proof, group the flows with prescribed traces, initially permitting zeros, into orbits of translations by \(z\mathbf1_D\) for \(T(z)=0\). In each orbit fix the edges outside D; an orbit also fixes all pairwise differences within D. Ignore an orbit having a fixed zero outside D. On D use the partial fractions of
\[
                          \prod_{e\in D}(z+x_e)^{-a_e}.
\]
At a pole t let B be the edges whose coordinates equal t. The coefficient of \((z+t)^{-p}\), including the constant term when needed, is the sum over exactly the displayed increments, since expansion at \(z=t\) supplies \(\binom{a_e+h_e-1}{h_e}(x_e+t)^{-a_e-h_e}\) on the other edges. There is no polynomial part.

First sum each principal part over the whole translation group, omitting just its own pole. Formula (1) retains precisely the positive power indices. For a trace-zero pole the other principal parts at that argument have thereby been overcounted. Their sum is exactly the regular constant coefficient of the rational function at that pole. Subtract it, the same as adding in characteristic two. This is the \(p=0\) term, which cannot simply be dropped on recursive calls.

The resulting terms depend on the values shifted by t along D, vanishing precisely on B. They still satisfy every vertex equation, and have the traces specified in (4). For fixed B, the pairs consisting of an orbit and that chosen pole group are in bijection with the shifted flows on the remaining support. In reverse insert zero on B and translate along D by any field element of the common prescribed trace on B. This recovers a unique orbit irrespective of that choice, and identifies the original pole group. This proves (4) even on mixed traces.

Each deletion reduces the cycle-space dimension by at least one. Each surviving term reduces the total weight by one power of two or leaves it unchanged. Consequently a nonzero coefficient requires that A be a sum of at most r powers of two, in particular that its binary digit sum be at most r. Also all coefficients in this range are binary and independent of the field order above the cutoff. These statements follow by induction on the support size. A nonzero recurrence term is not a physical simple-cycle certificate when the support branches.

## Where branching first matters

On four internally disjoint paths between the same terminals, of lengths \(a,b,c,d\) with sum \(<q-1\), set
\[
  S_{a,b}(z)=\sum_{\substack{x\in H_1\\x+z\in H_1}} x^{-a}(x+z)^{-b}
\]
for z of trace zero. Its value at zero is the power indicator of \(a+b\). Otherwise the contributing powers of \(z^{-1}\) are \(a+b-p\) with p a power of two and the following binary coefficient:
\[
      [p\le a]\binom{a+b-p-1}{b-1}
        +[p\le b]\binom{a+b-p-1}{a-1}.
\]
This is the two-pole partial fraction calculation in (4). The weight of the whole four-path support equals the sum of \(S_{a,b}(z)S_{c,d}(z)\) over all z of trace zero, by the common sum of the first two and last two colors. Thus if two lengths coincide the weight is zero unless both pair sums are powers for the pairing taking those two together. Other assignments need not vanish. In particular lengths \(1,2,4,5\) give physical cycle lengths \(3,5,6,6,7,9\), yet the full-support coefficient is one: the two lists of exponents for the indicated pairing are \(\{1\}\) and \(\{5,7\}\), so only \(1+7\) contributes. This is why an unrestricted passage from a flow to a dyadic cycle cannot ignore the trivalence or support filter.

Run [the finite controls](check_trace_cycles.py) with assertions enabled. They verify both trace fibers by direct arithmetic through field order 128, compare the recurrence to literal summation on 88 weighted trace patterns (14 discrepancies if the regular correction is omitted), compare all 64 labelled graphs on four vertices with true simple-cycle enumeration, and check the two countercontrols, including 184 four-path comparisons. [Receipt](check_trace_cycles.txt). These are graph-polynomial tests. No Lean certification is claimed.
