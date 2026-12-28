# Pass 369 — Laminar excess tree and real rail extraction

28 December 2026 UTC. **Written transition from the parity-join bound to spatial structure.** The weighted parity-join optimum of Pass 368 can be represented by an integer metric tree. Every true bare edge moves at most two steps in this tree, while the nonbare components embed exactly. A path rich in tight cuts then yields three real physical rails (sometimes one rail bypasses an entire slab), with private cross-links in the separated slabs. Mabel has independently strengthened the previous sparse-label bounds from quasi-linear to linear. These results point to a more concrete regime for the missing large-atom exclusion, but do not establish a global circumference cap.

## 1. Incoming Mabel results and independent audit

Mabel's new [783875e](https://github.com/EvanDashRust/Conjecture-Killers/commit/783875e767b5509b531f60a20aedf2bb7a65f38e) is a substantive extension of Passes 364–366. Her [signed connector packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/783875e767b5509b531f60a20aedf2bb7a65f38e/Research/Erdos64/work/astra63/signed_connector_packing.md) uses the [balanced subdivision theorem of Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012) and the earlier seven-interval obstruction. It replaces the bound O(h log^2 h) in Pass 366 with O(h) for the private near-doubling projection, irrespective of the actual chosen prices. Here h is the number of actual labels, not the number of connector interiors.

