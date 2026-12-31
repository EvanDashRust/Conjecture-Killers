# An unshifted degree threshold or a small piece with power-saving defect

31 December 2026 UTC. A variant of [order-growth payment](order_growth_payment.md) with an alternative at early orders. The first two density arguments are given separately because a power-saving lower bound does not directly dominate the iterated logarithm used for the upper degree sum.

## 1. Statement

Choose \(L\ge4\), \(0<\nu<1\), and any \(0<\varepsilon\le 1/10\). Set
\[
          \rho=49/100,\qquad
          \sigma=\min\{1/1000,(1-\nu)/100\},\qquad
          \gamma=\sigma/10 .
\]
There is a finite first cutoff \(S=S(L,\nu,\varepsilon)\) fixed by the **first minimum below**, independent of the marked-limit and degree-tail constants. There are then constants C and K such that the following holds in finite simple dyadic-free G of order n with d sites of degree less than three. If the edge set T meets every connected actual subgraph B of order \(3\le a\le K\), minimum degree at least two and b bivalents satisfying at least one of
\[
 \begin{array}{ll}
      b\le2,&\\[2pt]
      \displaystyle \rho\sum_{v\in B}(d_B(v)-L-a^\nu)_+
                                      \ge b+a^{99/100},&\\[2pt]
      a\le S\ \text{ and }\ b\le\varepsilon a^{1-\gamma},&
 \end{array}                                                    \tag{1}
\]
then \(n\le C(d+|T|)\). The degree growth and power penalty are unshifted at every order. The third line can remain despite the first two. We do not infer that all orders through S are currently accessible to exhaustive computation.

We use the following convention in applying the third line. For any graph H on m sites with \(d_H\le\varepsilon' m^{1-\gamma}\) low sites, with a sufficiently small \(\varepsilon'\) in terms of \(\varepsilon\), peeling leaves gives a nonempty 2-core, of order at least \(m/2\), with at most \(3d_H\) bivalents. Indeed in all removed trees there are at most \(d_H\) original vertices of degree at most two, and at most as many of higher degree by counting leaves in each such tree with a possible attaching edge. Each deleted tree has at most one attaching edge into the 2-core. This gives the asserted bounds. At least one remaining component of order a has \(b\le\varepsilon a^{1-\gamma}\) by summing over the components, for example with \(\varepsilon'=\varepsilon/10\). Thus absence in (1) implies more than \(\varepsilon' m^{1-\gamma}\) low sites in every nonempty subgraph of order \(m\le S\).

## 2. The first minimum

