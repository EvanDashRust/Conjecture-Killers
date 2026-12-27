# Audit of the paired-gap assembly

Assumptions are the growing regime of [uniform gap ears](uniform_gap_ears.md). Take \(W\subseteq X\subseteq H\) and the gap and return in those graphs, with **no extra connected deletion** in W. This audit concerns the conditional written implication, not a uniform finite-order threshold. I used [paired gcd](paired_gcd.md), [paired section](paired_section.md), [rail windows](rail_windows.md) and [pair interval sweep](pair_interval_sweep.md), including their named inputs.

## Through windows including equality

Use the longer matched rail for A so its physical length d dominates the J length. Use their common through direction, even if A was the second interval of the original terminal path and its direction is reversed. The pair of straight rails is minimal for the **sum** of two disjoint through paths, in either matching. It does not follow that an individual path is shortest after the other rail is made available.

For each closed window \(D_i=[\ell_i,r_i]\) fix
\[
 z_i=\operatorname{coord}_A(\text{left end of } I_i)
                  +\operatorname{coord}_J(\ell_i),\qquad
 w_i=|I_i|+|D_i|.
\]
Both coordinates are in the through direction and both lengths use chosen physical minimum prices. Thus \(z_i\) increases, with spacing at least \(h/2\) eventually and total span at most \(2d\). At positive J width take all compatible disjoint pairs on the two local intervals and the retained section, including both matchings. Retain the complete choices on J too. This makes the variation test on a J slot in [paired gcd](paired_gcd.md) immediate. At a singleton J site count just the A through routes off that site with a trivial second path.

Local options concatenate. To see this keep the straight segments of both rails between consecutive windows and contract repeated zero steps first. A J vertex belonging to more than one window occurs in a contiguous block of them. Only the first and last in this block can have positive J width. If both are positive, one consumes the point as right terminal and the other as left terminal. Each contributes precisely one incident edge. All intervening singleton choices avoid that point on A. If just one is positive, the other incidence comes from the straight strand or an end connection. There is no separate visit created by the singleton windows. Apart from these endpoints, the retained segments and cell supports are disjoint. Composing through matchings gives through paths in one of the two matchings and no detached cycle.


This also checks the aperture. Replace **all** cells at their individual maximum through totals. The composed pair restores to one original s,t traversal, hence has price at most B including its unchanged parts. Thus these maxima sum to at most B. In particular keeping the cells of maximum at most \(C B/k\) with C larger than two leaves a fixed positive fraction. The argument concerns compatible pair maxima, not a sum of arbitrarily expensive paths through one body. It gives no independent price cap on either horizontal turn between the two left or the two right terminals.

## Input to the modulus test

The relevant minimum n off J is the minimum price of a simple path across \(F_i\) on the given A endpoints. It equals \(|I_i|\) by geodesicity and is \((1+o(1))h\). All such prices are at most the cell through maximum since one may keep J straight. The number of lost sites and exterior labels is \(O(B^{1-900\tau}+B^{1-\mu})\) even if charging the full aggregate to just one cell. This is \(o(h/\log^s(2B))\) for each fixed s by the choices of a and the rectangle exponent. Transferring a mark in a component off the terminal core to its joint costs one mark, irrespective of the number of incidences at the joint. Every remaining hanging piece disjoint from the terminal core has all logical incidences counting the one joint and its actual labels. By 3-connectivity at least two different labels are needed. They lie on the actual retained J interval. For a singleton J there are therefore no such unmarked hangings. Any opening between different labels outside J closes on the J subinterval and is bounded by B. In the second marking round in [paired gcd](paired_gcd.md), a label can instead be a marked site of the core, which is why the separate vine bound in that proof is needed.

The signed count in [paired section](paired_section.md) applies at positive J width. At a singleton one must use [off returned arms](off_returned_arms.md) with one unavailable original site, taking a fixed zero path on J. It gives the required four-term size up to the logarithmic loss and hence the higher balanced signed size by padding a fixed value. The relevant logarithms are \(O(\log(2B))\) by the original cleaning bound and cell price cap.


## Checking [paired gcd](paired_gcd.md)

