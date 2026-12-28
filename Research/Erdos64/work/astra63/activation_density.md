# Vanishing density of wide slots with integrable logical degrees

**Statement.** Take simple logical graphs G on \(n\to\infty\) sites with private physical slots. Require

* a set Z of \(o(n)\) sites such that every nonempty set disjoint from Z with at least three sites in the complement has at least three distinct outside neighbors,
* [uniformly integrable degrees](activation_groups.md) of G per n, including the case of bounded degrees,
* simple dyadic-free physical expansions with the [real slot geometry](general_pole_geometry.md#physical-bodies-and-decomposition), full internal stars, and strict comparison below the one-defect minimum N.

Thus any retained family of slots is private and can be expanded in full. At an anchor the actual degree contributed by any retained edge is at least one. Let F consist of selected links having actual intervals \([l_e,u_e]\) of positive integer lengths with \(u_e\ge2l_e+1\) and minimum width W tending to infinity. On edges outside F let p be the actual maximum through price. Suppose these prices are **tight by number**,
\[
                  \lim_{J\to\infty}\limsup_i
             \frac{\#\{e\notin F_i:p_e>J\}}{n_i}=0.              \tag{1}
\]
Then
\[
                               |F|=o(n).                       \tag{2}
\]
No bound on the ratio of excess to price, on the volume of a slot per unit price or on the physical degrees inside a slot is needed. In particular (2) applies when all remaining edges are bare. This result concerns a sequence satisfying the comparison licenses. It does not create such a sequence from a single least counterexample.

## Use the bounded prices only after fixing a moving cutoff

Pass to a proposed contrary sequence with \(|F|\ge\alpha n\) for fixed \(\alpha>0\). Remove every nonselected edge of price above \(J=\max(1,\lfloor\sqrt W\rfloor)\). Their count is \(o(n)\) by (1). Mark their ends, keeping every vertex. Any set avoiding the marks retains all its original outgoing neighbors. Pad the marks to contain at least three sites. Use the resulting graphs from now on.

Take each retained nonselected edge at one of its actual prices, at most J. The independent test of [active edges](activation_minor.md) holds. In particular \(W/J\to\infty\). Uniform integrability of the logical degrees persists. Define \(U_s\) as in that note, so every selected edge is active. Pass to a subsequence on which \(|U_s|/n\) has a limit \(u_s\) for every integer \(s\ge3\). These limits increase weakly and are bounded by (1) of [the group lemma](activation_groups.md), which bounds the average degree.

For fixed s let \(Z_s\) consist of all vertices incident to both \(U_s\) and its complement. We claim
\[
                   \lim_{s\to\infty}\limsup_i |Z_s|/n=0 .       \tag{3}
\]
For a fixed s and any error tolerance, take t large enough by (2) of [the group lemma](activation_groups.md), then a degree cutoff D so large that the combined exceptional counts are at most that tolerance times n, eventually. Apart from these exceptions, every site incident to \(U_s\) has degree at most D and just one incidence group at t. From one active edge at that site reach any other incident edge by a chain of at most D cycles of length at most t, consecutive cycles sharing an edge. Include the original witness cycle, unless the first edge is itself in F. The union of cycles is 2-connected by the shared edges, so some simple cycle in it contains the new edge and a selected edge. To see the prescribed-edge property, subdivide the two edges once and take a cycle through both new sites. If the two edges coincide no comparison is needed. Thus every incident edge belongs to \(U_{s+Dt}\).

Consequently the upper limiting fraction of \(Z_s\) is at most \(2(\sup_j u_j-u_s)\) plus the arbitrary tolerance. This proves (3). The parameters t and D in this step are fixed after s. No rate of decrease of (3) compared with a function of s is required.

## Cut the active part at small cost

Put \(\eta=\alpha/10^5\). Choose s with \(|Z_s|\le\eta n\) eventually. Fix one witness at every active edge. For a sufficiently large fixed D, discard at most \(\eta n\) active edges so that every vertex on each remaining witness has degree at most D in G. Indeed the endpoints of discarded edges lie at distance at most s from a vertex of degree above D. The total degree in these neighborhoods has arbitrarily small upper limiting fraction by uniform integrability and the fixed-radius argument in the group proof. This selection is made after fixing s.

For the remaining active graph (allow isolated sites) the [projection lemma](activation_minor.md) bounds **every** simple depth-r minor by K' edges per site for any fixed r and all sufficiently late indices. Here \(K'=2(s+2)(D+2)^{s+2}2^{s+2}K\) is independent of r. The witnesses are still taken in G. Their edges need not all survive the discards. The projection argument uses them only in the original graph for producing a physical contradiction.

Take \(A\ge1\) with \(|E(G)|\le An\). Apply [weighted shallow deletion](shallow_deletion.md) with unit weights, that fixed density constant rounded up, and loss at most \(\eta/A\) (round down to a positive rational if necessary). This fixes a single tested radius. Delete at most another \(\eta n\) edges. All simple paths in the surviving logical graph have at most some fixed b vertices.

## Restore degrees and charge the damage

From this surviving graph omit isolated sites and mark the surviving members of Z, all surviving members of \(Z_s\) and the surviving endpoints of both sets of discarded active edges. This costs at most \(5\eta n+o(n)\) sites. A retained site away from these marks has its whole logical star from G, since it was incident to an active edge and to no inactive edge. Restore each remaining nonselected slot in full. Represent every remaining selected slot by its single link and original interval.

The degree and order conditions for the [sparse damage theorem](wide_exterior.md#a-sparse-damage-version) hold. If an unmarked shore of a component contains a selected end, its anchor set is nonempty, contains no original mark, and its complement in G contains the three padded marks. Thus at least three logical edges from this set go to outside anchors and all survive. Their edge-disjoint realizations cross the physical cut. This proves the cut condition even for shores splitting slots. The use of the original padded marks is independent of whether some are subsequently omitted.

A single turn between deleted-link contacts in the expanded remainder uses through passages on a simple logical path. Its ends are actual anchors. No excursion returning to the same anchor can be part of a simple path, and each expanded edge has only its two outside contacts. Therefore the maximum such turn has length at most bJ. As \(W/J\to\infty\), the damaged bound gives
\[
                (\alpha-2\eta)n\ \le\ 1192(5\eta n+o(n)),
\]
a contradiction. This proves (2).

## What this rules out

At positive density, escape in the interval widths now requires either a nonintegrable concentration of incidences or escape in the remaining maximum prices. The latter is measured per logical vertex, without weighting by physical cost. The proof does not show that tight prices have bounded mean or that a true maximum price tending to infinity forces an interval of diverging width. These are different predicates. In particular the argument does not supply the fixed-data premise of [the regional theorem](marked_slot_loss.md).
