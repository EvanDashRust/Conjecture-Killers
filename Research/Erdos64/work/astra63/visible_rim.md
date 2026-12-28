# What all the actual prices can add on one rim

A rim here is one simple logical circuit with m edges. On each edge e retain a finite menu \(A_e\) of true physical prices. Assume all independent choices on this circuit yield simple cycles and miss every dyadic. On each nonbare edge choose an interval \([l_e,u_e]\subseteq A_e\) with \(u_e\ge2l_e+1\). The bare edge has menu \(\{1\}\). Use
\[
   w_e=u_e-l_e,\quad W=\sum_e w_e,\quad
   L=\sum_e l_e,\quad U=\sum_e u_e,\quad s=2L-U=L-W .
\]
Every rim price is at least three. For the power D just below L, possibly two,
\[
             L=D+r,\qquad U=2D-\sigma,\qquad
             r,\sigma\ge1,\qquad s=2r+\sigma\le m .             \tag{1}
\]
In particular \(W=D-r-\sigma\).

## Prices reachable through gaps

For each e, include the chosen interval and continue along its sorted actual menu in either direction for as long as each consecutive difference is at most \(\lfloor W/3\rfloor+1\). Denote the two final endpoints by \(d'_e,p'_e\), and put
\[
              E_e=p'_e-u_e+2(l_e-d'_e)\ge0 .
\]
Then, apart from at most one edge,
\[
                              \sum_e E_e\le2(s-3).              \tag{2}
\]
The exception is needed in the proof only when some width exceeds \(2W/3\), and can then be that edge. This is a deterministic test on one finite circuit, without stationarity or a comparison order.

Indeed if \(W>0\) and every width is at most \(2W/3\), split the edges into two groups each of total width at least \(W/3\). A single width in the middle third works, and otherwise accumulate smaller widths until first reaching \(W/3\). Reserve one group at its chosen intervals. Add each term of the other using its enlarged menu between the stated endpoints. The reserve bridges every gap in that menu. The sum is therefore a full interval of signed cost s minus the group's total enhancement. By the strict endpoint test this is at least three. Reverse the roles to prove (2). If one width is larger, reserve just that edge and use the same argument once. The case \(W=0\) is immediate.

## A common forbidden middle

Every actual price x on e obeys
\[
            x\le u_e+\sigma-1
                \quad\text{or}\quad
            x\ge l_e+D-r+1 .                                   \tag{3}
\]
Indeed either \(x+U-u_e<2D\) or \(x+L-l_e>2D\), since all intermediate sums with the other terms are available. The gap between the two permitted ranges is exactly \(W-w_e+2\) in endpoint difference. The chosen interval is in the first range.

Suppose \(W\ge12m\) and \(w_e\le W/6\). Then the **whole** lower part in (3) is precisely the part counted in (2). For a nonbare edge, \(l_e\le w_e\). The jump down from \(l_e\) to any positive lower price below it costs at most \(W/6\). The jump up from \(u_e\) within the lower part costs at most m. Neither requires a long step through an actual menu gap. The jump out of this part exceeds \(\lfloor W/3\rfloor+1\). The bare case is immediate.

## Consequences of a true margin

