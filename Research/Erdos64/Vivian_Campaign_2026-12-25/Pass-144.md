# Pass 144 — The exact first-square frontier and a physical 22-port obstruction

**Status: conditional local grammar computation and negative controls, not a resolution of Erdős #64.** This pass extends the corrected old catalogue of Passes 140–143 by exactly one new literal four-module square. The original cubic one-defect, canonical partition, physical connector and q-free assumptions remain in force. It does NOT establish repeated closure under the enlarged grammar. In fact the results give explicit controls against assuming an unchanged port bound or high-forest lemma after new-square contraction.

## 1. Exact projection without enumerating full 12-port matchings

Rerun the corrected all-ordered signatures through degrees 3–7: 9 oriented ordinary states, 36 four-port, 46 five-port, 118 six-port, and 345 seven-port states, reproducing the corrected single-turn counts 6/69/66/108/222. For an oriented pair of connector labels L,R of an actual input module with selected internal turn S(L,R), project the full signature to two local profiles:

- For each remaining port x, the **joint endpoint profile** (S(x,L), S(x,R)).
- For each two distinct remaining port labels x,y, the **within profile** (S(x,y), D(x,y;L,R)), where D contains sums of the lengths of two vertex-disjoint local paths, for either matching of x,y to L,R. Both profiles are attached to the chosen turn and physical order of that same module, not built by combining independent arbitrary menus.

The corrected replay deduplicates the local profiles, retaining order: endpoint counts by degree 3..7 are 9,343,945,1950,9222; within counts 0,98,486,1514,9490. Every legal projection is represented, since every oriented connector pair and remaining label or label pair is enumerated. The initial full signature construction was executed in native exact arithmetic; output projection is reproduced with [SquareTurnProfileReplay.js](SquareTurnProfileReplay.js).

Consider a simple four-module ring with designated L,R connectors. An actual simple path between two remaining ports in the **same** module either stays there or goes the long way round the ring, using the two disjoint local segments in that module. Its exact length menu is
```
S(x,y) union (D(x,y;L,R) + S_1 + S_2 + S_3 + 4).
```
No other connector pattern is possible: every intermediate module on a path has only its two ring connectors, usable at most once each. If endpoints are in **different** modules i,j, a simple physical path follows exactly one of the two ring arcs; the two alternatives give
```
(S_i(x,R) + sum_{k in A} S_k + S_j(y,L) + |A|+1)
union
(S_i(x,L) + sum_{k in B} S_k + S_j(y,R) + |B|+1),
```
where A and B partition the other two modules, according to the two arcs. Every one of the four possible assignments A occurs in some cyclic ordering. Each local endpoint profile is from one actual module, and choices in different modules are independent. This is exact for a single path. It is NOT a full matching signature of the output, and cannot be used to manufacture disjoint output paths without further information.

The formula was separately checked against direct physical simple-path enumeration on 20 small constructed rings, including same-module endpoints in four-port inputs: 228 turn pairs, zero mismatches. This direct control tests the path formula, not the completeness of the old catalogue.

## 2. Complete first-square single-menu census

The prior exact square scan found 23 compatible degree patterns out of 210. For each of these we now enumerate ALL menu tuples; 2,503 compatible tuples total (16 all-ordinary 3333 controls, 2,487 with a nonordinary module). For 3333, the 12 projected masks are all present in the old degree4 catalogue; those all-ordinary rings cannot newly occur after the canonical initial square compression and are excluded from the new classes.

For each remaining compatible tuple, apply the two formulas above to every admissible joint local profile and all cyclic arc assignments. Merge duplicate exact output masks only after obtaining them. Input-module order minima and maxima are combined independently across actual pieces for each profile combination. There were 796,360 computed output-mask contributions including the control. The result is the complete set of individually attainable single-turn masks of the first new-square outputs, not the number of full graph states.

