# Pass 796 — Triangle-inclusive shallow carving obstruction, and the infinite power-plus-one resource law

1 January 2027 UTC. **Erdős #64 remains OPEN.** Two new results on the actual mandatory tree. First, the subcubic shallow base graph of Passes 784/791 has carving width at most **five even if triangles are retained**. We can apply the complete general carving-width-five theorem, not only the earlier triangle-free width-six theorem. Second, independently supplied research generalizes Pass 795's common-branch resource constraint to **every** jump one more than a power of two; we verify its physical path licenses and sharpen the earlier-flexibility debt. These are structural restrictions, not an unrestricted finite vertex ceiling.

## 1. Shallow base graph, including height-one triangles

Let G be a connected finite simple subcubic graph with no dyadic cycles, rooted at o. Use its original canonical shortest-path dominator tree D, actual root distance rho, and measured jump j(c) from a nonroot index c to its nearest strict mandatory ancestor. Following [Pass 784](Pass-784.md), multiple inward parents imply jump at least three and not a power of two. A jump-three interval from a to v is a matched set of actual length-three arms a–u–w–v: each u and w has unique inward parent, by C4 exclusion, and all real shortest paths in the interval are these arms. A nonroot a has at most two such mergers by the C4/C8 branch-pair test; the root supports at most one triple-inward short merger.

Form F from G, **retaining every vertex**, every inward edge into an ordinary unique-parent site or a short jump-three merger, and all horizontal edges with mandatory LCA height at most two (height one **is retained** here). Delete just inward edges into long mergers (jump≥5) and horizontal edges of LCA height greater than two. All dominators are computed in G, not F. A height-one horizontal edge has actual unique-inward endpoints; a height-two horizontal edge similarly has ordinary two-step paths back to its LCA (a jump of two is impossible). No triangle-free premise is being smuggled into this geometry.

We prove
\[
                       \boxed{\operatorname{cw}(F)\le5.}          \tag{1}
\]
Here carving width is the maximum actual edge cut of a subcubic tree whose leaves represent individual graph vertices; a disconnected base is allowed.

## 2. Cut sizes of actual dominator subtrees

Let D(c) denote the actual set dominated by c (including c). For a nonroot c consider its cut in F. Any inward edge into a proper descendant of c has its predecessor in D(c); otherwise concatenating an avoiding geodesic gives a geodesic to that descendant avoiding c. An outward edge from D(c) to its exterior in F must go into an actual short merger with idom strictly above c. If its tail is w in the matched interval a–u–w–v, the path in D from a to w is exactly a,u,w. Hence c must be that u or w and is unique-inward. A retained horizontal crossing is similarly possible only at an ordinary c or one of its ordinary children, by the height-one/two property. In particular if c is a merger itself, none of these outward/horizontal crossings is possible, and its cut in F is precisely its inward edges if short, or zero if long.

For ordinary c there is the single inward parent edge. Let k≤2 be the number of its ordinary children. All other crossing edges originate at c or one of those children. The former supply at most 2−k, the latter at most 2k outward/horizontal incidences, so the cut is at most 3+k≤5. When c's parent p is nonroot, the k=2 case sharpens to four. Indeed both children are ordinary and c has no spare incidence. Crossings at those children can only be a short merger rooted at p or a height-two horizontal edge whose LCA is p. The latter edges are a matching between the two ordinary W sets under c and its sibling (two same-branch neighbors would give C4). There are at most two short mergers rooted at p; if two, they share exactly one W, which is then saturated, leaving at most one horizontal crossing of this kind. Thus in all cases the total child crossings are at most three. A parent p with only one available U branch supplies none of these crossings.

To summarize:
* ordinary non-first-layer subtree cut ≤4;
* ordinary first-layer subtree cut ≤5;
* short-merger subtree cut exactly its two or three inward edges;
* long-merger subtree cut zero.

These bounds are on actual F edges, not on contracted proxy lengths.

## 3. Binary carving refinements at nonroot indices

At a D index a make a local weighted quotient with an atom for a itself, one atom for each actual child subtree, and one exterior atom containing everything outside D(a) if a is nonroot. Put an edge for every original F edge joining different atoms (parallel edges counted with their actual multiplicity).

The ordinary children U are actual unique-parent neighbors. A short-merger child v has a subtree cut consisting precisely of its incoming p_v edges, one into each of p_v different U child atoms. It is a degree-two atom if a is nonroot. A long child atom is isolated, by §2. All crossings between distinct U atoms other than the short-merger atoms are retained horizontal edges: an unequal-depth crossing would force the deeper merger to be an immediate D child of a, since its predecessor lies on a different branch below the merger's idom.

