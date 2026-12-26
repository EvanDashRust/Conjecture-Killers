# Pass 180 — defect-creating wedge suppression and exact multi-defect terminal clauses

Dec 26, 2026 UTC. Unrestricted Erdős #64 remains open; no Lean certification. This pass supplies a local reduction with one *new* degree-two vertex, not a proof that it is safe to introduce two defects in a least one-defect graph.

## 1. Exact suppression criterion

Let H be a least-order dyadic-free simple graph of minimum degree 3 except at most one degree-two vertex (order N). Let P be a physical open fragment of H with labelled cut stubs, all full degrees 3, containing an unmarked (no stubs) vertex u with distinct neighbors a,b,v. Assume a,b are not adjacent. Suppress the wedge a-u-b: remove u and its three edges, insert the single edge ab, and leave v bivalent. Denote the new fragment Q. It has one fewer vertex, two fewer interior edges, and the same port partition; all full degrees remain 3 except v now 2. Its underlying graph is simple.

For a matching M of labelled cut stubs let V_P^w(M) be the set of total edge prices of actual disjoint internal path families realizing M which use both edges of the wedge w=a-u-b consecutively. As in Pass 178, L_P^w(N) is their union over matchings M on support(N) such that M+N alternates in one connected circuit. The exterior matching N in this notation is unrelated to the minimum graph order.

**Criterion.** Q is internally dyadic-free iff P has no simple cycle of length D+1 through that wedge for any dyadic D. Also
```
 L_Q(N) subset L_P(N) for all exterior matchings N
            iff L_P^w(N)-1 subset L_P(N) for all N.
```
The identical iff holds with V and V^w per individual matching.

Proof: Every Q cycle using ab lifts to a P cycle by inserting u and its two wedge edges, increasing the price by exactly 1; other cycles are unchanged. Conversely every P cycle using w suppresses to a Q cycle. For path families, a family in Q can use ab at most once since its paths are mutually vertex-disjoint. Lifting inserts the new internal vertex u, not used elsewhere. Conversely every P family using w suppresses and remains disjoint. Since u has no cut stubs, this preserves the labelled matching, and the same inequalities as Pass 179 hold:
```
 L_P^w(N)-1 subset L_Q(N) subset L_P(N) union (L_P^w(N)-1).
```
QED.

If the criteria hold, Q is an actual all-power target-free replacement of P, since any new crossing dyadic would lift to an old crossing dyadic by the Pass 178 connected-price proof, not necessarily using identical internal paths. **If H has no genuine defect**, this contradicts minimality (one introduced bivalent is permitted and the order falls). If H already has a genuine defect outside P, the result is a smaller dyadic-free graph with two defects, and that by itself is NOT a contradiction. Section 3 describes the actual terminal comparison available in that case. No assertion is made that these fragments must occur.

### Efficient exact finite screening

Candidate wedges exclude a marked center or adjacent endpoints. Enumerate simple P cycles of lengths 5,9,17 and mark their wedges (orders <=31 here). Reject any wedge on these cycles. A further necessary shortest-price test: if there are distinct boundary roots s,t with dist(s,a)+2+dist(b,t)=dist(s,t), or the reverse, that wedge is on an old shortest path. The new edge ab strictly shortens the distance, so the connected/raw inclusion fails already for the one-pair matching. This equality is sound: concatenate shortest s-a and b-t routes with the two wedge edges. Equality to the shortest s-t distance ensures the walk is simple, because deleting any loop would shorten it.

For those remaining, a single literal enumeration of terminal paths associates each path vertex-set mask with the union of all candidate wedges actually used by a path having that mask. This is exact for existential wedge participation, since every path with a fixed visited vertex set has the same length and the same disjointness predicate against other paths. Accumulate wedge-unions by matching-family total price, then reject a wedge whenever a used price has no predecessor in the connected matching menu. BigInt wedge masks avoid the 32-bit limit; physical vertex and price masks are restricted to n<=31.

## 2. Physical results

