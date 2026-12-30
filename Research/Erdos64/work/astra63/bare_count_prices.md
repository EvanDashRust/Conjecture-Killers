# Bare steps suffice as the size parameter in circuit pricing

30 December 2026 UTC. Written refinement of [near-linear pricing](nearly_linear_prices.md). The count uses only bare logical edges. A large number of occurrences of ordinary bodies in series, even with both outer leads present, cannot pay this count. No hypothesis on the interval excess of a slot is used.

## 1. Statement and charging convention

Take an ordinary derivation strictly below the one-defect minimum N. Let R and K be the largest sums of true maxima and minima respectively on a logical circuit in any opening, each increased to at least three. Set \(L=\lceil\log_2(2R+2)\rceil\). Let B be the maximum of three and the number of **bare edges** on any simple logical terminal path in any opening. This can be taken only over proper occurrences if we additionally bound the bare count on **root circuits** by \(2B\). Then for absolute constants,
\[
                         K=O(B L^4),\qquad R=O(B L^C).          \tag{1}
\]
Thus \(L=O(\log(2B))\). This does not assert that all those bare edges are consecutive, nor that a terminal path is a circuit. At every opening with terminal bare bound B, two disjoint approaches from its poles to a logical circuit, allowing trivial approaches, give two paths together covering the circuit, so its bare count is at most \(2B\).

Use a charge of **two** instead of one. By averaging [the additive margin](full_third.md) with the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition), every raw menu A at extrema d,p has
\[
                        p-2d\ge 2+\gamma p                      \tag{2}
\]
for an absolute \(0<\gamma<1\). Thus \(X=2+A\), of maximum m and diameter D, satisfies \(2D-m\ge(\gamma/3)m\), also on unshifted sums. An opened terminal route with k raw terms and u actual unit edges has \(u\le B+2k\), since each nonbare slot has at most twice as many units as terms. In particular the translation in a maximizing step is
\[
                   m(X)=2+u-2k+\sum_j m(X_j)
\]
with \(2+u-2k\le B+2\). A slot's translation from the sum of its charged terms is nonpositive.

## 2. Transferring the threshold argument

