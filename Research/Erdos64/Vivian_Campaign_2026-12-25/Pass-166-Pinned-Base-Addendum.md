# Pass 166 addendum — nine-edge cubic seams: allow triangle-base deletion

The pinned deficit-four certificate of Pass 165 can delete an internal triangle base edge, not just crossing edges, when both base endpoints belong to the original cut endpoint set. The existing shore decomposition is unchanged (edge deletion preserves it), the surviving cross incidence graph only changes for crossing-edge deletions, and all new deficient endpoints lie in the same two end bags. Thus the same pinned seam DP is applicable. In a cubic host deleting at most two such edges leaves minimum degree at least one, deficit at most four.

Repeat the exact nine-edge local census of cubic, C4-free cut incidence graphs with at most six endpoints per side and one or two vertex-disjoint crossing triangles. First test the previous crossing-edge deletion options, and known local C4/C8. For unresolved representations, allow choosing any of the three edges of each triangle, including its base (and optionally an additional crossing edge in the one-triangle case). Delete their actual endpoints for the pin and test the surviving seam. Counts:

- 37,329 seam representations, 203,854 one-triangle and 282,906 two-triangle configurations.
- 485,140 resolved by prior crossing-only pinned choices, 60 by local target cycles.
- 1,080 additional configurations (all two-triangle) resolved by allowing base deletion.
- Only 480 unresolved pinned representations (120 one-triangle, 360 two-triangle), all with six endpoints on each side. A further exact replay checks that **every one of the 480 has maximum cut-degree at most two**.

For those last 480, the cubic shores therefore have positive internal degree and exact deficit equal to the cut incidences at every vertex. All deficient endpoints are in the supplied common width-six root bags. The independently audited Pass 159 nine-edge theorem applies to these two triangle-free shores (it already allows global crossing triangles), forcing C4/C8/C16. This completes a combined conditional case: **every cubic simple graph with a nine-edge cut between two triangle-free rooted-width-six shores, at most six cut endpoints per side, and one or two crossing triangles, contains a dyadic cycle**. If crossing triangles overlap at a vertex, cubicity immediately gives a C4. No assertion is made that a minimum unrestricted counterexample has such a cut, and the no-triangle case with isolated internal roots or cases with more than two crossing triangles are not implied by this census.

Replay: `node PinnedSeamBaseDeletionAudit.js` (the Pass 165 pinned recurrence, now with base choices and max-cut-degree tally). This is an extension of the independently suggested pinned seam shortcut, not an unrestricted proof.
