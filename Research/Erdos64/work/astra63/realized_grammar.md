# A finite closing test with physical realizations

The [order-bounded audit](physical_grammar_audit.md) records the hypotheses. [Local reductions](strengthened_grammar.md) include a strict deletion when the number of identifications exceeds a child minimum. The [larger replacement rule](order_free_replacement.md) uses a stronger regional certificate and extra output checks. Use `partial=True, order_free=True` solely for this last branch.

This is a sufficient **proof-or-counterexample test**, conditional on the stated regional and physical inputs. It has not passed at a chosen set of parameters. Its small controls are not a run at the required regional bound. It completes the closing stage inside the same set of finite transitions, including the cubic case and the small price exceptions. A separate sweep of all graphs through a computed bound on N is unnecessary if this test succeeds.

Use [the one-defect convention](terminal_comparison.md), [serial reassembly](serial_reassembly.md) and the [real decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). In this note a body has exactly two bivalent terminals, all other degrees at least three, and is simple, finite, 2-connected and dyadic-free. A **constructed** body has no order condition. An **admissible** body has order strictly below N. Construction is by the rules of [Vivian 332](https://github.com/EvanDashRust/Conjecture-Killers/blob/74ba7afe120ab807222247eacfb2aae17e61d569/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-332.md) with a stored physical derivation. Here a transition is built exclusively from the initial bare links and already constructed bodies. An externally supplied menu or an unexpanded invariant state needs an actual realization before it can be used in this way.

## Parameters

Fix rational \(J\ge1,\delta>0\). A slot with price set A passes if its maximum p is at most J or it contains an integer interval \([l,u]\) with \(u-2l\ge\delta p\). Obtain a **verified** empty [regional round](regional_rounds.md) at these fixed data or use a proved integer B with the two following consequences.

* Every admissible rigid body, all of whose immediate real slots pass, has at most B logical vertices.
* A least one-defect graph in the branch without a bivalent has order at most B.

For an empty round of [Vivian 329](https://github.com/EvanDashRust/Conjecture-Killers/blob/74ba7afe120ab807222247eacfb2aae17e61d569/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-329.md) at s, take \(B=\max(4,60s^5)\), with the cited extraction inputs. The first assertion marks the two endpoints of the missing edge and pads by one. For the second delete a vertex of the 3-connected cubic minimum and mark its three neighbors. This gives a **strictly smaller** all-bare region, with all other stars retained and the three-neighbor condition. The round implies \(N-1<60s^5\).

Use \(B\ge4,\ \Lambda=J(1+1/\delta)\) and
\[
                   P_*=\lceil\Lambda B\rceil,\qquad
                   H=\lceil1+2\Lambda B\rceil .
\]
For any admissible parent in the first assertion, or a parallel node with passing slots, each real edge is on a circuit off the marker. The [interval test](nested_success.md#a-circuit-test-that-survives-a-fold) gives price at most \(P_*\) for each edge. The [even-set charge](first_bad_slot.md#proof-that-the-checks-suffice) puts the charged maximum \(m=1+\max L\) of the parent at most H. These two inequalities apply in particular after a replacement at no increase of physical order. They also hold trivially for the all-bare body obtained by deleting one edge of a cubic graph of order at most B.

## Exact transitions

Generate by increasing m through H. Retain the uncharged terminal set L and a reconstruction attaining the **smallest order encountered** at L. Record the order. For a nonbare slot use any nonempty series of disjoint earlier bodies with actual interfaces. Let k be their number, \(L_i\) their terminal sets, \(n_i\) their orders and z the number of identifications among all \(k+1\) joins, including the two at the outside. Its menu A and number a of open physical vertices, excluding its two exterior anchors, are exactly
\[
              A=1-z+\sum_{i=1}^k(1+L_i),\qquad
              a=\sum_{i=1}^k n_i-z .                            \tag{1}
\]
A bare edge has \(A=\{1\},a=0\). Count one incidence at an outside lead and two at an outside identification. All internal vertices are full, including each identified vertex at an internal join. Keep the external flags. For transitions require passing slots with \(p\le P_*\).

Use either a simple 3-connected skeleton of order at most B with one marker removed, or a dipole of two real alternatives with one incidence each at both ends. The marker ends or dipole ends are the new ports. Retain exactly two incidences there, at least three at each other anchor, at most one direct unit edge on an anchor pair. Compute every real simple logical circuit sum, including both dipole alternatives together. Reject dyadics. Compute L as the union of the menu sums on the actual simple terminal routes. Require \(1+\max L=m\). The new order equals the number of anchors plus the sum of (1)'s open counts.

These rules produce actual bodies. The only possible duplication at an anchor pair is a direct unit edge on both alternatives. Inside a slot there is a chain of bodies and joins, each with two distinct ends. A simple cycle wholly inside a slot is inside one child. Otherwise a simple cycle meeting multiple anchors traverses whole slots and visits no anchor twice except to close. Cycles through just one anchor and one returning piece are internal. Hence all cycle tests are exact. The same decomposition gives the terminal formula. An opened rigid skeleton is 2-connected since deleting any vertex of the original leaves a 2-connected graph and removing the marker cannot then disconnect it. Each slot can be bypassed. On removing one internal vertex of a slot every remaining part retains a connection to one of its ends, by the series description. On removing one anchor the rest of each incident slot can reach its surviving end. This proves 2-connectivity also for the dipole, which has interior material by simplicity.

A slot uses at most \(P_*\) children since each contributes positive uncharged price. Every child has charged maximum strictly smaller than the new m. In a rigid template any edge is on a terminal route by two-connectivity and each route has at least two edges. In a dipole the two exterior leads are ordinary. Thus this enumeration is finite, and every positive reconstruction terminates with bare edges. Substituting the stored least-order derivation of the same L in a slot has exactly the same effects on through prices, contact counts and simplicity.

## Closing tests and the surviving alphabet

At every constructed body, **before filtering** for further use, run two tests.

1. If \(1\notin L\) and \(1+L\) misses the dyadics, add the terminal edge. The graph is simple, has minimum degree at least three, and every new cycle has exactly a tested length.
2. If \(2+L\) misses the dyadics, join a new bivalent to the ports. Only that vertex is bivalent. Every noninternal cycle has exactly a tested length. To obtain minimum degree three identify the two new bivalents in two disjoint copies, as in [terminal comparison](terminal_comparison.md#exact-reduction).

Either output is a counterexample after independent verification, **regardless of order**. In particular the entire no-defect branch is covered by test 1. If a least graph in the one-defect class has no bivalent it is simple cubic and 3-connected. Delete an edge. The opened all-bare atom is one of these transitions. Its terminal set misses every dyadic minus one and has no direct edge.

For use as children retain only bodies with a unit change and charged margin
\[
                         m-2\min(1+L)\ge2 .
\]
All actual bodies strictly below N pass by [the unit proof](unit_passage.md#two-terminal-consequence) and [the three-edge bound](full_third.md). No witness is inferred from dropping a numerical record. Let \(\mathcal C\) be this generated catalogue. One can also test the small comparison templates of [Vivian 334](https://github.com/EvanDashRust/Conjecture-Killers/blob/74ba7afe120ab807222247eacfb2aae17e61d569/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-334.md) here. Each needed copy comes from its own derivation. If the comparison gives a simple counterexample, or a one-defect example, its order is immaterial to using it as an output. An upper-order license is still required when using it to contradict minimality of a *specified* graph.

## A finite coverage predicate

For empty \(\mathcal C\) there is nothing further to test. Otherwise put \(D=\max_{\mathcal C}m\) and take
\[
        \gamma=\min_{\mathcal C}\frac{m-2\min(1+L)}m .
\]
The following version requires \(\gamma>\delta\), a finite numerical check. If it fails the procedure is inconclusive unless it already produced a witness. Put
\[
                 b_0=\left\lceil
                       \frac{(1+\gamma)(D+1)}{\gamma-\delta}
                         \right\rceil .
\]
For every word of \(k<b_0\) positive terms from \(\mathcal C\), using independent copies, consider (1) for every join choice. For \(k\ge b_0\) the slot already passes. Indeed in the unshifted case reserve D terms with smallest charged maxima and use unit choices to start a width-D interval. The rest extend it by their extrema. For S the sum of charged maxima and R the sum on the reserved terms the excess after adding one is at least
\[
                \gamma S-(1+\gamma)R-1\ \ge\ \delta(S+1),
\]
since \(R\le DS/k,\ S\ge k\). Identifications improve this inequality.

Here are the remaining two tests on the bounded words.

* **Closed chain.** Whenever both exterior leads are ordinary, test A for a dyadic. A miss constructs a genuine one-defect graph. Join the two outer leads to the same fresh bivalent q. The opposite ends on the chain are different, all other vertices are full and any noninternal cycle goes through q and one path in every child. This test is required even on words with \(p\le J\). Above the word cutoff the intervals suffice because the physical lower length is at least three.
* **Open slot.** If A fails, require a passing replacement D' built from the catalogue or a bare edge. Its actual through menu must be a subset of A and its number of open physical vertices at most a. Both contacts must be present. They need not have the original multiplicities. This search is finite since the new maximum cannot exceed the old one and each new term adds at least one. If no replacement is available this trial is inconclusive. This predicate permits failure of the original interval test. For instance a slot offering a unit edge can always use that edge as replacement. The test requires an actual sub-menu with its full derivation and size.

## Why success proves the unrestricted statement

Suppose all required coverage tests pass and there was no negative output. If the conjecture fails, take a least one-defect graph and apply the stated tie-breaks. The branch without a defect was already excluded. In the genuine case we prove the following by induction, bottom up on the actual decomposition trees of the nonbridge blocks of the graph with q removed.

**Each encountered body has a representative in \(\mathcal C\) of no greater order and with terminal menu contained in the original.**

Take the immediate skeleton of this body and install the inductive representatives in its child lists. The empty list uses the bare edge. All through prices in each slot are a subset of its original prices, all contacts are as before, and (1) shows no increase of order. Apply the open-slot rule on each failing slot. The replacements are made in fresh disjoint copies. No anchor is identified with another anchor. An outside terminal of the parent had exactly two incidences, one from each of its two directions, and still has at least two. At an internal anchor there are at least three distinct logical incidences, each restoring at least one edge. Thus a drop from two to one cannot underfill this anchor. The direct-edge test still holds since no slot has gained the value one. The same connectivity proof as for the transitions applies.

Every cycle across the new slots can be lifted to the old body by using **the same logical circuit** and choosing an old simple passage of each new price. All contacts and interiors on that circuit are compatible by privacy. The resulting old cycle has precisely the same number of edges. Internal cycles of the new pieces are safe by construction. Applying the same substitution to any simple terminal route gives inclusion of terminal menus. The new graph has order strictly below N, since its order did not increase. If either terminal degree increased it would already be a one-defect witness of that strict order, impossible. Thus both terminal degrees are two, also at a dipole. The new graph is therefore an admissible body.

All its slots now pass. The regional bound applies to this presented real-slot realization in the rigid case. It does not matter whether a canonical decomposition routine would choose the presentation again. The two price caps follow as above, including the individual slot cap even when it was not demanded of the replacement beforehand. Every slot of a nonbare replacement already has its word over the stored catalogue. Each child has charged maximum strictly smaller than this new parent's. Thus this exact transition was among those enumerated. The resulting body passes the filters at its strict order, and keeping the least encountered order at the same menu preserves the asserted bound. This proves the induction. Equality of orders in this argument does **not** invoke strict descent. The well-founded induction is on the height of the original finite derivation.

Finally concatenate the obtained representatives in the actual order of the blocks of \(H-q\), with their former internal joins and the two unit leads at q. The through-price menu is contained in the actual cycle lengths through q. It misses every dyadic. For fewer than \(b_0\) bodies this contradicts the closed-chain test and for at least \(b_0\) it contradicts the interval argument. If the catalogue was empty, even a first block was impossible by the same induction.

## Arbitrary slope from the partial-graph bound

One can remove the numerical test \(\gamma>\delta\) if B comes with the partial-graph assertion of [the regional round](regional_rounds.md). Use \(B=60s^5\) for the returned scale. Thus no marked candidate can have \(n\) logical sites and at most \(3n/B\) marks at the fixed interval data, when the other requirements of the extraction hold. Take
\[
         b_1=\max\{\lfloor4JB\rfloor+1,\ D^2+2D+1\}.
\]
Use the finite closed-chain and open-slot rules just on words with \(k<b_1\), leaving longer ones unchanged.

A word with \(k\ge b_1\) has an interval of excess at least k. Indeed take D unit pairs, then absorb all other terms using the extrema. Subtract at most \(D^2\) for the first D terms and at most one for the outside shift. The others contribute at least two each by the catalogue filter, and \(2(k-D)-D^2-1\ge k\). Thus the closed-chain test holds automatically. This argument does not assert that the interval meets the prescribed slope.

In the induction, form the modified parent after all short open-slot substitutions, retaining the long slots. The same order, simplicity, terminal-degree and exact cycle comparisons apply. In the resulting presentation of logical order n, every simple circuit with long slots satisfies
\[
            \sum_{\text{long slots on the circuit}} k < J |E(C)|.
\]
Sum their intervals, the qualifying intervals on other slots above J and fixed prices on all others. A nonnegative excess would give a physical dyadic. Since every edge belongs to a circuit, for \(n\le2B\) a long slot is impossible. This covers dipoles.

If \(n>2B\), the rigid graph is 2-degenerate by restoring any putative minimum-degree-three subgraph with all its slots. Average over a uniform even edge set, decomposed into edge-disjoint circuits, using zero long-slot charge for a circuit missing them. All slots are nonbridges, so
\[
                           \sum_{\rm long} k\le2Jn.
\]
Consequently there are fewer than \(n/(2B)\) long slots. Omit them and mark both ends of each and the marker ends, padding to three. Every remaining slot passes, all unmarked stars are intact and the three-neighbor condition persists off these marks. The physical order has not increased. The total marks are at most \(3+n/B<3n/B\), impossible by the regional bound. Hence n is at most \(2B\), the earlier case excludes all long slots, and the verified all-passing bound now gives \(n\le B\) as required.

When both cutoff arguments are available one can use the smaller valid one. This is a finite relaxation of the coverage test, not a proof that coverage holds.

## Reference implementation

[The Python module](realized_grammar.py) implements the finite rules for a **supplied** cutoff B. Its trial procedure takes exact rational parameters and uses the basic word bound, or also the partial-region bound if requested. It cannot certify B. It makes whole passes until no menu is added and no stored order drops. Each pass uses only earlier derivations and the child maximum strictly decreases in a reconstruction. There are finitely many menus below H and a positive minimum for every recorded order. Thus the stationary table is sufficient for the induction. The two possible port neighbor sets in an opened template have size two each. Their intersection size 0, 1 or 2 determines them up to relabeling. For each case the program takes all internal simple edge sets and tests connectivity after each pair deletion in the completed logical graph.

Permuting the word and rearranging its internal joins preserve (1) and the two outside flags. The program therefore tries sorted words, both choices at each end and every number of internal ordinary joins. Neither the interior order nor a preferred ordering of the pieces is used in a test of another piece's through prices. These symmetries would need review for a further predicate using specific interior ports. [Multipole comparisons in Vivian 335](https://github.com/EvanDashRust/Conjecture-Killers/blob/60751a533b5f28470e72a6f07d4930303436081f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-335.md) illustrate why a multiport comparison may need additional occupancy data.

Run `python -B check_realized_grammar.py` here for [the receipt](check_realized_grammar.txt). The only trials use hypothetical small cutoffs to check the code. A separate C4-only fixture has actual C8s, giving nonempty derivations with which to test the connectivity, order and menu formulas by literal vertex search. No such fixture is accepted by the full dyadic predicate. A reported graph would need its actual edges saved and verified independently before being claimed.

## Status

At the unit threshold see [the two-lead test](two_lead_test.md) for a separate sufficient predicate with only one coverage request per body. The finite predicate is conditional on valid regional data, exhaustive transition generation, the incidence and price tests, and coverage of the failed slots by actual replacements. No assertion is made that one choice of \(J,\delta\) has passed them all. [The separate finite-window argument](finite_window.md) decides an individual failure question and does not by itself imply this coverage.