I checked the seven-interval arithmetic in [disjoint rails](https://github.com/EvanDashRust/Conjecture-Killers/blob/783875e767b5509b531f60a20aedf2bb7a65f38e/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals): the six independently realized branches of a K4 subdivision have lower lengths >=2B and signed costs <=B. Its seven nonzero binary cycle vectors are genuine simple circuits. On an avoiding circuit l=D+r with 1<=r<w/2. For any triple summing to zero the largest preceding power must occur at least twice: otherwise the two smaller powers together are no larger than the largest, so twice the lower length of their shared part would be <4B, whereas even one whole shared branch contributes at least 4B to that difference. Thus strict sublevel sets of the power function are binary subspaces. Counting the triangle coset and the even (quadrilateral plus zero) subspace at every level gives sum_triangle D - sum_quadrilateral D >= min D. Both circuit families use each branch twice, so sums of lower lengths agree; this makes min D plus all triangle remainders less than 6B, contrary to the lower length of a minimizing triangle or to D>8B-2B for a minimizing quadrilateral. This is a real-cycle contradiction, not a unit-price assumption.

The new high-price multiplicity argument is also sound: parallel independent connectors supply distinct powers p_i; their sum lies strictly between the larger power and twice it. The whole summed interval must stay in that band. With signed cost z_i<=B this gives 1<=l_i+l_j-p_j<B for p_i<p_j. Four high connectors would give |l_3-l_1|<=B-2 by comparing both with the fourth, while p_3>=4p_1 and z_3>=3-B imply l_3-l_1>B-2 when p_1>=2B. For B=2, the lower-price sum of any pair is odd, so at most two parallels. I independently replayed 50,000 numerical seven-interval instances and 18,578,218 parallel comparisons within bounded test ranges (no qualifying forbidden clique). These are arithmetic checks, not the proof of the balanced subdivision theorem.

The linear result pays for a disjoint four-slot connector bank by F_0 h with F_0=2K+2 and K a fixed balanced-subdivision constant. Mabel [sparse-label rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/783875e767b5509b531f60a20aedf2bb7a65f38e/Research/Erdos64/work/astra63/sparse_label_rank.md) then shows for any label set H containing all degree losses, without a maximum-degree cap on the complement L,

    |L| <= 4 rank(L) + (18+24F_0)|H|.                         (1)

Her [two-step domination](https://github.com/EvanDashRust/Conjecture-Killers/blob/783875e767b5509b531f60a20aedf2bb7a65f38e/Research/Erdos64/work/astra63/two_step_domination.md) gives |G|<=C(|H|+|R|) for R the sites beyond distance two of H. In particular sparse chosen labels cannot erase the low-region cycle rank or dominate all sites within two steps. Neither is itself a uniform ceiling, and no reviewed finite value for K is asserted.

## 2. A laminar integer metric representation of the parity optimum

Use Pass 368 at an actual opened body. Restore its formal marker to the logical graph F. The nonbare forest is J, each of its edges has integer weight w_e>=1 equal to a true chosen interval excess, each bare edge costs one, and marker cost c=max(0,E(Q)). Put c'=max(1,c). Increasing the accounting cost of the marker to c' keeps J a minimum T-join, by the same cycle-toggle proof. Write W=sum_{e in J} w_e and b for the number of true bare edges. The case J empty gives a trivial tree below and no rail assertion.

Use the classical cardinality T-cut packing theorem: a minimum T-join of size t equals half the maximum number of T-cut copies such that each edge belongs to at most two copies. See [On Packing T-Joins, Corollary 1.5](https://www.sfu.ca/~mdevos/papers/pack-tjoin.pdf) for the theorem, and the original parity-join framework [Edmonds–Johnson 1973](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf). To apply the packing result to positive integer costs, subdivide each edge into a chain of that many unit edges **in the accounting graph only**. Internal subdivision vertices are not in T; their even parity requires either the whole chain or none in a join. Hence the expanded J is a minimum cardinality T-join of size W. Obtain 2W T-cut copies, unit edges used at most twice. Their restrictions to original anchors are T-odd cuts, since all T sites are original. Each cut crosses the expanded J at least once. Summed over the 2W cut copies it can cross J at most 2W times, so exactly once per cut, and every expanded J edge is saturated. Therefore the restriction is a cut with exactly one original J edge, and each original J edge crosses exactly 2w_e copies. Every original real bare edge crosses at most two, and marker at most 2c', since separating original endpoints forces a crossing of at least one expanded unit edge.

The restricted T-cut copies can be made laminar with these capacities preserved. Orient them as sets excluding a fixed root vertex (T has even size). Among optimum cut multisets use one minimizing total set cardinality and, subject to this, maximizing the sum of squares of cardinalities. If A,B cross and A∩B is T-even, replace by A\B and B\A; these T-odd sets have strictly smaller total cardinality. If A∩B is T-odd, use intersection and union instead, with unchanged total cardinality and strictly greater sum of squares. Both replacements preserve number of copies, and no edge's total use increases, by componentwise cut posimodularity and submodularity respectively. They preserve the excluded root. Thus crossing is impossible. The capacity saturation on J remains true after uncrossing since every T-cut needs a J edge, and the number of copies is still 2W.

Create the inclusion tree of the distinct laminar sets, with an all-anchor root. Each nonroot set has a tree edge to its minimal containing predecessor, of integer length its copy multiplicity. Split these lengths into unit tree edges. Map every original anchor v to its smallest containing set, or the root if none. Denote this integer tree by Tcal and the map by phi. The distance of two anchors in Tcal equals the number of copies of cuts separating them. Consequently:

* A true bare edge uv has tree distance at most two; the marker at most 2c'.
* Each nonbare edge g=uv has tree distance exactly 2w_g.
* Every unit tree edge lies on the image of exactly one J edge. Images of J edges are edge-disjoint.

On any one J component, consecutive images of a simple J path concatenate with no repeated tree edge. Such a walk in a tree is simple. Thus each nontrivial J tree embeds isometrically with the assigned edge lengths; metric images of two distinct such components have no common tree edge and meet in at most one tree vertex. In particular this is stronger than assigning unrelated scalar positions to the individual slots. Distinct physical anchors can still share a tree position if they are not in the same nontrivial J component, and a tree edge need not be a physical path.

One further observation: the multiplicity of any distinct cut is at most two. Its edge boundary in the restored F has at least three real-or-marker edges, exactly one in J and at most one marker, so at least one bare edge crosses. The bare capacity two proves the multiplicity bound. If a cut has multiplicity exactly two, each bare crossing has its mapped endpoints at the two endpoint nodes of that length-two tree edge: it has no metric distance left for a further step.

## 3. Exact slack accounting and the axis of a nonbare edge

Let delta_t be the restored F cut corresponding to unit tree edge t. Define unused capacities U to be the sum, over all bare edges and the marker, of their allowed number of cut crossings minus their actual number. All terms are nonnegative; J is saturated. Counting cut incidences in the two ways gives the exact identity

    sum_{t in Tcal} (|delta_t|-3) + U
       = 2(b+c'-2W) = S.                                  (2)

In particular at most S unit cuts are nontight (cut size >3), and at most 2c' unit cuts cross the marker.

For a specific edge g in J, consider the unique tree axis from phi(u) to phi(v), length 2w_g. Project each anchor's image to this axis by its tree gate (nearest vertex). Every other nonbare edge joins anchors of the same projected coordinate, since its tree image is edge-disjoint from the entire axis. Bare edges change coordinate by at most two; the marker moves at most 2c'. The single edge g crosses its whole axis. Thus the bands on this axis give an honest separator in F whose only long crossing logical edge (apart from the explicitly costed marker) is g. This property does not depend on the maximum degree of any original vertex. It is a useful low-range geometric constraint on high excess, but does not control the cardinality of a coordinate fiber.

There is also a simpler diameter diagnostic in a restored skeleton with no nontrivial size-three cuts: all tight cut copies isolate single vertices. Along any tree path at most two distinct singleton cuts can occur (one at each end), because cuts along an oriented path are nested with strictly different anchor sides. Allowing multiplicity two gives at most four tight unit cuts on a path. Hence

    diam(Tcal) <= S+4,
    w_g <= (S+4)/2 for every g in J.                        (3)

This restricted case requires the stated cut hypothesis. A large value of S means the branching budget is not near equality; it is not an order bound on its own.

## 4. Extraction of genuine rails from a chain of tight cuts

The following works along **any** simple tree path, not just the axis of a single nonbare edge. Suppose it has length L in unit tree edges. There are at least L-S-2c' tight marker-free cuts along it. Orient these cuts consistently towards one end of the path, so their original anchor sides are nested. Greedily take cuts at unit positions separated by at least three, obtaining r>=ceil(max(0,L-S-2c')/3) selected cuts (using the actual good count can be much stronger than this global lower estimate). No true bare edge crosses two selected cuts, since its entire tree path has length at most two. Consecutive selected cuts are distinct. Choose actual anchors x,y outside the two extreme cuts, on opposite sides, so all selected cuts separate them.

By 3-vertex-connectivity of the original restored F there are three internally vertex-disjoint x-y **logical paths**. They are genuine paths of F, not paths in Tcal; call them rails. Every selected cut has exactly three edges, and each of the rails must cross it at least once. The paths are edge-disjoint, hence each crosses every selected cut exactly once, in the same order. Divide the original anchor sets into successive slabs between the selected cuts. In each intervening slab:

* Each rail either has a connected segment of actual vertices in the slab, or bypasses it via one single edge crossing both selected boundaries.
* At most one rail bypasses a slab: no bare edge crosses both boundaries, the marker crosses neither, and each boundary cut has exactly one J edge.
* Thus two or three rail segments lie in the slab. Their boundary edges are the only edges from the slab to the outside. A bypass does not have an inside endpoint and is not a boundary edge of that slab.

All the active rail segments of a slab belong to a single connected component of its induced subgraph in F. Otherwise a component meets just one active rail (there are only two or three), and the two boundary edges at that rail's ends would be its only edges to the outside. This would be a cut of size two in F, impossible. A component disjoint from the rails also cannot have any edge out of the slab. In particular there is an actual **rung**, a shortest path between two different rail segments, with its open interior missing all the rails. Distinct slabs give disjoint open supports and distinct rail tips. If all three segments occur, one can instead take a minimal connecting subtree between all three; it gives either a tripod with a private junction or two links meeting at a tip on a rail. This only asserts connectedness, not prescribed prices on that subtree.

There is at most one intervening slab containing the formal marker: its ends are never separated by any selected cut. Discard that slab if present. All other rung supports are real in G. By pigeonhole, at least a third of the remaining slabs' chosen rungs join the same pair of the three rails. If either chosen rail uses the formal marker between tips, split the list at its slab and keep the larger side. Since only one rail can use that edge, this costs at most a factor two. If the marker is outside all tips, just trim it off. We obtain at least

    max(0, (r-2)/6)                                         (4)

rungs on two actual logical rail arcs, ordered along both rails, with disjoint physical expansions. This is a bounded-loss conversion of tight laminar cuts to **genuine path geometry**. No arbitrary path in the accounting tree is lifted, and actual slot prices on the extracted logical rails have not been bounded.

When the chosen tree path lies on one J edge of weight w_g, the rail consisting of that edge itself can be chosen as the bypass throughout: the restored F minus that edge is 2-connected, so there are two internally disjoint u-v return paths (if a direct marker path occurs it is formal and handled as above). The two other rails then carry every unbypassed slab. This strengthens the extraction count for a single long weighted excess edge.

## 5. What Mabel's new bounds imply inside these slabs

In a marker-free separated slab U, mark every actual anchor whose logical star is lost on passing to G[U]. At most six anchors inside need marking, since there are at most six boundary edges and a bypass edge has no inside endpoint. If a slab contains original root markers, mark those too (total at most eight). No other degree loss is introduced. All the genuine weak slots of the retained induced logical graph preserve independent physical cycle choices from the opening; its anchor order is below N.

Apply (1) to this actual region with the marked set H. Writing L_U=G[U]-H, it gives

    |U| <= 4 rank(L_U) + (19+24F_0)|H|.                     (5)

In particular a slab whose interior off the marks is a forest has uniformly bounded logical order independent of its slot prices and of the maximum degree in the slab. More generally a slab of growing order must have linearly growing interior cycle rank. Mabel's two-step theorem also forces a linear population of anchor sites beyond distance two of the boundary marks in such a growing slab. This is not the same as assuming all slabs are small, nor does it say the actual rail segment or rung prices are bounded if its logical slab is small. The true additive/relative-gap menu properties still have to be used.

The next possible closure is to exploit the three-rail or two-rail actual sequence, either when its slabs have uniformly bounded logical order or when they are rank-rich. The existing signed connector and seven-interval comparisons require appropriate signed-cost versus lower-price control on the assembled paths. It would be invalid to treat the unit metric coordinate as a physical price or to claim that the rail sequence alone forces a dyadic. A large atom can also have a metric tree of small diameter or a large slack S, or be entirely bare. Those cases are not eliminated by (2)–(5).

## 6. Independent controls

See [Pass369Control.js](Pass369Control.js) and its [receipt](Pass369Control.json). Besides the Mabel arithmetic controls of Section 1, it exercises 194 synthetic two-rail-bypass and three-rail fixtures, verifying integer cut loads, the unused-capacity identity, 20,176 tight unit cut copies, 6,790 spaced cuts, and 6,403 nonmarker slab cross-links (3,266 with a bypass and 3,137 with three active rails). These fixtures instantiate the cut/rail geometry and are **not** asserted to meet the full physical dyadic-avoidance conditions. The general laminarization, path extraction, and marked-region arguments are written, with no new Lean claim. Mabel 783875e is new this pass; Eastern 55ced8d and Clarence 83e9975 remain unchanged at the start.

**Unrestricted vertex ceiling open.**
