# Isolation at the individual prefinal scale

30 December 2026 UTC. This removes the rate condition on the prefinal score from [isolated occupied tails](isolated_occupied_tails.md). It also puts a long path **inside** each surviving bare side. The power of the last step does not pay for that path.

Use the same compulsory bank of \(\Omega(M)\) designated paths, with maximum offered scores \(w_i\) tending uniformly to infinity. Let \(f_i\) be the score of the path up to but **excluding** its final edge to \(y_i\). On a subsequence one of the following holds.

* A linear subfamily has \(f_i\) bounded by one fixed constant. This bounds the true maxima of their prefixes as well, since the score cutoff M grows. It includes chords. The last logical slot carries all but a bounded amount of the score.
* A linear subfamily has simultaneous rim forks as in [the routing theorem](global_fork_routing.md#1-statement), with \(f_i\to\infty\) uniformly and third contacts satisfying
\[
                         d_C(x_i,z_i)\ge\sqrt{f_i}/40 .           \tag{1}
\]
* A linear subfamily has \(f_i\to\infty\) uniformly and [all the isolated-side conclusions](isolated_occupied_tails.md#1-either-simultaneous-third-contacts-on-c-or-a-private-side-with-only-bare-approaches), with the modified spacing in (1) at a common cut neighbor, applied in both directions. The side \(E_i\) contains a segment of the old path with at least
\[
                               \frac{3 f_i}{4(b+1)}
\]
**vertices**. Its entire interior, gate incidences, approach and cut edges are bare. Every nonbridge block of \(X_i=E_i+v_i\) requires two distinct exclusive contacts to its own \(y_i\). Either the number of its actual edges into \(y_i\) is large or a single bare nonbridge block is large, quantitatively as below.

In fact on any linear subfamily with uniformly diverging \(f_i\), absence of the second alternative on all subsequences gives the third for all but \(o(M)\) records. Thus a linear family of diverging prefixes each containing **even one** nonbare step forces simultaneous rim forks, with no hypothesis relating \(f_i\) to a power or logarithm of \(w_i\).

## Radius and the order guarantee

If the first alternative is unavailable, for each fixed cutoff the number below it is \(o(M)\). Discard \(o(M)\) records by diagonal choice to get minimum prefinal score F tending to infinity. Work in dyadic classes \(D\le f_i<2D\). In the [gate construction](global_fork_routing.md#2-a-barrier-at-each-individual-start) use
\[
                              R=\sqrt D/24
\]
for the width of a bin and for the extension on either end. The interval score is at most \(3R\). Both distances to y are at least \(w_i>f_i\) by the one-ear test. The number of bins over all classes is \(O(M/\sqrt F)\) since \(f_i=O(M)\). Thus the same two possible marker hits per bin are negligible. The part up to the gate has score at most
\[
                       (6R+2)^2\le D/4\le f_i/4
\]
for \(D\ge64\). The path must leave the relative core. The barrier gives (1) since \(R\ge\sqrt{f_i}/40\).

Now use [the two successive cuts and the switch test](isolated_occupied_tails.md#2-cut-the-tails-first). In both packing comparisons the new third leg starts in the designated tail and avoids the rest of its original path. Its exit therefore satisfies (1). At a common cut vertex the same argument gives separation by at least \(\sqrt F/40\). Take the singleton projection width \(B=o(\sqrt F)\), \(B|S|\le M\), growing slowly. These are the only radius uses in the isolation and bareness proofs. No close-companion assumption is used. In particular a neighborhood of logarithmic size in **w** need not be small in this new comparison.

After bareness, the segment after the gate through the prefinal vertex has score at least \(3 f_i/4\), counting the gate edge. Divide by \(b+1\). Each of its edges adds a distinct site in \(E_i\), proving the order assertion and ensuring more than one site for the separate fold argument. The remaining power-opening conclusion follows unchanged.

## Consequence for a large side

Let \(k_i\) count its E vertices adjacent to \(y_i\), and let \(L_i\) be its largest nonbridge block order in X, or one if absent. From [bridge charging](bare_gate_marks.md) and [two movable sites](two_movable_sites.md),
\[
        \frac{3 f_i}{4(b+1)}\ \le\ |E_i|
                    \le 6k_i-1+\frac{k_i}{2}(L_i-1).
\]
In particular \(k_i=\Omega(f_i)\) at bounded block size and \(L_i=\Omega(f_i)\) at bounded y incidence. This pricing is individual and uses no increase in S or replacement of y by a free point on a cycle. It does not exclude a large block or many distinct slots to the same occupied site.
