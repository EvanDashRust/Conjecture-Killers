# Pass 611 — A substantially smaller explicit ceiling for a bounded-apex obstruction

31 December 2026 UTC. This independently strengthens the explicit finite licenses in Mabel's new [one-defect vertex-band theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/apex_one_defect_band.md). It is a bound for a **specified structural class** and does not settle the unrestricted vertex ceiling. It also corrects the proposed two-deletion rule of Pass 610.

## 1. Statement

Write N for the least order of a finite nonempty simple dyadic-free graph of minimum degree two with at most one bivalent, allowing infinity. Write m for the true unrestricted minimum (minimum degree three). If finite, N<=m<=2N-1 by the actual [one-defect reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction).

For integer L>=4, call J an **apex witness** if it is in the one-defect class and has a specified vertex z such that F=J-z has circumference less than L, with forests of circumference zero. Let P=(L-1)^2, X=3^(P+1), and define
```
                 T = P^2+8P+22,
                 B'_L = 1+4X(1+20TX).
```

**Theorem A.** Under the earlier three-edge terminal margin and unit-pair comparisons, if any apex witness exists then N<=B'_L, and hence the unrestricted counterexample minimum is at most 2B'_L-1. Equivalently, if N>B'_L there is no such witness of any order. This replaces the prior B_L=(3L^2+20)^(2L^2+10) in the finite-license clause of the vertex-band argument.

**Theorem B.** At L=41, under the [completed two-defect circumference screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/paid_extended.md), any apex witness can be pruned in place (preserving the exterior-incidence support convention) to one of order at most
```
                         A'_41=1+4X(1+3X).
```
Here P=1600 and X=3^1601. This replaces the larger local comparison cutoff A_L in the one-defect formulation. It does not claim that a zero-defect witness always prunes to a **zero-defect** witness; the result allows one bivalent, deliberately.

The two bounds are explicit integers, without knowing the global N. They are much smaller than the previous comparison bounds but still enormous. A smaller bound on this class does not establish that a general least counterexample has a single vertex hitting all its sufficiently long cycles.

## 2. Proper-subgraph degeneracy and a root-block volume lemma

For Theorem A, choose a smallest apex witness J in vertices, then edges, among all witnesses with F circumference below L. For Theorem B, choose such a minimum **within the given witness** by taking subgraphs. If the original distinguished apex is kept, keep it distinguished. If it is omitted, the remaining graph is physical in the old support, and one may distinguish any of its vertices. The circumference condition persists in either event. For the general minimization the same argument applies to the presently distinguished vertex.

Every proper subgraph of this J is 2-degenerate. Indeed a nonempty subgraph of minimum degree at least three would be another admissible witness of strictly smaller order or, at equal order, fewer edges. If it contains z, delete z for the circumference condition; otherwise it is a subgraph of F and already has circumference below L. This observation uses **restricted minimality**, not a claim that every proper subgraph of an arbitrary large witness is below the global N.

J is 2-connected. A component would give a smaller witness if J were disconnected. At a cut vertex v take a component U of J-v missing its possible bivalent (if the bivalent is v, any component works). Every site in U is full in the retained subgraph on U+v. If v is a leaf, prune it, creating at most one bivalent in U. The resulting graph is nonempty by the original full stars and simplicity. This is a smaller witness by the same distinguished-vertex convention. Thus F is connected.

The following elementary count will be used repeatedly. Let S be a nonempty set of actual labels in a 2-degenerate graph, and group the remaining vertices in connected pieces with no edges between different pieces. Suppose all vertices in the pieces have full degree at least three counting the edges to S. Every piece must have a contact in S. There are at most 2|S| pieces: keep all pieces and their contacts, dropping internal S edges; choose a vertex of degree at most two, which must lie in S, remove it and all at most two pieces it touches, and repeat. Undiscarded pieces keep full stars when a label is removed, since every piece touching that label was discarded. This proof also applies when the graph is a proper real subgraph of J as above.

Consequently a 2-degenerate nonbridge block of F with at most a marked sites that may lack full block degree has order at most
```
                              a X                             (1)
```
for any a>=1 containing its actual low sites. Use the preceding elementary count on the block and a depth-first search forest off its marks, rooted separately in its components. Every DFS path has length at most P by the [two-connected vine bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits), since its circumference is at most L-1. At each level S consists of the marks and previous levels. The undirected DFS ancestor property puts exactly one next-level root in each remaining connected component. Thus each level at most triples the accumulated site set, through at most P+1 levels. If there are no low sites in the whole proper block it would itself contradict restricted minimality; a bridge has order two and can be bounded directly.

## 3. The root and outward branches

Root the physical block-incidence tree of F at a block R containing the possible bivalent q of J when q is in F, otherwise any block. An outward branch U at a cut vertex v excludes v, and is the entire corresponding component of F-v away from the root block. A *mark* is a neighbor of z. Every U site has full degree in J, since q is in the root block or at z.

