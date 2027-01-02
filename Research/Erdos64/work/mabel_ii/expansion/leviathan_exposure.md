# A uniform growing cutoff for every shortest receiver passage

2 January 2027 UTC. This answers the exposure-rate question of [Vivian 854](https://github.com/EvanDashRust/Conjecture-Killers/blob/81942ede/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-854.md) and gives a direct strengthening of [Pass 855](https://github.com/EvanDashRust/Conjecture-Killers/blob/81942ede/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-855.md). The cutoff can be almost the full shortest price, independent of the width of the exterior interval. The trick is to apply the [linear-span inequality](expander_arm_long.md) **after** dropping the expensive components. All remaining local maxima are bounded even on pairs in a single class of a cheap cut. A simple traversal can use at most d of them, counting repeated visits.

## 1. Uniform statement

Take a simple dyadic-free receiver G with actual ends s,t of true minimum price d and order at most \(2N\), with strict numerical one-defect comparisons. Take any shortest path Q between them. Let z count low sites of G, including the terminals if low. Write E for the greatest \(b-2a\) on an integer interval of s,t prices in G, with \(E_+=\max(0,E)\). For every connected component Z off Q use its distinct true Q contacts. If there are at least two, define
\[
         \kappa_Z=\min_{\text{nontrivial bipartitions of contacts}}
                 \max_{\text{proper passages across the cut}} |P|.
\]
Proper passages have a nonempty open part in Z. Put \(\kappa_Z=0\) for fewer than two contacts. Write \(b_K\) for the number of distinct Q sites with an incidence to some Z with \(\kappa_Z>K\).

At absolute constants \(c_0,c_1>0\), under the local physical inputs of §3, for sufficiently large d and
\[
                    K_*=\left\lfloor \frac{c_0 d}{\ln(2d)}\right\rfloor
\]
one has
\[
                    \boxed{\displaystyle E_++z+b_{K_*}\ge c_1d.}      \tag{1}
\]
The constants do not depend on the maximum price, on the number of contacts, on N or on an exterior bank. In [the genuine bank setting](https://github.com/EvanDashRust/Conjecture-Killers/blob/81942ede/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-852.md), every exterior choice in \([l,u]\) closes every interior passage to one actual simple cycle and \(u-2l\ge0\). Thus \(E\le0\), since a nonnegative excess in G would give a cycle interval reaching twice its bottom. Also \(z\le3\). Therefore **a fixed positive fraction of all Q positions simultaneously see \(\kappa_Z>K_*\)**. This includes bounded-width banks with the stated surplus. It also applies to a fixed exterior path of price \(o(d)\), since in that case \(E_+\le o(d)\).

## 2. Truncate first

Fix \(K\ge2\). If \(\kappa_Z\le K\), every proper passage through Z has length at most \(2K\). For ends on the same side of a minimizing cut take a label on the opposite side, reach the open part of the path through Z up to first hit and use each continuation separately. Both crossing prices are at most K. This is the [ordinary triangle bound](radial_banks.md#1-the-assertion). It also corrects the scope of the suggestion in Pass 854 that the same-class prices could stay arbitrarily large at one fixed cheap cutoff. For nontrivial Z its Q span is at most \(2K\) by geodesicity.

Keep Q and all cheap components with their full edges, obtaining Y. There are no chords since Q is shortest. Y is connected, has the same terminal minimum d, and has at most \(z+b_K\) low sites. Only Q sites can lose an incidence on passing to Y. Every simple s,t path in Y splits at its successive Q visits into at most d sections between distinct contacts. The visits need not be monotone. Each section costs at most \(2K\). Thus
\[
                   d\le M_Y\le 2Kd,\qquad E(Y)\le E.
\]
The latter holds since the menus only shrink. By [linear spans](expander_arm_long.md#1-the-statement) with \(L=1+\ln(M_Y/d)\) and absolute constant a there,
\[
        E_++z+b_K\ge a d\quad\text{or some Q ear has span }
                   \ge a d/(1+\ln(2K)).
\]
The second possibility needs \(2K\ge a d/(1+\ln(2K))\). Take for example \(c_0=\min(1/4,a/10)\) and \(K=K_*\). This excludes it, proving (1).

## 3. Local inputs and a direct proof

We detail a second proof avoiding a full signed-interval estimate or path-packing power. Use the [ordinary damaged margin](shared_margin_damage.md#1-statement) **only (1)**, [ordinary terminal counting](../../astra63/linear_terminal_unbounded.md#1-statement), [the unit test](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). These have their stated fixed local and computational dependencies. All applications on individual physical pieces will be strictly below N.

If no uniform constants in (1) exist, we may take \(d\to\infty,\ K\ge2,\ K\ln(2d)=o(d)\), and \(E_++z+b_K=o(d)\) along denials by letting both constants decrease to zero sufficiently slowly. In Y take disjoint consecutive groups of T edges of Q separated by a single Q edge, stopping before the last incomplete group. Choose \(K=o(T),\ T\ln(2d)=o(d)\). For each group take the connected tile of its path segment and the whole Y components whose Q contacts are confined to the segment. Different tiles are vertex-disjoint. An internal site off Q retains its entire Y star. A Q site in the segment at distance more than \(2K\) from its ends also retains its entire Y star. Thus over the \(O(d/T)\) tiles the total low count is
\[
                      O(z+b_K+Kd/T)=o(d).
\]
They cover \(d-o(d)\) Q steps. Drop the at most two tiles of order reaching N. Drop also those with low count not negligible compared with T, at a tolerance going to zero slowly enough to lose \(o(d)\) more steps. Every retained minimum is exactly T. Their maxima p obey \(T\le p\le2KT\) by successive Q visits.

Use dyadic classes of the p values. There are \(O(\ln(2d))\) classes. Discard those with fewer than j members, for \(j\to\infty\) so slowly that \(jT\ln(2d)=o(d)\). Then, writing \(P=\sum p\) on the final list, one has
\[
                    \max p=o(P),\qquad \sum T=d-o(d).
\]
Each tile has \(p\ge(2+\eta)T\) at some fixed \(\eta>0\) by the first local input, since its degree deficit is at most three per low site. Each gives \(\Omega(p)\) different prices and a unit change by the next two inputs. The original through segment of length T is present for the unit test.

The translated menus have gcd one, summed widths at most P, total excess cardinality \(\Omega(P)\) and largest width \(o(P)\). Uneven addition gives the entire interval from at most \(\sum T+o(P)\) to at least \(P-o(P)\). Restoring the unused Q steps costs \(o(d)\); all concatenations are simple. The resulting signed excess is at least \(\eta P/(2+\eta)-o(P)\), contrary to \(E_+=o(d)\). This proves the uniform assertion with the specified local inputs. In particular the logarithm in the cutoff here comes from the **number of price classes**, with no volume estimate for an individual owner.

## 4. Private starts and integrated cost

Suppose \(E_++z\le c_1d/2\). At every one of at least \(c_1d/2\) positions x choose a proper passage of length above \(K_*\) from x by using the singleton side at x. Thus for every integer \(1\le j\le K_*\), at least
\[
                       \frac{c_1d}{2(4j+1)}
\]
of the selected paths have pairwise vertex-disjoint first j steps including their starts, after selection at this j. In fact a meeting would place the two Q positions at distance at most \(2j\), so greedy spacing suffices. Prefixes are open off Q throughout these steps. The later extensions can still meet. In particular at \(j=K_*\) we have \(\Omega(\ln d)\) such initial paths of length \(\Omega(d/\ln d)\).

For \(\kappa(x)\) the largest cutoff value of any component touching x, using zero for an empty list, (1) implies
\[
                 \sum_{x\in Q}\min(K_*,\kappa(x))
                                 \gtrsim d^2/\ln(2d).
\]
This counts distinct positions at each threshold, not distinct components. A single large, high-arity component can in principle carry all the requests. A bound for the sum of the **minima** of bounded-ratio owners does not by itself bound this sum.

The [local checks](cheap_check.py) include [2,986 actual cut comparisons](cheap_check.txt) testing all-pair maxima against the crossing cost. They address the truncation step independently of the asymptotic inequalities.
