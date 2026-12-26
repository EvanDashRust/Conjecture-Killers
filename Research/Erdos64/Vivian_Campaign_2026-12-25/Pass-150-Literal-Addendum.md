# Pass 150 addendum — independent literal audit of all root completions

The exact one-defect theorem was subjected to a second, physically materialized root-completion search. For every one of the 59,063 joins surviving the full alternating-cycle filter, reconstruct both ordinary representatives from their parent transitions. Identify the seven root slots, make interior vertices disjoint, and retain the actual adjacency lists. For each possible actual root subset and candidate degree-two boundary vertex, run a direct graph search. A new edge is permitted only if direct DFS finds no existing physical path of length 2, 3, 7 or 15 between its endpoints. The independent completion routine uses a different branching order (first deficient vertex, instead of minimum slack) and only an initially allowed edge superset for degree pruning; dynamic cycle checks use actual adjacency, not the abstract union or edge-transition tables.

The rerun reproduced all 309,722 state pairs, 1,683,595 weak-test bijections and 59,063 exact-test joins; the physical root search checked all **426,341 actual-bag/defect configurations**, with 504,069 search calls, 77,728 edge attempts, and zero winners. Additionally:
- 812 sampled rejected joins were confirmed by direct physical target-cycle DFS.
- 609 sampled surviving joins were confirmed target-cycle-free by direct physical DFS.
- Their complete recomputed mutually vertex-disjoint path-system profiles (228,589 records) agreed exactly with the abstract merged profiles.

Thus the final root-completion step has been independently checked across every accepted join, in addition to the full ordinary closure audit. The alternating-cycle rejection test has a mathematical exactness argument and a sampled physical check; an independent exhaustive rejection test is not claimed.

Replay: `node PathwidthSixOneDefectLiteralAudit.js`; the ordinary closure and all physical representatives are generated internally. Results in [PathwidthSixOneDefectLiteralResults.json](PathwidthSixOneDefectLiteralResults.json). No Lean certification or unrestricted solution.
