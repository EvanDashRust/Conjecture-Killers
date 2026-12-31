# Occupation at a scale independent of the ambient logarithm

31 December 2026 UTC. This is the transfer of both branches in [the microscopic probe](relative_probe_step.md#2-two-possibilities). Its scale Z tends to infinity with \(1\ll Z\le\min(n,N)\). Use the physical metric of [the local-order proof](relative_metric.md) with its constants \(\lambda,\beta\). The graph has order n, \(O(n/Z)\) original low sites, a damage cover of size \(O(n/Z)\) if used, and a real cycle of length \(m=n Z^{-o(1)}\) in the damaged graph F. In this note a power error means any \(O(n/Z^\chi)\) for fixed \(\chi>0\), so in particular \(o(m)\). All factors \(O(\log^C(2Z))\) with fixed C can be absorbed by decreasing \(\chi\).

We verify that neither alternative of the probe is possible. The two branches use different bin lengths. An order comparison is needed on bodies of order bounded by small powers of Z. At any power-path projection on an unrestricted number of endpoint labels we use instead the absolute linear edge bound for simple dyadic-free graphs as in [the absolute proof §2](absolute_chord_quota.md#2-setup-of-the-contradiction). Simplicity and dyadic exclusion still follow by the same lifting arguments at each common power.

## 1. The branch of few microscopic activations

Suppose the first conclusion of [the probe](relative_probe_step.md#2-two-possibilities) holds. This is on the original cycle away from its reserved arc and vertices. Apply [many fresh bins](many_fresh_bins.md), [two-bin services](paid_bin_services.md), [busy blocks](paid_bin_spacing.md) and [unarmed resources](sparse_unarmed.md) with
\[
 B=\lceil Z^\nu\rceil,\qquad T=\lceil Z^\theta\rceil,\qquad
 \Lambda=\lceil \log^3(2Z)\rceil
\]
and the \(\nu,\theta\) of the probe. The following are the checks on that invocation.

**Fragmentation and true support sizes.** As before take the [polynomial fragmentation](polynomial_fragmentation.md#1-result) at \(R=\lceil Z^{\theta/2000}\rceil\). Its short witnesses are impossible since \(R<N\). Enlarge the deleted set H by the protected vertices, the owners of the damage, low sites and high sites of degree above T. This costs \(O(n/Z^{\theta/2000})\) in all, using the absolute edge bound on G itself. The components W off the cycle and H have size at most T. Any one W has at most \(T^2\) fresh contacts, with usage at most T per fresh site. Individual tests in W, with the indicated contacts and any one added vertex, have order at most \(T+T^2+O(1)<N\).

The only use of microscopic transfer in those four notes is to pay maximal disjoint collections of the following tests, or individual subtypes of them.

* A whole bin with one proper return, a direct chord, or two interlacing returns.
* Three bins with the eleven tripods, or two or three bins with the two-letter cap operations.
* Two bins with two separated swaps or stars, including their alternative crossing choices.

They use at most three whole B-site intervals and a bounded number of private resources of order at most T, hence have order at most \(\lceil Z^{2\nu}\rceil\). No retained opening to an exterior label has to be included for these tests. Their states and universality are the original ones. In particular when two opposite targets are intervals in a single B bin the whole bin may be used: any change between fixed pairings retains the arcs between the two target portions in both tests, and the one-tour test was already for every permitted orientation. A maximal disjoint family is therefore bounded by \(n/Z^{\beta/50}\). The missed sites near the initial reserve cost \(O(n/Z^\beta+B)\) before multiplying by \(T^3\), also a power error.

**Record counts.** The pair records projected in [many fresh bins §2](many_fresh_bins.md#2-two-types-of-branching-record) and [services §3](paid_bin_services.md#3-controlling-the-partner-lists) use powers or a change of one or two only. Apply [the small projection](relative_small_projection.md). The three-foot analogues already use the core with a logarithm of B only. Thus for the light pair tests the required logarithmic bound follows from \(\log_2(2B)\le(B^{.05})^{.0001}\) eventually. The earlier costs
\[
 O\big(nT^8 B^{-.00005}+nT^4 B^{-.4}
                    +n T^4 B Z^{-\beta/50}\big)
\]
are power errors. Partner and cell changes cost \(O(nB^{-.8})\) as there. The count per fixed pair of labels in a bounded-degree list is an absolute constant depending on that degree. These are the same thinning and ordering proofs. The number of actual bins can be arbitrarily large.

**Projection cutoffs.** The large-p groups of [many fresh bins §4](many_fresh_bins.md#4-every-branch-pays-or-supplies-a-power) involve just one W per test, so their opened prices are at most \(T+O(1)\). Replace \(\log n\) by \(O(\log(2Z))\) in the number of powers. The \(\Lambda\) choice absorbs this loss for large groups. The total price bound of the private offers is \(O(n\Lambda)\). The same cutoff works at the failed folds and the two-ended assignments in [services §5](paid_bin_services.md#5-serving-positions-in-the-other-blocks). In its §6 the equal-price or image collisions have power at most \(8Q'\), where \(Q'=\lceil A^{.0001}\rceil\) is the local price threshold. Thus those projections also use only \(O(\log(2Z))\) powers. In the spacing test a tag can have an expensive approach, but any cap actually used is in the demonstrated short family, and the final opening costs at most \(4J\) at \(J=\lceil Z^\xi\rceil\) with \(\xi<\min(\nu/10,\theta/10^5)\). In the final unit test the powers of the fixed blocks are bounded in terms of those blocks alone.

**Choices after the power errors.** Take \(A=Z^{o(1)}\to\infty\) so that
\[
                   (2+n/m)\log(2Z)=A^{o(1)}.
\]
For instance take the geometric mean of the two relevant logarithms for \(\log A\). In [the service argument §§4–6](paid_bin_services.md#4-two-thresholds-on-an-a-site-block), \(K=\lceil A^{.01}\rceil\) and \(Q'\) as above now satisfy \((Q')^4\log^6(2Z)=o(K)\). The ordinary, folded and moved offer losses, including all temporary label charges and the \(O(n\Lambda/Q')\) large-price loss, are \(o(m)\). In [the spacing conclusion](paid_bin_spacing.md#3-selection-and-real-openings), \(A=J^{o(1)}\), \(J|H|\log(2Z)=o(m)\) and \(J/B\to0\). Thus the same ordered density calculation gives \(o(m/A)\) charged busy blocks.

In [the final unarmed argument §§3–7](sparse_unarmed.md#3-the-comparison-cuts) the count of run changes is again a power error. The alignment and coordinate proofs require \(o(m/A)\) breaks and \(A\gg(n/m)^3\) with a diverging ratio, both as stated. In particular on \(b=o(m/A)\) surviving chains the upper bound \(O(b+b^{1/4}n^{3/4})\) is \(o(m)\). The gap and unit tests invoke only the fixed-degree cut counts, a growing number of covered sites, the hereditary edge bound for projections and the local case of the same unit test. The local physical comparisons with three or four contacts are strictly below N by the component size. This completes the sparse contradiction.

## 2. The exact branch

Use the final cycle of [the probe](relative_probe_step.md#2-two-possibilities), still of length \(m=n Z^{-o(1)}\), and \(g=e/\gcd(e,4)\to\infty\). Make the same fragmentation cut outside the new protected regions, using the same T. For this argument use large unprotected bins of length at most
\[
              B'=\lfloor n/(100\,T^2 Z^{32\beta})\rfloor,\qquad
              Q'=\lceil Z^{2\beta}\rceil
\]
where \(Q'\) is now the matching price cutoff. Include at most \(O(Z^{2\nu})\) protected arcs; the total covered order of the protected regions is \(O(n/Z^\beta)\). The number of bins k can be taken \(O(Z^{32\beta+2\theta})\). Any comparison on at most six bins and the bounded number of passages in [exact bad matching](exact_bad_matching.md) or [the moving-end version](exact_flexible_rungs.md) has order below the probe volume \(n/Z^{30\beta}\). This includes the rank comparisons of individual cost below the spine size. Every comparison lifts in its own exterior pairing as before.

In the matching proofs the charged cut and ambient distances now satisfy
\[
 \begin{split}
         k^3&=O(Z^{96\beta+6\theta}),\\
         k^3 D&\ll n Z^{96\beta+6\theta-\lambda}
                          =O(n/Z^\beta),\\
         k^3 (Q')^3+n/Q'&=O(n/Z^\beta).
 \end{split}
\]
Here D is the ambient block diameter and \(\lambda\ge1000\beta\), \(n\ge Z\). The covers of the interval balls, initial damage and singleton costs thus give \(O(n/Z^\beta)\) sites. Apply [the aggregate estimate](relative_metric.md#1-localized-aggregate-metric), equation (2), yielding distance sum \(O(n/Z^{\beta/3})\). The same is the bound on the offending matchings. Thus [moving hulls §4](moving_hulls.md#4-combining-with-matching-estimates) discards only a power error of positions even after \(T^3\), including the \(k^2\) term. Keep all unprotected runs for the matching count, paying singletons afterwards.

**Entire passages, local comparisons.** Each whole-bin graph of [maximum passages](pure_bin_maximum.md#2-forming-the-maximum-routes) has order at most \(B'(1+T^2)\), so the comparisons of that note and [mixed service](mixed_maximum_service.md) on up to three bins with the stated additional W are within the true volume test. A whole bin can have order **above N** here. No one-defect comparison on it is allowed. The congruence for any whole traversal follows solely by the exact region test. The selected rigid and short-node charges use bare maximization and that congruence, without any degree forcing. The charge for a disagreement with X uses the actual tie rule. The laminar price count uses the forbidden cycle in the actual graph.

Every remaining unused U to which a degree test or an H fold is applied has its entire connected open part off X. Since the only off-X vertices of the bin graph are in its pure components, that open part with its off-core hanging parts lies in **one W**. Its order including exterior poles and any merged vertex is at most \(T+3\). Similarly, a hanging component off a selected path site is disjoint from X before adjoining that site, and is contained in one W. The actual tests on a mixed component or its private last-separator regions use just that W. This verifies all order licenses for the individual comparisons. In particular the restored price-one arms are real edges. Whenever a fixed-power projection is needed, including a projection on newly added labels, use the absolute edge bound.

Use [the tight matching §2](tight_two_pole_ladders.md#2-paying-one-power-in-place-of-two), without a two-offer hypothesis. The single-variable, constant and one-spare tests just listed are below N. In a simultaneous fold of two consecutive matched alternatives the order is at most \(2T+5\). Thus the reduction to one-sided pairs works unchanged. If longer windows are desired, take only a fixed number, sufficient here.

**Thresholds.** Take \(\alpha>0\) sufficiently small fixed for \(|H|+k\ll n/Z^\alpha\). The high-pole cutoff is \(K=\lceil Z^{\alpha/20}\rceil\); preliminary fold costs \(O(K |H|\log(2Z))\) and label count \(O(n/Z^{\alpha/20})\) work as before. The actual powers to be counted before trimming in all of those steps come from bodies of order \(O(T)\). In [tightness §3](tight_two_pole_ladders.md#3-tightness-and-bounded-test-lengths) use \(s\to\infty\) sufficiently slowly with
\[
          Q_0=\lceil Z^{\alpha/(1000s)}\rceil
                         \gg (n/t)\log^{10}(2Z)
\]
at diverging ratio, t the new total length, at least \(n Z^{-o(1)}\). Use thresholds \(K_1=Z^{j\alpha/(100s)}\), \(K_2=Z^{(j+1)\alpha/(100s)}\) at a low-mass gap, \(1\le j\le s\). Thus the final label set has size \(O(n/K_2)\), and the projection and collision cost is
\[
  O\!\left(n/Q_0+
       Q_0^2(1+K_1+\log(2Z))(n/K_2)\log^2(2Z)\right)=o(t).
\]
In fact every collision uses a power of order \(O(Q_0)\); no large on-axis traversal is projected with its original length here. The remaining images yield the matching of size \(t/2-o(t)\).

**Terminal grids.** In [the station construction](ladder_station_modulus.md#1-two-preliminary-restrictions) apply the low-pole image test with \(Q=Z^{o(1)}\), \(n/Q=o(t)\). The positive-mass switches use only a local maximum inside one U with a successful fold, thus below N, and the old unmatched charge. No genuine openings on one entire bin were folded together. The projected losses for bounded images use prices at most \(8Q\), so \(O(Q^2 |H|\log(2Z))=o(t)\). The comparable-price switching is unchanged. Use outer parent length at most \(Z^{\alpha/8}\) and descendants down to \(Z^{\alpha/32}\) up to rounding. In particular there are \(\Theta(\log Z)\) levels, more by a diverging factor than the \(1+\log_2 Q\) possible changes in the modulus. All frequencies, the greedy losses \(O(Q^8)\), and the costs of \(O(Q)\) detours of size \(O(Q)\) fit the smallest cell. Good parents avoid H since their maximum order times \(|H|\) is \(o(t)\). Thus [the two-sided test](ladder_station_modulus.md#5-realizing-both-masks) or [the last-turn proof](ladder_final_turn.md) gives a power opening per good parent at one of at most two common powers. This contradicts the absolute projection bound on H.

This proves the transfer. The estimates used in the sparse analysis charge only \(\log(2Z)\), and those in the exact part do not require \(\log n=Z^{o(1)}\). The missing initial reserve is a separate question when no one is supplied.
