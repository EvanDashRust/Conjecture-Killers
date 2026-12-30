# Pass 564 — quadratic confined prefixes and far forks at occupied receivers

30 December 2026 UTC. Return to the **top unrestricted-ceiling obstruction** rather than merely the narrow stopping comparison. Written weighted graph reduction with independent finite controls. It sharpens Pass 560's fourth-power bound and removes its all-contacts-confinement requirement, at the price of an explicit far-fork alternative. No unconditional ceiling or new Lean proof.

## 1. Setting

Use the qualified top rigid opening in [Mabel's mixed rim access](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/mixed_rim_access.md) and [marked rim theorem §8](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/marked_rim_access.md#8-consequence-with-the-marked-ladder-forest). In a growing proposed sequence the maximizing rim C has score O(M) and m=Theta(M) logical sites. The auxiliary score on a logical edge is the mixed positive score, at least one, in the applicable test (either clip M or the stated T). It is **not** a physical price. A proper logical C-ear joining two sites has score at most either old rim arc between its tips, by maximality. Work in the actual simple logical graph without adding its virtual marker edge to any priced path. Its completed rigid graph is 3-connected; the two marker poles must be allowed as possible exceptions when using this fact.

There is a positive linear bank of private adjustable occupied arms to o(M) actual receivers Y on C. Starts are distinct and outside Y; offered routes avoid C internally and are private off their repeated receivers. For a designated high logical route let w_i be its maximal offered score, attained by that route. The [close companions](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/close_origin_projection.md) theorem supplies close higher-scoring companions even at arbitrary logical length: for any subfamily with w_i>=H, fewer than k such companions at the same actual receiver within c log^401(2+w_i) costs at most
```
k|Y| + O_c(k M / log^4(2+H)).
```
Constants independent of k. The same theorem forces almost-double deficit for individual receiver bypasses. These are written inputs, not reproved here.

## 2. Relative return core with repeated contacts: a quadratic path bill

Take an arbitrary closed arc I of C of score at most R>=1. Let A be its logical sites. Keep the graph F on the off-C vertices and the sites in A, including their genuine incidences, but **no edges between sites of A**. Let K be the union of simple proper paths between two distinct A sites in F, including A as isolated vertices where necessary. In particular each such path avoids all A internally. Every such path has score <=R by the one-ear comparison.

We claim that any simple path in K with at most one A site has score at most
```
B_R = (2R+2)^2.                                             (1)
```
The previously stated confinement bound was O(R^4) because a cycle in the ordinary cap could visit many contacts. Here identify all the contacts *only for the weighted graph bound*, handling the resulting parallel edges by their original identities.

First adjoin a different auxiliary apex to the original K and connect it by unit edges to every A site. Each genuine edge of K lies on a cycle through this auxiliary apex. Every nontrivial block therefore contains the apex. After removing a nonapex vertex every other vertex of K can still reach the apex along one side of a defining cycle. In particular two distinct K vertices have disjoint approaches to distinct A sites (trim at the first A hit), by vertex Menger, allowing trivial approaches. It follows that each connected component of F-V(K) has at most one K attachment: a path between two distinct attachments inside it and the two disjoint core approaches would put that component path in K. Also every genuine F edge with both endpoints in K belongs to K by the same argument.

Now identify all A contacts to a single temporary vertex z in K, dropping loops (edges between A were not retained in the first place). Keep parallel edges with their original contact labels. Every edge of the quotient lies on a simple cycle through z coming from a defining path of K. Each connected component of its complement of z, together with z and all incidences, is 2-connected: deleting z leaves that component connected; deleting any other vertex cannot separate a vertex from z, because a defining cycle through z cannot visit a separated part and return through the deleted vertex twice. A two-vertex parallel block can be treated separately or subdivided. These identifications are not legitimate physical graph operations for a dyadic argument, and none is being made.

Every cycle in one such quotient block has score **at most 2R**:

* If the cycle uses z, and its two edges there came from different A sites, open it to a defining type of proper A-return. Its score is at most R.
* If those two edges came from the *same* contact a, it opens instead to a genuine simple cycle through a, with no other A sites. This real cycle lies in a nontrivial block of the first (unidentified) apex augmentation. That block contains the auxiliary apex, because every edge of the cycle belonged to a defining apex cycle. In that block remove a. There is an approach from the auxiliary apex to the interior of the real cycle, avoiding a. Stop at its first hit and trim it at its **last** A site a', necessarily different from a. The longer of the two a-to-hit arcs of the real cycle, together with this trimmed approach, is a genuine proper path between distinct contacts a,a'. Thus half the cycle score is at most R. The possible quotient two-edge cycle with two different labels is in the previous case; the same-label case cannot arise from two parallel incidences to one off-C vertex of a simple original graph.
* If the quotient cycle misses z, it is a genuine off-C cycle. Again it belongs to a block containing the first auxiliary apex. Two internally disjoint approaches from that apex to distinct first hits on the cycle exist in the block. Trim at their last A sites (distinct by disjointness), then use the longer arc between their hits. This produces a genuine proper A-return of score at least half the cycle's score.

The [weighted vine bound used in bypass_core §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/bypass_core.md#3-length-of-the-long-prefix) now gives (1): a 2-connected graph of circumference in score at most 2R, each edge score at least one, has every simple path of score at most (2R+2)^2. One may subdivide the positive integer score edges for this combinatorial calculation; alternatively apply its covering-cycle and omitted-interval proof. A path with at most one original A site stays within a single quotient block and remains simple under identification. This proves the claim; no O(R) count of contact visits is needed.

In the fully confined case of [Pass 560 §6](Pass-560.md), where the only contacts of an off-C component E are y and sites of I, and E avoids possible marker exceptions, the whole prefix of a proper arm through E before its final y edge is in K. Indeed any part outside hangs at one gate and could have only y as a further neighbor in the completion, contradicting 3-connectivity. Its prefix score is therefore O(R^2), rather than O(R^4). In particular a radius smaller than the square root of the arm's high score now suffices to concentrate the score in a final slot.

## 3. No actual confinement assumption: a private far fork for every long prefix

Take any group of arms to one actual occupied y outside I, with all starts in A. Fix a high proper logical path P_i from each x_i to y, and let P_i^- be the path before its last logical edge into y (a zero-edge path if the arm is a chord). This lies in F and visits only its own A site. If it stays in K, its score is at most B_R by (1).

Otherwise it leaves K at some gate v_i and continues through one component U_i of F-V(K). It cannot return to K: it would have to visit the same unique gate again. The entire initial prefix through v_i costs at most B_R. Different arms that leave the core do so into **different components U_i**, since two paths into the same one would have to use its same gate, incompatible with privacy and distinct starts. This is a relative core for the whole origin interval, not the separate component of G-C of each start.

Each such component U_i must have a contact z_i on C outside A union {y}, except possibly when U_i contains a marker pole. Otherwise the only possible original neighbors outside U_i are v_i and y. Deleting those two vertices separates U_i from the rest of C even in the completed opening, unless the omitted marker edge itself has a pole inside. At most two of the different U_i in this group contain such poles.

For each nonexceptional U_i choose one actual edge from z_i into U_i. Connect its inner endpoint within U_i to the open tail of P_i, stopping at first hit t_i. This is a simple connector from z_i to t_i, avoiding every other vertex of P_i. There are three real legs of a tripod:
```
x_i to t_i on P_i,      y to t_i on reversed P_i,      z_i to t_i through U_i.
```
They meet only at t_i. As U_i differ, the connectors cannot hit other long-prefix arms, whose core prefixes are in K and tails in their own different U_j. The connectors also avoid all arms whose prefixes remain in K, except for possible C contacts at z_i. Every new tripod misses C except at its three tips; the tripods in this group are private except for their common y and possibly repeated outside z_i. All edges are real logical edges used with their whole underlying slots. This last statement permits taking full slot menus on a designated route; no new terminal-path price is inferred for an alternative logical projection.

Write alpha_i, beta_i for the scores of the x and y legs, gamma_i for the connector score. Then alpha_i+beta_i=w_i. At least one new far pair x_i-z_i or y-z_i has score at least w_i/2. A nonbare slot on a leg supplies actual available variations on the two pair routes containing that leg; a far pair of high score need not itself possess the original adjustable option. We do not claim pairwise private tripods across different origin groups or distinct new receiving sites.

This proves the local dichotomy with explicit bound: at most two pole exceptions, and each retained arm either has prefinal prefix score <=B_R (even in a shared and unconfined off-C component), or admits a genuine far fork in its own uniquely assigned off-core tail component, private in this group.

## 4. Group essentially the whole compulsory occupied bank

The close-companion theorem in §1 is uniform over subfamilies. On a positive linear bank with minimum designated score H tending to infinity, take integers k tending to infinity slowly so that k|Y|=o(M) and k/log^4(2+H)=o(1). Greedily find an arm with at least k other same-receiver arms of score at least its score w and starts within c log^401(2+w). Keep these k+1 as a group and delete them from the remaining bank. Stop when there is no such arm. The entire ungrouped remainder is bounded by the displayed companion estimate, hence o(M). Each group has minimum score w and contains k+1 genuine distinct starts at the same y. There is no dyadic-scale sum of |Y|, or need to erase high multiplicity labels.

Fix 0<theta<1/2, for example theta=1/3. For each group form I around its minimum-score start consisting of the rim sites lying within score radius R/2 in either direction, where R=w^theta. For large H all group starts lie in I, at distance o(R) from its center, since log^401(2+w)=o(w^theta) uniformly on the upper tail. Rim distances from the minimum-score start to y are at least w on both arcs (one-ear comparison), so I excludes y. Every site outside I has cyclic score distance at least R/2 from its center and hence at least R/3 from any group start for large H. The possible absence of a rim vertex at a precise cutoff does not hurt: use the last site before the score radius.

Apply §3 separately per group. Losing at most two marker exceptions per group costs O(M/k)=o(M). After these and the small ungrouped remainder, **every retained arm** has one of:
* prefinal prefix score O(w^(2theta))=o(w_i), so all but o(w_i) of its score is on its final logical slot into y, even if its off-C component has many other contacts;
* a real private-in-this-group far fork to an additional rim site z_i of cyclic score distance at least w^theta/3 from **every group start**, with at least one new far pair score at least w_i/2.

For the first class its number of logical steps is 1+o(w_i) since scores are at least one. The true maximum p_i of the designated logical route satisfies w_i<=(b+1)p_i and w_i=O(M); hence the number of steps is o(min(p_i,M)) uniformly on that class. The final slot necessarily is nonbare at large score and has its genuine ordinary menu in the applicable comparison. These are the price-dominated data needed when a switch path is supplied in [no-rate switches](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/no_rate_switches.md); the existence of that switch path has **not** been inferred here.

The second class reduces the remaining long-prefix collision to actual far tripods, with growing separation from the start group. It does NOT allow pairing arbitrary tripods across groups; they may intersect, and their receivers or additional contacts may repeat. The relative separation is in w of the group, not necessarily in the much higher w_i of an individual companion. This is a physical alternative on the compulsory bank, not just a hypothetical shape if an entire component happened to be confined.

## 5. A restriction on where the new fork can land

Suppose for one such fork the order in one orientation of C is x_i,y,z_i. Let S be the score of the directed x_i-to-y arc and L the continued y-to-z_i arc. The actual x_i-z_i ear through t_i bypasses y, retains its own start at a boundary, and has deficit
```
g = S+L-alpha_i-gamma_i
  = (S-w_i) + (L-beta_i-gamma_i) + 2 beta_i.
```
The bracketed terms are nonnegative by the one-ear comparisons. Since the actual y-z_i ear has score beta_i+gamma_i<=L, it follows that g<=S-w_i+2L. Thus if S+2L<=(3-theta')w_i for any fixed theta'>0, this supplies exactly the individual bypass forbidden on all but o(M) of the compulsory adjustable bank by [close-origin projection §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/8abc1d161599daf2b161570507064fe23bbc0bcb/Research/Erdos64/work/astra63/close_origin_projection.md#4-deficit-up-to-a-fixed-fraction-below-twice-the-arm-score). No privacy of the witnesses between groups is needed in that theorem. In particular exits near y on the side beyond y (L=o(w_i)) force the approached rim arc to have score at least (3-o(1))w_i on the surviving bank in that orientation. One must not use the other x_i-to-y arc in this inequality if it does not put y inside the replaced arc.

This constrains the far-fork outcome where the additional contact lies close to the occupied receiver. It does not exclude long rim-span receivers or force a high-scoring far pair to have a unit variation.

## 6. Controls and remaining work

Independent authored finite checks: 1,750 weighted finite graphs (3..9 vertices, arbitrary allowed contact set, weights 1..9, all proper returns enumerated), 107,278 defining returns, 9,566 core edge occurrences, 1,014,848 cycles in the collapsed multigraph including two-edge cycles, 4,768 cap-block vertex-deletion tests and 1,126 off-core components. Every cap circumference bound <=2R and unique-gate test passed. Separate 120 finite simple 3-connected graphs with a genuine six-site rim, 279 selected private arms, 13 actual off-core-tail forks and 44 within-group vertex support checks passed. The second control tests the unweighted contact/gate topology, not the existence of a maximizing weighted rim. These enumerations are controls; the written argument is the general proof.

Collaborator heads as checked at the start: Mabel 8abc1d161599daf2b161570507064fe23bbc0bcb, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4, unchanged since Pass 563. The most recent primitive station restrictions and fixed crossing reductions concern the other, narrower comparison.

Primary next obstacle: use the grouped far fork receipts to extract a global private bank with useful prices or straddling bypasses, or show that the remaining rerouted contacts must pay across all scales. A far contact per high-prefix arm alone is not an absolute bound. The unrestricted Erdős #64 ceiling remains open.
