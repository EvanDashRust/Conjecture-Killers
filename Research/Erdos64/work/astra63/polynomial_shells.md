# Degree shells at a power spacing and a doubly logarithmic block threshold

31 December 2026 UTC. Consequence of [the polynomial role bound](polynomial_role_reach.md). In the two-connected outcome the coefficient of the growing term can be fixed independently of L. All order-dependent incidence counts below are internal.

## 1. Connected test

Under the hypotheses of [the degree-tail estimate](marked_dose_tail.md#1-statement), there is an integer \(K\ge 2\) such that (2) there holds with \(M'=M^K\). Indeed the only requirement on \(M'\) in the [shell proof](marked_dose_tail.md#5-the-degree-shells) was
\[
             M\cdot (\text{exceptional cost per label at }S=M^{10000})
                             =o(M').
\]
Use the polynomial role bound. Every other choice in the weighted proof is unchanged. Thus the degree sum in the trimmed graph satisfies, for fixed positive constants C and \(\delta\),
\[
                 q(D)\le C\big(d+n/(\log D)^\delta\big)
                          \qquad(D\ge 4).                       \tag{1}
\]
Starting at a fixed large M, the logarithm multiplies by K at each step. The homogeneous factor \(1-c\) gives \(\delta=-\log(1-c)/\log K\), with c decreased if necessary to lie below one half. Monotonicity absorbs the spacing between successive thresholds.

In particular no initial cutoff is used in this hereditary degree-sum assertion. It concerns the graph after removing edges while preserving the set of sites below degree three.

## 2. A 2-connected outcome

Use [the block formulation](block_order_payment.md#1-the-outcome), replacing \(W(a)\) throughout its **statement** by
\[
                          W(a)=L+\kappa\ell_2(a)
                      =L+\kappa(1+\log(1+\log a))
\]
for some absolute \(\kappa>0\). In particular the alternative at early orders still uses \(b\le\varepsilon a^{1-1/10000}\). This replacement is valid with S polynomial in \(L/\varepsilon\). The new hereditary estimate in the trimmed graph under absence of the first two outcomes alone is
\[
                q(D)\le C_L\big(W(D)d+n/\ell_2(D)^4\big).       \tag{2}
\]

We verify the uniform constants. For \(0<\kappa\le1\), the proof of [the finite block test](block_order_payment.md#2-finite-projection-at-one-or-several-labels) works verbatim since \(W(a)\le L+O(\sqrt a)\) with an absolute multiplier. Its polynomial exponent in the role estimate can be taken independent of L and \(\kappa\). Indeed L enters only the fixed multiplier in taking p copies. The same is true for the cost of the one-label calculation, which uses the actual W. Its multiplier in [the finite charge](block_order_payment.md#3-modified-finite-charge) is absolute, since each invocation with multiple labels keeps the fixed \(\rho=49/100\) rule and each one-label invocation adds at most \((1+\rho)W(s+1)\). In particular the clean chain length bound is independent of these parameters.

Take \(B=B_0 W(M^{10000}+1)\) in the [weighted expansion proof](marked_dose_tail.md#3-a-marked-graph-with-the-local-tests), with \(B_0\) an absolute constant large enough for the depth-first count. We have \(B\le C_*W(M)\) for an absolute \(C_*\), and at sufficiently large M in terms of L, \(B=M^{o(1)}\). Hence the same shell calculation as in [the block case](block_order_payment.md#4-tail-estimate) yields
\[
        q(M^K)\le
         \max\{ n/M,\ (1-c_*/W(M))q(M),\ A_* W(M)d\},           \tag{3}
\]
where \(0<c_*<1,\ A_*<\infty\) and K are absolute. The starting threshold on M can depend on L. To check the dependence of \(c_*\), if the shell contains at most a \(c_*/W(M)\) fraction of \(q(M)\), its damage is at most \(2c_* q(M^K)/W(M)\). The other two damage sources are at most \(d\) and \(o(q(M^K)/W(M))\) respectively by increasing K by one if necessary. This suffices for the weighted contradiction on choosing first \(B_0\), then \(A_*\) large and \(c_*\) small.

Set \(M_{j+1}=M_j^K\) starting sufficiently high. Since \(W(M_j)\le W(M_0)+\kappa j\log K\), the product of the first j decreasing factors in (3) is at most
\[
     \left(1+\frac{\kappa j\log K}{W(M_0)}\right)^{-c_*/(\kappa\log K)}
\]
by summing the reciprocals and comparing with the integral. Choose \(\kappa\le1\) so the exponent in absolute value exceeds five. All the factors are above one half, so the \(n/M_i\) terms are absorbed by a constant times n times this product, using the convergent sum of \(2^i/M_i\). The last term of (3) is increasing. Monotonicity between the thresholds gives (2).

## 3. Closing the block density argument

Use the last section of [the block version](block_order_payment.md#5-all-order-density) with the first three low-fraction rows unchanged. For the first row the large-order conditions can still be achieved at a polynomial cutoff since the new W is bounded by \(L+O_\theta(m^\theta)\) for every fixed \(\theta>0\). In row two the ratio \(f(4t+2)/f(m)\) grows at least exponentially in a constant times \(\sqrt{\log m}\). In row three it grows at least as fast as \(\sqrt{\log m}\) up to a constant. Both dominate W. Instead of the last two rows use the single row
\[
                         f(m)=\alpha/\ell_2(m)^2,\qquad
                         t=\alpha^{-1}\ell_1(m)^5.
\]
For a denial along \(\alpha\downarrow0\) the third row already gives \(1+\log m\gtrsim1/\alpha\). Thus \(t\le\ell_1(m)^7\) eventually, and the ratio above is at least a constant times \((\ell_2(m)/\ell_3(m))^2\), dominating \(W(m)\). The minimum still has sufficient expansion and the touched sites are absorbed by that ratio. This gives the indicated lower bound for some fixed \(\alpha>0\).

Take \(\Delta\to\infty\) sufficiently slowly in (2) on a denial of linear loss, so the new low fraction after degree truncation is at most \(\beta=O(\ell_2(\Delta)^{-4})\). The minimum with threshold \(\beta+f(m)/2\) therefore has \(\ell_2(m)\gtrsim\ell_2(\Delta)^2\). This gives \(\Delta=m^{o(1)}\), enabling exactly the [second minimum](order_growth_payment.md#3-second-minimum-and-linear-loss) with \(t=\ell_1(m)^5\). The passage to bounded 2-connected tests uses only \(W(a)=o(a)\), so it is unchanged.

This is a finite growth test up to the initial alternative. It does not assert a uniform K when L or the initial tolerance varies.

[Finite projection checks](check_polynomial_roles.py) and their [receipt](check_polynomial_roles.txt) test the availability implication and closing rule by exhaustive simple-path enumeration in all 33,864 labeled simple graphs of orders three through six, up to fixing the three labels, for horizons through eight. They also include numerical checks of the walking and growth budgets. These do not certify the asymptotic inputs or thresholds.
