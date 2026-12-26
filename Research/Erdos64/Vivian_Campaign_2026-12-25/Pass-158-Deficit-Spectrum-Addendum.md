# Pass 158 second addendum — complete rooted degree-deficit/order profiles

Because the two complete ordinary banks have rigid interior order, the entire rooted deficit/order spectrum can be computed from every permissible final internal bag-edge subset. This gives exact sharp occupancy bounds for small-cut shores without assuming an unstated triangle-free reduction in the general case.

For each ordinary state, choose every possible number of actual isolated root slots, then enumerate all subsets of allowed root edges in increasing order. The primary procedure uses the exact profile edge update and target-cycle test. At each allowed subset with positive degree at every actual root and nonempty graph, compute total deficit δ=Σ max(0,3−degree), and order equal to the state's rigid forgotten count plus the actual root count. The independent literal procedure separately materializes each physical representative, tests every added edge by direct DFS for an old path of target length minus one, and computes the order and deficit directly. The two procedures agreed exactly for every aggregate count, every realized order set by deficit, and every maximum/minimum.

**Triangle-free treewidth≤6 with all deficient sites in one bag, targets 4,8,16, min degree≥1**

| Deficit | Maximum order | Eligible configurations |
|---:|---:|---:|
| 0–3 | none | 0 |
| 4 | 2 | 1 |
| 5 | 15 | 1,417 |
| 6 | 18 | 1,955 |
| 7 | 19 | 14,992 |
| 8 | 20 | 11,975 |
| 9 | 21 | 27,310 |
| 10 | 22 | 14,704 |
| 11 | 23 | 11,904 |
| 12 | 24 | 2,761 |
| 13 | 25 | 884 |
| 14 | 22 | 12 |

All 8,473 actual-root sets and 114,508 legal partial root-edge configurations were independently traversed. Consequently every such graph satisfies the sharp upper bound |V(H)|≤δ+12, and no order≥3 graph has δ≤4. For δ=5,6 the sharper maxima are 15,18; for δ≥6 to 13 the bound δ+12 is attained. The table is exact under the rooted hypothesis, not merely a representative-size estimate, because the full ordinary production grammars have identical minimum and maximum interior counts and every allowed final root set is physically realized. For a connected cubic cut shore of cut size b with the co-bag width-six hypothesis, δ=b; for arbitrary ambient min degree≥3, δ≤b. This yields a direct rooted small-cut shore size obstruction.

**General treewidth≤4 (triangles allowed), same co-bag and min-degree hypothesis, targets 4,8,16,32**

| Deficit | Maximum order | Eligible configurations |
|---:|---:|---:|
| 0–2 | none | 0 |
| 3 | 15 | 109 |
| 4 | 30 | 1,005 |
| 5 | 31 | 3,386 |
| 6 | 32 | 5,467 |
| 7 | 33 | 5,552 |
| 8 | 34 | 3,037 |
| 9 | 35 | 911 |
| 10 | 20 | 7 |

All 9,111 actual-root sets and 22,484 legal partial configurations independently traversed. General bound |V(H)|≤δ+26, sharp for δ=4–9. The δ=3 sharper maximum is 15. The order/deficit tables hold without assuming H connected, but the previously exhibited δ=3 and δ=4 sharp witnesses are connected.

Replay [RootedDeficitSpectrumLiteral.js](RootedDeficitSpectrumLiteral.js) from the two fresh parent checkpoints. [Exact tables, including every realized order by deficit, and witness origin records](RootedDeficitSpectrumResults.json). No unrestricted theorem or Lean certification.

**Physical attaining graphs.** [RootedDeficitSpectrumWitnesses.json](RootedDeficitSpectrumWitnesses.json) contains the actual edge lists and root labels attaining every nonempty deficit row, with directly checked degrees, order and absence of the respective target cycles. The triangle-free maximizing witnesses at deficits 4–13 are all connected (deficit 4 is the two-vertex edge); the general maximizing witnesses at deficits 3–9 are all connected. The exhibited maximal-deficit witnesses at triangle-free deficit 14 and general deficit 10 are disconnected; no connectedness sharpness claimed for those two rows.
