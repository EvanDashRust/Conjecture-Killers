# Pass 515 — Local polynomial cycle cuts and simultaneous access to packing rims

30 December 2026 UTC. Mabel's new [polynomial circumference-cut theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/polynomial_cut.md) substantially improves the physical path-control function from exponential to polynomial in the length cutoff. It supplies many disjoint long cycles inside a large raw ordinary body even after substantial damage. The next difficulty is access to those cycles: a count of cycles in a graph does not imply that a particular large circuit sees them.

Here we transfer the polynomial chain price theorem to a **local** cut around any specified family of genuine disjoint cycles. Remote components may have arbitrary order and circumference. The price is paid by the original cycles themselves, not by an arbitrary outside connection of uncontrolled length. A grouped version of Menger's theorem then yields actual mutually private paths between any bank of long physical rims and a maximal packing at a smaller length threshold. We can require distinct bounded-size bins at *both* ends, and consequently real separated tips along the rims. These are either actual contacts or true paths, distinguished explicitly. Neither a full counterexample nor an absolute vertex ceiling is established.

## 1. A local polynomial cycle-cut theorem

Use the one-defect minimum N, all graphs simple and finite, all physical path and cycle lengths in edges. Let G be dyadic-free of order at most N. Fix a set H of h>=1 actual sites containing all sites of degree below three. Let C_1,...,C_k be vertex-disjoint actual simple cycles of G, all of length at least L>=4. Suppose that **each component of G-H meeting any of these cycles has circumference strictly below L**. No condition is imposed on a component that does not meet the chosen cycles. Write m=sum |C_i|. Let J>=2 bound the number of possible power prices on actual simple paths in G (including one and two).

There are absolute constants C,d from the polynomial chain-price theorem such that

    m <= B(L) h J,      B(L) = C L^d .                       (1)

The exponent and constant remain unevaluated. In particular the cost is independent of the order, number, circumference and maximum degree of all the untouched components, even if they contain almost the whole graph. There is no need to join them to the chosen physical cycles.

We can also allow source cycles shorter than L: those avoiding H then have length <L and cost at most L per such cycle; apply the proof to the other cycles. The displayed result for the long bank has no additional k term since every chosen cycle must meet H and the cycles are disjoint, so k<=h.

### 1.1 Delete the remote components, not their good neighbors' incidences

Let G' be the subgraph induced by H and every component of G-H meeting the chosen cycles. It is still dyadic-free, of order at most N. Every site outside H has its complete original G-degree in G', since a component of G-H has no neighbor outside its component except at H. Any of the selected cycles lying entirely in H costs its own sites without affecting this argument.

Every remaining component of G'-H has circumference below L by hypothesis. Crucially we will use only assertion (1) of Mabel's polynomial_cut.md, the **component chain price estimate**, on G'. That assertion does not require G' to be 2-connected. Its separate arbitrary-disjoint-path statement needs 2-connectivity and is not applied to this possibly disconnected smaller graph.

Each source cycle loses at most as many vertices as it meets in H. Since it has length at least L it must meet H. Deleting H from the whole bank leaves at most h disjoint simple path fragments (singleton fragments allowed); write r for their count. All their actual endpoints belong to G'-H. The total number of removed cycle vertices is at most h and at most 2h original cycle edges have an endpoint in H. We know the actual simultaneous closure of these path fragments: they were already part of the original bank of vertex-disjoint true cycles.

### 1.2 Filled incidence forest and the private middles

Use the block-incidence forest T of G'-H as in [Mabel's original physical payment proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/cut_path_bound.md#a-sparse-incidence-skeleton): keep all real sites, with one extra center for each block, including bridge blocks. Connect each center to its actual member sites. The graph is a forest. For each fragment take the unique tree route between its actual endpoints. It records the successive blocks of positive-length transits in that fragment; an actual simple path cannot excursion into an off-route block and return to the same joint.

