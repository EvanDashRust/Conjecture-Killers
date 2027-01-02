# The opposing lower selection with the actual degree left visible

2 January 2027 UTC. [The width constraint](timed_width.md) together with [the adaptive crossing](edit_target.md) applies to the **same host** in which all the [nested blocks](nested_lower.md) are selected. We do not pay for high degrees of virtual vertices. This gives a size-gap dichotomy throughout the unrestricted class, and arbitrarily small fixed size-exponent gaps when the maximum degree is subpower.

## 1. The competing exponents

Let X be a 2-connected ordinary or one-defect minimum of order n, with all the guarded inputs of the two indicated results. For an ordinary cutvertex work in the two actual minimum lobes, permitting the old joint as a mark. Use the version with
\[
         1+\operatorname{tw}(X)\le (1+\Delta(X))^{c} n^{o(1)},
                 \qquad c=6.                                  \tag{1}
\]
Use [the two-ended renewal](expander_double_renewal.md#4-return-and-consequences), [the retained matching lifts](expander_wired_fan.md#5-consequence-at-polynomial-width) and [the straddling gate improvement](expander_timed_gates.md#1-result). The same argument with \(c=276\) uses [the first timed width computation](timed_width.md#5-measured-expansion-and-order-consequences) without the enlarged straddling-gate rule or adaptive scale.

Fix \(0<\sigma\le1\) and
\[
      0<\nu<\mu<t=\frac{a-\gamma}{1-\gamma},\qquad
                    0<\gamma<\min(a,1/2),\quad a<1 .
\]
Use the nested result at \(M=\lceil n^\sigma\rceil\). If the first alternative there occurs, one induced 2-connected region F of order \(v\ge n^{\sigma\mu}\) has
\[
               \alpha(F)v\ge c_1 v^{1-a}
                       \ge c_1 n^{\sigma\mu(1-a)} .             \tag{2}
\]
This is measured **inside F**. By the centroid argument its bag size is at least \(\alpha(F)v/8\). Thus (1) gives
\[
                      \Delta(X)\ge
                         n^{\sigma\mu(1-a)/c-o(1)} .            \tag{3}
\]
In fact put \(w=1+\operatorname{tw}(X)\), so \(w\gtrsim n^{\sigma\mu(1-a)}\). On the stronger timing proof we can replace (3) by the following necessary alternative, at every fixed \(0<\lambda<1/2,\ 0<\tau<\lambda/3\).

* A single true site has degree at least \(w^{1-o(1)}\), with distinct adjustable approaches as in [the fan calculation](expander_double_renewal.md#4-return-and-consequences).
* Actual sites each of degree at least \(w^\tau\) see at least \(w^{1+\lambda-o(1)}\) different neighbors jointly. They are last sites on [a disjoint list of short arms](expander_timed_gates.md#1-result), lying on a single linkage with long time intervals. In an edge-minimized minimum at most one of the charged neighbors is not cubic.

In the second case distinct neighbors are obtained because each arm has a nonempty open portion containing the private adjustment. The open portions are disjoint even across different receivers. At an ordinary cutvertex the degree and cubic-neighbor statements in a lobe concern that lobe, with the common vertex treated separately. No conclusion confines the receivers to F.

## 2. Lower regions if those concentrations do not occur

If (2) is excluded at these constants, the other branch of [the nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) holds. At a parent of order \(m\ge M\) each selected child has order v and actual mark count b satisfying
\[
 \begin{gathered}
          m^\mu\le v\le m/4,\qquad b/v\le m^{-\nu},\\
          b\le C\alpha(K)v,\qquad b\le v^{1-a},\qquad
              \alpha(K)\ge c_2 m^{-(a-\gamma)}v^{-\gamma}.
 \end{gathered}
\]
All but \(O(n M^{-\epsilon_0})\) physical sites, for some fixed \(\epsilon_0>0\), follow a private chain through the first selected order below M. Here b covers **every missing incidence** at surviving child sites and all inherited marks. In particular even with arbitrary overlap of the closures the conclusions about physical sites are simultaneous. The actual low-degree count is at most b.

For example put \(d=\limsup\ln(1+\Delta(X))/\ln n\) on any sequence. A sufficient strict condition for exclusion is
\[
                           c d <\sigma\mu(1-a).
\]
For any chosen \(\mu\) with \(c d<\sigma\mu(1-\mu)\), first take a strictly above \(\mu\) with strict room in this condition, then a sufficiently small fixed positive \(\gamma\). When \(4 c d<\sigma\), this allows \(\mu\) arbitrarily close from below to
\[
               \mu_+=\frac{1+\sqrt{1-4 c d/\sigma}}{2}.
\]
We claim no gain from this test when the discriminant is negative. At order \(v=m^\theta\) the measured lower exponent is \(\gamma+(a-\gamma)/\theta\). The excess over a is \((a-\gamma)(1/\theta-1)\), at most \((a-\gamma)(1/\mu-1)\). At the root with \(M=n\), the gap between possible child **order exponents** is at most \(1-\mu\). Thus on \(\Delta=n^{o(1)}\) both of these gaps can be made smaller than any prescribed positive constant. In fact in this case (1) and the last line of the display force \(v\le m^{t+o(1)}\), uniformly for \(m\ge n^\sigma\), and every b is subpower.

This particular narrowing lets a approach **one**, not the desired sub-half expansion range. At subpower degree, (1) requires \(\alpha(F)\le n^{o(1)}/|F|\) on every physical subgraph regardless of its degree losses. The opposite elementary bound \(2/\lfloor |F|/2\rfloor\) for a 2-connected F remains compatible. A polynomial expansion bill, even on a single region of polynomial order with uncontrolled losses, would therefore force actual concentration in the original graph. Neither such a bill nor failure of the concentration alternatives has yet been established without further assumptions.

[Checks](timed_descent_check.py) and [receipt](timed_descent_check.txt) record rational choices for the competing exponents.
