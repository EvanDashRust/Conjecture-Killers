# Pass 148 — Triangle-free pathwidth six: complete exact closure and independent physical audit

**New finite-subclass theorem, not an unrestricted proof of Erdős #64.** The existing repository contains all-degree treewidth-four and pathwidth-five certificates, and separate carving-width results (including wider triangle-free marked-edge statements). The pathwidth parameter here is the usual maximum bag size minus one, not carving width.

**Theorem.** Every nonempty finite simple triangle-free graph of minimum degree at least three and pathwidth at most six contains a physical simple cycle of length 4, 8 or 16. There is no maximum-degree assumption in this statement. The exact arbitrary-degree profile closure and a separate full physical representative audit were completed in native integer arithmetic. No Lean replay is claimed.

## 1. Delayed-edge pathwidth states

Use seven boundary slots (bag size seven). In a path decomposition, defer adding each actual edge to the forget operation of the endpoint forgotten first; the other endpoint is still in the bag. A state therefore has no edges entirely inside the bag. Introduced but as yet isolated vertices can be represented by indistinguishable empty slots. When forgetting slot x, add the star from x to its actual remaining bag neighbors. Then forget x and put an isolated placeholder in that slot. This covers every allowed path decomposition: any introduce steps between forgets can be accommodated in the free slots, and the slots of isolated vertices may be permuted until the first edge is added. Forgetting enforces that x now has degree at least three. A vertex of degree >=3 may remain in the bag for more future edges; the all-degree enumeration never imposes a maximum-degree condition.

Store the degrees of bag vertices clipped at three (only the lower bound matters). Also store every positive-length system of mutually vertex-disjoint simple paths with distinct terminal boundary labels, recording:
- the matching of terminal labels;
- the other boundary labels used as interior vertices of these paths;
- the exact possible TOTAL length of the path system, through 15.

With seven slots, the nonempty matching shapes (including interior masks) of one, two, and three pairs number 672,840,210, respectively, for a total of 1,722. Lengths use integer bit masks. Degree zero means isolated, because graph edges are ordinary and positive length. Exact masks do not approximate interval hulls or conflate disjoint families with independently chosen paths.

A length larger than 15 cannot be needed in the restriction of a target cycle or of a future recorded path family, because every further added edge has positive length and the largest target is 16. For a new edge u--v, an internal forbidden simple cycle is detected exactly by the old single-turn records between u and v of length 2,3,7,15, accounting for triangles and the three dyadic targets.

## 2. Exact transition and closure

For each new star edge individually, retain old path families; alternatively select that edge as a new component, attach it to an existing endpoint, or join endpoints of two different existing paths. Its endpoints cannot be interior boundary vertices of an existing path. If it would close a path into a cycle, that is separately tested as above; no cycle components are retained in a path-family witness. The new path family has its exact terminal pairing, updated interior occupancy mask and total length increased by one. Conversely, removing the new edge from an actual resulting linear forest produces precisely one of these old path families and free endpoint configurations. A path split by deleting the edge can increase the number of nontrivial paths by one, but the two extra endpoints are boundary labels, so the resulting matching is among the same shape universe. Empty remnants need not be represented. The length cutoff is closed under these operations. Thus this is an exact transition, not a pair-only approximation.

After the star, forget x: drop records having x as a terminal, and remove its bit from internal occupancy of other records. Witnesses are still physically vertex-disjoint throughout the actual forgotten graph. Any family of surviving paths was already a separate record; there is no need to recover it from a dropped larger family. Degrees update with clipping. The complete graph test detects any nonempty state whose active degrees are all at least three (zero slots are empty). Equivalently a finished counterexample eventually returns to an empty bag by forgetting all actual vertices.

Enumerate every possible selected slot x and every star compatible with the clipped degree rule, up to literal symmetry among degree-zero slots. Canonicalize solely by exact permutation of the active bag labels: invariant refinement of local role counts and pair-path masks separates classes, then try every permutation within each remaining class and minimize the full state record. Hashing, numerical windows, dominance, and physical order cutoffs are NOT used to reject states. Identifying a previously seen exact state is sound because future transitions depend only on these records.

The **all-degree triangle-free width-six closure** fixes at exactly:
- 1,851 states, all expanded;
- 731,630 candidate star operations, 7,249 accepted operations, no completed graph;
- 6,170 distinct state-to-state transition edges; the transition digraph is acyclic, with all 1,851 states in its topological order;
- maximum number of forget operations along any derivation 18, and maximum physical order of the nonisolated actual partial graph 24.

