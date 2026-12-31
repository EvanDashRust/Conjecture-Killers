# A finite rate for payment at the order scale

31 December 2026 UTC. Written consequence of [polynomial reachability](polynomial_role_reach.md), [finite mark charge](finite_mark_charge.md), [degree shells](polynomial_shells.md) and the two minima in [the initial test](power_initial_exception.md). The proof of these rates does not use stationary limits or bounded-degree linear loss. Earlier finite routing, structural and extremal graph inputs remain in use. Their numerical thresholds are unevaluated.

## 1. Outcomes

Fix \(L\ge4,\ 0<\varepsilon\le1/10,\ 0<\nu<1\). Write
\[
        \sigma=\min\{1/1000,(1-\nu)/100\},\qquad \gamma=\sigma/10 .
\]
There is a constant C depending only on \(\nu\) with the following property. Let G be nonempty, finite, simple and dyadic-free of order n with d low sites. Given an edge set T with
\[
                           d+|T|\le n(\varepsilon/L)^C ,
\]
some connected subgraph B avoiding T, of minimum degree at least two, has order \(a\ge3\), b bivalents, and **at least one** of the following properties:
\[
 \begin{array}{lll}
  b\le2
                    &\quad &a\le\exp((L/\varepsilon)^C),\\
  \displaystyle\frac {49}{100}\sum_{v\in B}
    (d_B(v)-L-a^\nu)_+\ \ge\ b+a^{.99}
                    && a\le\exp((L/\varepsilon)^C),\\
  b\le\varepsilon a^{1-\gamma}
                    && a\le(L/\varepsilon)^C .
 \end{array}                                                      \tag{1}
\]
All degrees are internal to B. The reciprocal transversal coefficient is polynomial in \(L/\varepsilon\). The last alternative, in a **polynomial order range**, remains possible.

