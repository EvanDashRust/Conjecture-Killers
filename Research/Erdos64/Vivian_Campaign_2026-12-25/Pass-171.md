# Pass 171 — exact bitset dominance and edge-minimal controls

December 26, 2026 UTC. **Two finite-method improvements; no general width-six closure or unrestricted solution.**

## Orthant threshold bitset cover index

For a saturated context profile with \(d\) stubs, the old cover index used histograms \(H_{r,\ell}\) counting size-\(r\) matchings whose saturated mask contains bit \(\ell\). Relabelled signature inclusion requires coordinatewise histogram inequality, plus the replacement has at least as many distinct root vertices. The old index selected one histogram posting list and then scanned it. The new exact necessary-condition filter stores a bitset for every count threshold, \(B_{r,\ell,t}=\{q:H_{r,\ell}(q)\le t\}\), and a root-count threshold bitset. Intersect all the required bitsets before performing the same explicit candidate relabelling search. Counts at the maximum possible value impose no restriction. Bitsets are updated on insertion, and only nonzero words of the smallest selected bitset are traversed. The index never accepts a candidate without the full endpoint-partition and mask-inclusion test. Thus it changes search cost, not the dominance theorem. Capacity overflow is explicit.

On the 19,940 currently live states from the 21,001-state bank, 2,400 deterministic self-excluded cover queries gave the same existence answer, including all eight positives, and every returned bitset-index witness independently satisfied inclusion. Old: 4,552,512 postings, 44,246 exact map searches, 5.53 s query time; new: 46,664 postings, 44,264 exact map searches, 2.45 s query time. Build time rose from 3.69 to 6.30 s. These are measured times in this run, not universal speed claims. The width-four control recovered exactly the same 151-state parent checkpoint as Pass 170.

## General width-six frontier

Refreshed retirement against the previously live bank only, so no prior retired state is revived. Found 66 additional explicit cover maps (8 cut-five, 58 cut-six), all chains reach a still-live representative. Total retired: 1,127. The preexisting 1,061 retirements remain valid by transitivity, and their evidence is retained. Previously expanded pairs remain covered; future work need only expand pairs of still-live representatives.

Resumed from 21,001 states / cursor 285. Final **29,001 states / cursor 360**, cut sizes 3/4/5/6: 6, 151, 2,910, 25,934. Stage: 24,330 pairs, 84,208 pair-cuts; 40,140 count and 33,984 Hall rejects; 195,626 CSP nodes, 125,471 pair-conflict and 464 four-conflict prunes, 1,521 equivalent assignments; 43,261 accepted, **8,000 new**, 35,261 dominated, 228 retired-pair skips. Index 31,344 queries, 898,234 explicit candidate maps (no post-filter histogram rejection needed). No empty state, stopped at state cap, not closure. Reconstructed all 29,001 raw/signature hashes (16,001 original and 13,000 appended), verified all 1,140 cover maps from both retirement scans and all 1,127 retirement chains. The recorded physical representative orders range from one to 19 vertices (14,807 below 16; 14,194 between 16 and 19), so adding a length-64 target would not exclude any current physical representative internally. It could affect future states and exterior complements, but is not a demonstrated immediate compression here.

## Edge-minimal reduction

Any counterexample of carving-width at most \(k\) has a spanning edge-minimal subgraph with minimum degree three and no target cycle, obtained by deleting edges whose endpoints both have degree at least four until none remain. Carving width cannot increase under edge deletion (each existing cut size can only decrease). Thus in the restricted class vertices of degree greater than three form an independent set. This is a legitimate reduction for proving bounded-width results.

Track a high-degree bit on every boundary stub (all stubs of a leaf of degree greater than three carry the bit; degree-three leaves carry zero). Every join rejects a high-high crossing edge, and the remaining boundary bits are inherited. A contextual cover may not replace a low endpoint by a high endpoint; relabelled replacement must have a subset of high bits, in addition to the previous endpoint-partition and saturated mask tests. Hence valid replacement never creates a high-high boundary edge, and the restricted class is preserved. High bits depend on actual full degree including stubs, not the current internal degree. The new grammar remains sound under the previous completed-graph argument.

Independent width-four control: 151 states, 149 parent derivations + two leaves; 20,312 masks and 2,050,679 explicit tuple checks; 921,688 literal variant joins, 467 duplicate rejects, 916,662 target-cycle rejects, 4,051 high-high rejects, all 508 accepted covered, zero missing or empty. General width six, from scratch, stopped at 12,001 states / cursor 155; all 12,001 parent hashes restored. 59,709 accepted joins, 16,446 high-edge assignment prunes, 4,386 four-conflict prunes. An otherwise identical unrestricted from-scratch control reached 12,001 / cursor 156, 64,670 accepted. The edge-minimal restriction reduces explored joins, but at this small prefix has **not** demonstrated a meaningful reduction in overall state count. Both controls incomplete; no width-six conclusion.

## Replay and checkpoint

- [BitsetCarvingSix.js](BitsetCarvingSix.js), default replays 29,001 states and retirement maps; --benchmark reruns the 2,400-query comparison; --refresh recomputes the 66 new retirements; --continue seconds cap resumes bounded search; --fresh repeats unrestricted control.
- [GeneralCarvingSixBitset29001.json](GeneralCarvingSixBitset29001.json), mixed parent deltas using unchanged [original 16,001-state bank](GeneralCarvingSixCSP16001.json).
- [GeneralCarvingSixRetirementRefresh.json](GeneralCarvingSixRetirementRefresh.json) exact new maps, cumulative retirement IDs.
- [EdgeMinimalCarvingSix.js](EdgeMinimalCarvingSix.js) default replays the restricted bank; --control performs the small independent audit; --continue seconds cap resumes restricted search.
- [EdgeMinimalCarvingSix12001.json](EdgeMinimalCarvingSix12001.json), [GeneralCarvingSixSaturatedFresh12001.json](GeneralCarvingSixSaturatedFresh12001.json), [Pass171Results.json](Pass171Results.json).

No Lean verification or unrestricted proof claimed. Prioritize the general width-six bitset continuation and investigate a stronger structural pruning rule rather than assuming the edge-minimal restriction alone resolves the growth.
