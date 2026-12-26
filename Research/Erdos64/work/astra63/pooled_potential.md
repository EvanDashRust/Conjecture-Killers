# A common charge for signed growth in many separate passages

Use the setting and written dependencies of [the exterior potential](exterior_potential.md). Here is a version allowing many return arms on different supports with a **single** charge for the exterior set. This matters when there are many more possible exterior labels than sites on a single arm.

Let \(X\subseteq H\) be finite simple with H 3-connected, X dyadic-free of order at most the [one-defect minimum](terminal_comparison.md) N. Take disjoint connected physical sections \(F_i\) with distinct terminals in each. Mark u sites in total, including all terminal occurrences. Every unmarked site has all its H incidences in its section or to a common set Y of actual vertices outside all sections, with those edges in X. Let T bound the length of **any** simple path within an individual section before adding Y. Put \(L=\log_2(2T+4)\). With \(K_i\) the simple terminal spectrum and \(d_i=\min K_i\), the conclusion is
\[
            \sum_i d_i=O\left(\left(u+|Y|+\sum_i\Phi(K_i)\right)L^{208}\right),       \tag{1}
\]
where \(\Phi(K)=|(3K-K)\cap[2\min K,2\max K]|-1\). In particular \(|3K-K|-1\) can replace \(\Phi(K)\). Neither u nor \(|Y|\) is required to be at most T.

## The part needing a new argument

In a contrary sequence T and the orders are unbounded since every section contributes two marks. Use the same unbounded-order convention as the potential proof, hence the full finite comparisons there. Use its rules with this L. Write \(j_i=\Phi(K_i)+|K_i|-1\), \(J=\sum j_i\), so \(J\le2\sum\Phi(K_i)\). The decreases of J, the costs of paid steps and the changes of marks and exterior labels do not require any bound on the number of old labels. In particular before charging final poles on reassembly there are at most \(u+46J\) original or newly paid internal marks and at most \(|Y|+46J\) actual labels in the simultaneous descent. Here new marks and labels are counted at the actual rail cuts, not at all hypothetical continuations in a lookahead.

In the earlier clean-node search a single frontier could use a number of exterior labels bigger than T. Call a section blocked as soon as its actual descent encounters a run in which the policy cannot find a clean node or the end of the run within \(\lceil30 L\rceil\) free choices. Abandon that section after this one witness, charging at most T to its distance. We show the aggregate cost is negligible.

Take the resulting binary frontier in each abandoned section as in [the clean-node proof](exterior_potential.md#reaching-a-clean-node-and-forcing-a-unit-edge). At every split keep two free alternatives. Between splits only unary series steps are used. If some such path stops earlier we could have taken it. Thus there are at least \(2^{30L}\) free nodes per abandoned section at this depth. There are no new internal marks or labels on these hypothetical continuations. Pole exposures are a reassembly bill only. The nodes' interiors are disjoint and avoid all their poles, since descendants move within separate open branches and old terminals are never made internal. Each node keeps both poles and all branches for its fold, omitting terminal pendants. Both pole degrees there are at least two, with no direct pole edge at a positive free choice. Discard nodes containing an internal mark, at most \(u+46J\) in all.

Let S be the union of the original and actually introduced exterior labels. We have \(|S|\le |Y|+46J\). They are off the frontier nodes, since a discarded rail label is never in another retained task or its restored pendant. Each remaining frontier node fails the S fold. It has an opening of power length, allowing two, between distinct S sites. A duplicate incidence already gives such an opening. Otherwise the dyadic must use the apex. The lengths are at most \(T+2\). Use the [opening count](congruent_core_order.md#opening-and-marking-budgets) as follows.

1. Take a maximal family with disjoint pole pairs. Its openings can use those poles, but are disjoint off S. Thus \(O(|S|L)\) poles suffice to meet every pair. Call that set A.
2. For every different pole outside A keep one node with that pole. Merge its A end with the exterior labels, keeping just the interior incidences and the other pole. The combined site has degree at least three if the fold is simple, since the A end had at least two edges and the original failure requires exterior incidences. Only the other pole can be low. The one-defect comparison therefore forces an opening, with a duplicate treated as before. These openings are disjoint off \(A\cup S\), giving \(O(|S|L^2)\) distinct poles in all.
3. Now fold **both** poles with the labels at every remaining node. Again there is an opening, since all internal sites retain their full degree in a simple fold, and a duplicate already pays. This time the opening interiors avoid all poles, and are private. Thus there are at most \(O(|S|L^3)\) nodes in all.

These comparisons do not need a bound on the number of neighbors of any one site. The lifted paths count only original edges in one section and up to two exterior incidences. We obtain
\[
       T\,\#\{\text{abandoned sections}\}
          \ \lesssim\ T 2^{-30L}\,(u+J+(|Y|+J)L^3).
\]

## The other sections

On each remaining descent the [clean runs, returned-price ladder and cap](exterior_potential.md#even-gains-at-returned-prices) apply unchanged. The number of power levels in the cap comparison is controlled by \(T+2\), regardless of the number of labels. When choosing a fixed comparison pole use one witness along the entire contrary sequence, as in that proof. For clarity the only estimate on the runs we use is
\[
         f_i=O((1+j_i)L)+O(R_i/L^{11}),
\]
where \(f_i\) counts free choices and \(R_i\ge d_i\) is the actual price returned at the root. This estimate is uniform on the retained sections by the same contrary-subsequence argument on a violating chain. Indeed all their simple paths including the full private branches cost at most T before adjoining labels. The earlier requirement on the number of labels or marks in the clean-node search has just been replaced.

Reassemble all retained terminal cores together. The number of marks with multiplicity is \(O(u+JL^{200}+\sum f_i)\), and the union of labels has order at most \(|Y|+46J\). Transfer a mark in a hanging component to the joint, dropping that component. Remaining hanging components at unmarked bivalents have at least two distinct actual exterior labels, by full stars and host connectivity as in the single-section proof. A two-site core can be charged to its two marks. Each larger core has constant terminal spectrum and hence congruence modulo four. Apply [the whole-core order estimate](congruent_core_order.md) to the family. Since a path of price \(R_i\) remains in each one,
\[
        \sum R_i\ \lesssim\ (u+|Y|+J)L^{208}
                             + L^{-3}\sum R_i .
\]
Absorb and add the abandoned-section bound. This proves (1). It is a written consequence including the earlier finite and structural inputs, with no claim of an effective bound on N.

## Use at a fixed scale

Suppose \(T\le D^A\) for fixed A, there are \(O(1)\) marks per section and \(|Y|\le m\). With \(L_D=\log_2(2D)\), the number of sections having
\[
       d_i\ge D^\gamma,\qquad |3K_i-K_i|< d_i/L_D^{210}
\]
is \(O(m L_D^{208}/D^\gamma)\) for any fixed \(\gamma>0\). Indeed restrict to those sections and absorb both the signed-count and mark terms in (1). The same proof with threshold \(L_D^b\), \(b>210\), gives \(O(m L_D^{208-b})\). Bounded additive shifts, including taking a single final edge, change neither the signed cardinality nor these conclusions with an extra logarithm in the denominator. These counts can therefore supply the signed-size hypothesis in [the return test](power_returns.md) at a small loss. A cheap adjustable menu is a separate input.
