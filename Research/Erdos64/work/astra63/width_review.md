# Independent audit of [width without gaps](width_without_gaps.md) and its two supporting lemmas

I found no counterexample or broken transfer under the actual least-(W)-failure hypotheses. In particular the argument does not require a relative gap bound. Its output bounds qualifying interval widths. It does not assign those widths as the maxima of untested slots.

## The fixed exterior and nesting

The opening containing the largest interval supplies a genuine circuit through e and any distinct f. In that circuit's exterior the chosen terms have signed costs \(+1\) for bare and \(-1\) for selected intervals. Hence \(t\le M\) and the exterior width is at least W, independent of **all** choices in f. With the first band \((D,2D)\), cheap ends satisfy \(x\le2D-1-2a+t\) and all other ends satisfy \(x\ge2D+1-a\). This gives separation at least \(W+2\) and the stated cheap upper bound by \(a+d_f\ge D+1\).

If each individual change to maximum with all others at minimum stays cheap, each change is less than \(3\tau\). Making those same changes one by one never crosses the forbidden gap. This uses independence of the sum and cannot be applied to a union of logical routes. The choice of a deepest occurrence avoids precisely that mistake. For a fixed route P in Y, flatten each serial slot into its child occurrences and the real unit joins. If its minimum is cheap and another choice outside, the single-maximum argument gives a particular child Z. Fix all other prices on P at their minima. Adding them and the joins to B gives a new flank cost \(B'\) with
\[
                    B'+L(Z)\subseteq B+L(Y)\subseteq A_f.
\]
The resulting minimum and maximum are on opposite sides of the gap. This contradicts the choice of Y. Zero joins do not identify distinct anchors or create a second visit. The exterior interval at f needs no further adjustment. Thus a route with minimum outside exists, and every slot on a cheap-minimum route has its **true** maximum below \(3\tau\).

## Near-modular closure

Starting from the minimum along P, allowing a slot's chosen interval as well as its minimum creates no gap in the running sum because \(l_i-d_i<W\). The prior width is at least W. With \(\delta=a+B+m(P)-D_P\), the endpoint inequalities give
\[
             0<2\delta<t+B-\sum_{i\in P}(u_i-2d_i).
\]
Bounding each summand below by minus one gives both residual estimates. All \(D_P\) are positive multiples of one common dyadic. Pairwise errors are bounded by \(3\tau\), without doubling this tolerance, because all residuals belong to the same positive interval.

I checked the geometry in [interior weights](interior_weights.md) against [modular bands](modular_bands.md). In the visible-site comparison the two prefixes approach from different ends of P and avoid the opposite port. Each is used separately. Summing the two signed discrepancies cancels both exterior tails, leaving twice the **whole** segment, so no error proportional to the segment length arises. In the invisible-port case the two final costs can be appended even to routes visiting the other port within the block. The appended segment approaches b without using that other port. In the theta case, subtracting the two same-target comparisons bounds \(2(P_i-Q_i)\) by \(2E\) modulo the test modulus. Twice the direct cross-target comparison then costs at most another \(2E\). Adding the visible segment yields \(6E\).

The local seam charges produce actual global routes because the two exterior shores are disjoint. Swapping a reference seam changes only the two adjacent internal passages, allowing trivial passages at a shared site. The total changed internal occurrences are at most \(2L\). Thus the doubled edge error is at most \(2C+(12L+2)E\), and \(C=E=3\tau\) gives the claimed \((36L+12)\tau\). If the closest multiple is not zero, \(2d_i\ge W+2-50L\tau>2W/3\). The all-light reference connects s,t, every all-light minimum plus B is below W and hence cheap, and the outside route requires a link. The light upper total is at most \(56L^2\tau\) while \(W/3>100(56L^2\tau)\).

## Hybrid payments

The common band argument uses independent prices on the chosen shortest and maximum lifts **separately**. On each simple projected circuit their link intervals overlap since the light total moves by at most h. The lower comparison on all physical circuits, including repeated visits, follows from [whole circuit width](whole_circuit_width.md) on the subdivisions. At least three exits need only the edgewise ordering \(b\ge d\). In a two-exit block no nonexit can carry a link or a further light branch. If neither marker were internal, deleting the exits would disconnect J unless all remaining sites were internal. In that exceptional topology the marker and every link would have to join the same two exits, violating simplicity. Thus a marker lies inside, and the light connection of s,t puts both in the same component. Their projections to the block are distinct because the interior marker is a nonexit. All block edges are therefore on all-light terminal routes and have true maxima. Restoring the block's slots is a real subgraph comparison below N with only the stated possible marker deficits.

One link cannot have two exceptional bridge partners, by symmetric difference in the logical graph with the marker restored. A nonbare bridge pays the full doubled capacity. The two-unit block loss precludes every exceptional bridge. For one link, finiteness of the simple-circuit list and the strict lower bound allow a small increase in its coefficient. The parity-cover turn costs do not depend on that coefficient. The resulting dual upper and strict lower bounds on twice its sum are incompatible.

The final application outside Y uses full light restorations with true upper bound \(P_0\). It works even when the original marker ends lack an all-light connection. This is licensed by [directed bands](directed_bands.md) (4), which precedes its relative-gap hypothesis. Projection bounds the light total by \(MP_0\), and \(\tau>1000LP_0\) suffices for all links.

## Controls and scope

Run `python -B check_band_descent.py` with assertions enabled and compare `check_band_descent.txt`. The script checks 62,500 theta and 8,788 cycle weight assignments. On all 21 unlabeled 3-connected graphs of orders four through six it checks 2,052 weighted marker cases and 5,519 eligible link choices, including 1,103 two-exit blocks. The matching cut of a prism gives a negative control for the interior lemma without its cut restriction. Removing both remaining s edges of an opened \(K_4\) shows why the all-light connection matters to the true-maximum transfer. The arithmetic controls include 383 independent sums with an escape, and a separate synthetic union of routes with different bands. These are finite tests of the proof steps. No physical realization of the synthetic prices is asserted.
