# Linear pressure at a first violating body

Assume the [first-failure setup](first_bad_slot.md) at fixed \(0<\delta<\gamma\le1\) and variable \(J\ge1\). Here use a charged margin \(\gamma\) licensed on **all** constituent bodies. A **first body** in this note has actual outgoing slots each passing at \(J,\delta\), but its own \(2+L(P)\) fails at those parameters. Write n for the order of its immediate logical skeleton, with \(n=2\) for a dipole, and
\[
             p=2+\max L(P),\qquad r=\lfloor J\rfloor,
             \qquad t=\lceil1/\delta\rceil .
\]

There is an effective allowance \(K_J\) given below with \(K_J=O_\gamma(J\log(2J))\) under [logarithmic amplification](logarithmic_amplification.md). An unconditional numerical choice relative to the margin and unit comparison is \(K_J=(1+\gamma)rJ\). Then
\[
 \boxed{\displaystyle
        p\ \le\
          \left(\frac{t}{\delta}+\frac1{\gamma-\delta}\right)
               \big((1+\gamma)(n+2)+K_J\big).
       }                                                       \tag{1}
\]
One may also replace n by \(2d_{\rm log}\), where \(d_{\rm log}\) is the **largest** number of real logical edges on any simple terminal route. Thus losses do not multiply the logical order by the slot cutoff J. A violation at \(p/(J\log(2J))\to\infty\), for fixed \(\gamma,\delta\), requires an immediate skeleton with \(\Omega_{\gamma,\delta}(p)\) logical vertices.

## A simultaneous small-term allowance

For a real slot e write \(A_e\) for its entire price set, \(p_e=\max A_e\), \(a_e=\min A_e\). The margin on each charged body in a slot and the shift by \(1-z_e\) give
\[
                   p_e-2a_e\ge \gamma p_e-(1+\gamma).           \tag{2}
\]
This includes a bare edge. A nonbare slot has a unit change by the physical terminal theorem. For a multiset I of small actual slots (\(p_e\le J\)), the ordinary sum offers an integer interval with excess at least
\[
                      \gamma\sum_I p_e-(1+\gamma)|I|-K_J.     \tag{3}
\]
To see the numerical version, reserve up to r nonbare terms, using a unit pair on each, and keep all bare prices. If any terms remain, the interval has width r and every remaining diameter is at most r, so on each of these terms use the two extrema to extend it fully. Each reserved term's unit pair costs at most \((1+\gamma)J\) in the comparison with (2). This proves (3), including the empty sum.

For an alternative computable \(K_J\), enumerate the genuine nonbare small slots. A small real slot uses at most r bodies, each of charged maximum at most \(r+1\) by nonnegative physical joins. The [terminal order cutoff](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) makes this a finite list. Check the complete slot graph has order strictly below N by the no-witness row. For each word with \(1\le k\le r\) such slots compute the least nonnegative loss in (3), demanding width at least r if \(k=r\). Take the maximum with zero across this finite list, and the minimum with the numerical bound. The width clause is feasible by unit pairs. Any longer sum starts with r such terms and then extends fully with every remaining term. This is why the finite loss works universally.

This latter allowance is \(O(J\log(2J))\) uniformly. The small slots are real, connected, have at most two vertices below degree three, and their nonconstant spectra have difference gcd one. By logarithmic amplification at width bound J, their sum has an actual integer interval with total endpoint losses \(O(J\log(2J))\). If the total width is at least this loss plus r the width clause holds. Otherwise (2) and \(p_e-2a_e\le p_e-a_e\) do not by themselves force a width-r interval, but using k unit pairs costs only \(O(\sum p_e)\), and \(p_e\le(2(p_e-a_e)+1+\gamma)/(1+\gamma)\) by (2). As \(k\le r\), this is \(O(J\log(2J))\) as well. This use of the signed terminal growth theorem is for the rate only.

## Circuits pay the extreme prices

