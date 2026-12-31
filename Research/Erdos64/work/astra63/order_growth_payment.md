# Charging internal degrees at a power of the order

31 December 2026 UTC. This uses [finite role reach](finite_role_reach.md), [the finite mark count](finite_mark_charge.md) and [the resulting degree tail](marked_dose_tail.md). The tail estimate has **no initial cutoff** under its all-order hypotheses. To deduce a linear loss we currently use an initial range of the fixed-degree test. In particular the result below by itself does not locate the first violation beyond that range.

## 1. Statement

Fix an integer \(L\ge4\) and \(0<\nu<1\). Put \(\rho=49/100\). There is a constant S, set before the last passage to bounded tests in §4, with the following assertion. For an order a set
\[
            D(a)=L+(a-S)_+^\nu,\qquad
            F(a)=(a-S)_+^{99/100}.
\]
A target is an actual connected subgraph B of order \(a\ge3\) with minimum degree at least two and either at most two bivalents or
\[
               \rho \sum_{v\in B}\big(d_B(v)-D(a)\big)_+
                         \ \ge\ b(B)+F(a),                    \tag{1}
\]
where b counts bivalents. In any finite simple dyadic-free graph G on n sites with d sites below degree three we have
\[
                              n\le C(d+|T|)
\]
whenever an edge set T meets all targets of order at most K, with fixed finite C and K depending on the parameters. A maximal edge-disjoint packing of such bounded targets therefore costs all but \(O(d)\) sites up to a constant factor. In the growing range \(a\ge2S\), the internal degree threshold is at least \(L+(a/2)^\nu\). The connected outcome may accumulate its cost at a cut vertex.

The main content is an **all-order** restriction which permits every degree to increase with order, even when the bivalent fraction is small by an arbitrarily slow rate. If no target occurs at any order then every subgraph satisfies the linear bound in §3. We first need a scale-dependent lower bound with no constant term in the fraction of low sites. An upper degree sum over high labels gives this first bound, while a separate shell argument is needed to reach the constant term.

## 2. The first minimum

