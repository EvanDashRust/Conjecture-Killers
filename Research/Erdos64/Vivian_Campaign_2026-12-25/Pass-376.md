# Pass 376 — Rank and deletion resilience of actual near-dyadic witnesses

28 December 2026 UTC. **Written rank theorem and sharper physical near-cycle forcing.** Pass 375 showed a near-cycle alternative at every active slot, with a narrow width exception. We now show that large active intervals force many linearly independent real near-cycle witnesses, not merely one near cycle that can be reused in every comparison. The proof uses a cycle-space pivot deletion that keeps an actual terminal path. It also gives a rank-budget restriction along nested bodies and an explicit local width cap conditional on near-cycle rank. These are new structural reductions, not an unrestricted order ceiling.

## 1. General charged chain, sharper near-cycle offset

Work in the first-failing weak singleton setting below the one-defect minimum N, from [Pass 374](Pass-374.md) and [Pass 375](Pass-375.md). Let K be any connected actual turn graph strictly smaller than X, with distinct ends x,y, truncated degree deficit

    k=(2-deg x)_+ +(2-deg y)_+ +sum_{v not x,y}(3-deg v)_+.

It need not be an induced subgraph, nor 2-connected. All exterior paths of a genuine integer interval I=[a,2a+c] meet K only at x,y and are independent of its interior paths. Assume c>=0 and their combinations with the turns are true simple dyadic-free cycles. The initial width is W=a+c. We use a positive integer comparison budget U>=k, with W>=2U. The size limit on K, and all later smaller-body comparisons, is the order of the least failing X, not a bound on the original host.

