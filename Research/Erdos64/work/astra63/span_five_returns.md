# Eliminating the residual modulus on returns of span below five

30 December 2026 UTC. Work in the [varying-window exit](width_exact_windows.md), including its maximizing choice with an independent reserved nonbare slot. The first alternative holds for \(d=5\). Thus for every fixed \(\delta>0\) at least \(m^{1-\delta}\) disjoint proper returns of span at least five occur with a tip in X, even after an arbitrary initial deletion of \(O(m^{1-\delta})\) sites. This is still a logical span condition.

## 1. A short chord in the interior of a window

Suppose not. Use that proof with \(a=1,\ J=\lceil L^5\rceil\). The resulting cuts, full stars, and successful folds have exactly the hypotheses there. In \(\Omega(m/J)\) windows there is a positive saving on a single proper return of span below five, and every saving is divisible by \(2<g\le3\). Hence \(g=3\), and the return is a bare chord of span four.

Use also the window partition shifted by \(\lfloor J/2\rfloor\) positions, with the **same** H. A fixed fraction of these different chords are now strictly in the middle of a window in one of the two partitions, at least \(J/6\) positions from the ends. Indeed each chord has that property in at least one grid apart from end regions of \(O(J)\) positions, losing \(O(1)\) originally selected chords. A new window meets at most two old ones. The estimates for lost, unsuccessful and nonbare windows still cost \(o(m/J)\) windows. In the new partition any remaining window containing such a chord has a variable bare menu. All but \(o(m/J)\) of the variable windows have gcd three by the same batch argument of §4, since their maximum is J minus one and each has a positive saving of at most three. Retain one partition with \(\Omega(m/J)\) disjoint such central occurrences and a single chord per window.

No other proper bypass of the ordinary through core strictly interlaces the chord. Indeed its own saving is zero or three. The two bypasses are disjoint off the rail since one is the chord. Twice the overlap is congruent to zero modulo three by the reversal formula, and is at most the sum of the two savings by the maximizing choice. Thus the overlap would have to be three and the other bypass a second chord of span four. These give a physical square, impossible.

The closed interval of the selected chord therefore defines a bare two-pole through piece with all its internal through stars. Include the rail interval, the chord and all through resources having an internal contact, with their full incidences on the interval. None can have an exterior contact by the preceding interlacing argument. Any resource with only one contact could not be in the through core. All its sites lie on proper passages by restriction of original through paths. The piece is nonpath and all its lengths are congruent modulo three by substitution.

