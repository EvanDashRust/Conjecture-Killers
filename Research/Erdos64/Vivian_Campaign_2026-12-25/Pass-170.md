# Pass 170 — contextual saturated boundary signatures

December 26, 2026 UTC. **New general replacement lemma and verified finite controls; the width-six frontier is incomplete and the unrestricted conjecture remains open.**

## Contextual dominance lemma

Fix a finite target-length set \(T\) (here 4, 8, 16, 32 or 3, 4, 8, 16). A fragment has labelled boundary stubs and a physical endpoint partition. Let \(V(M)\) contain total lengths of pairwise vertex-disjoint internal path families with matching \(M\) on an even subset of the stubs; zero-length paths are allowed exactly as in the prior grammar. Let \(N\) be an **outside** matching of \(r\) pairs. Define

\[
C_P(N)=\{x\ge0:\exists M,\;\exists s\in V_P(M),\; M\cup N\text{ is one alternating component},\;s+x+2r\in T\}.
\]

Here \(M\) and \(N\) use the same stubs; the union is a multigraph on the stub labels (two parallel matching edges are the connected case when \(r=1\)). This mask is the union of previous internal matching-complement masks across all compatible internal matchings, indexed instead by the outside matching. For any nonnegative exterior path-length tuple \((x_i)_{i\in N}\), a target cycle is present using some nonempty submatching \(J\subseteq N\) whenever \(\sum_{i\in J}x_i\in C_P(J)\).

Define the saturated mask \(S_P(N)\) by all totals \(x\in[0,\max T-2r]\) such that **every** nonnegative integral composition \(x=\sum_{i\in N}x_i\) witnesses at least one such submatching event. Compute from smaller matchings: start with \(C_P(N)\), then add every total for which all compositions hit a proper submatching's already-computed saturated mask. This is exact by induction on matching cardinality. If the raw full-matching event is absent, any witnessing event must be proper; conversely a saturated proper event implies an actual raw event on a possibly smaller submatching for the given tuple. The last coordinate is handled by bitset shifts, with explicit enumeration of earlier nonnegative coordinates. All tuples, including zero-length components, are considered, so this is conservative for actual exterior geometry.

**Replacement.** Suppose both fragments are internally target-free, their stubs are relabelled consistently, the replacement \(Q\) has no extra physical endpoint merges compared with \(P\), and \(S_Q(N)\subseteq S_P(N)\) for every exterior matching. In any simple completed graph containing \(P\), replace it by \(Q\) and keep the exterior and crossing-edge incidence fixed. No duplicate edge is introduced by the replacement's finer endpoint partition. If the original completed graph avoided \(T\), so does the replacement: any new target cycle wholly in \(Q\) is excluded by hypothesis; any crossing one defines disjoint exterior paths with matching \(N\) and tuple of lengths. Their total belongs to \(C_Q(N)\subseteq S_Q(N)\subseteq S_P(N)\). By saturation, the actual exterior tuple yields a submatching event in \(P\); the actual disjoint path families and crossing edges then form a simple target cycle in the original graph, a contradiction. A cycle wholly in the exterior was already present.

Thus saturated dominance suffices for the completed-graph replacement induction of the finite grammar; raw physical joins are still evaluated without approximation. This is not an assertion of raw-mask equality or of arbitrary algebraic congruence on incomplete fragments. For equal signatures and equal endpoint partitions, relabelled variants can be identified by the same completed-graph argument. The existing width-four theorem is reproduced with fewer states, not extended to arbitrary width by this argument alone.

## Independent controls

- General width-four: complete closure with **151** states instead of 154. Independent literal trace and explicit tuple audit: all 149 parent derivations and two leaves, 20,402 masks, 2,059,771 literal compositions, 922,002 labelled variant joins; 619 duplicate and 920,861 target-cycle rejects, 522 accepted and covered, no missing or empty profile. Independent checker does not use the optimized partial-assignment CSP or cover index.
- Higher matching-cardinality synthetic algebra checks (not graph realizability tests): 80 six-port arbitrary-mask profiles, 6,080 masks, 4,706,299 literal tuple checks, 4,948 added bits; 40 eight-port profiles, 30,560 masks, 6,929,389 tuple checks, 23,382 added bits. All optimized saturated masks agreed exactly with literal enumeration.
- General width-six 16,001-state old physical bank: raw target-complement dominance identified 669 removable states; unsaturated contextual dominance 818; saturated contextual dominance **1,061**. In the saturated bank scan 1,074 explicit relabelled covers were checked, including 416 whose raw signature fails the old subset criterion. The 1,061 retired-state chains all terminate at retained states (no cyclic/missing retirement); 1, 13, 205, 842 removed at cuts 3–6 respectively. The old raw bank remains archived and all its parent labels are preserved, including retired states; this is not a deletion of evidence.

## General width-six continuation (triangles allowed)

The 16,001-state checkpoint was resumed at complete row 200, retaining all old representatives in the cover index, skipping the 1,061 retired states in pair expansion, and using the stronger contextual saturated signature for new states. Every retired state has a verified cover chain to a retained state; previously expanded rows remain covered by the original stronger grammar. The new state count is **21,001** (cut 3–6: 6, 141, 2,275, 18,579). Cursor 285 fully expanded. Stage: 20,482 visited pairs and 72,540 pair-cuts; 36,905 count rejects, 28,409 Hall rejects; 121,604 CSP nodes, 68,944 pair-conflict prunes, 201 four-conflict prunes, 581 equivalent assignments; 28,012 accepted, 5,000 new, 23,012 dominated, 256 retired-pair skips. No empty state in this incomplete prefix; stopped by state cap, not closure. All 21,001 raw and signature parent hashes were restored, including all 5,000 new derivations; all 1,074 cover maps and all 1,061 retirement paths rechecked. The base bank uses its original signature hashes, and the appended segment uses saturated context hashes; no relabelling of base parents is required.

## Replay

- [ContextualSaturatedPortGrammar.js](ContextualSaturatedPortGrammar.js): self-contained Node replay, independent control and continuation. Default verifies the 21,001-state mixed checkpoint; `--control` reproduces the small independent audit; `--prune` rechecks initial saturated cover selection; `--continue 90 26000` runs a bounded new frontier and saves a mixed checkpoint locally.
- [GeneralCarvingSixCSP16001.json](GeneralCarvingSixCSP16001.json): original base bank, unchanged.
- [GeneralCarvingSixSaturated21001.json](GeneralCarvingSixSaturated21001.json): 5,000 appended parents, retirement IDs and updated cursor.
- [GeneralCarvingSixSaturatedPrune.json](GeneralCarvingSixSaturatedPrune.json): exact cover maps and retired IDs.
- [ContextualSaturatedResults.json](ContextualSaturatedResults.json): measured controls and readback results.

A further width-eight diagnostic restored all 1,126 triangle-free frontier states from Pass 169. Neither the old raw-mask dominance nor the new saturated dominance found any removable distinct state within that early bank. Thus the observed compression is concentrated in the general width-six bank so far; the new signature is not a demonstrated speedup for width eight.

No Lean certification, unrestricted proof, or width-six closure is claimed. Next: improve sparse cover indexing and cycle-CSP and continue general width six from this checkpoint.