Keep the actual block chain joining x,y. With A nonbridge blocks, J single bridge edges, e0 paid leaf ends and consecutive-bridge joints, and r_i extra bivalents in block i, the [site deficit accounting](https://github.com/EvanDashRust/Conjecture-Killers/blob/787a901fb63219c1a10edceab0b591f777c58a4c/Research/Erdos64/work/astra63/site_deficit.md) gives

    J<=A-1+e0,     e0+r<=k,     r=sum r_i.                  (1)

This accounting holds for arbitrary k, not just k<=3. Each omitted branch attaches at one joint and contains at least one deficient site by minimality below N, so can pay one distinct charge there. An internal bivalent of a nonbridge block and a leaf or two-bridge joint never spend the same charge. With A=0 the chain is a path, J>=1, and e0>=2.

Perform the spare reductions of [Pass 371](Pass-371.md) in all nonbridge blocks, stopping if one creates a dyadic. Every newly created dyadic has a simple physical lift into its original block of length D+j, with 1<=j<=2r_i<=2k. A deletion-only operation cannot newly create a dyadic; any new one uses an artificial replacement edge with positive lift. The previous operations have private deleted sites, so the iterative lift is simple.

If none is created, each resulting ordinary nonbridge supplies a raw interval [l_i,2l_i+3] by the smaller-body hypothesis. If the final spare operation would reduce a terminal triangle to a bare edge, stop just before this last operation and use its actual [1,2] turn. Let tau count these terminal triangles. With h the sum of shorter-lift bounds across all blocks, the aggregate comparison interval [l,2l+e] satisfies

    e=3(A-tau)-J >= 2A+1-3tau-e0,
    h<=2(r-tau)<=2(k-e0-tau).                             (2)

When A=0, use [J,J] and e=-J,h=0. All independent comparison choices lift inside the original respective blocks and bridges; every comparison price q has at least one genuine original lift of extra cost between zero and h. No compatibility between different paths in the same block is required. W>=2U>=h, so the phase theorem from Pass 375 gives a single avoided dyadic band with

    ceil((c+e+1)/2)<=d=D-a-l<=h-1.

The lower endpoint q=l and shortest outside price a supply a real cycle of length D+j, 1<=j<=h-d. Substituting (2), including the paid bridge/triangle charges rather than losing them in a crude bound, gives

    h-d <= 2k-A-1-ceil((c+tau+3e0)/2)
        <= 2k-2-ceil(c/2).                                (3)

The last inequality follows immediately when A>=1; if A=0, the two leaf ends imply e0>=2. A band requires D>=4, since the exterior width is at least two and a band after D=2 contains just the single integer three.

**General near-return theorem.** For any such K and budget U>=k with W>=2U, there is either an actual cycle wholly in K of length D+j, 1<=j<=2k<=2U, or a real cycle using the outside interval with D+j, 1<=j<=2k-2-ceil(c/2)<=2U-2. If k=0 an avoiding turn of this form is impossible. If c>=4U-5, the exterior alternative is impossible for every k<=U, so an interior near-cycle is compulsory. This strengthens the earlier six-edge exterior bound at k=3 to **four** above a dyadic (and below that when the exterior has positive excess), and does not restrict k to three.

The width premise remains important; the theorem is not asserted for h exceeding W. The Pass 375 blockwise argument handles extra width-five cases at k=3 separately.

## 2. Avoiding a prescribed deletion set

Keep K and its fixed independent exterior as above, and write k0 for the initial charge. Suppose a set F of actual edges is deleted and x,y remain in one component of K-F. Retain that component. The charge is at most k0+2|F|; every lost incidence can increase the truncated deficit by at most one, and dropping other components does not cost any further incidences of the retained component. If desired, use the exact change on the whole edge-deleted graph:

    Delta k=sum_v [(t_v-deg_K(v)+deg_F(v))_+
                    -(t_v-deg_K(v))_+],
    t_v=2 for x,y, 3 otherwise.                           (4)

This can be much less than two per edge at high-degree vertices. For vertex deletion S avoiding x,y, the analogous bound after keeping the x,y component is

    k' <= k0 - sum_{v in S}(3-deg_K(v))_+
                 + |E_K(S,V(K)-S)|.                       (5)

The vertices actually retained do not lose an edge to another retained component. For example deletion of an extra bivalent costs at most one *net* unit, not two.

If (4) or (5) leaves charge k'<=U, the theorem of Section 1 supplies a real near-cycle avoiding all deleted material. In particular, for c>=4U-5, a near-cycle hitting set of <=floor((U-k0)/2) actual edges that hits all interior cycles D+j, j<=2U, must separate x from y. Without that excess hypothesis it must hit both interior and exterior near-witnesses, with the latter restricted to the true part in K. No claim that arbitrary deletion sets preserve connectivity is made.

### A spare that cannot monopolize the near-cycles

At a marker-end active slot the actual chamber K is 2-connected with one extra bivalent z distinct from its ends (if there were none the ordinary comparison closes immediately), and c>=0,W>=5. Pass 374 forces a near-cycle inside K with offset at most two after smoothing that spare. More explicitly the one-spare comparison must newly create a dyadic: if no dyadic is created, the ordinary result with h<=2, e=3 and c>=0 violates the phase bound; a terminal triangle directly pays excess zero, also closing. In the nonadjacent-neighbor suppression the new edge lifts through z with increment one. If z lies in a nontrivial triangle, deleting it without any suppression cannot create a dyadic, and is therefore impossible in this setting. When one or two ordinary cubic neighbors are suppressed, use the *longer* of the two actual lifts in Pass 371, through z; the new dyadic gives D+2 or D+3 respectively through z. Thus there is a genuine interior D+j cycle visiting z, j<=3.

Now delete z entirely. The actual chamber K-z remains connected by 2-connectivity and has charge at most two by (5). With U=2, W>=5, Section 1 gives a second near-cycle avoiding z: either interior with offset <=4 or across the exterior with offset <=2. If c>=3 the latter is impossible, so both witnesses lie wholly within K. These two cycles are linearly independent over GF(2) because one uses z and the other does not. No same exponent, disjointness of their entire vertex sets, or exact dyadic closure is claimed. This is a real extra witness even at width five, where the basic rank budget of the next section alone would only force one.

## 3. Rank theorem with a protected terminal path

Let U>=max(1,k0), W>=2U, c>=0. Define families of actual near-witnesses:

* all simple cycles C inside K of length D+j for some dyadic D>=4 and 1<=j<=2U;
* all simple x-y paths P in K for which **some** actually supplied exterior price in I yields a cycle D+j, 1<=j<=2U-2.

For the second family only, add one formal marker edge m from x to y and record the algebraic even edge set P+m. This marker is not used in any physical cycle test. Parallelism with an existing xy edge does not affect the mod-two cycle-space accounting. Let V be the linear span over GF(2) of the internal cycle vectors and these marked-path vectors in the edge space of K+m. Let R_chain be the ordinary cycle rank, edges minus vertices plus one, of the genuine connected x-y block chain in K. Then

    dim V >= min(R_chain+1, floor((U-k0)/2)+1).            (6)

To prove this, first note that the span of *all* formal cycles P+m has dimension R_chain+1. The difference between any two such marked paths is an ordinary even edge set in the chain, giving the upper bound. Conversely for any cycle in one of its nonbridge blocks, the two distinct chain ends have disjoint links to distinct sites of that cycle, stopping at first contact. This is the ordinary two-link consequence of 2-connectivity: if one or both ends already lie on the cycle use trivial links there and avoid that root for the other; otherwise apply the vertex-disjoint set linkage to the two chain ends and the cycle. The two arcs separately extend those links to actual block terminal paths whose mod-two difference is exactly that cycle. Append fixed paths in all other chain blocks. Thus their differences span the cycle space of every nonbridge block; one marked path adds one dimension. The argument also covers a bridge-only chain (rank zero).

Suppose dim V=r<R_chain+1 and 2r+k0<=U. There exists a simple x-y path P with P+m not in V. Extend P to an ordinary spanning tree T of K. Project the algebraic cycle space of K+m to the coordinates of **actual non-tree edges of K**, omitting m. Its kernel is precisely the one-dimensional space spanned by P+m: an even edge set supported only on the tree and m is either empty or the fundamental marker cycle. Thus restriction to V is injective. Choose r actual non-tree coordinates whose restriction to V remains injective (pivot columns in a binary row-space basis). Delete those r actual edges. Every nonzero recorded witness uses at least one deleted edge. The spanning tree retains connectivity and the original terminal path, so the new actual charge is at most k0+2r<=U. The comparison of Section 1, with the *same* original exterior interval, must produce another internal or exterior near-witness in the edge-deleted graph. As an original recorded witness it had a nonzero vector in V and should have been hit, a contradiction. This proves (6).

The full marker near-span need not be generated by independent disjoint paths; it is simply an algebraic record of real witnesses. Pivot deletion gives a way to defeat a *common explanation* of all the near witnesses with too few actual non-tree edges. One may also search for any tree and pivot coordinates with smaller exact (4), rather than using the uniform 2r bound.

If c>=4U-5, exterior witnesses are unnecessary: take V to be the span only of the actual near-cycles inside K. Any ordinary spanning tree has injective non-tree-coordinate projection on the entire cycle space of K, so there is no marker kernel and no minimum with R_chain+1. The result is

    rank of actual D+j cycles inside K, 1<=j<=2U
                  >= floor((U-k0)/2)+1.                  (7)

The same proof remains valid if the near-cycle set is hit by some other actual low-cost deletion set, without a rank premise.

## 4. Return to the active-slot gap: a finite width restriction

Use the actual early-gap conclusion of [Mabel's three-direction comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/three_direction_gap.md) for a selected active slot f with cubic endpoint v and the actual other direction g. Use the direction furnished by that theorem in the exceptional two-direction case. The associated chamber has k0<=3, and the chosen actual f,g exterior I has width W>=5 and c>=0. A genuine consecutive gap of its turn menu has size G>=W+2.

Let n_chain be the order of the actual x-y block chain. Since its path prices lie between one and n_chain-1, G<=n_chain-2, so n_chain>=W+4. The retained block chain has truncated charge <=k0 by the same attachment/leaf accounting as (1); at each retained site whose missing branches create a new unit of deficit, pay one omitted branch per necessary unit, each with a distinct deficient site. Thus its edge count is at least (3n_chain-2-k0)/2. (A chain end with another retained incident block remains subject to the ordinary internal threshold three.) In particular

    n_chain <= 2 R_chain+k0,     R_chain >= ceil((W+4-k0)/2).
                                                               (8)

For every U with k0<=U<=floor(W/2), the R_chain+1 alternative of (6) is consequently larger than floor((U-k0)/2)+1. Therefore (6) forces at least floor((U-k0)/2)+1 dimensions of actual internal or exterior near-witnesses paid by this active slot.

These ranks are also lower bounds on the **physical** near-cycle rank in X at offsets <=2U. For each exterior near-path choose one actually realizing exterior path. Restrict its true cycle edge vector to K, and put the formal marker coordinate equal to the parity of its incidences outside K at x. This linear projection maps that true cycle to the corresponding P+m; internal near-cycles project to themselves. All chosen physical cycles are in X. Thus the recorded rank cannot exceed their real edge-vector rank. This also applies when X is an actual descendant body; all physical edges remain in the top first failure.

One concrete consequence is a conditional width cap with no bound on relative gaps or logical circumference. Suppose the real near-cycle rank in the first failure at offsets 1 through 6+4R is at most R, for some nonnegative integer R. Choose U=3+2R. If an active interval has width >=2U=6+4R, obtain an exterior of at least that width using Mabel's direction theorem. The preceding rank lower bound is >=R+1, impossible. Thus **every qualifying nonbare-slot interval width is at most 5+4R**. Taking the full chosen intervals on the actual children (contributing width at least five each), every slot has at most floor((5+4R)/5) children. At R=0 this recovers the width-five/single-child fallback. No uniform bound on this near-cycle rank has been proved, and this only bounds slot widths and child multiplicity, not arbitrary true prices or logical atom order.

## 5. Near-cycle rank charged down a nested chain

For genuinely nested successive bodies B_i, choose the actual slot f_i containing the next chosen child B_{i+1}. At a cubic endpoint of f_i, the comparison chamber K_i excludes the entire slot f_i, thus excludes B_{i+1} and every lower descendant. For any integer U_i>=max(1,k_i), if the true independent exterior through f_i,g_i has width W_i>=2U_i and excess c_i>=max(0,4U_i-5), Section 3 forces at least

    floor((U_i-k_i)/2)+1

independent actual near-cycle vectors **inside** K_i with offsets <=2U_i. On a single nested chain these chambers have pairwise disjoint physical edge sets; identical anchor vertices at identified contacts cause no shared edge. Their independent rank contributions add. Consequently their sum is bounded above by the physical near-cycle rank in the outer body at offsets <=2 max_i U_i. At a marker-end active slot the U_i=1 case already applies with c_i>=0 and W_i>=5, charging at least one independent cycle to that ancestor even if all later descendants have other witnesses.

For example a selected continuing slot with m>=5 children has actual chosen width at least 5m and excess at least 2m-1 before the neighbor direction is included. Even with a bare opposite edge the combined excess is >=2m-2. Choose U=floor((2m+3)/4)>=3, satisfying the width and inside-only threshold. Since k_i<=3 this one ancestor pays rank at least

    floor((U-3)/2)+1 = floor((2m-1)/8)

inside its chamber, at offsets <=2U. For a common offset cutoff one can instead use smaller U>=3 on all eligible levels, preserving the disjoint rank accounting. This is an actual resource spent outside the continuing subtree, not a near-cycle inside a child reused at each ancestor. More generally incomparable actual bodies have disjoint edge sets, so any near-rank witnesses within them add as well. Do not sum arbitrary chambers across different descendant branches, which may overlap.

This gives a possible new route to bounding the hierarchy: control the rank of these small-offset near-cycle families, or turn their many independent directions into an exact power-of-two cycle. The rank can in principle grow without a known bound; this pass does not assume that it cannot.

## 6. Reproducible controls and scope

The [standalone control](Pass376Control.js) replays 1,524,003 charged-chain arithmetic rows, checking the sharper bound on h-d, 5,686,503 feasible phase rows, 12,190,689 inside-only threshold checks (including repeated c choices), and 286 bridge-only rows. A second independent control constructs 1,000 connected synthetic graphs, enumerates 24,744 terminal paths and 56,185 simple cycles, and verifies that the all-path marked span equals one plus the chain rank (computed from the union of all terminal path edges). Across 12,000 sampled witness subspaces, 10,312 nonfull comparisons choose a protected path, extend it to a spanning tree, show injectivity of chord projection, select 20,604 pivot edges, hit every recorded witness and maintain connectivity. Exact charges are verified and 4,963 of these cases cost less than 2r; 1,052 spare deletions independently verify the one-unit net bound when connected. See [receipt](Pass376Control.json). These synthetic graphs are not asserted dyadic-free, and the witnesses in the rank test are sampled vectors of actual paths/cycles, not claimed near-power cycle families of a counterexample. The rank theorem is a written argument, not a Lean claim.

At the final check Mabel published [abcc646](https://github.com/EvanDashRust/Conjecture-Killers/commit/abcc646c27276119acd5529f99480a375962710e), a substantial separate advance on the ceiling. Her [effective regional search](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/gap_region_search.md) now yields a **terminating finite procedure** at fixed logical maximum degree Delta and relative gap ratio R, without guessing a width cap, detour constant, or omitted-slot volume. Round s uses S=2s, K=2^max(2^100,(1000*S*Delta)^100), graphs of up to K logical sites with prescribed sparse marked loss, and four types: bare, bounded actual slot, truncated escaping menu, and unknown qualifying interval. All unknown widths are solved together by a finite binary carry automaton. In a row having h unknown slots and the other sum b, the interval [b+X,b+2X+h] avoids powers iff X+c is a power for an integer floor((b+h)/2)+1<=c<=b-1. I independently checked this exact row equivalence in 44,408 integer instances, with the control appended here. An empty round would imply logical order cap B=3S^3. Her new marked-loss/weak-region arguments provide the written termination claim, with earlier dependencies; **no empty round has been run**. If one maximum-logical-circumference atom has logical degree <=Delta, B can be fed into her earlier explicit height/physical order calculation. Bounded gaps and the degree condition at maximum scale are still hypotheses; the unrestricted ceiling does not follow. Eastern 55ced8d and Clarence 83e9975 remain unchanged. Our new rank bound is complementary: it gives a width cap from actual near-cycle rank without assuming bounded relative gaps, and charges near-cycle rank independently along nested ancestors. It does not yet supply Mabel's missing degree/gap hypothesis.

The next concrete targets are exploiting the distinct near-cycle ranks (especially within low-offset families), or using the new deletion resilience to force disjoint physical closure at a compatible scale.

**Unrestricted vertex ceiling remains open.**
