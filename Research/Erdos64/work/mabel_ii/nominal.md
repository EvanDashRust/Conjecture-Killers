# Removing the exact half condition at nominal intervals

1 January 2027 UTC. This strengthens [the unrestricted separate-price ceiling](all_prices.md) and brings it to the positive-proportional-excess case of [relative interval slots §7](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices). The power near which the counts are tested can be different for every slot. We also give a reduction for arbitrary genuine menus of large consecutive width.

## 1. A smaller test

Keep the assumptions on the true opening, fixed alternatives and allowed exceptional sites in [all prices §1](all_prices.md#1-statement). Fix \(0<\rho<1/8\) and \(0<\lambda\le 1\). In place of (1) there, for each unpaid edge f of true maximum \(p_f\ge H_0\) require **one** power \(D_f\ge\lambda p_f\), with
\[
   I_f=[D_f-\lfloor\rho D_f\rfloor,D_f+\lfloor\rho D_f\rfloor]
                            \subseteq[1,p_f],\qquad
   |A_f\cap I|\ge |I|/2-\epsilon p_f
                          \quad\text{on every interval } I\subseteq I_f .     \tag{1}
\]
For sufficiently large fixed \(H_0\) and sufficiently small fixed \(\epsilon>0\), **M is bounded**. No parity input at either end of \(I_f\) is required. There is no terminal qualification, order restriction, number-of-bands restriction or degree restriction.

In particular fix \(\gamma>0\). Suppose a true nominal interval \([l_f,u_f]\subseteq[1,p_f]\) has \(u_f-2l_f\ge\gamma p_f\). The smallest power D at least \(l_f+\gamma p_f/4\) is less than \(2l_f+\gamma p_f/2\). Thus one may use \(\lambda=\gamma/4,\ \rho=\min(\gamma/8,1/16)\) in (1). It suffices to demand half minus a small fixed multiple of \(p_f\) on the moving **odd** windows above a sufficiently small fixed fraction of \(p_f\) there. Use trivial loss on shorter intervals and drop at most one site on even ones. In the full threshold formulation of [relative interval slots](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices), first use the constants with the smaller of the fixed and nominal margins. Then decrease the tolerance below \(1/(2H_0)\) so that below the threshold every nominal singleton is present. The fixed bound includes these exact intervals.

This applies to [the true maximum alternative (6)](../astra63/relative_interval_slots.md#6-any-fixed-positive-margin-measured-against-the-true-maximum). It includes [the donor-scale alternative (4)](../astra63/relative_interval_slots.md#5-no-alternate-path-assumption-with-polynomial-price-bounds) when the true maximum is at most a fixed multiple of the tested lower end. The assertions below are about an opening with a macroscopic actual cycle. They do not assert an order bound in every abstract partial graph. A nominal lower end negligible compared with the true maximum, and a nominal upper end likewise negligible, need separate treatment unless another test applies.

## 2. Charging the minima without any count near zero

Work on a denial sequence as before. By [signed whole-slot pricing](../astra63/signed_global_tradeoff.md#4-closing-the-terms) there is a fixed \(a>0\) such that
\[
                         E_f\ge a d_f-o(p_f)                    \tag{2}
\]
uniformly on F. Fix the bounded ordinary donor, of ratio R as in [unit toll](unit_toll.md), or a common finite upper bound for that ratio. Reclassify as fixed all F edges with \(E_f\ge (a/(4R))p_f\), decreasing the fixed positive coefficient as needed. This makes no new test on any previously fixed edge. For all remaining F edges one has \(R d_f\le p_f/2\) eventually. Thus the following two estimates used in the proof of all prices persist.

1. On any simple cycle D in the original opening, for every subset of F on D with true maxima at most P, the sum V of the selected maxima is \(O(|E(D)|+P)\). Indeed the genuine unit and linear excess cardinality apply on the **full** prices by [ordinary slot counting](../astra63/rigid_width_exit.md#2-a-bounded-number-of-real-splits). Uneven interpolation has endpoint losses \(O(P)\). At \(V\gg P\) with divergent ratio the resulting interval has upper end minus R times lower end at least \(V/2-O_R(P)\). Keep the entire exterior and apply [the donor inequality](../astra63/donor_trim.md#a-version-independent-of-slot-boundaries). Averaging gives [(2) of all prices](all_prices.md#2-inputs-with-their-uniformity). No lower half estimate has been applied outside the test interval.
2. On a region U with cap P, put w equal to logical length on available edges and the actual minimum on other edges. For every real simple cycle D,
   \[
              \sum_D d_e\le C_1 w(D)+o(P).                      \tag{3}
   \]
   Indeed sum (2) on \(D\cap F\cap U\) using the first estimate to pay the summed errors by \(o(|E(D)|+P)\). Use positive margins on the fixed expensive edges, the cheap minima at cost J per step, and outside minima. The sum of the true interval excesses is negative. The coefficient in (3) is independent of the incoming cycle rank and implicit constants of the support estimates. In the final minimum audit of [all prices §5](all_prices.md#5-restoring-the-same-constants), use (2) on every new F edge of every added batch. At each such batch the summed \(p_f\) is \(O_\kappa(m_i)\), so the total signed error is \(o(m_i)\). Use the original coefficient decreased below a in choosing \(K_3\). This restores the same minimum bound as before, without requiring the minima of the individual designations to be negligible.

There is also a fixed integer k and \(\beta>0\) such that in any **single** dyadic band \([s,2s]\)
\[
       j\ge k\text{ designated positions of the band on D}
                 \quad\Longrightarrow\quad |E(D)|\ge\beta js .    \tag{4}
\]
Use the first estimate with \(P=2s\), moving its additive term to the other side for sufficiently large j, or [the explicit many-position charge](inverse.md#2-the-payment-with-a-fixed-larger-number-of-terms). We do not need to pack k prescriptions in a general 3-connected graph. In the proportional nominal case there is also a direct four-position test on short circuits using (3), [common-window §2](common_window.md#2-a-short-circuit-cannot-use-four-designations) and the full signed estimates on the smaller positions. The proof below works even when only the smaller interval in (1) is known.

## 3. Short private paths across arbitrary relative prices

For the logical use of [rail systems §5](rail_system.md#5-logical-application), the arm reduction still applies unchanged up to selection of a single whole slot with price comparable to the sum of the maxima on the arm. It used (2), linear cardinality, a genuine unit and the fixed alternatives. It did not use moving windows. The selected arm menu has its other prices fixed at summed cost \(o(p_f)\), true translated maximum \(b\asymp p_f\), minimum \(o(b)\), unit difference, linear excess cardinality and (1) with a reduced fractional radius. The true small minimum in this sentence follows from [the whole-arm calculation](arms.md#2-two-reductions-on-the-price-of-one-path), not from the shifted counts.

Here is the dependency check for using these translated menus instead of full ranges in [rail systems](rail_system.md).

* At one label use [the annular fan theorem](annulus.md) in each relative-size test. On a monotone row with repeated labels and a common last segment use [its ordered extension](annulus.md#5-ordered-shared-stems). In the grouping by relative span one can use the tested powers as scales, since they are comparable to the arm maxima.
* The [several-label argument](several_hubs.md#1-statement) uses its one-label assumption, the true unit, linear cardinality and small minima. For its isolation condition use bounded projected circumference by uneven interpolation, as in [rail systems §4](rail_system.md#4-all-labels-together). The [private interval](reserve.md) has the same inputs. One does not need a three-price conclusion in this isolation test.
* In [two rails §§2–4](two_rails.md#2-a-return-that-leaves-the-other-tips-free) the closure and inversion charges use uneven interpolation of unit menus with linear cardinality and small minima. The monotone count is the first bullet. The [local chord count](shortcuts.md#2-a-local-count-and-a-consecutive-interval) then follows from the two-rail result. For the comparable-distance geometric sum in [chords §3](chords.md#3-summing-all-distances-without-losing-a-logarithm) use this new local count, not the earlier four-order argument. Its contraction uses only the same interpolation and small minima. The remaining shortcut and [shared-stem proofs](shared_stems.md#4-chords-on-one-rail) need no other moving counts.

This verifies the sparsity estimate with the same \(2z+o(m)\) right side. The initial case above every multiple of M uses only genuine whole-slot translation and is unchanged.

## 4. A local two-rail test with a bounded number of traversals

Only the normalization step of [all prices §2](all_prices.md#2-inputs-with-their-uniformity) remains. Its local order argument previously excluded four traversals. We prove the replacement here.

Use two disjoint bins X,Y of w-length at most \(r=\lfloor\eta s\rfloor\) in a real support L. The available U has cap \(2s\). Consider private paths from different X sites to Y, through a designation of the top band and of at most r steps, with arbitrary coincident tips. Alternatively allow a common last segment from each repeated label to a distinct Y anchor as in [shared stems](shared_stems.md), using a fixed mate of at most r steps. The arms and mates are in U, interiors private off L and away from labels, and there are no L edges. Take \(\eta\) sufficiently small, depending only on fixed price data. There are \(o(s)\) starts. The same bound holds at a single off-L label without a receiving rail.

Any simple circuit in this layout using t of the designated arms has logical length at most \(2r+2tr\), since the rail portions are disjoint in each rail and at most one mate is used per arm. It therefore has \(t<k\) by (4). In particular on a single label we may close any pair using its X gap. On two bins any two close using both gaps, omitting the stems at equality. By (3) all minimum costs on each such pair total at most \(6C_1r+o(s)\). On each arm choose one top-band slot f and realize every other edge at minimum. Its additional costs, including a used mate, are at most \(6C_1r+o(s)\) whenever there is a different label in the list. Similarly the sum of the ranges of the physical X and Y coordinates used is at most \(12C_1r+o(s)\), by testing both extreme pairs. If there is only one label use just the X costs.

Group by the true tested dyadic D of f in \([\lambda s,2s]\), a bounded number of groups. Each label costs \(o(s)\) uniformly by the local calculation in [annulus §2](annulus.md#2-a-local-count-and-an-averaging-rule), since the fixed extra cost and the X range can be made smaller than \(\rho D/20\) by choosing \(\eta\). On a monotone list of anchors, use the X plus oriented Y coordinate. The guard labels at either end of the list cost \(o(s)\), and every intervening entry has the required pair disjointness against both guards with its translated price, since these labels differ. The same local count gives \(o(s)\) in total. Shifts of a small fixed fraction of D are allowed in this **local** test.

For the remaining order issue consider any two guards along X. Strictly between them and strictly on one exterior side of their two Y anchors there are only \(o(s)\) other starts uniformly. Otherwise there are arbitrarily many **different** labels by the single-label bound. Choose one per label. A monotone subsequence of any fixed even length at least k exists by the elementary monotone subsequence bound. Traverse its arms and their stems in that order, moving alternately on Y and X, starting and ending on X. The gaps on either rail are disjoint. Close by the X portions to the guards and through the guards and their Y turn. If the guards have one label, turn immediately there. The new Y portions are strictly outside the guard anchors. This is a genuine simple circuit with at least k arms, impossible.

Apply [the inversion-block selection](two_rails.md#3-paying-every-inversion-block-on-a-single-simple-cycle) to a contrary list of linear size, orienting Y by its two extreme guards. Drop the \(o(s)\) exterior contacts just counted. The monotone remainder has size \(o(s)\). In each chosen inversion block keep its pivot and one partner. The two tracks with the two outer guards give one simple cycle, turning at the common label in place of both stems for a tie between successive blocks, as in [shared stems §3](shared_stems.md#3-two-rails-in-arbitrary-order). Hence there are fewer than k blocks. In any one block **all** partners are between the pivot and the neighboring pivot or extreme guard on X, strictly on one exterior side on Y, by the strict inversion and ordered block ranges. The preceding guard bound gives \(o(s)\) partners per block. At most eleven times the partner count was removed by the selection. This is a contradiction and proves the local result.

## 5. Normalization at one upper band

Repeat [price passes §5](price_passes.md#5-enlarge-the-support-and-make-the-cut) on the top band \((P/2,P]\), with \(s=P/2\), (3)–(4) and the preceding local test. Adjoin all possible ears of at least r steps in the current domain. The rank increases by at most \(4m'/(\eta P)\). Averaging (3) over real simple circuits keeps the total minimum bill \(O(m')\) with the incoming constants. Partition into \(O(m'/s)\) degree-two bins of w-length at most r with singleton junctions as before. Equation (2) of [all prices](all_prices.md#2-inputs-with-their-uniformity), already proved here, bounds the number of top-band designations on this support by \(O(m'/s)\).

A simple projection on these bins using one proper return through the band per occupied pair has bounded circumference by (4), hence \(O(m'/s)\) edges. Section 4 pays \(o(s)\) starts per pair. For off-support labels with multiple arrivals each path is short by pairing at its label, and a single bin and label cost \(o(s)\). There is one change to the projection count since a parallel pair of paired arms might have fewer than k designations.

Among labels receiving from two or more bins, assign distinct unordered bin pairs to distinct labels greedily until maximal, using a pair only if both bins send to that label. The simple graph on bins so obtained has bounded circumference by (4), since a projected circuit lifts with distinct labels, two through-arms per edge and a short turn per bin. Thus \(O(m'/s)\) labels have been assigned. Their **total** bin-label incidences are \(O(m'/s)\) by the same bounded-circumference argument on the simple bipartite projection. This pays their arrivals.

Every possible pair of each remaining multibin label is among the assigned pairs. At any such pair X,Y, take all arms from X to the remaining labels that receive also from Y. Fix one arrival from Y at each of those labels as its stem. Their anchors are distinct since starts are distinct. The local test of §4 pays \(o(s)\) arms on X without using a label twice on a circuit. Do the same in the other direction. Summing over the \(O(m'/s)\) pairs pays all remaining multibin arrivals. This argument also works after every fixed refinement of the bins.

For the one-bin cases retain spans of length \(o(s)\) by refinement. Disjoint replacements, including the pairing with fixed mates, work as in [common-window §5](common_window.md#5-all-private-returns-are-sparse), retaining just bins having at least k selected changes. Pay by (4) on actual individual circuits. With j changes the inequality is
\[
                              \beta s j/2\le m'+rj .
\]
Choose \(\eta<\beta/10\) in addition to the earlier requirements. Thus the two lists in [the domain cut](price_passes.md#2-keeping-only-a-part-with-no-specified-edge) are sparse. That cut proves the required normalization with a uniform \(K_1=4/\eta\).

This establishes all inputs of [all prices §§3–5](all_prices.md#3-a-largest-admissible-support), with no change to the nested linkage, growth or rank argument. It proves §1. The proof avoids multiplying a loss of order \(o(1)\) by the number of price bands.

## 6. Wide menus may be left untested

One can further exempt from (1) any F edges with actual consecutive width \(w_f\ge a_0 p_f\) at fixed \(a_0>0\). Keep their actual prices in F, including the large lower cutoff on them. The charge in §2 is unchanged. We verify the two new checks needed for these menus.

* In the short-arm reduction of §3, the selected position f has minimum \(o(p_f)\) and an additional fixed cost \(o(p_f)\). Its largest gap is \(o(p_f)\) by [the single-slot mesh estimate](arms.md#4-which-moving-estimates-are-really-needed). On a physical rail with one fixed label such arms of diverging price and upper bound \(O(L)\) number \(o(L)\). Indeed at a common dyadic scale s, two with coordinate separation at most \(a_0s/2\) are impossible. Take a long interval of the smaller maximum \(p_1\), and add the **whole larger** menu of maximum \(p_2\). Its labels are positioned here with the same actual hub. The translated intervals overlap, giving excess at least
  \[
                     2w_1-p_1+p_2-2d_2-o(s)\ge a_0s
  \]
  before paying the gap. Sum \(O(1+L/s)\) geometrically from the diverging lower cutoff through \(O(L)\). The same count applies on the ordered sum coordinate for ordinary rungs. With a shared stem, at equal labels omit the stems, at different labels pay \(o(s)\) for them. Thus all one-label and monotone tests in §§3–4 of [shared stems](shared_stems.md) apply on this price type alone, and on a mixed list by separating the two types. All remaining interpolation, cardinality and unit inputs there still hold. Equivalently one can split the original selected-arm list before applying the rail theorem, using a least-price mate among the arms of the tested type.
* For the local normalization at price s in §4, (3) bounds the slot minima and the extra and turn costs on each pair together by \(6C_1r+o(s)\). With two selected wide slots of the band, the same interval calculation gives a dyadic directly if \(\eta\) is sufficiently small, since \(w_1\ge a_0s\). Thus there is at most one wide member in any such bin-pair or single-label test. Use the order proof on the other members. If an arm contains several designated positions, just one is selected for these pair tests.

This completes the extension. The fixed constants may depend on \(a_0\). Beware that using two applications of a bound with an exceptional z per list changes its coefficient. For (3) of all prices, splitting into two types at worst changes \(2z\) to \(3z\), one positive-excess charge plus the two sets of mates. The chosen label budget has room for this.
