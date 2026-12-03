# Fixed-cut verification for the Heawood kernel and its two punctures

Let a specified global maximum cut of a finite simple triangle-free cubic graph have crossing graph given by private kernel links of lengths one, two or three. A dyadic wholly in the crossing graph or using just two matching edges is eligible. For the full Heawood kernel, the kernel with one site deleted, or the kernel with both endpoints of an edge deleted, the occurrence of the indicated patch forces an eligible C4, C8, C16 or C32. The punctured patch may have arbitrary exterior attachments compatible with the stated degrees. In a square-free host only the last three lengths can occur.

The complete three-incidence star is required for the (3,2,2) exclusion. Its center plus its four private subdivision sites have crossing boundary three. At least two of those four marked sites must be matched internally by the maximum-cut flip inequality. The three near sites would form a triangle with their common branch if paired, and the remaining site has opposite color. Thus this signature is impossible. The punctured-weight checker only uses this deletion at degree-three sites of the patch. A three-heavy star is excluded by the forced pair at each double-heavy turn. A three-edge heavy path already forces a two-mate C8, so one may discard such configurations when looking for an eligible-cycle-free cut. The latter exclusion alone does not force the witness to use zero mates.

In the complete kernel there are 14 branches and 21 links. All their private sites have total count d=21−w₁+w₃. No crossing edge leaves the full physical patch, so a flip forces all marked sites to be matched inside it. Hence d is even. Independently, the Bondy–Locke four-fifths bound for triangle-free subcubic graphs, applied to this component and its maximum cut, gives 2d≤3·14. Consequently d≤20 and w₁>w₃. The strict condition is justified for this full kernel; it is not needed by the stronger numerical run, and neither punctured case uses it.

The independent verify_heawood_weights.py enumerates branch colorings modulo global reversal and point automorphisms of the Fano plane. Its simple circuits are obtained as connected nonempty elements of the binary cycle space, whose edge sets have degree two on their support since the base is subcubic. Its heavy sets are generated as disjoint vertex sets supporting single edges or two-edge paths. This is exhaustive after excluding the above local obstructions. The ordinary total of the physical lengths of each simple base circuit decides its crossing lift, which is simple because the links have private subdivision sites.

| Kernel | Structural profiles after local tests | Crossing-free profiles |
|---|---:|---:|
| Heawood with strict global bound | 1,919,418 | 0 |
| Heawood using local tests alone | 1,943,303 | 0 |
| One site deleted, no global bound | 602,219 | 108 |
| Ends of an edge deleted, no global bound | 197,153 | 488 |

For each surviving profile expand all private links. Suppose the patch has d marked sites and crossing boundary at most b. This bound is three for deletion of one vertex and four for deletion of an adjacent pair: it is at most the total number of missing kernel incidences. Unlisted direct crossing edges within the chosen sites can only lower b. The maximum-cut flip on all sites of the patch permits at most b outgoing matching edges. At least ceil((d−b)/2) internal mates are required. An admissible mate must join same-colored marked sites without a common crossing neighbor. All actual internal mates are of this form.

For each two disjoint candidate mates, the independent verify_heawood_matching.py enumerates the even edge sets of the physical patch that use both mates. In its crossing spanning tree take the unique route for each mate's endpoints. The symmetric difference of these tree routes, translated by every element of the crossing cycle space, gives exactly the possible crossing-edge parts. Add the two mates, test dyadic cardinality and walk the component of the first mate to verify that it contains every edge. This connectivity test excludes disjoint unions of circuits. The exact maximum number of mutually admissible mates is then found by branching at a marked site, either leaving it unmatched or taking one of its currently permitted pairs. The rows in verify_heawood_matching.json record the exact maxima on every symmetry orbit.

| Puncture | Orbits | Shortfall from the required number of internal mates, by labeled profile count |
|---|---:|---|
| One vertex | 5 | 5 on 48 profiles, 7 on 60 |
| Ends of one edge | 65 | 1 on 72, 3 on 64, 4 on 232, 5 on 104, 6 on 16 |

Every shortfall is positive. The full list of weighted profiles also matches the separate producer output. Label the points pᵢ and lines Lⱼ, with incidence i−j∈{0,1,3} modulo seven. Cyclic translation and the duality pᵢ↔L₋ᵢ cover all choices of a single missing site. The 168 point automorphisms act transitively on the 21 incidences (the stabilizer of (p₀,L₀) has order eight), so the adjacent-pair verification covers all deleted edges. No finite graph census or minimum-order assumption is used in these implications.