In each touched tree retain the minimal subtree containing these routes, equivalently the subtree spanned by the selected endpoints. A singleton endpoint is allowed. The leaves of the retained forest are among the at most 2r selected endpoints. Mark real sites consisting of:
* the original H and all fragment endpoints;
* retained real sites of degree different from two in the filled forest;
* all retained real neighbors of a branching block center (one of degree at least three in the filled forest).

As in the elementary tree degree sum, there are O(r) marked additional real sites, because the total degree at all branching nodes is O(r). Let U be H together with these marked real sites. Empty and singleton trees contribute only their selected endpoints. In particular |U|=O(h+r)=O(h).

Delete the branching centers for bookkeeping only. The remaining degree-two centers occur on alternating chains between real marked sites:

    v_0, B_1, v_1, ..., B_t, v_t.

Keep a chain in the cost calculation only if some fragment actually uses one of its centers. Then that fragment uses the whole chain: it cannot terminate at an unmarked real joint or exit at a degree-two retained center. Also a degree-two center cannot be used by two distinct fragments, since both would have to use its same two retained member sites, contrary to vertex-disjointness. The same fragment cannot visit a block twice, by the block tree. For t>=3 price the middle from v_1 to v_(t-1), leaving the first and last block transits fixed. For t=1,2 leave the entire chain fixed. This is exactly the real-middle convention from the simultaneous physical payment proof, now needed only for chains actually used by the chosen cycles.

Two such middle portions belong to different connected components of G'-U. Indeed if they belonged to one G'-H component, the unique incidence-tree route between them is already in the filled forest and passes through a marked real site separating their chains. Any physical route between the middles after deleting U would project to a tree walk avoiding that real site, impossible. Also no block on a middle has another marked real site in its interior: its membership edge to that site would be in the filled forest and would either make the center branch or terminate the chain at a mark. The two actual endpoints of the middle are not marked.

The true maximum passage r_i between those two endpoints **in their component of G'-U** is realized by following precisely the middle block list: any excursion outside it would have to return through a repeated cut joint. All alternative terminal passages between them stay in those blocks. Thus each priced middle uses an actual pair of terminals in a different component of G'-U, and those components all have circumference below L and all non-U degrees full in G'. The number f of priced middles is O(h+r), one for each relevant filled chain.

### 1.3 Physical payment by the original source cycles

Let v denote the total original cycle edges not covered by the priced middle passages. We claim

    v = O((h+r) L^2).                                      (2)

Indeed edges incident with H cost at most 2h. Every first and last block, or short chain, contributes at most 2L^2 per chain using the elementary longest-path/circumference bound on a 2-connected nonbridge block (a bridge is a single unit). At a branching center with d retained neighbors there are at most d actual visits: each uses distinct members of the retained incidence edges because the fragments are vertex-disjoint. Each visit is a real simple path of length at most L^2 in that block. The sum of d over all such centers is O(r). A singleton has no internal edges to charge. This establishes (2); in particular it charges no arbitrary connector to a remote component.

Apply the new polynomial chain-price theorem on G' with the enlarged cut U, to the f actual middle terminal pairs just obtained. We get genuine intervals of prices [l_i,u_i] with signed cost s_i=2l_i-u_i satisfying

    s_i <= -eta r_i + e_i,    e_i>=0,
    sum e_i <= C L^C (f+|U|J)

for an absolute eta>0. The original comparison orders, full-degree sites outside the enlarged cut and power-price cap all retain their license. The price selections use only the original middle block supports, not any folded decorational apex.

We can substitute these passages **simultaneously** into the original source cycles, with every edge counted in v remaining fixed. To see privacy in a block used by a middle, any other cycle fragment visiting that block by an edge would have used its center, which is impossible at a degree-two center. If a real site of the block were on another fragment without using one of its edges, that site would be a real node of the other incidence route (including singleton endpoints and cut joints). The membership edge to it would then belong to the filled tree, violating the degree-two center condition unless it were one of the two actual middle contacts already occupied by the first fragment. Thus no different fragment meets the open replaced block. Different middles lie in separate components after U, and their choices stay in their fixed block lists. This preserves simplicity of each original cycle and their mutual vertex-disjointness, even if one cycle has many fragments in the same original component.