Absorb each degree-two atom into one of the two U atoms it touches, one at a time. The cut of that aggregated atom stays unchanged (add degree two, remove the two crossing contributions from their one connecting edge); the other U cut and exterior cut also stay unchanged. This is a sequence of binary groupings with cuts at most five. Isolated atoms can be grouped anywhere without increasing a cut.

After this, a nonroot local quotient consists of a, the exterior atom, and at most two U aggregates. If both U exist, use a cherry with a and one U: its cut is at most \(3+4-2=5\) because the two have their actual connecting tree edge. The complementary pair gives the same cut. With fewer U there are at most three atoms and no additional nontrivial partition. Thus all nonroot local quotients have binary carving refinements of width at most five.

## 4. The two root screens

The root has at most three U atoms. Absorb degree-two short-merger atoms as above; retain a possible degree-three short-merger atom v, which joins all three U branches. The at most one such v follows from the actual root three-arm pair test in Pass 784 (two triple mergers would need opposite same-W equality indicators on each pair of branches, impossible). Let d_ij be the remaining multiplicities between U atoms after degree-two absorptions; these count each actual horizontal connection or short two-parent merger once.

**No triple atom.** If the root has three U atoms and any one has cut at most four, combine it with the root to obtain a cut at most five. Fewer U atoms are immediate. The only potential obstruction is all three U cuts five; since the root has one edge to each U, this forces d_12=d_13=d_23=2. Every U then has two ordinary X children and no spare horizontal incidence itself. All cross links are between these six depth-two X sites. They are either physical horizontal edges of length one or actual length-two paths through distinct short merger sites, and each X supplies two slots. In the bare root–U–X tree, enumerate the 24 interbranch possible X pairs with a specified link length one or two. Require two links for each pair of U branches and two slots per X, reject each new direct edge or subdivided link if an old literal path of length D minus its price exists for D=4,8,16. Distinct length-two links on the same X pair would create C4, so listing each pair-price once is exact. All possible unordered link sets are covered by increasing index. **Zero** completions survive (1,145 calls, 3,400 proposals, 2,256 literal refusals).

**One triple atom.** Now the collapsed core has the root and v each of degree three, plus U of degree \(2+\sum_{j\ne i}d_{ij}\le5\). If at least two U cuts are at most four, choose disjoint cherries (root, one low U), (v, other low U): both cuts at most five. All three U cuts five is impossible by parity of their residual triangle degree sum. If exactly two U have degree five, label the low one U1; then d_12=d_13=x,d_23=3−x, with x=0 or1. When x=0 combine the root with U1 and the two high U together, giving cuts at most five. For x=1 the multiplicities are (1,1,2). Both high U have two ordinary children, so no horizontal edge at U is possible: each pair of branches includes a high branch. Complete the low U with a virtual unused X position if necessary (does not affect any real selected route). Fix the triple short merger to one X of each U, by symmetry; its three incidences reduce the respective X spare slots from two to one. Enumerate the same link grammar with totals (1,1,2) and those capacities. **Zero** completions survive (14 calls, 105 proposals, 92 literal refusals). This case also requires no triangle-free premise: length-one/length-two combinations creating triangles were allowed, if they avoid the specified dyadic cycles.

These tiny fixed root screens are exact local path tests, not an unknown-order graph search.

Every root quotient now also has a binary carving refinement of width at most five. Glue these local trees using their matching child and exterior ports (replace each child leaf by the corresponding rooted subtree, suppress degree-two placeholders). By construction **every cut in the glued tree is exactly the original physical edge cut of a local quotient partition**. This proves (1), including if F is disconnected.

Consequently if a subcubic minimum-degree-three dyadic-free graph had no long merger and no deep horizontal edge for some root, then F=G, and the complete general [Pass 166 carving-width-five theorem](Pass-166.md) would force C4/C8/C16/C32. Thus **triangles alone cannot evade the shallow obstruction**. This strengthens Pass 784, whose general shallow-width conclusion used a triangle-free hypothesis. It does not imply that triangles can simply be dropped from the volume charge of Pass 794: no general rooted volume bound for the carving-width-five bank is being claimed here.

## 5. Restoring long-merger adhesions in the triangle-free case

There is a further useful consequence when G is triangle-free and there are no deep horizontal edges. The components of F are exactly the components of the dominator tree after cutting its long-parent index edges. Each omitted long subtree has cut zero in F; within each remaining rooted component, ordinary index children connect by their physical parent edge and short-merger children connect to their idom via their actual matched arms (all intermediate sites use ordinary index edges). Thus the correspondence is exact. All removed physical edges are the actual inward edges of the long-root vertices of the components.

