# Pass 178 — connected matching prices and their all-scale optimality

Dec 26, 2026 UTC. Erdős #64 remains open. No Lean certification.

## 1. Connected price inclusion (all powers, no cutoff)

A finite open simple fragment has labelled cut stubs; each stub is incident to a specified vertex. For a matching M on any nonempty even subset of stub labels, V_F(M) is the set of total INTERNAL edge lengths of actual pairwise vertex-disjoint simple paths realizing its pairs. A path of length zero is permitted when its two stubs have the same incident vertex. Paths in different pairs must still have disjoint vertex sets.

For a nonempty exterior matching N, define
```
L_F(N) = union V_F(M) over M on support(N)
         for which the alternating multigraph M + N is connected.
```
For one pair, the doubled matching edge counts as connected. The exterior price of a pair includes both cut edges and its actual outside path length.

**Lemma.** Let P and Q be finite open simple fragments with the same labelled stubs (after an explicit relabelling); all full degrees of Q are at least three, Q is internally dyadic-cycle-free, and the partition of stubs by common incident vertex in Q refines that in P. If L_Q(N) is a subset of L_P(N) for every nonempty exterior matching N, replacing P by Q in an actual simple dyadic-cycle-free graph yields a simple dyadic-cycle-free graph, preserving all exterior degrees and its at-most-one-defect property if the genuine defect is outside P. No cutoff on dyadic lengths is needed.

Proof: Refinement prevents a new duplicate cut edge: any pair with common incident vertex in Q already had common incident vertex in P; the two original cut edges were distinct. Q has the stated internal degrees. A new dyadic cycle could not be wholly inside Q or the unchanged exterior. Its maximal exterior subpaths and cut edges give a matching N of the stubs it uses, and its internal subpaths give M. They are individually vertex-disjoint in their respective regions, and M+N is one alternating circuit. Its length is sum of exterior prices plus a member of L_Q(N). The inclusion supplies a possibly DIFFERENT internal matching M' with the same total price and with M'+N connected. The paths are actual, pairwise vertex-disjoint inside P, and disjoint from the exterior. Hence they and the original exterior paths/cut edges give one simple cycle of the same length in the old graph, contradiction. The degree and simplicity assertions then follow. If (|V(Q)|, |E_internal(Q)|) is lexicographically smaller than the corresponding cost of P, an actual occurrence of P avoiding the genuine defect is impossible in a least one-defect counterexample. The statement also applies when there is no defect.

The previous per-matching raw inclusion V_Q(M) subset V_P(M) implies this criterion but is stronger than necessary. We now compare connected sums before testing subset; this retains exact absolute prices, not just target-complement masks.

## 2. Converse for unrestricted path exteriors

Suppose both P and Q are internally dyadic-free and ell belongs to L_Q(N) but not L_P(N), with r=|N|. There exists an exterior comprised solely of r disjoint paths (plus distinct pendant leaves at unused stubs) so that Q has a dyadic cycle, and P has none. Both completions are simple: give each used stub a distinct exterior endpoint. This is an arbitrary-exterior necessity theorem, NOT necessity under the additional condition that every exterior vertex have degree at least three.

Let L bound all internal family prices in both fragments and ell. Set q=2r+1 and positive integer weights a_1,...,a_r summing to q, with the first r-1 equal to 1. Take a power D>4q^2(2L+r+2). Assign the ith exterior pair total price x_i by rounding a_i(D-ell)/q down for i<r and using the remaining amount for i=r. Each x_i is at least 3, so build its path with x_i-2 edges and two cut edges. The used paths and unused pendant leaves are vertex-disjoint. The total exterior price is D-ell. The full matching N therefore realizes a D-cycle in Q, and any cycle in P using all these paths would have length D-ell+p for p in L_P(N); this cannot be a power of two, since p differs from ell and D>2L.

