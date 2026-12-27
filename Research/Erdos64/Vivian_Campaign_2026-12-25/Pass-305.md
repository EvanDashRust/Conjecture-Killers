# Pass 305 — Bounded multipole fragmentation cannot sustain the nonlocalized return core

27 December 2026 UTC. **Written conditional structural exclusion, with finite recut bounds and independent combinatorial controls.** This extends the new principal branch's linear-vertex-cover exclusion to a larger bounded-component class. It does not claim an upper ceiling at one finite least counterexample. The decisive comparison still uses the growing fixed-slot regime.

## 1. Scope and data

Use the fixed true-slot setup in [Mabel 53d4e16, true nonlocalization](https://github.com/EvanDashRust/Conjecture-Killers/blob/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63/true_nonlocalization.md) and [unconditional rank cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63/unconditional_rank_cut.md). The opened logical skeleton X has actual private physical slots; C is a sparse logical cut containing the omission ends, T=A-C is the set of surviving longest-path anchors, and D is the induced return core on T in X-C. Every vertex of D outside T lies on a simple T-T path. Different logical slots are physically private apart from their actual anchors. Nonbare slots supply a unit change, as in [true slot gate](https://github.com/EvanDashRust/Conjecture-Killers/blob/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63/true_slot_gate.md). The maximum physical price of a logical circuit is at most L0 times its logical edge count, with L0 fixed. All actual comparisons and fixed-power projections are made below N under the growing convention.

Let H be a vertex set in D containing T with |H|=O(m), m being the original physical path order. Fix positive constants B and q, q>=2. Consider components W of D-H, each of logical order at most B and with actual neighbor set S(W) in H of size from 2 to q. A passage between two distinct poles in S(W) always means a simple logical path internally in W, with whole slot choices. The following are two permitted types.

* Power type: for at least one pair of poles a genuine physical passage through W has a power-of-two length.
* Fully adjustable type: for **every** unordered pair of poles one can choose an actual through path containing a nonbare slot. The specified nonbare edge may depend on the pair. There is no requirement of mutually simultaneous choices inside W.

Neither type requires bounded physical slot order. For q=2 the second condition is equivalent to existence of any nonbare slot in the closure of W, including its contacts to H. To justify this, every edge of the induced D is on a simple T-T path: if its ends are u,v, each is either a terminal or has two internally disjoint paths to distinct T sites, from a witnessing return. No single vertex separates the two-element set {u,v} from T (allowing ends in a cut). By the two-link form of Menger, obtain disjoint u-T and v-T links to distinct T sites, which cannot use uv. Joining with uv proves the assertion. Trim the part of this path traversing an edge in W until its nearest H hits; its two ends are distinct and all other sites belong to W. This proves the claimed equivalence, not a claim that any two chosen nonbare edges can occur on the same path.

**Theorem (conditional on the cited growing inputs).** There cannot be such a sequence of H in which all but O(m) vertices of D-H belong to components of these two permitted types with the stated fixed B,q. In particular the linear vertex cover result is the B=1, two-pole case after excluding components having more than two neighbors by logical sparsity, just as in the principal argument. This theorem covers larger private bodies and complete multipole adjustment; it does not assert that arbitrary multiple-contact bodies satisfy that adjustment.

## 2. Projection bills and distinct groups

First discard the power type from the grouping, retaining their total order as a linear-sized exception. Indeed choose one power-price passage per such component, on a logical path of at most B+1 edges. These paths have disjoint interiors off H. Those with price greater than L0 times their logical length project to a forest on H: any multigraph cycle, including two parallel edges, would lift with too great a physical price on one logical circuit. For the remaining ones, there are only floor(log2(max(2,L0(B+1)))) possible powers, since the prices start at two. At each power the projection is simple (two equal-price edges would lift a doubled power) and dyadic-free (lift an actual simple projected dyadic with that common multiplier). It is 2-degenerate by the small-graph comparison. Thus the number and hence the logical order of all power components are O_B,L0(|H|).

For the fully adjustable components, make a simple pair graph K on H, joining two poles if both belong to some S(W). For every edge of K choose one witnessing W and its actual through route containing a nonbare slot. In any induced subgraph K[J], J a subset of H, a single chosen W can be reused on at most binom(q,2) different pairs. Keep one pair per used W; this loses at most that factor and the surviving supports are private off J. Once again their over-mean maximum-price paths project to a forest. Every remaining route has maximum at most L0(B+1) and offers a unit change on its nonbare slot. The [point projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63/ui_scales.md#point-projection) bounds the average degree of this simple graph by a constant depending only on the price cap. We satisfy its private-interior and actual-price hypotheses: all routes use only their own W, with endpoints in J and no other H sites.

Consequently |E(K[J])|<=c(B,q,L0)|J| for every J. A degeneracy ordering with bounded forward degree d follows by repeatedly deleting a vertex of degree at most floor(2c). Each S(W) is a clique of K of size 2..q. A clique is counted once at its first vertex in that ordering, with all other members forward neighbors. Therefore the number of distinct pole sets satisfies
\[
       g\ \le\ |H|\sum_{j=1}^{q-1}\binom{d}{j}=O_{B,q,L0}(|H|).
\]
Group the remaining components by their **entire unordered actual pole set**, not just a designated pair. This distinction is needed in the recut, because removal of a single pole of a multipole body need not take it out of the return core.

## 3. Small-hanging exception at bounded logical bodies

For fixed b call a component W bad if no joint in W has a hanging component of (X-C)-D containing a simple logical path of length greater than b. Every such hanging component attaches to D only at its one joint. Keep W, all these attached hanging components, and all their actual contact slots to H and C; keep the actual H contacts from W as well. Let S=H union C. No other logical incidence is omitted at an interior site: omission ends belong to C. All physical slots retained are complete.

Identifying the actual contacts in S into a fresh single site gives a duplicate or a dyadic by the one-defect comparison. In a simple fold all interior stars are full and the fresh site has at least two distinct physical incidences unless a duplicate already occurs; at worst that site is bivalent. The fold uses fewer vertices than the comparison minimum, since the original physical expansion is below N. Opening a new dyadic or duplicate gives a genuine power-price path, including price two for a duplicate, between **different actual labels** in S. If the labels agreed, the original physical graph would already have the forbidden cycle or duplicate. This is the same folded-label license used at a singleton site in true_nonlocalization.md, now keeping its entire bounded body.

The logical length of the opening is at most B+2b+3. A simple opening can use at most two hanging portions, at its ends, because a component off D has just one joint. A path wholly in one hanging component also obeys the cap. A path through W uses at most B-1 internal edges and at most b+2 edges at either end. The chosen opening interiors for different W are disjoint off S.

Applying the expensive-path forest bill and the simple 2-degenerate fixed-power projections again gives a finite bound
\[
       b_{\rm bad}(b)\ \le\
       (|S|-1)+2|S|\left\lfloor\log_2\max(2,L_0(B+2b+3))\right\rfloor .
\]
In particular this grows at most logarithmically in b at fixed B,L0 and |S|=O(m). This argument depends on a bound on **logical paths**, not on the number of vertices in a hanging component or on the magnitudes of its last slots.

## 4. Nonbare access from all but one pole

For each non-bad W choose one actual joint x in W with a hanging side of logical path length greater than b. Fix x for the following tests. Call a pole v available if a simple v-x path internally in W contains a nonbare slot. The path must not visit any other H site.

At most one pole is unavailable. For distinct poles u,v choose their specified nonbare through path in W. Connect x inside the connected W to the first hit of an interior site of that path, possibly x itself. The portion from this hit toward one of the two poles contains the designated nonbare logical edge. This yields an actual access from that pole to x, meeting the through path only along the chosen portion. Thus two unavailable poles would contradict the hypothesis for that pair. This argument uses the full pairwise condition, not an arbitrary assertion that every pole can reach x via the same nonbare slot.

## 5. Finite recut procedure and estimates

Choose integers k>=8q and 1<=r<=k. Call a pole-set group large if it has more than k components. A large group is exceptional if fewer than half of its components are non-bad. There are at most \(2b_{\rm bad}(b)/(k+1)\) exceptional groups; put **all** their poles into a new cut. This costs at most \(2q b_{\rm bad}(b)/(k+1)\) sites.

For any remaining large group let h_g be its non-bad component count. Mark as active every pole that is available in at least h_g/2 of these components. At most one pole is not active: two inactive poles would have more than h_g unavailable incidences together, whereas each component has at most one. Moreover every active pole has at least h_g/2 >= (k+1)/4 > 2q eligible components (using integer rounding where needed).

Let V be the union of active poles at all nonexceptional large groups. For each v in V associate one of its qualifying groups. Consider any vertex-disjoint T-to-V linkage in D, allowing trivial links and trimmed at the last T hit. Every link begins and ends in H. A visited component off H is traversed in a segment between consecutive distinct H sites. The visits to members of one group with pole set S(W) account for edges of disjoint simple paths on the H subsequences of the linkage, with both ends in S(W). Hence at most |S(W)|-1<=q-1 different components of that group can have been visited. This counting works even if a link traverses several members and even if several endpoints choose the same group.

Extend each linkage endpoint v through one of its eligible components unvisited by the linkage and not yet assigned to another endpoint. There are at most q endpoints assigned to that group. With more than 2q choices, at most q-1 visited and at most q-1 already assigned, an unused choice always remains. The appended access passes through its actual nonbare slot, stops at x in the chosen component, misses other H sites, and remains private from the other links and extensions. Its hanging side is disjoint from all other such sides. The extended linkage has precisely the hypotheses of the arbitrary-length nonbare-access theorem; only the terminal hanging logical length bound b is imposed, not bounded access length.

Write \(\nu_b\) for the maximum number of disjoint approaches of this kind (nonbare and terminating in a hanging component with a path longer than b) in the original D. The maximum T-V linkage is at most \(\nu_b\). Menger gives a separator Q of at most that size (endpoints may be removed). Add Q and the exceptional-group poles to C and recompute the return core D' on T' after the actual cut. In particular **every surviving active pole is absent from D'**. The recomputed core is a subgraph of D with deleted sites omitted; any site on a new T'-return was on a prior T-return, and any D' occurrence of an active pole would contradict the separator. A nonexceptional large group therefore has at most one old H neighbor in D'. None of its old W sites can lie on a T'-return, which must enter and leave the component through distinct H sites. Exceptional large groups have no remaining poles. Thus every large group's interiors are absent from D'.

This yields a finite localization bill after a single recut. Let g_mid be the number of groups with sizes strictly greater than r and at most k, and let R count the O(m) exceptional vertices outside H (including the removed power types). In D' remove from a proposed region U all sites of these middle-sized groups and all their original poles, ignoring sites already absent. Keep the remaining D' sites. The only possible outside neighbors of U in D' are removed poles of these middle groups, since their omitted interiors had no other H neighbors and no adjacency to other components of D-H. T' is contained in H. Thus
\[
\begin{aligned}
|C'-C| &\le \nu_b+2q b_{\rm bad}(b)/(k+1),\\
|U| &\le |H|+R+B r g,\\
|T'-U|+|\partial_{D'} U| &\le 2q g_{\rm mid}.
\end{aligned}
\]
These are conditional finite bounds on the stated decomposition. They do not rely on bounded order of a hanging side, or on placing the components in one physical line. The cut's separator and all physical-access licenses have been kept distinct from the subsequent region's deleted vertices.

## 6. Contradiction to nonlocalization

Use the grouped counts g_j/m (number of groups of size j divided by m) along a subsequence on which each has a limit gamma_j. Their sum is bounded by the fixed linear group estimate. Choose k_i growing slowly enough that
\[
          \sum_{j\le k_i}|g_{i,j}/m_i-\gamma_j|\longrightarrow0 ,
\]
and k_i>=8q eventually. Set b_i=k_i. The explicit bad-component bound gives b_bad(b_i)=O(m_i log(2k_i))=o(k_i m_i). The nonbare-access theorem gives \(\nu_{b_i}=o(m_i)\), since the selected hanging lengths diverge. Hence the finite recut above is sparse, independent of a subsequent tolerance choice.

Given any fixed eta>0, choose r so that the summed limiting tail beyond r is below eta. The middle-sized groups then have g_mid <=eta m+o(m). At this one recomputed core the displayed region bounds give order O_eta(m) and missed-terminal plus distinct outside boundary at most 2q eta m+o(m). Let eta decrease. This is exactly the localization forbidden by [true_nonlocalization.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63/true_nonlocalization.md), proving the theorem.

**What remains:** a linear pole set cannot leave only bounded two-pole bodies with nonbare slots or power passages, nor bounded multipole bodies with complete pairwise nonbare traversability, apart from linear exceptions. Thus a surviving bounded-component decomposition must have a superlinear supply outside that class (or fail to exist). It may have bare power-free bodies, incompletely adjustable multipole bodies, unbounded body orders or unbounded numbers of poles. No bound on the unrestricted order follows unless one forces a fragmentation of the actual return core falling under the proved exclusions.

## 7. Sharp scope control and independent checks

The bare power-free exception is essential to this reasoning. A degree-relaxed control is a chain of g theta blocks, each with a designated length-three path on P between distinct poles and r extra private length-three paths between the same poles. Join successive blocks by single bridges between distinct poles. The physical path P of 4g vertices is fixed-end longest, since a simple traversal through a block uses just one of its equal length-three alternatives. All simple cycles lie in a block and have length six, so there is no dyadic. The extra components have order two, are entirely bare, have no power through price, and give a matching of size rg off P. For r tending to infinity the logical return core is superlinear relative to m=4g. It also resists localization after any sparse recut: all but o(g) blocks are intact; a region missing at most alpha m terminals with boundary at most alpha m contains the first off-path site on all but alpha m extra arms incident at its retained first poles. For alpha<1/4, this already forces order Omega(rm). The many bivalents and the low connectivity are essential: this is not a full logical-star host or a counterexample to the graph conjecture. It only shows that the matching, unweighted price bound and nonlocalization properties cannot themselves exclude the bare exception.

[Independent controls](Pass305Control.js), [receipt](Pass305Control.json):
* 8,756 labeled connected two-pole supports and 265,900 actual nonbare-edge access tests (all through edges enumerated in supports up through total order six).
* 2,400 seeded two-pole recut controls, 11,859 large groups, 2,452 exceptions, 5,950 exact linkage arms extended privately. The small H-shadow linkages and separators are enumerated independently; each recomputed return core and boundary bill is checked. These are chain-body supports, using a sharper two-pole exception rule.
* 1,000 additional multipole controls with 18,061 groups, 5,186 disjoint linkage arms privately extended, checking active-pole count and at most q-1 visited members per group. These are abstract adjustable star supports to test the extension bookkeeping, not dyadic-free hosts.
* Nine parameter checks of the bare theta volume control.

No repository code was executed in these independent controls; the graph-level imported Mabel estimates remain written hypotheses here.

## 8. Collaborator checkpoint and frontier

[Mabel 53d4e16](https://github.com/EvanDashRust/Conjecture-Killers/tree/53d4e16660584a898ae3675252da005c743c7eea/Research/Erdos64/work/astra63) now gives the full failed-block gate, reduces surviving nonbridges in the growing bounded-access regime to bounded exact parallel transitions, and excludes all localized return cores, even those with a linear vertex cover. The new superlinear matching condition is used as context, not as an assumption at a single finite minimum. Pass 305 is a further fragmentation restriction in the same growing regime.

[Eastern Front a919add](https://github.com/EvanDashRust/Conjecture-Killers/tree/a919add92ad61188c5ab878b3c0fc8854da5b496/Research/Erdos64/work/eastern_front) reports the written bound 61e+14<=114n, improving 157/84 to 114/61 by 1/5124, as well as a fresh Lean kernel replay of 16,668 constants and 74 roots, with the complete stronger finite saving 9e+23<=17n and the high-site edge band. The sharper 114/61 graph estimate is written with narrower Lean certificate scope, not a complete formal graph theorem. [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) unchanged. Unrestricted n_min remains at least 40 from prior circumference search; n_max open. The restricted 5,621 alternative is not a universal ceiling.

## Late same-run collaborator check

[Mabel 80bf6c0](https://github.com/EvanDashRust/Conjecture-Killers/tree/80bf6c07b977fa7923f0cd2ef7284454fd1dd063/Research/Erdos64/work/astra63) adds a relative failure gate for growing families. In its specified notation exceptional failed groups with w=max(log2 Q0,Phi(q)) uniformly diverging and bare logical access s<=w^3 cost o(m), where Phi is a slowly diverging function established by the cited estimates, not a numerical cutoff. It also bounds direct and individually successful decorations at linked failed sites under the stated growing comparisons. The true-tier capture handles successful sides of diverging logical center size via arbitrarily long accesses, and the short-completion formula gives a separate finite parity restriction in cubic graphs. These do not yet handle all slow approaches or arbitrary minimum order. Our multipole recut uses the older arbitrary-length nonbare approach result, independently of the new relative failed-gate thresholds.

[Eastern Front 9bda541](https://github.com/EvanDashRust/Conjecture-Killers/tree/9bda541e1b31726c7ee7cc3f1944d9b19b0d6c78/Research/Erdos64/work/eastern_front) first obtains 299/160 via SevenGamma, then [ProtectedSupply](https://github.com/EvanDashRust/Conjecture-Killers/blob/9bda541e1b31726c7ee7cc3f1944d9b19b0d6c78/Research/Erdos64/work/eastern_front/parity/ProtectedSupply.md) reaches the stronger written bound 175e+35<=327n (327/175=1.8685714...), improving 114/61 by 3/10675. The full Lean graph theorem remains 9e+23<=17n; no new order ceiling. Clarence unchanged.
