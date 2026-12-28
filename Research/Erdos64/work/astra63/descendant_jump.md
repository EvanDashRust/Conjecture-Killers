# A large price jump forces a long descendant circuit

Assume the actual [private slot decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). Require that at every expansion used below each nonbare child slot on the opened atom offers an integer interval $[\ell,u]$ of positive lengths with $u\ge2\ell$. Bare edges have price one. The current rim in the applications below has the stronger excess-one condition of [the visible-rim proof](visible_rim.md). These are recursive requirements when applying this argument beyond the first outgoing edges. In particular at the unit threshold a first failing word of minimum largest constituent order has passing slots at every strict lower stage, by [the order descent](first_bad_slot.md). General physical slots without this assumption need not satisfy the claim.

Use circumference on the **opened logical atoms**, excluding the marker. Count two for a parallel dipole. Let $C$ bound the circumference of every descendant atom under a particular slot $e$. It need not bound physical price, physical order, logical order, or tree depth.

The exact gap descent and bounded-depth mechanism also appear in [Vivian 347](https://github.com/EvanDashRust/Conjecture-Killers/blob/564003523d9ed155dc1e5459398d1c430ad4e5c6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-347.md). Here the inserted arc is used to obtain another interval with a controlled signed loss. The two-slot argument below needs no positive proportional slope.

## Single-slot lemma

Suppose the actual menu $A_e$ contains prices in both of the ranges
\[
                            x\le V,\qquad x\ge G,
\]
where $V<G$ are positive integers, and contains nothing strictly between them. Then there is an interval
\[
                   [L,L+w]\ \subseteq A_e,\qquad L\ge G,\qquad
                   L-w\le V+C-1.                                               \tag{1}
\]
The quantity $L-w$ is twice lower minus upper. If $V+C-1\ge G$ the displayed lower bound on width may give no new information.

Choose any actual realization in the high part. Construct its logical routes from the outside inward. At each stage assemble the already specified routes and take the actual minimum at every unopened body, respecting the true ordinary joins and identifications. On a newly specified route the price is the sum of its actual slot minima. Each step gives a member of $A_e$, because unopened interiors are independent, and cannot lower the price. Initially use the minimum of $e$, including the leads and all interfaces in its series. Opening a series into its body list at minima does not change that price. Eventually the high realization is recovered.

At the first step crossing the gap a single body opens. Holding the rest of $e$ fixed at true prices, its terminal minimum admits an old logical route and its specified route at child minima gives a high total. Connect the two routes by elementary path replacements. In detail, after the common initial segment take the target route to its first further meeting with the old route. The meeting lies strictly ahead on the old route, since the target is simple. Replace the subpath to that meeting. This advances the common prefix and the two exchanged arcs form a simple circuit. The argument allows edge-distinct parallel arcs in a dipole. At each intermediate route take child minima, keeping the same outside price. Every total remains an actual price of $e$.

At some replacement the old total is at most $V$ and the new one is at least $G$. Write $Q$ for the inserted arc and $c$ for the total outside the exchanged arcs, including all the real slot interfaces outside the opened body. It is a nonnegative physical cost and $c\le V$. An identification contributes zero, so no negative exterior translation is used here. Also $|Q|\le C-1$ logical edges by the simple circuit of the two arcs. On $Q$ take the chosen intervals on its nonbare slots and bare price one otherwise. The new lower end $L$ is at least the new total at minima, hence at least $G$. The resulting interval with outside cost $c$ has signed cost at most
\[
                               c+\#\{\text{bare edges in }Q\}\le V+C-1.
\]
This proves (1). In particular the argument needs only the one newly inserted arc, regardless of the length of any other logical route in that atom.

The opening can be taken at bounded depth for fixed $V$. Along the sequence of earlier choices leading to the crossing body, each rigid opening uses at least two slots on its route, since its marker is absent and the restored graph is simple. It adds at least one unit outside the selected descendant. Each parallel opening uses two ordinary leads on the nonbare branch. All payments along that ancestral chain are disjoint. Hence at most $V$ prior body openings on the chain can precede the crossing. This depth bound is not needed for (1).

## Two hidden intervals on one rim

Use a rim of $m$ edges and the notation $W,D,r,\sigma$ of [visible rim](visible_rim.md). Thus $W$ is the **sum** of the chosen widths, $L_{\rm rim}=D+r,\ U_{\rm rim}=2D-\sigma$ and $2r+\sigma\le m$. Suppose
\[
                              W\ge12m .
\]
Call a slot hidden if $w_e\le W/6$ and the upper alternative of (3) there occurs in its true menu. Every hidden slot has a genuine empty middle with
\[
                 V_e=u_e+\sigma-1,\qquad G_e=\ell_e+W+\sigma+1.
\]
It is nonbare, so $V_e\le W/3+m$. If its descendant circumference bound is at most $W/6$, (1) gives a high interval $[L_e,2L_e-b_e]$ with
\[
                 L_e\ge G_e,\qquad b_e\le V_e+W/6-1\le7W/12 .
\]

There cannot be two such hidden slots $e,f$. Relabel so $L_e\ge L_f$. Use all other rim terms at their original intervals and $e$ on its high interval. This gives a reserve of width
\[
                        W-w_e-w_f+L_e-b_e\ \ge\ L_f .
\]
Thus we can add $f$ at either its cheap price $\ell_f$ or its high interval and still have an entire integer interval. The signed cost of this sum is at most
\[
            m+b_e+b_f-2(L_f-\ell_f)
                       \le m+7W/6-2(W+\sigma+1)<0 .
\]
This forces a dyadic on the actual rim. All choices were along different complete slots or alternative admissible prices of one slot. In particular no two visits to a common body were combined.

Consequently every hidden slot except possibly one contains a descendant opened atom of logical circumference **greater than $W/6$**. For the stronger reading of this assertion take for $C$ the actual maximum circumference below each separate slot. Descendant atoms from different immediate slots are distinct.

## A maximal-circumference choice

If the rim is one longest simple cycle in an opened atom maximizing logical circumference over the derivation, every descendant has circumference at most $m$. More generally it suffices that all slots of this rim have descendant circumference at most $W/6$. Under $W\ge12m$ at most one slot can then be hidden. There are fewer than six slots of width greater than $W/6$. The remaining slots have their whole actual extrema reachable by the visible enlargement. Thus, with the [ordinary margin hypothesis](visible_rim.md#consequences-of-a-true-margin), after at most six exceptions
\[
                  \sum p_e\le (4+\gamma)m/\gamma .                              \tag{2}
\]
Here $p_e$ denotes the true maximum. The possible exceptional dominant width in the visible enhancement bound is already among the removed large widths.

In particular take a sequence of these single longest logical rims with $m\to\infty$ and sample a uniform rim position. On indices with $W<12m$ the total chosen upper price is at most $m+2W\le25m$. On the other indices (2) bounds the total true maxima away from six sites. For every fixed truncation $K$ the omitted contribution is at most $6K/m$ to the average after truncation. Thus every stationary limit has **finite mean chosen lower and upper prices**, by monotone convergence. On the subfamily $W\ge12m$ the same conclusion holds for actual maxima. This first-moment claim does not require a single visible limiting line or any assertion of uniform integrability of the original finite lists.

A collection of much shorter rims in the same large atom need not have the same circumference comparison to its descendants. Nor has any bound on the absolute maximum of an exceptional price been obtained.
