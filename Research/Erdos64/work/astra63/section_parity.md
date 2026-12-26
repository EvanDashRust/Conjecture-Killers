# Changing parity in a sparse-label section

Take [the setting of the congruence bound](congruent_section_distance.md) with s,t ends of a piece I of a geodesic P. Assume F meets P exactly in I, contains its edges, and is in the same graph in which P is geodesic. Every label is an actual exterior site with the indicated edges there. In a growing sequence with
\[
             (1+u+|Y|)\log(2L)=o(n)
\]
there is a change of parity on P in I extended by at most L positions on either side. The new path on this portion has length \(O(L)\). It uses F and at most one actual exterior site besides P. It has no internal P sites outside this extension. The statement refers to physical paths, without prescribing the numerical change. Use the [bipartite volume bound](physical_three.md) and the one-defect tests throughout.

## Branch contacts

Decorate the internal bivalents of the core K as in the [individual fold argument](congruent_section_distance.md#Paying-for-failures-of-individual-folds), marking at most \(O(|Y|\log(2L))\) additional exceptions for failed individual folds. We do not need to test larger folds. For every successful W choose an actual label y for which its branch can reach y in **both** parities, missing every other label. Here is the detail for a possible coincidence.

Write a,r for the spare and apex in the folded pole J, trimming any one-edge lead. Both have degree exactly two or J has at most one bivalent. All other sites have degree at least three. If a and r are nonadjacent, remove r and use either neighbor of r as the other root with a. The graph is connected by the original hanging component. These roots have degree at least two and only the remaining neighbor can also be bivalent. The [both-parities test](terminal_comparison.md#No-fixed-congruence-for-terminal-lengths) gives the result on restoring the last edge and any lead.

If a and r are adjacent, their respective other neighbors b,c must be distinct. Otherwise removing a,r would leave just their common neighbor possibly below degree three. It had degree at least three, so after pruning it if a leaf a nonempty smaller one-defect graph would remain. With distinct neighbors remove a,r. The remaining graph has no low sites except possibly b,c, both of degree at least two. If disconnected a component would have at most one bivalent. Apply the same parity test to b,c and append the corresponding edges. This gives the desired choice at c, irrespective of the forced one-edge contact at a. Under the moving split's full-star host assumption the coincidence itself can be ruled out.

## Using the actual labels

If K is nonbipartite its terminal lengths already give both parities. Indeed in the terminal chain a nonbipartite block has two disjoint approaches from its ports to an odd cycle, then either arc can be used. Assume K bipartite and color it consistently with P. For each unmarked internal bivalent retain one chosen branch, either a direct edge or a W with the chosen flexible label.

If a branch goes to a label on P, a flexible branch or a direct edge incompatible with the spine coloring yields the conclusion. Take a path in K from the end of I opposite the label to the base, then the branch. Use the label itself as the other endpoint of the substituted portion. It lies at most L positions away by isometry. There is no other visit to P outside I.

If two bases have the same off-P label, a flexible branch or incompatible direct colors give an ear between the bases of parity opposite to their K separation. Join the two ends of I to the two bases in either attainable bijection by disjoint paths within K. Such a linkage exists even for a terminal chain: deleting any one site leaves at least one surviving base reachable from one surviving terminal, since each base lies on a terminal path. Use the two-link form of Menger. Append the ear with the two private branches. This simple terminal path has the required opposite parity. The K links have combined length at most \(2L\), and each branch at most L.

In the absence of a change, at most \(|Y|\) chosen W's remain, each at an off-P label used just once. Keep K with the direct labels and only their chosen edges. This physical subgraph is bipartite by the compatibility just tested, and its low sites number \(O(1+u+|Y|\log(2L))\), allowing all labels and the two terminals. The volume bound is linear in that count, since a growing sequence under the stated order test excludes the bounded one-defect alternative. The subgraph contains I with \(n+1\) sites, a contradiction.

This is a written deduction. A parity flip using a label may meet a different proposed operation. The application must leave the whole extension and that label available.
