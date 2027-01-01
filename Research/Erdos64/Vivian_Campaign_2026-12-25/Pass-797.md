# Pass 797 — Exact rooted cubic carving order and a triangle-independent vertex charge

1 January 2027 UTC. **Erdős #64 remains OPEN.** The remaining obstacle after Pass 796 was that the complete carving-width-five theorem used a dominated cover and gave no rooted order bound. We now compute a **closed exact cubic-only target-complement grammar** without strict signature-subset replacements. Its full dependency graph is acyclic and every state has rigid physical order. A cubic rooted fragment of carving width at most five has at most 45 vertices (30 with four ports, 15 with three). This lets us retain **all triangles** in the Pass 791 hull and yields a triangle-independent radius-free vertex charge in arbitrary-degree minima. The absolute ceiling is not yet established.

## 1. Exact rooted fragment theorem

A fragment is a finite nonempty simple graph P with labelled pending edge stubs at actual vertices; every vertex has degree exactly three counting its stubs. Its rooted carving parse starts with single degree-three vertices and successively joins disjoint children along paired stubs, leaving the other stubs exposed. The width is the largest cut size, including the final cut. The outside endpoint of a stub is not a fragment vertex.

Any such fragment of rooted carving width at most five avoiding C4,C8,C16,C32 obeys
\[
\boxed{
\begin{array}{c|ccc}
\text{final stub count}&3&4&5\\ \hline
\text{maximum physical order}&15&30&45.
\end{array}}
\tag{1}
\]
No such fragment has cut zero, one or two. Multiple stubs may share a physical endpoint. Terminal five-stub fragments are included even if they could not be extended in the width-five class. Triangles are permitted.

### Exact equivalence and terminal invariant

Use the physical endpoint partition g and, for each matching M of an even subset of the stubs, the exact length mask V(M) of vertex-disjoint physical path families (through length 31; zero-length turns at actual shared endpoints allowed). Its target-complement W(M) records an outside length x if an inside price s satisfies s+x+2r∈{4,8,16,32}, where r is the number of pairs and x excludes the 2r crossing edges. The empty matching has its fixed unit mask.

We use equality of g and W under stub relabeling from [Pass 163](Pass-163.md), not strict signature-subset substitution. Equality is compositional in both directions. For a proposed parent family with 2r external endpoints and k used joining edges, a child's 2r' external endpoints satisfy 2r'≤2r+k; hence the other child's path prices plus the joining edges and parent exterior contribution, minus the child's 2r' crossings, form a nonnegative outside contribution to that child. Equality of W supplies an actual path family with the same matching and some target-compatible length. Apply to both children. For an internal target cycle do the same with no parent endpoints. The endpoint partitions preserve the duplicate-edge test. Thus the existence of a target in a join and the resulting complement class are invariant under equality, even if raw masks differ at irrelevant lengths.

The exact matching join traces the disjoint physical path-pair connections through selected join edges. Parent paths may contain no closed circuits; the cycle rejection screens a single closed component (submatchings separately cover cycles using only some available pairs). Enumerate all connected-stub subsets on both children and all pairings by sorting the left selected stubs, permuting the right selected stubs, and fixing order of unused stubs up to later parent canonicalization.

We use the numerical terminal cover lists from [Pass 166](Pass-166.md), final WidthFiveFullTargets10238.json, but check their invariant again on every state of the new bank. For cut three/four every pair's complement mask contains one listed minimal mask; for cut five every chosen triple of stubs contains one listed triple of complement masks up to permutation and inclusion. A cut-five representative is terminal if every raw pair mask intersects all the listed cut-three/four masks and no chosen raw triple of pair masks admits a bijection with any listed cut-five triple making all three intersections zero. Any allowed join of a five-stub child against a three/four-stub sibling uses at least two cross edges; against five stubs at least three. This terminal test therefore forces some real two-crossing-edge target cycle against any sibling satisfying the pair/triple invariant.

The new closed grammar and these checked numerical lists suffice to license the pruning: in a smallest uncovered actual target-free parse, both smaller children already have exact classes in the final bank. A terminal child cannot legally join the covered sibling, using the checked cover and compositional equality. Otherwise both are active and their join is in the complete enumeration, a contradiction. A zero-cross-edge join cannot be the first omitted parent because both smaller cuts are at least three and their sum exceeds five. The enumeration tests all low-cut parent outputs (none occur). Unlike the older dominated cover, this is an exact grammar closed under quotient **equality**, including its full production graph; the final terminal lists provide a finite test, not a volume substitution.

## 2. Exact closure and order rigidity

Start with one cubic leaf of cut three. Enumerate every unordered pair of reachable active classes including self-pairs, every admissible cross-stub count and labelled pairing. Register all exact classes reached, terminal roots included, and every allowed production triple (two child IDs, resulting parent ID) even if its parent class already exists. No signature-subset deletion, deadline, or state/proposal cap. The complete execution, followed by a standalone replay, obtained:

| Quantity | Count |
|---|---:|
| Exact classes | 1,354 |
| Active / terminal | 837 / 517 |
| Unordered active pairs | 350,703 |
| Labelled join trials | 133,379,612 |
| Accepted labelled outputs | 10,644 |
| Distinct production triples | 7,070 |
| Parent cuts 0,1,2 | 0 |

Add the directed dependency arrows from both children to the parent of each production. Topological sorting visits **all 1,354 states**. Thus there is no pumping cycle in this exact grammar. A leaf has order one; in topological order compute the minimum and maximum physical order over all productions by adding the two child orders. This is valid because the children are disjoint real vertex sets, no vertex identification is performed, and exact equality covers every real derivation. Every one of the minimum and maximum values is identical, and every first stored representative has the same fixed order.

| Cut | Active classes | Terminal classes | Maximum active order | Maximum terminal order |
|---:|---:|---:|---:|---:|
|3|5|0|15|–|
|4|67|0|30|–|
|5|765|517|37|45|

This proves (1). Reconstruct an order-45 state through its actual pairings and canonical permutations, recursively taking disjoint copies (raw masks matched exactly). The literal witness has 65 internal edges, five stubs and degree three at every vertex counting stubs. Independent simple-cycle enumeration on the 45 sites takes 3,688,144 calls and finds 228 cycles, lengths only 3,5,6,7,9,10,11,12,13,14,15, none of the four forbidden lengths. The order-45 bound is attained for this grammar. This is a **fragment**, not a closed minimum-degree-three counterexample. Its complete edge list and stubs are in the receipt.

## 3. Apply the bound to an arbitrary-degree hull without marking triangles

Let W be any nonempty connected dyadic-free graph, w its order, and root arbitrarily. Use the original canonical shortest-path dominator tree D. Let X be the long mergers (mandatory jump≥5), E the deep horizontal edges (mandatory LCA height>2), \(S=\sum_v(\deg_W(v)-3)_+\), \(Q_3\) the physical three-neighborhood of all high-degree vertices, and Z all degree-below-three sites with extra marks allowed. Mark the root and Z, Q_3, every X site and all its actual inward parents, and both endpoints of every E edge. **Do not mark triangles.** Denote the resulting mark set M, m=|M|, and its rooted D hull H of order h.

The number of high sites is at most S and the sum of their degrees at most 4S. A shortest route from the high-site set has only low-degree sites after its first edge, each with at most two additional onward incidences. Thus \(|Q_3|\le S+7(4S)=29S\). Marking each X and its inward parents pays at most \(4|X|+S\). Consequently
\[
                   \boxed{m\le1+|Z|+30S+4|X|+2|E|.}             \tag{2}
\]

For a child c of H outside H, its entire descendant subtree I=D(c) is outside H. Every vertex of I has degree exactly three in W and lies outside Q_3. The triangle-inclusive shallow base of [Pass 796](Pass-796.md) deletes only incoming long edges and deep horizontal edges; these have both endpoints marked in H. Thus every actual star of I is unchanged in that base.

The nonroot carving refinement of Pass 796 works within I even when the surrounding graph has arbitrary degree. To check locality: for an ordinary index a∈I, any crossing edge of its D subtree in the shallow base apart from the actual parent edge starts at a or at one of its ordinary children. The crossing short mergers via such children are rooted at a's parent p. Their other relevant branch sites are at distances at most three from a (p, sibling, sibling's child). All these sites have actual degree at most three since a∈I is outside Q_3. The shallow horizontal crossing calculation has the same locality. Hence the physical cut bounds and short-merger multiplicities of Pass 796 apply: ordinary non-first-level cut≤4, ordinary first-level cut≤5, short-merger cut exactly its two or three incoming edges. A long site cannot lie in I. At a nonroot index of I, its ordinary children number at most two and its short-merger children have two incoming edges into those actual child branches, since a is low-degree and nonroot. Absorb each such short atom into one of the children (cut unchanged); the remaining local quotient has a, the exterior atom and at most two ordinary child atoms. A cherry with a and a child has cut≤3+4−2=5. Thus all local refinements have width≤5. Glue the local carving trees, with the single formal exterior leaf for the real cut of I.

The resulting fragment has exactly the vertices of I, not the union of some boundary bag labels. Each real vertex has degree three counting its pending cut edges, and the exterior leaf accounts for those stubs. All its internal simple cycles are actual W cycles. By (1), |I|≤45. An ordinary non-first-level c has |I|≤30. A short two-parent c would be a cubic fragment at cut two, which the now-complete grammar excludes. A short three-parent c has cut three and |I|≤15; its ancestor must be the original root, since a low-degree nonroot needs an inward edge and cannot have three outward branches. A high-degree anchor of this short jump would have marked c via Q_3. At most one root triple merger exists (Pass 784). Therefore the only short fringe possible is at most one such triple fragment.