Time-capped scan of the 20,735-state cubic-only carving-width-six bank:
- 18,889 eligible by order <=31; first 4,477 tested, cursor 4,477. 115,377 candidate wedges, 69,234 near-dyadic-cycle rejected, 43,081 shortest-distance rejected, 3,062 remained for exact matching-family screen.
- 941,886 boundary path vertex masks and 2,357,421 disjoint-family completions in the screen. 576 all-power safe suppressions, all pass even the stronger raw criterion, in 411 distinct old representatives (438 distinct state/defect-recipient pairs). Cut counts 4/5/6 = 10/84/482. Old orders 8..20. This is a substantial library of strict vertex reductions when the host does NOT already contain a genuine defect. It is not an unavoidable-occurrence result.
- Independent adjacency-only verification of every map: 411 old graphs plus 576 physical suppressed graphs, max order 20, 442,215 path masks, 1,125,606 disjoint families, 40,670 directed simple-cycle tests. All valid. Independently reconstructs the actual removal/addition, full degrees and defect location, no dyadic, exact raw/connected inclusion.
- The smallest physical example is old cubic state 38, order 8/cut4, smoothing wedge 2-0-3 and dropping neighbor 4; adjacency and stub labels in the library.
- Each of the five cubic-to-noncubic replacements from Pass 178 admits two reciprocal safe wedge suppressions (10 total); the defect is the other center of the original adjacent pair. Direct physical checks passed all ten. Simultaneously suppressing both centers by the within-side pairing introduces an actual C8, despite retaining raw and connected-price inclusion; each of the two cross-pair reconnects also introduces C8 and fails inclusion. Thus individually safe operations on overlapping fragments cannot simply be combined.
- Tried restoring degree 3 by adding an edge from the new bivalent v to any nonneighbor of v within the same suppressed fragment, for all 576 suppressions: 7,583 candidate edges, 6,282 rejected by a D-1 simple path from v to the proposed endpoint, 1,296 rejected by a shortened boundary distance, five exact physical profile tests, zero safe connected replacements. All five remaining candidates were internally dyadic-free but failed connected inclusion. The scan is complete for this specified repair on these maps, not for arbitrary rewiring; the five previous noncubic replacements remain valid.

## 3. Exact multi-defect hub comparison (including interior defect masks)

Suppose safe suppressions (with the above all-scale physical inclusion) are made in k mutually disjoint actual fragments of a least genuine-one-defect H, all away from its genuine defect q. At each step there is no new dyadic; unlike overlapping operations, disjoint fragment changes preserve the interior/stub data of the other fragments. The resulting Q has order N-k, all full degrees at least 3 except S={q,v_1,...,v_k}, which are distinct bivalent sites. Assume k>=2 and S is pairwise at graph distance at least 3 in Q. This separation is needed for simplicity below, not automatic; for example it holds if all recipients and q are sufficiently separated interior sites. Generalize the statement to any such finite dyadic-free Q with |Q|<=N-2, |S|>=3.

For each assignment e_i in {0,1}, identify all e_i=0 terminals to a single hub h, or introduce fresh h when there are none. Join h by a single edge to each e_i=1 terminal. Since S is pairwise nonadjacent with no common neighbors, this gives a simple graph. All unmerged degree-two sites become degree 3, and h has degree 2*#zeros+#ones>=3. Other degrees are unchanged. Its order is |Q|+1-#zeros<=N-1. Thus every assignment must produce a dyadic.

**Exact description**: for each unordered pair i,j, each actual simple Q path R between s_i and s_j, let p=|E(R)| and J be the set of other defect terminals occurring internally on R. For each a,b in {0,1} with p+a+b a dyadic, add the clause
```
 (e_i != a) OR (e_j != b) OR (OR over t in J of e_t=0).
```
Then the comparison is dyadic-free iff its assignment satisfies *all* these clauses. In particular the formula must be UNSAT in a least host with the stated order/separation/degree premises.