Since the initial empty state is present, every legal star/forget operation from every retained state is examined, all survivors are in the bank, and there is no complete min-degree-three graph in the bank, induction along a path decomposition proves the theorem for **all finite orders**, not only orders <=24.

The acyclicity gives a related bound: a triangle-free C4/C8/C16-free physical graph admitting a width-six path decomposition whose final bag contains all sites exempted from the minimum-degree-three condition has at most 25 sites, provided all non-boundary sites have degree at least three in that graph. Indeed delay even edges internal to the final bag, so the body is an accepted partial graph. Each already forgotten site corresponds to one of at most 18 steps; there are at most seven final bag sites, including any isolated placeholders needed for the actual terminal labels. This rooted statement does not imply that prescribed arbitrary terminal vertices can always occupy a final bag of the same width.

## 3. Independent literal physical verification of the ENTIRE closure

For every one of the 1,851 reachable states, reconstruct a concrete physical representative by following its stored parent star/forget transitions and slot relabelings from the empty graph. The separate verifier does not use the automaton's shape-union transition or its canonical refinement.

- Enumerate actual simple physical paths of length <=15 between every pair of distinct real bag sites by vertex masks.
- Combine these into all physically vertex-disjoint path systems and compute their terminal pairs, actual interior boundary bits and total length masks.
- Compare the resulting complete profile against the saved state (259,827 profile records across the 1,851 states).
- Independently index the verified states by necessary invariants of the data and test membership by exact degree-respecting label bijections.
- For every physical representative, enumerate all 731,630 candidate stars using only the isolated-slot symmetry and degree condition. Reject a new forbidden simple cycle by literal old-path DFS records: either one new star edge plus an old path between its endpoints, or two new star edges plus an old path between their other endpoints avoiding the star center. These are exhaustive because any simple cycle uses at most two spokes of a star. For every accepted star, materialize the new edges, physically forget x from the bag but not the graph, independently enumerate its complete path-system profile, and verify membership under a label bijection. Check that no accepted operation completes a nonempty graph of minimum degree at least three.

The independent audit reproduced **all 731,630 candidates, all 7,249 survivors, and exact closure membership for every survivor**, with 1,851 independently indexed state buckets. No profile disagreement, missing successor or complete graph. Thus the replay is not merely one implementation reporting a fixed point; the physical representatives and the entire transition closure have been independently audited. Finite-order and acyclicity counts use the primary transition digraph; closure membership and degree/cycle acceptance are checked again by the literal verifier.

## 4. Replay and scope controls

- [PathwidthSixProfiles.js](PathwidthSixProfiles.js), exact all-degree state generator and acyclicity measurement.
- [PathwidthSixLiteralAudit.js](PathwidthSixLiteralAudit.js), independent physical audit.
- [PathwidthSixCubicProfiles.js](PathwidthSixCubicProfiles.js), cubic/limited-defect variant.
- [PathwidthSixResults.json](PathwidthSixResults.json), complete counts and scope-separated partial searches.

Reproduce the theorem and full audit with Node.js (modern BigInt support, no third-party dependencies):
```
node PathwidthSixProfiles.js 7 16 --audit-all > pw6-closure.json
node PathwidthSixLiteralAudit.js pw6-closure.json
```
The default triangle-free mode excludes C3 as well as C4/C8/C16. The generated full representative/profile file is about 8.9 MB, generated deterministically by the replay rather than committing the large intermediate JSON. stdout is the result JSON; progress is stderr. A time- or state-capped run reports that status explicitly and is not a closure theorem.

The separate cubic triangle-free check has 1,555 states, 135,172 candidate stars, 5,976 accepted transitions, and an acyclic 5,220-edge transition graph, also with maximum physical partial order24. An independent literal profile/cycle audit of 67 sampled states (including deepest) found zero mismatches. The cubic including-triangles width-six search with targets C4/C8/C16 reached 92,471 states, expanded 69,700, no winner, but stopped at its time cap; no closure is claimed. The cubic triangle-free one-degree-two-defect variant also stopped at its cap (41,649 states, 24,000 expanded, no winner); no defect theorem follows. These incomplete runs are not used in the width-six triangle-free proof.

The earlier all-degree pathwidth-five result is broader in its treatment of triangles; this theorem increases the width by one only in the triangle-free case. Carving-width and pathwidth are distinct parameters. The result does not establish a pathwidth bound for a true unrestricted counterexample, nor cover triangles, marked-edge avoidance, or arbitrary two-defect bodies. It provides a stronger exact bounded-width component and a finite-order bound on the stated rooted partial graphs. Erdős #64 remains open.
