# Nearly linear circuit maxima and a polylogarithmic price cut

29 December 2026 UTC. This combines the signed two-track estimate, the threshold calculation and the genuine full plain subtree. It applies to every [physical ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) of order below N without V or W. All assertions about growth are written results with the earlier comparison and computer-assisted dependencies. No numerical value of a limiting constant is supplied.

## Parameters and conclusion

Take M and K to be the maxima of three and, respectively, the number of steps and the sum of **true minima** on a logical circuit. Let R be the greatest sum of **true maxima** on such a circuit. Take these parameters over the openings of the entire derivation. In particular alternatives at a parallel opening count together as a circuit. The only empty price data below are on a discarded list, where the sum is zero. Put \(L=\lceil\log_2(2M)\rceil\).

There is an absolute C with
\[
            \boxed{K\le C M L^4,\qquad R\le C M L^C.}           \tag{1}
\]
Thus every actual physical cycle obeys the second bound. In a proper opening **every simple logical path** has sum of slot maxima at most \(5R/2\). In particular for a logical circuit in a proper rigid opening one may use the cut of [the last section](#4-removing-even-the-serial-bridges) to control the actual high prices throughout its return core. Neither M nor the total order of an arbitrary counterexample is bounded absolutely by this result.

## 1. First get an arbitrarily small power loss

Use the polynomial theorem through [the flow proof](polynomial_logical_prices.md) first. Its conclusion gives \(\log(2R)=O(L)\) and the same bound for the logarithm of every simple path length. In particular the B of [the subquadratic calculation](subquadratic_prices.md#1-quantitative-setup), which is at least M and controls all logical paths in proper openings, is \(O(M L^2)\).

Now [signed activation](signed_track_activation.md#1-the-interval) gives hypothesis (2) of that calculation with **\(\nu=1,\ a=5\)**. Indeed at a dyadic floor d of the maximum movement use \(2d\) as the maximum input bound, and the offered parity is exactly that of the summed maxima used in the repeated-position argument. No significant fraction of the input prices need be consecutive. By formula (3) there,
\[
                     R\le M\,2^{O(\log^2(2L))}.                \tag{2}
\]
The price calculation starts at an actual circuit, including if the root has no external return. Its uses of the open path estimate are only on proper raw occurrences.

## 2. The maximum true minimum

Suppose \(K/(M L^4)\) is unbounded. Take a sequence where this ratio tends to infinity. Since \(M\le K\le\max(3,R)\), we have \(M\to\infty\) and \(\log(2K)\asymp L\). Apply [the plain-subtree theorem](plain_subtree.md#1-result) with its B equal to K. This gives a genuine complete binary tree of plain splits at a proper occurrence, of depth at least \(K^\epsilon\) with some fixed \(\epsilon>0\). All node minima there are at least \(cK/L^2\). Every node maximum is at most R since the node is proper.

At every internal node each full outgoing branch, including its two actual leads, offers a power by the fresh bivalent test on its child. The two powers differ at a split or else the two branches already close to a dyadic. The number q of possible powers throughout this subtree satisfies
\[
                 q\le 1+\log_2(R L^2/(cK))=O(\log^2(2L))
\]
by (2). By [the upper bound on a plain tree](plain_palette.md#1-pure-binary-splits), its full depth is at most \(2^{O(q^2)}=2^{O(\log^4(2L))}=K^{o(1)}\), a contradiction. Only the proved quadratic exponent in q was needed. No stronger assertion about abstract menus enters. This proves the K bound.

## 3. Return to the physical sections for the logarithmic loss

We improve (2) once more. Reuse [the notation of the threshold calculation](subquadratic_prices.md#1-quantitative-setup), allowing its L everywhere in this section since the two logarithms are comparable. Put \(F=B+K\). We replace its \(W=2^{C_0\log^2(2L)}\) by **\(W=L^{5000}\)**. We claim the same chain estimate (4) of that calculation on every maximizing chain starting at a proper occurrence of maximum at most m, for
\[
         F W\le m\le4P_*,\qquad
         (F+T+H)W^{1/2}\le m .
\]
Here \(P_*\) is the polynomial price bound taken there. The claim is
\[
               \sum_{\substack{\rm nonplain\\\Delta_i\le T}}\Delta_i
                                      \le m L^{-2000} .          \tag{3}
\]
It does not need the connector limit H. It concerns only actual chains, as used in that proof.

By [true-minimum switching](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima) all gaps of each raw menu are at most K. This switching assertion uses just the true minima on each opened logical circuit. There is a physical return of price at most K around every proper raw occurrence, by using the rest of an immediate parent circuit at actual minima, including the two flanks.

Use \(\gamma>0\) for the charged margin. Stop considering the chain once the maximum drops below \(C_1(K+T+1)\), with \(C_1>100/\gamma\). The remaining advances cost at most that cutoff plus T if a last selected crossing step is charged. Above it, for each dyadic band \([D,2D)\) of **parent** maxima, separate out a possible last step exiting the band, costing at most T when selected. Partition the remaining consecutive steps greedily into sections of total advance at most \(\gamma D/10\). Set apart steps larger than that amount individually. There are only \(O_\gamma(1)\) sections and set-aside steps per band since the total drop is at most D. Every such individual step costs at most T when counted. All bands that occur have \(D\ge C_1(K+T+1)/2\).

On each section keep the steps of interest having a unit pair in their full advance menu. By [signed activation](signed_track_activation.md#1-the-interval), their contribution S to the summed maxima gives an interval of advances of width at least
\[
                          c_2 S-C_3 T\log^5(2T),
\]
using (1) of [the local data](scale_movement.md#1-local-data). This assertion is only needed if the right side is positive and at least one such step exists. Other steps are fixed at maxima. If the interval has width at least K, include the immediate return at the top, then use the last child's **whole** menu. Its maximum is at least D. All translates overlap or abut, and the cycle interval has excess at least \(\gamma D-K-\gamma D/10>0\), impossible. This is the [actual section test](section_prices.md#2-three-tests-on-one-whole-section).

There are \(O(L)\) bands, so all these costs total \(O(KL+T L^6)\), which is \(o(m L^{-2000})\). A remaining nonplain step cannot have another selected sibling, another compatible nonbare slot or an incompatible nonbare slot, all of which supply a unit step. Thus it is [thin](unrestricted_reserve.md#2-what-the-maximizing-choices-buy), with both advance and connector bounded absolutely. Apply [the original selected-position estimate (5)](no_raw_prices.md#the-clock-for-selected-positions) just to these steps on the **whole** chain with upper bound m, giving summed cost \(O(m2^{-c_4\sqrt{\log m}})=o(mL^{-2000})\). This proves (3).

To apply the remaining [density and final counts](subquadratic_prices.md#2-density-above-the-new-threshold), take W to be \(L^b\) for an absolute b at least 5000, enlarged if needed. Formula (3) continues to hold. Here is the order of the constants. In the initial density estimate every large body has \(f\ge m/100\) eventually. Indeed if the plain count is below \(m/100\), after charging its two units per step and the negligible losses in that calculation, the retained diameter is at least \((.98-o(1))m/8\). Its interval loses \(o(m)\). The negligible bounds use only \(W\ge L^{5000}\). Thus a common initial coefficient (say \(1/400\) after charging and taking sums) works regardless of b. The fixed number of increases is independent of b. Take b large enough that W dominates the fixed losses in powers of L at all those stages, including the \(L^{1000}\) final error requirement.

In particular the accumulated binary-split threshold is \(O(F W L^{b'})\) with fixed \(b'\) independent of b. The final deficit is \(O(F W L^{b'})+mL^{-2000}\) since every descended chain starts at a proper node of maximum at most m. For \(m\ge F W^2\) the error in (5) of that proof follows. Now if \(R>F W^6\), use its same plain cutoff \(F W^3\) and advance cutoff \(F W^4\). All nonplain terms below the advance cutoff are handled by (3) directly with \(m=R\) and \(H=1\). The count of plain opposing maxima above the plain cutoff uses the original-axis reflection calculation there. Only \(O(L^2)\) chains occur. The same net charge and interrupted alignment conclude \(R\le F W^6\). By the K bound and the choice of B this proves (1).

## 4. Removing even the serial bridges

An arbitrary terminal path in a proper opening closes along an actual exterior while retaining full independent choices on all its slots. It therefore has price at true maxima at most R. Apply [Locke's covering argument](unrestricted_paths.md#2-arbitrary-paths) to any simple logical path in that opening. Each of the ten cycles either already has price at most R or becomes such a terminal route on removing the marker. Each edge is covered at least four times, giving the asserted \(5R/2\) bound. A dipole is immediate. This does not supply an exterior for an arbitrary root.

For a union of j disjoint logical paths in a proper rigid opening and any \(T\ge1\), a set of
\[
                       O\big(j(1+R/T)^2\big)
\]
sites suffices to leave no slot of maximum above T in the return core on their surviving original sites. Indeed subdivide every such slot at one new marked site for this calculation alone. A path in the subdivision uses at most \(2+5R/(2T)\) such sites by dropping possible end midpoints and projecting. Apply [the weighted return cut](weighted_return_cut.md#finite-statement) with no exceptional passages. Replace any deleted midpoint by one original end. Any path between surviving original starts avoiding the translated cut would still avoid the old cut when subdivided. Every edge in the induced return core lies on such a path, by disjoint first hits as in [the return core calculation](path_price_cut.md#removing-the-largest-true-prices-from-a-return-core).

In particular take one logical circuit as base, dropping one edge to list its sites as a path. For each fixed \(a>0\), at \(T=\sqrt M L^{C+a+1}\) the cut has size \(O(1+M/L^{2a+2})\), with C as in (1). This includes serial class P bridges in [the previous cut](return_price_bridges.md), regardless of their ratio. The cut controls paths in the surviving graph. Incidences at the cut sites themselves may still be arbitrarily numerous.

The proof uses no new external order license. In particular the fresh comparisons in the [binary argument](plain_subtree.md#the-input-tree) are in a growing denial sequence, which is compatible with the order bound only if N is infinite. Formula (1) does not imply that a finite value of N is impossible. [Finite controls](check_nearly_linear.py) and [receipt](check_nearly_linear.txt) cover budgeting and full reserve arithmetic, independently of the structural inputs.