On any one source cycle, independently adding the chosen intervals and the remaining fixed edge costs gives a full integer interval of actual simple physical cycle lengths. Its lower endpoint is at least three and none is a power of two, so the upper endpoint is at most twice the lower endpoint minus three. Equivalently its total signed cost is at least three. In particular summing over the original cycles gives

    0 <= v + sum_i s_i
       <= v - eta sum_i r_i + sum_i e_i .

This is the simultaneous payment. It uses the real original closed bank rather than assuming a cheap connection from a local path to an outside component. Hence

    sum_i r_i <= eta^(-1) (v+sum e_i),
    m <= v+sum_i r_i <= C' L^d h J

after increasing absolute constants. This proves (1).

**Difference from the full cut theorem.** The global arbitrary-disjoint-path bound in polynomial_cut.md requires every component off the cut to have bounded circumference and uses 2-connectivity to find cyclic bypasses in a selected incidence skeleton. Here the only paths to be paid are already parts of a real closed cycle bank; their own original closure avoids any outside payment. We may therefore remove all remote high-circumference components at the start. In particular we do not apply the global path theorem directly to a smaller graph which might have cutvertices.

## 2. A local access rank from any long cycle bank

Fix a set X of x sites containing every degree-below-three site of G. Let P be **any packing of pairwise vertex-disjoint actual cycles of lengths at least L in G-X, maximal under addition of another such cycle**. Write W for the union of their actual vertex sets. The packing need not be maximum by weight or cardinality. By maximality every cycle in G-X-W has length <L.

Let S be the union of any chosen source bank of vertex-disjoint actual cycles of lengths at least L in G, with total order m. They need not be disjoint from X or from W. Let t be the maximum number of pairwise vertex-disjoint actual S-to-W paths in G-X, allowing a one-vertex path at an intersection. Paths may be trimmed at the last source and the first target: apart from their two tips their open interiors avoid both S and W. The rank satisfies

    t >= m/(B(L) J) - x.                                  (3)

In fact by vertex Menger, allowing cuts at either set of endpoints, there exists a set D of t real sites in G-X meeting all such paths. In G-(X union D), every component which meets a source cycle avoids all W sites that survive. Its cycles all lie in G-X-W, hence have length <L. Apply (1) locally with H=X union D. The assumption on the cut holds even if a remote component of G-(X union D) contains many of the selected packing cycles, or other enormously long cycles. All full-degree conditions follow from the fact that X already contains the original deficient sites. If X and D are both empty, any nonempty long source bank would contradict maximality directly; otherwise (1) applies as written. This proves (3), including the case where some source cycles were removed completely by H.

Thus a long source circuit cannot have only a small vertex interface to a maximal long-cycle packing. Unlike a lower bound on the packing's order, this result refers to whichever actual source cycles have been specified.

## 3. Grouped access: private paths with separated actual tips on both sides

A high ungrouped rank may concentrate every endpoint in a tiny portion of a rim. We refine the theorem to account for both sets of physical tips and a freely chosen observation scale.

Partition S-X into source groups of actual vertices and W into target groups of actual vertices. Give a group g a positive integer capacity c_g. The groups are disjoint within each side (the two partitions can overlap at actual source/target intersections), and require

    |g| <= A c_g                                           (4)

for a fixed integer A>=1. No group is assumed connected; the important case below consists of actual consecutive bins of the cycles. Define t_A to be the maximum number of private actual S-to-W paths with at most c_g tips in every group, with the same vertex-disjointness and first/last-hit convention. Then

    t_A >= max(0, (m/(B(L)J)-x)/A).                        (5)

### 3.1 Exact translation of the flow cut to physical graph sites

