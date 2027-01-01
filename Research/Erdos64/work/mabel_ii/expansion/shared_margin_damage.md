# Uniform order guards for damaged poles and the signed section test

1 January 2027 UTC. Continuation of [the local ordinary slope](shared_margin.md). We specify the uniformity used in the damaged calculation and give the signed distance conclusion with an explicit payment even above the strict comparison range. The proof uses no circumference power exponent. It is conditional on the indicated existing graph-theoretic and finite computational inputs.

## 1. Statement

Let \(N\) be the one-defect minimum, with infinity allowed. Under the local inputs of [the ordinary proof](shared_margin.md#2-the-class-independent-of-n), [damaged steps](../../astra63/damaged_fourport.md) and [larger ends](../../astra63/damaged_ends.md), there are absolute \(\delta>0,K<\infty\) such that for arbitrary distinct terminals in any connected simple dyadic-free graph of order **strictly less than N**,
\[
                        p\ge (2+\delta)d-(K+2)k.                    \tag{1}
\]
Here d and p are the true minimum and maximum terminal lengths, and k is the [site deficit](../../astra63/site_deficit.md) counting losses below two at the terminals and below three elsewhere.

For the second result also use the [terminal count](../../astra63/linear_terminal_unbounded.md), [unit-pair through-core bound](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), and [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) with their dependencies. In a connected simple dyadic-free graph of **any order** w, let z count sites below degree three. For the true simple terminal length set A put
\[
 u=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-a),\quad
 E=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-2a),\quad
 R=1+\lceil\log_2(1+u/d)\rceil,\qquad
 T=R+\lfloor w/N\rfloor .
\]
Use \(w/N=0\) at infinity. Then for absolute \(c,C>0\)
\[
            \boxed{ E\ \ge\ c d-C\{z+\sqrt{wT}\}. }                  \tag{2}
\]
Moreover for sufficiently small fixed \(\rho>0\), if \(E\le\rho d,\ z+T\le\rho d\), then **every** shortest path has a family of \(\Omega(d)\) pairwise vertex-disjoint physical paths starting on it with no internal visit to it and with displacement \(\Omega(d/T)\) in the distance from the first terminal. When \(w\le2N\) we have \(T\le3R\), exactly the order range needed in [true nested §1](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison).

## 2. Uniformity of the damaged induction