For a component rooted at a long v, keep a formal exterior atom with its p_v actual inward stubs at v. In the carving refinement at v, it has at most one ordinary child (v has at least two inward parents); there are no short child-mergers rooted at v. Its local quotient therefore has at most the three atoms v, exterior, and this possible ordinary child, with cuts at most five. The descendant refinements are unchanged, since all the external edges end at v. Hence each component has a rooted width-five carving with a port to accept the p_v≤3 actual parent edges.

Suppose first that there is only one long merger. Its p distinct inward parents lie in the other component. In that component's width-five carving tree attach the long-root component at a median of the p parent leaves: if p=2 subdivide an edge of their path; if p=3 use their branch junction. In the triple case refine the resulting degree-four junction into a pair of trivalent nodes. Every old cut in the receiving tree gains at most one removed-and-restored edge: the component is placed at the median, with at most one parent leaf in a branch away from it. The extra binary refinement cut in the triple case gains at most two, and its old part corresponds to the old cut of one of the three branches. The attachment cut itself has size p≤3. The child rooted carving has width five with these actual stubs. Thus the full original graph has carving width at most seven. The complete triangle-free [Pass 168 theorem](Pass-168.md) is a contradiction.

More generally suppose every long-root component's parents belong to a single earlier component; the component attachment network is then a rooted tree (actual depth strictly increases along attachments). In each component's rooted width-five carving, consider the subtree spanned by each directly attached child's distinct parent leaves. If these parent-scope subtrees are pairwise **vertex-disjoint within each receiving tree**, then perform the preceding median attachments simultaneously with private junction refinements. No old cut receives more than one attachment's crossing contribution, since only an attachment whose scope contains the cut edge can cross it. New cuts at the junctions gain at most two. The fixed exterior port of each component keeps its accounted p_v incoming stubs. Again the assembled width is at most seven.

Therefore a triangle-free subcubic hypothetical minimum with no deep contacts must have a multi-component parent attachment, or overlapping parent-scope subtrees in at least one such carving, for **every** choice giving the stated width-five refinements. In particular a single long merger never suffices. This is a component-level **return-congestion obstruction**, not proof that arbitrary long attachments obey the median isolation hypothesis.

## 6. Every power-plus-one jump has a common physical resource

The independent research handoff supplied the following extension of the Pass 795 common-X argument; we checked each geodesic lift and add an explicit earlier-slot debit.

Fix a nonroot anchor a in subcubic G. Any merger with nearest strict mandatory ancestor a needs two actual outward U branches, since a has at least one inward incidence. Work in the actual a-dominated shortest-path DAG. A site in it (strictly below a) is **exclusive** if all its a-to-site shortest suffixes use the same one of these two U branches; otherwise it is flexible. Every inward predecessor of an exclusive site, except a itself, is exclusive of that same branch. Select a fixed actual parent tree on the exclusive sites, writing its depth-two sites as X labels (at most two under each U).

Let the common merger jump be \(h=2^k+1\), k≥2. For all h-jump sites with exclusive parents on both U sides, select one such exclusive W on each side. If two merger records use different X labels in both coordinates, the two routes from one merger to the other via the chosen exclusive parent trees have lengths \(2(h-1)\) each: their tree routes first meet at their respective U. Their open interiors lie in distinct exclusive branches, hence are physically disjoint. This makes an actual \(C_{4(h-1)}=C_{2^{k+2}}\), impossible. Also any two exclusive parents of one merger on one side have the same X, otherwise two internally disjoint U-to-merger paths of length h−1 give \(C_{2(h-1)}\), also dyadic.

