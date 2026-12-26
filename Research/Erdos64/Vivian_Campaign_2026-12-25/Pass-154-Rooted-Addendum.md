# Pass 154 addendum — all physical representative profiles audited; exact treewidth-six four-deficit theorem

**Theorem.** Every finite simple triangle-free graph H of treewidth at most six, order at least three and minimum degree at least one, whose degree-less-than-three vertices lie together in a bag of a width-six tree decomposition, and whose total degree deficit Σ max(0,3−degree)≤4, contains a C4, C8 or C16. The bound is sharp by C5. No maximum-degree bound.

## 1. Literal physical verification of all 6,174 states

Each canonical state's physical representative was reconstructed from the complete parent certificate (literal star edges and literal gluing of disjoint interiors at common root labels). For every representative, directly enumerate every simple physical path of length≤15 between boundary sites, then combine them into all physically mutually vertex-disjoint path systems. Compare every exact endpoint-matching, interior occupancy and total-length mask with the primary automaton state, and compare clipped boundary degrees. Direct physical DFS also verifies absence of C3/C4/C8/C16 in each representative.

The three complete batches cover states 0–1999 (730,774 records), 2000–3999 (767,866 records) and 4000–6173 (570,739 records). **All 6,174 representatives, 2,069,379 exact records, no mismatch and no forbidden cycle.** Maximum literal representative order 24. This independently verifies the state bank's physical witnesses, not a separate complete audit of every one of its 19 million join-pair rejection/acceptance decisions. The entire closure itself was reproduced from empty by the primary exact transition procedure in Pass 154.

## 2. Exhaustive literal final-root completion

Root any eligible decomposition at a bag containing all deficient vertices; delay all edges internal to it. The entire remaining partial is described by one of the ordinary bank's 6,174 profiles. All possible subsequent root-edge cycle tests and degree updates depend only on that exact profile, so its verified physical representative suffices for final root completion. Enumerate every number of actual optional zero root slots, excluding the order≤2 controls. For each, search the root edges by direct DFS checks for old paths of lengths 2,3,7,15. Freeze deficient vertices at positive degree and spend their remaining deficit, or add a legal incident edge; count legal remaining neighbors to lower-bound unavoidable deficits. As in Pass 151, every feasible extension has a branch and cycles can only be added, not removed, when edges are added. The mask and frozen set uniquely determine the physical graph and current degrees.

The full literal search checked **8,470 root configurations**, 54,860 recursive calls, 32,853 root-edge attempts, zero budget-four completions. No cap. This proves the stated theorem. It also proves:
- Any single marked edge, and any pair of marked edges with endpoints together in a bag, can be avoided by a C4/C8/C16 in a triangle-free min-degree-three graph of treewidth at most six.
- In triangle-free treewidth-five graphs any two marked incident edges may be avoided by extending the occurrence subtree of the third endpoint to a bag containing the first edge (adding at most one site per bag). For triangle-free treewidth-four graphs, the same holds for any two marked edges by extending the other two endpoint occurrence subtrees, giving width at most six.
- In a triangle-free min-degree-three graph without the three target cycles, a connected induced shore of order≥3 and cut size≤4 cannot admit a treewidth-six decomposition with all cut endpoint sites in a common bag. More generally, such a rooted shore (any cut size) has order≤25 by Pass 154.

The auxiliary delayed-edge representative of state 6076 has 18 cubic interior vertices and six degree-one roots. Adding an unused root leaf into the seventh bag slot gives the concrete target-free order-25 rooted witness in [TreewidthSixRootOrder25Witness.json](TreewidthSixRootOrder25Witness.json). Its total degree deficit is well above four; no contradiction.

## 3. Replay

[TriangleFreeTreewidthSixLiteralAudit.js](TriangleFreeTreewidthSixLiteralAudit.js), [results](TriangleFreeTreewidthSixLiteralAuditResults.json). Reconstruct the checkpoint JSON from the [parent manifest](TreewidthSixClosureParents-Manifest.json):
```
node -e 'const fs=require("fs"),m=JSON.parse(fs.readFileSync("TreewidthSixClosureParents-Manifest.json","utf8"));let parents=m.parts.flatMap(p=>fs.readFileSync(p.file,"utf8").split("\\n").map(JSON.parse));console.log(JSON.stringify({expanded:m.expanded,parents}))' > tw6-checkpoint.json
node TriangleFreeTreewidthSixLiteralAudit.js tw6-checkpoint.json 0 6174 --root
```
The representative audit can also be run in the three ranges used here. No Lean certification, all-join literal verification, or unrestricted solution is asserted.