Fix the constants of [the tail estimate](marked_dose_tail.md#1-statement) for L and \(\nu\), allowing the upper penalty \(a^{.99}\), in particular its positive exponent \(\delta\). These constants do not depend on S. Let
\[
       \lambda(s)=1+\log(1+\log s),\qquad
       f(s)=\beta\lambda(s)^{-\gamma},
                \qquad 0<\gamma<\min(1,\delta).
\]
Take \(\beta>0\) smaller than \(1/10\) and half the reciprocal of the all-order bound at constant threshold L and zero penalty from [concentrated excess §2](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere). This last bound is obtained from bounded-degree linear loss alone and the fixed-degree comparison. Set S to be at least the thresholds for the large-m estimates in this section, using only those fixed parameters and the earlier routing inputs.

Consider the hereditary class of dyadic-free graphs with no target of any order. We claim that every nonempty H in this class satisfies
\[
               \#\{v:d_H(v)<3\}\ >\ |H| f(|H|).               \tag{2}
\]
Indeed a least counterexample H has order \(m>S\) by the definition of the initial range and the choice of \(\beta\). Write E for its set of low sites. As in [the expansion calculation](minimum_star_piece.md#2-expansion-at-u), H has vertex expansion at least \(1/t\) for \(t=(1+\log m)^5\). In fact for w sites with \(w\le m/2\) and h exterior neighbors, when \(h\le w/2\) the two comparisons on these sites with their neighbors and on the remaining sites give
\[
   (w+h)f(w+h)+(m-w)f(m-w) < m f(m)+2h .
\]
Only the h contacts can be newly low in either comparison. Thus \(2h>w(f(3m/4)-f(m))\gtrsim_{\beta,\gamma}w/((1+\log m)\lambda(m)^{1+\gamma})\).

Since H is connected we can bound its high incidences directly. With the larger threshold \(L+m^\nu\) its sum of \(\psi(d)-\rho(d-L-m^\nu)_+\) is at least \(-m^{.99}\), by (1) failing and peeling any leaves as in [the cost comparison](finite_role_reach.md#1-statement). Thus for **any** Z with \(|Z|\le t^{83}\),
\[
   \sum_{v\in Z} d_H(v)
       \le (L+m^\nu)t^{83}+\rho^{-1}(2|E|+m^{.99})
       =o(m f(4t)).                                            \tag{3}
\]
Here \(f(m)=o(f(4t))\), since the latter has just one more logarithm in the denominator. The restriction \(\nu<1\) is needed for the first term.

By [the robust-edge theorem](three_port_buffer.md) there is an induced \(J=H-Z\) off such a Z with expansion at least \(1/(2t)\) and no edge between robust sites. The use of this value of t is licensed by the [variable parameter estimates](bounded_star_piece.md#3-set-up-the-protected-supports) for the buffer and bare-edge construction. They require only \(t\ge(\log m)^4,\ t^{300}\le m\); no order comparison is used to test a true bare edge. Separate J into its r robust sites and its maximal [small sides](pocket_torso.md#2-separate-all-small-sides-at-once) as in [the earlier first minimum](growing_payment.md#3-first-minimum-and-polynomial-density). In particular \(r=\Omega(m/t)\), there are at least \(3r/2\) sides and their orders are at most \(4t\).

Mark the sites of E in J and the neighbors of Z in J. Each side W has some marked site by the absence of any physical two-defect subgraph and contact pruning. Also if it has w vertices then it has at least \(w f(w+2)-2\) marked sites by comparing W with its at most two exterior contacts in J. Hence it has at least \(\frac13 w f(4t+2)\) marks. Summing proves that the marked count is bounded below by
\[
                \max\{3r/2,\ (|J|-r) f(4t+2)/3\}.
\]
The count is at most \(|E|+\sum_{v\in Z}d_H(v)=o(mf(4t))\), a contradiction. This proves (2).

## 3. Second minimum and linear loss

Suppose nonetheless a sequence in this hereditary class has \(d=o(n)\). Trim the edges as in [the degree-tail theorem §1](marked_dose_tail.md#1-statement), preserving its low count. Let \(\Delta\to\infty\) sufficiently slowly that \(d/n\le(\log\log\Delta)^{-\delta}\). Delete the edges meeting the vertices still of degree above \(\Delta\). By the tail estimate the low fraction of the resulting X is at most
\[
                        \alpha=C_2(\log\log\Delta)^{-\delta}
\]
for some fixed \(C_2\). This is the only use of the upper-tail estimate.

Minimize order m in X with low fraction at most \(f_1(m)=\alpha+f(m)/2\). The resulting H has \(m\to\infty\), and by (2)
\[
                  \lambda(m)\ \ge\
                c_0(\log\log\Delta)^{\delta/\gamma}.
\]
Since \(\delta/\gamma>1\), in particular \(\Delta=m^{o(1)}\). The expansion argument in §2 and the same bare-edge construction work with \(f_1\) and \(t=(1+\log m)^5\), removing at most \(t^{83}\) sites Z. The small sides with a neighbor in Z now have total order at most \(4t^{84}\Delta=o(r)\).

Every other side W of order w has at least \(w f_1(m)+1/2\) original low sites of H. Above a fixed order this follows by comparing with its contacts, since
\[
               w(f_1(w+2)-f_1(m))\ge w f(w+2)/4
\]
for \(w\le4t\) and large m. In fact \(f(m)/f(4t+2)\to0\). At bounded orders, one original low site suffices since \(f_1(m)\to0\). Thus for j remaining sides we have
\[
                   j\ge 3r/2-o(r),\qquad j/2\le f_1(m)(r+o(r)),
\]
a contradiction. This gives the asserted all-order bound, also on every subgraph.

## 4. Bounded regions

Delete T initially. In a denial sequence with \(d=o(n)\) and cutoffs tending to infinity, take the marked limit of [the physical quota](rounded_quota.md#1-the-theorem-and-the-starting-reduction). The unmarked part of its proof uses only the all-order bound on bounded subgraphs at the relevant late stages and the exclusion of clean bounded sides behind at most two contacts, both available.

For the marked part a common map on t selected marks gives
\[
                   \sum_{x\in U}\psi(d_U(x)+{\bf1}_{x\text{ selected}})
                             \ \ge\ \rho t .
\]
Indeed with p copies at that map all labels have degrees at least p and summed degree pt. Use the connected graph of copies with their actual edges to these labels, of order \(a=p|U|+O(t)\). The allowances \(F(a)\) and \(t(L+a^\nu)\) are both \(o(p)\) for the fixed configuration. A strict failure would yield (1) at sufficiently large fixed p after pruning leaves, exactly as in the connected cost comparison in §2. This includes the single-label case. The qualitative free-walk thinning, the [\(\rho=49/100\) branch calculations](concentrated_excess.md#4-every-finite-branch-test-with-a-helper), tree phase, stationary exclusions and final exhaustion now apply unchanged, proving the bounded statement.

The initial range \(a\le S\) is used in the first minimum of §2. For the unshifted comparison with \(D(a)=L+a^\nu,\ F(a)=a^{.99}\), the degree-tail theorem and the subsequent second-minimum argument still apply **conditional on (2)** for some \(\beta>0\) and some \(\gamma<\delta\). A lower bound merely at the finitely many initial orders with the needed \(\beta\) would likewise suffice. We do not claim to have removed that condition.
