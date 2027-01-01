# Pass 791 — Exceptional-route hull theorem and a quantitative radial growth-versus-obstruction law

1 January 2027 UTC. **Erdős #64 remains OPEN.** Returning from the narrow radius-six search to the user's general radial strategy, we establish a size-and-distance theorem for **arbitrary-degree graphs, including graphs with triangles**, using the physical mandatory-tree decomposition of Pass 784 and the rooted computer-assisted treewidth-six order theorem of Pass 154. There is no minimality, regularity, bipartiteness, or triangle-free hypothesis on the original graph. The stronger growth conclusion is conditional on sparse exceptional material; this is not an unconditional universal fixed-block expansion theorem.

## 1. Definitions and statement

Let G be a finite connected simple graph with no C4, C8 or C16, and fix any root o. Write d(v) for the actual graph distance to o and R for its eccentricity. Use the canonical shortest-path dominator tree D of [Pass 782](Pass-782.md), and the mandatory jump of [Pass 784](Pass-784.md). Define:

* X: the set of multiple-inward-parent sites whose jump is at least five. Write x=|X|.
* E: the set of horizontal edges whose mandatory LCA height exceeds two. Write e=|E|.
* T: the number of actual triangles (not the number of their sites).
* Z: the set of degree-below-three sites, z=|Z|.
* S=sum_v max(0,deg(v)-3), the actual excess-degree mass.
* Q: all sites within physical distance two of a vertex of degree greater than three.

For every triangle choose one of its edges, always choosing a height-one horizontal edge if present. As proved below, this choice is consistent. Mark o, every site in Z and Q, each X-site and **all its actual inward parents**, both ends of every E-edge, and both ends of every chosen triangle edge. Let M be this mark set. Let H be the rooted subtree of D consisting of the union of mandatory root-to-mark ancestor paths; H also denotes its actual index vertices. Put h=|H| and b=|H intersect Q|.

Then:
\[
\boxed{n\le 70h+92+46b+\tfrac{207}{2}S+23x.}                    \tag{1}
\]
In particular
\[
\boxed{n\le162+70R(14S+z+4x+2e+2T)+702S+23x.}                \tag{2}
\]
Moreover every actual vertex lies within distance **23** of some mandatory ancestor in H. In particular,
\[
                  R\le \max_{m\in M}d(m)+23.                 \tag{3}
\]
If all vertices have degree at most three, S=b=0, and (1) reads n≤70h+92+23x. In a triangle-free cubic graph the only nonroot marks are actual long mergers, their parents, and deep horizontal-edge endpoints. Equation (3) therefore forces an exceptional route within the final 23 layers of any root whose eccentricity exceeds 23. No actual graph order is assumed in these statements.

The proof uses the exact rooted-order result of [Pass 154, Theorem B](Pass-154.md), with transition audit in [Pass 155](Pass-155.md): a triangle-free graph avoiding C4/C8/C16, whose width-six tree decomposition has all sub-three-degree sites in a single root bag, has **at most 18 vertices outside that bag**. This preceding finite-state theorem is a necessary input, not a new independent exhaustive derivation here; the present geometric deduction is general.

## 2. Retain actual paths, including when triangles or high-degree sites exist

The Pass 784 short-jump facts hold without a global degree cap: unique inward parent iff mandatory jump one; otherwise two internally disjoint geodesics to the closest strict dominator make a physical cycle of length twice the jump. Thus jumps two, four and eight are impossible under the stated forbidden cycles (all power-of-two jumps are impossible in the full dyadic-free problem). In a jump-three interval a-u-w-v, the inward parents of v are exactly the different W-sites, each W and each U has unique inward parent, and the arms match one-to-one, by C4 exclusion.

