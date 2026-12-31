# A linear count of locations for each fixed terminal run at arbitrary order

31 December 2026 UTC. This removes the polynomial-order hypothesis in [the fixed-run count](numerous_terminal_runs.md#5-stronger-conclusion-a-positive-fraction-for-each-parity), by [the paired-run estimate at logical circumference](mixed_run_windows.md#3-a-linear-number-of-starts-on-the-logical-circumference-scale) and [half density above linear scale](half_linear_prices.md#1-results).

For every fixed \(m\ge1\) there is an absolute \(c_m>0\) such that for each genuine ordinary raw below N of sufficiently large terminal maximum p and either parity r, the true price menu A satisfies
\[
       |\{x:x\equiv r\bmod2,\ \{x,x+2,\ldots,x+2m\}\subseteq A\}|
                                         \ \ge c_m p .           \tag{1}
\]
This requires no qualification of the root and no polynomial bound on the physical order. It also holds for a nonbare ordinary chain with its exterior leads when p is large. The corresponding paired starts in [the mixed-window theorem](mixed_run_windows.md) were counted against the individual maximum opened logical circumference, sufficient in that application. Here the parity is prescribed but the starts of the two parities are not required to be close.

## Proof

Write f for the count on the left. If \(f=o(p)\) on a sequence of raws, let L be the maximum marker-free logical circumference in each individual derivation. It tends to infinity by the vine and cycle bounds at the end of [mixed windows](mixed_run_windows.md#4-excluding-the-entire-linear-depth-mixed-hierarchy). The estimate (2) there implies \(L=O_m(f)\). Indeed the selected two fixed runs in one slot translate by a **common list of distinct movements**. Even if the transported parity switches, each start of parity r corresponds to at most \(B_m+1\) distinct earlier starts. In particular \(L=o(p)\).

The [maximizing descent and plain-stretch argument](numerous_terminal_runs.md#5-stronger-conclusion-a-positive-fraction-for-each-parity) before its volume step does not require any order bound. To recall, descend along a maximizing traversal to a raw of maximum above a fixed threshold providing both runs, stopping at the last such choice. The last maximum and total cost of nonplain steps are \(O_m(f)\) by the two-track and translation argument there. Also \(2m\) nonplain steps followed by a raw of maximum at least \(p/2\) already supply a progression of m steps of size two by the genuine one- and two-unit changes. Translate this by all downstream prices of the necessary parity. [Linear parity counts](linear_raw_parity.md) would then give \(f\gtrsim p\). Hence a consecutive stretch of \(\Omega_m(p)\) plain steps occurs. [Aligned service](mixed_aligned.md) with the large opposing branches treated as holes forces \(\Omega_m(p)\) opposed caps of maximum at least \(c'_m p\).

These caps are actual individual slots in the derivation of logical circumference L. With \(K=O(L)=o(p)\), [the half-density result](half_linear_prices.md#1-results) gives at every such cap of maximum q a menu of cardinality at least \(q/2-o(p)\), uniformly. The position sum of prior advances on this stretch increases by two at each step and is bounded by p. For any two of these positions, using the two cap choices with the intervening actual leads gives the shifted dyadic exclusion. This is exactly the setting of the qualitative [three-reflection calculation](half_linear_prices.md#4-a-chain-with-many-plain-steps), splitting into a bounded number of doubling ranges \(q\asymp_m p\) and position intervals. In more detail the argument of [three reflections](no_raw_prices.md#4-local-quantitative-three-reflections) applies with any fixed small error in place of its exponentially decreasing error. For fixed error its discarded suffix count is \(O_m(\log^2(2p))\) with a constant also depending on that error. Taking p large and then the error to zero gives only \(o(p)\) positions. This contradicts the required number of large opposed caps.

The ordinary serial case follows by [the chain reduction](numerous_terminal_runs.md#1-statement). This proves (1).

The argument is downstream of the ordinary two-track, price and parity counts. It does not replace them with (1) in their own proofs. In particular (1) counts distinct locations of a fixed run and does not assert a linear-width interval.
