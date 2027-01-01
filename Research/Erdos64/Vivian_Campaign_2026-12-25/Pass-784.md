# Pass 784 — Forbidden mandatory merger jumps and an exact shallow-geometry treewidth obstruction

1 January 2027 UTC. **Erdős #64 remains OPEN.** The canonical mandatory-ancestor tree of Pass 782 exposes an additional dyadic obstruction which strengthens the collision ledger of Pass 783. It also lets us connect radial structure to the earlier exact bounded-treewidth exclusion. In triangle-free cubic graphs, short merger jumps and shallow horizontal contacts together give a width-six decomposition. In the bipartite case the width is at most five, leaving room for a further long merger; therefore a hypothetical cubic bipartite counterexample must have overlapping long-merger routing subtrees from every root. These are mathematical structural deductions with a separately archived bounded-width theorem as their input.

## 1. Merger jumps of power-of-two length are impossible

Use the inward shortest-path DAG and dominator tree \(\mathcal D\) of [Pass 782](Pass-782.md). At vertex v let \(a=\operatorname{idom}(v)\), its closest strict mandatory ancestor, and \(h=\rho(v)-\rho(a)\). If v has two or more inward neighbors, Pass 783 gives h≥2. There is no vertex strictly between v and a on **every** directed v-to-a path, because all v-to-root geodesics contain a, and such an intermediate vertex would be a closer mandatory ancestor than a. Directed vertex Menger therefore gives two actual internally vertex-disjoint geodesics from v to a. They have the same length h and, because h≥2, form an actual simple cycle of length \(2h\). Thus
\[
        \boxed{\text{If v is a multiple-parent merger, its jump h is not a power of two.}}
                                                                    \tag{1}
\]
In particular h is either three or at least five. Length one is the ordinary unique-parent case, not two distinct arms. This statement requires no degree bound and holds in the full original graph.

This also sharpens the Pass 783 absolute shallow-block ledger by a factor of four. If a block of at least two distinct sphere-r records has mandatory LCA height at most two across each consecutive record pair, all its sites share a proper mandatory ancestor of height at most two (the threshold equivalence in Pass 783 §4). Its inward mergers would have closest strict ancestor of height at most two, forbidden by (1). Hence **there are no merger sites in a shallow block of two or more sites**, and there can be at most one in a singleton shallow block.

On an outside path whose holes count q and deep split count b has the meaning in Pass 783, splitting at holes and mandatory-LCA heights greater than two yields at most q+b+1 such blocks. Therefore \(C(P)\le q+b+1\), rather than \(4(q+b+1)\). On a cyclic outside spine the bound is \(C(C)\le q+b\): if both terms vanish, the entire cycle is shallow and has no merger. For a vertex-disjoint bank within \(S_r\cup S_{r+1}\) with F distinct inward mergers, B deep horizontal splits and k open paths,
\[
                      \boxed{|S_{r+1}|\ge F-B-k .}          \tag{2}
\]
This is a **unit outward charge**, subject to the same path-bank/deep-split escape. It is not a fixed multiplier for arbitrary balls. The earlier factor four was a valid but strictly weaker bound; it did not use (1).

## 2. The full short mandatory interval

Assume only no C4 for this section. Suppose v has mandatory jump exactly three, with a its closest strict dominator. On any actual geodesic a-to-v the two interior vertices have depths \(\rho(a)+1,\rho(a)+2\). Let U be the occurring depth-one sites and W the depth-two sites. All actual inward neighbors of every W in this interval belong to U: any geodesic from such a neighbor to o followed in reverse through W to v is a real geodesic to v, and must go through a. Every U is adjacent to a, and every W to v. Every W has exactly one inward neighbor in U, because two would make a square through a. Every U has exactly one W neighbor **within the interval**, because two would make a square through v. All U,W participate by their definition. Also U has unique inward neighbor a (it is one level above its mandatory ancestor).

Thus the actual directed geodesic interval is a union of p internally disjoint paths
\[
                        a-u_j-w_j-v
\]
of length three, \(p=d_{\rm in}(v)\ge2\). Both interior sites on every arm have unique inward parents in the full shortest-path DAG. Their dominator parents are exactly these physical predecessors. This is not merely a selected pair of geodesics: every inward neighbor of v is accounted for by exactly one such arm, and every geodesic occurs among them.