Write \(d_e=\min A_e,\ p_e=\max A_e\). In the real application use the [charged margin](first_body_pressure.md#a-simultaneous-small-term-allowance)
\[
                     p_e-2d_e\ge\gamma p_e-(1+\gamma)           \tag{4}
\]
for some fixed \(0<\gamma\le1\), with its [detour](ordinary_margin.md) and contact hypotheses. The proof of (2) and (3) uses none of (4). In (2), let I consist of edges outside the possible exception on which the enlarged menu covers the actual extrema. Then
\[
                 \gamma\sum_{e\in I}p_e\le (4+\gamma)m.         \tag{5}
\]
Indeed on I, \(p_e-2d_e=u_e-2l_e+E_e\). The sum of positive excesses \(u_e-2l_e\) is at most m by (1). Use (2) and (4). In particular (5) includes all prices \(p_e\le W/3\) outside the possible exception, since then every gap is covered.

For \(W\ge12m\) the set I includes each edge with \(w_e\le W/6\) for which the upper group in (3) is empty. All other edges of these small widths have an actual price above W and **no** price in the integer interval
\[
                      [u_e+\sigma,\ l_e+W+\sigma].
\]
Their endpoints on the lower side satisfy the same total enhancement budget (2). There are fewer than six edges per rim with \(w_e>W/6\).

## Sampling the actual edge menus

Take a sequence of families of rims with minimum logical length tending to infinity, sampling the root uniformly at all rim sites. Orient each rim and inspect the next edge. Include in the edge markings membership in \(A_e\) at every fixed positive integer, the chosen endpoints, the true maximum and the bare flag. Use compactified integers as in [line variation](line_variation.md). These assertions hold on any subsequential rooted limit for these data. No independence between samples on different rims is needed.

On the event that the two chosen endpoints are finite, put \(V_e\) equal to the limiting set of present finite prices. It contains the chosen interval. Then almost surely \(V_e\) is bounded, and with \(D_e^*=\min V_e,\ P_e^*=\max V_e\),
\[
   \mathbb E\big[\mathbf1_{\{u_e<\infty\}}
                (P_e^*-u_e+2(l_e-D_e^*))\big]\ \le\ 1 .        \tag{6}
\]
All expressions inside an indicator are defined only on its event. To prove this, fix a cutoff K. At edges with \(u_e\le K\), use the extrema of \(A_e\cap[1,K]\) for the enhancement and count zero at other edges. On each rim reserve K of the eligible nonbare edges, or all of them if fewer. The reserved contribution to this truncated statistic is at most \(3K^2\). If any more eligible nonbare edges remain, the reserve supplies width K and the interval proof of (2) bounds the remaining enhancement by \(s-3\). Thus the total is at most \(m+3K^2\). The statistic is a bounded finite-coordinate test, so its expectation in the limit is at most one. Let K increase by monotone convergence.

By (1) the expected positive part of \(u_e-2l_e\) on that event is at most one, using fixed endpoint cutoffs first. Thus the visible excess \((P_e^*-2D_e^*)_+\) is integrable. Where \(p_e\) has finite limit, the true extrema agree with those of \(V_e\), and (4) holds by finite transfer. In particular
\[
                \mathbb E[\mathbf1_{\{p_e<\infty\}}p_e]
                             \le(3+\gamma)/\gamma .             \tag{7}
\]

Suppose the [single-line hypotheses](finite_line_prices.md) hold on an invariant event of positive probability. On that event all the chosen prices are finite. If the conditional mean of the chosen lower price along the line is infinite, the following are necessary, almost surely on that subevent.

* Sites where \(p_e=\infty\) in the limit have strictly positive conditional frequency. Here \(p_e\) denotes the mark for the true maximum. This follows from (7), stationarity, and the ergodic theorem on truncations. By (6) the finite visible price set at each such site has a last element. Along any realizing sequence the next **actual** price above it tends to infinity.
* The visible minima \(D_e^*\) on those sites have infinite conditional first moment. The total deviations \(l_e-D_e^*\) and \(P_e^*-u_e\) have finite conditional first moments, as does \((u_e-2l_e)_+\). In particular almost all the expected mass in any diverging truncation of \(l_e\) is carried by sites with \(p_e=\infty\) and \(P_e^*\le(2+\epsilon)D_e^*\), for each fixed \(\epsilon>0\). Indeed outside that ratio test the visible minima are bounded by the integrable positive excess divided by \(\epsilon\).

## Physical volume in that case

For this last assertion also retain the following marks in the limiting law. Mark an edge by H when \(W\ge12m,\ w_e\le W/6\) and the upper alternative of (3) occurs somewhere in \(A_e\). On every rim site record the two rim averages \(W/m\) and \(h/m\), allowing infinity in the first, where h counts the H sites of that rim. One can always pass to a further subsequence including these marks. Both averages in the limit are invariant along the line.

At any finite value of the limiting \(W/m\), the conditional line mean of w is finite almost surely. In fact, multiply the bounded edge test \(\min(w_e,K)\) by any bounded nonnegative continuous function of \(W/m\) supported in a finite interval. Its expectation is bounded by that of the function times \(W/m\), by first averaging over each finite rim. Pass to the limit, then raise K. This proves the assertion using a countable exhaustion and invariance. Since \(w_e\ge l_e\) on nonbare edges, on the infinite-mean subevent under study we have \(W/m\to\infty\) along each converging realization retaining these marks.

The event \(W/m\to\infty,\ p_e=\infty,\ H=0\) has probability zero. There are fewer than six exceptional wide sites per rim. At every other site on a rim with \(W/m\ge12\), failure of H puts its maximum under (5), giving probability at most \((4+\gamma)/(\gamma K)\) of a maximum exceeding K in that class. Pass to the limit testing a strict lower bound above 12 on \(W/m\), then let K increase. Finally the event \(H=1\) with limiting \(h/m=0\) is null, by averaging the H bit against continuous functions of \(h/m\) on each rim. Thus on the infinite-mean subevent the limiting \(h/m\) is strictly positive almost surely. Use stationarity to transfer the two null-event statements to all sites and the positive frequency assertion to get at least one H site.

Maximizing all actual prices on a finite rim simultaneously gives a simple physical cycle of length \(P_{\rm rim}=\sum p_e\). By (3) we have \(P_{\rm rim}\ge hW\). We conclude
\[
                     P_{\rm rim}/m^2\longrightarrow\infty       \tag{8}
\]
on any such realizing sequence for almost every sample of the infinite-mean subevent. The physical host order dominates \(P_{\rm rim}\). In addition these h slots have respective consecutive price gaps of size at least \(5W/6+2\) by (3), all across the same omitted power.

This is a necessary condition. It does not exclude a single finite least graph. The volume comparison uses actual private slots and the true margin for (7) and (8). An abstract interval model need not have any such larger extrema. Conversely the conditional statement does not assert a uniform relation of physical order to the square of a logical rim length.

For a caution on the arithmetic alone, if a chosen rim lies strictly between D and \(2D\), adjoining a price \(l_e+jD\) for any nonnegative integer j at each position independently can keep **all** sums dyadic-free. Every new sum is an old one plus a nonnegative multiple of D, hence strictly between consecutive multiples of D and above D. This uses no physical realization. [The descendant argument](descendant_jump.md) and [true-price tightness](rim_tight.md) use the actual recursive slots to restrict such escapes.

See [the finite tests](check_visible_rim.py) and [their receipt](check_visible_rim.txt) for the two reserve rules, gap components, and examples of prices outside the low part.