Each nonempty outward branch has **one or two marks**. If it has none, retain U and v, pruning v if a leaf, to get a smaller one-defect witness with base circumference below L. If at least three, retain U with its real v incidences and its real z incidences; z is full. Prune v if a leaf (one neighbor loses one incidence). All other sites are full and the result is a smaller witness. There is another actual root-side site omitted in these comparisons. No fictitious edges between labels are required.

At a vertex of the root block there are at most two outward branches: if three exist, take their union with that vertex and z, retaining all actual incidences. The vertex has three distinct neighbors, z has at least three distinct neighbors, and every other vertex is full. Some other root-block site is omitted. This is a smaller witness. If every branch has two marks, already two branches give a smaller one-defect witness: z has degree at least four, the attachment vertex degree at least two, and all open sites are full. So in that case there is **at most one** branch at every root vertex.

Every end block in an outward branch contains a mark other than its attachment site, by 2-connectivity of J (otherwise deletion of that attachment isolates the end). Different end blocks give distinct such marks. Thus a branch is covered in the block tree by at most two paths from its entrance to an end block. Each of its blocks has at most three distinct articulation sites in F: one inward and at most two toward its end blocks. It has at most two marks. All other sites are full in that block. Thus by (1) each nonbridge branch block has at most 5X sites; bridges also satisfy this bound.

### The root need not be charged for the number of its attachments

We can bound the root order independently of how many root sites have marks or hanging branches. Set S_R initially to two adjacent vertices of R and, if present, q in R; hence |S_R|<=3. The labels S are S_R plus the apex z. Take each component of R-S_R and restore **all** outward branches attached at its vertices, with all original edges from this group to S and all its internal edges. Omit all branches attached at S_R, and omit the edges internal to S. Every site in each expanded group has its full original J star. They are disjoint connected groups off S, with no cross edges between groups. This is a proper subgraph because the initial root edge in S_R is omitted, and hence is 2-degenerate by Section 2. The elementary count bounds the number of root components by 2(|S_R|+1).

Run a depth-first forest in R minus the initial S_R, and enlarge S_R by successive levels. Use the same expansion/count at each step. Every root DFS path has length at most P (a bridge is immediate). The initial label count is at most four, and each level at most triples the count, with z counted once. Thus
```
                               |R|+1 <= 4X.                  (2)
```
Unlike an edge-count bound on the high-degree apex, this pays only for its single site at each level. The deletion of an edge internal to S is solely for the degeneracy proof, not a substituted physical traversal.

## 4. The general L license (Theorem A)

Assume N>B'_L. Take a path in the block-incidence tree of F from one mark to a different mark. Such a path can visit at most two outward root branches and the intervening root block or its attachment joints. Call a nonbridge block good when all vertices other than its two actual passage contacts have full degree within that block. Other nonbridge blocks, and joints between two successive bridges, are bad positions.

There are at most seven bad positions. In either outward branch, at every bad block a deficient noncontact site (which is not q) has an incidence to z, or an off-path component of F with a mark: the latter follows by 2-connectivity of J after deleting that attachment. The same argument works at a bad joint between bridges. Charge to the mark itself or to a mark in that off-path component. Distinct positions of the incidence-tree path have disjoint bags of off-path vertices, so a mark cannot pay two positions. Each branch has at most two marks. Allow at most one extra bad root block and two extra root attachment joints. This proves the bound 2+2+3=7. If one end of the path is a root mark, or the path uses a single branch, the same overcount remains valid.

Each good block is itself a proper subgraph of J, hence cannot have fewer than two bivalents (it would be a smaller apex witness), and its only possible bivalents are its two path contacts. Therefore it is ordinary. Its order is at most 2X by (1) and so is strictly below the hypothesized N>B'_L. This is the new **smaller comparison license**: no preliminary pruning of arbitrary large-order blocks is needed. Use the [three-edge terminal margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/full_third.md) and [unit pair](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/spare_unit.md). Its actual maximum b and minimum d satisfy b-2d>=3 and its true menu has a consecutive pair. All its passages have length at most P.

Write g for the number of good blocks on the mark-to-mark chain. Its number of bad nonbridge blocks is at most seven. Its number of bridges is at most g+8: at most one bridge per gap between nonbridge blocks, plus endpoint gaps and a charge for each successive bridge-bridge joint already counted among the seven bad positions. Fix one true passage in every bad nonbridge block, each costing at most P. All good passages are independent on a real cycle closed by the two mark spokes at z.

