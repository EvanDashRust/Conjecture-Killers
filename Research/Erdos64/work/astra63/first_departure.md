# A finite first-departure test with no assumptions on the unknown host

This gives a way to use the new price and linkage theorems **even if a finite least failure escapes both hypotheses**. It is a finite sufficient test for the unrestricted problem. One possible outcome is a smaller, explicitly bounded list of unresolved ordinary bodies. The test has not been run through its required sizes and is not a decision procedure guaranteed to settle the conjecture.

Use the [one-defect minimum](terminal_comparison.md#exact-reduction) N and actual admissible ordinary bodies of order strictly below N. Fix integers \(R\ge1,\ \Delta\ge3\), before any search. An ordinary body passes the three local tests when

1. its raw menu contains \([l,2l+3]\) for some l, namely (W),
2. its own raw menu has successive gaps at most R times the earlier price,
3. in its actual opened rigid graph G of circumference m, **some** logical m-cycle C has
   \[
                     \lambda_G(V(C),Y_\Delta)\le\sqrt m ,
              \quad Y_\Delta=\{v:\deg_G v>\Delta\}.
   \]
   Linkage is vertex-disjoint, with distinct targets and trivial paths allowed.

Tests 2 and 3 are devices for choosing where to stop. A failure of either need not contradict (W), let alone produce a graph counterexample. Use the true derivation with all its occurrences. Only nodes all of whose proper descendants pass (W) will need the third test, so [parallel openings](bounded_gap_singleton.md) have already been excluded. The budget \(\sqrt m\) is one explicit choice.

## A bounded subtree

Compute \(A,k\) from [finite folds](finite_apex_folds.md#determine-the-constants-once) at \(\Delta,R\). Set
\[
       J=141+\lceil\log_2 k\rceil,\quad
       F= A(3+1+2J+936),\quad
       M_0=F^4,\qquad P_0=2^{139}M_0^{78},\qquad
       V_0=2\cdot3^{4P_0^2+1}.
\]
Suppose a real subtree has the full smaller-body (W) comparison up to, but excluding, its root's order. Require the local tests throughout this subtree, except that its root may fail the first two. In particular the **third** test holds at its root and every other node.

Choose an opening attaining the largest circumference M in this subtree. At this opening **every outgoing slot** is R-bounded, even when the subtree root itself fails the raw gap test. Each such slot is a sum of strict descendants' menus plus fixed ordinary joins. The same property holds in all smaller openings. Pricing at the scale of this subtree is licensed by [the circuit-rooted version](fixed_labels_no_ratio.md#one-logical-cycle-and-its-return-core) of [absolute pricing](absolute_prices.md). All actual slot maxima are at most \(2^{139}M^{76}\). There is no reliance here on a price estimate at the larger original host.

Apply [the finite linkage inequality](persistent_linkage.md#a-computable-comparison-under-fixed-relative-gaps) to the sites of the m-cycle in test 3 at this opening, where \(m=M\). Its proof uses R only on the retained **slots**. With the numerical budget above,
\[
                       M\le A\{3+(1+2J+156\lceil\log_2 M\rceil)\sqrt M\}.
\]
Use \(\lceil\log_2 M\rceil\le6 M^{1/4}\) for \(M\ge1\) (maximize \((\log_2 x)/x^{1/4}\) on the positive reals). Thus \(M\le FM^{3/4}\) and \(M\le M_0\). A terminal route in the subtree root uses at most \(M^2\) logical edges. Its true maximum is at most \(P_0\), whether or not it fails (W). The [physical price-to-order bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) now gives order at most \(V_0\).

## One last unrestricted-degree transition

Take a body Y whose proper descendants pass all three tests and which has the full smaller-body (W) comparison. **Allow any result of the three tests at Y itself.** Each immediate child of Y has physical order at most \(V_0\) and raw maximum at most \(P_0\) by the preceding argument applied to its own subtree. In a nonbare outgoing slot with q children the ordinary joins number at most \(q+1\). Its genuine sum interval has excess at least \(2q-1\) by (W) on the children, and its maximum is at most
\(qP_0+q+1\le q(P_0+2)\).
Every slot therefore passes the **fixed proportional** condition at
\[
                            J_*=1,\qquad\delta_*=1/(P_0+2).
\]
This is a consequence of the prior child cap. No proportional assumption has been imposed on Y or its ancestors.

Run the separate [arbitrary-degree regional procedure](regional_rounds.md) at these fixed data with \(\Lambda\ge P_0+3\). Under its [written partial-graph theorem](marked_slot_loss.md) and the stated extraction inputs, take \(B=\max(4,60s^5)\) at the first certified empty round s. This invocation bounds the **logical order of Y** whether or not its output passes anything. Its inputs were fixed without knowing Y's order, degree or output price.

On any simple circuit of j slots the sum of the chosen excesses is at least \(2\sum q_i-j\), counting zero children on a bare edge. Since the independent interval starts at least at three and misses dyadics, \(2\sum q_i\le j-3\). The opening is 2-connected, so each slot has at most \(u=\lfloor(B-3)/2\rfloor\) children. There are at most \(2B\) edges by 2-degeneracy, using the full physical restoration of any putative subgraph of minimum degree three. Thus
\[
                        |Y|\le D=B+2BuV_0.                     \tag{1}
\]
Every ordinary join introduces an edge only, and every identification decreases order. The two different finite searches enter in the order displayed. In particular no coefficient output by the arbitrary-degree round was used as its own input.

## The finite alternatives at an actual least failure

If a body fails (W), take X of least order among **all** such admissible bodies, with minimum edge count at that order. Some occurrence in its derivation fails at least one local test, since X does. Choose any deepest such occurrence Y. It meets exactly the hypotheses of the last transition, hence (1). Therefore at least one of the following occurs.

* **A bounded singleton failure.** There is a failure through order D. If test 3 holds at Y then the sharper bound \(V_0\) suffices for Y, including when it is a gap failure.
* **A bounded proper obstruction.** The actual failure contains a smaller private Y through order D, passing (W) but failing test 2 or 3. At a departure in test 2, **every strict descendant has the R bound**, and the large consecutive gap is in the actual raw menu of Y. At a departure in test 3, every longest logical cycle in that opening has more than \(\sqrt m\) disjoint links to distinct sites above the fixed degree cutoff. Both departures may occur at once.

In the second alternative Y is irreducible in the following sense. No genuine simple dyadic-free series chain with distinct bivalent terminals and every other site full can have its raw through menu contained in \(L(Y)\) and a strictly lower pair (order, edge count) in lexicographic order. It suffices to test connected such graphs, since the one-defect comparison below N forces the ordinary block chain.

To prove this, substitute a disjoint copy with just the two old poles identified with the corresponding replacement terminals. The old interior of Y had no other contacts. Either orientation of the replacement is permitted. The replacement retains two incidences at each pole. Simplicity follows since it adds no direct edge between those poles. Such an edge would put one in \(L(Y)\), impossible because the marker opening is rigid and there is no direct terminal edge. Internal cycles are safe. Any other new simple cycle using a replacement edge must traverse the two poles exactly once. Restore a simple Y traversal of precisely its price, private from the unchanged exterior. This gives an old simple cycle of the **same length**. Similarly each root terminal path using the replacement lifts at exactly its length. Neither root terminal could be strictly inside Y by the degree requirements. A terminal coinciding with a pole permits the corresponding trivial exterior path.

The new root is connected, still has precisely the two bivalent ends, is below N, and still fails (W) by menu inclusion. Its order and edge count change by precisely the replacement differences. If it is 2-connected, this contradicts the chosen minimum. Otherwise its ordinary block chain has at least two nonbridge blocks of strictly smaller order, with no terminal leads and at most one bridge between successive blocks. The raw excess is then at least \(3k-(k-1)\ge3\) for k blocks by the smaller-order comparison. This is impossible too. This reduction does not rely on the preferred V-minimum or on a comparison at equal order in a different class.

## The two joins at a proper occurrence

One can test a larger set of replacements on the same finite list. A proper occurrence Y sits between two successive outside contacts in its parent's slot chain. Each outside join is either one ordinary edge or an identification. Let j be the sum of the two edge costs, so \(j\in\{0,1,2\}\). For body or chain U write \(v_U,e_U,L_U\) for order, size and raw price set. A sufficient exclusion of this j is a connected simple dyadic-free chain Z with exactly two bivalent ends, all other sites full, and new join cost \(j'\in\{0,1,2\}\), such that
\[
              L_Z+j'\subseteq L_Y+j,\qquad
              (v_Z+j',e_Z+j')<(v_Y+j,e_Y+j)                  \tag{2}
\]
in lexicographic order. Different witnesses may exclude different j. Every actual proper first departure in the chosen minimum must retain at least one possible j.

Keep the two exterior contact vertices distinct and fixed. The old open order is \(v_Y-(2-j)\) and the old edge contribution is \(e_Y+j\). The same formulas with primes give the strict measure drop in (2). If both new joins are identifications a new direct edge could only occur with price one, excluded by \(1\notin L_Y+j\). With a unit join no new direct exterior edge occurs. All other new internal vertices and edges are private. At an exterior contact in a neighboring block, two incidences from that block persist. At a nonterminal parent anchor there are at least two other logical directions with at least one incidence each. At a parent terminal there is one other direction, and any old join at that terminal must have been a unit by bivalence. Thus either new contact count preserves minimum degree three at nonterminals and at least two at the parent terminals. Increasing a terminal's degree is harmless. If a root terminal gains degree, the root becomes a forbidden one-defect graph below N. A parent terminal that is internal in the root retains all its original exterior incidences.

The same simple-cycle and terminal-path projection used above applies between the two fixed contacts, now with the prices **including** the joins. A cycle contained in the replacement is old in Z. Every other cycle using its open part traverses both contacts, and that part can be replaced at its exact cost. The same is true on root terminal paths, since no root terminal is strictly internal to the removed piece. An old Y terminal strictly inside it because of a unit join already had that extra incidence and hence was not a root terminal. The previous chain and tie-break contradiction therefore applies. This is the two-interface version of [slot dominance](strengthened_grammar.md#terminal-multiplicities-do-not-constrain-dominance).

Testing (2) only needs orders through \(v_Y+2\). Using any shorter catalogue is conservative as long as a case without a found witness remains unresolved. At \(j'=j\) this includes the original raw containment rule. The rule applies only to a proper occurrence, so it never deletes a raw (W) failure from the finite check on grounds of having two convenient exterior joins.

## What can be certified and what cannot

There is a finite sufficient check at **any** fixed choice of these test parameters.

1. Inspect all simple graphs through D for a one-defect witness. If found, verify it and use [doubling at its bivalent](terminal_comparison.md#exact-reduction) where necessary. This really decides the conjecture negatively. Otherwise all comparisons at these orders are strictly below N.
2. Inspect the ordinary bodies through D. Record (W) failures. For any such body whose menu misses every \(2^j-2\), \(j\ge2\), adding a fresh bivalent adjacent to both terminals supplies a one-defect witness. Simplicity, end degrees and the exact new cycle lengths follow immediately from the two different terminals. Separately inspect the other departures with all proper occurrences passing the local tests. Retain only those admitting no strict replacement as above. It is safe to enumerate the larger list without the descendant filter. Raw containment uses at most the candidate order. The optional two-join test can use up to two more vertices, and must cover **every** j to eliminate the row.
3. If there was no one-defect witness, no (W) failure, and every proper departure was eliminated by the replacement check, the alternatives prove that **all** admissible bodies pass (W). The [chain at a least one-defect graph](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) with a bivalent is impossible. The k ordinary blocks, the at most \(k-1\) bridge edges and the two closing edges give a real cycle interval of excess at least \(2k-1\). The remaining edge-minimal no-bivalent case is 3-connected cubic. Deleting a vertex and marking its three neighbors gives a strict all-bare comparison, hence \(N\le B\) by [the same regional round](realized_grammar.md#parameters), already covered in step 1. This would prove the unrestricted conjecture.

The other possible output is **inconclusive**. A body may lack the interval while hitting the target, or be a passing but irreducible first departure. Finding either does not by itself show that the body occurs in a counterexample. Nor has every first failure been bounded by D. It is a first **departure** that is bounded, and if X is larger than D the necessary private occurrence is strict. The proof does not guarantee an empty list or an unconditional finite decision.

This gives a single finite place to test the upstream gap and linkage cases even when neither is assumed on the host. All checks use earlier written inputs including the arbitrary-degree proportional-interval search. No numerical value of its empty round, of the one-apex empty round or of a successful closure test has been obtained.

## Reference scan and verification boundary

[The reference scan](first_departure.py) implements the final graph test at a **supplied** order limit. To keep this independent of a decomposition generator it uses a conservative list for test 3. For each set of proposed anchors containing the two poles, require each remaining component to have precisely two distinct neighbors in the set. Project each such component to that edge, coalescing repetitions only for the logical adjacency test, and retain all anchor edges. Check the two terminal degrees and the simple 3-connected marker completion. Every genuine rigid opening occurs. Indeed any component of open slot interiors has no outside anchor except its two poles and sees both by 2-connectivity of the body. A bare link is an actual anchor edge. The graph test for departures can keep extra candidates. All dyadic tests, menu computations and replacement comparisons use the actual physical graph.

The scan flags a linkage departure if **any** of these possible openings fails the sparse-access condition, and flags a missing opening for review. It tests every (W) failure instead of reducing those first. A strict replacement used to drop another row is a connected graph on no more sites with exactly two bivalent terminals, full other sites and no dyadic. All rows are compared after the whole supplied catalogue has been generated. The output records which of the three join costs still lack a replacement. If a joined chain would exceed the scan limit it is simply unavailable for this test. The raw menus and edge counts can be checked independently on the emitted unresolved examples.

The generator breaks labeling symmetry only by putting one bivalent first or two bivalents first if present. Each edge added to a partial graph need only be tested against old simple paths joining its endpoints. For any prescribed limit, all loops in the algorithm are finite. Its size precludes a practical run through the mathematical bound with the straightforward implementation. A positive graph output is a candidate requiring independent verification. A clear screen certifies only the supplied range unless the regional bounds, the hypotheses and full coverage through D have also been verified.

~~~sh
python -B first_departure.py --through 7 --ratio 1 --degree 3
python -B check_first_departure.py
~~~

Seven is a smoke test. Compare the [control](check_first_departure.py) with the [receipt](check_first_departure.txt). It checks the generator against all masks through six vertices, closing-edge tests against the square masks in those orders, anchor projections with private interiors, separate path enumeration and fresh caps, all three outcomes of the two-interface cost parameter by a separate four-orientation calculation, and numerical implications for whole words. The topology and classification fixtures need not be dyadic-free. No successful full cutoff or formal proof is claimed.

## Direct check of the two boundaries

Run `python -B check_join_topology.py` and compare [the topology receipt](check_join_topology.txt). The [independent implementation](check_join_topology.py) constructs 199 small graphs with bivalent ports, grouped into ten distinct order, size and menu classes. It adds an eight-site strip covering the two-paid-joins to zero-paid-joins case at equal total order and lower edge count. For each class it installs the actual graph between the two contacts of an exterior square in all four orientations of the joins. It enumerates terminal paths and crossing cycles of the resulting graphs independently. All 251 qualifying strict substitutions lifted exactly, with all nine changes of the two join totals represented. Internal dyadics are deliberately permitted in this geometry test. The proof separately requires their exclusion in a real replacement.
