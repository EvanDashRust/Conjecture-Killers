# Many high sites are required in every compact width witness

2 January 2027 UTC. In [the small-deletion regime](expander_puncture_width.md#1-result) the degree from the cycle calculation can often be located **on the cycle**, even if external vertices are allowed larger degree. This can force a count of high vertices with no loss in the power of the original width. It is a count, not just a sum of degrees.

## 1. Two local consequences of the root forest

Use X and the inputs of [the puncture width proof](expander_puncture_width.md). Let C be a simple cycle of length \(m\ge n^\beta\) with ambient diameter d, and suppose \(\Delta(X)\le m n^{-\eta}\) for fixed \(\beta,\eta>0\). Put \(\Delta_X(C)=\max_{v\in V(C)}\deg_X v\). Then
\[
                    m\le (1+\Delta_X(C))\,d\,n^{o(1)}.           \tag{1}
\]
In fact at each fixed \(\epsilon>0\),
\[
         \sum_{\substack{v\in V(C)\\ \deg_X v\ge (m/d)n^{-\epsilon}}}
                            \deg_X v\ge m n^{-o(1)}.              \tag{2}
\]

To check this take the rooted suffix forest there and prune each nonroot subtree at threshold \(u=\lceil n^\gamma\rceil\) for arbitrarily small fixed \(0<\gamma<\min(\eta,\epsilon)/4\). The removed subtrees have root multiplicity at most \((1+u)\Delta(X)\), and they number at most \(m/u\). Thus the off-cycle density test again excludes a positive fraction of the original starts on those trees. Every remaining root v has at most \((1+u)\deg_X v\) arms. Restrict to the roots below the degree threshold of (2). If these still had \(\Omega(m)\) starts, the [cycle-tip bound with shared tails](expander_shared_trees.md#5-short-spans-when-the-trees-are-rooted-on-c) would give \(m\le (1+u) m n^{-\epsilon+o(1)}\), impossible.

The remaining starts therefore lie at higher roots, giving a lower bound by a constant times \(m/(1+u)\). Taking arbitrarily small fixed \(\gamma\) proves (2), and nonemptiness at each \(\epsilon\) proves (1).

## 2. Deleting the high names once

Write \(w=1+\operatorname{tw}(X)\ge n^\beta\), fixed \(\beta>0\). Assume for fixed \(0<\delta<1\)
\[
                              \Delta(X)\le w^\delta.
\]
Consider any physical subgraph U with \(w(U)\ge w^{1-o(1)}\), with diameter measured in X through \(w^{\lambda+o(1)}\). If
\[
         0<\tau<1,\qquad \tau+\lambda<40/39,\quad
                         2\tau+\lambda<20/13,                  \tag{3}
\]
and \(\lambda\ge1/2\), then
\[
                \boxed{\quad
     \#\{v\in U:\deg_X v\ge w^\tau\}\ \ge\ w(U)/2 .
                  \quad}                                        \tag{4}
\]
Here and below the conclusions hold for all sufficiently large orders.

Otherwise delete these sites from U. The resulting graph has bag size at least \(w(U)/2\) by restoring the deleted sites to every bag. In a block attaining that bag size, take \(h=w^{1-o(1)}\) robust terminals by [the width argument](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). Its circumference p is at least \(w^{1-o(1)}\) by [the one-cycle lemma](width_cycle.md#1-the-terminal-and-path-assertions). The maximum X degree is smaller than p by a fixed power. Hence (1) at the longest cycle of this block gives \(p\le w^{\tau+\lambda+o(1)}\). Note that the diameter in this step is the **old X distance**, not a distance after deletion.

Repeat [support renewal](expander_puncture_width.md#3-producing-and-renewing-the-small-diameter-support), starting at \(\lambda_0=\lambda\) and using \(\tau\) in the recurrence in place of the ambient degree exponent. The reason is that all new paths are wholly within the old block. Every new support stays within the original low-degree sites, and the global power margin for \(\Delta(X)\) still holds at each longest cycle. When \(\rho=\tau+\lambda_i<1\), the two circumference bounds already contradict one another. At equality one may increase \(\tau\) slightly throughout, still obeying (3), to avoid equality during the finitely many steps. Equivalently at that step use any exponent for p just above one, so the next price exponent can be taken below \(1/2\). At \(\rho>1\) we have \(\rho<40/39\). Thus the same ladder and rebuilding steps furnish
\[
             \lambda_{i+1}=2(\tau+\lambda_i)-20/13+\zeta
\]
as a new diameter exponent and individual matching price exponent, with small fixed \(\zeta>0\) such that \(2\tau+\lambda-20/13+\zeta<0\). Below \(1/2\) the [two-ended fan](expander_double_renewal.md#4-return-and-consequences) gives degree \(w^{1-o(1)}\) in X, contrary to \(\delta<1\). This proves (4). The same proof would work with any fixed fraction strictly below one in place of one half.

## 3. A count near one bag

Under the assumptions of §2 we may take \(\delta\ge20/39\) by [the width upper bound](expander_puncture_width.md#4-end-of-the-iteration), or else the sequence is impossible. For each fixed
\[
                   0<\tau<40/39-\delta
\]
choose a fixed \(\lambda\) slightly above \(\delta\) satisfying (3). For a robust metric bag of \(h\asymp w\) terminals every balanced demand has disjoint paths of individual order through \(w^\lambda\). Failure would give degree at least \(w^{(\lambda+\delta)/2}\) by [the priced linkage](timed_prices.md#1-result-and-inputs) and its [rank choice](timed_completion.md#5-choice-of-rank). As in the first renewal step, use the matching support of diameter \(w^{\lambda+o(1)}\) and bag size \(\gtrsim w/\ln^2(2w)\). Thus at least
\[
                              \Omega(w/\ln^2(2w))
\]
different sites there have X degree at least \(w^\tau\). They are in an X neighborhood of radius \(w^\lambda\) of the original bag terminals by the individual lift price bound. This does not force all their charged neighbors to lie in the selected support.