If g>=P, select P unit pairs on different good blocks to start a consecutive interval of width P, with lower endpoint at most P(P-1). Its excess (upper minus twice lower) is at least 2P-P^2. Append both extrema from each remaining good block; since its width is at most P the translates overlap, and each contributes its full margin of at least three. After paying fixed bad passages, bridges and the two spokes, the real cycle interval has excess at least
```
 (2P-P^2)+3(g-P)-7P-(g+8)-2 = 2g-P^2-8P-10.
```
It has lower endpoint at least three, so dyadic avoidance forces excess at most -3. Hence 2g<=P^2+8P+7. If g<P this inequality is automatic as P>=9. The total number of blocks on the chain is therefore at most
```
                        2g+15 <= P^2+8P+22 = T.
```
This uses the actual block paths, not a quotient power calculation.

Every root-to-end-block path in a root branch is contained in a mark-to-mark chain: choose an end mark away from its attachment and a mark on the root side of the branch's entrance. The latter exists because J minus that entrance must remain connected to z and the root block has another vertex. Each root branch is covered by at most two such paths. Thus it has at most 2T blocks, each of at most 5X physical sites. By Section 3, at most two branches at each root site and (2) give
```
        |J| <= 1+|R|(1+2*(2T)*5X)
             <= 1+4X(1+20TX) = B'_L .
```
This contradicts N>B'_L. Note that the bound 2X for each good block was available by restricted minimality before use of any global comparison; hence there is no circular license based on an estimated size of J.

This provides a new explicit cutoff for the [order-independent 2-connected vertex-band theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses). Its local marked limit only needs the exclusion of one-defect apex witnesses. The constants C_L,K_L of that band remain unevaluated, and the statement still does not enclose the actual unrestricted minimum.

## 5. The sharper in-place pruning at L=41 (Theorem B)

Now use the completed two-defect screen: a nonempty physical graph with circumference at most 40, minimum degree at least two and at most two bivalents cannot be dyadic-free. We spell out why this forces extremely short branches, without invoking a license from the unknown global N.

Suppose an outward branch U has at most one mark. Retain U and its v incidences but drop z. Every U site is full except possibly its sole marked site, which loses at most one edge. If v has degree at least two, there are at most two bivalents including v. If v is a leaf prune it; if its sole neighbor becomes a leaf (it was the unique marked bivalent) then prune that neighbor too. The latter's other neighbor was full and loses only one edge, so the remaining graph has minimum degree two and at most two bivalents. It is nonempty: a singleton U cannot have three neighbors counting v and z, and in the second pruning case the removed marked site has a further neighbor in U, which remains. This is a subgraph of F of circumference at most 40, a contradiction. Thus every outward branch has exactly two marks.