A crossing cycle using a nonempty proper subset S of the exterior paths has length sum_{i in S} x_i+p. Dividing by D differs from m/q, m=sum_{i in S} a_i, 0<m<q, by at most (2L+r)/D < 1/(4q^2). Because q is odd, m/q is not dyadic. Its distance from any 2^{-j} with 2^{-j} >= 1/(2q) is at least 1/(2q^2); from smaller powers it is at least 1/(2q); powers >=1 are also separated. Consequently no such proper-subset cycle can be dyadic. Cycles entirely inside P are excluded by hypothesis; exterior by itself is a forest. This proves the converse. Lengths in the argument may be chosen arbitrarily large subject to the same bound.

Thus the connected-price language (together with the separate simplicity check) captures exactly the universal all-scale cycle hazard for unrestricted path exteriors. To weaken it further for actual minimum-degree-three hosts requires exploiting the extra structure of those hosts, not merely finite target-complement saturation. The constructor control checks r=1..6, L=0..40, all ell=0..L, against every proper-subset price with every internal offset up to L: 5,166 cases, 2,715,594 proper-subset comparisons, 142,926 full comparisons, maximum D=65,536, no failures.

## 3. Physical finite replacement library

Ordered the existing 53,221 general carving-width-six physical representatives (maximum order 20) by (vertices, internal edges), loaded a packed dominance index keyed by connected-price masks, queried all equal-cost batches before inserting each batch, and checked the maps. The mask representation is exact for all internal families in these fragments: their total number of internal edges in a disjoint path family is at most n-1 <=19. This is an all-power result, not limited to the four targets used in generating the bank.

- 236 strict physical replacement certificates: 61 fewer vertices, 175 same order with fewer internal edges.
- 23 at cut five, 213 at cut six. 149 additional old representatives compared with Pass 177, all 149 require the connected-price test for the selected map.
- No old representatives have an internal high-high edge; none is entirely cubic.
- In particular old state 550 (9 vertices, 12 internal edges, five stubs) can be replaced by state 332 (9 vertices, 11 edges, same stub labelling). The exact physical graphs are in the library.
- Independent adjacency-only reconstruction: 446 distinct physical graphs, max order 19, 306,994 boundary path masks, 747,311 disjoint-family completions, 38,540 simple-cycle tests. It checks every matching, alternating connectivity independently from the packed index, degree, simplicity, relabelling, cost, finer partition, and the all-scale connected inclusion. All 236 pass.

Files: ConnectedFiniteReplacementCertificates.json; ConnectedFiniteReplacementVerifier.js (independently recalculates physical graph menus); ConnectedFiniteReplacementScan.js (source of finite indexed search and physical reconstruction); ConnectedPriceDistinguishingControl.js; Pass178Results.json. No unavoidable-occurrence theorem for these fragments has yet been proved.

## 4. Cubic-only carving-width-six frontier

Continued cubic-only target grammar (4,8,16,32) from 12,789 states/cursor 651 to 17,216 states/cursor 1,159, counts by cut 3..6 = 5/65/1,035/16,111. This stage visited 460,305 state pairs, 1,707,223 pair cuts, 1,449,053 count rejections, 247,740 Hall rejections, 150,197 CSP nodes, 56,965 two-path and 453 four-port conflict prunes; 36,120 accepted joins (4,427 new, 31,693 dominated), no empty state. Stopped at time cap, NOT closure. Restored all 17,216 states from their physical parent records with exact stored signature/raw-mask hash matches. Max representative order 32; restricted strict connected-price cost scan to the 16,631 representatives of order at most 31 and found zero internally cubic-to-cubic strict replacement pairs. This is a finite negative finding, not a theorem prohibiting cubic reduction in general. Relative to the existing small-cap atlas, tested 17,216 single, 161,110 isolated-pair, 413,320 adjacent-pair, 1,707,180 3-vertex-path, and 1,476,260 triangle caps; no target-free completion, eight survivors of the pair screen rejected by larger families.

Replay using CubicCarvingSix.js and CubicCarvingSix17216.json. General carving-width-six and unrestricted conjecture remain open. The next structural target is an unavoidable occurrence or a degree-preserving reduction in the genuine least one-defect host, not mere enumeration of more finite certificates.
