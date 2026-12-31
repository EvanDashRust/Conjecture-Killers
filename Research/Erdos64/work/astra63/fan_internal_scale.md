# A large fan forces many internally large logical circuits

31 December 2026 UTC. This applies on the scale of a **single** actual path to which many ordinary slots are incident. There is no limit on how the largest slot price compares with the path length or on the number of dyadic price scales. We charge a logical circuit *inside each selected slot*. We do not charge a common circuit using all the slots.

## 1. Statement

Work with finite simple dyadic-free graphs strictly below the one-defect minimum N. Along a physical path of length at most \(C n\), \(n\to\infty\), at distinct sites take private nonbare arms to one actual site y off the path. Each arm is a genuine serial sum of ordinary raws with true unit and identification joins, including its leads, with at most one more unit than the number of raw terms. Its open support meets neither the rail nor the other arms. Use the entire true maximum p of each arm and let D count the most bare steps on a marker-free logical circuit **within the raw derivations of that arm alone**, increased to three.

For any fixed \(\eta,\alpha>0\), some \(\delta>0\) suffices so that, eventually, fewer than \(\alpha n\) arms have
\[
                            p\ge\eta n,\qquad D<\delta n .        \tag{1}
\]
In particular a linear list of arms of maximum at least \(\eta n\) costs \(\Omega(n^2)\) physical vertices and \(\Omega(n^2)\) in summed *internal* bare circumferences. This does not require the arms to be marked failures. The first of these volume bounds alone would of course follow by taking the longest passages.

We give the scale estimates in detail, since the shift by the minimum of a long serial list cannot be discarded in a prefix calculation.

## 2. A serial inequality

Write a for the arm minimum and w for its longest consecutive width. With absolute positive \(\gamma\) and C' we have
\[
                    w\ge(1+\gamma)a-C'D,\qquad
                    \text{largest price gap}\le C'D.          \tag{2}
\]
Indeed write \(a=u+\sum a_j,\ p=u+\sum q_j\) for raw minima and maxima with u true units. [Linear minimum pricing](cardinality_prices.md) on those derivations and [switching at minima](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima) give \(a_j\le C_0D\) and all raw gaps at most \(C_0D\). This switching step uses no V test. In a sum change one raw at a time through its ordered menu, proving the gap assertion.

