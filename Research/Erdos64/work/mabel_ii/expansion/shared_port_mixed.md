# Overlapping labels at the scale of the internal circumference

2 January 2027 UTC. We remove the large-circumference test for [the weighted incidence separator](shared_port_linear.md), at the expense of a fourth power in the local mark budget. The transfer uses [survival of cheap unit changes](expander_surviving_units.md) **on one physical cycle** for the smaller cells and [the weighted edit](shared_port_weighted.md) in the projected graph for the larger cells. Only a short unit and a single long price, with the same prescribed labels, are needed on a small cell. There is no upper bound on the number of regions meeting at a label.

## 1. Physical statement

Use X, \(U_i,Y_i,Y,V,C,D_0,F\) of [the linear separator](shared_port_linear.md#1-statement). In particular the connected induced private regions are disjoint, with no edges between them. Labels in \(D_0\) cover all edges within Y, and components off \(V\cup C\) see at most one site of \(V-D_0\). Let \(z_i\) count U sites originally low in X, and put
\[
      R=\max_i(1+|Y_i|+z_i),\qquad
      H=R^4+|C|+|D_0|,\qquad m_i=2+\operatorname{circ}(U_i).
\]
Use circumference zero for an acyclic region. Assume the numerical setting \(n\le 2N\), strict comparison below N, subpower ambient bisection, and the inputs of [the proper count](shared_cell_count_global.md), [bounded private lemma](finite_private.md) and [unit survival](expander_surviving_units.md). Assume that for each i having at least two neighbors in F,
* \(U_i\) is 2-connected and \(|U_i|\ge C_*(1+|Y_i|+z_i)\) at a sufficiently large fixed constant,
* every pair of distinct labels in the **whole** \(Y_i\) has distinct feet available in \(U_i\).

No ratio between \(m_i\) and the number of marks is required. The simultaneous weighted bag bound is
\[
 \boxed{\quad \min_{\mathcal T}\max_{B\in\mathcal T}
       \left(|B\cap Y|+\sum_{i\in B}\min(m_i,1+|Y_i|)\right)
                                 \le H n^{o(1)} .\quad}         \tag{1}
\]
The sum uses region names, with tree decompositions of F. In particular the incidence graph has \(1+\operatorname{tw}(F)\le H n^{o(1)}\). For any nonnegative mass supported in V, a separator in X of size
\[
      H n^{o(1)}\ \max\left(1,\max_{i:\deg_F i\ge2}
                                       |Y_i|/m_i\right)          \tag{2}
\]
leaves each component at most half that mass unless contained in a single region. In particular the bound is at most \(R H n^{o(1)}\), and it is \(H n^{o(1)}\) whenever \(|Y_i|\le m_i n^{o(1)}\) on the indicated names. The latter includes the case \(|Y_i|\) of order \(m_i\) where the omitted-label charge in the original density proof can exceed the tested price.

With only the first ratio estimate of [the edit proof](expander_edit_ratio.md), replace 4 by 16 in H and the argument below.

## 2. Short witness paths in an arbitrary 2-connected graph

Let U be 2-connected of circumference c, with different specified sites x,y. Fix a site v or an edge e of U. There is a simple x,y path using that site or edge with length at most \(3c\).

Existence without the length bound follows by 2-connectivity. For an edge, subdivide it and use the new site. A path through a prescribed site follows by two disjoint approaches from it to x,y, including the trivial case of an endpoint. Take a shortest such path P, marking the chosen site or the interior of the chosen edge. Also take an ordinary shortest x,y path Q, of length at most \(c/2\) by a cycle through the ends in U. If Q meets the requirement we are done.

Read the successive visits of Q to P. Each move between visits on the same side of the mark costs at least the P span, by minimality of P with its mark. This also holds for a single shared edge on that side. A move between opposite sides has span at most c, since it closes a simple cycle with its P span. Indeed in the edge case Q does not use the marked edge, and a move crossing a marked site avoids the site on Q. Use the first such crossing from x and the first such crossing from y in reverse. On each side the distance along P from the corresponding endpoint to the mark is at most c plus the Q length **before** that crossing, by summing the same-side comparisons. These Q prefixes have disjoint edges. The total bound is \(2c+|Q|\le3c\), as claimed.

Consequently there is also a simple x,y path in U with length between \(c/2\) and \(4c\). First require an edge of a longest cycle. On the resulting short path take its first and last contacts with that cycle. They differ since it used a cycle edge. Replace everything between them by the longer cycle arc. Both outside portions avoid the rest of the cycle, proving the claim.

Apply this to two different actual feet in \(U_i\). By [the through-core private test](shared_cell_compact.md#2-a-unit-on-the-same-actual-pair) there is a private network of bounded order within \(U_i\) giving a unit change. More explicitly apply the bounded private lemma with the original low sites and all \(Y_i\) marked. Its open network avoids these marks. Use the first short-path statement through any open site, and add the two chosen outside incidences. This path, whose ends are outside the network, must cross the network between its two true contacts. It visits no omitted label. Replacing that crossing inside the bounded network gives two genuine prices \(u_i,u_i+1\). Independently use the second short-path statement and restore the same two label incidences. Thus for an absolute constant K each turn has
\[
      u_i,\ u_i+1,\ l_i\in A_i,\qquad
      u_i+1,\ l_i\le K m_i,\qquad l_i\ge m_i/2.                \tag{3}
\]
The prices depend on the pair. A witnessing private traversal may pass through the chosen feet, since substitution is between the actual contacts and the prescribed ends are the labels. In particular no condition on the edge wave after deleting the omitted labels is necessary.

## 3. Mixing the two estimates on one circuit

Call i small if \(m_i\le R\ln^2(2n)\), and write \(W=\lceil KR\ln^2(2n)\rceil\). On its every turn choose the price \(u_i\) of (3) as the baseline and retain both alternatives of (3). For every other i, the minima d and maxima p satisfy \(d\le K m_i\) and \(m_i\le 2p\). The [global proper count](shared_cell_count_global.md#1-strengthened-count-and-transverse-version) gives \(|A_i|-1\ge p n^{-o(1)}\) on these large names because \(p\gg R\ln(2n)\) by a diverging factor. Every open site is on a proper passage by 2-connectivity at the two feet. A unit pair is available by (3). Use d as the baseline there.

Now take the [projected graph with retained exterior](shared_port_linear.md#4-iteration-and-transfer), in which every surviving name is active and the number of ordinary edges of any simple cycle is at most \(\Lambda\). Suppose the scales \(m_i\) of the active names are at most M. Recall that this graph has subpower bisection and each simple cycle lifts with independent choices at all active names and one unit per ordinary edge. Put
\[
                            A=\max(M,\Lambda,W^4).
\]
We claim that for **every** such simple cycle Z, with baseline B given by the indicated active terms and ordinary costs, one has
\[
                      B+\sum_{i\in Z}m_i\le A n^{o(1)}.         \tag{4}
\]

Fix \(\epsilon>0\) sufficiently small. On any Z with \(B\ge A n^{2\epsilon}\), the small names contribute at most \((1/2+o(1))B\) at baseline. Indeed take the genuine physical cycle at the baseline choices. Use as active intervals the whole small-name passages with their one-unit alternatives in (3). These intervals have length at most W. Their alternatives may meet their own old subpaths internally, as allowed in [the survival proof §2](expander_surviving_units.md#2-two-variations). No alternative has an internal site on any other passage or on any ordinary edge, by the distinct private regions and the complete omission of other labels. If the estimate failed, take a subsequence with \(\ln W/\ln n\to x\). Then \(B\ge n^{4x+2\epsilon-o(1)}\). Choose fixed \(x<\delta\) and \(4\delta<\epsilon'<4x+2\epsilon\) with \(\delta\) sufficiently close to x. Thus \(B\ge 3n^{\epsilon'}\), \(W=o(n^\delta)\), and [the sparse active-window bound](expander_surviving_units.md#1-a-sparse-set-of-short-active-windows) gives the required estimate.

The ordinary costs are \(o(B)\), so the large terms have summed minima at least \(B/3\). Apply the [weighted baseline proof](shared_port_recursion.md#2-a-uniform-circuit-estimate-in-the-presence-of-exterior-edges) with only these terms adjustable during the interval step. For precision, charge half each baseline term to each of its edges, with one on ordinary edges. The maximum charge is \(O(A)\), so a shorter circuit exists at baseline loss at most \(2B n^{-\epsilon/20}\), because any changed old term has lost at least one such edge. For the actual interval, partition the large terms into bands of ratio \(1+c'/2\) for their common density \(c'=n^{-o(1)}\le1/2\). At trimming \(n^{-\epsilon/4}\) the discarded bands hold at most \(n^{\epsilon/4+o(1)}\) terms and contribute \(o(B)\) at baseline. Keep all small and discarded terms at baseline. The retained sum P of maxima is at least \(B/4\). Their summed interval starts at most \(P n^{-\epsilon/4}+n^{o(1)}\) above the full baseline and ends at least at \((1-n^{-\epsilon/4})P-n^{o(1)}\), with width at least \(c'P/2\). Dyadic exclusion forces \(P=O(B)\). Thus the interval reaches at least \(B+B n^{-o(1)}\).

If a baseline ever exceeds \(A n^{3\epsilon}\), continue those shortenings in the projected graph while above \(A n^{2\epsilon}\). Stop at first crossing below \(1-n^{-\epsilon/10}\) times a power in \([2A n^{2\epsilon},4A n^{2\epsilon})\). Logical length decreases strictly so such a crossing occurs. The baseline loss bound leaves that power in the current interval, impossible. This proves \(B\le A n^{o(1)}\). This part uses a new genuine physical baseline cycle for each projected circuit tested. It does not assume that the cycle edits in the survival proof give projected circuits.

On an arbitrary circuit, pay for the large scales by the last overlap comparison at trimming \(c'/10\) in [the same proof](shared_port_recursion.md#2-a-uniform-circuit-estimate-in-the-presence-of-exterior-edges). It bounds their sum by \(O(B)+M n^{o(1)}\) since omitted scales are at most M. For the small names reserve any W of them for unit changes, or all of them if fewer are present. These have total scale \(O(W^2)\). When at least W are present we have the interval \([B,B+W]\). Each remaining small name allows the increase \((l_i-u_i)_+\) of at most W independently. The translated intervals overlap, so by dyadic exclusion the sum of these gains is at most B. Since \(m_i/2\le l_i\le u_i+(l_i-u_i)_+\), the total scale of all small names is \(O(B+W^2)\). This proves (4).

## 4. The final weighted selection

Use the argument of [the weighted iteration](shared_port_linear.md#3-a-robust-block-for-weighted-bags) with \(J\) replaced by H and terminal weights on the original incidence graph given by one at labels and \(\min(m_i,1+|Y_i|)\) at region names. On names of degree at most one one may even take \(\max(1,|Y_i|)\), since no such name appears in a central block. These weights are at most R. For clarity, failure gives h robust terminal mass for some \(h\ge H n^\epsilon\). As long as the cumulative number of additionally deleted labels is \(t=o(h)\), the surviving central block has a cycle of weight \(\gtrsim h\). The graph used in §3 for this block has ordinary allowance \(\Lambda\le(H+t)n^{o(1)}\) by the linear exterior bill. Also \(W^4\le H n^{o(1)}\). Thus (4) gives a sum of scales on every block cycle at most
\[
                              (M+H+t)n^{o(1)} .
\]

At fixed \(0<\gamma<\epsilon/20\) decrease M by the factor \(n^\gamma\) from \(n+2\) while \(M>H n^{6\gamma}\). With \(t\le H n^{4\gamma+o(1)}\), each cycle meets at most \(n^{\gamma+o(1)}\) names above the next scale. The [marked-link step](shared_port_recursion.md#5-disabling-all-the-most-expensive-names) removes these from the next central block at a cost of \(n^{4\gamma+o(1)}\) incidence sites, paying R actual labels for each removed region name. This preserves the t bound for the bounded number of steps. The final cycle weight is at most \(H n^{6\gamma+o(1)}=o(h)\), impossible. This proves (1). In [the centroid transfer](shared_port_linear.md#4-iteration-and-transfer) we pay \(|Y_i|\) at each bag name. The indicated choice of weights for degrees below two gives (2) directly.

This avoids a comparison of the order of a private region with the order of a logical minimum. The real low sites and actual omitted labels are charged separately in the price tests. The result still assumes a sufficiently large 2-connected private interior for each relevant region. A large 2-connected **closed** cell with shared sites can fail this condition.

[Checks](shared_port_mixed_check.py) and [receipt](shared_port_mixed_check.txt) test the compulsory short witnesses, the long option and simultaneous gains, and the two exponents in the mixed threshold.