For (1) take the following class of graphs, with no parameter N. All their physical subgraphs satisfy items 1–3 of [the ordinary proof](shared_margin.md#2-the-class-independent-of-n) wherever the corresponding hypotheses hold, including the explicit crossing comparison (W). This includes applications inside ordered intervals whose open parts are ordinary even if the surrounding graph has other low sites. Use the order budget of the current graph for the phase comparisons. Every literal full block passes \(\mathcal A_M\) there, using **its own** order and the same absolute catalog bound M. Also use the [two- and three-contact spare comparisons](../../astra63/two_spare_detour.md#debiting-the-spares) on the corresponding physical pieces with j internal bivalents, with loss \(\lfloor3j/2\rfloor\) from the ordinary estimates \(2m-1\) for a two-contact maximum and \(2D\) for any two of the three proper maxima. The latter estimates use the stipulated topology and incidence conditions, with the physical two-contact completion where required. These numerical comparisons have no free asymptotic coefficient. Subgraph restriction preserves the class. Every actual graph below N in (1) qualifies by the stated finite inputs. The proof of (1) below is for this class.

Here are the cutoff checks for the two limiting steps of [damaged margin](../../astra63/damaged_margin.md).

* For a disjoint interval with four-price scale \(A\to\infty\) and \(j=o(A)\) losses, the tests in [damaged four-port items 1–4](../../astra63/damaged_fourport.md#the-route-length-estimates-at-sublinear-damage) take place inside the interval. Every private or three-contact loss is \(O(1+j)\), the untreated interior sites of an untouched interval are \(o(A)\), and (W) has error \(O(1+j+\log(2+A))\) on the \(O(A)\) labels and lengths. All costs divided by A therefore have the same limiting rules. In particular the damaged sites of a single large component are counted inside (W), without removing that whole component. The chart and rigid-leg argument uses the physical extensions and one-deletion conditions there. Thus the exclusion of a sequence with normalized gain tending to zero is on this class. The bounded integer and exact-step exclusions are needed only on unmarked intervals. This gives \(\mathcal E\ge c_0 A-C_0 j\) for the actual transfer at fixed absolute constants. Indeed failure on \(j/A\) arbitrarily small and A arbitrarily large would contradict the preceding exclusion. In the complementary range with \(j>0\), \(A=O(j)\) absorbs the loss using raw nondecrease. The same checks with D in place of A apply to the three limiting active cases and the corrected error \(\widehat{\mathcal E}=\mathcal E+6j\) there. A damaged rung can be skipped with the stated two-unit loss. Break every exact string there. Thus the corrected potential estimate of [damaged margin](../../astra63/damaged_margin.md#corrected-transfer) uses constants independent of every order cutoff.
* At an [initial larger end](../../astra63/damaged_ends.md), assumptions (a) and (b) concern proper private pieces. The latter uses the **uniform** ordinary slope of the class. In the proof of (d), the parameters tending to their extremes are \(\delta\downarrow0,\ K\to\infty\), and the normalization scale there tends to infinity. They are independent of the graph order. The complementary orders and contact comparisons are in the current end. On the final rigid leg, in the positive arm-ratio case every arm is damaged by (b), so there are at most as many marks as damaged sites. Otherwise protect the original terminal as well as the unused exit. Each resulting crossing test uses (W) on the retained component with at least two exterior labels, lengths and labels bounded by a constant times the scale there and loss count of smaller order. The touched route portions that are held fixed are the physical chart legs there. Thus no added large terminal, arbitrary comparison order, or gauge enters the limiting contradiction. The shared larger end uses only the stated private bounds, two-fans and convex combination at \(\delta\le .05\). In particular the fixed constants in (c) are uniform for all sufficiently small positive \(\delta\) and sufficiently large K on the indicated inductive inputs. If that simultaneous choice failed, choosing successively smaller upper thresholds on \(\delta\), larger lower thresholds on K and weaker constants in (d) gives exactly the denial sequence there.

For clarity let \(\epsilon\) be the uniform ordinary slope. Take \(\delta\le\min(.05,\epsilon/6)\) so that every undamaged nonbridge block satisfies \(p-(2+\delta)d\ge5/2\), by interpolation with the additive bound 3. For (b) use the fixed slope increment \(\eta_0=\min(.05,\epsilon/6)\) regardless of further decreases of \(\delta\). A nonbare chain with \(a\ge1\) undamaged nonbridge blocks has excess at least \(5a/2-(1+\eta_0)(a+1)\) at that increment, so the fixed loss two suffices including the bare case.

Minimize a 2-connected violation of \(p-(2+\delta)d\ge-Kj\) in the class, by order then size, with j bivalents off the two prescribed ends. We have \(j\ge1\). Any proper private piece with \(j'\) internal losses has
\[
             B+1-(2+\delta)m\ge -(K+4)j'-\delta ,
\]
with the stronger bound \(-(K+4)j'\) for positive \(j'\), and at least one for an undamaged nonbare piece. These are the direct bridge count of [damaged margin (1)](../../astra63/damaged_margin.md) and the induction on the smaller nonbridge blocks. The private pieces have actual chain ends and open stars. An arm deletion in the larger-mark pruning belongs to the same class. In particular size minimization there is licensed, even if the deletion removed no vertex.

The disconnected terminal deletion, common marks and two-chart cases use the four **distinct arm** charges of [the core calculation](../../astra63/damaged_margin.md#cases-outside-the-disjoint-mark-chain). Their sums are at most \((K+4)j+8\) against the two upper tests subtracting \(2Kj\). A component chosen after disconnected terminal deletion has at most \(j/2\) internal losses. The remaining chain uses the two preceding uniform step and larger-end estimates. The propagated lower bound after multiplying the potential by \(\alpha>0\) and the actual clean/unrestricted join give
\[
  2(p-(2+\delta)d)\ge
   -(1.2+C_1\alpha)K(j_L+j_R)-(K+C_1)j_1-C_1j_0-C_1 .
\]
This is the [join in the cited induction](../../astra63/damaged_margin.md#joining-and-arbitrary-connected-graphs). The counts for the end interiors, private mover interiors and listed step interiors sum to at most j. Choose \(\alpha\) sufficiently small, including \(C_1\alpha\le .3\) with the pre-absorption constants of that argument, then decrease \(\delta\) below the resulting positive potential gain. Choose K sufficiently large compared with all remaining constants. The lower bound is then at least \(-2Kj\), a contradiction. All choices were made without reference to N. For connected graphs the same chain-of-blocks argument as there charges new deficiencies at a joint to distinct low sites in deleted hanging branches. This proves (1).

## 3. Disjoint sections with actual order debits

Here are details of the signed charge including its dependence on the number of oversized tests. The underlying [geodesic construction](../../astra63/signed_escape_without_width.md#2-costing-independent-geodesic-sections) uses no path-packing exponent.

Fix a shortest terminal path P in the order-w graph. Consider disjoint connected sections \(F_i\) meeting P precisely in consecutive nontrivial subpaths, including the edges there. Each section's own distance \(d_i\) equals its arc length. Arbitrary choices of simple replacements combine to **one simple path**, using the unchanged portions of P. Denote their low counts by \(z_i\). Suppose
\[
 \sum d_i\ge(1-\eta)d,\qquad
 \max d_i\le d/(BT),\qquad
 \sum(1+z_i)\le\eta d.                                               \tag{3}
\]
We show that these conditions force \(E>\rho d\) at suitable constants.

Keep every section of order at least N fixed on its original path. They number at most \(\lfloor w/N\rfloor\) and cost at most \(d/B\). Every menu estimate below is on a remaining section of order strictly below N. Next keep fixed every section with \(d_i\le J(1+z_i)\). This costs at most \(J\eta d\). Taking J sufficiently large once, all further sections have true maxima and menus satisfying
\[
       p_i\ge(2+\gamma)d_i,\qquad
       |A_i|-1\ge a p_i,\qquad A_i\text{ contains a unit pair},
\]
for absolute \(0<\gamma\le1/8,\ 0<a\le1\). For example take \(\gamma\le\delta/2\) using \(k_i\le3 z_i\) in (1), and \(J>6(K+2)/\delta\). Increase J for the two cited count and unit bounds. The count \(p_i\le C(|A_i|+z_i)\) permits \(a=1/(2C)\) if \(J>2C\). The core of the section has at least \(d_i+1\) vertices, and the two extra marks for its ends cost at most two in the unit-pair test. Those two inputs remain independent dependencies.

For any nonempty sublist of these menus put \(W=\sum(p_i-d_i)\), \(P_*=\max p_i\). Translate each menu to minimum zero. Its gcd is one, and the sum of the cardinalities minus one apiece is at least \(aW\). Uneven interpolation gives an interval missing at most \(C_2 P_*\) at each end, with \(C_2=1+12/a\), provided this is nonempty. If \(E\le\rho d\) this forces
\[
                    W\le (1+\rho)d+3C_2P_* .                       \tag{4}
\]
Indeed a violation makes the interval nonempty and gives excess greater than \(\rho d\) after the d fixed edges are restored in the translated accounting.

Choose \(\kappa=\gamma/(24C_2)\) and \(\rho\le\gamma/8\). There are at most \(C_3 R\) of these sections with \(p_i>\kappa d\), for \(C_3\) depending only on \(a,\kappa\). To spell out the [width argument](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent), write \(u'=\max(1,u)\). Up to \(4u'\) use doubling classes \((\lambda,2\lambda]\) starting with \(\lambda=\kappa d\). Each class has at most \(4/\kappa+12C_2\) members by (4), and there are \(O_\kappa(R)\) classes. Above \(4u'\) form disjoint pairs. From the first menu choose all prices in a best bin of \(4u'\) consecutive integers. Its prices in \([1,p_i]\) occupy at most \(p_i/(2u')\) bins, so the chosen bin has at least \(2au'\) prices. Use the unit pair of the second menu. Their sum has diameter at most \(4u'\), has a unit pair and has excess cardinality at least \(2au'\). For m such pairs the width sum is between \(2au'm\) and \(4u'm\), and uneven interpolation loses at most \((96/a+1)u'\) at each end. If \(2am>1+2(96/a+1)\) this gives an interval wider than u in the root, impossible. This proves the bound with no estimate on \(p_i/u'\).

Take
\[
    \eta=\gamma/(64(J+1)),\qquad
    B\ge64(C_3+1)/\gamma .
\]
The total P length left unchanged, including uncovered edges, oversized tests, short sections and the sections with \(p_i>\kappa d\), is at most
\[
                    ((J+1)\eta+(C_3+1)/B)d\le\gamma d/16 .
\]
The remaining menus therefore have \(W\ge(1+\gamma)(1-\gamma/16)d\) and \(P_*\le\kappa d\), contradicting (4). This proves the claimed obstruction.

## 4. Bands and displacement

Decrease \(\rho\) if necessary so \(\rho\le\eta/(10^4(B+1))\). Suppose \(E\le\rho d,\ z+T\le\rho d\). Put \(h=\lceil4BT\rceil\) and \(r=\lfloor\eta d/(100h)\rfloor\), so \(h\le\eta d/2000\) and \(r\ge\eta d/(200h)\). Partition the \(d+1\) heights of P into h consecutive bands of nearly equal cardinality. Each section length is nonzero and at most \(d/(BT)\). In each band use all vertices of those heights, where height is actual distance from the first terminal. Between P sites at least r from the band ends and all vertices on the end levels take a maximum vertex-disjoint path family and a minimum vertex cut, of size \(m_i\) by finite Menger with unit capacity including the ends.

Retain the components outside the cut meeting surviving source vertices, restore all their cut neighbors, append the whole P section, and take the induced graph there. This is connected. All retained sites except possibly the cut and the P margins have full original stars, since none of the chosen open components reaches an end level and height is 1-Lipschitz. The tests are disjoint across bands. Their uncovered length is \(h-1\), and their total cost in (3) is at most
\[
                       z+\sum m_i+2hr+3h .
\]
Thus \(\sum m_i\ge\eta d/2\) by (3). At least half of the disjoint paths together have individually at most \(16/\eta\) visits to P, since the total number of visits is at most \(d+1\). Split each of these paths at all its P visits. Its displacement is at least r in absolute value, so some individual piece starting on P has displacement at least \(\eta r/16\). Selecting one such piece per path gives the promised \(\Omega(d)\) disjoint paths of displacement \(\Omega(d/T)\). In particular \(w\gg d^2/T\).

When \(z+T>\rho d\), \(T=O(w)\) since \(u\le w\), so \(d=O(z+\sqrt{wT})\). Combining these cases with \(E\ge-d\) proves (2). The argument pays \(w/N\) only by counting discarded disjoint sections at their actual order. It makes no strict-order inference about the whole graph, a comparison graph at order N, or a graph after a large vertex deletion.

The remaining independent inputs include the actual geometry of the indicated transport proofs, terminal counting and the through-core unit test. This calculation does not by itself make path-packing power exponents uniform.

[Finite arithmetic and geometry controls](shared_margin_damage_check.py) and [receipt](shared_margin_damage_check.txt) check 5,586 bridge charge arrangements, 4,050 parameter rows, and the actual order and degree accounting on 1,765 induced bands in 400 layered fixtures. For 319 small bands the minimum vertex cut, allowing endpoints, was checked against all smaller subsets. Synthetic graph checks concern the assembly only.
