# Local changes on long terminal paths and an ordinary interval

29 December 2026 UTC. This is a consequence of [monotone shortening](small_edit_descent.md), with the [central parity argument](parity_global.md#both-parities-on-every-edge-at-the-comparison-order). It concerns **all long terminal paths**, not just maximizers. The conclusion gives an ordinary interval under a coverage assumption. There is a necessary modular restriction on some long path whenever this coverage argument fails to produce width.

## Statement

Use finite simple 2-connected dyadic-free G of order at most N with two prescribed terminals. Consider a sequence with maximum terminal price \(p\to\infty\) and \(o(p)\) bivalents. In particular ordinary bodies are allowed throughout.

For a terminal path P a support is a nonempty closed subpath and some subgraph meeting P in just that subpath, including both of its ends and the whole subpath. Between its ends actual simple paths inside the support can replace the subpath. Count families of **vertex-disjoint** supports, including disjoint endpoints. Define \(r(P)\) to be the maximum number of such supports each with two available lengths differing by one or two. The two lengths may differ from the original price on the subpath. Neither the supports nor their prices have prescribed upper bounds.

There is an absolute \(\alpha>0\) such that the following holds.

* If every terminal path of length at least \(\alpha p\) has \(r(P)\ge\delta p\) for fixed \(\delta>0\), there is an interval of consecutive terminal lengths of width \(\Omega_\delta(p)\).
* If the largest width of any such interval is \(o(p)\), one can choose a path P of length at least \(\alpha p\) with \(r(P)=o(p)\). In fact one can arrange on a subsequence a single integer \(h\ge3\) such that, for each fixed integer j not divisible by h, only \(o(p)\) disjoint supports on P permit a price change j from their old subpath prices. This applies uniformly also to all paths differing by \(o(p)\) edges from P.

For example, each support with a 2-connected subgraph through its ends having at most two other bivalent sites in that subgraph counts toward r by the [fixed-pair theorem](fixed_two_spare_step.md). The statement does not assert abundance of these subgraphs.

## Both parity maxima are large

Let m be the smaller of the two terminal maxima by parity, using zero if one parity does not occur. We have \(m\ge4\alpha p\) eventually for some absolute \(\alpha>0\). We recall the [central argument](parity_global.md#both-parities-on-every-edge-at-the-comparison-order) to check it with arbitrary terminals. In a longest path Q keep the sites with indices strictly between m and \(p-m\) as central sites. If none exist the inequality follows with a sufficiently small \(\alpha\).

Every proper Q-ear, chords included, touching a central site has price of the same parity as its span. Otherwise inserting it leaves more than m edges unchanged and produces a terminal length of the other parity. Keep Q, all chords touching a central site, and the whole components off Q incident to central sites, with all their Q incidences. This is bipartite. Indeed every such component U has at least two distinct Q contacts by 2-connectivity. Attach one central contact j by its own incidences. Every simple passage through U between any two **other** contacts also has the required parity, since a path in U from j to a first hit of its open interior yields two ears from j whose lengths add to the passage length plus twice the approach cost. An odd cycle in U would have two disjoint approaches from distinct Q sites by 2-connectivity and Menger, trimmed at the cycle and Q. Its two arcs would give passages of differing parity, impossible. The coloring in U thus agrees with the Q coloring after a flip, using any additional contact to check consistency of multiple edges at one contact.

Every central site and every retained off-path vertex has its full G degree. Hence the bipartite subgraph on at least \(p+1\) sites has at most \(2m+2+o(p)\) low sites. Use the [physical volume bound](physical_three.md). The bounded odd-cycle count there is zero, and the one-defect alternative is impossible on the growing sequence under the order hypothesis. Thus \(p+1\le C(2m+2+o(p))\), proving the claim with absolute \(\alpha\).

## A measure of local variation

For each fixed nonzero integer j let \(m_j(P)\) be the maximum number of disjoint supports having the option to change the old price by j. Use
\[
     V(P)=\max_{\substack{\varnothing\ne S\subset\mathbb Z-\{0\}\ {\rm finite}\\
                        \gcd(S)\le2}}
                     \frac{\min_{j\in S} m_j(P)}
                          {1+\max_{j\in S}|j|}.
\]
The maximum exists since impossible changes give zero, and each support count is bounded by \(p+1\).

If \(r(P)\ge\delta p\) then \(V(P)=\Omega_\delta(p)\). The old subpath prices sum to at most p and so do the larger of the two offered prices on each, by simultaneous substitution. Thus linearly many supports have bounded old and offered prices, and one may keep a common triple of prices on a linear subfamily. The nonzero changes among the two offers have gcd one or two. This proves the implication, uniformly for a fixed \(\delta\).

Suppose \(V(P)\ge c p\) for a fixed \(c>0\). The witnessing S has bounded size and bounded entries in terms of c. For each j choose a witnessing family. Keep a linear number of bounded subpath lengths in it, and trim each support to that subpath and one replacement at change j. Their orders are now bounded. We can keep linearly many for each j disjointly across all lists. Indeed one selection in any list blocks only a bounded number in each other list, so it suffices to select a small fixed fraction of p in each list successively. Any terminal path differing from P by \(o(p)\) edges still admits these changes with only \(o(p)\) discarded supports. As in [the reservation proof](power_reservations.md#keeping-a-reservation), discard a support only if a subpath edge has disappeared or a new edge meets it off that subpath. All surviving choices still work in either orientation of each subpath.

Therefore there are a sign \(\sigma\), a constant \(\lambda>0\) and an integer L such that all changes
\[
                 \sigma\, 2k,\qquad L\le k\le \lambda p          \tag{2}
\]
are possible on P and on any path differing from it by \(o(p)\) edges. Here \(\lambda,L\) can be taken uniformly for fixed c. For a one-sided S, divide by its gcd and use its magnitudes. Every sufficiently large integer is a sum of them with nonnegative coefficients. Indeed fix a representation for each residue modulo the first magnitude, then pad by that magnitude. The gcd hypothesis gives those residue representations by generation of the finite group. For mixed signs, take an integer representation of 2 and make every coefficient nonnegative by adding positive zero-sum combinations of pairs of opposite signs. Repeat that representation. The count of summands is \(O_S(k)\) in either case, so the disjoint supports suffice. When the witnessing S varies we use the finite list determined by c.

## Locating the two parities at one price

Suppose every route of length at least \(\alpha p\) has \(V(P)\ge c p\). Take a maximum path of the parity with maximum m. Its sign in (2) must be negative, since the changes preserve parity. Thus we have all lengths of that parity from about m down to \(m-2\lambda p\), up to a bounded omission near m. Decrease \(\lambda\) as needed so that \(\lambda<\alpha/4\).

Start at a longest path of the other parity and descend to a shortest one by [small edits](small_edit_descent.md). The shortest length is \(o(p)\) by physical detour divergence. Stop the first time the length is at most \(m-\lambda p\). The stopping length is \(m-\lambda p+o(p)\), since all the steps change \(o(p)\) edges, and every path used before or at stopping is long enough for (2).

If any step up to stopping changes parity, (2) applies to its two paths with the **same sign**. The lengths differ by \(o(p)\). The two progressions of opposite parities thus overlap in an interval of linear width, filling all integers in it.
 If no such step changes parity, use the stopping path. Its parity is opposite to that of m and (2) supplies a progression in either direction from the interior of the first range. Again their overlap gives a linear interval. The constants depend only on c and the fixed comparison data. This proves the first conclusion.

## What remains if width is sublinear

With maximum interval width \(o(p)\), some P with \(|E(P)|\ge\alpha p\) must therefore have \(V(P)=o(p)\), and hence \(r(P)=o(p)\). Pass to a subsequence on which \(m_j(P)/p\) converges for every fixed j. The set of j with positive limit cannot have gcd one or two, since a finite subset would already achieve that gcd. Take h equal to its gcd, or any integer at least three when the set is empty. For each j not divisible by h the bound \(m_j(P)=o(p)\) holds. The same holds on any \(o(p)\)-edit neighbor by transferring a hypothetical linear family back to P. This last use may always pass to a further subsequence along which the hypothetical density is bounded below. This proves the stated necessity.

The argument gives no reason for a long path in this exceptional class to be shortest or longest in the whole graph. An exterior component meeting far-separated parts of P need not fit any bounded subpath support. The local gcd h need not divide all differences of the full terminal spectrum.
