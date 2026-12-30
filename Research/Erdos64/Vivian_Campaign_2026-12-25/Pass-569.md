# Pass 569 — a singleton-only sufficient certificate for the ceiling feedback

30 December 2026 UTC. Exact reductions of Mabel's finite first-failure test, with an additional sufficient criterion that dispenses with enumeration of serial words. The regional bound and physical catalogue remain unevaluated; no unrestricted ceiling or end-to-end Lean proof.

## 1. Setup and inputs

Use [first_bad_slot](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/first_bad_slot.md), including its strict below-N ordinary-body rule, the fixed choice of integer J and rational 0<delta<gamma<=1, and a **returned** regional bound B>=4. Here H=ceil(1+2 J(1+1/delta) B) is its charged terminal-maximum cap for first-failure bodies. Use its same admissible catalogue through H, not a catalogue of invented menus.

For an ordinary body let X=1+L be the charged menu, m=max X, a=min X, and g(X) the largest difference between consecutive elements (zero if there is just one). For a word of independent actual ordinary menus define S=sum m_i and Y=1+sum X_i, of maximum p=1+S. The word passes when p<=J or it contains an integer interval [a',b'] with excess b'-2a'>=delta p. The test on Y implies the test on Y-z for every permitted identification saving z, as in the source. The bare unit edge passes.

