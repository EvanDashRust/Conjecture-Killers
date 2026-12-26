# Pass 166 — complete general carving-width-five theorem

**Theorem (finite computational proof with independent full closure audit).** Every finite simple graph of minimum degree at least three admitting a carving tree of width at most five contains a cycle of length 4, 8, 16 or 32. Triangles are allowed. This is a bounded-decomposition theorem, not a solution of unrestricted Erdős #64 and not a Lean proof.

A carving tree is a subcubic tree with the graph's vertices at the leaves; each tree edge determines a cut and the width bounds the number of crossing edges. Root at a subdivided tree edge. Every leaf has degree between three and five. The proof uses the exact cut-port grammar of Pass 162, its target-complement quotient (Pass 163) and the terminal pair-cover invariant (Pass 164), refined by the incremental invariant update of Pass 165.

## Finite certificate

A profile records d<=5 labelled unjoined edge stubs, which stubs share a physical endpoint, and for every matching of an even subset the exact total-length mask of all vertex-disjoint simple path families realizing it, truncated through length 31. A length-zero turn represents a single physical vertex. Its target-complement signature at a matching of r pairs is C_r(S)={x>=2r: x+s belongs to {4,8,16,32} for some s in S}. Equal signatures may be identified, and a signature-subset representative with no merging of distinct original roots is a sound substitute. The proof of composition and substitution is given in Pass 163; path systems are physical, not mere arithmetic walks.

For cut sizes 3 and 4, the invariant lists minimal single-pair complement masks such that every pair of stubs contains a listed mask. At cut size 5 it lists minimal triples of pair complement masks, such that every three chosen stubs contain one of those triples up to permutation and componentwise inclusion. All representative states independently satisfy this invariant. A terminal five-stub state blocks every allowed join: a sibling of cut d=3/4 has at least two joining stubs and a sibling of cut d=5 has at least three, since the parent cut is at most five. For cut three/four, every relevant raw pair mask at the terminal state intersects every minimal sibling complement mask. For cut five, every selected triple of terminal pair masks is incompatible with every minimal sibling triple under any bijection of its unordered pairs. Thus two crossing edges and their two physical path segments force a target cycle in any join involving a terminal state. The precise terminal certificate is Pass 164. All **6,251** terminal profiles in the final bank pass it; the complete minimal cover antichains (4,11,588 elements) and all terminal IDs are independently recomputed from the bank.

## Primary completion

The 9,367-state checkpoint of Pass 165 has the safe fully unconditional prefix through row 1,918 and an active-pair cursor of 4,139. The continuation uses the strengthened signature count/Hall screens, the delta invariant-update rule, and the exact parent path-family composition. It reaches the end of the growing bank, no activated terminals, no uncovered complete graph, no time or state cap.

| Final primary bank | Count |
|---|---:|
| Total states | 10,238 |
| Three-/four-/five-stub states | 5 / 188 / 10,045 |
| Terminal | 6,251 |
| Active | 3,987 |
| Fully processed cursor | 10,238 |
| Last continuation active-pair visits | 3,570,758 |
| Last continuation count / Hall screens | 10,371,625 / 331,479 |
| Last continuation admitted labelled joins | 7,682 |
| Last continuation new states | 871 |
| Empty cut | none |

All 10,238 states restore from compact parent derivations with identical canonical signature **and raw representative** hashes.

## Independent closure audit on the *entire final active bank*

The final proof does not depend on trusting the several earlier continuation cursors and their changing covers. The separate audit reconstructs the exact path-family vectors of all 10,235 nonleaf states by independent alternating-stub tracing and literal length-list convolution, checks their recorded canonical permutations, verifies the target-complement signatures of every state and checks the three leaves. It then examines every unordered pair of the 3,987 final active states and every admissible cut-link count, independently from the primary scan history.

It computes necessary signature-count rejection with a bitset index by cut size, link count and minimum pair-length counts, counts admissible subset-set compatibility with an independently implemented breadth-first augmenting-path matching on unordered pairs, and traces every remaining labelled assembly with literal length lists. If an accepted profile is not an exact member of the final bank, it either has a checked active signature-subset representative with no root merging, or independently satisfies the final invariant's terminal test directly. It never treats a failed screen as proof of a target-free join. The resulting **complete** audit is:

| Audit statistic | Count |
|---|---:|
| Independent derivations | 10,235, plus 3 leaves |
| Unordered active state pairs | 7,950,078 |
| Admissible pair/cut sizes | 23,831,264 |
| Necessary count rejects | 22,456,266 |
| Necessary Hall rejects | 1,345,302 |
| Remaining labelled joins actually traced | 68,727 |
| Duplicate edge rejects among these | 274 |
| Target-cycle rejects among these | 5,122 |
| Accepted parent profiles | 63,331 |
| Exact stored profile | 51,262 |
| Covered by active state | 11,682 |
| Directly verified terminal (not necessarily stored) | 387 |
| Missing parent profiles | **0** |
| Target-free empty cuts | **0** |

All 3,987 active rows are independently checked; no deadline, state cap or missing result. This is an independently enumerated **closed cover**, not a proof extrapolated from a finite graph search up to some order.

## Why this proves the theorem

Assume a target-free graph has a width-five carving tree. Represent each rooted subtree inductively by a target-free state whose target-complement masks are subsets of that subtree's masks, with no merging of its distinct boundary vertices. Leaves have an exact state. When two children are joined, replacing them by their representative shores cannot introduce a target cycle, by compositional lifting and the endpoint condition. Every retained representative satisfies the pair invariant. Therefore neither child representative can be terminal: its join to the sibling would force a target cycle by the terminal certificate. Both are active, so their simple target-free join is one of the audited assignments. Its parent either has an exact stored representative, a dominated active representative, or is itself terminal under the checked invariant. In the terminal case it cannot be extended to a later parent, just as any stored terminal cannot. This covers all target-free parse possibilities and allows cuts of size one or two to fail rather than assuming them absent. At the root the parent has no stubs. Neither an active covered assignment nor a terminal assignment can complete a target-free empty-cut graph (and a terminal has five stubs, not zero). The independent audit contains no such completion. Contradiction.

Replay: `node GeneralCarvingWidthFiveAudit.js --checkpoint=WidthFiveFullTargets10238.json` restores all parents, recomputes the invariant and exhaustively audits the final active bank. `--continue --checkpoint=WidthFiveFullTargets9367.json` reproduces the primary final continuation using the strengthened signature-count screen. The result is for carving width at most five only; arbitrary-width graphs remain outside the proof.
