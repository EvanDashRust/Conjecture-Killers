# Nearly linear ordinary price counts at every attained scale

2 January 2027 UTC. A shortest-path tree around a group of witnesses can have many overlapping turns. Spacing the **positions on the original path** makes that original path longest in the thinned test, even if it was far from longest in the ambient graph. This gives a direct count of ordinary prices, strengthening the alternative [via differences](radial_local_differences.md). The quantitative ingredients additional to a single protected length are the [fixed-price chord theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) and [ordinary tree count](../../astra63/tree_normalization.md#an-ordinary-terminal-count).

## 1. The finite statement

Take a finite simple graph X with the following one-scale property at an integer r. For every pair at distance r the lengths of simple paths whose open sites lie strictly inside both open balls of radius r include every integer from \((1+\epsilon)r\) through \((2+\mu)r\), for fixed \(0<\mu\le1/2,\ 0<\epsilon<\mu/10\). Take r sufficiently large for the rounding inequalities. Let \(m\ge1000r\) be **any attained length** of a simple path P between fixed distinct terminals. Let A be their actual price set through \(10m\). Then
\[
                  \boxed{|A|-1\gtrsim\frac{m}{r^3\ln(2m)}.}     \tag{1}
\]
In fact one may prescribe a connected open region U with exactly two true exterior neighbors, the two terminals, and take m and A for proper paths through U only. No other order assumption enters the implication from the one-scale property.

We prove a slightly more general assertion on short ears. For \(1\le t\le m\), let W count the number of different internal P positions admitting a P ear of cost at most t different from its span. Require all open sites off P. In the proper case these ears automatically stay inside U except at a possible terminal tip, since their first position is internal to P. Then at \(k=|A|-1\)
\[
                         W\ll t^2\ln(2m) k .                  \tag{2}
\]
No restriction is made on which of the two changes is longer. We can take \(k\ge1\) since otherwise no such ear is possible.

## 2. The number of different private groups

We may suppose \(kt<m/10^{20}\), since otherwise \(W\le m\) suffices. If a list of witnesses at different assigned positions has private open parts, with no repeated directed or undirected edge among the ears, there are at most \(2\cdot10^{18}t k\) of them. Split by actual price p and orientation of the assigned end. In one class take just \(10^{18}k+1\) if possible. Every terminal path using P and these witnesses uses at most \(p(10^{18}k+1)\le m\) new edges, well inside the cap. The [bounded change theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) at one price contradicts that many witnesses, by reversing P in one orientation. In a proper test all paths under consideration stay in U internally except that a direct terminal edge is not allowed. Such an edge is not selected, as every assigned position is internal.

Apply this to all positions using chords, losing at most a factor two from a repeated edge. For the rest choose one witness per position. As in [the disjoint ball argument](radial_local_differences.md#3-intersections-of-witnesses), in the graph off P use the first ordinary vertices of these witnesses with multiplicity. Center at one of them. For some \(1\le j\le4\lceil\log_2(2m)\rceil\) the radius-\((j+1)t\) count is at most twice the radius-\((j-1)t\) count. Keep the latter witnesses. Discard all others meeting the radius-jt ball in their open portions and delete that ball for subsequent choices. At each step at least half the affected starts are kept, their witnesses stay there internally, and every still available witness remains in the working graph off P.

Use a shortest-path tree in each of these disjoint balls with the actual edges to the assigned positions as leaves. Prune to retain just the needed tree. In particular there are no additional P contacts. A one-site tree is allowed and has only its one designation. The leaf distances in each tree are at most
\[
                     T=10t\lceil\log_2(2m)\rceil+4 .
\]
The number a of trees is \(O(t k)\) by choosing one actual nonexact witness from each disjoint ball in the previous count. Those witnesses are only used for this count. The turns in the trees can be different paths.

## 3. A longest path made by thinning

Take at least a fraction \(1/(T+1)\) of all designated positions at mutual coordinate separations above T, for example one residue class. Prune every tree to its remaining designations, dropping any unused trees. Retain just P with these pruned trees. Crucially the separation is imposed **across all trees**, including between leaves of different trees.

Any simple path between the ends of P in this graph uses some number j of tree turns. A turn starts and ends at different leaves, otherwise stays off P, and costs at most T. Each of its two tips has just one tree incidence. Hence at each of these \(2j\) different positions exactly one P incidence is omitted. At every other internal position either both P edges are used or neither is used. The terminal edges are used since all designated sites are internal. The omitted P edges therefore form j disjoint intervals, each joining two distinct designated sites and each longer than T. Thus no path with even one turn can be as long as P. In particular prices of **all** simple terminal paths in this test are in A.

In each tree take disjoint consecutive triples of its remaining leaves in their P order. Each pair substitution in a triple strictly shortens, since the turn length is at most T and the span exceeds T. Their closed ranges are disjoint within each tree. By [ordinary tree counting](../../astra63/tree_normalization.md#an-ordinary-terminal-count) there are \(O(k)\) triples in all, despite arbitrary interleaving from different trees. At most two other leaves per tree were not counted. Thus before the spacing the number of designations was at most
\[
                          (T+1)(O(k)+2a).
\]
Restoring the factor two at clustering and the \(O(t k)\) chord positions proves (2).

## 4. Activating the other positions

Use \(t=5r\) in (2). If \(W>m/(100t)\) then (1) follows immediately. Otherwise retain all consecutive full r-step windows on P farther in coordinates than t from the W positions and the two ends. At least half of the total length remains, since each forbidden site removes at most \(2t+2r+2\) steps of the fixed grid and the final incomplete window costs less than r.

From a kept site, any walk of at most t steps that returns to P pays the coordinate difference. Otherwise take a simple shortcut and the first portion between consecutive P visits not paying. Its start would be among the W sites and within t coordinates of the starting point. This also excludes an exterior visit in the proper case, by stopping on first arrival at a terminal. Every retained window is an X geodesic. The two strict ball bounds therefore make the substitutions independent, as in [the direct test](radial_local_differences.md#4-applying-one-protected-scale-to-an-arbitrary-path). In particular a meeting between open replacements would give a walk of price strictly below \(2r\) joining two poles of separation at least \(2r\). All prices stay inside \(10m\) and the ordinary price interval from these windows has width at least \(m/4\). This proves (1).

## 5. At a price cap with an arbitrarily large maximum

Use X simple, dyadic-free and 2-connected on \(n\le2N\) sites with z original lows, strict numerical comparison, and [the power restart](restart_power.md#4-physical-implications-and-remaining-gap). The alternative [unweighted inputs](restart_unweighted.md) also suffice. Set
\[
               r=\lceil C_c(1+z+n^c)\rceil
\]
at any fixed \(c>0\), sufficiently large \(C_c\), or use \(r=\lceil C(1+z+\Psi(n))\rceil\) on the [uniform rate inputs](restart_rate.md). At every attained price \(m\ge1000r\), including on one proper two-contact passage, (1) holds. The [ordinary width and unit tests](radial_local_differences.md#5-ordinary-counts-extremes-and-unit-changes) apply too, after increasing the fixed multiplier if necessary.

For an unrestricted pair in X let d be the shortest price. At every integer target \(D\ge C'(d+r)\) below its maximum, there is a price \(m\in[D/4,D]\). Indeed otherwise the adjacent pair straddling that interval violates [the jump bound](radial_jump_gap.md#1-statement). The same holds for a proper pair when it has a true exterior connection of price at most r, by that proof. Thus at **every** such D the same pair has below \(10D\)
\[
                        \gtrsim D/(r^3\ln(2D))
\]
ordinary prices, a unit pair and width \(\gtrsim D\). No term here depends on the ratio of the total terminal maximum to D. At a private 2-connected terminal body one can also use its own order and its own low count, without any exterior connection.

For bounded z and any fixed \(b>0,\ \rho>0\), at all such \(D\ge n^b\) one obtains at least \(D^{1-\rho}\) ordinary prices, by choosing c sufficiently small before the order limit. In the quantitative case the denominator \(r^3\ln(2D)\) is at most another \(\Psi(n)\) with an increased coefficient. These statements supply actual terminal options, with no independent occurrence of a second arm inferred merely from the count.

Run `python -B radial_local_prices_check.py` with NetworkX for [the script](radial_local_prices_check.py) and [receipt](radial_local_prices_check.txt). These check 1,965 actual terminal paths in thinned forests, 6,182 signed reversals, and the associated frame geometry in [the arbitrary slope proof](radial_arbitrary_slope.md). They do not prove the imported ordinary tree comparison.