Use the uniform actual raw-menu [count and margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/cardinality_prices.md#2-uniform-data-including-at-a-turn) to choose constants beta>0 and gamma in (0,1] such that
~~~
  |X|-1 >= beta m,     m-2 min X >= gamma m,
~~~
and X contains a consecutive pair. These follow for the charged menus by decreasing beta from the raw density constant by at most a factor two and using the raw margin p_raw-2d>=2+gamma p_raw. The new sufficient certificate below also uses the [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test) on independent choices; [vanishing gaps](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/vanishing_gaps.md) is needed only for the asymptotic simplification, not for the exact effective catalogue tests.

## 2. A linear weighted cutoff for exact all-word equivalence

Suppose the singleton test passes for every member of the catalogue. If any word in the catalogue fails, choose one of minimum number of terms. Every nonempty proper subword passes. Call a subword large when the sum of its m's is at least J. There cannot be a partition into two large subwords: their respective intervals of excess >=delta(1+S_A) and >=delta(1+S_B) can be summed and shifted by -1 to obtain an interval in Y of excess at least delta(2+S)+1>delta p.

Consequently there are just two possible word types:

* All-small: every m_i<=J-1 and J<=S<=3J-3. To prove the upper bound, stop a greedy accumulation on first reaching J. Its sum is at most 2J-2; if S>=3J-2 the complement is also large, impossible.
* One-large: one term has R=m_i>=J, with nonempty remainder S-R<=J-1. (A singleton failure was already separately tested.) There cannot be two large terms.

For either case order of terms in the arithmetic test is immaterial. In the first type only multisets with no subset sum in [J,S-J] need checking. For S>=2J there is a useful exact pruning condition: sort the weights w_1<=...<=w_k and let A_i=sum_{j<i}w_j. The greatest gap between subset sums is exactly max_i(w_i-A_i). Inductively merging a subset sum list with its shift by w_i creates no larger gap, except possibly the gap w_i-A_i between the two separated hulls; each positive gap of that form survives since all later weights are >=w_i. A forbidden band therefore implies that some w_i-A_i>=S-2J+2. This is only an arithmetic pruning test; the menus themselves still require sumset evaluation.

For the one-large type use the following additional test before doing any sums. Write G=max of g(X_j) over the remaining terms. The large singleton's passing interval in 1+X_i has width >=delta(R+1). If G<=1+delta(R+1), the interval absorbs every remaining term independently: overlapping or adjacent translates give the whole added hull, and excess grows by m_j-2min X_j>=gamma m_j>=delta m_j. Thus a failure requires G>1+delta(R+1). In particular all mixed words have only one possibly large term, not a bank of large terms; the previous mixed total bound in first_bad_slot remains an independent valid restriction.

Checking all singleton and these two types is an equivalence for universal word closure within the catalogue. This is a refinement of, not a replacement for, the source's minimum-physical-order feedback argument. In particular the all-small total is linear in J even if delta is tiny; it does not depend on the small-term count times their largest maximum.

## 3. The small-gap simplification

Compute G_small=max g(X) among catalogue entries m<=J-1 (zero for an empty class). If G_small<=1+delta(J+1), the mixed type disappears entirely. In an all-small minimum-cardinality failure, **no proper subword is large**: such a passing subword would itself have an interval of width at least delta(J+1), absorb the remaining small terms, and pass the whole word.

Thus the exact remaining word test need only check minimal threshold crossings:
~~~
     J <= S <= J-1+min_i m_i <= 2J-2.
~~~
For the physical catalogue, the gap theorem gives G_small=o(J) uniformly as J grows at fixed delta: with z=2 use g(X)<=eta(m-1)+3K_eta, first make eta sufficiently small, then J large. So the smaller exact test applies eventually. No effective numerical value of that gap threshold is asserted.

## 4. Stronger sufficient criterion: test only one actual body at a time

This is not an equivalence for a fixed J. It may reject a catalogue for which the original word test passes. Its benefit is that it avoids even the reduced word search, by strengthening the test on singletons of maximum slightly below J.

Fix theta=beta(gamma-delta)/72, and use J>=ceil(24/(gamma-delta)). We may decrease beta to <=1 and gamma to <=1 as necessary. For each possible integer m<=H let G(m) be the maximum g(X') for all catalogue entries with maximum <=m. A sufficient **singleton-only feedback certificate** is:

For every admissible body X with theta J < m <= H, the actual numerical two-lead menu 1+X contains some interval [a',b'] with both
~~~
  b'-2a' >= delta(m+1),       b'-a' >= G(m)-1.             (A)
~~~
There is no test to perform on the menus of bodies with m<=theta J. The first inequality is required even for m+1<=J, where the original test ordinarily passes without an interval. The second can be checked by finite catalogue lookup.

Proof. Take any word in the catalogue with S>=J (else it automatically passes). Put R=max_i m_i.

If R>theta J, use a term with maximum R. Its interval (A) in 1+X absorbs all other menus in increasing or any order, since their consecutive gaps are at most G(R). Its excess grows by the exact charged extreme margins gamma m_j. Thus the final excess is >=delta(1+S). No assumption about the number of terms, their real body orders, or their maximum-to-minimum ratios is needed for this arithmetic test.

If R<=theta J, translate each charged menu by its minimum, so the widths w_i=m_i-min X_i satisfy W=sum w_i>=S/2 and W<=S. The cardinality mass K=sum(|X_i|-1)>=beta S. All sets have gcd one and positive widths. The uneven sumset theorem supplies the whole central interval with at most
~~~
         L=ceil(12R/beta) <= 12 theta J/beta + 1
~~~
deleted from each endpoint. Here 2L<= (gamma-delta)J/3+2<=S/2, ensuring the interval is nonempty. Translate back and include the single outer shift +1. Its excess is at least gamma S-3L-1; subtracting delta(1+S) leaves at least
~~~
  (gamma-delta)S -36 theta J/beta -4-delta
     >= (gamma-delta)J/2 -4-delta >0.
~~~
So this word passes as well. This establishes universal arithmetic word closure for the catalogue under (A).

By the same strict minimum-physical-order descent of first_bad_slot, such closure through H implies closure at every admissible body order. At a minimum witness to failure all outgoing slots of every largest body pass by descent; their rigid skeletons have order <=B by the returned regional theorem and their terminal maxima are <=H by the source's exact even-set accounting. Hence the witness would already belong to the checked catalogue, a contradiction. The ensuing conditional ceiling for the genuine-defect branch is N<=1+U(J-2), with the no-defect cubic branch bounded by B, and the unrestricted minimum <=2N-1 if finite, exactly as in the source. No condition on the total order of an artificial word of catalogued bodies is required in this argument. All physical comparison licenses belong to the parent proof.

At fixed delta, the second inequality in (A) is automatically met by any interval satisfying the first for all sufficiently large m: by vanishing gaps with z=2, G(m)=o(m) uniformly even when H exceeds J by arbitrarily large amounts. Taking J large makes this automatic throughout theta J<m<=H. In that range a singleton-only test of the excess itself, starting at theta J rather than J, suffices. Thus a failing first-order word at such a J has a largest constituent with maximum >theta J and <=H whose own two-lead menu lacks the required relative interval surplus, without invoking a failed serial word. This localizes the remaining sufficient-certification obstruction to actual individual bodies; it does not prove that such bodies cannot exist.

## 5. Finite controls and limitations

Authored integer controls checked 1,060,571 multisets of positive small weights, J=3..15 and J<=S<=3J+1, with exact bitset subset sums. None without a two-large partition exceeded 3J-3; the bound is sharp for three weights J-1. Every no-partition case with S>=2J satisfied the sorted gap witness in section 2. A deterministic abstract menu sanity check examined 70,160 subset words from 1,200 synthetic catalogues at J=5..20 with a charged margin 1/4 and delta=1/5. Among 4,634 minimum-cardinality failures under proper-subword testing (including singletons), all 260 all-small failures obeyed the linear cutoff, and all 186 satisfying the small-gap hypothesis obeyed the smaller minimal-threshold-crossing rule.

The mixed-word gap condition is not redundant at arbitrary finite J. For abstract X_large={1,2,3,4,5,13} and X_small={1,2,11}, J=12, delta=1/10, the large singleton passes via [2,6], the small one passes by size, but their combined shifted sum has best excess 2<25/10. These are abstract menus, not claimed to come from admissible physical graphs. The small-gap condition correctly rejects this example. The new sufficient criterion is a written consequence of the referenced interpolation and physical inputs, not a replay of their earlier analytic/computational dependencies. It has not evaluated B, H, the catalogue, or the actual ceiling.

Sources checked at the start: Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4. Pass 568's exact charged inheritance motivates checking individual terms; the new part here is the minimum-cardinality partition reduction, its small-gap refinement, and the singleton-only feedback certificate with the strengthened lower test threshold.
