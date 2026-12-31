# Pass 662 — From bounded physical leaves to a bounded rigid level, and finite cut-peeling depth

31 December 2026 UTC. **New non-effective bounded-depth transfer; no unrestricted order ceiling.** This combines Mabel's [third margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/8a1ed9461dc05bedafb262b8c94aea8ddd56c927/Research/Erdos64/work/astra63/third_margin.md), [no fixed terminal congruence](https://github.com/EvanDashRust/Conjecture-Killers/blob/8a1ed9461dc05bedafb262b8c94aea8ddd56c927/Research/Erdos64/work/astra63/terminal_comparison.md), [marked slot loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/8a1ed9461dc05bedafb262b8c94aea8ddd56c927/Research/Erdos64/work/astra63/marked_slot_loss.md), and the finite interval argument of Pass 661. Mabel's latest [Restart 65, 8a1ed946](https://github.com/EvanDashRust/Conjecture-Killers/commit/8a1ed9461dc05bedafb262b8c94aea8ddd56c927) records the improved logical diameter, visible-cut linkages and high-payment quotas. Those are separate inputs and not unrestricted ceilings. Clarence and Eastern remain 83e9975 and 55ced8d.

We use N for Mabel's **one-defect minimum** (min degree two, at most one bivalent), which is finite if and only if the original conjecture fails. This is not the order minimum restricted to minimum degree at least three. In particular all marked-slot comparisons below strictly omit physical vertices from a graph of order N. No use of an actual minimum-degree-three minimum as the one-defect order license is made.

## 1. Bounded bodies give good slots even if the number in the chain is unbounded

Fix an integer K>=4. A child body is a finite simple 2-connected dyadic-free graph, with precisely two bivalent ports and all other degrees at least three, of order <=K and strictly below N. If N<=K there is already a finite bound in this comparison. Otherwise Mabel's terminal comparison applies: the difference gcd of its actual terminal path lengths is one. Write X=1+A for its shifted positive integer terminal menu; it lies in [2,K], and has difference gcd one. By the computer-assisted third-margin theorem for order <=N, if a=min X,b=max X then

    b−2a >= 2.

We do not need a uniform interval theorem for a single body. Its interval could have large holes at small orders.

Take a real slot which is a chain of q>=1 such bodies, with joins each a single connector edge or actual identification, including the two outside joins. Let z count identifications (0<=z<=q+1). Mabel's ordinary decomposition has exactly the actual through menu

    A_slot = 1−z + X_1 + ... + X_q.

Every price is a genuine simple passage; the bodies occur in series, private except actual joins, so independent choices lift. Put l=min A_slot, p=max A_slot. Then

    p<=1+Kq,   p>=q,   p−2l>=2q−1+z.

Let C=K^2, T=2^K, Q0=4C+K, and Q*=max(T Q0,3C+1). There are at most T shifted menu types. The primitive interval lemma (Pass 661 §6, residue graph modulo b−a, representatives of at most b−a−1 terms) says q0>=Q0 repeats of any one type fill [q0*a+C,q0*b−C]. Its width is at least K. Adding any other body from [2,K] preserves consecutiveness across the shifted extrema, regardless of its internal gaps. Thus for q>=Q*, some type repeats enough, and the full slot menu contains

    [l+C,p−C].

Moreover the signed excess of this interval is

    (p−C)−2(l+C) >= 2q−1+z−3C >= q >= p/(K+1).

Set fixed constants

    J=1+K Q*,    delta=1/(K+1).

For every slot with p>J the condition q>=Q* is forced, and it has a true ordinary interval with signed excess at least delta*p. Every bare slot has price one. Consequently the **entire chain grammar**, allowing arbitrarily many bounded children per edge, satisfies exactly the fixed-(J,delta) premise of marked slot loss. This is the key transfer; no physical-order restriction is placed on a whole chain until a later cycle test. The use of third margin is material: an endpoint-clipped interval of ratio merely two need not have positive signed excess.

## 2. Bounded order of one rigid level, even with long series chains

Let R be a finite simple 3-connected logical skeleton and X a connected subgraph of R, with at most z0 vertices missing any R incidences. Suppose the graph realized by the actual genuine slots of X is simple, dyadic-free, strictly below N, and retains full stars at unmarked logical anchors and in all open bodies. All slots are bare or real chains from §1. In particular no artificially added edge of R is ever a physical price choice.

The marked-slot-loss theorem now gives

    |V(X)| <= B_K (1+z0),                                        (1)

where B_K=B(J,delta) is finite and depends only on the fixed body bound K. Its connectivity hypothesis follows from full R stars: any set of unmarked sites with at least three complementary sites in X has at least three distinct outside neighbors, since any R incidence out of those sites is retained. Use the marked region itself strictly below N. No uniform bound on B_K as K varies is asserted.

More generally if f exceptional slots contain bodies of order >K (or have otherwise uncontrolled menus), delete all those slots, retaining their two anchors and marking them (at most 2f new marks). In a strictly smaller physical region the same result gives

    |V(X)| <= B_K (1+z0+2f).                                   (2)

The remaining logical graph may disconnect; the marked-loss statement applies as stated, or its count on components with marks. Thus a large atom **requires linearly many exceptional slots** if K,z0 are fixed. A long chain of many bounded children is not an exceptional slot merely because its maximum is large. This is a branching restriction, not a bound on the size or number of all large descendants.

Suppose in addition every edge of X lies on a simple logical circuit, including any ordinary slot whose through maximum is p>J. All slots on that circuit either furnish a full interval of signed excess >=delta times their maxima, or we use one fixed through price at most J. Independence of actual choices yields a real simple physical cycle menu including a full interval [L,U] with

    U−2L >= delta*p − (|V(X)|−1) J.

If the right side were nonnegative, [L,U] would hit a dyadic >=4 (the cycle has at least three logical edges and all prices positive). Consequently p is bounded in terms of |V(X)|,J,delta. A conservative bound is

    P_K(D)=max(J,ceil(D J/delta)+1)   if |V(X)|<=D.

Since q<=p, and each child contributes at most K physical sites before identifications, a simple cyclic X of order <=D has physical expansion of order at most

    D + K D^2 P_K(D).                                            (3)

The same bound covers a two-site dipole opening or whole triple-dipole, directly: each edge occurs in a two-edge logical circuit, giving a true simple cycle (two parallel bare edges would violate physical simplicity), and its low is >=2, for which [L,2L] also hits a dyadic >=4. There are at most three edges. A single logical loop arising from a cyclic chain rooted at one degree-two site is also directly bounded: its closed actual menu is the full chain menu with the two ends identified, and any large slot satisfying the signed interval test would yield a dyadic. The loop case below is used only when it really is precisely one chain closing at the root.

After deleting exceptional slots in (2), the circuit argument applies to every remaining good slot lying on a cycle **of the residual graph**. It does not bound a bridge of that residual graph. This qualification is essential.

## 3. Whole minimum with bounded preexisting damage

Suppose a graph attaining N admits such an actual logical representation X⊂R with at most z0 missing-star anchors, all slots bare or chains of bodies of order <=K, and all internal stars full. The direct application of marked loss at order N would not be licensed. Instead, if there exists a nonbare chain, omit one entire such slot, retaining its anchors and marking them. Its physical interior is nonempty (a two-bivalent, all-other-full child cannot have only its two poles), so the remaining physical region is strictly below N. Apply (1) with z0+2 marks to bound the original logical order, since no anchors were removed.

If all slots are bare, remove a logical vertex of degree at most three. Such a vertex exists in a minimal one-defect graph: if every vertex had degree at least four, deleting a vertex would give a smaller minimum-degree-three graph; a sole defect also supplies a vertex of degree two. Mark its at most three neighbors and retain the old missing-star marks. The result is smaller; hence the original logical order is bounded by B_K(1+z0+3)+1.

In a minimum one-defect graph the entire physical graph is 2-connected by terminal_comparison. Every logical edge of X on at least three logical vertices occurs on a circuit: a logical bridge with private two-ended realization would split the graph into two sides, and at least one side has another logical vertex besides its incident anchor. Removing that anchor disconnects the other side from the remaining vertex, contrary to physical 2-connectivity. In the two-site case use the dipole check above (a single slot with two anchors and no other slots, if both anchors have full required incidences, is itself a chain; a long chain cannot be 2-connected unless it has one single body, already bounded). Thus use (3) on the **original** X after the order bound from deletion, not just on the possibly bridged remainder.

For example define

    D_K(z0)=max(2, B_K(4+z0)+1),
    F_K(z0)=1+D_K(z0)+K D_K(z0)^2 P_K(D_K(z0)).

The exact constant can be enlarged for small graphs. This is a genuine non-effective bound on N in this **single rigid level with bounded children**, even when the individual chain lengths and logical degrees are unrestricted. The original graph must be an order-N one-defect minimum here, not a minimum taken only among actual min3 graphs, which could have order larger than N.

## 4. Cubic small-cut peeling: a finite-depth order bound

This consequence concerns the minimum one-defect graph H of order N when its degrees are three except possibly the single degree-two defect. H is 2-connected. We keep a root vertex r, choosing the defect if present. If there is no defect choose any vertex. The process below precisely defines cut-peeling rounds.

Initially the logical quotient Q is H with bare slots. At a later round Q is a loopless connected bridgeless multigraph, all vertices cubic except possibly root r of degree two, with slots that are actual chains of bounded two-port bodies. In the cubic case the joins are ordinary single edges; identifications of bivalent ports would produce degree four and do not occur. The root is never suppressed. The entire expansion remains the original H.

If Q has a 2-edge cut, orient its shores to avoid r. Among the nonempty connected shores S not containing r with exactly two outside edges, take all inclusion-minimal ones. They are disjoint: if two distinct minimal shores overlap, their union is proper (misses r), cut submodularity plus bridgelessness gives cut size two for the intersection and union. A nonempty proper set with cut size two is connected here, since otherwise each connected component has cut size at least two. Thus the intersection is a smaller shore unless the original shores coincide.

The two cut incidences at the S side have distinct endpoints. A repeated endpoint u in a cubic logical graph would attach the entire open S−u to the rest through u (unless S is singleton, which cannot have cut size two since all its vertices are cubic without loops). The logical graph of maximum degree three is bridgeless and hence has no cut vertex: any component off a cut vertex must use at least two incidences there to avoid a bridge; two components require at least four. So shared ports are impossible.

Close Q[S] by a virtual cap joining its two degree-two endpoints, getting a cubic multigraph R_S. It is 3-edge-connected. For a cut of size at most two in R_S, if the cap ends are on the same side, choose the other shore; its original Q cut is no larger. If cap ends are split, either side has exactly one of the original two outside edges, replacing the cap in its boundary, so its cut in Q has the same size. Every resulting shore is a nonempty proper subset of S missing r. A cut of size zero or one contradicts connectedness/bridgelessness; a cut of size two contradicts minimality of S. Thus R_S is 3-edge-connected. A cubic loopless 3-edge-connected multigraph with at least four vertices is simple (parallel pair would yield <=2 boundary edges on its two endpoints) and 3-vertex-connected: a cut vertex is impossible as above; for a two-vertex separator u,v, each component off them needs >=3 boundary edges, so there are exactly two components, six incidences in total, u,v nonadjacent, each component has three contacts counted with multiplicity. One of u,v has at least two neighbors in a chosen component, and including that separator vertex on that component's side lowers the boundary to at most two, contradiction. The remaining cubic 3-edge-connected multigraph case is the two-vertex triple dipole.

Thus the actual expanded shore S is a genuine rigid opening (or dipole opening), with missing stars just its two ports; the virtual cap is never a physical price. All its slot chains use the current bounded bodies. It is strictly smaller than N because r is outside. Apply §§1–2 with z0=2 to bound logical order and all slot maxima. Every edge of R_S minus cap lies on a circuit, since one edge was deleted from a 3-edge-connected graph. Its expanded shore has exactly two bivalents (each port loses one ordinary crossing incidence, all others full), is 2-connected (substituting a real chain of two-connected children on edges of a 2-connected opening preserves 2-connectivity because the rest of the opening connects both ends after any internal single-site deletion), and is dyadic-free as an original subgraph. In the dipole opening there are two parallel real slots; they form a physical simple cycle through both passages and the same deletion/alternate route argument gives 2-connectivity. Hence the whole expanded shore is a new two-port body of order at most F_K(2).

Contract these pairwise disjoint shores, including their internal slots, to degree-two nodes with their genuine port bodies recorded. Suppress these new degree-two nodes into series chains, not into unit-price edges. All other cubic vertices remain and r survives. Contraction of connected shores cannot turn a nonbridge edge into a bridge (its alternative route maps to a walk and then a path), and suppression preserves bridgelessness. A loop at a cubic site would consume two incidences and make the remaining edge a bridge, impossible. The only possible terminal loop is the defect root alone; the chain closing around that root is physically real. The new quotient again has actual slot chains, now of bodies of order at most

    K_new = max(K, F_K(2)).

This counts complete child bodies, not just through prices or logical vertices. The operations can thus be iterated. At each nonterminal round at least one cubic vertex is removed (indeed a shore has at least two); the original graph is unchanged by the bookkeeping.

If the original minimum was cubic, the final quotient with no 2-edge cuts is cubic 3-edge-connected, simple rigid or triple dipole, and §3 bounds the entire original graph in terms of the last body bound. If r was the sole defect, as long as other sites remain the cut separating r (two edges) supplies a shore avoiding r, so peeling can continue. The terminal root loop is one genuine closing chain; large p would force a dyadic by §1, hence the remaining physical order is bounded by 1+KJ (enlarge by a fixed constant for small loops).

**Therefore, for every fixed peeling depth h, a minimum one-defect graph of maximum degree three with at most h such rounds has finite order bounded by a function of h.** Start K_0=4 (all initial slots bare) and recursively K_(i+1)=max(K_i,F_(K_i)(2)); use §3 at the cubic terminal skeleton, or the loop bound for a retained defect root. This is non-effective because marked-slot constants are non-effective, but eliminates a fixed-depth hierarchy even when the number of pieces per level and the number of logical sites in the intermediate atoms are unrestricted. It is stronger than just a ring of bounded bodies, and does not require a maximum degree bound in the one-rigid-level theorem.

It is NOT an absolute ceiling for cubic counterexamples, since peeling depth can grow and nothing here bounds it uniformly. Nor is it licensed for arbitrary-degree vertices merely by peeling 2-edge cuts: ports, quotient degrees and the closure-to-rigid proof above rely on the cubic-or-one-defect hypothesis. In arbitrary degree, the one-level estimate (2) still applies whenever the actual ordinary rigid decomposition and full-star conditions hold.

## 5. Relation to the current compactness and metric advances

The new high-payment quota at fixed L gives bounded physical regions where excess above two bivalents is paid only at high ambient or high internal degree, with cutoff depending on L. It is not valid to send L to infinity while keeping cutoff fixed. The ordinary bounded-core theorem gives a second independent leaf bound in the present cubic setting: in a minimal proper 2-cut shore avoiding the defect, if its order exceeds both K_quota and 2 C_quota, (1) of rounded_quota forces a bounded rounded core in it. Since all original sites of the shore are cubic, such a core has at most two bivalents and is itself a smaller connected shore (its actual original cut has size <=2, nonempty and bridgeless). This contradicts inclusion-minimality. The present iteration derives its bounds instead from marked-slot loss and the true chain margin.

Mabel's latest visible-cut theorem gives diameter O_eta(D+z) for components behind a connected exterior reaching a marker end and additive visible contact/height linkage bounds; the general logical diameter remains O_eta(M^(1/2+eta)+w log^3 M). This is helpful for controlling the next large rigid occurrence; it does not bound the cut-peeling depth by itself. The remaining problem is to bound this depth uniformly, or find a scale-independent version of (2) that forces a contradiction on nested large children. In arbitrary-degree actual minima the separate high-payment core-to-two-defect transfer still needs proof.

## Verification scope

The independently authored finite arithmetic control checks 80 long mixed bounded primitive-menu chains, exact middle interval bits, the signed-margin formula under 240 ordinary/identified join counts, and actual interval addition in 240 cycle tests. These validate 376,102 attained middle-interval integers, not the upstream third-margin, marked-slot loss or compactness proofs. No repository code executed; no formal Lean or unrestricted ceiling claim.
