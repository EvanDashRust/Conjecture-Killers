# Bounded relative gaps give linear loss in a marked logical graph

This is the termination argument for a search on **partial** graphs. In contrast to the [maximum-circumference argument](recursive_width_bound.md), no input comparison with the largest circumference of a whole derivation is needed. Even the total number of damaged sites can be much larger than every individual circumference.

## Statement and comparison licenses

Use finite simple logical graphs of maximum degree at most a fixed \(\Delta\), and the [one-defect minimum](terminal_comparison.md) N. Mark z sites. Every nonempty unmarked set leaving at least three sites outside has at least three distinct outside neighbors. Unmarked degrees are at least three. Each edge has a nonempty finite menu of positive integers with minimum d and maximum p. Require the following.

* An edge is bare with menu \(\{1\}\), or offers a chosen interval \([l,2l+1]\). Set \(l=1\) on bare edges. Every independent sum on a simple logical cycle misses all powers of two at least four.
* For fixed \(R\ge1,\ 0<\gamma\le1\), successive prices satisfy \(x'-x\le Rx\), and
  \[
                        p-2d\ge\gamma p-(1+\gamma).
  \]
* Real edges have their complete [private realizations](general_pole_geometry.md#physical-bodies-and-decomposition), with at least one incidence at each endpoint and full internal stars. Bare edges are real. Restoring all real edges together, on **all** the logical sites, gives a finite simple dyadic-free graph of order strictly below N. The interiors are disjoint and private, and the menus on real edges are their exact through prices.

With every edge real there is a constant \(C=C(\Delta,R,\gamma)\) such that
\[
                                n\le C(1+z).                    \tag{1}
\]
The same conclusion holds if some edges only have numerical menus and the **minimum p on these edges is sufficiently large** as a function of the same data. More precisely there are C and a threshold P such that requiring \(p>P\) on every numerical edge suffices. For a real slot in the bounded-gap branch the inequality with some common positive \(\gamma\) follows from [charged margin](first_body_pressure.md#a-simultaneous-small-term-allowance). The numerical extension is useful for truncating a search. It supplies no comparison on graphs using an artificial edge.

This is a written theorem using the earlier results cited below, including the [bare comparison](embedded_loss.md), [damaged comparison](damaged_margin.md) with its [review](damaged_review.md), and their computational dependencies. The constants here need not be calculated to use the termination argument.

## Optimize many rims at once

Otherwise take \(n\to\infty,\ z=o(n)\) with every numerical maximum tending uniformly to infinity. Pad the marks to at least three. Use the [sparse-damage incidence conclusion](polynomial_groups.md#consequences-for-sparse-damage) and [existence of a cycle packing](logical_fans.md#existence-and-scope). Both use only the weak intervals, logical degrees, neighbor condition and bare comparisons. For every fixed large L we can pass to a subsequence with linearly many sites covered by disjoint cycles of at least L sites. Thus along a diagonal, \(L\to\infty\) slowly enough that such packings cover a number of sites tending to infinity and dominating z by a factor tending to infinity.

Give each edge score \(\min(p,T)\), where \(T=\lfloor L^{1/4}\rfloor\). Maximize total score S over vertex-disjoint simple cycles each of score at least L. **No parity test** is imposed. Let A be the union of the chosen rims, \(m=|A|\), q their number. Then \(S\to\infty,\ z=o(S)\).

For a rim of j sites, \(j\ge L/T\). By the [bounded-gap circuit calculation](bounded_gap_singleton.md#only-logarithmically-many-unabsorbed-true-maxima-on-a-route), outside \(O_R(\log(2j))\) exceptions the sum of the p's is at most \(((1+\gamma)j+2)/\gamma\). The calculation uses only independent sums, gaps, weak intervals and the displayed price inequality, so applies also to the numerical menus. The exception score per rim is \(O_R(T\log(2j))=o(j)\) uniformly. Hence
\[
                  m\le S=O(m),\quad z=o(m),\quad q=o(m).
\]
Across all rims discard \(o(m)\) exceptional edges, after which the sum of p is \(O(m)\). In particular the uniform oriented rim-site law has a finite limiting mean for the outgoing p in the sense that **the limit random variable** is integrable. For every fixed H its truncation at H has bounded limiting expectation by the same constant. This argument does not require uniform integrability of untruncated finite scores or prices.

## Escape and flags on the common union

The number of vertex-disjoint A-to-A paths with distinct ends, open interiors off A and reaching distance b from A, divided by m, has upper limit going to zero as \(b\to\infty\). Apply [logical fans](logical_fans.md#packing-consequence-at-bounded-degree) with the following details for the varying score.

1. Its construction of linearly many disjoint linked patches in the contrary case uses only \(|A|=m,\ z=o(m)\), the degree and bare hypotheses and the independent weak cycle tests. The comparison of m with S has already been paid.
2. As in [score selection](score_selection.md#remote-excursions-are-sparse), on a patch of at most k edges of score above \(2k\) use the more valuable arc for each pair of tips. It contains a nonbare edge and costs between half and all of the patch score. Otherwise take an arc through a selected edge. After adding the long approaches the three costs satisfy the requisite comparison with a fixed constant.
3. Use the **full** [tripod count](logical_fans.md#the-finite-counting-input), including paths between different rims. For minimum approach length tending to infinity the count is \(o(m)\) by \(q=o(m), S=O(m)\). This is the contradiction.

At fixed \(\eta>0\), use the same [path transversal as for one rim](rim_flags.md#a-finite-piece-on-the-scale-m), with B now all vertices at distance at least a fixed sufficiently large b from A. Delete at most \(2\eta m\) sites, restoring deleted rim vertices with their rim edges only. Mark retained sites losing an incidence, also keeping the initial marks. This costs at most \(2(\Delta+1)\eta m+o(m)\).

Retain A and all simple paths between distinct sites of A. Equivalently add a new center adjacent to A, keep the block containing its star and then drop the center, doing this separately in each surviving component meeting A. Each such component contains a whole rim. The equivalence follows by taking cycles through the center, since in a 2-connected block any two vertices lie on a common cycle. Each dropped branch at one site of the retained part contains a mark strictly away from the attachment, by the original neighbor test applied to the dropped sites. Marking those attachments therefore does not increase the mark count. Components missing A can be discarded outright.

Every retained vertex off A lies on an ear with open interior off A. Neither tip can be a restored site with only rim edges. Thus the ear misses the transversal and the retained region lies within distance b of A in the original graph. Its order is between m and \(D_b m\) for fixed \(D_b\). All unmarked stars persist. Apply [price fragmentation](price_fragmentation.md) with its coefficient of damage independent of the accuracy. For any \(\beta>0\), choose \(\eta\) first so the damage term including the marks themselves costs less than \(\beta m/2\) eventually, then b and then accuracy below \(\beta/(2D_b)\). Flag all final marks and fragmented sites in the original graph. Every clear component meeting a clear site of A is bounded at this level. Indeed it cannot leave the retained region through a missing incidence.

Pass to the joint local limit at a uniform site of A with directed rims, menus, compactified prices and a countable sequence of these flags with budgets decreasing to zero. The [two-level argument](fragment_m.md#the-two-level-use-at-a-line-root) gives at most two ends. Every fixed finite set in the component has at least three outside neighbors almost surely. Original marks disappear at each fixed radius, and the complement size requirement holds eventually. Line-site mass transport and the two-level flag inequality of [rim flags](rim_flags.md#return-the-flags-to-the-original-graph) hold by the same finite sums over **all** m sites. Each flag in a clear component is charged at most once, using all its designated sites in the denominator.

There is positive probability of a nonbare edge somewhere in this law. Otherwise for fixed \(\eta,b\) the retained region contains only \(o(m)\) endpoints of such edges, by local convergence and the bounded b-ball size. Delete these edges and mark their ends. The [bare loss bound](embedded_loss.md) with constant \(A_0\) gives
\(m\le A_0(1+2(\Delta+1)\eta m+o(m))\), impossible on choosing \(\eta\) sufficiently small **before** fixing b. This step will pay for odd bare rims.

## Prices, uniqueness and optimality

For clarity check the chosen lower prices on ears whose two ends can even be on different finite rims. Fix a logical length bound h and take disjoint ears. For \(B\ge h\), split all rims at the exceptions and at one further edge per rim if needed. Greedily partition each residual path into bins, measuring the cost of each step by p, with bin cost at most B. There are \(o(m)+O(m/B)\) bins. Each bin has logical length, chosen lower cost and score at most B.

An ear of lower cost at least \(32B\) within one bin would strictly improve the score, since \(T\ge32B\) eventually and the sum of truncated costs is at least the truncation of the sum. Replacing the intervening arc preserves a simple rim and the score floor. For different bins the [parallel ear estimate](rim_ears.md#parallel-ears-at-two-bins) bounds the number by
\[
                    O((o(m)+m/B)(B^{2/3}+h)).
\]
Its bin-pair bound needs just disjoint bin paths of logical length at most B and disjoint large ears. Its four-point test uses two ears and the internal path of each bin, a simple cycle regardless of which rims the bins came from. Take the upper limit at fixed B and then increase B. Thinning fixed-radius witnesses by bounded degree now gives finite chosen prices on every visible finite ear almost surely. Line-edge prices were already controlled.

Apply [visible line transfer](visible_line_transfer.md#inputs-and-conclusion). Although it states the inputs for a single finite rim, its proof from the limiting hypotheses uses only oriented double rays, joint line-site transport and visibility, finite independent cycle tests, price integrability on the lines, the finite-set condition, ends and flags. Here all designated cycles have lengths tending uniformly to infinity, giving exactly such a system of rays. The cycle tests at finite prices pass by local convergence. No step of that limiting proof requires the finite approximants to join two given rays on a common rim. Thus there is just one visible line P. The one-ended case gives 3-connectivity. In two ends the line is longitudinal and the same cutvertex argument as in [score line closure](score_line_closure.md#the-visible-line-and-its-ends) gives 2-connectivity.

Every edge now has finite p. An edge off P belongs to a finite ear by 2-connectivity, using a two-fan from its subdivision site. Its tips are finitely separated on P. If p were infinite on a visible ear with positive probability, some fixed finite test would bound the span and all p's on the old segment, while the ear score would exceed their sum eventually. More precisely take an integer bound H for that sum on a positive-probability test and require the marked maximum \(p>H\) on one ear edge. This is a fixed test even if every sufficiently large menu entry changes. In the finite graph the test checks the old segment by following the directed rim and excludes **all other designated sites** from the ear interior. A single replacement contradicts maximality. The same finite test at bounded prices gives
\[
                       p(Q)\le p(P[i,j])
\]
for any finite simple path Q between sites i and j on P missing the two exterior tails, including paths revisiting sites inside the segment. There is no eligibility restriction on the new rim.

We may now use the rest of [score line closure](score_line_closure.md). The two-ended exclusion there uses the last inequality to bound connector means, and the finite-components proof uses the same inequality, the positive line speed and the two-level flag estimates. These are statements on this very law. None uses maximum circumference once these inputs have been supplied. The component is one-ended, 3-connected, and every component off P is finite.

## Getting both gains on one finite rim

A finite limiting pattern with finite p everywhere can be required to match all its price maxima and membership bits through those maxima. Eventually every matched edge is real. In particular for any fixed line interval we may restore in full its chords and **all complete** off-line components with every foot in it, checking their full stars. The finite graph consisting of the restored edges and sites is below N. It does not matter that a remote numerical slot could never be restored. Thus [the tile calculation](true_tiles.md#full-components-on-a-finite-line-interval) gives for each k-edge segment
\[
              b-2d\ \ge\ (\delta k-2Kz_k)/(2+\delta),
                      \qquad {\mathbb E}z_k=o(k).
\]
Here d and b are the least and greatest through prices in that retained graph, and \(z_k\) counts line sites losing incidence, with endpoints allowed as extra charges. The expectation follows by truncating the random finite foot spans and using stationarity. The inequality uses the connected damaged margin on a finite real transfer, counting at most three deficit units per loss and absorbing this factor into K.

Use the [unit-switch argument](true_tiles.md#an-interval-to-bridge-the-tested-gaps) first. Positive probability of some nonbare edge, 2-connectivity and finiteness of off-line components give a fixed bounded test for two routes differing by one in a bounded line segment, appearing at a positive fraction of starts in the limit. Extend across all feet of the components used. Fix \(\alpha>0\) so that at least \(2\alpha m\) starts pass in late finite packings. Check the feet against all of A. This test does not require that the original finite rim itself use any nonbare edge.

Take \(c=\delta/(2(2+\delta))\), and then \(0<\epsilon<\alpha c/(4(1+c))\). For some large fixed k a fraction at least \(1-\epsilon/2\) in the limit have gain at least \(ck\), by the last display and Markov's inequality. By bounded exhaustion of the complete components and costs as in [the finite test](true_tiles.md#make-a-bounded-local-test-before-going-back), and then local convergence, at most \(2\epsilon m\) starts fail a fixed such bounded test in the approximants. Use gain \(-k\) on failures by taking the old weak menus, whatever the price of a numerical edge there.

The rims with switch density at least \(\alpha\) have at least \(\alpha m\) sites together. On some such rim the failure fraction is at most \(2\epsilon/\alpha\). Its length j tends to infinity, and its total tested gain is at least
\[
                  kj(c-(1+c)2\epsilon/\alpha)>ckj/2 .
\]
This selection is important even if the limit is a mixture. A positive mean gain and a positive mean switch count by themselves would not suffice.

Use [cyclic tiling and exact closure](true_tiles.md#exact-closure) on this one rim. Omit at most k wrapping starts, then choose a best offset. This preserves gain linear in j. Reserve a fixed number of disjoint unit switches enough to bridge every bounded test difference, dropping intersecting tiles and using the original intervals on leftover fragments. Only bounded gain is lost. The reservations exist by the fixed positive density and the bounded radii. The complete foot test prevents interference between supports. Consecutive replacements can share only their join on the cycle. The reserve gives an integer interval, and adding the remaining old intervals and tested pairs preserves an interval, with upper endpoint more than twice its lower endpoint. These are independent price choices on simple logical cycles with at least three edges for large j. Hence even a sum involving numerical edges violates the independent circuit test. This proves (1) and its stated numerical extension.

The argument supplies neither a numerical detour margin nor a general bound on the degrees of actual atoms. Its effectiveness for a bounded-gap search is treated separately.