1. When \(g>2\), the A core and J are bare because all through variations are included. An unmarked hanging component surviving its individual label fold has exactly two physical exits, one at each of two different labels. The J-only bypass need not enter its A joint x. Thus the exits and the v,r paths through the component are bare. Off-core pockets there would be behind x and one joint in the host, so the v,r core exhausts that component. A nonbridge block has at most two additional bivalents besides its two chain contacts, namely the potential x neighbors. The fixed-pair step excludes it. A remaining path has both ends requiring x incidences, so is a single edge and gives the stated triangle. Its two x slots can be nonbare but have bounded maxima by the physical cycle mean. The argument does not demand that a nonbare slot directly to a label can be traversed on an arbitrary pair.
2. For very large direct-slot maxima, two exceptional slots pointing to the same label close with a bare core path of length at most \(2B_c\), and their proportional excess pays for this path. Keeping at most one exceptional base per actual label as a new mark is therefore legitimate. Power prices for the other decorations follow from the merger or the immediate edge or two-edge test. Distinct folded labels are not needed for an individual power arm, which opens at its last incidence.
3. The exact-length bound H is independent of g and the cell. Raising a large slot's interval start to at least \(\lceil\delta_0 M/8\rceil\) leaves proportional excess, so the first-leaf result applies with lower endpoints controlling the maxima. The pair test bounds remaining isolated bivalents via a neighboring split or merge. The path of length two is a legitimate exception. The bounded-span hypothesis for spare powers in [adaptive slots](adaptive_slots.md) follows because the opening stays in the bare alternative until its sole final decoration.
4. For \(g>G_0=2\max(4,\lceil H\rceil)\) a deepest varying node in a clean piece has exact bounded children. A parallel node cannot differ on two lengths in this range. A rigid node has a link internal to a band, impossible by \(g\mid 2w\) there. This needs connected bands of at least two sites as proved in [clean strands](clean_strands.md). A constant spectrum is excluded by the same argument using arbitrarily large moduli.


5. At \(g>2\) with \(q=2^{v_2(g)}\le4\), a bounded power arm of at least two suffices. If none exists then the retained decorations may all be taken direct, and the earlier congruent-section bound uses the actual labels. At \(q\ge8\) the correct cutoff is \(q/4\). The arms supplied to [armed slots](armed_slots.md) are first needed within an unused alternative after both competing passing lengths have already been proved equal below \(q/2\). The alternative therefore has uniformly bounded bare order. The arm ends through one selected decoration, at bounded-by-constant-times-\(B_c\) price. As the other alternative extends to a global A route in the SPQR tree, that arm is genuinely off the corresponding route and can be opened to one true J site. A large such power would already give the correction. This scope check avoids assuming a bound on every path to a folded apex. At \(q=8\), the placement excess cap is five, the parallel length is below four, and a series with at most five parallel children and at most eight bare edges has length at most 23, safely below 32.
6. At the marking step a nonpath bad piece has a nonbridge block that needs at least three additional bivalents by the two-spare theorem under congruence modulo \(g>2\). The two rounds of common folds charge one disjoint opening per selected support or per as-yet unmarked opposite pole. In the second round a simple path between the enlarged labels uses at most two decorations and a bare part in the core. The latter is polynomially bounded by the circumference-to-path estimate with the terminal edge added for that argument only. The number of marks \(O((1+u+|Y|)\log^2(2B))\) is sufficient.
7. For \(q\ge8\) and bounded \(g\), all claims on ordinary links are used on at most \(2G_0+4\) supports of bounded bare order at a time. A long internal band path violates the placement bound since each link contributes excess at least two. In two consecutive ordinary bands the two nonempty internal paths contribute at least four, the seam links at worst minus two, to a physical cycle of length at least q. This contradicts the cycle placement bound. At large g an internal nonexceptional link is already impossible. The binary series refinement costs at most an additional logarithm since each original series has at most \(B_c\) strictly positive constituents. Thus the stated sparse-loss hypothesis rules out the no-correction alternative.


## Two end prices and the actual scan