| New ports | Distinct masks | Min/max physical order | Minimum max−2min of a turn | Max successive gap | Inclusion-minimal masks | Masks also in old same-port set |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 161 | 11/31 | -2 | 8 | 25 | 32 |
| 6 | 553 | 14/36 | -4 | 14 | 26 | 64 |
| 7 | 864 | 23/37 | -1 | 15 | 99 | 139 |
| 8 | 1276 | 26/36 | 0 | 15 | 97 | 48 |
| 9 | 822 | 31/63 | 0 | 16 | 69 | 0 |
| 10 | 534 | 58/66 | 13 | 15 | 49 | 55 |
| 11 | 982 | 57/65 | 13 | 15 | 82 | 0 |
| 12 | 842 | 58/64 | 14 | 16 | 76 | 0 |

Thus the exact physical maximum is 66, much tighter than Pass 141's crude sum-of-class-maxima bound 113. However several new classes have deteriorated margins and some have larger successive gaps than 14. It would be incorrect to inherit the old weighted interval or cactus bounds unchanged. Every min/max order here is per complete selection of inputs allowed by the local square construction, not a claim that a minimum counterexample can supply each such configuration.

Complete exact masks are stored compactly as hexadecimal bit masks (bit j means attainable internal path length j), with min/max physical orders and one first generating degree-pattern label:
- [5 ports](NewSquareMenus-5.json), [6](NewSquareMenus-6.json), [7](NewSquareMenus-7.json), [8](NewSquareMenus-8.json)
- [9 ports](NewSquareMenus-9.json), [10](NewSquareMenus-10.json), [11](NewSquareMenus-11.json), [12](NewSquareMenus-12.json)

The summary, exact interaction witnesses and counts are in [SquareFrontierSummary.json](SquareFrontierSummary.json). Replay:
```
node SquareTurnProfileReplay.js > square-profiles.json
node SquareFrontierReplay.js square-profiles.json > square-frontier.json
```
The profile replay is a standalone copy of the executed corrected construction and projection. The frontier script implements the executed square/interaction routines and safe tuple scan; the standalone wrapper was syntax checked. The omitted degree patterns are those ruled out by the existing [SquareTurnScan.js](SquareTurnScan.js).

## 3. First-new-square outputs are NOT inert

Keep old classes O_b and first-new-square classes N_b distinct even when the same degree appears in both. For each class use its inclusion-minimal exact menu masks. For two sums, taking inclusion-minimal masks commutes with Minkowski addition, as proved in Pass 143. Hence compatible patterns (at the single-turn level) can be tested exactly by binary mask convolution, without enumerating every output signature. Test every unordered double-link, triangle, and square degree-class multiset containing at least one new class. The exact results are:

| Interaction | Tested | Compatible | Maximum resulting boundary among compatible patterns |
|---|---:|---:|---:|
| Two links | 92 | 33 | 14 |
| Triangle | 596 | 131 | 18 |
| Square | 2850 | 351 | 22 |

All compatible patterns and one exact menu witness apiece are in the summary. Distinct modules are understood for the local gluing; these are not assertions about their simultaneous supply in a global host. No N10 or N12 participates in a second square against the old/first-new catalogue; N11 participates in three square patterns. However N10 permits a triangle with O3,O3, N12 has an O3 double-link and triangles with O3,O3 or O3,O4, and N11 is not inert. The old 8/10 inertness cannot be transferred to new modules of the same port count.

Simple arithmetic witnesses at the maximum boundaries:
- Two N9 modules, out-degree14, using turns {3,4,20,…,30} and {12,…,24}.
- N6,N9,N9 triangle, out-degree18, with turns {5,6}, {12,…,24}, {13,…,27}.
- N6,N8,N8,N8 square, out-degree22, with turns {5,6}, and three copies of {5,6,14,15,16,17}.

The third witness has exact crossing spectrum {24,…,28} union {33,…,39} union {42,…,61}, missing all powers of two. It is realized explicitly below, so is not merely a menu hull or optimistic composition.

## 4. Explicit physical second-square witness (92 vertices, 22 ports)

Construct the order6 four-port Q as the square of a triangle and three singletons. Use independent copies of the actual physical Q and singleton S to build:
- N6 of order14 from a square of S,S,Q,Q, with exact chosen boundary turn {5,6}.
- A six-port Q6 of order18 from a safe triangle of three Q copies; N8 of order26 from a square of S,S,Q,Q6, with exact chosen turn {5,6,14,15,16,17}.

