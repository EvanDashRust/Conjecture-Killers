# Pass 169 — opening the triangle-free carving-width-eight frontier

December 26, 2026 UTC. **Incomplete frontier, not a theorem for width eight.** The earlier independently audited triangle-free width-seven result remains intact; the unrestricted conjecture is open.

The port grammar of Pass 168 is extended to eight stubs with targets 3, 4, 8 and 16. Explicit eager permutation remaps at eight stubs would require over 30 million entries. We replace them with bounded on-demand remaps, numeric matching keys (four-bit partner labels, zero for unmatched), and direct subset enumeration. Histograms now use 16-bit counts, avoiding wraparound at eight stubs. Matching tables group compatible cross-stub masks before tracing. Convolutions use set bits, with bounded exact memoization only for target maximum 16.

**Symmetry reduction.** If a transposition fixes the normalized endpoint partition and the target-complement mask for every matching, it is a signature automorphism. Swaps generate full symmetric groups on interchangeable labels. A canonical search need retain only the first ordering in each twin orbit; selected subsets need only the number selected in each twin class, and CSP branches need only one currently unused twin in a class. This preserves signature-level joins, even when the representative's raw masks differ. No physical identification of distinct endpoints is allowed. The width-four control reproduced all 154 states, 522 accepted joins, and every ordered raw and signature hash; the original width-seven checkpoint restored all 1,594 states with the lazy canonicalizer.

**Four-cross pruning.** For any four assigned cross-stub pairs, each side has three ways to pair the four labels into two disjoint paths. Different matching partitions form one alternating cycle using the four joining edges. If the raw mask of one side intersects the other side's target-complement mask (offset four), the partial assignment cannot extend to a target-free join. The test considers all six unequal matching pairs. Equal partitions give two components and are not used for this test. This is in addition to the two-cross CSP screen, not a substitute for the full physical join.

## Measured frontier

| Stage | States | Fully expanded | Accepted joins during stage | Status |
|---|---:|---:|---:|---|
| Lazy remaps | 133 | 29 | 4,258 | Time cap |
| Twin CSP | 403 | 43 | 7,965 | Time cap |
| Numeric keys / grouped traces | 700 | 51 | 18,001 | Time cap |
| Four-cross CSP | 1,126 | 56 | 16,120 | Time cap |

Final stage: 286 state-pair visits, 1,213 pair-cut visits, 199 count and 474 Hall rejects, 448,028 CSP nodes, 1,091,158 pair-conflict prunes, 53,321 four-conflict prunes, 2,111 equivalent completed assignments, 16,120 accepted (426 new, 15,694 dominated); zero additional full-join cycle or duplicate rejections in that bounded stage. Cut sizes 3–8 have 1, 2, 6, 31, 176, 910 states. No empty profile was encountered in the examined prefix. Replays reconstructed every stored raw and signature hash through 700 states; the final 1,126-state checkpoint is supplied for further replay. The incomplete current row is conservatively repeated on resume.

## Reproducibility

- [TriangleFreeCarvingEightFrontier.js](TriangleFreeCarvingEightFrontier.js): standalone native-JS replay/continuation, no external dependencies.
- [TriangleFreeCarvingEight1126.json](TriangleFreeCarvingEight1126.json): derivation checkpoint and final-stage statistics.

Next: tighten terminal pair-cover invariants for cut eight, or use higher-cross partial-cycle screens and sparse join traces. Full closure and independent verification, not just a larger prefix, are needed for any width-eight conclusion. No Lean verification or general solution is claimed.
