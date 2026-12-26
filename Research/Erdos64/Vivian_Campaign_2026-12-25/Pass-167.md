# Pass 167 — exact histogram/backtracking dominance index and general width-six continuation

The preceding general carving-width-five result remains established. General carving width six with triangles is open, as is unrestricted Erdős #64. This pass improves storage and dominance testing in the larger cut grammar.

## Exact state-level dominance index

Instead of storing every permuted boundary signature in a separate posting index, store one canonical state with:
1. for each matching cardinality and each target-complement bit, the number of its matching masks containing that bit;
2. for each stub and each bit, the number of incident single-pair masks containing the bit;
3. physical endpoint-group sizes and total signature weight.

If a state Q dominates P under some stub bijection (Q signature masks included, no merging distinct P endpoints), every cardinality/bit count of Q is at most the corresponding count of P. These counts are invariant under relabeling, so postings on a restrictive count dimension can filter candidates. For a Q-stub mapped to P-stub, the endpoint-group size of Q is at most that of P, and every incident single-pair bit count in Q is at most its counterpart in P. These are necessary domain filters. Backtrack on the unassigned Q stub with the fewest feasible P images. Enforce already assigned pair-mask subsets and root nonmerge; whenever all stubs of a multiple-path matching are assigned, check the corresponding complete target-signature mask inclusion. A complete bijection is therefore an exact dominance witness. No candidate is rejected merely because of a heuristic similarity score.

Width-four control: the exact 154 previously verified signature state keys are unchanged under the state-index control (after the tested refined canonical convention). Only 154 index entries instead of 2,004 labelled variant entries; 246 candidate map searches, 1,119 backtrack nodes. New seeded check of 800 positive/negative mapping instances drawn from the general width-six prefix compares the state-level query to exhaustive stub-permutation subset tests, and directly checks every returned mapping: 417 positive,383 negative, zero disagreements.

## Refined canonization and reproduced continuation

The color-refinement convention from Pass 166 rebases the 2,501-state old general width-six checkpoint through actual recorded parent derivations; child permutations are remapped, and each new quotient key agrees with canonizing the corresponding old state. It needs only 37,480 candidate permutations across 5,002 calls versus 3,064,140 full permutations. Because the target-signature quotient is compositional, replacing a physical raw representative by an equivalent reordered representative preserves all earlier pair coverage. Resume the exact safe expanded index 66.

General carving width six, full target set {4,8,16,32}: the new continuation reaches **10,001 states**, 141 fully expanded rows, stopping on the state cap. Cut counts: 6 three-stub,114 four-stub,915 five-stub,8,966 six-stub states. In the continuation 7,879 pair visits, 27,244 pair-cut sizes, 11,292 count rejects, 8,963 all-Hall rejects, 142,270 labelled compositions (10,409 duplicate,97,341 target-cycle,34,520 accepted), 7,500 new and 27,020 dominated. Index: 10,001 entries rather than hundreds of thousands of permutations, 42,092 candidate bijection checks, 156,422 search nodes. No target-free empty cut. No closure theorem yet.

The first run reached exactly these counts; a later, separate high-memory exploratory run was interrupted by runtime replacement. This checkpoint was regenerated from the published initial bank and reproduces the full counts exactly. All 10,001 fresh refined-key and raw representative hashes were restored independently and matched.

Additional exploratory controls on that 10,001-state bank found 466 dominated states replaceable by 9,535 retained profiles, with all 466 returned mappings checked literally. Pair/triplet invariant minima for cuts 3,4,5,6 were 4,8,215,323; 487 terminal candidates before pruning, 485 after pruning. This was not a completed invariant closure; the terminal-closure attempt was interrupted before producing a result. The next run can recompute this optional prune/invariant on the preserved checkpoint.

## Deficit-budget explorations (incomplete)

A separate partial experiment asks whether a triangle-free subcubic graph of carving width at most six, internal degree positive, and total degree deficit at most four (or two/one), necessarily has C4/C8/C16, without assuming co-bag deficient vertices. Add to each grammar state the sum of leaf deficits max(0,3-leaf degree) and size class min(3,vertex count). In a join add deficits and cap size at three. Empty-cut profiles of order at most two are harmless; any empty-cut target-free profile with size class three would be a real obstruction to the *stronger deficit claim*, not to original #64. A valid dominance replacement can have no greater deficit and no smaller size class, with the usual full signature subset and endpoint refinement. The tested cut width is six, leaf degrees 1..3. These uncheckpointed prefixes were stopped at caps, and later runtime replacement lost their state arrays; no proof or counterexample is claimed.

- Deficit budget four, exact-deficit/size buckets: 3,001 states,174 expanded, one harmless complete K2 (deficit four), no nontrivial empty cut.
- Budget two, dominance across no-greater deficit/no-smaller size: 5,001 states,130 expanded, zero nontrivial empty cuts.
- Budget one: 3,001 states,473 expanded, zero nontrivial empty cuts. This legacy run included one unused degree-one leaf of deficit two; no join using it was admissible. A future run should omit leaves outside the budget.

Replay for the **main general width-six** prefix: `node GeneralCarvingSixStateIndex.js --resume=GeneralCarvingSixRefined10001.json --restore-only` validates the new hashes, `--audit-index` adds the 800 exhaustive mapping controls, or resume with explicit cap/time. `--rebase=GeneralCarvingSix2501.json` restores the old convention, replays and remaps every parent, and resumes in the refined convention. The bounded general width-six case and unrestricted Erdős #64 remain open.