For the moment suppose all three possibilities fail at **all** orders with the third line restricted as written. We prove
\[
                          d_H>\varepsilon'm^{1-\gamma}          \tag{2}
\]
on every nonempty subgraph H, by contradiction on a least such H. Use \(f(m)=\varepsilon' m^{-\gamma}\) and \(t=m^\sigma\). Just as in [order-growth payment §2](order_growth_payment.md#2-the-first-minimum), minimum order gives expansion at least \(1/t\) for sufficiently large m. In the notation there, any \(|Z|\le t^{83}\) satisfies
\[
       \sum_{x\in Z}d_H(x)
        \le (L+m^\nu)t^{83}
                  +\rho^{-1}(2m f(m)+m^{.99}).                  \tag{3}
\]
Here \(\gamma<\sigma\) and \(\nu+83\sigma<1-\sigma\gamma\), so (3) is \(o(m f(4t))\). The variable parameter version of the bare-edge argument applies since \(t\ge(\log m)^4,\ t^{300}\le m\) eventually. The small-side count in the cited section gives a contradiction. Fix S above all the thresholds just used. No other step will constrain S. Then a least violation of (2) has order above S by the initial test, as required.

## 3. Two changes of rate

First upgrade (2) to
\[
                  d_H>m\alpha/(1+\log m)                       \tag{4}
\]
for a sufficiently small fixed positive \(\alpha\). If this is false for every such \(\alpha\), take \(\alpha\to0\) and at each value use a least-order violation with
\(f(m)=\alpha/(1+\log m)\). Then \(m^\gamma>\varepsilon'/\alpha\) by (2). We may take
\[
                   t=\alpha^{-1}(1+\log m)^5
\]
for the expansion and bare-edge construction. Indeed \(t\le m^{2\gamma}\) eventually and the difference \(f(m)-f(3m/4)\) is at least \(2/t\). The comparison of a side with its contacts gives the same count as above. We detail the constants since the ratio of the two logarithms need not diverge uniformly.

Write \(r\) for the number of robust sites, \(A\) for the low sites together with the neighbors of the at most \(t^{83}\) removed vertices within the pruned graph. Using (3), now with the new f and t, gives
\[
 |A|\le (1+2/\rho)m f(m)+(L+m^\nu)t^{83}+\rho^{-1}m^{.99}
                         \ \le\ 7m f(m).
\]
Indeed \(f(m)\gg m^{-2\gamma}\) along this sequence, and \(\nu+166\gamma<1-2\gamma\). The last two terms are \(o(m f(m))\). On the other hand
\[
        |A|\ge\max\{3r/2,\ (m-o(m)-r) f(4t+2)/3\}.
\]
Thus \(r=o(m)\). As \(t\le m^{2\gamma}\), one has \(f(4t+2)/f(m)\ge1/(3\gamma)>100\) eventually, a contradiction. This proves (4).

Take \(\lambda(m)=1+\log(1+\log m)\) and choose \(0<q<\min(1,\delta)\), with the positive exponent \(\delta\) of [the degree tail](marked_dose_tail.md#1-statement). We can now upgrade to \(d_H>m\beta/\lambda(m)^q\) for some fixed \(\beta>0\). Otherwise take least violations as \(\beta\to0\). By (4), \(1+\log m>\alpha/\beta\), so
\[
                 t=\beta^{-1}(1+\log m)^5
                         \le (1+\log m)^7
\]
eventually. The first minimum with \(f(m)=\beta/\lambda(m)^q\) works again. The expansion follows from its derivative as in [§2 of the growth proof](order_growth_payment.md#2-the-first-minimum). The losses in (3) are \(o(m f(4t))\) since \(\beta\ge\alpha/(1+\log m)\) and \(f(m)/f(4t)\to0\). This is the contradiction proving the upgrade.

Use [the second minimum and final transfer](order_growth_payment.md#3-second-minimum-and-linear-loss), with q in place of its exponent. The tail estimate already allows the extra penalty \(a^{.99}\), and the marked transfer absorbs it by sublinearity on a repeated map. This proves (1).

## 4. Size of the initial exception

For fixed \(\nu\), S can be chosen **polynomial** in \(L/\varepsilon\), with an unevaluated multiplier. Indeed in §2 the expansion step requires a sufficiently large fixed lower bound in terms of \(\nu\) on \(\varepsilon' m^{\sigma-\gamma}\). In the small-side count it suffices to require large fixed lower bounds on
\[
      \frac{\varepsilon'}{L+1}m^{1-\nu-83\sigma-\sigma\gamma},
       \qquad \varepsilon'm^{.01-\sigma\gamma},\qquad
                        m^{\gamma(1-\sigma)}.
\]
All powers are positive. The variable parameter estimate and the robust-edge and comparison thresholds required there otherwise depend only on \(\nu\). Thus \(S\le C_\nu (L/\varepsilon)^{C_\nu}\). No analogous bound on the final K is inferred.

Equivalently, if the unshifted high-degree outcome and the two-defect outcome both fail **at all orders** in a sequence with vanishing low fraction, then for every sufficiently small fixed \(\varepsilon>0\) its members contain true bounded subgraphs with \(b\le\varepsilon a^{1-\gamma}\) in the above polynomial initial range. In this consequence one may also omit the power penalty on the left comparison by dropping it consistently in the first minimum and in the tail argument.

[Finite checks](check_finite_roles.py) and the [receipt](check_finite_roles.txt) cover the reachability, modular and routing calculations used upstream. All growth estimates are written arguments.