Fix a large absolute integer A. On terms of maximum \(q_j\le AD\), [uneven addition](uneven_sumsets.md) gives width at least
\[
            \sum (q_j-a_j)-O(AD)
                     \ \ge\ (1+\gamma)\sum(a_j+1)-O(AD).
\]
This uses linear excess cardinality, a unit pair, and \(q_j-2a_j\ge 2+\gamma q_j\) from [the charged raw margin](bare_count_prices.md#1-statement-and-charging-convention), decreasing \(\gamma\) if needed. The inequality remains true with an empty list, using width zero.

Pair up the other terms. On the first member of a pair choose an interval of AD consecutive integers containing at least \(c_1 AD\) prices, by averaging and [linear counting](linear_terminal_unbounded.md#1-statement). Here \(c_1>0\) is absolute, since \(q_j>AD\). On the second take one unit pair. The pair sum has gcd one after translation, diameter at most AD and excess cardinality at least \(c_1 AD\). Thus for h such pairs their full sum has width at least \(c_1 hAD-O(AD)\), again by uneven addition. Choose A with \(c_1 A\ge 2(1+\gamma)(C_0+1)\). This pays \((1+\gamma)(a_j+1)\) for every large term, allowing \(O(D)\) for one unpaired term. Add the two interval widths using disjoint terms. Since \(u\le 1+\#\{j\}\), this proves (2).

We also have the local maximum bound
\[
                     p\le C_2(w+D\log^{C_2}(2D)).             \tag{3}
\]
First, each raw with maximum at most w belongs to a list of summed maxima \(O(w)\) and there are only boundedly many other raws by [the independent list test](width_rank_budget.md#1-bounded-rank-along-a-descent). Units together cost \(O(w+1)\). At each of the boundedly many remaining raw roots, take its maximizing logical path. Its bare steps cost \(O(D+w)\) by [the unqualified-root length bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw), since its logical circumference is at most \(O(D)\) and its own width at most w. The latter follows by independent insertion in the original list. The smaller nonbare slot maxima on that path, at most w individually, cost \(O(w)\) together, and only boundedly many can exceed w by the same test. Every such slot lies on a marker-free logical circuit of this opening, including the two alternatives together at a parallel node. Thus each has maximum \(O(D\log^{C_3}(2D))\) by [near-linear circuit prices](nearly_linear_prices.md#parameters-and-conclusion) on this raw's own derivation. This gives (3) without an assumption about the external price of the original serial sum.

## 3. Wide arms and small gaps

Suppose on the contrary that a linear list has \(p\ge\eta n\) and \(D=o(n)\) uniformly. This formulation suffices by diagonally choosing a contrary subsequence in (1). There can be only \(o(n)\) arms of width at least any fixed \(\epsilon n>0\). Otherwise choose two such i,j with rail gap \(s=o(n)\). By (2) both menus have maximum gap \(o(n)\) and
\[
                             w_i+w_j\ge(1+\gamma)(a_i+a_j)-o(n).
\]
Fix a maximum-width interval \([l_i,l_i+w_i]\) in i. Adding the whole menu of j fills the hull by the gap bound. Translate by the true rail gap s. All these lengths are simple cycles, so the upper endpoint must be less than twice the lower. Since \(l_i\le p_i-w_i\), this gives
\[
                        2w_i\le p_i-p_j+2a_j+s.
\]
Interchange i,j and add. We get \(w_i+w_j\le a_i+a_j+s\), impossible by (2) and the width threshold. This used no comparison of the two maxima.

Outside a further \(o(n)\) omissions, therefore, \(D+w=o(n)\) uniformly. By (3) the largest p on this list satisfies \(p\log(2p)=o(n^2)\). At \(T=\lfloor\eta n\rfloor\) [the width-prefix theorem](width_prefix_half.md#1-statement) supplies at least \(T/2-o(T)\) actual prices through T for each arm, using the internal logical circumference \(O(D)\). Take these prefixes as the tested menus, shrinking each endpoint to its greatest occupied price. These endpoints are between \(T/3\) and T, and each menu has at least half its own endpoint in entries up to \(o(T)\).

Use [the qualitative three-reflection estimate](half_prefix_exclusion.md#2-preparations-and-a-single-scale). Its only pair test is precisely the dyadic exclusion on the two arms plus their actual path gap. Only boundedly many dyadic classes of endpoint maxima are involved, and in each class boundedly many rail intervals of the corresponding length suffice. Each contributes \(o(n)\) starts. This contradicts a linear list, proving §1.

## 4. Use on separate short rails at a repeated receiver

For example take \(\Omega(M)\) private components W off a marked linkage with one specified receiving vertex y. Suppose in each there is one actual proper passage of length \(O(d_W)\) with at least \(\eta d_W\) different internal sites each having a direct logical slot to y of maximum at least \(\eta d_W\), with \(d_W\to\infty\) uniformly. Require the passage to miss y and to avoid the open parts of these slots, and the passage to be disjoint off its ends from the other components. Apply §1 with \(\alpha=\eta/2\) separately in each W. Its asymptotic assertion is uniform by selecting any contrary sequence of single rails.

It follows that the total number of physical sites in the open parts of just these direct slots is \(\Omega(\sum_W d_W^2)\), now witnessed by bare logical circuits at those internal scales. Indeed even excluding both terminal sites costs at most two vertices of a witness per arm, and the open parts are private. A bounded set of receiving vertices works by choosing the most common one separately on each rail. The assertion rules out paying those slots solely by many serial pieces or by price growth above a much smaller internal logical circumference.
