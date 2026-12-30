# A common edge on cycles of every even length residue

30 December 2026 UTC. A finite replacement for the last length-selection step in [the end graph argument](SignedTripodSaving.md#5-extracting-a-simple-end-graph). One actual link retaining a family of price corrections suffices. Its choice can be made **after** the target dyadic is fixed. There is no period of doubling in the estimates.

## 1. The graph lemma

Let \(z\to\infty\), let \(W\) be an even integer with
\[
                      2\le W\le\lceil z^{.014}\rceil,
                  \qquad J=\lceil z^{.040}\rceil .
\]
Let G be a finite simple graph on t vertices with
\[
                  |E(G)|/t\ge z^{.060},\qquad
                  L=\log_2(2t)\le 2z^{.0001}.
\]
Then for large z there is one edge e belonging to simple cycles of lengths attaining **every even residue modulo W**. The lengths can all be taken in
\[
                                  [J,3J/2].                       \tag{1}
\]
The cycles in the construction have one common simple path of length J. The lemma does not prescribe an edge of G in advance. A desired edge may be chosen arbitrarily **after** the dense subsystem below is fixed.

### Expansion after deletions

Retain a bipartite subgraph with at least half the edges. Use the least-order argument of [the repeated-contact proof](repeated_passive_changes.md#2-small-order-after-expansion). With \(d=z^{.060}/4\) choose a nonempty subgraph F of minimum order n satisfying
\[
                        |E(F)|\ge d(2n-f(n)),\qquad
                        f(a)=a/\log_2(2a).
\]
The bipartite subgraph on the original vertex set meets the inequality. Every vertex of F has degree greater than d, by deletion of one vertex and \(f(n)-f(n-1)<1\). In particular the graph has more than one vertex. If a set of \(s\le n/2\) sites has \(y<s/2\) outside neighbors, cover the edges by the two proper subgraphs induced on this set with its neighbors, and its complement. Minimality gives
\[
                      2y> f(s+y)+f(n-s)-f(n)\ \ge\ c s/L^2
\]
for an absolute \(c>0\). Indeed \(s+y\le3n/4\) improves the denominator of the first term by at least \(\log_2(4/3)\) relative to \(f(n)\), and the second denominator is at most \(\log_2(2n)\). Accounting also for \(y\ge s/2\), fix a constant \(c_0>0\) giving vertex expansion at least \(c_0/L^2\).

After **any** deletion of at most \(3J\) vertices, every remaining vertex still has more than \(d-3J\) neighbors. This exceeds \(6JL^2/c_0\) for large z, since \(.040+.0002<.060\). Every set of size between this latter threshold and half the remaining order still has at least \(c_0/(2L^2)\) times its size in outside neighbors. Thus one step from any remaining vertex reaches the expansion range, and \(O(L^3)\) further steps reach more than half the remaining order. The residual graph is connected with diameter \(O(L^3)\). This estimate is uniform in the set being deleted, including when its choice depends on earlier paths.

### A fixed path and independent pairs of cycles

Choose any edge e of F. Beginning with e, grow a simple path P of J edges, possible by minimum degree. Write its ends as u,v. Off the entire path choose \(W^2\) mutually vertex-disjoint simple cycles, each of length \(O(L)\). For each new cycle delete P and all previously chosen cycles. This removes
\[
                        J+1+O(W^2 L)=J+o(J)
\]
vertices. The remaining minimum degree is at least three. Breadth-first search therefore gives a cycle of length at most \(2\lceil L\rceil+2\): in the absence of a nontree edge or a repeated child through the corresponding depth, the number of sites grows by a factor at least two per noninitial level, exceeding t. These cycles are all even and have length at least four.

Keep W of those cycles with the same length modulo W, and pair them in any order. In the first cycle of each pair prescribe entrance and exit at distance one on the cycle. In the second use distance two. They are different sites in either case. On the pair of lengths \(l_1,l_2\) use either the two lengths \(1,l_2-2\) or the two lengths \(l_1-1,2\) between the prescribed contacts. The second total minus the first is
\[
                            l_1-l_2+2\equiv 2\pmod W.           \tag{2}
\]
The distance-two option on a four-cycle causes no problem, even if its own two choices have equal length.

### Making one simple cycle

Order the W cycles, keeping every pair together. Join v to the first entrance, each exit to the next entrance, then the last exit to u. At each connection retain its two requested sites and delete **all other vertices** of P and all reserved cycles, also deleting the vertices of all earlier connectors other than the requested sites. All requests have distinct endpoints, since the entrances and exits of a given cycle differ. By the expansion estimate each connection can be made by a simple path of \(O(L^3)\) edges. Throughout, the number of deleted vertices is at most
\[
                       J+1+O(W^2 L+W L^3)=J+o(J)<3J.
\]
In particular no connector can use part of another reserved cycle as a shortcut, or touch the interior of another connector.

Keep P and all the connectors. Between each two successive connectors use the indicated actual arc on their reserved cycle. Each connected part of this prescription occurs once in cyclic order. Consecutive parts meet only at their named joint, and other parts are disjoint. This gives a simple cycle for **every** combination of the pair choices. Its length is at least J and at most \(J+O(WL^3+WL)\), which gives (1) for large z. Bipartiteness gives an even initial length. The \(W/2\) independent additions in (2) cover every even residue modulo W, proving the lemma.

## 2. The physical price test

Suppose the vertices of G are distinct disjoint end bins of paths, and its edges are chains with these bins as their two ends. The chains use fixed contacts on the end bins, with disjoint interior labels across the chains. They miss every end bin internally. Assume the following conditions for an actual length scale A with \(W=o(A)\).

* All chains have a common step W and common residue a modulo W. At the chosen end contacts each chain reaches all integers of that residue in \([A/16,3A/4]\). At every used bin the linear joining turn has price zero modulo W and length \(o(A)\), uniformly. On any simple quotient cycle these choices lift simultaneously, using that cycle's own turns.
* Every chain has a fixed part, independent of the progression choices, admitting an additional correction \(\gamma\) for **every residue modulo \(4p\)**, for some common positive integer p. Each correction has \(|\gamma|=o(A)\). The correction on **one chosen chain only** can be used with every progression choice of that chain and every other chain on the cycle, without changing any bin contact. We require
\[
                              \gcd(a,W)\mid 2p .                 \tag{3}
\]

Then a true dyadic cycle exists. For a quotient cycle of j edges its uncorrected prices contain all integers of residue \(ja\bmod W\) in \([jA/8,jA/2]\). Indeed interval sums on a common lattice have no gaps on that lattice, and the rounding at the individual ends plus the actual joining turns cost \(o(A)\) per term.

Choose the edge e and cycles guaranteed by §1, then choose any dyadic D in
\[
                              [JA/5,\,9JA/20].
\]
This range spans a factor greater than two. On e choose a correction \(\gamma\equiv D\pmod{4p}\). It is fixed before choosing which one of the cycles to use. We can solve
\[
                           2k a\equiv D-\gamma\pmod W
\]
since \(\gcd(2a,W)\mid 2\gcd(a,W)\mid 4p\). Select the available cycle through e with \(j\equiv2k\bmod W\). For every length in (1), \(D-\gamma\) is between \(jA/8\) and \(jA/2\), by the strict slack and \(\gamma=o(A)\). Thus D is attained. If e is traversed in reverse, reverse its whole selected passage; the gain is unchanged.

There is no claim that the extra corrections on two different chains can be combined. Their private **baseline** supports must be disjoint in the lift, and each additional correction must miss all the other baseline and progression supports. In particular the same receiver site, or even the same auxiliary bin, may have been reserved as an option at many chains.

## 3. Getting (3) from a two-link extension

Suppose a constructed chain has an initial residue b modulo W and supports the further two-link extensions of [the station proof](station_projection.md#3-pairs-of-multiplicity-at-most-h), each adding \(2p\bmod W\) and replacing its provisional end list at unchanged residue. There is a choice of fewer than W such extensions giving (3), **even when b is arbitrary**.

Indeed write \(g=\gcd(W,2p)\). For each prime \(\ell\) dividing W with \(v_\ell(2p)<v_\ell(W)\), put \(f=v_\ell(2p)\). If b is not divisible by \(\ell^f\), no condition is needed. Otherwise choose k modulo \(\ell\) avoiding the unique residue making
\[
                          b/\ell^f+k\,2p/\ell^f
\]
zero modulo \(\ell\). The Chinese remainder theorem on these distinct primes gives such a k with \(0\le k<W\), since their product divides W. Then \(a=b+2kp\) satisfies \(\gcd(a,W)\mid g\). When b is already zero modulo \(\gcd(W,2p)\), simply target \(a\equiv2p\pmod W\). The arbitrary-b version removes any need to thin initial coordinates modulo \(2p\) **for this purpose**. Matching the local coordinates modulo W during each extension and making the final chosen turns zero modulo W are still required.

## 4. Interface with reserved turns

In the [simple end graph calculation](SignedTripodSaving.md#5-extracting-a-simple-end-graph), under \(\log_2(2nB)\le z^{.0001}\), there are \(\Omega(n z^{-.128})\) chains on \(O(n z^{-.25})\) sampled labels before the residue and coordinate thinnings, and a constant fraction can be made simple. Choosing common W and a and fixing one residue modulo W at each external bin leaves \(\Omega(n z^{-.184})\) edges. Their density is \(\gtrsim z^{.066}\), sufficient for §1; in particular one need not thin by the correction residue. Use the labels' actual count for t. The progression scale \(A=K D_0\) there has \(B=o(A)\), so bounded multiples of B at a correction fit §2. The prescribed \(O(W)\) extensions respect the original exclusion and length budgets.

For clarity, a sufficient way to meet the correction hypothesis is to hold **one later active parent turn** on its long arc in every chain, apart from the turns generating or extending the progression. Holding it costs at most the parent upper bound, \(o(A)\), and loses just that one turn in the later gain total. Its two contacts lie on one sector. The other active-bin turns of the parent are therefore still on this long arc in their entirety. In one of them reserve two starts whose arm records have been removed before forming the parents. The two arms go to sites in the same auxiliary bin not used anywhere in the baseline system, possibly the same actual site. Their open parts must miss the bins, one another, and the other already used link interiors. They replace the intervening part of that active turn by the arms and the actual auxiliary-bin interval. At coincident receiving sites the interval is just that site. Fix one arm price; all residues on the other arm modulo \(4p\) now give all residues of the **net** change, including the removed interval and the auxiliary interval. This is a valid use of §2 if their costs are \(O(B)\). The availability of this pair on every chain is a separate geometric input. Its two records need not be disjoint from other unused candidates; an auxiliary bin containing an already-used end turn would not be admissible without a further disjointness test.

The [finite controls](check_rooted_residue_cycles.py) and [receipt](check_rooted_residue_cycles.txt) exercise synthetic simple paths through the two types of arc and the modular adjustment over 163,200 parameter choices. They do not certify the density and expansion arguments.