Use a directed split-vertex network on G-X. Every actual site has capacity one on its in-out edge; edges between sites have capacity greater than |G| plus one (or any larger finite value). Source group nodes receive capacity c_g from a super-source and have high-capacity outgoing arcs to each member. Target group nodes have analogous high-capacity arcs from their members and capacity c_g to a super-sink. Do not allow a physical edge to enter a source site or leave a target site. A source site which is also a target can still be used as the genuine one-vertex access. With a suitable finite high-capacity bound, the entire maximum flow is at most |G|. These rules do not exclude any needed connecting test: a physical path from a source set to a target set can be trimmed to have no internal occurrence of either set, starting at the last source before a first target. Each integral flow decomposes into private paths, ignoring any cyclic part.

A minimum cut of this network has cost t_A. No high-capacity edge can cross it, since cutting every actual vertex is a cheaper finite cut. It consists of cut site-capacity arcs and possibly cut group-capacity arcs on the source or target side.

Turn this cut into a real graph deletion H as follows:
* include X and every vertex with a cut site-capacity arc;
* for every cut group-capacity arc delete **all the actual vertices of that group**.

By (4), counting a site only once can only improve the bound

    |H| <= x + A t_A .                                    (6)

If an actual path in G-H joined a surviving source and target, trim it at the last source before its first target; its original endpoints, all split sites and both group-capacity arcs would survive the network cut. That would give a source-to-sink path across the cut, impossible. This trimming is done **after** deleting complete groups. One cannot merely cut a group node and retain its physical sites as if those sites were available for the later component proof.

Therefore each component of G-H meeting a surviving source site avoids W and has circumference below L. Applying the local cycle-cut theorem to the fixed original source cycle bank gives m<=B(L)J |H|, and (5) follows. This argument counts the true paths and groups with their real endpoints; no arbitrary multiple uses of a label are admitted.

### 3.2 Consecutive bins: independent separation of both rim coordinates

Use one capacity per group. On each original source or target cycle partition the physical cyclic order into balanced consecutive bins of at most A sites, using ceil(length/A) bins. Delete any X sites from the source bin membership but keep the original physical coordinates. A cycle shorter than or equal to A has only one bin; other cycles have all bin sizes at least floor(A/2). These are bona fide groups of capacity one satisfying (4).

Equation (5) gives real disjoint paths with one tip per source bin and one per target bin. Color the cyclic adjacency graph of each cycle's bins using at most three colors, on each side separately; a singleton bin is harmless. Of the nine pairs of source and target colors, one retains at least t_A/9 of the paths. On every given source cycle, and on every given target cycle separately, two remaining tips in different bins have at least one entire intervening bin on either cyclic route between them. Their shorter distance in that original physical cycle is at least floor(A/2). For a shorter cycle there is at most one such tip. This is a **simultaneous separation in both rim coordinates**, obtained without assuming an order agreement between the ends of different paths. It is compatible with later selection by a real noncrossing, aligned or reversal criterion.

If a retained path has one vertex, it is an actual shared source/target site. One cannot count that as a positive-length external connector for a perimeter exchange. The other paths have genuine open interiors missing both banks. In particular at least t_A/9 minus the number of retained trivial contacts are true nontrivial private links. If the two banks were disjoint, every path in this conclusion would be nontrivial; for long source cycles avoiding X, maximality would then itself exclude that configuration. In applications with partial intersection the output is an exact **contact-or-link** alternative. No assertion is made that every link enters a different target rim (only different chosen bins), or that it admits another disjoint link at the same rim.

### 3.3 A stronger quota theorem for whole source cycles

There is a different useful cut transfer if the aim is **b actual private accesses from each source cycle**, for a fixed positive integer b (particularly b=2). In this variant, allow a path to pass through sites on *other* source cycles. Thus the following paths are genuine and globally vertex-disjoint, but are not automatically private connectors between all the source rims considered as whole cycles. This difference is essential to the proof.

Give each source cycle a single source node with capacity b, regardless of its size. Give the target groups their capacities c_g with |g|<=A c_g as before. Allow physical incoming edges to all source sites, but stop paths at the first W site as before. Let t denote the maximum flow, with at most b paths originating on each source cycle. Suppose all k selected source cycles have length at least

    T >= max(L, b A B(L) J).                              (5a)

