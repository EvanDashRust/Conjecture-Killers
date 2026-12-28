# Actual maximum prices are tight on every circuit at the largest logical scale

**Written statement.** Use a sequence of real private derivations as in [general pole geometry](general_pole_geometry.md), with the one-defect comparison through all tested bodies. Require that at every stage **including proper descendants**, every nonbare slot offers an integer interval \([\ell,u]\) with \(u\ge2\ell\), with the usual independent physical lifts. The edges on the circuit currently being tested can have the stronger \(u\ge2\ell+1\). A bare edge has price one. Every used logical simple circuit is dyadic-free at all independent actual prices.

Let \(M\to\infty\) bound the circumferences of the **opened** logical atoms involved, and of every atom below their slots. Use two for a dipole. Require that along every choice of growing rigid skeletons among these atoms, logical degrees are uniformly integrable at uniform logical vertices. A fixed degree bound throughout is sufficient. In fact this assumption is used only at the single opening where a large gap is crossed. It is not a bound on physical degrees inside omitted pieces.

For any one simple logical circuit C of at most M edges in this system, with \(p_e\) the **actual** maximum of each full slot on C,
\[
          \boxed{\displaystyle
             \lim_{J\to\infty}\limsup
                      \frac{\#\{e\in C:p_e>J\}}{M}=0.}          \tag{1}
\]
The assertion holds also for a circuit obtained by rerouting a family of disjoint intervals on one longest logical rim. The normalization is M, not a possibly much smaller rerouted length. This distinction avoids any comparison to a larger-than-available circumference scale.

There are two ingredients beyond the mechanism of [visible rim](visible_rim.md) and [descendant jump](descendant_jump.md). A crossing of a price jump can use a **different** route in its one opened body to collect many independent active edges. The altered route can be kept short relative to M using the old cheap route. Then simultaneous activation of the high intervals on one circuit pays their individual signed costs.

## An interval at a jump

Fix a constant V. Suppose a sequence of distinct or repeated actual slots in these systems has a price at most V, a price at least \(G\to\infty\), and **no price** strictly between V and G. Then the slot has an actual interval
\[
              [L,L+w],\qquad L\ge G,\quad
                     w\longrightarrow\infty,\qquad
                     L-w\le M+2V .                             \tag{2}
\]
The divergence is uniform on any collection of such slots with the same V and minimum G tending to infinity. Indeed the following proof works on any contrary choice of one slot per graph.

Open toward one specified high realization one body at a time, starting at true minima as in [descendant jump](descendant_jump.md). Every interim price is an actual price in the slot. Series joins have their actual costs including zero. At the first step crossing the gap, one body B opens with a fixed exterior cost \(c\le V\) inside the slot. Initially it is at its minimum. There is an old logical terminal route Q of at most V edges giving an old total at most V. The new specified route with child **minima** and the same c gives a total at least G. Through any logical terminal route of B one may instead take the selected intervals on all its edges. These choices are private, independent and still work with the same exterior. The lower total minus the summed width is at most c plus the number of bare edges of the route.

If the logical order of B is bounded on a subsequence, the new route has bounded length, and its interval lower sum is at least G since it is at least the price computed at true minima. Thus its summed width tends to infinity, because each nonbare lower end is at most its width. A bound larger than M on the length of the new route is harmless here as the order bound on this subsequence is fixed while \(M\to\infty\). More directly one can apply the one-excursion argument below to an edge whose chosen width tends to infinity. This case includes dipoles.

Otherwise pass to growing logical order of B, so its completed skeleton R is simple and 3-connected with its parent marker e. Let F be the set of nonbare slots in the opening. Delete F and mark their endpoints and both ends of e. The remaining bare graph has all R stars outside these marks. In particular the three-neighbor condition of [embedded loss](embedded_loss.md) holds. Its order is below N, and it is dyadic-free by the physical test. Thus for an absolute coefficient A,
\[
                              |R|\le A(3+2|F|).
\]
For a fixed logical degree bound the bare theorem [linear loss](linear_loss.md) also suffices. By [many marked edges](many_marked_edges.md) applied to R with marks F and prescribed edge e, there is a simple circuit using e and unboundedly many edges of F. This use of the completed graph is for **topology only**. Removing e gives a simple terminal route P in the opening with unboundedly many nonbare slots.

Even though the circumference bound ignores the marker, the following short route is available. Split P at its consecutive visits to vertices of Q, including both ends. There are at most V segments since P is simple. One segment contains unboundedly many nonbare edges. It cannot be a common edge. Its open part misses Q. With the corresponding Q segment it is a simple logical circuit in the opening, so has at most \(M-1\) edges. Inserting it in Q gives a simple terminal route of length at most \(M+V\), in either direction between its tips. No order of the common vertices of P and Q is assumed.

Use the selected intervals along this last route and add c. Their total width w tends to infinity since every nonbare slot offers at least one unit of width. The lower price L satisfies \(L-w\le M+2V\). The whole interval lies in the actual slot. For \(w>V\) and \(G>V+1\), having \(L\le V\) would put \(V+1\) in the menu. Thus \(L\ge G\), even though this need not be the route that originally paid for the high realization. This proves (2).

The same argument needs no fixed assignment of selected intervals across different uses of the proof. It suffices to fix one such assignment in each crossing body before finding its route.

## Obtain many bounded-entrance jumps or very wide first jumps

Suppose (1) fails. On a subsequence there are at least \(\alpha M\) slots on C with actual maxima tending uniformly to infinity, where \(\alpha>0\) is fixed. Designate these slots. Write \(m=|E(C)|\le M\) and \(W=\sum_{e\in C}(u_e-\ell_e)\), using unit price at each bare edge. Then \(W\ge\alpha M\), since each designated slot is nonbare.

As in [visible rim](visible_rim.md) enlarge the chosen interval inside each actual menu across every consecutive difference at most \(\lfloor W/3\rfloor+1\) in either direction. Denote the extremal reached prices by \(d'_e,V_e\). Apart from at most one exceptional edge,
\[
          \sum_e\big(V_e-u_e+2(\ell_e-d'_e)\big)\le 2m .         \tag{3}
\]
Indeed if a single width exceeds \(2W/3\), reserve that one and omit its own enhancement. Otherwise split the intervals into two groups of width at least \(W/3\) each, using one width in the middle third if possible and otherwise accumulating the smaller widths. Reserve one group at its intervals and enlarge the other. The reserve bridges every admitted price gap, so the resulting full sum is an interval. Its signed cost starts at most m, decreases by the enhancements of the unreserved group and must remain positive by dyadic exclusion on C. Reverse the roles in the two-group case to obtain (3).

Omit the exception and any edge of chosen width above \(W/3\), a bounded number. All remaining selected intervals reach their true minima \(d_e\), since \(\ell_e\le u_e-\ell_e\le W/3\) for nonbare slots. The sum of all positive \(u_e-2\ell_e\) is at most m by the same circuit test. On edges reaching their true maxima \(p_e\), (3) therefore gives
\[
                     \sum_{p_e=V_e} (p_e-2d_e)\le3m
\]
when summing just over the designated nonexceptional edges. By the actual slot margin of [first body pressure](first_body_pressure.md),
\(p_e-2d_e\ge\gamma p_e-(1+\gamma)\)
with fixed positive \(\gamma\). Thus only \(o(M)\) designated edges reach their maxima. All others have a next actual price \(G_e\) above \(V_e\), with \(G_e-V_e>W/3\).

Because \(\sum V_e\le 2W+3M\) over the retained nonbare edges by (3), after thinning there are at least \(cM\) designated slots with
\[
                   V_e\le V_*:=C_\alpha(1+W/M)
\]
for some positive constants c and \(C_\alpha\). In particular \(V_*=o(W)\). Use a subsequence on which either \(W/M\) is bounded or \(W/M\to\infty\).

* In the bounded case the low ends \(V_e\) are bounded by a fixed integer V, and \(G_e\to\infty\) uniformly. Apply (2), obtaining \(L_e\ge G_e\), width \(w'_e\to\infty\) uniformly, and \(L_e-w'_e\le M+2V\).
* In the unbounded case use the original one-arc argument of [descendant jump](descendant_jump.md). At the first step crossing the gap with fixed outside price at most \(V_e\), interpolate between the two logical routes by advancing their common prefix, choosing the true minima on all slots. At a crossing insertion the entire new arc has length at most \(M-1\) since it and the deleted arc make a logical circuit. The unchanged total is at most \(V_e\). Choose the intervals on the new arc. Its lower total including that exterior is at least \(G_e\), and \(L_e-w'_e\le M+V_e\). Hence \(w'_e\ge G_e-V_e-M>W/3-M\). Here no comparison of a growing low end to a fixed V, or uniform-integrability hypothesis, is used.

In both cases the new intervals are options on the original designated edges of C. Their **individual lower prices need not be comparable**.

## Activate all but a small reserve

We now have \(k\ge cM\) such positions, with cheap choices \(d_e\le V_*=o(W)\), and
\[
        L_e\ge G_e>W/3,\quad
        L_e-w'_e\le B,\quad \min w'_e\to\infty,\quad B=O(W).
\]
Take \(B=M+2V\) or \(M+V_*\) in the respective cases. Reserve a set H of the largest widths. Include the largest, then enough further ones that
\[
                       \sum_{e\in H}w'_e\ge
                                      B+\max_{e\notin H}w'_e .
\]
It suffices to take \(1+\lceil B/\min w'_e\rceil\) of them. This is \(o(M)\) in the bounded-ratio case and \(O(1)\) in the other case. In particular there are enough positions.

Use the high intervals on H and the original chosen intervals on all nondesignated positions. On every designated position outside H use either its cheap price or its high interval. Starting from the reserve width, the translated options overlap or abut at every addition since their gap is at most \(L_e-d_e\le B+w'_e\), and width never decreases. This gives a full integer interval of actual circuit prices. Its signed cost is at most
\[
               m+|H|B-\sum_{e\notin H,\ {\rm designated}}
                                      (L_e+w'_e-2d_e) .
\]
In this display the designated set means only the k positions retained for activation. The first two terms are \(o(MW)\). The dropped term is \(\Omega(MW)\). All low choices have positive costs and the resulting price is a genuine cycle length. The interval must contain a dyadic, a contradiction. This proves (1).

## The visible part and the larger neighborhood

There is also a uniform truncated-cost estimate on any sequence of these circuits. For every fixed H,
\[
          \limsup\frac{1}{M}\sum_{e\in C}\min(p_e,H)
                  \le C_0,\qquad C_0=1+(4+\gamma)/\gamma.       \tag{4}
\]
Indeed the bare edges cost at most M. On all but the bounded exceptions and the edges not reaching their true maxima in (3), the margin bound and (3) give the remaining term. Any unreached edge has \(p_e>W/3\). Along a subsequence with \(W\to\infty\), the number of such edges is \(o(M)\) by (1). If W stays bounded there are only \(O(W)\) nonbare edges. The same reasoning shows directly that the count of edges not reaching their true maxima is \(o(M)\). In this count (4) does not require uniform integrability of maxima in the original finite data.

Now take one longest logical rim with M edges in a maximizing atom. Suppose the degrees **on its surrounding logical graph** are bounded, and a local limit rooted uniformly on that rim sees a single oriented line and is 2-connected. Record the true maxima in the one-point compactification of the positive integers and, where finite, the actual finite price sets. Almost surely **every visible true maximum is finite**, even off the line.

For if some infinite mark occurred with positive probability it would lie on a line edge or on an ear with two distinct line tips, internally off that line. For an off-line edge link its two ends disjointly to the line, allowing a trivial link at a line end, using 2-connectivity. The edge cannot be used on such links. A chord is already an ear. This gives a fixed finite bound on the support, on the index length of the replaced interval, and on the distance from the root, on some positive-probability event. Root at one of the line ends of the witness by a bounded shift or by line transport. In finite graphs, by diagonal choice the analogous test with true maxima above a diverging threshold holds at a positive fraction of rim sites. It demands internal avoidance of the whole rim, which is recorded locally as rim membership. Greedy thinning by bounded degree and bounded index length gives a positive multiple of M disjoint intervals with pairwise disjoint ear supports and different tested edges. Use no change for an already selected rim edge. If necessary keep a smaller fixed positive fraction so substantial portions of the original rim remain. The simultaneous substitutions give **one** simple logical cycle of length at most M, with a positive multiple of M distinct edges above the diverging threshold, contradicting (1).

This last bounded-degree thinning requires only tightness of the relevant fixed-radius ball sizes at a rim root, for instance by bounding those balls on a positive-probability subevent. The uniform integrability hypothesis at the crossing atoms in (2) is a different requirement, not implied by bounded degree in a root atom. Likewise (1) allows rare individual maxima to escape, and does not give a finite-order contradiction at a specified N.