Build the base bags indexed by the original D, as in Pass 784. Each bag contains its own site. For a unique-parent vertex v add its parent to its bag. For a short merger v route label v across every actual inward-parent path in D (v,a,u,w). For a horizontal edge xy with mandatory LCA height exactly two route one endpoint label along the D path between x and y. This path is x,p,a,q,y, with the four non-LCA sites having unique inward parents, since jump two is impossible. The associated physical pentagon remains valid in the presence of other triangles. Omit only the inward edges into long mergers and the horizontal edges of height one or greater than two. The connected-occurrence and edge-coverage argument holds regardless of vertex degrees.

A height-one horizontal edge joins two unique-inward children of the same physical parent: hence it is a triangle edge. A triangle cannot contain two height-one horizontal edges, because the three endpoints would be same-sphere and share the unique inward parent, giving a C4 through the two edges. Further, no two distinct triangles share an edge (their other two sites give C4 with that edge's endpoints). We can therefore choose the marked edge of each triangle to include every height-one horizontal edge.

At every index outside Q the degree of that vertex and all sites at distance at most two is at most three. The local bag-size proof of Pass 784 §4 now applies **at this index**, not globally. Here are the details that matter for the extension:

* At a nonroot multiple-parent index with degree≤3, no short-merger root, interior-arm or shallow horizontal role is possible; its base bag is just its own label.
* At a nonroot unique-parent index there are at most two remaining incidences. With at most one outward neighbor the same count gives at most three extra labels beyond itself and its parent. With two outward unique-parent children, the available four child slots account for the B+M role count of Pass 784. For shallow horizontal M-edges, the other endpoint cannot be the other child (that edge has height one, explicitly omitted here); this replaces the earlier global triangle-free hypothesis. The L edges form a matching by C4 exclusion. The A short-merger count is at most two by the C4/C8 pair-of-arms argument: two different mergers use exactly one common W-label. If A=2 the common W at distance two is saturated, so L≤1. Hence A+L is at most the number of distinct W slots used, and all extra labels total at most four. The base bag has size at most six.
* At the root if it is outside Q, there are at most three unique-inward children and six W-slots. Each short merger or height-two horizontal edge uses at least two spare W incidences, giving a base bag of size at most seven. Short-merger counts at a good nonroot/root are respectively at most two/four by the C4/C8 branch-pair proof of Pass 784 §3; no triangle-free assumption is needed there.

Restore every omitted edge by routing the merger label (long inward edge) or a chosen endpoint label (horizontal edge) along the D path between the actual endpoints. This again covers actual edges and maintains running intersection. Each added route lies entirely in H: its endpoints are marked and H is rooted connected. All height-one endpoints were marked by the triangle selection. Thus **every bag outside H is unchanged**, has size at most six (since o is in H), and if its own index is a multiple-parent merger it consists of just its own label. This is an exact full-graph decomposition with possibly wide bags on H, not an assertion that the original graph has small treewidth.

## 3. Rooted small-width fringes

Every component I of D-H is a descendant subtree, rooted at a child c of some a in H. Let U be the union of actual labels in its bags, and B=B_c. A label occurring both in these bags and outside them lies in B, by running intersection. In particular any marked index whose label occurs in U lies in B; its own bag is outside I.

Consider the **actual induced graph G[U] with all edges internal to B deleted**. The restricted bags give a width-six tree decomposition: an edge of G[U] whose covering bag lies outside I has both endpoints in B, so is now absent; every remaining edge is covered within I. Running intersection is inherited. If a label in U-B had degree below three originally, it would be marked and lie in B, a contradiction. Every actual neighbor of a label in U-B belongs to U, because all bags containing that label are within I. Deleting B-internal edges cannot change its degree. Finally any actual triangle surviving would have its chosen marked edge with both ends in B, impossible since that edge was deleted. Thus the rooted-order theorem applies even if the original G had triangles or unbounded degree: |U-B|≤18.

All actual indices of I belong to U. If c is ordinary (jump one), its parent a belongs to B outside I, and |B|≤6, so |I|≤18+5=23. If c is a short merger, B={c}, so |I|≤19. It cannot be long because all long sites are marked. These are finite bounds on the whole fringe index subtree, not just the number of vertices of a single layer.

For any vertex v indexed in I, c dominates v. Every physical shortest path from v to c consists entirely of indices in I: if an intermediate site had a shortest path to o avoiding c, the prefix from v to that intermediate site followed by this path would be a shortest v-to-o path avoiding c. Therefore d(v)-d(c)≤|I|-1. Also d(c)-d(a) is one or three. We obtain d(v)-d(a)≤23 in the ordinary case and ≤21 in the short case. Since a really is a mandatory ancestor, it lies at that actual distance along a geodesic. This proves (3) and the stronger pointwise 23-neighborhood statement. More geometrically, choose any one actual geodesic from o to each mark; their union contains H, and every vertex lies within 23 of this geodesic bank.

## 4. Exact child budget

For a fixed index a let U_a be its unique-inward children, and let W_a be the distinct depth-two unique-inward intermediate sites used by short mergers rooted at a. For nonroot a, |U_a|≤2+s_a, where s_a=max(0,deg(a)-3); at o allow 3+s_o. Every W has a unique physical U parent, so |W_a|≤2|U_a|+sum_{u in U_a}s_u. Each short merger rooted at a consumes at least two W outgoing incidences, giving
\[
  \#(\text{ordinary or short children of }a)
   \le 3|U_a|+\sum_{u\in U_a}s_u+\tfrac12\sum_{w\in W_a}s_w .
\]
The U_a sets for distinct a are disjoint; so are the W_a sets, since a W in such an interval has a unique inward parent U and U in turn has a unique inward parent a.

At a good a outside Q the sharper count from §2 is four ordinary-or-short children for nonroot, seven at the root (at most 2+2 or 3+4). At a bad a the displayed bound exceeds this allowance by at most 2+3s_a+sum_U s_u+(1/2)sum_W s_w. On summing across H, we obtain at most 4h+3+2b+(9/2)S ordinary/short children. There are at most x long children in the entire graph. Subtract the h-1 internal child edges of H: the number of fringe components is at most 3h+4+2b+(9/2)S+x. Each contributes at most 23 actual indices by §3, and every index belongs either to H or to exactly one fringe. This proves (1).

For each high site there is at least one unit of excess; hence their number is at most S and the sum of their degrees is at most 4S. Each site at distance exactly two from the high-site set is reached through a nonhigh neighbor, which supplies at most two further incidences after its connection to a high site. It follows that |Q|≤S+3(4S)=13S. Every long merger has at most 3+s_v actual inward neighbors; thus X and all its inward parents cost at most 4x+S marks. The remaining counts give |M-{o}|≤14S+z+4x+2e+2T. Every D-root path has at most R index edges, so h≤1+R(14S+z+4x+2e+2T). Inserting b≤13S in (1) yields (2), rounding its S coefficient upward to 702.

A better graph-specific bound needs no factor R: for a long merger v, put j(v)=d(v)-d(idom(v)), p_v=its real inward degree. The root paths to v and its inward parents share the idom(v) prefix, and the **union** pays at most d(v)+(p_v-1)(j(v)-1) index edges. For a horizontal edge at depth d with mandatory LCA height k, the combined two root paths pay at most d+k. For a chosen triangle edge uv they pay at most d(u)+d(v)-d(LCA_D(u,v)). Consequently one may use exactly the sum of these weights, plus the individual depths of Q and Z sites and one for the root, instead of the right side of the coarse bound on h. Overlaps are only counted conservatively.

One further consequence is uniform sphere-width control when the number of exceptional marks is small: H has at most |M| indices in a physical sphere, because each mark's D-root path has at most one index at each depth. A non-H site at level i has its attaching H index in one of levels i-23 through i-1. All long children themselves are in H. The same child budget on this restricted set of H indices, and at most 23 vertices per fringe, gives
\[
              |S_i(o)|\le 2117|M|+69+46b+\tfrac{207}{2}S.       \tag{4}
\]
Here 2117=1+23*4*23; the global surplus allowance is conservative. This makes a few exceptional events imply a bounded-width radial corridor, even for unbounded orders (the bound depends on the number of marks and high-degree mass).

## 5. Apply the theorem to successive actual balls

Now let the original connected G have minimum degree at least three (or at most d_0 actual degree-defect sites). Quantities for G[B_r(o)] get subscript r; n_r=|B_r(o)|, a_r=|S_r(o)|. All shortest paths from ball sites to o stay inside the ball, so mandatory ancestors, long mergers and horizontal LCA heights computed inside are **exactly those of the original graph**, not newly invented by clipping the rim. All degrees below three in the induced ball occur on the physical last sphere or are original defect sites. Thus z_r≤a_r+d_0.

Define the nonnegative exceptional charge
\[
             A_r=14\sigma_r+4x_r+2e_r+2T_r+d_0.
\]
Here sigma_r is the excess-degree mass S computed in the induced ball, distinct from the sphere S_r(o). Since 702/14<51 and 23/4<51, (2) gives the explicit radial inequality
\[
                 \boxed{n_r\le162+70r a_r+(70r+51)A_r.}        \tag{5}
\]
This applies to every radius r≥1, every root, arbitrary degrees and triangles. It charges slow growth against **four separate real structural budgets**, rather than assuming it has already excluded dense or high-degree configurations.

For n_r≥324, if (70r+51)A_r≤n_r/4, then a_r≥n_r/(280r). Otherwise the exceptional budget alone exceeds n_r/4 at the stated weighted rate. Over any interval of complete layers a≤r≤b satisfying the small-exception hypothesis and n_r≥324 at each r, multiplication gives
\[
 \frac{n_b}{n_{a-1}}\ge\prod_{r=a}^b(1-1/(280r))^{-1}
               \ge ((b+1)/a)^{1/280}.                         \tag{6}
\]
The last step uses -log(1-t)≥t and the elementary harmonic sum bound. The exact inequality (5) is often stronger than the deliberately coarse dichotomy. Formula (6) is only a *relative conditional* polynomial envelope, not a stronger standalone global F(R) than prior Pass 712 and not a fixed-k multiplicative expansion.

Next target: use the 23-distance fringe theorem to study the physical tube corridors along mandatory root-to-mark paths, and charge the surviving long mergers, deep horizontal connections, excess degrees and actual triangles against the specific dyadic cycle restrictions. In particular marks that are numerous but confined to a small radial band cannot support arbitrarily distant vertices unless there are actual low-degree boundary sites. This general route avoids reducing the problem to a graph-order census.

## 6. Reproducibility and limits

[Deterministic controls](check_pass_791.js) and [receipt](check_pass_791.txt) test 1,800 connected fixtures (900 actual induced balls), drawn from literal simple graphs generated by rejecting actual C4/C8/C16 closures, with triangles and degree caps 3,4,5. The controls check actual shortest-path dominators, full decomposition coverage/running intersection, all good bag widths, marked-triangle deletion, rooted fringe properties, actual depth and count bounds. Recorded: 38,588 vertex/bag occurrences, 45,099 edges, 1,174 long mergers, 2,057 deep horizontal edges, 1,715 triangles, 4,991 high-site occurrences, 118 fringe components and 124 fringe index sites. The largest tested fringe had three indices, so the controls do not establish sharpness or independently re-prove the 18-interior finite-state bound. They are sanity tests of the literal geometry and accounting, not a counterexample census. No end-to-end Lean certification asserted. Native Dot compute only.

The unconditional radius floor remains six, the restricted radius-six cubic bipartite branch remains as in Pass 790, and the unrestricted vertex ceiling and the full conjecture are still open. No new collaborator commit was seen at this check.