Then

    t >= bk - x/A.                                        (5b)

In particular, except for at most floor(x/A) source cycles (or all k if that bound exceeds k), there is a simultaneous family with exactly b accesses originating on each. The deficiency bk-t is an integer.

To prove this, in the minimum cut let k_0 count the cut source-cycle capacity arcs, which have combined cost bk_0. **Do not delete the vertices of those cycles**. Instead omit those particular cycles from the source bank to which the local theorem will be applied. This is why flow is permitted to traverse other source cycle sites. Delete X, the cut actual site vertices and the members of cut target groups as before, but no vertices solely because their source node was cut. The resulting real set H has

    |H| <= x + A(t-bk_0).

Any surviving vertex of an uncut source cycle cannot reach a surviving W site in G-H: the connecting physical path, stopped at the first W site, would still be available to its uncut source capacity arc, even if the path crosses a source cycle omitted from the new bank. All components meeting the surviving uncut source bank thus have circumference <L. Apply (1) to that bank. Its original total order is at least T(k-k_0), including any of its vertices removed in X. Hence

    T(k-k_0) <= B(L)J [ x + A(t-bk_0) ].

By (5a), bk-bk_0 <= x/A+t-bk_0, proving (5b). If the uncut bank is empty, the cut already costs bk and the result follows. Because we omitted entire source cycles from the bank rather than deleting their possibly enormous vertices, the source-side cost is independent of their largest circumference.

Extract the resulting integral flow. For each access trim its beginning to the last visit to **its own designated source cycle**; this preserves the originating cycle, disjointness and target group, and ensures that the corresponding open path misses that cycle and all W. Thus for b=2 the theorem genuinely supplies two independent contacts or approaches at all but the stated number of named large source cycles, after a prescribed deletion X. The two target groups need not belong to the same rim. Paths originating on one cycle can still meet other source cycles, so this statement alone does not license a simultaneous exchange of the *whole* source bank. It does remove the obstruction of a single shared vertex bottleneck preventing two approaches to almost all of a large source bank.

At the growing scales of §4, Mabel supplies a bank of k>=p^(1-epsilon_0) disjoint source cycles of length >=p^(delta_0) after deletions, for any chosen fixed epsilon_0>0 and corresponding delta_0>0. Choose target threshold L=p^delta and target bin scale A=p^beta with d delta+beta<delta_0/2; J=O(log p). With b=2, (5a) then holds throughout the bank for sufficiently large p. If the protected set has order at most p^(1-epsilon) and epsilon_0<epsilon, the loss x/A is o(k). Hence this yields a two-access family at **all but a vanishing fraction of those actual port-avoiding source cycles**, against any maximal target packing at the smaller scale. Distinct target bins of capacity one are used. One-vertex contacts remain counted honestly, and a path may cross another source rim; the next physical task is a controlled choice of a subset for which these interior crossings can be paid or avoided. This is more than the ungrouped rank bound.

## 4. Consequences at growing physical scales

Use G 2-connected, still of order at most N. Let C be a *longest actual physical simple cycle*, of length m. The original 2-connected path/circumference inequality bounds every simple path of G by m^2, so J=O(log(2m)) suffices. Take any fixed 0<epsilon<1. Let X have at most m^(1-epsilon) sites, including all deficient sites, and choose fixed positive delta,beta with

    d delta + beta < epsilon/2,

where d is the absolute exponent in (1). Take L=ceil(m^delta), A=ceil(m^beta), and any maximal packing of cycles of lengths at least L in G-X. The constants d,C are still those of the written polynomial chain theorem. For large m equation (5), followed by the nine-color thinning, gives at least m^(1-epsilon) **genuine private accesses with separated endpoints**, counting one-vertex contacts as such, and separation at scale floor(A/2) wherever more than one tip lies on a rim. Indeed the main lower term is Omega(m^(1-d delta-beta)/log m), and the error x/A is of strictly smaller order.

