# One finite window deciding the existence of a bad singleton above s

For inputs and comparison with the two latest numerical grammar tests, see [the explicit loss](explicit_slot_loss.md). The search below concerns a fixed threshold. It has not been run.

This combines the [first-failure test](first_bad_slot.md), [single-body formulation](singleton_test.md), [weighted pressure](first_body_pressure.md) and [critical scale argument](bad_scales.md). Use the full-body order license \(<N\). Fix an integer \(s\ge4\), a rational charged margin \(0<\gamma\le1\) licensed on the whole class, and rational \(0<\delta<\gamma\). A failure means that \(m(P)=1+\max L(P)>s\) and \(Y_P=2+L(P)\) has no interval of excess at least \(\delta(m(P)+1)\). Write \(t=\lceil1/\delta\rceil\).

## Compute a loss on the bottom alphabet

Enumerate just the small full bodies with \(m_i\le s\) using the explicit [terminal order cutoff](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). For \(1\le k\le s\) run through all k-term multisets of their charged menus \(X_i\). Compute
\[
 K_s=\max\left(0,\ \max\left\{
        \gamma\sum_i m_i -
        \max_{[a,b]\subseteq\sum_i X_i,\ b-a\ge w_k}(b-2a)
                              \right\}\right),
 \qquad w_k=\begin{cases}s&k=s,\\0&k<s.\end{cases}
\]
The outer maximum ranges over the tested multisets and defaults to zero with an empty alphabet. By unit pairs every inner test is nonempty. This loss works on **all** longer words. Indeed reserve s terms, use the interval just found, and insert the other terms one by one by their two extrema. This creates no gap and pays their full margin.

One can instead use \((1+\gamma)s^2\) without computing the exact allowance, by using the unit pairs. The exact \(K_s=O_\gamma(s\log(2s))\) by [logarithmic amplification](logarithmic_amplification.md). Indeed when \(k=s\), if the resulting width is below s then the total width was itself \(O(s\log(2s))\), so by the margin the total of the maxima is also \(O(s\log(2s))\). The unit pairs suffice in this case. With bounded physical degree the same argument gives \(K_s=O_\Delta(s)\) by [linear ordinary spectra](path_incidence_spectrum.md) and [unequal-size addition](atom_clock.md#many-terms-of-unequal-sizes). No evaluation of the constants behind these rates is required for the finite calculation.

## The one regional test and the one window

Put
\[
   J=\left\lceil 1+\frac{s}{\delta}+
                    \frac{K_s+1+\delta}{\gamma-\delta}\right\rceil.
\]
Run [the regional search](regional_rounds.md) at \(J,\delta\), obtaining B. Define
\[
   H_s=\left\lceil
      \frac{t(B+K_s)}{\delta}
         +\frac{(1+\gamma)(B+2)+K_s}{\gamma-\delta}
   \right\rceil .
\]
Thus \(H_s=O_{\gamma,\delta}(B)\) with the explicit regional scale \(B=60u^5,\ u^3\ge16J(1+1/\delta)\). These formulas are actual bounds, with B obtained from the indicated finite exclusion. No constant implied by big O is needed to run them.

**Equivalence.** There is a failure above s if and only if there is one in the window \(s<m(P)\le H_s\) with every immediate outgoing slot passing at these \(J,\delta\).

Only the forward implication needs proof. Take a failure of minimum order, then minimum size. Every proper constituent with \(m_i>s\) has an interval in \(X_i\) of excess at least \(1+\delta(m_i+1)\). In any outgoing slot using such constituents, if their total \(m_i+1\) reaches \(s/\delta\), their intervals together span at least s. Add the smaller terms at their extremes. Otherwise an unshifted slot maximum above J requires \(\sum_{\rm small}m_i\ge(K_s+1+\delta)/(\gamma-\delta)\). The small terms then supply excess at least \(\delta\sum_{\rm small}m_i+1+\delta\), by the finite allowance. Adding the other intervals and translating by one still works. All identifications improve the inequality. This puts every outgoing slot inside the regional test and gives logical skeleton order \(\le B\).

On every circuit of that skeleton, including a dipole, the sum of the charged maxima of the constituent bodies is at most \((B+K_s)/\delta\), by adding their intervals and paying the true joins as in [the critical scale proof](bad_scales.md#proof). Every child occurs on such a circuit. On a maximizing terminal route reserve up to t largest large terms with their intervals, and add any further large terms by extrema. The latter operation is possible because the t widths sum to at least the next maximum. Pay \(K_s\) on the small terms. For \(M=m(P)+1\), failure gives
\[
      (\gamma-\delta)M<
      (\gamma-\delta)t(B+K_s)/\delta+(1+\gamma)(B+2)+K_s .
\]
This proves the desired window. Neither a route-height bound nor an order constraint on a newly constructed ancestor was used.

If no numerical global margin is being assumed, compute a small-term margin from the first alphabet, e.g. \(\gamma_s=2/s\) with \(\delta=1/s\). Use the displayed formula for J with these data. Use \(\lceil1+2J(1+1/\delta)B\rceil\) for the window cutoff by [the direct averaging argument](first_bad_slot.md#proof-that-the-checks-suffice). This version needs the margin **only on the alphabet through s**. In the global-margin version one can also take the smaller of the two applicable window bounds.

The finite window is tested using genuine bodies by order up to \(U(H_s-1)\), restricting again to \(m\le H_s\), including the exact comparison row through each candidate's order. The terminal test uses the actual two bivalent vertices of each qualifying graph. If no failure occurs, every word passes at \(J,\delta\) by the same two cases, and the actual defect order is bounded as in [the final application](first_bad_slot.md#what-passing-implies-at-the-actual-minimum). If one occurs but \(Y_P\) misses all dyadics then adding the real bivalent yields a one-defect witness outright.

This decides a **fixed** singleton threshold under the written regional inputs. It leaves open a failure with a dyadic but inadequate interval at every threshold. The latter case entails \(N=\infty\), yet it need not announce itself in any one finite window. The distinction is the unresolved global feedback question.
