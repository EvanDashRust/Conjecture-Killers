# Pass 155 addendum — complete independent join-coverage and literal orbit verification

The full triangle-free treewidth-six state closure now has a separate independent join-coverage verifier complementary to the full literal representative, star and accepted-reduced-labeling audits.

## 1. Independent group and label enumeration

For each of the 6,174 physically verified canonical state profiles, independently enumerate all degree- and exact path-mask-preserving permutations. Find generators by repeatedly adjoining a new permutation and expanding its generated group. The resulting groups have 14,739 automorphisms in aggregate (including 5,040 for the empty state) and at most six chosen generators. This procedure does not use the primary stabilizer-orbit lexicographic pruning.

For each unordered nonempty state pair, use the exact pair-count pigeonhole rejection from Pass 154 (recomputed from the verified single-path masks). For every remaining pair, independently enumerate relative label bijections with the necessary physical single-turn condition: one path avoiding other boundary sites can form a cycle with any opposite path. The first range uses all label assignments satisfying that condition; subsequent ranges additionally quotient the indistinguishable isolated slots. No active-label orbit minima or primary propagation algorithm are used. At a complete labeling, enumerate its entire double orbit by BFS under the two independently computed automorphism generator sets, marking every encountered labeling. Check one representative of every such orbit by **literal physical graph gluing and direct simple-cycle DFS**. A rejected physical join exhibits a forbidden cycle. For an accepted one, directly compute the complete mutually vertex-disjoint path-system profile and check exact membership up to a degree-respecting label permutation among the primary closure successors for that same input state pair. This membership test does not use the primary canonical minimizer.

Since the exact cycle prefilters exclude only incompatible labelings, all generator actions preserve profiles and the complete join result, and every surviving orbit is visited, this verifies both join-coverage and exact closure membership independently of the primary orbit-pruning implementation.

## 2. Complete census

All **19,056,051** unordered nonempty pairs were checked. The independent count screen rejected **18,609,217**, exactly matching the primary count. The remaining pairs were enumerated to completion. The three ranges:
- 1–1999: 4,234 distinct double orbits, 2,892 physically accepted, 1,342 rejected; 1,326,266 exact accepted records.
- 2000–3999: 1,699 orbits, 1,278 accepted, 421 rejected; 565,649 records.
- 4000–6173: 446 orbits, 407 accepted, 39 rejected; 140,452 records.

Total **6,379 distinct double orbits**, **4,577 accepted**, **1,802 rejected**, **2,032,367 exact accepted-join records**, with all accepted joins matching a primary state-pair successor. No mismatch, missing successor, or completed graph. Maximum physical join representative order 23.

The primary two-stabilizer filtering intentionally guarantees at least one representative per double orbit, not exactly one; it can keep multiple local minima. Thus its 6,845 reduced candidate labelings and 4,934 accepted reduced labelings are not distinct double-orbit counts. The explicit independent orbit BFS explains the difference. All 4,934 primary accepted labelings were physically verified separately, and this independent enumeration now verifies all actual join orbits' coverage and outcomes. No additional mathematical assumption of unique lex-minimal labeling is used.

## 3. Result and replay

Together with the earlier independent direct audit of all 6,174 state representatives, all 2,548,613 candidate stars and all accepted star and join profiles, this is a complete independent physical closure verification of the triangle-free arbitrary-degree treewidth-six theorem. It does not establish closure for triangle-containing graphs, treewidth seven, or the unrestricted conjecture. No Lean certification asserted.

Replay:
```
node TriangleFreeTreewidthSixComplete.js > tw6-complete.json
node TriangleFreeTreewidthSixIndependentJoinAudit.js tw6-complete.json 1 2000
node TriangleFreeTreewidthSixIndependentJoinAudit.js tw6-complete.json 2000 4000
node TriangleFreeTreewidthSixIndependentJoinAudit.js tw6-complete.json 4000 6174
```
The replay consistently uses isolated-slot symmetry for all ranges; the first executed range enumerated those labels too, yielding the same orbit coverage but more raw assignments. [Exact results](TriangleFreeTreewidthSixIndependentJoinAuditResults.json).