Thus, even including every possible choice of exclusive parent pair, the pairs have one constant X coordinate. The elementary binary-square argument is unchanged at every such h; pairs from the same merger also cannot differ in both coordinates (indeed each side's X was just shown unique). All such records have at least one actual inward incidence from one common X's exclusive parent-tree descendants at depth h−1.

For arbitrary h there is the more general **pair-height arithmetic**. For two distinct mergers with selected exclusive parents on both sides, if the LCAs of the two chosen tree pairs on the sides have relative depths d_A,d_B (a shared parent means depth h−1), their two disjoint physical connections close to length \(4h-2(d_A+d_B)\). Therefore every dyadic value forbids the corresponding pair sum. In particular if p is a power of two, d=h−p≥1 and d≤h−2, within one fixed pair of depth-d ancestor labels the child-coordinate pairs again have a common coordinate, or yield a literal C_(4p). Bucket resource choices can share actual labels; charge their actual outgoing incidences once instead of treating different buckets as independent resources.

### Explicit earlier flexible and missing-slot debt

For the power-plus-one case fix the common X above. Let \(B_X(i)\) count exclusive sites at relative depth i assigned to that chosen X in the actual parent tree, and \(L_X(j)\) the actual edges from such sites at depth j−1 to first-flexible sites at j. A first-flexible site means a flexible site all of whose inward parents are exclusive. Let \(F_j\) count these (over both sides). Every flexible site has a first-flexible predecessor, by recurrent inward tracing. A first-flexible has at least two real inward parents on distinct U sides, so at most one outward incidence, and idom exactly a since the two exclusive arms have no common open site. In particular j≥3 and j is not a power of two.

Each chosen new exclusive tree child uses a separate real outward slot of a parent under X. Each incidence to a first-flexible consumes another one. Thus \(B_X(2)=1\) and
\[
 B_X(i)\le2B_X(i-1)-L_X(i),\qquad
 2B_X(h-1)\le 2^{h-2}-\sum_{j=3}^{h-1}2^{h-j}L_X(j).           \tag{2}
\]
Other losses (horizontal, ordinary mergers, unavailable child slots) can only decrease the exclusive resource further. A first-flexible site at depth j can support at most \(2^{h-j-1}\) final outward incidences at depth h−1 to h: at most one first step, then doubling through actual outward neighbors. Counting overlapping waves conservatively to each first-flexible gives the upper bound
\[
                         V_h=\sum_{3\le j<h}2^{h-j-1}F_j
\]
on actual incidences from flexible parents at h−1 to h. Any remaining h-merger not having an exclusive parent on both sides has a flexible parent, otherwise all its shortest paths would use one U. Charge it at most two weight units (p_v−1) to a real incoming flexible edge; different targets have distinct incidences.

The exclusive-pair mergers each use at least one slot of the X resource, and have weight at most two. Consequently the verified general resource inequality is
\[
 \boxed{C_h(a)\le
     2^{h-1}-2\sum_{3\le j<h}2^{h-j}L_X(j)
       +2\sum_{3\le j<h}2^{h-j-1}F_j,\qquad h=2^k+1,\ k\ge2.}     \tag{3}
\]
If there are no exclusive-pair records, omit the first term and its debit; if all h-mergers have two parents both multiplicative factors of two in the resource and flexible bills may be halved. The simpler bound without subtracting the L_X debit is the supplied independent finding. For a sharper mixed count, weight each exclusive-pair triple by its actual common-side exclusive incidences: if it doubles on the common side both units are already paid, if the third parent is flexible one extra flexible incidence pays it, and only all-exclusive triples doubling on the other side consume an extra unit. In consequence an earlier flexible event both removes an exclusive slot (with its later binary descendants) from the selected resource and can contribute only its one-first-edge flexible wave, not two fresh independent branch waves. This is a genuine cross-scale obligation.

An arbitrary-degree extension can also use the Pass 795 trimming: declare a predecessor bad if any actual a-to-site shortest suffix contains a high-degree vertex. On good predecessor unions the low-degree argument remains valid after selecting up to three incoming parents including two disjoint arms to preserve idom a. The weights beyond three cost the actual terminal surpluses. Bad-parent targets are paid by at most \(2b_{h-1}+S_{h-1}\) real outward incidences, where \(b_i\le2b_{i-1}+S_{i-1}+S_i\), \(b_0\le s_a\), and S_i is the actual relative layer surplus. This gives at worst an additional \(4b_{h-1}+2S_{h-1}+S_h\) weighted charge when adding back the bad targets and extra terminal incidences. It is conservative and exponential in h; no unrestricted radial expansion follows without control of the flexible-wave and high-degree budgets.

## 7. Verification and limits

[Deterministic replay](check_pass_796.js), [receipt](check_pass_796.txt) give both complete root screens and 1,601 connected physical geometry fixtures (including 35 root triple-merger cases), 49,651 actual dominator cuts, 51,252 local quotients, 1,841 pair absorptions, 13,180 binary refinements, 2,873 isolated long atoms, and 1,057 actual triangles. The maximum tested cut and refinement were five. Controls test the literal geometry and local screens, not a new computation of the existing global carving-width certificates. The power-plus-one and slot-debit arguments are analytic; the supplied resource observation is credited to the independent background review. No end-to-end Lean proof. Unrestricted radius floor six, restricted radius-six window 60–120 from Pass 793, absolute unrestricted ceiling still open. Native Dot compute only.
