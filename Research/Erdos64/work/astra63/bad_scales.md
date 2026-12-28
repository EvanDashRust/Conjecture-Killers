# The necessary terminal price scales of bad full bodies

Under [single-body feedback](singleton_test.md) the unrestricted test needs a condition on actual full bodies. Here is a constraint that applies directly to those bodies, with **no assumption on the fixed-data ceiling as a function of its inputs**. We use the physical decomposition, charged margin and unit theorem of [first failure](first_bad_slot.md). Fix \(0<\delta<\gamma\le1\). For a body P write \(m(P)=1+\max L(P)\) and \(Y_P=2+L(P)\). Say P fails at slope \(\delta\) if no interval in \(Y_P\) has excess at least \(\delta(m(P)+1)\). No cutoff has entered this definition.

Suppose the full body class at order below N is unbounded. Thus \(N=\infty\). Failures at this slope have arbitrarily large m, since otherwise [the single-body criterion](singleton_test.md#a-sufficient-finite-test-with-no-word-enumeration) and one fixed-data regional round would bound the whole class. For each integer \(s\ge4\), take a failure P of **minimum body order** among those with \(m(P)>s\). It can have arbitrary depth and maximum degree. Let d be the largest logical length of any terminal route in its own opened skeleton, and \(M=m(P)+1\).

Then
\[
                         M=O_{\gamma,\delta}(d+s\log(2s)).          \tag{1}
\]
In particular, either a sequence of actual failures has \(d=\Omega(M)\), or there is a \(C<\infty\) such that **for every sufficiently large s** an actual failure has \(s<m(P)\le C s\log(2s)\). In the second case one can keep the minimum-order choice just made. Failure cannot occur solely in unboundedly separated price bands and on routes of vanishing logical fraction simultaneously.

The statement about minimum-order failures and (1) holds for any hereditary subfamily closed under taking ordinary child bodies, provided it has arbitrarily large failures. For a uniform bound on physical maximum degree, the \(s\log(2s)\) in (1) can be replaced by s. In that case the second alternative gives \(s<m(P)\le C s\). These are alternatives, not exclusions of either case.

## Proof

Every immediate ordinary child with charged maximum \(m_i>s\) passes its own slope test, by minimality. Its charged set \(X_i=1+L_i\) therefore has an interval with excess at least \(1+\delta(m_i+1)\). Call those children large. No interval is presumed for any child of maximum at most s.

For any multiset of the small children the sum has a full interval of excess at least \(\gamma\sum m_i-K_s\), where \(K_s=O_\gamma(s\log(2s))\), by [physical logarithmic amplification](logarithmic_amplification.md#physical-conclusion-with-arbitrary-sizes). This includes the zero empty sum. The bound applies to genuine terminal spectra with two bivalents and arbitrary other degrees. For bounded degree, [the path-incidence theorem](path_incidence_spectrum.md) instead gives a uniform lower bound \(|X_i|-1\ge c m_i\) for some \(c>0\) depending on the degree cap. For bounded maxima one decreases c using the unit pair. The [unequal sizes lemma](atom_clock.md#many-terms-of-unequal-sizes) uses just this density bound with gcd one and yields a loss \(K_s=O_c(s)\). A purely numerical allowance \(K_s=(1+\gamma)s^2\) works by reserving up to s unit pairs as in [linear pressure](first_body_pressure.md#a-simultaneous-small-term-allowance).

On every circuit C of this opened skeleton, take the actual slots with all children in their series lists. The shift in the physical length is \(|C|-z_C\le |C|\), including all bare edges. Each large term pays \(\delta m_i\), and the small terms pay \(\gamma\sum_{\rm small}m_i-K_s\). Avoiding dyadics gives
\[
                \delta\sum_{i\ {\rm on}\ C}m_i< |C|+K_s .
\]
By 2-connectivity and the longest cycle linkage, \(|C|\le2d\), and each slot is on such a circuit, also at a dipole. Thus **every individual child** satisfies \(m_i\le(2d+K_s)/\delta\).

Take a maximizing route, of actual logical length l possibly smaller than d. Include the final two leads, so
\[
                       M=u+\sum m_i,\qquad u=2+l-z\le 2+d.
\]
On this route now retain the \(t=\lceil1/\delta\rceil\) largest large terms at their qualified intervals, or all of them if fewer. As soon as t of them have been used, the combined width reaches every remaining large diameter. Add each of those remaining terms by its two extrema. They contribute their full margin \(\gamma m_i\). Use the small-term bound on all small terms and finally translate by u. The failure condition then gives
\[
     (\gamma-\delta)M
       <(\gamma-\delta)t(2d+K_s)/\delta+(1+\gamma)(2+d)+K_s .
\]
This proves (1). In particular if the selected first failures have vanishing \(d/M\), the implicit constant on d can be absorbed and the assertion holds for every sufficiently large s.

## A further condition on the comparable-scale alternative

Take a sequence of these failures with \(d/M\to0\), now in the bounded-degree variant. Write \(m_*\) for the largest individual charged child maximum on **one maximizing route**, taking zero if none. Then \(m_*=\Omega(M)\). Indeed applying the same linear-loss plateau to all the terms of that route with bound \(m_*\) gives
\[
                 (\gamma-\delta)M<(1+\gamma)(2+d)+O(m_*).
\]
Thus the small logical route cannot produce its high price by a sum of arbitrarily small independent charges. The analogous unconditional lower bound is \(\Omega(M/\log(2M))\). These last observations hold even without minimality.

If the maximum-degree restriction is imposed from the start, unboundedness of its class alone already gives unbounded failures *within* that class. Indeed every immediate child stays in the class, so if there were none beyond a fixed s the small-term calculation and the first part of [the singleton test](singleton_test.md) would give universal word control on the class. The same fixed-data regional theorem then bounds every body in it. No inference about a smaller value of the global minimum N is used.

## What this leaves

A complete exclusion would still need to address the long logical route case and the possible sequence of failures at every indicated scale. The latter demands actual full-star two-terminal inputs. An arbitrary multiset model, or a supplied example with an arbitrary number of extra bivalents, does not meet the hypothesis. The minimizing order in this argument ranges over bodies beyond a chosen price threshold. The global minimum N stays fixed throughout.