This concerns one prescribed large rim, not merely the total coverage of a maximal packing. The same inequality applies to a bank of source cycles with total m and a global J bound; in that case use m/(B(L)J) exactly, or allow the error from short source cycles as in §1. The number of paths grows at a sublinear-power loss even after deleting any prescribed m^(1-epsilon) sites, with the cutoff and bin scale chosen in advance. The whole-source quota variant above gives two private paths per almost every sufficiently large source cycle, but not two ending at every arbitrarily nominated target cycle.

An ordinary raw body Y below N has a true maximum terminal passage p and is 2-connected. Taking its longest physical cycle length m gives

    sqrt(p) <= m <= 2p.

The first inequality is the same 2-connected longest-path estimate. For the second, disjoint approaches from the two actual poles to any actual cycle exist by 2-connectivity, allowing a trivial approach; choosing its longer arc gives a real terminal passage of length at least half that cycle. Consequently the access theorem applies on a growing physical scale inside such a raw body and all paths and contact distances are actual. In particular if Y is one of the private dominant raw descendants of Pass 512, these accesses stay inside that descendant, independently of the disjoint raw bodies in other arms.

Mabel's separate robust packing consequence (polynomial_cut.md §7) allows the **source** bank to be chosen after deleting a prescribed sublinear-power set and both actual ports, with almost linearly many disjoint long cycles in the true maximum price. Equation (5) can be applied simultaneously to that entire source bank against a maximal packing at any smaller threshold, for example L=p^delta and bin width p^beta with fixed sufficiently small delta,beta. Its total order, not a guessed overlap mass, is the source quantity. As before the result may supply many genuine shared sites, which must not be mistaken for disjoint connectors between different rims. In this application existing maximal packing also implies at least one contact per source cycle without a flow argument; the stronger new statements are the local criterion on an *individual* long source cycle and the independent grouped constraints on both actual rim coordinates.

### Repeated foreign-rim access on a longest actual source cycle

There is an additional direct physical price cap when the target rim R is disjoint from the longest actual source cycle C and receives k>=2 of the nontrivial accesses above. Choose the k private actual paths, with distinct tips on both rims and interiors missing them, and let their true path lengths be ell_i. For two of them let d_C be the shorter arc distance on C. Use the longer arc of C and the longer arc of R, together with both actual paths. This is a simple cycle (the rims are disjoint and the paths private) of length at least

    m - d_C + |R|/2 + ell_i + ell_j .

Because C is an actual longest physical cycle, its length is at most m. Hence d_C>=|R|/2+ell_i+ell_j. Order the k source tips cyclically. Each clockwise gap is at least the corresponding shorter gap, and their sum is m. Summing the k inequalities (for k=2 both arcs are counted) gives the exact restriction

    k |R|/2 + 2 sum_i ell_i <= m.                           (7)

This is valid even though R came from a different packing rather than from a shared optimizer; no relative score or maximum-order property of that packing is needed for (7). A rim receiving one link has no such charge. Also it would be wrong to apply the merging inequality to a target rim intersecting C: the complementary arcs then need not be disjoint. In the applicable disjoint-rim case (5) and (7) narrow both the number and total true cost of the usable repeated approaches. The remaining single-link and intersecting-rim cases must be addressed by real support geometry.

## 5. Mabel's concurrent theorem and scope check

