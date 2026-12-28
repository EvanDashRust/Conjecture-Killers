# Catalogue substitutions without an order comparison

A replacement in [realized grammar](realized_grammar.md) can cost **more** physical vertices in a proof-or-counterexample version. This requires the forward extraction. An upper bound only for admissible physical atoms would be insufficient. The surviving invariant is the original **logical** order below N. The size of a substituted parent need not be below N.

Use the actual physical model, the written sources of [the regional rounds](regional_rounds.md), and the hypotheses in [Vivian 329](https://github.com/EvanDashRust/Conjecture-Killers/blob/431f82fa9a5597dfc440845a8c021baf1e78f519/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-329.md). The observation below changes only the use of the order license, not the expansion, stable routing or bounded passage estimates. No certificate is reported as evaluated.

## What kind of empty round

At the chosen fixed data require a regional round which has excluded every nonempty candidate satisfying its geometric, real-slot, circuit, size, degree and dyadic-avoidance rows **before** imposing the one-defect comparison row. Call this the *raw* predicate. It is still an explicitly finite search. This is the same success branch as an empty round in which any otherwise qualifying candidate rejected by the comparison row produced an actual witness. The failing row means that a one-defect counterexample has been found at or below its finite physical order. Recover and verify that graph, then use a wedge if needed. Mere knowledge that the comparison-filtered list is empty does not give raw emptiness.

For the usual ordering of a physical bounded-slot piece, one may use the cutoff \(U(b)=2\cdot3^{4b^2+1}\) from [first bad slot](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). Choose the physical piece bound K in the regional predicate to accommodate that cutoff at \(b=s^8\), for example \(K\ge 2+s^8 U(s^8)\), along with the other requirements of Pass 329. This is part of specifying the round, not a change of constants after using it.

## Forward extraction when the expanded graph is larger

Suppose the original logical graph F has n sites, is 2-degenerate, satisfies the sparse-damage and three-neighbor hypotheses of the round, and has \(n<N\). Let it have a genuine physical expansion by complete private slots, all passing at the fixed data, simple and dyadic-free. Each nonbare slot consists of actual two-port bodies with the stated joined contacts. Require the indicated size bound on slots of maximum at most \(s^8\) and the usual \(8s^{16}\) path bound there. Full stars off the indicated damage are required. **No upper bound in terms of N is imposed on total expanded order.**

Under raw emptiness these hypotheses still give the regional exclusion whenever the marker count is at most \(n/(20s^5)\) and padded to at least three. Here are the uses of order in the forward proof.

1. For the initial even-subgraph charge and the deletion of exceptions involving three original neighbors use the assumed logical 2-degeneracy, inherited by every logical subgraph. All real circuit sums have the stated mean bound by the physical interval test. The physical small-slot size bound is part of the hypotheses. The path bound via two disjoint links to a cycle and the circumference inequality is independent of N.
2. In the inclusion-minimal set W of Section 2 of Pass 329, a component off the original sites with at most one retained anchor neighbor cannot be uncharged. If uncharged, all its incidences in the retained expansion would remain in W. Hence it would be a whole open component of one original retained slot, and both original ends would be present. Every open component has these two contacts by the genuine series of two-connected bodies. This also covers the case of several components with the same two contacts. The ordinary deletion of a charged component in this situation is unchanged.
3. The expansion, stable-modulus and skeleton calculations do not need a minimum-order license. The claimed anchors are original logical sites by the fixed small-slot size bound just as before. At the large-region stage of Sections 4–5 put \(m=|W\cap V(F)|\). The good-piece comparisons have orders at most \(20R^2+1\) and the [bounded-spoke comparison](bounded_spoke.md) uses at most \(20R^2+3\). The threshold there gives
   \[
                          20R^2+3<m\le n<N .
   \]
   This is a comparison at the count of original sites alone. The larger physical size of the replaced host is immaterial. The stable path closing a forbidden cycle uses actual lengths, just as in the unmodified proof.
4. At the small-region stage \(1\le m<M_s\) the recovered complete-slot subgraph has exactly the raw requirements. Even a region with no charges could not be rejected by a minimum-order assumption here. It would be a raw candidate itself. Alternatively, all uncharged original vertices in a closed region would have no later boundary in F, contrary to the three-neighbor hypothesis off the marks. A recovered region of physical order at least N is excluded by raw emptiness, not by asserting its order is smaller than N.

This list licenses the same numerical cutoff \(B=60s^5\) for expanded opened rigid skeletons of logical order below N admitting the two marker sites and one further mark. Inclusions of virtual edges occur only in the connectivity description.


## Checking physical records before using them

Use the generated physical catalogue, still with the same price caps. At every qualifying reconstruction, before filtering or deduplicating, perform the following checks.

* Run the direct counterexample tests and check for any nonempty physical 3-core, peeling sites of degree below three. Such a core is itself a direct output. Otherwise the body is physically 2-degenerate. The bound \(U(b)\) follows without its total order being below N. The [DFS argument](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) uses only that degeneracy and the path bound. Consequently every constructed slot of maximum \(\le s^8\) has the required physical size. In particular this test covers the stars and orders of *all* children of any outside replacement word.
* Require the unit and additive-margin conditions on every qualifying two-terminal transition with exact bivalent ends. If one fails, do not drop this transition and continue as though irrelevant. By the cited unit and margin theorems a real violation at order u implies \(N\le u\). Search through u on this branch to obtain a witness and verify it. Equivalently require all such numerical checks to pass for a positive certificate. This is stronger than treating an arbitrary large numerical menu as a necessary child type.

The size and arithmetic tests depend only on the individual reconstructed object or its menu. They do not require computing N in advance. Each fresh replacement uses disjoint copies, even when several occurrences use the same stored derivation.

## Using the relaxed rule

For any open word which needs repair allow any actual word over this catalogue, or a bare edge, with a nonempty menu contained in the old one and passing at the same data. **There is no open-order test.** Alternatively allow successive proper menu inclusions until passing. Every strict step decreases the cardinality. All finite searches still have a length bound since each term adds at least one to the maximum price. The large-excess exception and large-word cutoff of [strengthened grammar](strengthened_grammar.md) remain valid using the extended extraction above.

It is simplest to keep the two one-contact requirements when the old endpoint was one-contact. To remove these restrictions too, perform the following further finite check after the bounded catalogue is complete. At all the same bounded templates and slot caps, also test cases with the ordinary internal degrees and with both terminals at least bivalent and one or both strictly higher. If simple and dyadic-free, this is an immediate one-defect output. There is no need to recognize it as a new two-terminal body. Do this test without a strict price ordering at the parent. In a dipole with a zero-lead alternative, the parent maximum could equal a child maximum precisely when one of these terminal checks is violated. The test is finite even with this equality because these constructions consume only the already built catalogue.

Take now a least one-defect graph in the genuine-defect branch. On the finite **original** derivation trees of its blocks prove by height that each actual body has a physical catalogue representative with terminal-menu inclusion. There is no order assertion in this induction. Install the representatives in the same slot lists, then perform the relaxed replacements. Cycles in the resulting real expansion are safe by the same logical projection and menu inclusion as before, even on a shifted ordinary join or an identified contact. Each internal logical anchor has at least three different logical incidences. Each terminal has at least two. Simplicity persists since a new unit price requires the old one.

The original opened skeleton has logical order \(n<N\), and is 2-degenerate by the physical restoration test in the **original** admissible body. Its logical sites and incidences are unchanged. The extended extraction therefore applies at the same B. The large-excess argument may first delete its exceptional slots. Logical 2-degeneracy persists, the only new marks are the ends of deleted edges, and the surviving physical stars meet exactly the required data. It follows that the whole actual template has \(n\le B\) and all its installed slots pass. By the circuit and even-set bounds every slot is within the slot cap, and the parent is within the charged cap. Any oversaturated terminal case is now a finite direct output by the additional check. Otherwise the parent ports are bivalent. Thus every child is strictly lower in maximum than its parent, and the exact transition was generated. Its arithmetic conditions hold on the successful branch by the checks above. This proves menu inclusion in the stored catalogue.

Finally the two outer leads at q close the top word as in [realized grammar](realized_grammar.md). The represented menu is contained in the true cycle lengths at q, so a dyadic-free closing is an actual output. The no-defect case is unchanged.

## Scope of the improvement

A larger substitute may be useful when no smaller realization is known. One cannot combine this relaxation indiscriminately with the outside-body order induction of [strengthened grammar](strengthened_grammar.md). Here the replacement terms must have genuine pre-certified realizations in the finite alphabet, or be incorporated as actual additional seeds with those same checks. No assertion that any such simultaneous coverage test passes at a known choice of data follows.


## Implementation scope

In [the module](realized_grammar.py), request both `partial=True` and `order_free=True`. This *assumes* the qualifying raw regional bound. It does not run the raw search. For an exposed physical 3-core the implementation checks its actual cycles. It checks the terminal excess cases at the end of the fixed-point generation. It returns an inconclusive status for a failed unit or margin test instead of invoking the separate exhaustive witness search. It requires an immediate passing substitute. It does not combine the relaxation with arbitrary replacement words from outside the catalogue. The [controls](check_realized_grammar.txt) include degree changes at a tied maximum and slopes below, equal to and above one.
