# Pass 211 — complete failed-bridge skeleton catalogue and stronger singular-kernel screen

December 26, 2026 UTC. The unrestricted Erdős–Gyárfás conjecture remains **OPEN**. The principal's [arbitrary-access theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b018359c145fd44eeac815364ac03d4ec9ca3a5/Research/Erdos64/work/astra63/free_failure_tree.md) reports that even with rigid, arbitrarily expensive approaches, all failed blocks are bridges, with depth at most ten down to individually successful children, outside a negligible family. Its hypotheses remain essential: private embedded supports, optimal packing of m sites with h=o(m), sparse C containing losses, 3-connected host, and growing order at most the one-defect minimum. The physical theorem is written, not fully Lean-certified. This pass strengthens its *finite* conclusion substantially.

## 1. Do not prune the actual failed tree

Keep every failed bridge and every decoration; use the farther endpoint of each failed edge as a vertex. The original joint x is its implicit parent outside the rooted tree. A mark D is a direct incidence to C; W is an individually successful child with precisely two label incidences and one or two entry incidences. The four necessary rules established in the principal's [tree theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b018359c145fd44eeac815364ac03d4ec9ca3a5/Research/Erdos64/work/astra63/failure_tree.md#a-finite-tree-on-the-bridge-endpoints) and extended to arbitrary approach by the new theorem are:

* Each vertex has at most one D and one W. Distinct D sites cannot be at tree distance 2, 6, or 14.
* W sites are independent; a vertex has at most two W neighbors.
* For each endpoint with j failed children and indicators d,w, j+d+w≥2.

The last rule is needed at the actual vertex, not on a putative artificially completed physical graph. Earlier work pruned branches and decorations to bound height. Here no pruning is needed.

**Claim.** Up to rooted unordered decorated-tree isomorphism, the complete failed tree belongs to the following 15 shapes, under only those necessary rules. This is a relaxation; their presence in the list does not assert that actual graphs realize them. States use two decoration bits dw and unordered children given by earlier IDs.

| ID | dw | child IDs | vertices | height | D | W |
|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | 11 | — | 1 | 0 | 1 | 1 |
| 2 | 10 | 1 | 2 | 1 | 2 | 1 |
| 3 | 01 | 2 | 3 | 2 | 2 | 2 |
| 4 | 00 | 3,1 | 5 | 3 | 3 | 3 |
| 5 | 00 | 3,2 | 6 | 3 | 4 | 3 |
| 6 | 00 | 4,1 | 7 | 4 | 4 | 4 |
| 7 | 00 | 5,1 | 8 | 4 | 5 | 4 |
| 8 | 01 | 5 | 7 | 4 | 4 | 4 |
| 9 | 01 | 6 | 8 | 5 | 4 | 5 |
| 10 | 01 | 7 | 9 | 5 | 5 | 5 |
| 11 | 10 | 8 | 8 | 5 | 5 | 4 |
| 12 | 01 | 11 | 9 | 6 | 5 | 5 |
| 13 | 00 | 12,3 | 13 | 7 | 7 | 7 |
| 14 | 00 | 13,1 | 15 | 8 | 8 | 8 |
| 15 | 01 | 14 | 16 | 9 | 8 | 9 |

Proof of completeness by induction on the actual finite tree. For each catalogued child, some D occurs at depth 0, 2, or 6 relative to that child's root (check every table entry). If two children have the same chosen depth r in {0,2,6}, their selected D's have distance 2r+2 in the parent tree, forbidden. Thus every possible parent has at most **three** children without any prior branching or order bound. Enumerate zero through three unordered children from the 15 shapes, allowing repetitions, and four decoration choices. Test the actual D-D distances, W adjacency, number of W neighbors, and the full direction count at every vertex. There are 4(1+15+120+680)=3264 candidates. Exactly the displayed 15 pass, none with three children. Leaves start with both marks. The attached generation program reaches the 15 shapes in eleven rounds, tests 12,524 productions and has no height cutoff. A second implementation parses their actual adjacency lists, computes every pair distance by BFS, and tests all 3,264 parent combinations, including invalid and repeated children, independently of the signature calculation. Every accepted candidate is in the catalogue and all shapes are accepted. This proves closure; no formal Lean replay of the new catalogue is claimed.

## 2. Consequences in the embedded theorem

The actual skeleton (excluding x but including the farther endpoint of the initial bridge) has **at most 16 failed edges**, at most four leaves, three branching sites, eight D decorations and nine W decorations. In fact every retained vertex satisfies j+d+w=2 exactly. Thus all exterior C incidences total D+2W≤26, plus the unique entrance edge from x. This bounds the number of label edges, not just distinct labels. All label coincidences between different pieces must still be retained; the individually successful W bodies may have arbitrarily large order and must not be replaced by bare edges.