The new source is [Mabel's commit 48b9a7d](https://github.com/EvanDashRust/Conjecture-Killers/commit/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d), in particular polynomial_cut.md. It replaces the exponential threshold in physical chain pricing by polynomial cost using three separate mechanisms: a constant bound on a common modulus within sufficiently long chain packets, a bounded common difference realized on distinct physical links, and an entropy partition that stops at the actual observation spacing rather than individual physical sites. I read that derivation with its stated dependencies; this is not an independent replay of the two-direction and variation comparisons. The localized transfer in §1 depends on its first inequality (priced components) only. No use is made here of its later global path-coverage conclusion on a disconnected graph. The new polynomial bound on paths and its Erdős-Pósa consequence are genuinely stronger than simply bounding the maximum path price by the size of the whole body.

Pass 514's port-deleted ordinary-body order ceiling and fixed-threshold off-packing congruent-core closure remain useful; Mabel's new path bound now supplies much faster control of the path part in these comparisons. The whole-source quota theorem now supplies paired access with globally private paths at nearly every large source cycle. The exact unresolved issue is to pay the crossings of other source rims and group the target tips so that enough of those pairs yield independently adjustable passages or a physical rim exchange. Alternatively a strong hereditary price/packing descent may still close the root. The present theorem does not turn a large access rank into an assumed pair for each cycle; it also does not substitute physical circumference for the maximum *logical* circumference. Those are separate claims.

### Further concurrent work at the end of this pass

Mabel's later [commit da16a55](https://github.com/EvanDashRust/Conjecture-Killers/commit/da16a55106ec451f299eedf53efe7abb90d7bf7b) gives two complementary advances. The [private rigid descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/da16a55106ec451f299eedf53efe7abb90d7bf7b/Research/Erdos64/work/astra63/private_rigid.md) finds an actual first-crossing rigid occurrence in a low-relative-excess private restoration of maximum p, whose own opened logical circumference and price are both at least p/log^b(2p) for a fixed absolute b. The negative-excess version has stronger signed/minimum control under its separate logarithmic-ratio trigger. The [deterministic binary height test](https://github.com/EvanDashRust/Conjecture-Killers/blob/da16a55106ec451f299eedf53efe7abb90d7bf7b/Research/Erdos64/work/astra63/deterministic_parallel.md) explicitly checks the real donor-copy order reserve needed for that descent. The [bare-count pricing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/da16a55106ec451f299eedf53efe7abb90d7bf7b/Research/Erdos64/work/astra63/bare_count_prices.md) sharpens the price parameter to the number of actual bare logical edges, under its stated root/proper-circuit convention. I reviewed the statements and scope; their full new finite height derivation and arithmetic controls were not rerun during this pass.

Here is a direct meeting point with the present access theorem. In each near-top low-relative-excess arm of Pass 512, use Mabel's selected rigid body Y with own opened logical circumference m_Y >= p/log^b(2p). Choose a genuine simple physical realization of a longest opened logical circuit *in that occurrence* (no marker). Its source cycle length is at least m_Y. The body's true terminal maximum is at most the original arm's through maximum, so the physical power-count bound is O(log p) by 2-connectivity and the prescribed-pole maximum. For this chosen actual physical source cycle, (5) now gives, after any protected set of order <=p^(1-epsilon) including both actual ports, at least p^(1-epsilon) private contacts or links to any maximal packing at sufficiently small fixed power threshold L=p^delta with bin scale A=p^beta, using d delta+beta<epsilon/2. The polylogarithmic loss in the source cycle length is absorbed for large p. The paths lie inside the selected actual ordinary body, and when that body's ports are protected its internal cycles stay separate from the outside arm. This avoids needing the descendant itself to possess a new bipartite folded core. It still does not prove that the source cycle avoids the protected poles, or that arbitrary accessed rims are disjoint from the source cycle. The cut theorem permits such source contacts with X. To turn the resulting contacts into a global dyadic cycle, the packing overlap and two-rim routing issues remain.

[Controls](Pass-515-controls.js) · [Receipt](Pass-515-controls.txt). The finite tests independently construct actual block-cut forests of synthetic graphs and substitute real private middle paths into two disjoint source cycles, checking the local cut and the privacy of replacements. Additional grouped flow tests extract genuine vertex-disjoint paths and translate actual minimum cuts into graph deletions, verifying separation of every surviving source and target site, including intersections. In the separate whole-source quota controls we omit cut source groups from the bank, retain their physical transit sites, and verify separation of all uncut sources from surviving target sites. These are finite topology/flow checks on synthetic inputs that need not be dyadic-free; the inherited polynomial chain-price and margin theorems are written dependencies. No unrestricted vertex ceiling, Lean closure or final answer to Erdős #64 is claimed.