First we have
\[
                           R\le B\,2^{O(\log^2(2L))}.            \tag{3}
\]
We give the changes in the [threshold proof](subquadratic_prices.md#1-quantitative-setup) explicitly to separate the roles of the old B. Work in a contrary sequence, so \(B\le R\to\infty\). All proper maxima are at most R by a circuit through their parent slot. We can take \(P_*=4R\) in that calculation; it is only used for the arithmetic sums and for the movement-chain ranges. In particular any list of maximizing charged children has summed maximum at most three times the parent's raw maximum. Replace L there by the associated comparable logarithm.

* The [advance tests](signed_track_activation.md#2-the-consequent-advance-test), including the [short connector](scale_movement.md#2-the-prices-of-connecting-paths), are on the original physical movements. The charge cancels between parent and child. Their uniform estimate (4) of the threshold proof holds unchanged with \(F=B,\ W=2^{C_0\log^2(2L)}\). In fact the unrestricted list test needs only the error \(O(TL^5)\) on steps through scale T. No logical length enters.
* In the [fixed starting coefficient proof](narrow_prices.md#3-a-fixed-positive-density-above-the-new-threshold), an expansion with k continuing children and other raw terms of summed maximum S has cost outside those k at most \(B+2k+3S\). This pays all the leaves and branching nodes at cost \(O(BL^2)\) apart from their variable terms in the expansion to \(m/\log^2(2m)\). At a unary step with \(\Delta>8B\) it gives \(S\ge\Delta/6\), so the retained raw terms have diameter at least \(\Delta/12\). At smaller steps use the unchanged movement estimate or independent cut-shore and sibling menus. Consequently if the number of plain steps is below \(m/100\), summed retained diameter is at least \((.98-o(1))m/12\), with endpoint losses \(o(m)\) as there. Plain steps still cost two and add at least one in cardinality. This gives a fixed positive coefficient also on sums by the same small-term pooling.
* In the coefficient ascent of [Section 2 there](subquadratic_prices.md#2-density-above-the-new-threshold), use (2) on charged sums, with \(\gamma/3\) as margin. The additive gain lemma uses only the diameter and normalized differences and is invariant under the change of translation. The loss on descent to the chosen child is at most \(B+2\) instead of \(B+1\). At an incompatible step the true set of advances still has twice its diameter at least \(\Delta-2\), since neither advances nor their extrema changed. Thus the threshold and error estimates there follow with enlarged absolute constants. The charged maximum behind an actual slot of maximum m lies between m and \(3m\), so the same relative half-density estimate holds.
* The [rounded caps and interruption estimate](subquadratic_prices.md#3-interruption-estimates-above-the-new-threshold) now use precisely this half-density estimate. Checkpoints with a large incompatible alternative use its true menu plus the same shift. Their intervening adjustments are from actual sibling or shore prices as before. No coefficient on the number of logical slots occurs in this count.
* In the last expansion at the maximum circuit R, let U be its exposed units, f the number of remaining raw terms, and A their summed maxima. Endpoint losses are \(o(R)\). Now \(U-2f\ge\gamma A-o(R)\) by (2), while \(R\le U-2f+3A\). Thus \(U-2f=\Omega(R)\). Charge this as a sum over expansions by subtracting **two** per unexpanded child and nothing per expanded child. Each noninitial expansion with k expanded children contributes at most \(B+2k\), the initial circuit at most \(2B+2k\). A unary step contributes at most its actual advance and a plain one contributes two. These are exactly the estimates used in [the final contradiction](subquadratic_prices.md#4-conclusion), so interrupted alignment proves (3).

In particular, this proof never applies a diameter comparison to a path obtained by removing paid steps. Only the **accounting** for those steps has changed.

## 3. The minimum-price bound using the same bare count

Suppose instead \(K/(B L^4)\to\infty\). Start at a circuit with minimum K. Expand a list of independent raw terms as in the [binary minimum frontier](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit), with heavy threshold \(T=\lfloor\tau K/L\rfloor\), for a sufficiently small fixed \(\tau>0\). No bound on ordinary route length is needed. At a fork use any terminal route containing two compatible heavy immediate children; at a stop avoid the only possible one. Otherwise use the incompatible split with its independent shore turns. If n fork or stop expansions and t binary moves have occurred, then
\[
               u-2k\le 2B+(B+2)n+2t,\qquad \#\text{turns}\le2t, \tag{4}
\]
with k the currently exposed raw terms and u the actual units. At a binary step only one crossing slot is unpacked. A turn can later be replaced by a passage on a logical cycle through the two contacts in its 2-connected shore. This adds at most \(2B\) to \(u-2k\). All raw terms then exposed inside the shore have maximum at most T since the two crossing terms were the only heavy immediate children of that opening.

Here is the needed count in place of the old donor calculation. Let b count **all** raw terms and turns above T on the current list. For \(H\ge T\) let S be the summed maxima of all terms at most H. Replace only the turns above H as just described, at cost at most \(2Bb\). Keep all newly exposed raw terms outside S. Then
\[
                   S=O(K+B(1+n+b)+t+H\ell(H)),\qquad
                      \ell(H)=1+\lceil\log_2(H+1)\rceil .       \tag{5}
\]
Indeed all raw gaps are at most K by [switching at true minima](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). Each nonsingleton turn of maximum p and minimum d has \(p-2d\ge\gamma' p-O(1)\) by the [damaged margin](damaged_margin.md), and diameter at least \(p/2\). Apply the [explicit loss](route_trim.md#an-explicit-interval-loss) at H to the selected raw terms and turns, with the same constant for turns by [the three-low check](binary_minimum_frontier.md#3-a-bound-on-all-large-terms-of-the-frontier). Put \(E(H)=2^{38}H\ell(H)\). Unless \(S\le 2K+4E(H)\) they supply a real interval of width at least K. Absorb all unselected raw terms from minimum through maximum by overlapping translates. By (2) and the turn margin the resulting cycle interval has excess at least
\[
              cS-O(t)-2B-(B+2)n-2t-2Bb-3E(H)
\]
for fixed \(c>0\), proving (5) by dyadic exclusion.

Every current maximum is at most R since all choices are simultaneous in one actual physical cycle. Apply (5) at \(H=2U\) to count terms with \(U<p\le2U\) for successive doublings from \(U=T\) through R. This gives
\[
                  b=O\big((K+B(1+n+b)+t)/T+L^2\big).
\]
Here \(B/T=o(1)\), so the b term on the right is absorbed. Whenever \(Bn\le K\) and \(t\le K\), it follows that \(b\le J=C_\tau L^2\) for a sufficiently large fixed constant.

If no heavy raw terms remain, replace every heavy turn, costing \(2BJ\) in (4). Let S now include all remaining terms of both types after these replacements. They all have maximum at most T. Set \(U_0=2B+(B+2)n+2t+2BJ\). We have \(K\le U_0+3S\), since the expansion only restricts choices on the starting circuit and each raw maximum is at least one. The whole interval test then gives
\[
                       0> cS-O(t)-U_0-3E(T).
\]
This is impossible when \(n\le 2J,\ t\le\epsilon K\), for sufficiently small fixed \(\tau,\epsilon\), since \(BJ=o(K)\). The same numerical lower estimate follows from the singleton minimum if the trimmed interval would be empty.

As in [the fork-first rule](binary_minimum_frontier.md#5-finding-a-full-binary-tree), this forces a full binary tree of depth \(h=\lfloor\epsilon K/(4J+4)\rfloor\). Otherwise execute shortest available descents to forks before executing any stops. Each fork increases the heavy raw count, so there can be at most J forks and then at most J stops, including an initial heavy term if it is already a stop. Total binary steps are bounded by \(2Jh\); the frontier bound applies through each of these tests. The result would have no heavy raw term, just excluded.

The resulting tree consists of actual proper occurrences of maxima at most R. By (3) and \(K\gg B L^4\),
\[
                    \log(R/h)=O(\log^2(2L))=o(\sqrt{\log R}).
\]
This contradicts the [finite height bound for binary splits](deterministic_parallel.md). Such trees in a growing denial sequence have the bounded donor of [donor trimming](donor_trim.md#setup). This proves \(K=O(BL^4)\).

## 4. The final threshold and the private-arm consequence

Reuse the [logarithmic threshold proof](nearly_linear_prices.md#3-return-to-the-physical-sections-for-the-logarithmic-loss) with \(F=B+K\). Its section estimate uses only the movement menus, the return of cost at most K at each proper node, and the absolute gap K. None of these facts changes under the charge of two. The thin-step argument uses [bare embedded loss](embedded_loss.md) in the one opening with every slot other than the continuing one bare. The density and net charge checks are exactly the modified checks in Section 2 here. The starting coefficient can be any fixed sufficiently small constant, since even the new \(1/12\) diameter estimate is absolute. Thus \(R=O((B+K)L^{C'})\), proving (1).

For an arm as in [private rigid descent](private_rigid.md), the conclusion there strengthens at a slightly weaker geometric target. In (1) and (2) of that note one can require \(m_Y\) instead to count **bare logical edges on a single simple terminal route in Y's own opening**. This count need not be consecutive. Here are the changes to that proof.

* At all nodes declare the boundary by the new bare terminal count exceeding B. A node with count at most B gives at most \(2B\) bare logical steps on any circuit. Use the bill \(u-2k\) of (4) instead of \(u-k\). An initial circuit reserving Y costs at most \(2B+2\) on that bill. Fork or stop steps cost at most \(B+2\), binary ones at most two, and replacing a heavy turn at most \(2B\). At activation use (2) on small raw terms. The larger rigid terms consume \(J(2+\mu)\) on this convention. Thus one sufficient finite trigger replaces (6) there by
\[
                W>3H(T)+(4J+2)(B+2)+4Jh+J(2+\mu) .
\]
In fact the fork, stop and replacement bills are at most \(2J(B+2)+2JB\). The same asymptotic choices still satisfy this condition.
* For the small-surplus root X of Section 5 there, its estimate (8) still applies with the ordinary logical circumference in its proof. Now bound \(R_X\) by the maximum bare terminal count anywhere in X's derivation using (1) here. A terminal path of that bare count lifts inside each ancestor on the way to X, so its first threshold-crossing ancestor Y has maximum at least that count. The rest of Section 5 is unchanged. The crossing is necessarily rigid since a parallel opening has bare terminal count at most one. If Y is noninitial, a return round its immediate parent costs at most \(2B+2\) in **the charge of two**. This last assertion is not a bound in the old \(u-k\) convention.

There is a useful joint form. Set B at the bare count threshold above and take the selected Y. A logical path with m bare steps can be arbitrarily longer than a circuit. Nevertheless in the completion of Y's own opening the [ten-cycle cover](unrestricted_paths.md#2-arbitrary-paths) gives a cycle carrying at least \(2m/5\) of those steps. This cycle might use the marker. It would be incorrect to infer a physical closing path through that marker.

## 5. The bare edges can be required on one unmarked circuit

In fact let D be the maximum of three and all bare counts on **actual logical circuits** in all openings, including the root. Then
\[
                         R=O(D L^{C''}).                        \tag{6}
\]
Here an actual logical circuit avoids the marker. The following argument is needed since the ten-cycle cover alone can use the marker.

Suppose \(R/(D L^{A})\to\infty\), with A fixed sufficiently large below. By (1) there is a simple terminal path in a **proper** occurrence with b bare edges, \(b\ge R/L^c\) for some absolute c eventually. Indeed we can take B to be the larger of D and the maximum terminal bare count over the proper occurrences. The path has total logical length at most R since it extends at full prices and the occurrence has maximum at most R. Fix \(a>c+5\), \(A>a+2c+10\), and put \(T=\lfloor b/L^a\rfloor,\ H=\lfloor b/L^2\rfloor\).

Partition this path at every T-th bare edge, with a uniformly random initial offset modulo T, into consecutive tiles with at most T bare edges each. As in the [terminal tile argument](unrestricted_paths.md#1-terminal-traversals), keep every chord or off-path component whose contacts lie in one tile and restore all retained slots. A discarded incidence on the path must lie within D **bare** steps of a break since a chord or a passage between extreme contacts closes a simple logical circuit. At a particular logical site the probability of this is \(O((D+1)/T)\), including when many nonbare edges have the same bare coordinate. Thus we can take a partition with summed charge
\[
                     \sum z_i=O(1+R(D+1)/T)=o(b).
\]
The endpoint charges and the two original marker ends are included. No bound on the number of sites at an individual bare coordinate has been used.

Tile through maxima \(b_i\) sum to at most R, since they are simultaneously realizable on a terminal path of this proper occurrence. Hold aside those above H. Their original bare steps total at most \(TR/H=o(b)\). Also set aside tiles with \(b_i\le C_3 z_i\), costing \(o(b)\) bare steps for any fixed \(C_3\). For large enough \(C_3\), the [physical tile comparison](physical_tile_cut.md#longest-physical-cycle) on the remaining connected tiles gives a unit pair, \(b_i-2d_i\ge\xi b_i\) and the input to the explicit endpoint loss at H. Thus their simultaneous interval has width and excess at least \(c_4 b\) for an absolute \(c_4>0\), since \(\sum b_i\) there is at least \(b-o(b)\) and \(H\ell(H)=o(b)\).

Keep every original path slot in the set-aside tiles, and the actual return of the proper occurrence through an immediate parent circuit. Their units minus twice the number of their raw terms are at most
\[
                                  o(b)+D+2=o(b).
\]
If \(K\le c_4 b\), the interval absorbs all those terms by true-minimum switching, and their full extrema pay twice their count by (2). This gives an impossible cycle interval. Hence \(K>c_4 b\), in particular \(\log(R/K)=O(\log(2L))\).

Now repeat Section 3 with D in place of B. The only needed change is the bare cost of a fork or stop. The [short-route selection](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit) works in the weights one on bare edges and zero elsewhere, with bound \(30D\). To verify this, a stop can use an initial path of cost at most D on a circuit and replace an unwanted edge along a circuit, simplifying the resulting walk, for total at most \(2D\).

At a fork minimize bare cost while retaining one or two required slots. Each section between required slots or terminal ends costs at most \(8D\). Otherwise choose a site in the section at bare distance at least \(3D\) from each end along it, and take a path of bare cost at most D to a terminal by 2-connectivity. Split the latter at its successive visits to the chosen route. Each displacement in route coordinates costs at most D along the route by closing its span with that excursion, or it is just one step. Starting within D of the chosen site, the next hit therefore remains in the unmarked section. The excursion itself must cost at least its coordinate displacement by minimality. Summing shows all visits remain within D of the chosen site, so no terminal can be reached. This reasoning works with zero weights. A dipole is immediate. A heavy turn replacement still costs at most D using a shore circuit.

Thus (4) now has upper bound \(D+(30D+2)n+2t\), with no change to the asymptotic estimates. The only needed input from (3) there is the estimate on \(\log(R/h)\) for depth \(h=\lfloor\epsilon K/(4J+4)\rfloor\), now immediate from \(\log(R/K)=O(\log(2L))\). Since \(K/(D L^4)\to\infty\) this gives the same contradiction. This proves (6).

Finally the private-arm consequence of Section 4 now works with a threshold on bare edges of an **actual circuit in the selected opening**, using (6). The finite trigger on the charge of two may use
\[
                     W>3H(T)+(64J+1)(D+2)+4Jh+J(2+\mu).
\]
Use the short-route selection just verified and the same substitution count. An initial circuit reserving Y costs at most \(D+2\), and the other bills are \(2J(30D+2)+JD\) and \(4Jh\). The same asymptotic choices work. The large circuit in the first crossing body gives a terminal price at least half its bare count, by two disjoint approaches. This avoids any appeal to a virtual edge to complete a price test.

These are written deductions using the previous comparison and arithmetic results. [Finite checks](check_bare_count_prices.py) and [receipt](check_bare_count_prices.txt) check the new two-unit budgets and shell arithmetic. No uniform threshold on B itself follows here.
