# Pass 168 — complete triangle-free carving-width-seven theorem

**Theorem (finite exact proof, independently fully audited).** Every finite simple triangle-free graph of minimum degree at least three with carving width at most seven contains a cycle of length 4, 8 or 16. Equivalently every such minimum-degree graph, when triangles are allowed, contains a cycle of length 3, 4, 8 or 16. This extends the triangle-free bounded carving-width-six result. It is not a proof of unrestricted Erdős #64 and not a Lean certification.

Use the direct port grammar, physical path-family matching masks, root nonmerge and the target-complement dominance quotient of Passes 162–163, now with cut width seven and targets {3,4,8,16}. A carving tree gives a binary partition of the vertex leaves; leaf degree is 3..7, and every intermediate cut has at most seven stubs. The exact physical matching grammar represents the lengths of disjoint inside paths, including zero-length turns between stubs of the same physical vertex. Lengths through 15 suffice. The complement signatures for an r-pair family include every possible outside contribution of at least 2r yielding a target length. Signature-subset substitution preserves the existence of a target in all future joins (even if its specific target length changes), and the endpoint-group condition prevents duplicate physical edges.

## Exact ordered-stub CSP

The earlier pair-set Hall screen is only a necessary condition: a bijection of selected stubs must induce a bijection of their unordered pairs compatible with the absence of a target through two crossing edges. Refine this with a complete vertex-assignment search. Select a subset of a stubs on each side. Sort both endpoint groups to choose the free label convention, then assign the A stubs to distinct B stubs, using a most-restricted-unassigned-variable order. With each new assignment enforce all already assigned pair restrictions: no two physically coincident pairs (which would duplicate a crossing edge), and no target from two connecting edges and the two respective physical inside paths. Backtrack exactly if a domain becomes empty. On success generate the full permuted B profile and perform the complete grammar join to check cycles crossing four/six edges and compute parent masks. Deduplicate equivalent full labelled profiles by the exact target-signature vector and endpoint partition. This is a complete search over permissible assignments, not a guess from the unordered-pair Hall screen. The width-four control reproduces all 154 established cover state keys and 522 accepted joins under the refined canonical convention.

The subset-CSP and bounded variant cache avoid explicitly storing every permutation of B. The first width-seven prefix used the prior labelled variant scan, then the two continuations used this exact CSP. The final raw representative and quotient-key hashes are independently restored for every state.

## Primary closure

| Stage | States | Expanded cursor | Pair visits in stage |
|---|---:|---:|---:|
| Initial bounded cache prefix | 723 | 77 | 3,011 |
| CSP continuation | 1,580 | 892 | 395,282 |
| CSP final | **1,594** | **1,594** | 872,937 |

The closed bank has 1 three-stub profile, 2 four-stub, 7 five-stub, 88 six-stub and 1,496 seven-stub. No target-free empty-cut state. The last continuation added 14 states; the exact CSP visited 20,514 recursive nodes, made 20,923 local pair-conflict prunes and deduplicated 1,123 equivalent assignments. It examined 1,873 pair-compatible labelled joins, 154 with larger-crossing target cycles and 1,719 accepted (1,705 covered by prior signatures).

## Full independent replay

The final bank is checked afresh without relying on the previous continuation cursors. A separate literal alternating-path tracer reconstructs all 1,589 non-leaf derivations, comparing their exact raw length masks and all target-complement signatures, and verifies the five leaves. A separate bitset count screen computes subset minima, a breadth-first augmenting-path matcher checks pair Hall feasibility, and fixed-order stub assignment (rather than the primary MRV) enumerates all compatible leaf permutations. The independent tracer directly convolves literal length lists, truncated through 15; it checks every accepted parent's actual dominance mapping (all matching signatures included and no root merge).

| Independent closure statistic | Count |
|---|---:|
| States | 1,594 |
| Unordered state pairs | 1,271,215 |
| Pair/cut sizes | 5,068,133 |
| Count rejected | 4,961,290 |
| Remaining all-Hall rejected | 98,325 |
| Ordered pair-compatible joins actually traced | 45,801 |
| Larger-crossing target rejects | 8,229 |
| Accepted, every one with a checked covering state | 37,572 |
| Missing parent profiles | **0** |
| Target-free empty cut | **0** |

All 1,594 rows complete, no time/state cap. An initial borrowed independent verifier omitted the target-max truncation in its literal sum; it reported a raw length-mask mismatch at state 730. Correcting the independent literal convolution to truncate at 15, which is the stated grammar (and primary execution), restores all raw-mask comparisons and gives the complete independent audit above. No state or primary result was changed.

## Conclusion

If a finite target-free graph had a width-seven carving tree, induction on its rooted binary parse would yield a stored representative for every subtree, with target-complement signatures included in its actual inside path menus and no merging of original distinct cut endpoints. Leaves are covered, every simple target-free binary join is covered, and dominance is compositional. At the root there are no cut stubs, but the complete closure audit excludes a target-free empty-cut state. This proves the theorem. It does not assert that an unrestricted minimum counterexample has such a carving tree.

Replay: `node TriangleFreeCarvingSevenAudit.js --checkpoint=TriangleFreeCarvingSeven1594.json` restores all raw and quotient hashes, then exhaustively performs the independent audit. The same source can construct a bank with `--construct --cap=4000 --time=180000` (resume a compatible checkpoint with `--resume=FILE`). All parent derivations are in the checked compact checkpoint. The unrestricted conjecture remains open.