There are at most \(2h+1+S\) ordinary off-hull roots, since each is an actual outward child of an index of H, nonroots having at most 2+s_v outward slots and the root at most 3+s_o. At most three first-level roots can occur outside H: if the root is high all first neighbors are marked, otherwise it has degree at most three. Thus give a budget 30 to all ordinary roots, plus at most 45 in total first-level premium, plus at most 15 for the short triple fragment. All indices are in H or exactly one fringe. We obtain
\[
                    \boxed{w\le61h+30S+90.}                    \tag{3}
\]
For an actual edge-minimum one-defect or ordinary minimum, high vertices are independent by edge deletion; in any induced W of that host, high vertices still have only degree-at-most-three neighbors, all in Q_3⊂H. Thus \(S\le3|Q_3|\le3h\) and
\[
                         \boxed{w\le241h.}                      \tag{4}
\]
Unlike the earlier triangle-free rooted bag theorem of Pass 791, this works with arbitrary-degree surroundings and all triangles retained inside the full-star off-hull fragments.

## 4. Radius-independent vertex charge and the separator bridge, now without triangle count

Repeat the actual geodesic bank of [Pass 794](Pass-794.md): an ordinary chosen BFS tree's union of root-to-mark physical geodesics contains H and partitions into at most m disjoint actual geodesic paths (one continuing child per index). For the 2-connected true one-defect minimum they lie in a nonbridge block. The earlier all-scale path theorem gives \(n/241\le C n^{1-\delta}m^\delta\), with n=N and at most one low original site d. The same argument for the ordinary minimum of order≤2N−1 uses the two-limb comparison of Pass 694 if it has a cutvertex (split one path, losing at most its cut-site occurrence). By (2), for either actual minimum,
\[
                    \boxed{n\le C_0(1+d+30S+4|X|+2|E|).}       \tag{5}
\]
The constants are absolute, but not evaluated (all-scale exponent/constant). This holds at every root and has **no radius, circumference, or triangle count**. In a cubic minimum, arbitrarily many triangles cannot pay the exceptional-mass charge: a linear number of actual long mergers or deep horizontal contacts must exist. For arbitrary-degree minima, high-degree surplus is the other actual payment. An absolute upper bound or sublinear upper bound on the remaining charge in a suitably rooted minimum would establish a finite unrestricted ceiling; that step is not proved.

The local block and separator conclusions also transfer. In each connected induced W of the true 2-connected minimum, mark every actual exposure and original low site as Z. Split K paths at actual block transitions as in Pass 794: at most m+b_W nonbridge-block-contained pieces, losing at most m+2b_W sites, where b_W counts all its blocks including bridges. Applying all-scale coverage inside W and (4) gives \(m+b_W\ge\gamma' w\) with absolute positive \(\gamma'\). The simultaneous exterior forest block bill of Pass 794 is independent of our mark definitions: for proper connected induced regions sharing only marked vertices, their total old boundary budget z_*≤n implies total block count \(b_*\le C\sqrt{n z_*\log(2+n/z_*)}\). Hence in the arbitrarily deep fixed-depth sparse separator banks of Passes 747–748, almost all retained private volume lies in connected components where **every root must have a positive fraction of the new private exceptional marks**, on choosing the old boundary fraction sufficiently small. This is the previous Pass 794 argument with the new local m+b bound, trimming roots and old exposure marks as before. No private triangle count supplies these exceptions.

For an actual complete induced ball of size w, rim a_r and induced exception charge \(A_r=30S+4|X|+2|E|\), the corresponding quantitative inequality is
\[
                w\le C\{1+A_r+\sqrt{n(a_r+d)\log(2+n/(a_r+d))}\}.
\]
The earlier delayed-return alternative remains valid with the new A_r: small charge plus a slow completed block of layers forces linearly many actual blocks of full-star serial chains whose outside return has not yet activated. This genuinely strengthens the general radial program but does not establish uniform fixed-block expansion.

## 5. Reproducibility and scope

[Exact grammar checker](check_pass_797.js) embeds the earlier audited terminal mask lists and verifies the cover invariant on every new cubic profile, exhausts exact candidate joins and checks the topological min/max volume recurrence. It reconstructs and independently enumerates cycles of the actual order-45 witness. [Physical geometry controls](check_pass_797_geometry.js) test arbitrary-degree induced regions and the triangle-inclusive off-hull cuts/refinements: 1,850 connected fixtures, 80,790 vertices, 10,527 high-site occurrences, 3,430 triangles, 368 actual off-hull fragments (five triangles in those fringes), and proper port/refinement sizes. These latter fixtures need not avoid all larger dyadics and test geometry, not the separate rooted theorem. [Receipt](check_pass_797.txt) has both exact runs. No end-to-end Lean formalization. The unrestricted radius floor stays six, restricted radius-six order window 60–120 remains, and no numerical absolute unrestricted ceiling or full proof is asserted. Native Dot compute only.
