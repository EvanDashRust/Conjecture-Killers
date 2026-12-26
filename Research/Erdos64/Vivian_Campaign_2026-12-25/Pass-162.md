# Pass 162 — complete general carving-width-four theorem by port grammar

**Theorem.** Every finite simple graph of minimum degree at least three, with carving width at most four, contains a cycle of length 4, 8, 16 or 32. Triangles are allowed. This is a bounded-decomposition result, not an unrestricted proof and not a Lean certification.

A carving tree is a subcubic tree whose leaves correspond to graph vertices and whose width is the largest number of graph edges crossing a cut defined by a tree edge. Root at a subdivided edge. Each leaf vertex has degree three or four. Each binary node joins two disjoint partial graphs along a subset of their cut stubs; a cut stub is a placeholder for an as-yet unconnected graph edge incident at a boundary vertex.

## Complete finite state

A profile has d<=4 labelled stubs, their physical endpoint equivalence groups, and one unsigned length mask for each matching of an even subset of these stubs (include the empty matching). A mask records exactly the total edge lengths of vertex-disjoint simple paths in the partial graph realizing that matching. For two stubs at the same endpoint, a zero-length path occupies the endpoint; disjointness of paths prohibits using that endpoint twice. All lengths are truncated at 31 (a path family sum of at least 32 cannot be used in a later target of at most 32 that traverses at least one additional edge). The unfinished graph has no target cycle. Leaf profiles have all stubs in a single group, single-pair masks equal to the length-zero bit, larger path-family masks zero, and empty mask 1.

## Exact binary composition

For children with d,e stubs, connect a<=min(d,e) selected stubs by a matching, with d+e-2a<=4. Reject duplicate physical edges using endpoint equivalence groups. Label the a connecting stubs first in each child and the unjoined stubs last. It is sufficient to choose these groups sorted on the first child, order the corresponding matched stubs arbitrarily on the second, and sort its remaining stubs; group relabeling is free. The scan tries all distinct labelled profiles so obtained.

Enumerate each local matching from the two child profiles, using precisely the same subset of the a connecting stubs on both sides. Its abstract edges, together with the selected connecting edges, form a union of alternating paths or cycles. A single closed connected component, with no external endpoints, gives a possible simple cycle in the parent: sum the two local total lengths plus the number of connecting edges and test 4,8,16,32. If a target occurs, reject the composition. Existence is exact since the child path families are physical vertex-disjoint, the children are disjoint and the connecting edges are simple. Conversely every physical cycle crossing the seam restricts to such matchings. For a parent path-family mask, retain only unions of paths with the specified external pairing and no closed component; convolve the two child masks and shift by the number of connecting edges, truncated to lengths at most 31. This is exact, including zero-length turns and repeated endpoints. Pairings with no paths give the empty mask. Canonicalize the parent mask vector and endpoint groups over all stub permutations.

## Complete closure and independent replay

Start with the degree-three and degree-four leaf profiles. Enumerate every unordered pair of discovered states, every permissible connection size (including zero), and every distinct permitted labelling. Any newly generated target-free nonempty-cut profile is queued; a target-free empty-cut profile would complete a counterexample of this carving width. The exact closure terminates:

| Statistic | Exact |
|---|---:|
| States | 217 (7 three-stub, 210 four-stub) |
| Unordered pairs | 23,653 |
| Labelled joins | 1,807,339 |
| Duplicate-edge rejects | 811 |
| Target-cycle rejects | 1,805,910 |
| Accepted joins | 618 |
| New states after two leaves | 215 |
| Target-free empty cuts | 0 |

Independent replay uses a separate lexicographic permutation generator, independent alternating-path tracing of abstract stubs, direct literal length lists for cycle detection and convolution. It checks all 215 recorded derivations and all 23,653 pairs, reproduces every count, and finds zero missing accepted states and zero target-free empty cuts. Every graph of carving width at most four admits the binary parse described above, so a hypothetical counterexample would generate an empty-cut profile in the closed bank. It does not. This proves the theorem.

## Independent dominance cover

A profile Q may substitute for P with the same stub count if it does not merge distinct P endpoints and *all* its matching masks are subsets of P's masks, after a stub permutation. Substituting Q's target-free realizing shore preserves simplicity and required degrees when reattaching the external stubs. Every cycle using a replacement lifts via its selected path-system masks to the original, so a target-free parse remains target-free after substitution. The same applies to parent path families, hence this is a transitive compositional cover.

Retaining a new state only when no previously stored labelled profile covers it yields a second complete proof with 159 retained states (5 three-stub,154 four-stub),12,720 pairs,1,031,240 labelled joins,619 duplicate and1,030,094 cycle rejects,527 accepted joins. Independent replay verifies that all 527 accepted parents are covered, and that every leaf is covered; no complete target-free state. This is independent of the treewidth-four state bank.

## Open width-five frontier

The generic exact grammar remains usable at larger widths; it enumerates all matchings of even subsets through the requested cut size. Three bounded attempts at width five stopped explicitly at state caps, not after closure:
- exact targets 4,8,16,32: 5,001 states,252 expansions;
- dominance targets 4,8,16,32: 2,001 states,111 expansions;
- dominance targets 4,8,16 (more demanding short-target test): 3,001 states,218 expansions.

No target-free completed graph was found in those incomplete prefixes; no width-five theorem follows. Compact parent checkpoints of all three runs, with per-state hashes, are retained to resume or audit. Higher widths and unrestricted Erdős #64 remain open.

Replay `node GeneralCarvingPortGrammar.js` for both width-four closures and complete independent checks. To run a bounded larger scan use e.g. `node GeneralCarvingPortGrammar.js --k=5 --targets=4,8,16,32 --cap=5000 --time=120000 --exact --compact`; use `--dominant` instead of `--exact` for a subset-cover scan. Validate a compact saved checkpoint with `--restore=FILE` (restores derivations and hashes; not an automatic resumer). The source uses no external dependencies beyond Node's file reader.