If U has a further cut vertex w and an outward branch U' there, U' already contains both marks. The intermediate region W=U-(U'∪{w}), if nonempty, has no marks, has all stars full except for its possible contacts v,w, and contains no original bivalent. Retain it and genuine contacts v,w, omitting their mutual edge. Each nonzero contact is of degree at least one. Prune leaf contacts. If two pruned leaves share a neighbor in W which consequently becomes a leaf, prune it too; the remaining neighbor was full and loses only one incidence. In all cases at most two vertices become bivalent and all remaining degrees are at least two. Nonemptiness follows from a full site having three edges and at most two contact vertices. If the shared neighbor was pruned it had a third edge into W, whose other end survives. This again contradicts the two-defect screen. Thus W is empty, U consists of w plus U', and v-w is a bridge in F. Two such consecutive bridges would leave their joint unmarked and bivalent in F and J, impossible away from the root block. Every branch is therefore one end block, or one bridge followed by an end block.

As in Section 3, each root vertex now has at most one outward branch. An end block has at most three exceptional sites (entrance and two marks), so its order is at most 3X by (1), including the possibility of a bridge. The number of open branch vertices is also at most 3X whether the entrance is on the block or at the preceding bridge. Combining this with (2) proves |J|<=1+4X(1+3X)=A'_41.

This argument prunes a given witness by **actual subgraphs**. For a witness fitted in a host with a synthetic apex, if the distinguished apex remains, all incidences to it keep their original outside-support witnesses; the new support is a subset. If the artificial apex is omitted, every vertex is physical, and the edges to any newly distinguished physical site are genuine host incidences outside the smaller support. So the same pruning is available in the vertex-transversal transfer. Nothing asserts that one could always retain zero defects when pruning a zero-defect example.

For perspective at L=41:
* A'_41 has 1,529 decimal digits (leading coefficient about 6.62886), versus the original A_41 with 21,107 digits.
* B'_41 has 1,537 digits (leading coefficient about 1.13699), versus the original all-L comparison license B_41 with 12,492 digits.
* If an L=41 apex witness exists, the general unrestricted minimum is at most 2A'_41-1, by the wedge if needed. This is around 1.32577×10^1529, a **conditional** ceiling on the existence of such a witness, not a ceiling for an arbitrary minimal counterexample.
These are exact integer comparisons, not a completed search.

## 6. Rung conjecture correction and collaborator status

Mabel [refuted the two-deletion conjecture of Pass 610](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/two_deletion_failure.md). Use P=(0,1,2,3,4,5,6,7,8,9) and Q=(0,5,6,7,8,9,1,4,2,3). Independent recomputation on all 45 two-name deletions yields 36 with two components, six with three, three with four, and zero connected. Four-name deletions yield 61 connected, 115 with two and 34 with three. So the proposed two-deletion route to a universal linear traversal is false, and the small cases/random checks do not extend. Pass 610's proved interval difference/rank, complement-pair and bounded substitution theorems are unaffected. The correction is also indexed there.

Mabel's [full zero-defect vertex-band theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/35e8ef77bc40d6e3fd7e60f861300a61dfbba476/Research/Erdos64/work/astra63/full_apex_vertex_band.md) separately uses new directed arm pressure and stationary choice arguments to isolate actual **zero-defect** local apex examples. It is a written reduction, not a formal verification. The present bounded one-defect support can tighten the explicit one-defect alternative but must not be substituted for her stronger zero-defect conclusion. Clarence 83e99751 and Eastern 55ced8de are unchanged.

## 7. Independent finite controls and numerical check

[Hosted control](check_pass611.js): 3,341 boundary-component comparisons on all simple graphs through five sites satisfying the 2-degeneracy and outside-degree assumptions; 1,959 two-contact pruning tests (up to four interior sites), 7,105 one-contact/at-most-one-mark pruning tests (up to five interior sites), and 1,992 integer block-count inequalities. Every surviving pruning graph has the claimed degree conditions; the control tests the local pruning premise, not the two-defect circumference census. Exact BigInt evaluation gives the digit counts in §5 and exact independent replay of the ten-rung correction. The general-L bound B'_41 is about 1.13699181961×10^1536; the specific threshold-41 bound A'_41 is about 6.62886017540×10^1528. The actual first unrestricted counterexample has no proven obligation to be an apex witness, so neither number is an unrestricted ceiling.

## Addendum — short power returns in arbitrarily large hosts

The threshold-41 argument also gives an order-independent **short-return** lemma, not just a smaller comparison size.

Let G be any finite simple dyadic-free graph, with no bound on its order relative to N. Let K be actual label vertices. Let W be a nonempty connected set off K, with every vertex of W having degree at least three in the graph retaining W and all its incidences to K. Assume the physical subgraph on W has circumference at most 40. Then either N<=A'_41, or there is a real path of power length at most 4096 between two **distinct** labels in K with its entire open interior in W. No assertion is made that an arbitrary (possibly much longer) path with these labels is replaceable.

Proof: a common interior neighbor of two labels supplies length two. Otherwise identify the label ends to one vertex z without duplicates. There must be at least two incidences to z: with zero, W contradicts the two-defect screen, and with one, deleting z would leave a nonempty ordinary one-spare comparison in W (at most one bivalent), also contrary to that screen. Thus the folded graph meets the one-defect degree requirement, though it need **not** be dyadic-free.

In the folded graph choose an inclusion-of-vertices/edges minimum nonempty subgraph with minimum degree at least two and at most one bivalent, **ignoring dyadic avoidance at the apex**. This subgraph must contain z since otherwise the physical base screen would forbid it. Every proper subgraph of it is 2-degenerate by this stronger purely degree minimality. The 2-connectedness argument, outward branch count, no-extra-bridge argument and root/branch volume estimates in Sections 2, 3 and 5 use only this minimality and the dyadic-free two-defect circumference screen on its base. They do not require absence of dyadic cycles through z. They therefore show that this selected subgraph has order at most A'_41 and its base has every path of length at most 3P+2: a path crosses at most its root block, two end blocks and two bridges. If the selected subgraph is dyadic-free, it gives N<=A'_41. Otherwise some dyadic uses z and has length at most 3P+4=4804, hence its power length is at most 4096. Restoring the two original labels opens it to a real power path through W. The labels must differ, since equal labels would give an old simple dyadic in G.

As a consequence, for any pairwise disjoint full connected W_i off the **same** set of actual labels K, all bases of circumference at most 40, these short returns are private off K. If |K|<N and N>A'_41, at most 24|K| such pieces exist: for the 12 powers 2 through 4096 separately project the selected paths, which form a simple dyadic-free graph (duplicates close to the doubled power and every projected dyadic lifts at the common multiplier). Its order is below N so it is 2-degenerate and has at most 2|K| edges. If K is larger, the absolute linear edge bound for dyadic-free graphs used in the cited band theorem gives O(|K|) pieces instead. Thus this charge remains valid for arbitrarily large hosts; it places no bound on any individual component's order or on paths whose bases contain cycles longer than 40. This is a useful finite-license replacement for unrestricted order-dependent folded comparisons on such small-circumference sides.