At least one of its internal bivalents has a **direct logical nonbare slot** to H in its restoration. Otherwise all may be provided with a direct unit or a pole with at most one lead, since a hanging component containing a logical vertex needs at least two different H labels as in [the exact-window argument](width_exact_windows.md#3-exact-windows-cannot-account-for-almost-all-sites). The marked end strips are outside the piece. The folded union has all necessary private stars. The [short-strand theorem](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path) now contradicts this nonpath. The fixed-order tests have room from the many omitted X sites.

## 2. Spokes and stations in the same traversal

In each retained window use a through path of that piece visiting such a bivalent. It costs between one and four by the original maximum four there. The rest of that window stays unchanged. Make these replacements together in Q. The new section has \(m+O(T+m/J+1)\) sites in physical length. The direct nonbare slots at the selected sites supply powers to H with private interiors and distinct starts on that section. Omit the at most two slots of maximum at least T. The original chord remains an available shortcut on the old rail when one wants a change of three inside the window instead of its new traversal.

Use the [local chord and weighted-cap estimates](rigid_width_exit.md#3-a-long-section-and-its-local-nonbare-chords) but keep their power savings in the number of deletions. To spell this out, take \(|H|\le m^{1-\delta/2}\) and cut into section lengths \(n^{1-\lambda}\) as there, n the new physical section length, with \(\lambda\) decreased as necessary by a fixed factor. In the local nonbare-chord test an excess cardinality \(K'\) on all disjoint sections together with a total diameter \(W'\ge K'\) gives
\[
                      w\ge W'(1-O(n^{1-\lambda}/K'))-2 .
\]
This is the same uneven interpolation. Thus \(K'=O(w+1+n^{1-\lambda})\). The remainder costs in §4 there are also bounded by a fixed power below one, summing over the complete sections. The cap sum over all sections is bounded by
\[
        O\left(n^\lambda(|H|n^\lambda+T\log(2n))\right)
                                   \le m^{1-\zeta}
\]
for some fixed \(\zeta>0\), decreasing \(\lambda\) first. The omitted incomplete section loses at most \(O(n^{1-\lambda})\) stations. Thus there remain \(\Omega(m/J)\) stations with summed label caps at most \(m^{1-\zeta}\), irrespective of how many of those labels lie elsewhere on the original rail.

Thin to one common power D at \(\Omega(m/(JL))\) of the stations. Let Y be their actual targets. Then \(D|Y|\le m^{1-\zeta}\). Cut at these labels only, omitting windows meeting them. Use the new physical rail for these cuts. A selected window avoided H already in its tested interior, and no rerouting within such a window hits Y.

## 3. Closing through the price class

Partition the surviving station lists in each cut stretch into consecutive runs of \(8DJ\) stations, rounded up if needed. Keep boundaries at the first station of each run. There are \(\Omega(m/(DJ^2L))\) such boundaries, since \(D|Y|\le m^{1-\zeta}\). In each gap between successive boundaries use the old rail and independently either keep it or take the chord in each intervening station window. Keep the boundary windows at their selected through paths. These are simple independent choices even though a station at an intermediate window can be bypassed. Thus the available gap prices start at a baseline at least D and include all increments \(3l,\ 0\le l\le2D\). The baseline is at least D because each fully used intermediate window costs at least \(J-4\). Cumulative baselines \(F_i\) along a list have total variation \(O(m)\) summed over all lists. For two boundary stations the physical closures therefore have prices
\[
                       F_j-F_i+2D+3l,\qquad 0\le l\le2D(j-i).
\]
A repeated label gives a cycle, different labels a path. The open portions miss all Y. Disjoint closed station intervals give private interiors, since only their two endpoint arms are used and only intermediate windows have been varied.

Use [the angular count](summed_cap_service.md#the-angular-count) with the following parameters. Form groups of \(U=\lfloor m^{\zeta/3}\rfloor\) boundaries, within individual lists. Incomplete groups cost \(O(U(|Y|+1))\) boundaries, negligible as \(D\le m^{1-\zeta}\). Omit groups of baseline span exceeding \(UD J^2 L^3\), losing only a vanishing fraction. In each remaining group take at least \(U/3\) boundaries with the same residue of \(F_i\) modulo three. Use the distinct scaled coordinates \(\lfloor F_i/D\rfloor\) after subtraction of a common origin before division. Their density at the least enclosing dyadic scale is inverse polylogarithmic. Test only dyadic half-lengths P with \(DP\equiv 2D\bmod3\), i.e. odd exponents of P. An extra bisection between tested levels suffices as in [the modulus check](onrail_cap_service.md#3b-one-station-has-an-on-rail-label-within-w).

For precision take the angular subdivision parameter at least \(64/\epsilon\) rather than \(32/\epsilon\) and the allowed half-length at least this parameter. Here \(\epsilon\) is the density divided by \(100\log_2 N_0\) as there. Thus both the rounding error of D and the endpoint cost \(2D\) fit below the margin \(\epsilon DP/2\). With boundary distance at least \(\epsilon P\) the available increments cover the deficiency in the required residue. The same bin loss contradiction therefore gives a dyadic per group. Repeated ends are impossible. By fixed-price projection at most \(O(|Y|L)\) groups are possible, yet the number retained is
\[
                     \Omega\big(m/(UD J^2 L)\big)\gg |Y|L .
\]
This contradiction proves the rank assertion. It does not imply any rate of growth of the required span or a complete solution of the terminal-width problem.

[Finite tests](check_width_returns.py) and [receipt](check_width_returns.txt) check the pair cuts, the allowed interlacing parameters, and the angular arithmetic at modulus three. These checks are separate from the window extraction and the referenced structural arguments.