Proof: A dyadic cannot avoid h because the edges off h were not changed. A simple cycle through h uses two incident edges. Each is either a new unit spoke to an unmerged terminal or corresponds to an old edge incident with a merged terminal. If both correspond to edges of the same merged terminal, the cycle already exists in Q, impossible. Otherwise the two incident sides specify distinct terminals i,j; removing the hub and undoing spokes/identifications gives a simple Q path whose interior avoids all merged terminals (thus every member of J is assigned 1). Its length is p+e_i+e_j. Conversely any such Q path whose internal defect terminals are all unmerged closes to a simple cycle in the comparison by the two indicated spokes/identifications. Pairwise distance>=3 ensures simplicity even when both endpoints are identified (no duplicate incident edges and no path of length one or two between them). Therefore precisely the displayed conjunction of bad events needs to be forbidden, yielding the clauses. QED.

The path-support condition matters. For a fixed pair, fixed a,b, only inclusion-minimal masks J with this dyadic condition need be kept (the clause from a smaller J implies the larger-mask clause). Ignoring all J, and treating every path as if it internally avoided the merged set, gives a static 2-SAT **sufficient** avoidance test: hazard p=D forbids both zeros; p=D-1 forces equal e_i,e_j; p=D-2 forbids both ones. If this stronger 2-SAT has a solution, the original exact path-sensitive formula does too. Conversely an unsatisfiable stronger formula does not prove that the exact one is unsatisfiable.

Two simple particular comparisons: all-zero assignment implies an actual Q path between some pair of S of dyadic length avoiding every other S site. All-one assignment implies a Q path of length D-2 between some pair. For the single-suppression case k=1, Q has order N-1 and two defects; if q,v are distance>=3, direct identification or adding an edge (without a new hub vertex) still gives lower-order comparisons and forces respectively a simple q-v path of length D and one of length E-1 (possibly different dyadics). These are near-return constraints on actual smaller dyadic-free graphs, not an inference that exponents agree or that an added-edge repair is safe.

This gives a new finite obligation for the *genuine defect* case, instead of falsely using the 576 reductions as unconditional exclusions. The missing step is forcing sufficiently many separated safe wedges in the true minimum and exploiting the resulting UNSAT witness or physical clause structure. Interior-terminal masks allow exact finite testing beyond pairwise price lists.

## 4. Independent terminal-clause topology controls

TerminalDefectSATControl.js generated 1,000 finite simple dyadic-free path-based graphs with extra safe chords and 2..6 pairwise separated marked degree-two sites. Other vertex degrees need not satisfy the minimum-host premise; this tests exact topology and prices, not a counterexample search. Literal enumeration of simple paths generates the clauses, then independently builds and traverses each comparison graph through the hub.
20,216 binary assignments, 13,758 distinct clauses, 17,147 terminal-path tests, 558,570 cycle tests; exact formula and actual comparisons both found 19,122 hazards, no mismatches. 328 assignments would be falsely rejected by ignoring internal-terminal masks. 488 synthetic instances had some satisfying assignment, 512 none. This validates the exact formula and the need to retain support, not existence of an assignment in the least minimum-degree graph.

## 5. Computational frontier

Cubic width-six 19,360 -> 20,735 states; cursor 1,472 -> 1,808. Cut 3..6 counts 5 / 65 / 1,091 / 19,574; 551,543 pair tests, 2,048,405 pair cuts, 1,664,012 count rejects, 372,334 Hall rejects, 146,343 CSP nodes, 63,434 pair and 332 four-port conflict prunes, 35,238 accepted (1,375 new, 33,863 dominated); no empty state, time cap not closure. Reconstructed the full checkpoint for the wedge scan. General width-six unchanged at 53,221. None of the partial searches solves #64.

Files: WedgeSuppressionScan.js, WedgeSuppressionCertificates.json, WedgeSuppressionVerifier.js, WedgeRepairControl.js, TerminalDefectSATControl.js, Pass180Results.json, CubicCarvingSix20735.json. The scan is time-capped, so exact cursor may vary with replay speed; the saved physical certificate library is fixed.
