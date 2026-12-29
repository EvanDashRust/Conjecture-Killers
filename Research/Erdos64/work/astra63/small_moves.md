# Binary obstruction when the individual moves are small on the root scale

This is a macroscopic version of [the binary frontier argument](binary_frontier.md). It permits arbitrary genuine series joins, including identifications, and uses the [linear-width conclusion](toll_routing.md#consequence-for-price-width) for ordinary bodies and for the nonsingleton three-contact shores occurring at the moves. The threshold for linear width need not be effective. In particular we will choose the ratio for the width input **after** the scale fractions used in the color argument have been fixed.

## Statement

Consider a sequence of rooted binary passage trees, with root maximum p tending to infinity and root minimum at least \(\nu p\) for a fixed \(\nu>0\). Each node v has a nonempty set \(P_v\) of positive integer terminal lengths, with minimum \(d_v\) and maximum \(p_v\). At every split the two children are x and y. For a descending edge e let \(M_e\) be its set of added lengths, with
\[
                    1\le m_e=\min M_e\le A_e=\max M_e.
\]
Require the following.

* \(P_v=(M_{vx}+P_x)\cup(M_{vy}+P_y)\). All choices down one descent concatenate independently. Thus for any descent its sum of maxima plus the last node maximum is at most the starting maximum.
* There is a fixed integer closing cost c at each split with \(0\le c\le A_{vx}+A_{vy}\), such that **all** \(P_x+P_y+c\) are genuine physical cycle lengths, missing every dyadic. A dyadic here is a power of two at least four. The connector for this comparison need not use the through choices on the two descending edges.
* At a plain split both moves are singleton 2 and \(c=4\). At every other split at least one child edge is variable in the sense below.
* Every node we color below, including the first crossings of the tested reference levels, has a dyadic in its terminal spectrum. This is required only for nodes of minimum at least \(\nu p/2\). For actual ordinary bodies of order below N identify their two nonadjacent bivalent poles with disjoint neighborhoods. The new merger has degree four and a forced dyadic opens to such a passage.

Here a variable move is a sum of \(k\ge1\) independent nonempty actual terms and at most \(k+2\) unit costs. Each term has minimum \(a\ge1\), maximum b and contains consecutive integers. For every fixed finite R there must exist \(\kappa_R>0\) such that every term with \(b\le Ra\) contains an interval of width at least \(\kappa_R b\). Allow the value of \(\kappa_R\) to depend arbitrarily on R. For the physical inputs a term is a raw sibling or a nonsingleton cut shore. Bounded maxima are covered by the unit pair, and larger ones by the cited width input. A singleton side contributes zero and is omitted. At a split through a three-edge cut of the marker and two crossing links take fixed shortest passages between the two crossing contacts in each shore. Their lengths are bounded by the sum of the separate distances via the marker contact. The sibling and connector portions on the two links are disjoint in this cycle. Thus this is the stated closing-cost rule even when some joins are identifications. The rule at a parallel opening uses just the two alternatives. A move with k terms in these applications has at most k sibling bodies besides the continuing child, hence at most \(k+2\) joins including both leads.

**Claim.** For fixed \(\alpha>0\) it is impossible that every descending ray splits until its accumulated **minimum** movement reaches \(\alpha p\) and that the maximum of every individual move at these splits is at most \(H=o(p)\). The corresponding fixed-fraction form follows by negation, with sufficiently small \(H/p\) depending on the root ratio, the reaching fraction and the width inputs.

It suffices to start at an ordinary node. If the root has a different type with no color, discard the first split and start at either ordinary child. The lost move is \(o(p)\) and the surviving minimum is at least \(\nu p-o(p)\). The reaching fraction can be decreased by a constant factor.

### When the stopping rule counts maxima

Suppose a route argument supplies, instead, the condition that all rays must reach total maximum movement at least \(\alpha p\), with the same uniform bound on individual moves. A positive extremizer as in [the private frontier](large_private_frontier.md#5-tightness-on-an-extremal-sequence) automatically gives the required minimum version. In detail let \(s_v=\max_{[a,b]\subseteq P_v}(b-2a)\), \(\Phi_v=d_v-\beta s_v\) with \(\beta>0\), and suppose
\[
                \Phi_{\rm root}=(\mu+o(1))p,\qquad \mu>0
\]
with \(\Phi_v\le\mu p_v+o(p)\) uniformly at all reachable nodes. The latter follows from the limiting supremum over all possible node types, bounding small \(p_v\) by \((1+\beta)p_v\).

To any descendant v with added minimum m and added maximum A along its descent we have
\[
           d_{\rm root}\le d_v+m,\qquad s_{\rm root}\ge s_v-m,
                       \qquad p_v\le p-A.
\]
Use all move minima to lift the best interval. Hence \(\mu A\le (1+\beta)m+o(p)\). At \(A\ge\alpha p\) we obtain \(m\ge\mu\alpha p/(2+2\beta)\) eventually. Also the required lower bound on root minimum follows from \(\Phi_{\rm root}\le(1+\beta)d_{\rm root}\).

## Scales and credits

Decrease \(\alpha\) to at most \(\nu/4\). At all nodes before total minimum movement \(2\alpha p\), the remaining minimum is at least \(\nu p/2\). Through the reference targets below choose a dyadic \(D(v)\in P_v\). There are at most \(s=2+\lceil\log_2(2/\nu)\rceil\) possible colors since \(p_v\le p\). Denote by B the fixed bound \(B_s\) of [the plain-subtree proof](binary_frontier.md#2-a-bound-on-plain-subtrees). Its proof uses only plain cost two, closing cost four and these colors.

Use absolute root-scale targets as in the earlier proof:
\[
                D_0=\epsilon p,\qquad F_0=0,\qquad
                F_i=8^i(16F_{i-1}+16D_0+64H),
                    \quad 1\le i\le s .
\]
First choose \(\epsilon>0\) small enough that \(F_s\le\alpha p/2\) eventually. This uses \(H=o(p)\). Now take R fixed sufficiently large in terms of B and \(\epsilon\), and take \(\kappa=\min(1,\kappa_R)>0\).

On each variable move call its terms with \(b\le Ra\) good and the others bad. Their *bad minima* sum to at most \(p/R\) on **any** descending path, by the sum of maxima. Select an interval \([l,u]\) of width at least \(\kappa b\) in every good term. Put
\[
                    w_e=\sum_{\rm good}(b-a).
\]
On a nonvariable edge put \(w_e=0\). Assign credit in \([0,H]\) at every node, starting at zero. With current credit q activate a variable edge when \(q\ge w_e\), setting \(r_e=w_e\) there and \(r_e=0\) otherwise. Update the credit at its child to
\[
                       q'=\min(H,q+m_e-r_e).
\]
The reference cost \(\lambda_e\) is the midpoint of the sum of the chosen intervals, units and bad minima on an activated edge. Else it is the minimum \(m_e\). Write \(\omega_e\) for the width of the resulting interval on an activated edge, zero otherwise. Even a half-integral reference is legitimate. At all edges
\[
          m_e\le\lambda_e\le m_e+r_e\le A_e\le H,\qquad
                         r_e\le\omega_e/\kappa .
\]

Let \(L_v\) be cumulative reference height. For every descending segment \(u\to v\) of actual added price A,
\[
                            L_v-L_u\le 2A+H ,                     \tag{1}
\]
since \(\sum r_e\le H+\sum m_e\). In particular the factor two is independent of the ratio threshold R. Each ray reaches the reference targets below since the reference dominates the minimum.

## Corrections on a final segment

Call a block of steps steered if it consists of at most B plain steps followed by one variable move. Whenever at least \(B+1\) complete levels remain, we can make such a block by taking a nearest nonplain node, then following a variable move there.

For a concatenation of complete steered blocks let \(Z=\sum\omega_e\). The following budget will be used for a segment, with arbitrary entering credit:
\[
                \sum\lambda_e
                   \le H+(2B+6)(Z/\kappa+p/R).                 \tag{2}
\]
Indeed a variable edge which is not activated has \(q<w_e\) and \(m_e+w_e\le H\), so it has no overflow. On an activated variable move the overflow is at most \(m_e\). The latter is at most four times the sum of its term minima since the unit contribution is at most \(k+2\) and the terms have minimum at least one. Thus the activated move overflows sum to at most \(4(Z/\kappa+p/R)\). An overflow on the plain steps fills the credit to H and keeps it there until the next variable move. That move is activated, even if all its terms are bad. Hence plain overflows cost at most \(2B\) times the number of activated variable moves, bounded by \(2B(Z/\kappa+p/R)\) by charging at least one term minimum per such move. Summing the credit identity gives \(\sum m_e\le H+\sum r_e+\text{overflow}\), proving (2).

For any target \(D_0\le T\le F_s\), consider first crossings of T in reference height. Keep those with total activated width at least \(12H\) on the segment from the first crossing of \(T-D_0\) to this crossing of T. Every vertex x with \(L_x\le T-D_0\) has a kept descendant. From x reach \(T-D_0\) arbitrarily, overshooting by at most H. Follow complete steered blocks up to \(T-(B+1)H\), stopping at the end of the first block reaching this height. These choices can be made since \(F_s+(B+1)H<\alpha p\) eventually. Finish arbitrarily up to T. The steered length in reference costs is at least \(D_0-(B+2)H\). By (2), taking \(R>4(2B+6)/\epsilon\) gives
\[
                   Z\ge \frac{\kappa\epsilon p}{2(2B+6)}
                                 \ge 12H
\]
eventually.

For **every** kept crossing z below such an x, not just a designated one, the total moves from x to z attain every integer within \(5H\) of \(L_z-L_x\). The intervals on the activated edges sum to a full interval centered at that reference, of width at least \(12H\). There is no need to add prices selected on different descents.

## Finite palette contradiction

We include the last argument to specify the use of the closing cost. A subtree reaching reference height \(F_i\) above its top on every ray, with at most i colors up to and including the first crossings, is impossible. Use induction, with zero colors immediate.

Set T equal to the top's reference height plus \(F_i\). For any node still at least \(D_0\) short of T, record the set of colors among its kept T crossings. Descend to a descendant with strictly fewer colors and at least one eighth of the present remaining height still to go whenever possible. After at most \(i-1\) reductions we reach v with \(R'=T-L_v\ge16F_{i-1}+16D_0+64H\). Throughout this process the sets tested are nonempty. All descendants within reference distance \(7R'/8\) of v have the same nonempty set S of kept colors.

Take u within the first quarter of that remaining height, and follow an actual passage of price \(P=D(u)\) until the first w with \(L_w+A\ge T\), counting by A the actual movement since u. Overshoot is at most \(2H\). By (1),
\[
              T-L_w\ge (T-L_u-5H)/3\ge R'/4-2H.
\]
Both children are still at least \(R'/8\) short of T. The chosen passage continues through one child by a move a and a residual price \(P-A-a\). Let x be the other child. If \(P\in S\), there is a kept crossing z below x of this color. With c the fixed closure at w, put \(t=A+a-c\). Then
\[
        t-(L_z-L_x)=(L_w+A-T)+a+(L_x-L_w)-c-(L_z-T),
\]
of absolute value at most \(4H\) since \(0\le c\le2H\). The opposite descent realizes t by the correction rule. Thus the two child passages at w and their actual fixed closing pieces have total
\[
                         (P-A-a)+(P+t)+c=2P .
\]
This is forbidden. Only child passages are used in this cycle. The originally selected motion a is not also traversed.

Hence all nodes in the top quarter below v avoid S. Since \(F_{i-1}+H<R'/4\), this gives a subtree through height \(F_{i-1}\) with at most \(i-1\) colors, including first crossings. Credits remain the original ones, allowed by (1) and (2). This contradicts induction, and applying it at \(i=s\) finishes the proof.

The [arithmetic checks](check_small_moves.py) and [receipt](check_small_moves.txt) concern only the credits, correction and frontier arithmetic. The tree realization and linear-width hypotheses are separate mathematical requirements. The argument does not show by itself that a dense family of private descendants forms such a complete binary tree.
