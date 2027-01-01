# Pass 794 — Join the radius hull to the separator theorem: a radius-independent exceptional-mass bill

1 January 2027 UTC. **Erdős #64 remains OPEN.** The requested attack on the unrestricted vertex ceiling motivates joining [Pass 791](Pass-791.md) to [Pass 748](Pass-748.md). There is a useful missing step between them: the exceptional hull can be covered by a small number of **disjoint actual geodesics**, and the all-scale path theorem charges those geodesics at the order of the graph, independently of radius. Separately, a low-boundary region cannot have many real blocks without paying a genuine outside-return bill. Together these give an order-independent **linear exception density** in a true minimum and in nearly all private volume of the arbitrarily deep separator banks. This does not yet bound the exceptional density from above, so it is not the unrestricted numerical ceiling.

## 1. Setup and precise written inputs

Let H be an order- and then edge-minimized one-defect minimum with order n=N, or a 2-connected unrestricted order minimum with n≤2N−1, edge-minimized at that order. The one-defect minimum is 2-connected by [terminal_comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). Thus proving an absolute bound on its order suffices for the unrestricted minimum, without assuming cubicity or triangle-freeness. H has at most one original low site d=0 or 1. Every edge has an endpoint of degree at most three, since otherwise deletion preserves the required degrees and dyadic avoidance (if the edge were a bridge, the resulting smaller connected component gives the same minimality contradiction). No maximum-degree bound is assumed.

We use three earlier written mathematical inputs, with absolute but presently unevaluated constants:

1. [All-scale path coverage](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result): in a dyadic-free graph of order w with \(\ell\) degree-below-three sites, k pairwise vertex-disjoint paths each contained in a nonbridge block cover at most \(C w((1+\ell+k)/w+1/N)^\delta\). Decrease the absolute exponent if needed to \(0<\delta<1\).
2. [Signed distance through twice N](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison): for a connected dyadic-free two-terminal graph of order w≤2N, \(\ell\) low sites, terminal distance d', its best signed consecutive-interval excess satisfies \(E\ge c d'-C(\ell+\sqrt{w\log(2+w)})\).
3. [Common connecting forest](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/local_steiner.md#1-estimate), with the region hypotheses of [signed Steiner](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/signed_steiner.md#1-result): in actual host order w≤2N with \(\ell\) low sites, for h real two-ended regions with full open stars, private open interiors/edges, shared ends only and actual exterior bypasses within that host,
\[
                      \sum(E_i)_+\le C\{\ell+\sqrt{w b\log(2+w/b)}\},
               \qquad b=h+w/N .
\]
No exterior bypass may be supplied by a virtual connector.

These are dependencies as written, not results independently Lean-verified here. The following deductions also use the rooted finite-state theorem behind Pass 791. The proof distinguishes the conclusions that need the separator construction from those that do not.

## 2. Remove radius from the hull's size charge

Take a nonempty connected induced region W of H, \(w=|W|\), with Z⊂W containing its actual exposed sites and all sites of W with original degree below three. Extra marks are allowed; put z=|Z|. Fix **any** root of W. Define Pass 791's actual mandatory tree and local S,Q,X,E,T, computed within W, not in the ambient H. Here S is excess degree above three, Q the physical two-neighborhood of high sites, X long mergers, E deep horizontal edges, T triangles. Form the Pass 791 mark set and enlarge it by Z if necessary; call the result M, \(m=|M|\ge1\). Let H_D be its rooted dominator hull of order h. Increasing the mark set only enlarges the hull; the proof of Pass 791 applies unchanged.

Every high vertex of W is high in H, hence its W-neighbors have original and induced degree at most three. All these neighbors belong to Q⊂H_D. If V_hi denotes the high set, then
\[
  \sum_{v\in V_{\rm hi}}\deg_W(v)\le 3|Q\setminus V_{\rm hi}|,
  \qquad S\le3|Q|-6|V_{\rm hi}|\le3h .
\]
Pass 791 gives \(w\le70h+92+46|H_D\cap Q|+(207/2)S+23|X|\). The last two cardinalities are at most h; thus
\[
                       \boxed{w\le542 h.}                       \tag{1}
\]
In words, the exceptional skeleton occupies a fixed proportion of every induced region, even in unbounded degree. This calculation counts actual neighbors, not their incidence copies.

Next choose one ordinary actual BFS parent tree B of W. Every mandatory ancestor of each mark occurs on its chosen root geodesic. Consequently the **actual subtree** K of B made of the union of the root-to-mark paths contains H_D. Every leaf of K is a mark. Partition K into vertex-disjoint directed paths by letting at each nonleaf one child continue the current path while the other children begin new paths. There are at most m paths (exactly the number of leaves for the maximal continuation convention), all actual geodesic subpaths, covering all K and hence at least w/542 vertices. No need to assume that paths of the dominator tree are actual graph edges: the chosen ordinary BFS tree supplies those physical paths.

In particular for W=H, all these paths are in a nonbridge block because H is 2-connected. The all-scale theorem gives \(n/542\le C' n^{1-\delta}m^\delta\), since n/N≤2, d≤1 and m≥1. Therefore for an absolute c>0,
\[
                 m\ge c n,\qquad
     \boxed{n\le C_0(1+d+14S+4|X|+2|E|+2T).}          \tag{2}
\]
The bound on m is the Pass 791 mark-count bound with Z consisting only of the original low site (if any). This is a **parameterized vertex ceiling with no factor of radius or circumference**. It applies to every root of the true minimum. The count in parentheses may itself be linear in n: no absolute count bound is claimed. For an unrestricted order minimum with a cutvertex, the two-limb comparison of [Pass 694 §2](Pass-694.md) gives two genuine 2-connected limbs; the one path using that vertex can be split between the limbs, losing at most one site and adding at most one path. The same conclusion with changed absolute constant holds. Alternatively using the one-defect minimum, as in the other statements below, already covers the unrestricted problem up to its factor two.

## 3. In an individual region, exceptions or real blocks must be numerous

Let b_W be the number of actual blocks of W, counting bridges as blocks and taking zero for an isolated site. Each physical K path of §2 traverses blocks successively, with no return to a previous block (the actual block-cut tree would force a repeated articulation). Split at transitions, assigning a shared articulation to just one of its two visits along that path. Since the original paths are vertex-disjoint, the total number of transitions is at most the number of cut vertices of W, at most b_W−1 for w≥2. Discard visits to bridges (at most 2 b_W vertices) and original singleton paths if not in a block (at most m vertices). The remaining at most m+b_W paths are actually in nonbridge blocks of W and cover at least |K|−2b_W−m sites, possibly a negative lower bound in the trivial case. For w=1 simply use m≥1.

All W-low sites are in M, and w/N≤2. Apply the all-scale theorem **within W**, not with the larger ambient order, then use (1). If m+b_W≥w the following is immediate; otherwise the discarded term is at most \(2w^{1-\delta}(m+b_W)^\delta\). We deduce an absolute \(\gamma>0\) so that
\[
                    \boxed{m+b_W\ge\gamma w.}                   \tag{3}
\]
This is stronger than merely counting marks for a multi-block region by the global path estimate. A region with few marks must pay with linearly many real physical blocks. It cannot hide its mass inside a few enormous 2-connected pieces of small exceptional density.

## 4. The total ordinary block bill of sparse-separator banks

We next bound the number of blocks of a family of regions. Let \(W_i\) be any family of **proper**, nonempty connected induced regions of the true 2-connected H, with mark sets \(Z_i\) containing exposed and original low sites. Require that any intersections be marked on both sides, so private interiors \(W_i\setminus Z_i\) are disjoint. Put
\[
        z_*=\sum_i |Z_i|,\qquad w_*=\sum_i |W_i|,\qquad
        b_*=\sum_i b_{W_i}.
\]
Every proper region has a nonempty Z_i because H is connected. Hence the number of regions is at most z_*, and \(w_*\le n+z_*\). We can suppose \(1\le z_*\le n\) in the interesting case.

In each W_i build the actual block/site incidence tree including all physical vertices, with ordinary bridges counted as two-site blocks. Prune its unmarked leaves until only the minimal connecting tree of Z_i remains. **Every block center and cut vertex remains**: otherwise an omitted branch beyond an actual cut attachment has no exposed site, and its open vertices have no neighbor outside that branch/attachment in the original H. Removing the attachment disconnects H, impossible. A one-vertex region causes no contribution; in a proper region with ≥2 sites, 2-connectivity requires at least two actual exposed sites.

A tree with at most z_i leaves has at most z_i−2 branching nodes and total incident degree at branching nodes at most 3z_i. Declare special all remaining block centers with degree other than two, and those adjacent to any marked or branching real site. Their number and total tree incidences are O(z_i), by the branching-degree bill and by bounding the nonbranch marked sites' degree by two. The remaining maximal chains of block centers join through ordinary degree-two articulation sites; ends are actual real sites. Their number is O(z_i), since the removed special centers have O(z_i) incidences. Count singleton chains as special for the present purpose. Every retained multi-block chain is a genuine connected region Q with two distinct ends, full original H-stars throughout its open part, and no other outside incidences. Indeed all its sites not acting as articulations within the chain are unmarked private vertices, and any branching or marked contact would have made the incident block special.

Each interior block articulation separates the two ends **within** Q. Two-connectedness of H supplies an actual exterior simple path between the ends, avoiding that articulation: a simple path between the ends that enters Q's open part must traverse it, because the only exits are the ends themselves. Therefore the chosen path avoids its whole open part and edges. The retained regions, across all W_i, have pairwise disjoint open parts and edges and can share only ends, because shared W_i labels were marked and not in any open chain.

There are \(q=O(z_*)\) such chains; they contain at least \(b_*-O(z_*)\) blocks in total. Their summed orders are at most \(\sum_i(w_i+b_{W_i})\le2w_*\le4n\), since actual blocks of a connected graph meet only at cut sites and b_{W_i}≤w_i−1. Their minimum terminal distances sum to at least the number of their blocks (each terminal path traverses every block of its chain). Each chain's only possible low sites are its two ends. With E_j their actual signed excesses, the local signed bound gives
\[
 c_1(b_*-O(z_*))\le\sum_j(E_j)_+
    +C\left(q+\sum_j\sqrt{|Q_j|\log(2+|Q_j|)}\right).
\]
Cauchy–Schwarz and concavity of log bound the sum of radicals by \(O(\sqrt{n z_*\log(2+n/z_*)})\), since q=O(z_*), \(\sum|Q_j|\le4n\). The **one** actual common forest in H, with all verified exterior bypasses (not independent forest charges per leaf), gives the same upper bound on \(\sum(E_j)_+\), using \(q+n/N=O(z_*)\) and d≤1. For q=0 all blocks were special or single-chain and \(b_*=O(z_*)\) directly. We conclude
\[
                     \boxed{b_*\le C_1\sqrt{n z_*\log(2+n/z_*)}.}                \tag{4}
\]
No restriction on maximum degree, cardinality of a boundary star, balance of a cut or paths of the separator decomposition. The only use of 2-connectivity is to forbid unmarked hanging blocks and to supply real exterior bypasses. This proof is a total-block version of the serial charges; it is not the assertion that a bounded order of all blocks makes a graph a counterexample.

## 5. The Pass 748 + Pass 791 bridge

Take the fixed-depth partition of Pass 747, with the unrestricted order guard extension of Pass 748. It gives leaves with retained private volume at least \((1-\epsilon)(n-d)\), shared labels only as marks, and mark ratio ≤η. Split disconnected leaves into their actual connected components, taking the intersection of each leaf's marks with that component; every proper component has at least one exposed site. Thus these are exactly eligible W_i,Z_i for §4. Let M_i, m_i be the full Pass 791 mark set enlarged by Z_i with **arbitrary separately selected roots** of these components. All counts are in the actual induced region.

The total old separator count satisfies
\[
                       z_*\le \eta w_*\le\eta(n+z_*),
               \quad z_*\le\eta n/(1-\eta).
\]
Apply (3) individually and (4) simultaneously. In particular the union of components with \(m_i<\gamma |W_i|/2\) has total private mass at most \(2b_*/\gamma\). Components with \(z_i>\gamma |W_i|/4\) have total order at most \(4z_*/\gamma\). On every other component,
\[
                 |M_i\setminus Z_i|\ge m_i-z_i\ge\gamma |W_i|/4 .
\]
So, choosing η sufficiently small (fixed, before the separator thresholds), **all but an arbitrarily small fraction of the retained private volume lies in connected regions in which every root forces a positive fraction of actual private exceptional marks**. The exceptional proportion \(\gamma/4\) is absolute. Specifically the total order of the exceptions to this statement is
\[
       O\!\left(n\sqrt{\eta\log(2+1/\eta)}\right)
\]
for η≤1/4. The roots may be chosen after inspecting the partition; the bounds do not require root randomness. The mark categories are exactly those of Pass 791: high-site halos, actual long mergers and their physical inward parents, deep horizontal edge endpoints, triangle-edge endpoints, and the chosen root. The old boundary labels have been explicitly removed from the private counts. If needed, isolated root marks cost one per component, at most z_* more sites.

There is also a simpler independent simultaneous check: trim Z_i out of every actual K_i path bank from §2. This produces at most \(\sum_i m_i+z_*\) pairwise vertex-disjoint ambient paths covering ≥\(w_*/542-z_*\) vertices. Indeed each removed separator label splits a path into at most two, and the remaining paths lie within the disjoint private interiors. Apply the all-scale bound in H; it forces \(\sum_i m_i=\Omega(n)\) whenever retained volume is a positive fraction of n and the old separator fraction is small. The block bill above is stronger because it forces **local** density for most of the retained volume, not just a total across the partition.

This is the requested bridge between the earlier two passes. Its consequence is not yet an absolute ceiling: no theorem given here prohibits a positive density of long mandatory mergers, deep horizontal connections, triangles or high-degree material in *every* such bank. However, an absolute upper bound on the total exceptional charge at **one** global root now suffices directly by (2); alternatively, a proof that the induced exceptional density can be made arbitrarily small at suitably chosen roots in the separator banks would contradict this theorem. The obstacle is explicit rather than an unknown radial factor hiding in the vertex ceiling.

## 6. A new local radial alternative, now independent of radius

In (3)–(4) use just the actual ball W=B_r(v) before full eccentricity in the 2-connected true minimum. Mark its last sphere and original low site(s), z≤a_r+d, where \(a_r=|S_r(v)|,\,w=|B_r(v)|\). In the Pass 791 local ball notation, put \(A_r=14S+4|X|+2|E|+2T\) (S is actual excess in induced W). The augmented M satisfies \(m\le1+z+A_r\): all degree deficits of W are already at Z, all other marks are counted by the charge, plus the root. Combining gives
\[
 \boxed{w\le C\left(1+A_r+\sqrt{n(a_r+d)\log(2+n/(a_r+d))}\right).}             \tag{5}
\]
For instance if \(1+A_r\le w/(2C)\), the actual rim must satisfy
\[
                    w^2\le C' n(a_r+d)\log(2+n/(a_r+d)).
\]
Equivalently \(a_r+d\ge c' w^2/[n\log(2+n/w)]\), by monotonicity of \(y\log(2+1/y)\) for \(y>0\) and evaluating it at a sufficiently small constant times \((w/n)^2/\log(2+n/w)\). For any fixed fraction θ>0, balls of size at least θn with sparse exceptional charge must gain a fixed positive fraction of their volume at the last layer, regardless of r. This is not a uniform expansion result for small nonexpanding balls.

A more local statement retains real bypass activation. Suppose W'=B_{r+k}(v) with k≥1, and put \(u=|W'|-|B_{r-1}(v)|\), the actual added mass including the old sphere. Call a genuine multi-block clean chain from §4 **active** if an exterior bypass already exists inside W', delayed otherwise. Each active chain has all its original stars inside W'; use the common forest in W' only for those with actual bypasses there. The same block bill shows that their total number of blocks is at most
\[
          C\{u+d+\sqrt{|W'|(u+d)\log(2+|W'|/(u+d))}\}.
\]
Indeed z≤a_r+d≤u+d, and W' has at most a_{r+k}+d≤u+d actual low sites. Its order is at most 2N, so every comparison remains licensed. No assertion of 2-connectivity of W' is used. If both \(1+A_r\) and \(u+d\) are at most a sufficiently small absolute multiple of w, (3) forces at least \(\gamma w/2\) actual blocks in W. Special/singleton chains cost O(z), and the active-block bill is o(w) as that multiple tends to zero (since |W'|≤w+u). Consequently **a fixed positive fraction of w is paid in blocks of delayed genuine chains**, at least one of which contains \(\Omega(w/(a_r+d))\) full-star blocks. Its shortest exterior return cannot activate inside W', although H itself has such a return by 2-connectivity.

Thus for any chosen complete block of layers, slow growth + sparse exceptional charge forces many physical serial blocks with exterior returns delayed beyond those layers. This is a volume-scale statement, rather than a charge proportional to one chosen geodesic length. It gives a sharper concrete remaining alternative for the radial campaign. Neither it nor the separator bridge controls all exceptional materials and all delayed returns simultaneously; the unrestricted radius floor is still six and the unrestricted ceiling remains open.

[Deterministic geometry controls](check_pass_794.js) and [receipt](check_pass_794.txt) test the actual BFS path cover, block-path split, shared-separator privacy and full-star chain/exterior-bypass construction: 357 host fixtures, 1,247 connected regions, 23,618 region-site occurrences, 18,785 hull indices covered by 6,149 actual paths, 9,490 blocks, 130 multi-block chains carrying 3,531 blocks, and 130 literal exterior bypasses. Fixtures include chorded cycles and long rings of cells, and need not be dyadic-free; these tests check the structural deductions, not the earlier analytic dependencies. No new unrestricted proof, numerical ceiling or Lean certification. Native Dot compute only.