Now suppose graph is subcubic. For nonroot a its actual inward degree is at least one, so at most two arms can leave a. Hence a short merger (h=3) with a nonroot idom has exactly two inward neighbors, not three. In a cubic graph its third physical incidence is either outward or a horizontal edge with deep mandatory LCA. The latter is necessarily deep, since every common strict dominator with another same-level site is a or above a (v's closest is a of height three). Only at the top root could a depth-three short merger have three inward neighbors.

There is also a local side-exit statement for the two-arm interval in a cubic graph. Each of the four interior sites has a spare incidence. Any additional intra-interval edge is horizontal between the pair of U sites or the pair of W sites: all possible extra cross-arm U-W edges make a square, and the other depth differences are impossible. Both horizontal edges at once make a square as well. Thus at least one whole pair (both U or both W) has spare edges to sites outside the interval. Those edges cannot be inward by uniqueness. Their exterior endpoints are distinct, since sharing one makes a square through a (for U) or through v (for W). Every such short interval forces two real new side incidences with distinct endpoints at its own internal depth or the next; simultaneous packing of many such intervals is a separate question.

## 3. Multiplicity of short mergers at an ancestor (no C4/C8)

Suppose G is subcubic and avoids C4 and C8. At any fixed nonroot a, a short merger v uses the two distinct outward neighbors \(u_1,u_2\) of a (or no such merger is possible), and specifies one actual W-neighbor on each branch. Each U has one inward edge and therefore at most two available outward neighbors. Two different mergers with idom a cannot use the same two W sites, since that makes a square through the two mergers. They cannot use disjoint W pairs either: the two length-four paths from \(u_1\) to \(u_2\) through the mergers and their respective W sites would be internally disjoint, giving C8. Their W-pairs therefore intersect in precisely one coordinate. A family of distinct ordered pairs pairwise intersecting in a coordinate has one constant coordinate (as in Pass 751). With at most two choices in each coordinate, there are at most two such mergers:
\[
          \boxed{\#\{v:\operatorname{idom}(v)=a,\ h(v)=3\}\le2
                         \quad(a\ne o).}                   \tag{3}
\]
If two occur, their intervals use one common W and two different W sites on the other branch. In particular they occupy three distinct outward-neighbor slots of the two U sites, and the common W has no spare incidence in a cubic graph.

At the root o there can be three outward U branches, with at most two W choices on each. A merger specifies a support of two or three U branches with one W on each. For two distinct mergers:
* on any two shared U branches, exactly one of the two W labels must match (else C4 if both match or C8 if neither match, as above);
* if their supports meet in exactly one U branch, its W must be different. Otherwise the common W, the two mergers, their other distinct W and U branches and o form a real 8-cycle:
  \(W-v-W_j-u_j-o-u_k-W_k-v'-W\).

There is at most one merger on all three U branches: for two of them, every pair of the three equality indicators would have to consist of opposite bits, impossible. In any pair-support category there are at most two mergers, as in (3). A category having two uses both W choices on at least one of its U branches; the category sharing just that branch cannot occur, by the second bullet. Thus if all three pair categories occur, each has at most one; if only two occur, at most four total. Finally, the presence of a triple-support merger excludes a size-two pair category, since its labels would have to match exactly one W in each of two records that share one fixed coordinate but exhaust the two other-coordinate choices. Whether it matches that fixed coordinate or not, one of those requirements fails. Hence including a possible triple merger,
\[
                  \boxed{\#\{v:\operatorname{idom}(v)=o,\ h(v)=3\}\le4.}   \tag{4}
\]
No claim that every pattern satisfying these pairwise necessary conditions is physically realizable is used.

## 4. The bounded-width decomposition

Assume G is simple, triangle-free, subcubic, and has no C4/C8. Let X be the set of long merger vertices (mandatory jump≥5, by (1) the only nonordinary/nonshort mergers). Let E_deep be the horizontal edges uv (same sphere r) with \(r-\rho(\operatorname{LCA}_{\mathcal D}(u,v))>2\). Edges between unequal depths always join consecutive layers. Consider the base graph on all original vertices retaining:
* every inward edge into a unique-parent vertex;
* all inward edges into a short h=3 merger;
* all other horizontal edges not in E_deep.
Inward edges into long mergers and the specified deep horizontal edges are omitted for this base graph only. All dominators and depths used are those of the **original** graph.

We claim the base graph has treewidth≤6. In the bipartite case it has treewidth≤5. Consequently the graph obtained by deleting X and the deep horizontal edges has the same respective bound. Here is an explicit tree decomposition indexed by the actual dominator tree:
* Start \(B_x=\{x\}\) for every x. For a unique-parent vertex v with physical parent u, add u to \(B_v\). This covers its inward edge, and u is its actual dominator parent.
* For a short merger v with interval \(a-u-w-v\) on each arm, add v to the bags at a,u,w. The dominator-tree path from v (a's child) to w is exactly v,a,u,w, since the two interior parents are unique. This covers each physical inward edge w-v in \(B_w\).
* For a retained horizontal edge xy, let a be their common mandatory LCA. A height-one LCA would form a triangle by the physical join of Pass 782, impossible. Thus its height is exactly two. By (1), x and y each have unique inward parents p,q, themselves unique-inward with parent a, and p≠q. There is a physical pentagon \(a,p,x,y,q,a\). The dominator-tree path for this edge is x,p,a,q,y. Choose either endpoint, say y, and add it to every bag on that path. This covers the actual horizontal edge in \(B_x\).

Every original vertex occurs in its own bag; occurrences added to cover any edge form a connected path from the added label's own node. The unique-parent additions similarly attach directly to the label's own node in the dominator tree. Thus the union of all occurrences for each vertex is connected, and every retained edge is covered. This proves the tree decomposition independent of the bag-size calculation.

### Bag sizes at a nonroot site x

If x has at least two inward neighbors, it cannot be a short merger's root (needs two outward neighbors), cannot be either interior arm site (unique-inward), and cannot be an endpoint or one of the internal parents of a shallow horizontal edge (all unique-inward); nor can it be the root of such a horizontal edge (needs two outward neighbors). Its own base bag therefore has size at most one. If x has one inward neighbor, its base bag contains itself and that parent. There are at most two other physical incidences at x.

Count extra labels from short mergers by roles:
* A: number rooted at x;
* B: number rooted at x's physical inward parent for which x is the U site on an arm;
* C: number for which x is a W site (actual outward merger neighbors).
They lie at distinct depths \( \rho(x)+3,\rho(x)+2,\rho(x)+1\) and contribute at most one label each. Count shallow horizontal contributions similarly by L at their LCA x, M when x is the intermediate parent, and horizontal edges incident to x (one extra label at most per incident edge). These are upper bounds even if the same label has already been added.

If x has zero outward neighbors, only its at most two incident horizontal edges can contribute, giving size≤4. If it has one outward neighbor, then A=L=0. If that neighbor is a merger, it contributes at most one C and cannot participate as a W site in a B interval or as the endpoint of an M edge, and x has at most one horizontal incidence. Otherwise the unique-inward outward neighbor y has at most two spare incidences, used by the B merges at its outgoing edges and M edges at its horizontal incidences. Thus \(B+M\le2\), giving size≤5 after including the at most one horizontal incidence at x.

Suppose x has two outward neighbors. There are no horizontal incidences at x. If either child is a merger, A=L=0 because they require two distinct unique-inward children of x. Count C at most the number of these merger neighbors, and \(B+M\le2\) for each remaining unique-inward child. This case has size≤5. Otherwise both children \(y_1,y_2\) are unique-inward. They have at most four spare physical slots in total. Let u be the number of distinct unique-inward grandchildren (physical outgoing neighbors of the y's) used as W sites of the A mergers or as endpoints of the L horizontal edges. These consume u of those four slots. Every B merger consumes a different outward slot of a y ending at a multiple-parent vertex, so cannot be one of those u grandchildren. Each M edge consumes an actual horizontal slot at a y. Its other endpoint cannot be the other child of x because that would make a triangle through x. Thus
\[
                               B+M\le4-u.
\]
The L edges form a matching between the unique-grandchild sets of the two children: if one grandchild touched two in the other child's set, a square via that child results. Hence L≤2. By (3), A≤2. If A=2, the three W sites include a shared W that already uses its full three incidences; on that side there is at most one other available grandchild and hence L≤1. Together these facts imply \(A+L\le u\): if A=2 then u≥3≥A+L; if A=1, L=2 then u≥4; if A=1,L≤1 then u≥2; and if A=0 the matching directly pays its endpoints. Therefore \(A+L+B+M\le4\), and \(|B_x|\le6\). This accounting is on actual degree slots, not possible edge configurations in a contracted graph.

In the bipartite case all horizontal terms vanish. Slightly more is true away from the immediate root neighbors: when x has two unique-inward outward neighbors and A≥1, the distinct W consumed by A number two if A=1 and three if A=2, so \(A+B\le3\). When A=0, the root of B mergers is x's unique physical inward parent. If x has depth at least two, that ancestor is nonroot and has at most two short mergers by (3), so B≤2. The other outward-count cases already have size≤5. Consequently in the bipartite case every nonroot bag has size≤6, and those at depths at least two have size≤5.

### Root bag

There are at most three U branches out of o, each with at most two outward slots, so there are at most six distinct W sites of all short mergers rooted there or endpoints of shallow horizontal edges rooted there. Each W has one unique inward parent and at most two spare incidences. Every short merger rooted at o consumes at least two outward incidences from these W sites, and every shallow horizontal edge rooted at o consumes two horizontal incidences. Thus \(2(A+L)\le2\cdot6\), and the root bag has size≤7. No middle or endpoint role contributes to the root. In the bipartite case L=0 and (4) yields the stronger root-bag size≤5.

This proves the claimed width-six bound (width-five when bipartite), using original mandatory geometry and actual cubic capacity at every bag. Vertices in X may be removed from all bags; restriction preserves the decomposition for the remaining graph.

## 5. Consequences for hypothetical minimum-degree-three counterexamples

Use the previously proved [triangle-free treewidth-six theorem, Pass 154](Pass-154.md), with its audit in [Pass 155](Pass-155.md): every nonempty finite triangle-free graph of treewidth≤6 and minimum degree≥3 contains C4, C8 or C16. This is a previously archived computer-assisted theorem, not a new general claim about arbitrary treewidth in this pass.

**General triangle-free cubic case.** If there were neither long merger vertices nor deep horizontal edges, the base graph in §4 would be the full graph of treewidth≤6, forbidden by that theorem. Thus from **every** root in a hypothetical triangle-free cubic dyadic-free counterexample, at least one of these two actual radial obstructions occurs: a mandatory merger jump at least five, or a horizontal edge whose mandatory LCA height is at least three. More generally deleting these exceptional merger sites and deep horizontal edges leaves the bounded-width base structure described above. We do not assert that their absence can be proved for unrestricted graphs.

**Bipartite cubic case.** There are no horizontal edges. The base width is≤5. To restore inward edges into each long merger v to the original graph, propagate the label v along the minimal dominator-tree subtree \(T_v\) spanning v and all its actual inward parents. It attaches to its own node and covers every restored edge at the latter's node, exactly as in the shorter case. The previously retained appearances of v already form a connected set through its own bag, so the completed bags are a valid decomposition. If at every dominator node at most one long-merger subtree passes, then each base bag grows by at most one, giving treewidth≤6 and contradicting Pass 154.

Hence in any hypothetical cubic bipartite counterexample:
\[
 \boxed{\text{For every root, at least two distinct long-merger routing
 subtrees }T_v\text{ overlap at an actual dominator node.}}
\]
In particular there must be at least two mergers of mandatory jump at least five for each choice of root. More precisely some completed bag must have at least eight actual labels. Since the root and all nodes at depth≥2 had base bag size≤5 in the bipartite case, if the obstructing bag is outside depth one it needs at least three added long-merger labels, and if it is at depth one it needs at least two. Merely scattering a few mutually disjoint long mandatory jumps cannot evade the width obstruction. These constraints are stronger than an isolated existence of one large jump. For a radius-six bipartite candidate the long jumps must have length five or six by (1) and the depth range; the routing-overlap condition is a new necessary test at that radius, not a proof of its exclusion.

The result concerns the full cubic class specified, not an arbitrary-degree graph, nor a nonbipartite graph with triangles. It provides a concrete structural escape from the shallow collision charge: genuine longer mandatory mergers or deep horizontal paths must be present, with overlap in the bipartite case. The universal fixed-block expansion and radius/vertex ceilings remain open.

[Controls](check_pass_784.js), [receipt](check_pass_784.txt): 3,000 connected subcubic triangle-free graph geometry fixtures avoiding C4/C8, 6,295 short intervals, 1,459 shallow horizontal edges, 75,299 retained-edge coverage and 71,297 running-intersection tests, and 80,390 bag bounds. Complete arithmetic support-family controls cover all 207 families satisfying the root pair conditions, maximum four. The fixtures may contain higher dyadic cycles and are tests of the decomposition and local constraints, not counterexample searches of unknown order. No end-to-end Lean formalization yet. Native Dot compute only.
