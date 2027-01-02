# Summing last menus over separate punctures

2 January 2027 UTC. A large final piece obtained by a turn need not be confined to the ball protecting that turn. It suffices to confine its boundary. An elementary tree count then lets us add the charges for the complete open pieces.

## 1. Statement

Work in X on the hypotheses of [the turn price theorem](radial_time_menus.md#1-statement-and-inputs), including its true comparisons, services and angular hypotheses. At each of s indices keep a nonempty connected set \(Y_i\) of subpower order and a true geodesic in \(X-Y_i\) of length in \([D/3,D]\) with both ends adjacent to \(Y_i\), where \(D\ge n^a\) for fixed \(a>0\). Write \(p_i\) for one end. Suppose the **connected** sets
\[
            H_i=Y_i\cup B_i(20),\qquad
        B_i(t)=\{v:d_{X-Y_i}(p_i,v)\le tD\}
\]
are pairwise disjoint. Then we have
\[
          s D^{1-o(1)}\quad\text{pairwise disjoint actual open pieces},
     \qquad\text{each with maximum at least }D^{1-o(1)} .       \tag{1}
\]
They obey the individual comparison and last label tests of the turn price theorem. All open stars are full on restoring a joint and the relevant true last labels. No joint or label of any retained piece is open in any other. Each joint and its labels lie in their own \(H_i\). With the [two-color receiver input](shared_rank_colors.md#1-physical-statement) on the same hypotheses, they therefore give \(sD^{1-o(1)}\) different internal receivers, with at least \(D^{1-o(1)}\) different neighbors each, private even across pieces. In particular, at any fixed \(\delta>0\),
\[
              \sum_{\deg_X(x)\ge D^{1-\delta}}
                            \deg_X(x)\ \ge\ sD^{2-o(1)} .        \tag{2}
\]

These conclusions hold also on growing sequences with varying s. The uniform subpower bounds on the input labels and on the global low count are part of the assumptions. We only claim the displayed estimates at growing order, not an effective value for the exponent hidden in a numerical test.

## 2. Locate the boundary, including at a long first-distance event

Fix one i and temporarily omit the index. Apply [the full turn proof](radial_time_menus.md), with the following extra convention in making its **conventional** children. Write Y for the initial label set and Z for the currently used connected set of labels. Maintain
\[
              Y\subseteq Z\subseteq Y\cup B(8).
\]
All assigned neighborhoods of the working geodesics are inside \(B(2)\). Indeed at the start the whole neighborhood through the initial length fits there. The [nesting check](radial_time_guard.md#3-reference-and-boundary-bookkeeping) for the short-fan, linkage and ordinary restorations uses literal inclusion of regions, not just an order bound. Its current path is part of the neighborhood. A supported child does not enlarge Z.

Consider a proposed conventional child, first constructed with its whole new connected label set \(Z^+\supseteq Z\), including the additional short connections as usual. This step may guard the two ends of an edge whose access from the parent pole is expensive in the ordinary through core. [The every-edge test](radial_time_lift.md#2-every-core-edge-at-a-near-ambient-site) selects the actual subarc for the child near the **pole side** of such a test. The conclusion needed here is exactly the nesting of the new geodesic and its neighborhood, inside \(B(2)\). No ordinary access to both remote ends has been assumed.

Keep Z and precisely those components of \(X[Z^+-Z]\) meeting \(B(6)\). This gives a connected label set, since every added component has a direct attachment to Z. The individual fixed trials in [the depth proof](radial_time_guard.md#5-finite-depth-and-choice-of-exponents) add \(o(D)\) sites, even before diagonalization. Every retained component lies in \(B(8)\), because it misses Y. Both new end incidences are retained. A shortening of the child geodesic or any visit in its neighborhood through its own length would have cost at most D from a site of \(B(2)\) while avoiding Y. It cannot meet a discarded label. Thus both the geodesic and the whole assigned neighborhood are unchanged. No lost guard is needed to extend later paths. A conventional child begins a fresh first-kind test in X at the actual retained connected labels, with no inherited terminal price restriction. This pruning is only at that renewal. In particular one may not simply remove a guard in the middle of a supported comparison.

The trial now iterates with the same volume bound. At its output the last labels lie in \(Y\cup B(8)\). By [the actual access proof](radial_time_menus.md#5-access-and-actual-last-prices) every final joint has, off the actual final labels, an access of price \(o(m_{\rm first})\) from a site of the last first-kind geodesic. Here \(m_{\rm first}\le D\). Hence these joints lie inside \(B(3)\). This proves that **all boundary sites** of the output pieces belong to H, without restricting the order or reach of their interiors.

The subsequence formulation of the cited argument is enough. At any fixed positive loss in the exponents, if even one of the s tests fails to have the stated local output with the boundary condition at arbitrarily large orders, select such a failed test at each of those orders. The same trials and diagonalization give the local output on a subsequence with losses tending to zero, a contradiction. This justifies uniform estimates before summing. The same argument applies to the receiver test.

## 3. An elementary disjointness calculation

Here is a finite fact. Let \(H_1,\ldots,H_s\) be disjoint connected nonempty sets in one connected graph. At i take any collection of pairwise disjoint, connected nonempty sets W whose outside neighbors all belong to \(H_i\), with each W having at least one such neighbor. W may itself meet \(H_i\).

Discard each W meeting \(H_j\) for some \(j\ne i\). At most \(2s-2\) pieces are discarded **in total**. Indeed such W contains the whole \(H_j\), by connectedness and avoidance of \(H_i\) there. Further, the entire component of the graph minus \(H_i\) containing \(H_j\) lies inside W. Thus for fixed i different discarded pieces use different components of this kind. Contract all \(H_i\) to distinct named vertices, take a spanning tree and prune leaves without names until none remain. Removing name i from this tree leaves at least as many branches as there were counted components at i. Distinct such components cannot be joined by contractions of the other connected sets. The sum of the named degrees is at most \(2s-2\) by the degree sum since all unnamed vertices have degree at least two. This includes \(s=1\).

The remaining pieces are mutually disjoint. Otherwise one at j would give a path from an intersection site to \(H_j\) missing \(H_i\), which would place a site of \(H_j\) in the piece at i. The same exclusion gives the absence of boundary hits across tests.

Apply this fact to the actual open pieces of §2. Full stars after restoring their stated contacts give exactly the required boundary condition. The lost \(2s-2\) pieces are negligible. The comparison with two different possible colors uses each individual list, so summing over witnesses with different labels changes none of the hypotheses. This proves (1) and (2), as well as \(sD^{2-o(1)}\le n\) from the disjoint neighbor sets.

## 4. Compact cycles

Under the combined hypotheses of this note and [the separate failures near a cycle](expander_private_turns.md#1-result), every fixed power violation
\[
            m=|C|\ \ge\ (1+\Delta(X))\,\operatorname{diam}_X(V(C))\, n^\epsilon
\]
supplies (1) and (2) at \(s=\Omega(m)\) and some polynomial \(D\), by [the shortened trials](expander_private_turns.md#5-a-shorter-trial-in-each-protected-region). Each selected joint and actual label belongs to the corresponding \(H_i\), at X-distance \(O(D+\ln(2n))\) from the original cycle. We make no claim that a large private open piece lies in a prescribed ball, or that pieces at many different measured cycle scales remain disjoint.

In particular let \(w=1+\operatorname{tw}(X)\) and assume \(w\ge (1+\Delta(X))n^\sigma\) with fixed \(\sigma>0\). Apply [the diameter renewal](variation_lower.md#3-the-short-deletion-regime-gives-a-linear-degree-exponent) **without** the short-deletion hypothesis. At each step it produces a genuine cycle of length \(m\ge w n^{-o(1)}\) as the next longest cycle, with diameter tested in X. If none of the bounded number of measured cycles satisfies the displayed violation at \(\epsilon=\sigma/4\), the same decrease by \(n^{-\sigma/2}\) follows at every step, impossible. Hence on the combined inputs, at some fixed \(b>0\) there are at least \(w n^b\) disjoint open pieces, with different internal receivers each having at least \(n^b\) different neighbors in its own piece. Indeed take b sufficiently far below the fixed exponent of D. Their orders alone give \(w n^{2b}\le n\). This does not force a linear relation between w and the order, or exclude smaller polynomial width.

[Controls](expander_private_turns_check.py) and [receipt](expander_private_turns_check.txt) include the boundary tree count and the component trimming at conventional restarts.
