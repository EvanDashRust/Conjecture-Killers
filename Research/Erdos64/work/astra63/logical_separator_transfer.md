# Linear relative damage and sublinear pathwidth for logical regions

31 December 2026 UTC. This assembles the [new mixed-window exclusion](mixed_run_windows.md) with [the true label closure](weighted_linear_closure.md). We can allow damage proportional to the expansion times the **logical** order when the rate has a fixed positive floor. We then use [Vivian 599's peeling idea](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a5d8b22/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-599.md) in the opening itself. No order in terms of volume per slot is assumed. The graph is still part of an ordinary derivation strictly below N.

## 1. The relative bound

Use a common family of [ordinary derivations](shadow_prices.md#1-results-and-scope) with maximum opened logical circumference M. Take a simple logical subgraph J of one marker-free opening, keeping each represented physical slot whole. Assume its physical expansion is simple, dyadic-free and strictly below N. All nonbare slots use the genuine private ordinary geometry, so in particular their raw constituents are proper. Write n for the number of anchors and z for the number having physical degree below three in this expansion.

For any fixed \(c>0,\ \alpha_0>0\), at sufficiently large n, whenever \(n\ge cM\) and J has vertex expansion \(\alpha\in[\alpha_0,1]\) up to half its sites,
\[
                          z>10^{-5}\alpha n .                  \tag{1}
\]
All rates and thresholds in this statement are about **anchors**. The physical volume may be arbitrarily large. Nothing here applies (1) at a prescribed polynomially decreasing rate.

Suppose otherwise on a growing sequence. We verify the change to [the linear argument](weighted_linear_closure.md#2-a-linear-family-with-long-powers), which used \(n^{.98}\) in place of this relative allowance. The maximum whole-slot price is \(O(M\log^C(2M))\) by [shadow prices](shadow_prices.md). Thus \(t=\lceil\log_2^4(2n)\rceil\) satisfies the price conditions. [Pruning to a bare block](bare_expander_core.md) uses the genuine slot count, margin and gcd and no low-site premise. Prune afresh at \(\alpha/2\) from J with the full set of the missing vertices, then apply [linear prescribed prices](linear_prescribed_anchors.md) as in the earlier argument. The resulting stable subgraph E misses \(O_{\alpha_0}(R^{325})\) sites K, \(R=\lceil3\sqrt t\rceil\), and has expansion at least \(\alpha/4\). Every path in E between distinct central anchors is bare. The stable modulus H is bounded in terms of \(\alpha_0\), with odd part greater than one. Each closed central link including its interior hanging parts has bounded logical order. We may fix H on a subsequence.

Omit as possible sources the original low anchors and links meeting original low sites internally. This rejects at most \(3z\) central anchors, by discarding both ends of each rejected link. There is a matching of at least \(10^{-3}\alpha n\) links between the remaining anchors. Otherwise remove the rejected anchors and both ends of a maximal matching. Every component has at most one central anchor. Remove additionally the one in a component of order greater than half of E, if needed. Off the anchors the individual pieces are bounded, so now we can take a union of components of order between one quarter and one half of E. This contradicts expansion, since
\[
                     3z+2\cdot10^{-3}\alpha n+1<\alpha |E|/16.
\]

All link interiors in this matching have the required full stars before K deletion. Continue with the [individual folds](weighted_receiver_mass.md#2-power-routes-to-actual-labels). They cost \(O(|K|\log n)=o(n)\) failures and a bounded number of size exceptions. Missing low stars outside the chosen links are irrelevant to the local fold and the bare connector. By [nested power spokes](nested_power_spokes.md) the surviving links supply actual exits of power prices Q with \(2^{v_2(H)}\mid 2Q\). The argument of [weighted closure §§2–3](weighted_linear_closure.md#2-a-linear-family-with-long-powers) now applies, since the only uses of z concerned the clean matching. To recall the remaining deductions:

* Small powers \(Q\le\tau n\) for a sufficiently small fixed \(\tau>0\) cost only \(o(n)\) records. Match label, Q, position, link length and potential. At two separated links in one class use opposite approaches and the [prescribed anchor return](outside_residues.md#two-slots-and-an-actual-shared-label). The required power class \(2Q\bmod H\) recurs on a fixed positive fraction of the high exponents.
* Each arm has bounded logical length. A menu interval of excess at least \(R^5\) at many links to one label would already force a dyadic on a pair using a short connector, so these exceptions too cost \(o(n)\). A remaining arm of maximum \(b\ge\tau n\) must have one proper raw X of maximum \(\Omega(b)\), by uneven interpolation and the raw margin on its independent terms. Thus \(n=O(M\log^C(2M))\), M grows, and the summed signed estimate on the bounded slot list gives arm minimum \(o(n)\).
* Now \(p_X\gtrsim M\) since \(n\ge cM\). [The mixed tree contradiction](mixed_run_windows.md#4-excluding-the-entire-linear-depth-mixed-hierarchy) supplies a full parity coset modulo the fixed H at price \(o(M)\) in X. Use other raw terms at their minima. Two suitably separated links with the same actual receiver and identical positions, potentials, through length and resulting coset exist since \(|K| R^{10}=o(n)\). The opposite portions of their links cancel the endpoint potentials and the sum of the two cosets covers all even residues. Choose a dyadic in the fixed linear range and subtract the actual short cost in the appropriate residue. The true prescribed return, missing both open links, gives the forbidden cycle. The [both-parity version](cheap_paired_runs.md) would also suffice.

This proves (1). All routing is inside E except for the two actual arms and their one common receiver. No marker is inserted to connect an omitted incidence.

## 2. A separator in every region of comparable or larger logical order

Suppose \(n\ge cM,\ n\to\infty,\ z=o(n)\), without expansion. There is an actual vertex separator of J of size \(o(n)\) leaving each component of order at most \(2n/3\). This includes a whole rigid opening of order at least a fixed fraction of M, with its two original ports allowed to be low. A deleted anchor is counted once, regardless of degree.

For detail take a fixed floor \(0<a<1\). During the peeling retain a current induced graph on r sites, initially all of J. While \(r>2n/3\) use
\[
              \alpha=\max(a,(z+w)/(10^{-5}r))
\]
where w counts all recorded exterior sites with repetitions at earlier steps. Every site losing a formerly present slot is recorded when its other end is peeled, so the low count in the current whole expansion is at most \(z+w\). At \(\alpha\le1\) use (1), uniformly with the data \(2c/3,a\). Some nonempty set A of size at most half the current order has fewer than \(\alpha|A|\) exterior neighbors. Record those neighbors, keep them for now, and peel only A. The whole procedure is on actual logical subgraphs with all slot expansions unaltered among surviving sites.

As in [Pass 599 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a5d8b22/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-599.md#2-balanced-physical-separator-from-relative-deficit), \(P=z+w+an\) grows by a factor at most \(1+2\cdot10^5 |A|/n\) per step. Thus \(P\le(z+an)\exp(2\cdot10^5)\). For every sufficiently small fixed a and all large n this ensures \(\alpha\le1\) throughout. The union of the recorded sites separates the successive peeled sets and the remainder. Its asymptotic upper fraction is at most \(a\exp(2\cdot10^5)\). Take a to zero **after** n tends to infinity, giving the assertion. No rate of convergence of the fixed-modulus estimates was used.

## 3. Logical pathwidth and arbitrary demands

In the same setting \(\operatorname{pw}(J)=o(n)\). To see this, fix \(\eta>0\). Apply §2 to divide into two groups of order at most \(2n/3\) off the separator, with no intergroup edges. Grouping components is possible by taking a component of order at least a third if one exists, or combining small components up to a third. Recurse only on groups above \(\eta n\), **including in each child its actual parent separator** with all its current edges into that child. The separator count is \(o(n)\). Each anchor losing a star in the child either already had a lost star or is in the parent separator. Thus all nodes processed at any fixed depth have order at least \(\eta n\) and loss count \(o(n)\), and §2 applies with \(\eta c\). Children shrink to at most \(3/4\) of parent order eventually. Inductively only a bounded number of nodes depending on \(\eta\) are needed. Each leaf has order at most \(\eta n+o(n)\).

Order the leaf bags in a depth-first traversal and include every ancestor separator in every descendant leaf bag. The sites carrying any fixed vertex form an interval of bags, starting with its first separation if it ever enters a separator. Every edge stays in some child at each split. This is a path decomposition of bag size at most \(\eta n+o(n)\). Since \(\eta\) was arbitrary, the claim follows. A median bag after assigning any nonnegative vertex demands to their first bags gives a balanced separator for those demands as well.

In particular when logical order is \(O(M)\) and the opening contains a linear fraction of the maximum logical circuit, one can balance the demand on that circuit with \(o(M)\) logical deletions. If the logical order is much larger, an \(o(n)\) separator need not be small on the M scale. No bound on the price volume of the separators or on physical pathwidth is inferred here.

This is a written transfer under the named inputs. The peeling and bag arguments use the deterministic bookkeeping already tested in Pass 599. No finite numerical bound on M is obtained.