For a selected cell take a path A' across the section and straight J. Take an arm of cost p off both joining \(x\in A'\) to \(y\in D_i\). Write the four approach lengths from their respective through-left and through-right ends as \(a_L,a_R,j_L,j_R\). The two end prices are
\[
     F_i=a_L+p+j_L,\qquad T_i=a_R+p+j_R .
\]
They are genuine paths between the two left or the two right terminals, respectively, even at an endpoint or with a trivial J. In particular
\[
             F_i+T_i-w_i
                    =2p+(|A'|+|D_i|-w_i).
\]
The last parenthesis is a through increment, so is zero modulo the selected modulus. At steps one and two use a short arm within the cell and straight A. At larger step use the power arm from [paired gcd](paired_gcd.md) on its **own** A' route. Both end prices are \(O(H)\) since the through pair A',J is in the menu and the arm is bounded by \(O(H)\). This does not presume that the two ends coexist in one use of that cell.

The cost of the straight portions between the right end of window i and the left end of j, including intervening straight windows, is \(z_j-z_i-w_i\). Therefore the total in equation (2) of [pair interval sweep](pair_interval_sweep.md) has the correct sign on every term. The domains of the two connecting paths are the two endpoint cells, disjoint off possible contact \(r_i=\ell_j\). At equality both paths meet that point only as a terminal and all intervening J steps are trivial. The A interval between i and j has positive length. At inequality both concatenated paths between the two corner pairs are disjoint, and the end connectors join them into one cycle for either matching. Repeated equal endpoints elsewhere have already been contracted in the assembly. All slot choices are independent on that simple cycle.


## The arithmetic scale and aperture

Retaining one g and residue profile of \(z_i,w_i,F_i,T_i\) costs only a fixed factor. The translation in the cycle scan is congruent to the single-cell correction. For \(g=2^v m\), m odd, admissible exponents above v form a residue class modulo \(t_0=\operatorname{ord}_m(2)\), with \(t_0=1\) when \(m=1\). This works even if the original witnessing exponents vary. Taking a power N of \(2^{t_0}\) between \(L^{s+6}\) and \(2^G L^{s+6}\) keeps every exponent admissible on downward division. Since \(D\ge d B^{-a/2}\), the smallest tested exponent tends to infinity. There is no reliance on choosing arbitrary powers of two near a target residue for unbounded g.

Each packet of \(v'=\lceil8r\log\log(4B)\rceil\) fresh normalized menus has gcd one and cardinality \(\gtrsim h/L^s\) by the repeated Plünnecke–Ruzsa inequality. Each original normalized menu itself has width \(\gtrsim h/L^s\) by the diameter of its balanced signed set. Thus retaining full packets leaves total width \(\gtrsim th/L^s\) and excess cardinality \(\gtrsim th/(v'L^s)\), not requiring the products of menus to be physically realizable. The actual sum uses one choice per cell. The uneven sumset lemma is applied at packet width at most \(v'H\) and loses \(O((v')^2 H^2 L^s/h)\) at each end before restoring the bounded g.

Retaining only scan starts with bounded forward advance per common-class rank costs \(O(d/(C_3h))\) positions by the disjoint skipped spans. At a tested parent of width \(2D\), subcells separated by \(N/2-3\) indices have position distance S with \(D-S\in[4D/N,8D/N]\). Otherwise the elementary pairing leaves at most \(N/2+3\) occupied subcells. There are \(\Omega_G(\log B/\log\log B)\) levels. The last cells have length at least \(2dB^{-a/2}/N\gg h\), justifying the spacing-based contradiction if no pair occurs.


For a selected pair with separation S the preliminary scan guarantees \(t\gtrsim S/h\gtrsim D/h\gtrsim B^{a/2}\) common-class members between them. The inverse-density factor is bounded by \(H/h=O(B^{a/100})\). Therefore
\[
 \frac{H^2 L^{s+3}/h}{D/N}=O_G\!\left(B^{2a/100-a/2}L^{2s+9}\right)=o(1),
 \qquad \frac{D/N}{th/L^s}=O(L^{-6}).
\]
In particular the offset error \(O(H)\) is \(o(D/N)\). The desired gain is a multiple of g between \(3D/N\) and \(9D/N\), inside the full packet interval with ample margin for integer rounding.

## Final draft interface

I checked the December 27 working draft [paired gap rate](paired_gap_rate.md) against [paired signed index](paired_signed_index.md), the updated [pair interval sweep](pair_interval_sweep.md) and the companion [paired gcd](paired_gcd.md) draft. Its hypotheses and prices match the checks above. The choice \(C=2\) for the good-cell price aperture retains at least half the cells. The sweep explicitly requires increasing z and nonnegative w. Singleton cells use the original one-unavailable-site proof rather than an unsupported claim about nontrivial disjoint paths to a repeated endpoint.

Failure of all fixed power savings permits selecting contrary examples with \(g_{\rm gap}\ge B^{1-o(1)}\), all parameters including the damage constant held fixed. The resulting proof gives existence of a power saving in the stated class only. No additional connected deletion, numerical value of the compactness threshold, or reduction of an arbitrary finite one-defect minimum is supplied.