There is a second version with B **2-connected**. Fix L, put \(\gamma=1/10000\), replace the degree threshold and additive penalty by the same \(W(a)=L+\kappa\ell_2(a)\) of [polynomial shells](polynomial_shells.md#2-a-2-connected-outcome), where \(\ell_1(a)=1+\log a,\ \ell_{j+1}(a)=1+\log\ell_j(a)\). Replace the two exponential cutoffs by \(\exp\exp((1/\varepsilon)^C)\). Here C can depend on L. Both the initial cutoff and the reciprocal transversal coefficient remain polynomial in \(1/\varepsilon\).

## 2. Order ledger

Remove T, increasing d by at most \(2|T|\), and use d for the new low count. For a large threshold D the upper bound on the degree sum q(D) in the edge-trimmed graph requires only the first two exclusions through
\[
                                    D^E                         \tag{2}
\]
for a fixed exponent E. To see this, all intermediate lower thresholds M in [the shell proof](marked_dose_tail.md#5-the-degree-shells) may be taken at most D. The residual pattern tests have order \(s=M^{10000}\). Projection uses true dyadic exclusion for arbitrarily long cycles, which is given. In [the cost grouping](finite_role_reach.md#6-paying-for-controlled-lists), each source can reach polynomially many labels by [the improved bound](polynomial_role_reach.md). If too many rows use one source take only a sufficiently large **polynomial number**. The negative score there is already forced since the threshold and penalty have fixed exponents strictly less than one. In the block version the second grouping by two labels and the cost of deleting single-occurrence labels in [the block proof](block_order_payment.md#2-finite-projection-at-one-or-several-labels) also require only polynomially many rows. The single-label test uses one copy. All other uses of the region exclusions are in the bounded patterns.

Consequently with E sufficiently large and at least 20, absence through (2) suffices for
\[
        q(D)\le C_\nu\left(d+n
                    \left(\frac{\log(2L)}{\log D}\right)^\delta\right)
                                                                  \tag{3}
\]
with \(\delta>0\) depending only on \(\nu\), when D exceeds L by a sufficiently large factor. Indeed start the power-spaced iteration at the larger of L and a fixed constant in terms of \(\nu\). All polynomial grouping bounds in \(s,L\) are then polynomial in s with constants depending on \(\nu\). The shell fraction and power spacing are fixed in those terms. Use monotonicity up to D. In the second version use instead
\[
                q(D)\le C_L\big(W(D)d+n/\ell_2(D)^4\big)         \tag{4}
\]
by [the block iteration](polynomial_shells.md#2-a-2-connected-outcome).

## 3. Lower bounds in the tested range

Use \(P=C_0 L/\varepsilon\) in the connected case for a sufficiently large constant \(C_0\) in terms of \(\nu\). In the block case take \(P=C_0(L)/\varepsilon\). Assume the first two exclusions through \(D^E\) and the last exclusion through \(P^{C_1}\) for a sufficiently large fixed exponent \(C_1\). We will take \(D^E>P^{C_1}\).

We prove successive strict lower bounds on the low fraction of every nonempty subgraph of order m at most \(D^E\). The first two bounds are common:
\[
     f_0(m)=P^{-1}m^{-\gamma},\qquad
     f_1(m)=P^{-2}\exp(-\sqrt{\log m}).
\]
For the connected version the last rate is
\[
                f_2(m)=P^{-4}/\ell_1(m)^q,\qquad
                         0<q<\min(1,\delta).
\]
For the block version we use instead
\[
              f_2(m)=P^{-4}/\ell_1(m),\qquad
              f_3(m)=P^{-8}/\ell_2(m)^2 .
\]
One can argue by contradiction along P tending to infinity. All constants may be chosen independently of L in the connected case at fixed \(\nu\).

For a least-order violation at each rate, the expansion and [small-side comparison](order_growth_payment.md#2-the-first-minimum) apply with parameter t whenever \(t\ge(\log m)^4,\ t^{300}\le m,\ t(f_i(m)-f_i(3m/4))\ge2\). These proofs compare only subsets of the violation. After pruning at most \(t^{83}\) sites we count the low sites together with the remaining neighbors of the removed sites. In the connected case the upper bound is
\[
                  O\left(m f_i(m)+(L+m^\nu)t^{83}+m^{.99}\right)
\]
by (3) of [the first minimum](power_initial_exception.md#2-the-first-minimum). In the block version it is
\[
                  O\big(W(m)(m f_i(m)+t^{83})\big)
\]
by [shared-site accounting](block_order_payment.md#5-all-order-density). In both cases it suffices to get \(o(m f_i(4t+2))\). Indeed each maximal side of size w costs at least \(\frac13 w f_i(4t+2)\), and there are at least \(3r/2\) sides for r robust sites.

For \(f_0\) use \(t=m^\sigma\). The initial exclusion, with [leaf pruning](power_initial_exception.md#1-statement) or [the block sum](block_order_payment.md#5-all-order-density), covers all \(m\le P^{C_1}\). At larger m the expansion and the small-side inequalities hold for sufficiently large fixed \(C_1\), by the positive powers in [the size estimate](power_initial_exception.md#4-size-of-the-initial-exception). In the block case use \(W(m)=O_L(1+\log\log(2m))\).

For \(f_1\), the first bound implies
\[
                    \gamma\log m>\log P+\sqrt{\log m}.
\]
Use \(t=P^2\exp(2\sqrt{\log m})\ell_1(m)^5\), so \(t\le m^{3\gamma}\) eventually and \(f_1(m)\ge m^{-2\gamma}\). The ratio \(f_1(4t+2)/f_1(m)\) grows at least exponentially in a positive multiple of \(\sqrt{\log m}\). Expansion follows by differentiation. The connected cost comparison uses \(\nu+249\gamma<1-2\gamma,\ .99<1-2\gamma\) and \(L\le P\le m^\gamma\).

For either \(f_2\), we have \(\sqrt{\log m}>2\log P\) by \(f_1\). Use \(t=P^4\ell_1(m)^5\le\exp(3\sqrt{\log m})\) eventually. In the connected case the ratio of the two f values is at least a positive constant times \((\log m)^{q/2}\), and in the block case at least a constant times \(\sqrt{\log m}\). All comparisons follow since \(P=m^{o(1)}\).

Finally at \(f_3\) in the block case we have \(1+\log m>P^4\ell_2(m)^2\). Use \(t=P^8\ell_1(m)^5\le\ell_1(m)^7\). The ratio grows at least as a constant times \((\ell_2(m)/\ell_3(m))^2\), dominating W. This proves the lower bounds through the tested range.

## 4. Closing on an arbitrarily large input

Let f be the last rate in the chosen version. Assume after the initial deletion that \(d/n\le P^{-H}\), for sufficiently large fixed H. In the connected case choose
\[
            D=\lceil\exp(P^J)\rceil,\qquad
                    J(\delta-q)>5,\quad H>5+Jq.
\]
Choose J also greater than 10. Then (3) gives
\[
                  \alpha:=(d+2q(D))/n=o(f(D^E)),
\]
since \(f(D^E)\gtrsim P^{-4-Jq}\) and \(\log(2L)=O(\log P)\). The symbol q in the logarithmic exponent is a fixed number; \(q(D)\) is the degree sum. In the block case take \(D=\lceil\exp\exp(P^J)\rceil\) with \(J>10,\ H>9+3J\). The same conclusion follows from (4), since \(f(D^E)\gtrsim P^{-8-2J}\).

Delete all edges incident with sites of degree above D after trimming. The remaining graph X has low fraction at most \(\alpha\) and maximum degree at most D. Choose a least-order subgraph of X with low fraction at most \(\alpha+f(m)/2\), using m for its order. Such a subgraph exists by using X, and \(m>D^E\) by §3. In particular \(D\le m^{1/20}\).

The [second-minimum proof](order_growth_payment.md#3-second-minimum-and-linear-loss) applies with \(t=P^8\ell_1(m)^5\), which lies between \((\log m)^4\) and \(\ell_1(m)^6\) for the present m. The additive constant \(\alpha\) cancels in both expansion and side comparisons. The removed sites affect sides of total order at most \(4t^{84}D=o(r)\). On the other sides the lower count of one at bounded sizes requires only the physical two-defect test, now available at every needed size **as follows**. Whenever
\[
                w(f(w+2)-f(m))/2 \ge 3
\]
the comparison with the side of size w and its contacts already gives the half-unit gain. Since \(f(m)=o(f(4t+2))\) for these m and the last rates, this works once \(w\ge P^{20}\) for large P, using the monotonicity of \(w f(w+2)\) there. At \(w<P^{20}\) the two-defect exclusion is available by (2). For those sizes where the displayed inequality fails one still has \(w f(w+2)\le 10\), and therefore \(w f(m)=o(1)\). Moreover the failed comparison implies \(w=O(P^{10})\) in either version, directly from the formulas for f. Thus \(w\alpha=o(1)\) upon taking J also so large that \(Jq>10\) in the connected case. One low site suffices. No test of absence beyond (2) is used.

Every unaffected side therefore contains at least \(w(\alpha+f(m)/2)+1/2\) original low sites in the minimizing subgraph. Summation contradicts the at least \(3r/2-o(r)\) unaffected sides, precisely as in the cited second minimum. Choosing C sufficiently large absorbs E, H, J and all fixed factors, proving (1) and its block version.

This gives size dependence, not a numerical computation of the constants. The finite role controls are [here](check_finite_roles.py), with [separate checks of the polynomial variant](check_polynomial_roles.py).
