# A proportional failure test inside the individual opposing chains

31 December 2026 UTC. [Vivian 622](https://github.com/EvanDashRust/Conjecture-Killers/blob/8017a864/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-622.md) forces a linear number of disjoint raw failures of the interval test V. We strengthen this to a fixed loss in the **ratio of interval endpoints**, on raw bodies of uniformly diverging maximum. A positive fraction of the cap's entire minimum must be paid in those failures, with the joins accounted for. We also measure the minimum against the global price ratio. This use of [half-prefix exclusion](half_prefix_exclusion.md) needs its analytic dependencies.

## 1. Statement

Use a denial sequence \(R/K\to\infty\) on ordinary derivations strictly below N and the actual branch from [half branch](half_branch.md), with \(n=\Theta(R)\) plain positions in one common descent and total interruption bill \(O(K)\). Here K uses actual minimum circuit prices, R actual maxima. Let \(A_i\) be the whole opposing menu at i, including the two leads when not a unit. Write \(d_i,p_i\) for its extreme prices. V on a raw means the existence of an integer interval \([a,2a+1]\) of through prices.

For any fixed positive fraction \(\delta\) we may retain all but \(\delta n\) of the plain positions, with positive constants \(c,\epsilon\) depending only on the allowed loss and on the absolute upstream constants. On the retained family we have
\[
                        c R/K\le d_i\le p_i=O_\delta(K).       \tag{1}
\]
Every retained opposing menu is a nonunit and satisfies
\[
              b\le (2-\epsilon)a
                  \quad\text{for every }[a,b]\subseteq A_i.   \tag{2}
\]
The inequalities are for integer intervals, including singletons. The same family can have [the unique certified price](https://github.com/EvanDashRust/Conjecture-Killers/blob/8017a864/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-622.md), using Vivian's independent image argument, though that property is unnecessary here.

Decompose each opposing chain into its actual raw bodies \(X_j\) and unit joins. For some uniform \(0<\eta<1/4\), select within each chain a list of these raw bodies with the following properties. Denote by \(q_j,e_j\) the **maximum and minimum prices** within the raw, before adding any leads or unit join.
\[
\begin{split}
       &\min_{\rm selected} q_j\longrightarrow\infty
                            \quad\text{uniformly},\\
       &\sum_{j\ \rm selected}(e_j+1)\ge c d_i,                \tag{3}\\
       &b-(2-\eta)a<1-\eta(e_j+1)
                  \quad\text{for every } [a,b]\subseteq X_j
                     \text{ and every selected }j.            \tag{4}
\end{split}
\]
We use \(X_j\) also for its raw through menu. The constant c may be decreased. In particular every selected body fails V, even after weakening the required upper endpoint to the ceiling of \((2-\eta)a+1\). At sufficiently large starts, (4) forces a ratio strictly below two by a fixed amount. The minimum of an individual selected raw is **not** asserted to diverge.

Selecting just one per chain gives \(\Omega(R)\) pairwise vertex-disjoint actual raw failures with diverging order. Even within a chain shared joints can be avoided at a factor of two in (3), by choosing the higher-weight index parity. Thus we can keep a vertex-disjoint family with total \(e_j+1\) at least \(c'R^2/K\), and total \(q_j\) and order both \(\omega(R^2/K)\).

## 2. A maximum length for an uninterrupted run

Every uninterrupted run in this row has \(O(K)\) plain steps. Indeed suppose one has h steps with \(h/K\to\infty\). Their positions are consecutive on the lattice of step two and the full original cap data are present. Do **not** remove the globally exceptional positions in this test.

For each fixed positive \(\alpha\), just \(o(h)\) of the caps there can have maximum at least \(\alpha h\). Truncate every such cap at \(\lfloor\alpha h\rfloor\). Its prefix contains at least \(\alpha h/2-o(h)\) entries by [unclipped windows](unclipped_windows.md) on the proper slot, and its actual last occupied price is \(\alpha h-o(h)\) by the run input or the same window bound. The [one-scale three-reflection proof](half_prefix_exclusion.md#2-preparations-and-a-single-scale) applies on a bounded number of height and position windows, giving the claim. Equivalently, in that proof use a sufficiently small fixed deficit fraction first and then let it decrease. The forward test uses actual independent choices on the given run.

On all remaining sites a direct unit or a power at most \(\alpha h\) is available. The [aligned inequality](mixed_aligned.md#counting-lemma) with U and E gives \(h\le o(h)+16\alpha h+O(1)\), impossible at \(\alpha=1/100\). This proves the length bound, without a power saving in h as a function of K.

## 3. The minimum and the prefix

Apply the joint threshold assertion of [square-root runs](square_root_runs.md#1-setting-and-conclusions) with \(Y=C K\) from §2. For any \(V=o(n/K)\) at most \(o(n)\) of the positions have \(d_i\le V\). Thus after any fixed positive fractional loss \(d_i\ge c n/K\) uniformly. Otherwise take contrary sequences with the ratio of d to \(n/K\) tending to zero and positive density of violations. In particular the minima tend to infinity, including the **even** minima.

Use [the simultaneous prefix estimate](half_prefix_exclusion.md#1-statement) on this row after the usual vanishing cap cutoff loss. For some fixed \(\rho>0,J\), after another allowed fixed fractional loss, all prefixes through \(b\ge J\) at retained sites have count below \((1/2-\rho)b\). We have \(d_i\ge J\) eventually. Thus \(p_i=O_\delta(K)\) by the full half estimate at higher prices. For any actual interval \([a,b]\) in the menu we have
\[
             b-a+1 < (1/2-\rho)b ,
\]
so \(b< a/(1/2+\rho)\). This proves (1)–(2), with \(\epsilon=2-1/(1/2+\rho)>0\). In particular a single fixed cap price cannot serve as an exception to the negative signed bound.

## 4. Paying for raw failures even when the number of blocks grows

Write \(F(B)=\max_{[a,b]\subseteq B}(b-(2-\eta)a)\) for actual integer intervals, taking \(\eta<\min(1/4,\epsilon/4)\). For one cap write \(d=d_i\) and
\[
                           A_i=u+\sum_{j=1}^k X_j.
\]
Here \(u\le k+3\), even allowing the two outer leads in addition to the chain's bridges. The interior of the opposing branch has two bivalent contacts and all other sites full. The [ordinary chain argument](general_pole_geometry.md#physical-bodies-and-decomposition) gives this decomposition, with no edge charged at a mere identification. We have \(d=u+\sum e_j\) and \(F(A_i)\le-(\epsilon-\eta)d\) by (2).

Fix a large integer J' and group **all** raws of maximum at most J' together, calling their number l. On this one group
\[
                     F\Big(\sum_{\rm small}X_j\Big)
                                      \ \ge\ l-O_{J'}(1).      \tag{5}
\]
Indeed the [two-unit margin](bare_count_prices.md#1-statement-and-charging-convention) gives \(q_j-2e_j\ge2+\gamma q_j\) with fixed positive \(\gamma\). The combined menu has a full interval losing only \(O_{J'}(1)\) at each end by [uneven interpolation](uneven_sumsets.md) using the individual unit pairs, positive diameters and bounded maxima. If the trimmed interval is empty the sum of diameters is bounded in terms of J' and l is bounded as well, so the minimum singleton suffices. For the empty group interpret the cost as zero.

For a remaining term satisfying (4), charge the price \(e_j+1\) and take its minimum singleton. This gives
\[
             F(X_j)\ge -(1-\eta)e_j
                            \ge (1-\eta)-\eta e_j-(e_j+1).
\]
For a remaining term failing (4), use the witnessing interval giving \(F(X_j)\ge(1-\eta)-\eta e_j\). All these choices and (5) add on the actual chain. Let I be the charged list. Paying also u gives
\[
   -(\epsilon-\eta)d\ \ge\ F(A_i)
              \ \ge\ -\eta d-\sum_{j\in I}(e_j+1)-O_{J'}(1).
\]
Thus the charge is at least \((\epsilon-2\eta)d-O_{J'}(1)\). This is uniform on every retained cap. Since their minima tend uniformly to infinity, choose \(J'\to\infty\) slowly enough that the constant is negligible. This proves (3)–(4).

Finally the open opposing branches on a single descent are mutually disjoint and raw blocks of one chain intersect only at consecutive joints. Within each retained parity all their vertices are distinct. Summing (3) across the caps and using (1) pays the claimed total. The ratio \(q_j/(e_j+1)\) tends uniformly to infinity by [detour divergence](physical_detour_diverges.md) and the diverging price cutoff. Each raw uses at least \(q_j+1\) sites. This gives the two diverging volume estimates.

This result does not imply that a selected raw occurrence has a large **relative** share of the order of its cap. Nor may the minimum of the selected raw be equated with the minimum of the cap. A first raw failing V could still have bounded order, and these larger failures could contain copies of it. The [finite controls](check_proportional_failures.py) and [receipt](check_proportional_failures.txt) address interval addition, the charging inequality and the disjoint selection only.