For each circuit C use (3) on its small terms and the passing intervals on the others. The lifted menus are independent on this one simple circuit. Their summed excess must be strictly negative because a nonnegative excess would give a dyadic. In particular
\[
                \delta\sum_{e\in C}p_e < (1+\gamma)|C|+K_J.    \tag{4}
\]
This includes a parallel atom's two alternatives together. Every slot is on a circuit avoiding the marker. Consequently
\[
                  p_*:=\max_e p_e\le ((1+\gamma)n+K_J)/\delta.
\]
One can use \(2d_{\rm log}\) here instead of n. At a rigid atom the opened graph remains 2-connected. Indeed deleting a site leaves the original 3-connected graph 2-connected, so also connected on removing the marker. From the two ports link disjointly to a longest logical cycle at distinct contacts. Its longer arc and the links form a simple terminal route of length at least half that cycle. The dipole case is immediate.

There is a useful distributional improvement. In **every** logical subgraph G, the sum of \(p_e\) on its nonbridge edges with \(p_e>2K_J/\delta\) is at most \(2(1+\gamma)|E(G)|/\delta\). Indeed every circuit using one such edge pays its own \(K_J\) in (4). This yields \(\sum_{e\in C}p_e\le2(1+\gamma)|C|/\delta\) on circuits using one of them. Apply the random even-subgraph argument to these circuits while charging zero on the other circuits. No weight bound on bridges is used.

## The terminal route pays all except a fixed number

On a maximizing terminal route of the body, denote its logical length by l, so \(p=2+\sum_{\rm route}p_e\) and \(l<n\) or \(l=1\) in a dipole. Use (3) for the small terms. Among all larger terms reserve the t largest, or all of them if fewer. Their passing intervals contribute excess at least \(\delta\sum_{\rm reserved} p_e\). If any other large term remains, these intervals together already have width at least its maximum, since each reserved width is at least \(\delta p_e\). Add every remaining large term by its two extrema, now paying the stronger coefficient \(\gamma\) in (2). The interval obtained is physically available on the one route.

The translation by two adds two to the maximum and subtracts two from excess. Failure at p therefore requires
\[
                 (\gamma-\delta)p
                 <(\gamma-\delta)t p_*+(1+\gamma)(l+2)+K_J.
\]
With (4) this proves (1). The route's logical length is also bounded by \(d_{\rm log}\), giving the asserted variant. In particular when \(p/(J\log(2J))\) diverges there is a terminal route with \(\Omega_{\gamma,\delta}(p)\) logical sites even though the parent could have far more than p sites. For that alternative one may choose a **fixed-factor optimum** among paths between the two terminals. Give the objective the expanded length plus \(\beta\) per logical edge. If \(p\le C'd_{\rm log}\) choose \(\beta=2C'\). The optimum must retain at least half of \(d_{\rm log}\), by comparing it to a route of that logical length and bounding its own physical contribution by p. As in [packing cost](packing_circuit_cost.md) this controls order switches at a fixed loss, with no claim of exact unweighted optimality.

One can keep the actual sum of the largest at most t route terms instead of \(t p_*\).

## Reduced catalogue size

Use a returned B as in [the fixed-data rounds](regional_rounds.md). Replace the catalogue cutoff H of [the first-failure test](first_bad_slot.md) by the smaller of H and
\[
 \left\lceil\max\left\{
        J/\delta,\quad
        \left(\frac{t}{\delta}+\frac1{\gamma-\delta}\right)
           ((1+\gamma)(B+2)+K_J)\right\}\right\rceil .
\]
Indeed in a failure of minimum largest constituent order, if any constituent fails individually, it is a first body, and its singleton failure alone suffices. Otherwise every constituent passes individually. One term with maximum at least \(J/\delta\) then absorbs all small terms after adding the other individually passing large terms, by the same width argument. So in that case every constituent is below \(J/\delta\), and the residual word bounds apply.

At the explicit regional scale \(B=60s^5,\ s^3\ge16J(1+1/\delta)\), this gives a cutoff \(O_{\gamma,\delta}(B)\) for fixed margin and slope by the computable version of \(K_J\). This uses no search through all decomposition heights. A successful test at some actual fixed parameters is still required.
