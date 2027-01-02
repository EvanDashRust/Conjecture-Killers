# An almost square-root degree lower bound in every well-attached width witness

2 January 2027 UTC. Here w denotes \(1+\operatorname{tw}(G)\), and \(b\) counts **sites** of a physical subgraph G with an original incidence missing. A cut closing one high vertex with many exterior edges contributes only one site at that vertex. We keep the low count separate. No maximum-degree hypothesis is made.

## 1. The two concentrations

Take the 2-connected X on \(n\le 2N\) sites of [the width proof](timed_width.md#1-result), including its strict numerical comparison, original low count, rank and geometric inputs. Use [the repeated-vertex rule](timed_prices.md), [two moving ends](expander_double_renewal.md) and [internal service with reused barriers](expander_local_reuse.md). Let G be any actual subgraph with
\[
                w\ge n^\beta,\qquad b=O(w)
\]
at fixed \(\beta>0\). At any fixed
\[
                      0<\tau<\lambda<1/2
\]
at least one of the following is necessary.

1. There is a vertex in G with \(\gtrsim w/\ln^3(2w)\) short activated approaches in G, having distinct starts and disjoint supports off this vertex. Also the sum of degrees in G at or above \(c w/\ln^3(2w)\) is \(\omega(w)\) on a sequence of this type, for a sufficiently small fixed \(c>0\).
2. There are \(w^{1+\lambda-o(1)}\) or more short activated approaches in G to vertices of G-degree and gate duration at least \(w^\tau\). These have disjoint starts and open supports away from the receiving sites. They start and end on one minimum linkage. Each receiving site gets at least \(w^\tau\) of the approaches.

Here short means \(n^{o(1)}\), and an activation gives one unit change in a full private network on an individual approach. In particular at every fixed \(0<\tau<1/2\)
\[
        \boxed{\quad
             w\le (1+\Delta(G))^2 n^{o(1)},\qquad
              \sum_{\deg_G(v)\ge w^\tau}\deg_G(v)=\omega(w).
                    \quad}                                     \tag{1}
\]
For an edge-minimized minimum the sum counts at least a third as many distinct genuine neighbors because the high sites are independent and their neighbors have degrees through three. For an ordinary cutvertex work inside an actual minimum lobe and keep the joint as a possible exceptional site.

Indeed the [metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag) supplies \(h\asymp w\) robust terminals in G at pairwise X distance through \(n^{o(1)}\). For any two disjoint subsets of size at least \(10^{-6}h\), deletion of fewer sites than that size retains a component hitting both. Thus a linear linkage is available in G, with no price assumption. If all such pairs have a fixed small fraction of h paths at individual orders through \(w^\lambda\), the [internal fan](expander_local_reuse.md#7-local-width-consequence) applies with any fixed exponent between \(\lambda\) and \(1/2\). This gives the first case, including [its total degree test](expander_receiver_mass.md#1-removing-the-whole-upper-tail).

Otherwise take a failing pair and use [the rank choice](timed_completion.md#5-choice-of-rank) with half of the guaranteed feasible rank. This gives \(j\gtrsim w,\ H>w^\lambda,\ M_j\ge jH/O(\ln(2n))\) and \(b=o(M_j)\). Apply [the long gate test with price lists](timed_prices.md#1-result-and-inputs) at scale w. The second case follows. For clarity on exponents, one can take a subsequence with \(\log w/\log n\to d\ge\beta\), choosing the two n-exponents strictly between \(d\tau\) and \(d\lambda\). The total count is \(M_j n^{-o(1)}\) independently of that choice. Inequality (1) follows because any fixed power violation of the first bound permits \(\tau\) strictly between the postulated degree exponent in w and \(1/2\). The second bound uses any one \(\lambda>\tau\) in the allowed range.

Without an a priori bound on b, this also gives
\[
          1+\operatorname{tw}(G)
                        \le (1+b+(1+\Delta(G))^2)n^{o(1)} .      \tag{2}
\]
If \(b>w\) this is immediate. Otherwise any failure by a power entails polynomial w and (1). The b term in (2) is not a bound by the number of internally deficient sites alone.

## 2. The opposing lower extraction

Apply [the nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) in a minimum X with all its local guards. A nested child K has
\[
             b_K\le C\alpha(K)|K|\le 8C(1+\operatorname{tw}(K))
\]
for its **actual marked sites**, including all missing-star sites. Hence (1) applies within every such child of polynomial width. For the alternative giving a region at \(v\ge n^{\sigma\mu}\) with \(\alpha v\gtrsim v^{1-a}\), use (1) on X, since the low count in that alternative by itself need not cover missing stars. In [the size-gap calculation](timed_descent.md#1-the-competing-exponents) this replaces \(c=6\) by **2** throughout. Specifically, at \(d=\limsup\log(1+\Delta(X))/\log n\) the guaranteed nested regime includes
\[
          2d<\sigma\mu(1-\mu),\qquad
          \mu_+=\frac{1+\sqrt{1-8d/\sigma}}{2}
                    \quad(8d<\sigma).
\]
Choose a strictly between \(\mu\) and \(1-2d/(\sigma\mu)\), then a sufficiently small positive \(\gamma\), and \(0<\nu<\mu\) as there. The competing region would force a polynomial w in X, and \(2d\ge\sigma\mu(1-a)\) by (1), a contradiction. At the root, \(\sigma=1\), the gap in possible order exponents can thus approach \(1-\mu_+\) from above. At a child \(v=m^\theta\) of a parent of order m the expansion lower exponent is \(\gamma+(a-\gamma)/\theta\). Its loss over a is at most \((a-\gamma)(1/\mu-1)\), unchanged at fixed parameters. For example \(d=1/10,\ \sigma=1\) admits \(\mu\) arbitrarily close from below to \((1+\sqrt{1/5})/2\), where the sixth-power test allowed no such gap calculation.

One can use degree moments as an alternative obstruction. Write \(S_p=\sum_{v\in G}\deg_G(v)^p\). Under the hypotheses of §1 with \(b=O(w)\), for each fixed \(p\ge1\),
\[
                    S_p\ge w^{\min(p,1+p/2)-o(1)}.
\]
The first case gives exponent p. The second gives \(1+\lambda+\tau(p-1)\), which approaches \(1+p/2\) by strict choices of \(\lambda,\tau\). In particular \(\sum_v \binom{\deg_G(v)}2\ge w^{2-o(1)}\) by using just the high tail. In the dyadic-free graph no two distinct centers can receive the same unordered pair of neighbors since that gives a four-cycle. These really are different pairs. This is still compatible with arbitrarily large order.

The [rational controls](timed_prices_check.py) include parameter tests for this transfer. Inequality (1) does not force polynomial w in the unrestricted class or exclude its charged high vertices. Even when \(\Delta(X)=n^{o(1)}\) the limiting lower exponent near a vanishing order gap is near one, outside the requested expansion test.
