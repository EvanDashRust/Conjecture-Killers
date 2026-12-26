# Three physical tips with an arbitrary fixed difference on the main passage

Here is a replacement for the gcd restriction in the [three-tip estimate](r1.md#a-summable-bound-for-the-comparable-scale-three-contact-obstruction) when both side arms have runs. In particular one can now use a large folded child for the side prices. The argument handles a transition in which the cost of one run can exceed the total gain on a ladder.

## Statement

Use a finite simple dyadic-free graph and an optimal packing of at most h paths with m sites, denoted A. Let P be large and dyadic, \(L=\log_2(2P)\). Partition each path into \(P/128\)-site bins, allowing short last bins. A record has different tips x,y,z on A. All x,y are private, all z are separate from them but may repeat. Its simple physical paths meet A only at their ends. Different records have disjoint supports off A. Options within a record need not be disjoint.

The main x,y passage has a price in \([P,2P)\) and two prices differing by a fixed positive integer f, at most \(2P\) each. Both side arms, from x and from y to z, have f consecutive prices. On at least one side there is also an available price at least \(P/2\). This last test does not require it to belong to the run.

Fix positive integers J,K. Write \(b=10(J+10)\). Use one of two price assumptions.

1. The side runs cost at most \(C P^2/L^{3b+10}\) for a fixed C.
2. For some common D dyadic with
\[
                P^2/L^{3b+10}\le D\le P^2 L^K ,
\]
the side prices include translates by nonnegative amounts \(O(P)\) of spectra with maxima in \([D,2D)\), containing the indicated runs before translation. Each spectrum has maximum gap from zero and between successive values \(o(D/L^j)\) for every fixed j, uniformly along the sequence.

If z is outside both main bins the number of records is less than \(m/L^J\) eventually. **Even without this location assumption**, for pairs of main bins carrying at most four records the count is \(O(m P^{-1/1000})\). These statements do not need a comparison with the order of a least counterexample. The geometric and arithmetic arguments are written. Supplying the gap hypothesis in an application can still need that comparison.

## Initial ladders

The [side projection](side_projection.md) applies in either case, since \(P^2L^K=o(P^{9/4})\). Every main span in the formal order of the packing is at least P. A main path's interior gives \(h\le m/(P-1)\) if there are any records, hence \(O(m/P)\) bins. One record per pair proves the light assertion.

Consider a violation of the outer assertion. Use [the small-bin proof](r1.md#small-bins-and-ladders) on the main long passages alone. Here and below formal joins only serve the order comparisons. Main pairs with more than four records form a noncrossing graph of bins by reversal and the four-ear comparison, so there are \(O(m/P)\) of them. Discard pairs with fewer than \(P/L^{J+2}\) rungs. The remaining graph has degree \(O(L^{J+2})\). A greedy matching in decreasing weight keeps at least a constant times \(m/L^{2J+2}\) rungs. Color the bins so all rail bins avoid all retained target bins, losing just a fixed factor in total. Drop any ladders now too short and keep \(k=\lfloor P/L^b\rfloor\) rungs on each of at least \(m/(PL^b)\) disjoint bin pairs, for large P. We can start with twice k and remove the extremes when needed.

Name the rails X,Y in formal order, with \(x_i\) increasing and \(y_i\) decreasing. The total number of distinct z sites on these retained rungs is \(O(m/P)\) by the [six-terminal forest](r1.md#a-six-terminal-switch-for-repeated-physical-contacts-on-a) with its [short-arm extension](r1.md#a-short-arm-extension-of-the-summable-bound). That proof uses a common choice of the long side after thinning the distinct representatives by a bit. A spare main rung pays P, or the two long side arms pay at least P together. The order argument needs no menu. A weave on each ladder also gives \(h=O(m/(kP))\), since otherwise at most h such disjoint paths of order \(\Omega(kP)\) already beat the packing. In using this argument the supply of ladders times \(kP\) exceeds m.

Set
\[
        W\asymp P^2/L^{3b+15},\qquad Q=\lceil L^{b+K+10}\rceil ,
\]
rounding W to a multiple of \(P/128\). There are \(O(m/W)\) large W-site bins along the physical paths. By [weaving to a middle target](r1.md#middle-targets-are-far-away-in-the-formal-order) a middle-third rung has z at formal distance \(\Omega(kP)\) from each rail. In particular its large target bin differs from both large rail bins.

## Two price calculations

We make explicit where the side run is used. With f fixed, consider a sequence of step-f grids with the same width w, which is a multiple of f, and initial terms changing by at most w in absolute value each time. Their union has successive gaps at most f. Indeed their real hulls overlap consecutively, and within any such hull the grid includes both ends. The starts need not be congruent, or monotone. This remains valid when combining sets of maximum gap f whose real hulls overlap. Adding a run of f consecutive integers fills every integer from the sum of minima through the sum of maxima.

**Many turns.** Suppose there are q available ladder turns with \(q\ge Q\), each with at least \(k/10\) consecutive rungs on the traversed rail and the opposite rail free. Use disjoint ladders, and a simple physical cycle before adjustment consisting of \(O(q)\) large-bin turns, \(O(q)\) side arms including at least one, with all proposed operations disjoint. As in [the original adjustment](r1.md#an-adjustment-calculation-for-many-ladder-turns) one may insert \(\Omega(qk)\) pairs of consecutive rungs independently. Each long pair gains between P and \(5P\). Reserve \(10P\) of these pairs at their two-price choices, giving a grid of width at least \(10P\) on step f, with initial added cost \(O(P^2)\). Insert all remaining long pairs successively. They give overlapping translates and total additional gain \(\Omega(qkP)\).

Use one side run to fill the grid. In case 1, use the other arms at their run minima. In case 2, on **every other arm** use the minimum of the supplied spectrum with its translation, costing \(o(W)\). In case 2 the unlocated run on just one arm costs \(O(P^2 L^K)\). Thus the starting price in both cases is
\[
               O(qP^2/L^{3b+10} + P^2 L^K)=o(qkP).
\]
The ending price is \(\Omega(qkP)\). We obtain an actual dyadic. Allowing a fixed positive fraction as many operations only changes the constants.

**Two end arms.** There are also tests using just two side arms and a connector T with steps at most f. It suffices that
\[
       \min T=o(P^2/L^{3b+10}),\qquad
       \max T\gtrsim P^2/L^{2b+6}.                                \tag{1}
\]
In case 1 again use one run and the other arm's run minimum. The interval grows by a factor tending to infinity. In case 2 add both fixed translations to T. The scale floor gives \(\min T=o(D)\). Both arm minima and both gaps are \(o(P^2/L^j)\) for every fixed j. Thus
\[
        2\min T+\min A_1+\min A_2\le\max T
\]
for the two untranslated spectra \(A_1,A_2\), both with maxima at least D. Use [the unlocated-run test](off_packing_fold.md#an-unlocated-run-with-a-variable-connector) with either run. For clarity let their starts be p,r. If \(\min T+\min A_2\le2D-p\), use p. If \(\min T+\min A_1\le2D-r\), use r. Otherwise adding the two strict reverse inequalities gives \(\max T>(2D-p)+(2D-\max A_2)\), so p works. The remaining inequalities of that test follow from the gap bounds and the small minimum. This is the integer lemma `either_run` of [TwoSpectrumParity.lean](TwoSpectrumParity.lean). It gives D, \(2D\) or \(4D\). No location class for p or r is needed.

## Dispersion

Write \(s_i=y_i-x_i-p_i\) with \(p_i\) the lower price in the main f pair. These savings range over \(O(P)\) within a ladder. Except in \(o(m/(P L^b))\) ladders, two of them differ by between \(P^{11/12}\) and \(P^{79/80}\).

Here is the check with the smaller sections. Split each exceptional ladder into \(\lceil L^{b+4}\rceil\) consecutive rank sections, each with \(\gtrsim P/L^{2b+4}\) entries. In each such section use the first and last x as ends, and their arms to their own z sites. Divide the savings of the intermediate rungs into intervals of width \(P^{79/80}\). One contains \(\gtrsim P^{79/80}/L^{2b+4}>aP\), with \(a=P^{-1/36}\). In the absence of the claimed difference these savings lie within \(a^3P=P^{11/12}\).

Use [the cluster argument](one_hub_fans.md#local-dispersion-of-the-savings) in this section. For detail the spans \(y_i-x_i\) decrease by at least two and have range \(O(P)\). A cluster in a span interval of width \(a^{3/2}P\) has \(\gtrsim a^{5/2}P\) of the indicated rungs. The entire cluster has \(O(a^{3/2}P)\) rungs and both rail widths there are at most \(a^{3/2}P\). Pair the first v indicated rungs with the last v, for \(v=\lfloor c a^{5/2}P\rfloor\) with c sufficiently small. The earlier \(p_i\)'s exceed their partners by at least v and at most \(2a^{3/2}P\), since the saving discrepancy is \(o(v)\).

Use one member per pair and \(u=a^{5/4}P+O(1)\) further fixed rungs outside the cluster, with \(v+u\) even. Traverse these rungs in increasing rank, alternating rail, from the first to last x. There is space since \(u+v=o(P/L^j)\) for each fixed j. At the fixed rungs use the step-f choices. At the paired rungs switch one representative at a time from all cheaper to all dearer at the chosen baselines. The total rail cost variation across the cluster is \(O(a^{3/2}P)\), as the number chosen is fixed. Thus jumps are \(o(u)\), and the total increase is at least \(v^2-O(a^{3/2}P)\gg P\). The grids from the u fixed rungs overlap in hull. Now insert remaining outside-cluster rungs at long prices in pairs. At each stage repeat the variable choice calculation. The starting prices of successive stages differ by \(O(P)\), bounded by two rung prices and the total available rail lengths. So these hulls also overlap.

This gives a physical connector with gaps at most f, minimum at most \(O(P^2 a^{5/4}+P)\), and maximum \(\gtrsim P^2/L^{2b+4}\). The two end arms are separate. Thus (1) gives an opening of power price, with logarithm \(O(L)\). Identical z ends already give a cycle. The openings miss every z site internally, and they are disjoint off those ends across sections and ladders. At any one power their graph on z sites is simple and dyadic-free, since parallel edges or a logical dyadic would give an actual dyadic. Its edge count is linear in the number of sites by [Liu and Montgomery, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf#page=3) as in [hub links](hub_links.md). Hence there are \(O(mL/P)\) such openings. Dividing by \(\lceil L^{b+4}\rceil\) proves the exception bound.

## Using the remaining ladders

Choose one middle rank per ladder with the large bins of its rails and target denoted U,V,Z, respectively. We use the [large-bin geometry](r1.md#large-bins-and-projected-edges), detailing the counting changes.

* If \(U\ne V\), color the three bins separately. If \(U=V\), color U and Z separately. Keep a type and coloring retaining a positive fraction. At most \(O(Qm/W)\) different pairs U,Z occur. Indeed in the simple incidence graph keep one ladder per pair. A simple cycle has a target turn in each Z. At U with \(U\ne V\), join the middle x tips in U, leaving both other rails free. When \(U=V\), nested hulls also allow the x turn, and for disjoint hulls join the earlier middle y to the later middle x. Both unused rails are outside that turn. Complete the cycle by the corresponding side arms. Each middle endpoint has a whole side of its rail available for pairs, with at least \(k/10\) other rungs. This gives the many-turn contradiction at cycle length at least \(2Q\). The edge bound follows by taking a longest path in each subgraph. No parity filter on the logical cycle is needed.
* At a fixed U,Z, fewer than \(Q+2\) ladders of the first type can occur. Join the first and last middle x sites in U, use their two arms and the turn in Z, possibly trivial. All intermediate X rails are in that U turn, with the opposite rails free. The many-turn calculation applies. For the second type the same proof bounds the size of any nested chain, since the intermediate Y rails lie beyond the turn's end.
* At a fixed U,Z of the second type take a disjoint list of hulls. If there were at least \(r+2\) of them, \(r=\lceil P^{.99}\rceil\), join the middle y of the first to the middle x of the last along U, with the two end arms and Z turn. In r intermediate hulls substitute a single rung for its span, with either of the two savings from dispersion, and the f switch. For each selection the r switches give a grid of width rf. Turning the savings pairs from greater to smaller one at a time costs at most \(P^{79/80}=o(r)\) each. Their total gain is at least \(rP^{11/12}\gg P\). These are independent substitutions on disjoint hulls. The initial connector cost including the Z turn is \(O(W)\), since every main price is at most its formal span. The final x approach has \(\Omega(k)\) available pairs with the other rail free. Insert their long choices one pair at a time. Each jump is at most \(5P\), giving overlaps of the connector hulls, with total gain \(\Omega(kP)\). Apply (1) to the resulting connector and the two end arms. This rules out the list.

Nested and disjoint hulls exhaust the possibilities by the small-bin comparison. Thus at most \(O(Q^2m P^{.99}/W)=o(m/(P L^b))\) ladders remain, by grouping the second type at each nesting height. This contradicts the supply. It proves the stated estimate.

## Scope

For a side in a main bin we have only used the light-pair bound. When the [oriented overlay](r1.md#targets-in-one-of-the-small-rail-bins) is available the rest of that argument uses order comparisons alone, with the **sum** of two side prices at least the main price to ensure the needed long arm at the far end. No arbitrary bound for all heavy pairs with a target in a main bin is asserted. Also, when the third arm is above this transition range, [the fixed difference window test](fixed_difference_windows.md) still requires a shortfall or separation. These restrictions still matter.

[Finite checks](check_side_ladders.py) · [receipt](check_side_ladders.txt). The integer end rule, the grid with a correcting run and the physical constructions have separate verification status as described in [side projection](side_projection.md).