There is also an actual degree restriction. At a W site whose distance from another W is two, the two optional leads must both be one: otherwise the total spacer offset is at most three and the physical two-W power opening is covered by the principal's arbitrary-access exclusion. The BFS audit finds at most two W vertices with no W at distance two in any shape. Thus all but at most two skeleton vertices have actual degree exactly three, the exceptions having degree four if the W entrance has two edges. This only concerns the failed bridge endpoints, not vertices inside successful poles. In the distance-two W graph, every center in the underlying tree has at most two W neighbors, and each W site has underlying tree degree at most two. It is a union of paths, since a cycle would lift to a cycle in the failed tree using distinct midpoints. For each such edge the offset-four comparison [here](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b018359c145fd44eeac815364ac03d4ec9ca3a5/Research/Erdos64/work/astra63/folded_spacers.md#the-next-offset-costs-a-single-pole-alternative) requires that at least one of its two folded poles has a through price three below a dyadic, outside the negligible families of physical W-W openings. Therefore such poles cover each W-distance-two path.

Every shape except 1 and 2 contains shape 3: a W-D-W path with both leads one. The preceding comparison yields a D-to-W-label power opening from its central direct label (if the label coincides with the selected W label, this is already a physical dyadic). Its direct-label-to-spare access costs three. It need not have an adjustable access from the original source; hence this is not an exclusion under arbitrary rigid access.

Nearest-site refinements from the catalogue: every root has a D within two tree edges, a W within one, and a terminal D,W leaf within five. Including the initial bridge and the last direct or optional lead, x is therefore at distance at most four from a direct C-label, three from a successful spare, and seven from both the direct label and the spare of a same-base terminal pair (on separate passages). All such tree/spare approaches avoid C internally. The nearest bounds are independently counted in the accompanying receipt.

Combine with the principal's [deep-mark return packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/8b018359c145fd44eeac815364ac03d4ec9ca3a5/Research/Erdos64/work/astra63/deep_marks.md): for an assigned actual ear and its original failed component, the interior ear-to-joint link is at most eleven edges. From that ear interior, the just-selected direct label is reachable within fifteen edges, a successful spare within fourteen, and a same-base terminal D,W pair within eighteen. Every D incidence and W spare in the entire failed component is reachable from that ear interior at cost at most 22, with no intermediate C visit. These are alternative paths in one record, not simultaneous disjoint routes inside the same tree. Different assigned enlarged supports retain the principal's privacy. The result gives a finite set of bare configurations for the remaining rigid-access case while retaining unbounded W bodies.

## 3. Principal progress and its numerical implication

At close, principal commit [de0bd59](https://github.com/EvanDashRust/Conjecture-Killers/commit/de0bd593fcb501ba126aacb594585ec0f2ed3827) combines the arbitrary-access tree theorem with the earlier deepest-bridge exclusion: **any fixed positive approach-price difference**, not just through five or a primitive-root prime, suffices for the full original fold on all but o(m) records. Fix one approach first to get the failed tree, then restore both choices and select a deepest failed bridge. The two terminal arms inherit the bounded difference separately. The earlier deepest-bridge test for general fixed differences suffices; it was not used circularly to establish the arbitrary tree. This supersedes Pass 210's modular restriction for the original failure theorem. The actual rigid-access case and the successful-but-large pieces remain.

The principal handoff also reports [circumference at least 40](https://github.com/EvanDashRust/Conjecture-Killers/commit/5434d46e3db712ca8c9059117ff40779d9c83687), all three circumference-39 cases closed. We have not independently replayed the full search. If this updated one-defect bound N≥40 is accepted (as order is at least circumference), then in the cubic bipartite projection of order 146 (m=73 each side), a one-odd-row lift has odd weight **at least 41**, rather than 39. This closes the remaining nullity-one case immediately and gives a shorter proof for rank two.

Indeed for nullity h>0 the active support inequality of Pass 206 gives x,y≤33 inactive coordinates (kernel words even and of weight at least 40). For zero-label row unit lifts puncture to the x inactive coordinates. Their signs have pairwise dot ≤1 as before, but each has dot ≤73−82=−9 with the all-ones sign vector. By Cauchy–Schwarz, 81 y≤x(x+y−1), i.e. (81−x)y≤x(x−1), and transpose. If x,y>0 take x≤y; then x≥41, impossible. If either vanishes the other is zero by the strict weight bound. Both kernels thus have full support. Nullity one is impossible since A sends all-ones to all-ones; nullity two is impossible by the rainbow bipartite projection; nullity three by the near-orthogonal block bound from Pass 206; nullity ≥4 already impossible by support. Only **invertible A** remains at order 146, conditional on N≥40 and M3≥36. Its previous sign-distance inequality now has gap 292, giving 14δ+4a≤292 for W=41·73+δ and a the count of original columns whose three neighboring inverse entries have sum one. This uses r_i=41+e even excess, distance-cap loss at least 10e, and the same shared-column calculation as Pass 205. No invertible exclusion yet.

## 4. Finite auxiliary search

Order-28 b=26 advanced to 116,288 calls, 74,524 leaves, 212 pending branches and 144,549 limited-mask cross-checks. No candidate; checkpoint incomplete. b=27 remains closed. Conditional M≥28 / independent M≥24 unchanged. No unrestricted proof or additional formal graph verification.