The indicated cyclic orientations and chosen port pair relabelings are explicitly stored, rather than inferred from a degree pattern. Then glue N6,N8,N8,N8 in a literal square. Its complete actual adjacency and port list, its constituent graphs, and their original gluing data are in [Square22PoleWitness.json](Square22PoleWitness.json). [Square22WitnessReplay.js](Square22WitnessReplay.js) verifies the construction, degrees with multiplicity of external stubs, symmetry, absence of loops or parallel edges, connectedness, actual internal cycle spectra, direct path-count spectra, and exact top crossing cycles. This independent native replay was executed successfully.

- Q has 6 vertices, 4 ports, 7 edges, cycle spectrum {3,5,6}.
- N6 has 14 vertices, 6 ports, 18 edges, 22 simple cycles of lengths {3,5,6,10,11,12}. The chosen turn has 4 simple paths of length5 and 4 of length6.
- N8 has 26 vertices, 8 ports, 35 edges, 332 simple cycles of lengths {3,5,6,10,11,12,13,14,15,19,20,21,22,23}. Chosen turn path counts: 5:4, 6:4, 14:8, 15:24, 16:24, 17:8.
- The final graph has 92 vertices, 127 edges, and 22 exterior ports. Every vertex's internal degree plus the number of its exterior stubs is exactly three.

A simple cycle using a connector in the final ring must use all four intermodule connectors, since its number of used connectors at each module is even and at most two. Thus the direct constituent path counts convolve to the exact crossing spectrum above, with 2,985,984 crossing cycles; together with 1,018 constituent internal cycles the graph has 2,987,002 simple cycles, none dyadic. A supplementary direct full-graph DFS stopped at its cap of 30,000,001 path extensions (190,377 completed simple cycles, no dyadic seen). It is deliberately not claimed exhaustive; the preceding constituent enumeration plus exact ring decomposition is the complete verification.

This is a valid local 22-pole countercontrol to a fixed ten/twelve-port grammar bound. It is **not** a graph of minimum degree three: its 22 exterior deficits remain. Nor does it establish that arbitrary such pieces occur in a minimum counterexample.

## 5. Infinite high-only ring family and a restricted serial negative control

The explicit N6 witness also shows the danger of applying the old high-forest result to the enlarged catalogue even after local triangle/square contractions. For every k>=3, put ell=2^k independent copies of the 14-vertex six-port N6 into a simple ell-cycle using the turn {5,6} at each copy. Its internal cycles are already verified. The length of every crossing simple cycle belongs to the exact interval [6ell,7ell], between powers 4ell and 8ell, so contains no dyadic. The physical graph has 14ell vertices and 4ell remaining exterior ports; the high-only quotient cycle has length ell>=8, no parallel connectors, triangle, or square. Thus the old high-induced forest/cactus argument does not extend to first-new-square types without additional actual-minimum-host hypotheses or a different reduction.

On the other hand, unrestricted growth by a simple serial two-link mechanism is NOT automatic. For exactly the three fixed physical modules Q,N6,N8, enumerate every disjoint incoming/outgoing labelled socket pair. If the incoming turn is S, retained outgoing turn U, and v consists of sums of two disjoint local connecting paths plus two connectors, attaching a previous module with exposed turn M is allowed iff M+S+2 avoids powers, with new exposed turn exactly U union (M+v). The replay obtains 123 distinct transition profiles (4/18/101 respectively) and starts from every single turn of the three modules. The exact reachable support-state counts at one through five extension steps are 68,61,49,18,0; thus this restricted serial pool cannot be extended for five steps. The largest boundary retained at step four is 18 and a corresponding witness has 98 physical vertices. This is a finite negative control for these three fixed modules and this serial recurrence only, not a general termination theorem.

## Remaining obligation

The corrected first-square projection and explicit 22-pole remove a tempting but invalid shortcut toward a bounded universal contraction catalogue. The useful Pass 143 density/cactus results remain valid for the OLD grammar; they cannot simply be reapplied to the extended repertoire, as the concrete infinite high-only ring family shows. The next task is to exploit genuine degree-preserving outer constraints and/or a different bounded-core reduction, or to select new square contractions so as to avoid uncontrolled large interface signatures. This work does not prove that the large-core closure premises hold in all cases. Erdős #64 remains open.
