# First crossing of a circumference threshold

29 December 2026 UTC. This note gives a computable stopping test **using the [large-rim exclusion](absolute_circumference.md) for the class specified below**, together with the earlier written [fixed-data regional procedure](regional_rounds.md). It avoids inserting a conjectural maximum circumference into a computation that requires a prior gap bound. No numerical search through the resulting cutoff has been performed.

## Comparison class

Use the [one-defect minimum](terminal_comparison.md) \(N\), with \(N=\infty\) if there is none. Take a finite simple dyadic-free 2-connected ordinary body \(Y\) of order below \(N\), with exactly two bivalent ports and all other degrees at least three. Require that **every** ordinary body of order strictly less than \(|Y|\) passes the raw test
\[
                   L(P)\supseteq[l,2l+3]
                    \quad\text{for some integer }l\ge1.            \tag{W}
\]
Here \(L(P)\) is the set of true lengths of simple terminal paths. Use a genuine [physical derivation](general_pole_geometry.md#physical-bodies-and-decomposition) with all joins and identifications. Write \(M(Y)\) for its maximum opened logical circumference, taking the maximum over all occurrences. The test at \(Y\) itself is unrestricted. No edge-count tie-break is required.

The class is hereditary to occurrences. In particular, if an admissible (W) failure exists, every derivation of a least-order such failure belongs to this class at every occurrence. The assertion required from the large-rim exclusion is the following.

> **Large-rim input.** No sequence in this class, including passing roots, has \(M(Y)\to\infty\).

The distinction between this and an exclusion just for actual least failures matters. For the input one may assume the maximum is attained at the root opening, by taking the appropriate occurrence. The stopping test uses this input only in the proof that some round is empty.

## Price audit for a passing root

Put \(m\ge M(Y)\), \(m\ge3\). Each strict descendant passes (W). In a nonbare outgoing slot consisting of \(q\ge1\) ordinary children and at most \(q+1\) unit joins, the sum of their actual intervals gives excess at least \(2q-1\). Excess means upper endpoint minus twice the lower. Thus every nonbare slot offers a true weak interval \([a,2a+1]\). This excludes a parallel node even at \(Y\), by adding its two alternatives and using that at most one is bare. All remaining openings are rigid.

In this class one has the following caps
\[
 \begin{split}
    \text{maximum of any actual slot menu}&\le P(m)=2^{139}m^{76},\\
    \text{maximum raw terminal price of }Y&\le Q(m)=m^2P(m),\\
    \text{length of every simple physical path in }Y&\le4Q(m)^2.
 \end{split}                                                      \tag{1}
\]
The first assertion is the [circuit-rooted version](fixed_labels_no_ratio.md#one-logical-cycle-and-its-return-core) of [absolute pricing](absolute_prices.md). The inputs and the change of initial exposure can be checked as follows.

* The [weak-width proof](width_without_gaps.md) starts at an actual widest slot, using circuits through it and another edge. The [numerical slot estimate](directed_bands.md#a-numerical-slot-estimate) uses the raw excess on the **children** of the given slot. They all pass. The subsequent descent in a fixed band concerns menus inside that slot. Neither an interval bound on the raw output of the initial root nor edge minimality enters this test.
* The absolute-gap induction uses minima of logical routes and independent sums. The [finite clock](exceptional_price_bound.md#an-explicit-height-bound) uses a bypass, a closing price and the real adjustment on each intervening layer. Its contradiction uses the actual circuit formed by the closing and a later bypass. These conclusions hold on the whole derivation without the root test.

* In the [last frontier argument](absolute_prices.md#stop-at-the-first-large-level), exposing an arbitrary **root terminal route** would indeed require a test on the resulting raw output. Instead fix a real logical cycle through the slot being priced. Such a cycle exists by 2-connectivity of the opened graph. Expose a maximizing passage on every slot of this one cycle. The initial expansion at child minima costs at most \(T=m^2W\), with \(W\) the width cap of that proof. All unexpanded frontier terms are proper bodies. An interval in the resulting sum is an actual physical cycle interval, of excess at most \(-3\), so the frontier calculation using the upper bound 2 on excess is valid. The resulting bound on the whole maximizing circuit bounds the specified slot. No marker was added.
* Every simple logical terminal path has at most \(m^2\) edges by the ordinary [path bound](exceptional_price_bound.md#a-low-realization-on-every-slot). This proves the second assertion of (1). The third is the [physical path calculation](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) using 2-connectivity and the true terminal maximum. In particular
\[
                         |Y|\le U(m)=2\cdot3^{4Q(m)^2+1}.          \tag{2}
\]

### Scope in the rim argument

The [circuit version of price trimming](route_trim.md#price-sums-charged-to-an-actual-interval-test) uses an actual interval in a circuit, hence keeps \(B=0\) in that proof. The [circuit tile comparison](circuit_tile_cut.md#individual-pieces) also closes via a real complementary arc, so each tile still uses at most \(mP(m)\). The **open root path** version in [path_price_cut.md](path_price_cut.md) and the \(B=2\) estimate on a raw root terminal route in price trimming do require the root hypothesis and are not transferred.

For the [three-scale cut](three_scale_cut.md), [all long ears](all_long_ears.md) and the ordered-window exclusions, use the circuit version. In particular the [long external links](window_matching.md#long-external-links) are tested on the actual simultaneous circuit, and the [short links](window_matching.md#short-external-links) use passive stretches of the original circuit. The two-axis cutting bound for arbitrary open paths is not needed there. The [bounded-degree starting comparison](weighted_marks.md#application-to-high-logical-degree) invokes the [original core](core_rims.md) and [label-rim argument](label_rims.md#statement), which explicitly allow the present full smaller-order comparison. Single circuits from any proposed disjoint layout again have the circuit cap. The high-site [vacating argument](vacated_degree.md) uses the marker for connectivity and true private edge choices.

For [complete chamber folds](common_label_chambers.md#private-chambers-and-complete-physical-folds), [bare return patches](bare_return_patch.md), [long-window comparisons](long_ear_windows.md) and [station counts](station_apertures.md), allow \(Q(m)\) in place of the raw root cap \(P(m)\) when calculating a bound on arbitrary physical paths. For \(m=M(Y)\) the choice \(1000\lceil\log_2(2m)\rceil\) still bounds the required logarithms with room, since \(4Q(m)^2=2^{280}m^{156}\). The true menu and projection tests involve at most \(O(\log m)\) different powers. Full folds that invoke (W) must omit enough sites to be strictly smaller than \(|Y|\), exactly as in those proofs. The [simultaneous-apex test](simultaneous_apices.md) asks for (W) only at smaller orders. A comparison whose only justification is a terminal-path bound at a failed root would require a separate argument.

## A finite test at each threshold

For an integer \(s\ge3\), a first crossing is a body in the comparison class whose own opening has circumference at least \(s\), but **every proper descendant opening has circumference less than \(s\)**. This is a test on a chosen actual derivation. If any body in the class has \(M(Y)\ge s\), a deepest occurrence with opening circumference at least \(s\) supplies a first crossing in the same class.

Put \(P_s=Q(s)\) and \(V_s=U(s)\). By (1) and (2) **on each child's subtree**, every immediate child at a first crossing has true raw maximum at most \(P_s\) and order at most \(V_s\). There is no numerical input from the circumference at the crossing itself.

Use the [last transition](first_departure.md#one-last-unrestricted-degree-transition) with these bounds. A slot with \(q\ge1\) children has maximum \(p\le qP_s+q+1\le q(P_s+2)\) and has an actual interval of excess at least \(2q-1\ge q\). Therefore at this one opening the fixed proportional data
\[
                      J_*=1,\qquad\delta_*=\frac1{P_s+2},
                      \qquad\Lambda=P_s+3
\]
are valid independently of the unknown root circumference. Invoke the [fixed-data regional round](regional_rounds.md#exact-predicate-needed-for-termination) at these data. Denote its first certified empty round index by \(z_s\) and put
\[
    B_s=\max(4,60 z_s^5),\qquad
    a_s=\lfloor(B_s-3)/2\rfloor,\quad
    D_s=\max\big\{V_s,\ B_s+2B_s a_s V_s\big\}.
\]
Use the full no-one-defect comparisons and the cited termination input. The parameters are fixed for the entire computation of \(z_s\). In particular the search is not updated as a function of a candidate order in the middle of that computation.

The opening has at most \(B_s\) sites and at most \(2B_s\) logical edges by the real 2-degeneracy comparison. A logical cycle of length \(j\) has an independent sum interval of excess at least \(2\sum q_e-j\), with \(q_e=0\) for a bare edge. Since the minimum is at least three, the excess is at most \(-3\). Every slot lies on such a cycle, so \(q_e\le a_s\). Adding the orders of all child occurrences to the logical site count gives the physical order upper bound \(D_s\). Identifications only reduce it.

At that value of \(s\) enumerate finite simple graphs through \(D_s\). Test the following for a possible first crossing.

1. Its actual order is below \(N\), tested by absence of any dyadic-free graph of minimum degree at least two with at most one bivalent through that order. It has the specified actual ordinary-body structure.
2. Every strictly smaller ordinary body passes (W), tested on the true raw spectra. It is enough to enumerate at the indicated smaller orders since the first test has already been met.
3. It has an actual derivation with the indicated first crossing of \(s\). One can use the [physical construction](rigid_connector_budget.md#three-possible-operations) and inspect all choices at ties. This needs only finite tests on the physical graph, decreasing order on descent. No numerical relabeling of slots is permitted.

All three tests have finite ranges. An empty round for **these tests** proves \(M(Y)<s\) throughout the comparison class. This is distinct from the earlier internal empty round at \(z_s\). Starting at \(s=3\), increase \(s\) until one such empty round occurs. Under the large-rim input this procedure terminates. Otherwise one tested body per round gives precisely the excluded sequence, with possibly passing roots. The returned bound is \(s-1\) and the physical cap \(U(s)\) suffices. The procedure does not use a rate of convergence for any limiting rooted law.

## The resulting finite question

At a stopping threshold \(s\), check all finite simple graphs through \(D_s\) for a one-defect witness. A positive row gives an unrestricted counterexample via [the wedge](terminal_comparison.md#exact-reduction) if necessary. In the absence of such a row, check the ordinary bodies through \(U(s)\) for (W). If any admissible failure exists, a least-order one belongs to the comparison class and occurs in this finite test. An actual failure whose raw menu contains no \(2^j-2\) for any \(j\ge2\) gives a one-defect graph by adjoining a fresh vertex adjacent to its two ports. A (W) failure alone need not be such a witness.

If both the one-defect and failure lists are empty, the [serial reassembly](serial_reassembly.md) excludes a least one-defect graph with a bivalent. Indeed the closing edges and all \(k\ge1\) passing blocks give a cycle interval of excess at least \(3k-(k-1)-2=2k-1\). The no-bivalent branch is 3-connected cubic, and [the same regional round](realized_grammar.md#parameters) bounds its order by \(B_s\), already checked. These are sufficient finite tests for a proof. If a raw failure occurs but no actual counterexample is established, one must still rule out its relevant uses or obtain a different theorem. The argument does not assert a yes-or-no decision for that outcome.

This reduction eliminates the **proper departure** ambiguity of the older linkage-and-gap test provided the stated large-rim exclusion is available. It does not establish that exclusion or bypass the final numerical tests. All bounds are for actual bodies with the indicated minimum comparisons.
