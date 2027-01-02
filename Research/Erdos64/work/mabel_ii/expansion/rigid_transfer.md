# The spread obstruction occurs at a rigid opening

2 January 2027 UTC. We remove the parallel exception in [the circumference-scale selection](spread_obstruction.md). The extra ingredients are a count on one row of actual opposing alternatives and descent of a fixed deficit from half in a menu of sublinear interval width. There is no lower bound on the order of an individual logical skeleton in terms of a physical vertex count here.

## 1. Statement and inputs

Use the ordinary strict derivation and all uniform hypotheses of [the spread test](spread_obstruction.md#1-the-single-missing-inequality). For a true price set A put
\[
 p=\max A,\quad d=p-\min A,\quad f=|A|-1,\quad
 w=\max\{b-a:[a,b]_{\mathbb Z}\subseteq A\}.
\]
Use \(E=\max(b-2a)\) over the same intervals. At a raw v put
\[
 R(v)=\max\{2\sum_i d_i-\max_i d_i\},
\]
allowing zero and testing lists of proper raw descendants with all choices independently usable on one actual terminal path of v. We keep the actual prescribed joins on that path.

**Theorem.** Fix \(0<\zeta<1/10\), and put \(\eta=\min(\gamma/8,\zeta/2)\), \(\epsilon=\theta=\eta/8\), with \(\gamma\) as below. In any sufficiently large strict ordinary raw of maximum P with \(E<\epsilon P/2\), there is a **rigid** occurrence y with maximum q such that
\[
       q\ge c_\zeta P,\qquad E_y<\eta q/2,\qquad
                        R(y)<(1+\eta)q.                         \tag{1}
\]
Here and below large means large price, and positive constants and thresholds are independent of the unknown minimum order. The raw y may be the starting raw. In the application to the bivalent one-defect minimum, a block as above exists with \(P\) at least a fixed fraction of the physical circumference by [the chain test](spread_obstruction.md#4-at-the-scale-of-the-actual-physical-circumference). Thus one may replace P in the lower bound by the circumference, changing the constant.

Additional inputs and scope are as follows.

* Use [physical substitution](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), the [plain alternative comparison](../../astra63/interrupted_alignment.md#4-application-to-actual-nested-steps), and for the raw minima the [two-unit margin](../../astra63/cardinality_prices.md#2-uniform-data-including-at-a-turn), so \(2d\ge(1+\gamma)p+2\) at some fixed \(0<\gamma\le1\). Decrease the absolute \(0<c\le1/4\) so \(f\ge cp\) at every raw, by linear counting and the unit change. Use the [short proper exteriors](serial_pressure.md#3-uniform-physical-application) and the corresponding bound on all whole slot minima at the starting scale, including parallel alternatives.
* The only row estimates are [the aligned U/E bound](../../astra63/mixed_aligned.md#counting-lemma) and [the local estimate with one count](../count_fan.md#1-a-finite-local-estimate). They are used on integer positions with all pair tests justified in §4. We give the width calculation, using the [independent list bound](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) for movements with a unit change. The [uneven bound](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) and [one-correction inequality](spread_obstruction.md#2-a-bounded-cost-even-with-unbounded-arity) use genuine independently adjustable terms.
* These are implications on the cited written inputs, including their order, uniformity and finite-test qualifications. All comparisons in this note are inside bodies strictly below the one-defect minimum N. No comparison at N after adding a vertex, arbitrary deletion preserving 3-connectivity, or ordinary order substituted for N is used.

## 2. A fixed shortage of prices descends to a rigid opening

First take a raw or one nonbare serial slot of maximum Q with \(w=o(Q)\) and \(f/Q\le1/2-\kappa\), where \(0<\kappa<1/2\) is fixed. We prove that a rigid occurrence as in (1) exists at a positive fraction of Q with width \(o(Q)\) and \(f_y/q\le1/2-\kappa/2\). This part needs no exterior. We work uniformly on sequences with the stated width loss.

For any list of independently usable raw terms inside this menu or a descendant of it, \(\sum_i w_i\le w\) by adding actual intervals, so its length k is at most w. If a current parent has maximum t comparable with Q and the small terms in its list have maxima below \(r t\), write \(S_0\) for their summed maxima. Their summed diameter is at least \(S_0/2\) and their summed f at least c times their summed diameter. Uneven interpolation at height \(rt\) gives
\[
                      S_0\le 2w+48rt/c+4.                        \tag{2}
\]
This holds even for an empty guaranteed interval. Child widths are at most w by a fixed lift. Everything here remains true under repeated restrictions.

Starting at a menu of maximum t with density \(\rho=f/t\le1/2-\kappa\), expand every parallel node on one maximizing alternative, keeping **all** of that alternative's serial raw terms. For an initial slot take its full list first. Stop at every rigid raw. If already rigid, take it as the only leaf. No bare alternative maximizes at a parallel node, and the finite derivation decreases strictly. Let there be k rigid leaves of maxima \(t_i\) and a unary parallel nodes. A branching node of arity j pays at most \(j+1\) ordinary units, and a unary node pays exactly two. Summing \(j-1\) over the branching nodes gives at most \(k-1\). Allowing also a formal initial slot, we have
\[
      t=\sum t_i+2a+J,\quad 0\le J\le 4k+2,\qquad
                         f\ge \sum f_i+a.                        \tag{3}
\]
Indeed each unary step gains a fresh price. Its other alternative supplies a unit or an even power at least four. A unit is too small for the continuing alternative and a shared power would close to twice that power on the two alternatives. At branching steps use ordinary addition. The leaves are simultaneously usable and \(k\le w\), so \(J=o(t)\).

Fix \(\nu=\min(\kappa/4,c\eta/16)\). Take \(r=c\nu/1000\), using it also in (2) below. Then \(S_0\le\nu t/8\) for large Q at any fixed positive lower ratio \(t/Q\). Some rigid leaf with \(t_i\ge rt\) has \(f_i/t_i\le\rho+\nu\). Otherwise (3) gives
\[
       f\ge(\rho+\nu)(t-J-S_0)+(1-2\rho-2\nu)a>\rho t ,
\]
since the last coefficient is nonnegative. This also handles a single initial rigid leaf.

Write s for this leaf's maximum and \(\sigma=f_i/s\). If its R test fails to reach \((1+\eta)s\), we are done, with \(E_i\le w=o(s)\). Otherwise keep a witnessing list but discard the raw terms of maximum below \(rs\). By (2) the retained list has \(2\sum d_j-\max d_j\ge(1+\eta-\nu/4)s\). If every retained term had \(f_j/p_j\ge\sigma-3\nu\), the one-correction inequality would give
\[
       \sigma s+w\ \ge\
                    (\sigma-3\nu)(1+\eta-\nu/4)s-1.
\]
This is impossible, since \(\sigma\ge c,\ \sigma\le1,\ \eta\le1\) and the coefficient on the right exceeds \(\sigma\) by at least \(c\eta-7\nu>0\). In particular the retained list is nonempty.

Continue at one of those terms with lower ratio. Its price is at least \(r^2t\) and its density is below \(\rho-2\nu\). There can be fewer than \(1/\nu\) such reductions. For example the fixed price floor \(r^{2\lceil1/\nu\rceil+2}Q\) suffices for all the uses of (2) and (3). The last rigid leaf has the claimed deficit. There was no division by a density tending to zero and no iteration through an uncontrolled number of vanishing tolerances.

## 3. A parallel selection would force a long descent

Apply [the spread selection](spread_obstruction.md#3-keeping-all-terms-including-small-terminal-children) with \(\epsilon\) from §1. This gives v with maximum \(p\ge\delta P\), \(E_v<\epsilon p/2\) and \(R(v)<(1+\epsilon)p\). If rigid it already works. Otherwise expand the maximizing parallel tree as in (3), now stopping also at every child of price below \(\theta p\). At a tie either maximizing alternative works. Denote by m the number of expanded parallel nodes, by a and b the counts of small and remaining leaves, and by A and B the respective sums of their maxima. Then
\[
        b\le1/\theta,\qquad p=A+B+j,\qquad j\le2m+a+b-1 .
\]
Indeed the sum of all arities is the number \(m+a+b-1\) of tree edges. The remaining b leaves are rigid. If one of them already satisfies the R restriction of (1), its proper exterior of cost \(o(P)\) supplies the E restriction. An interval of excess at least that exterior would close to a dyadic. So assume each of them has an admissible list reaching the threshold.

Use all those lists together with the small leaves themselves. Fix the chosen route through each large leaf, allowing the indicated adjustments. It need not maximize anymore. These replacements are independent on the original maximizing template outside them. The single largest spread in the combined list costs at most the sum of the separate largest spreads plus \(\theta p\). The raw margin gives
\[
 \begin{aligned}
  (1+\epsilon)p>R(v)
      &\ge(1+\eta)B+(1+\gamma)A+2a-\theta p\\
      &\ge(1+\eta-\theta)p-2(1+\eta)m-(1+\eta)b .
 \end{aligned}                                                   \tag{4}
\]
Since \(\epsilon+\theta=\eta/4\), we have \(m=\Omega(p)\). At any depth the expanded nodes have summed maxima at most p and individual maxima at least \(\theta p\). There is a ray with \(\Omega(p)\) consecutive parallel steps between expanded nodes.

At each such step retain the child on this ray. The independent menu U of costs outside it on the chosen alternative has maximum \(\Delta\) equal to the drop of true maximum. A plain step has just that child and \(U=\{2\}\). Otherwise at least one other child occurs, giving a unit change and \(f(U)\ge c'\Delta\) for an absolute \(c'>0\). Indeed for k other children the units cost at most \(k+2\) and their f values add as lower bounds. These advances are the sums of both actual flanks.

Cut the parent and child prices into a fixed number of bands of length at most \(\theta p/16\). They decrease strictly, so only boundedly many moves cross a band boundary. One contiguous segment of \(\Omega(p)\) moves remains with total drop at most \(\theta p/16\). **The sum of its movement menus after the first step has width \(w'=o(p)\).** To see this, take a cheapest passage on the opposing alternative at the first step and the actual flanks there at maximum. The first price is \(o(p)\) by the whole-slot bound. The first flanks, all subsequent movement costs and the final raw price together with this opposition give one simple cycle by nested substitution. Take a power D in \([\theta p/4,\theta p/2]\). Subtracting any consecutive interval of the indicated movements and the fixed closing costs from D gives an interval inside \([\theta p/8,\theta p/2]\) for large p. The final raw has maximum at least \(\theta p\), initial distance and maximum gap \(o(p)\) by the [gap result](../../astra63/vanishing_gaps.md#theorem). Thus a width bounded below by a positive fraction of p gives an actual closure at D, proving the claim.

Apply the independent list bound of §1 to that sum, ignoring plain translations. Nonplain maxima through \(4w'\) sum to \(O(w')\), with only \(O(1)\) others. This application uses just the list bound with the width of its **own sum**, not a width estimate on the whole starting raw. For \(w'=0\) no such nonplain move occurs. Delete the first step and these boundedly many exceptional moves, then keep a contiguous segment of \(\Omega(p)\) moves. The total of the remaining nonplain maxima is \(o(p)\). There are \(l=\Omega(p)\) plain steps here.

## 4. The cost of the opposing alternatives

Use advance two at a plain step and fix an even advance at each nonplain step, available by the unit change. At the plain steps record positions \(x_i\) equal to half the accumulated advance starting with zero at the first plain step. They are strictly increasing and the length \(H=x_l-x_1+1\) of their integer range is \(l+o(p)\). At i write \(B_i\) for the whole menu of the other alternative, with maximum \(b_i\le p\). For each \(i<j\) all of
\[
                       B_i+B_j+2(x_j-x_i)                       \tag{5}
\]
are simple cycle lengths. Indeed take the two actual leads of the chosen branch at i, the fixed flanks in between, and the whole opposing passage at j. Close with the opposing passage at i. At a serial identification the common terminal is visited once. No two different choices at a single alternative and no third crossing occur in this cycle.

Choose a power S in \([l/64,l/32]\). Keep the units and any plain site offering an even power strictly below S on its opposition. Call all other positions holes. By (5) the aligned estimate gives \(H\le14h+8S+6\) with h holes. Only \(o(p)\) of them are missing positions. Hence \(\Omega(p)\) plain sites remain whose opposition is nonunit and has **least** dyadic at least S, since it has some dyadic by the strict comparison. In particular \(b_i\ge S\gtrsim p\). After a fixed loss we could require a common offered power since there are only a bounded number in \([S,p]\).

Each such \(B_i\) has consecutive width \(o(p)\), uniformly. Its own immediate continuing child at this plain step has maximum \(q_i\ge b_i-2\), minimum \(a_i=o(p)\) and gaps \(o(p)\). Add a longest interval of \(B_i\), of width z, to that child's prices and the two leads. If z reaches the largest gap the result contains a cycle interval of excess at least
\[
                       2z-b_i+q_i-2a_i-2 .
\]
This must be negative. If z is smaller than the largest gap the width conclusion already follows.

Now **a linear number** of these oppositions have
\[
                         f(B_i)\le(1/2-\kappa)b_i               \tag{6}
\]
for a sufficiently small fixed \(\kappa>0\). To check uniformity, group the maxima into the bounded number of dyadic bands \([T,2T)\) in this range. The positions \(2x_i\) have diameter at most \(2H=O(T)\). In each band the sites violating (6) have at least \(b_i/2-\kappa p\) prices in their whole range. By [the single-count estimate](../count_fan.md#1-a-finite-local-estimate), formula (2) with loss \(\kappa p\), their number is
\[
          O\big(\kappa p\log^2(2+1/\kappa)
                       +(1+1/\kappa)\log^2(2p)\big).
\]
The implicit constant is fixed before choosing \(\kappa\). First decrease \(\kappa\), then take p sufficiently large. This proves (6) on the required number. One can equivalently apply the asymptotic count on a contrary diagonal. This is an **upper** restriction on the number of almost half-full menus. No positive half-density premise is being imposed on the physical graph.

Apply §2 to each of these nonbare serial slots. Its Q is \(b_i\), its width \(o(Q)\), and its count satisfies (6). Each yields a rigid witness (1) at a fixed fraction of p. Moreover they are pairwise vertex-disjoint. In a parallel decision the opposite interior is disjoint from the continuing branch, and the two real leads at either end of the opposing interior separate the raw terms there from the two shared fork sites. Later choices are entirely in the earlier continuing child. Thus if the early exits of §3 fail, **at least a constant times P disjoint rigid witnesses** occur, each with a fixed deficit from half and with sublinear width. This finishes the theorem.

The expensive alternatives additionally supply one simple **free path** of length \(\Omega(P^2)\) by crossing successive chosen alternatives on alternating sides, with the genuine intervening tracks as in [the two-rail argument](fork_corridor.md#two-distinct-rails-for-the-free-path). Both leads of every selected plain step advance strictly. Only (5), testing two alternatives at a time, supplied a cycle claim.

## 5. What this buys at the minimum

On the inputs of [the bivalent application](spread_obstruction.md#4-at-the-scale-of-the-actual-physical-circumference), take the true rigid y given here. By [whole-slot substitution](spread_obstruction.md#6-whole-slots-at-the-selected-witness), on every fixed number of whole nonbare slots traversable together at y we have
\[
                   2\sum p_g-\max p_g < (1+\zeta)q.              \tag{7}
\]
There are at most two at or above \((1+\zeta)q/3\), necessarily incompatible when two occur. Those at or above \((1+\zeta)q/7\) meet a bounded set of centers, with [the one-center restriction](marker_four.md#7-a-single-active-center-per-remaining-region) after the specified bounded deletion. This applies unconditionally with respect to whether the **first** selected obstruction was parallel.

Here is a more precise version of the dominant-child alternative. On a maximizing route at y take the k raw terms of maxima \(q_i\) and spreads \(d_i\), and the number B of bare logical edges. For \(k>0\) let j realize the largest spread. Put \(S=\sum_{i\ne j}q_i\). The minimum on j is \(o(q)\) by the whole-slot bound in y. The other terms obey the two-unit margin. Consequently
\[
 \begin{aligned}
  R(y)&\ge q_j-o(q)+(1+\gamma)S+2(k-1),\\
  q&\le q_j+S+B+2k,\qquad
  \gamma S < B+\eta q+o(q)+2,\\
  q-q_j&\le B+2S+2 .
 \end{aligned}
\]
For the last inequality use \(q_i\ge2\). If there are no terms, \(B=q\). Thus for each fixed \(0<\lambda<1\) one can choose \(\eta\) sufficiently small (by decreasing \(\zeta\)) that on **every** maximizing route either B is at least \(\gamma\lambda q/16\) or one actual child has maximum at least \((1-\lambda)q\). For instance take \(\eta\le\gamma\lambda/16\). This is a statement about a simultaneous actual price template.

It now suffices to reverse the R inequality by a fixed positive margin at the relevant **rigid** occurrences only. The two alternatives above still permit long bare routes or almost all price in one child. Neither has been excluded. The separate no-bivalent branch and \(N\le n\le2N-1\) transfer retain the hypotheses in the earlier argument. No qualifying induced region, vertex ceiling or numerical order cutoff follows yet.

[Control program](rigid_transfer_check.py) and [receipt](rigid_transfer_check.txt) cover the join and spread payments, deficit descent, the row coordinates on actual simple paths and cycles, and the interval calculation. They do not certify the external graph or asymptotic inputs.
