# Pass 347 — Exact gap inheritance into a bounded-depth physical descendant

28 December 2026 UTC. **Written finite reduction with independent controls.** Pass 346's hidden missing interval cannot be manufactured by arbitrarily many small changes in nested slots. The whole gap survives, unshrunk, down one actual child until a single minimum-price cycle switch is large enough to cross it. The number of body levels traversed is at most the low endpoint of the gap, regardless of physical order, nesting depth or maximum prices. At the terminal atom this forces a large logical cycle, a genuinely large minimum-price slot, or failure of the assumed proportional interval margin. This is not an unrestricted vertex ceiling.

## 1. Exact gap transfer through independent series and routes

A gap certificate in a nonempty set A of actual positive integral passage lengths means two integers L,H with H>L+1, some feasible t<=L, some feasible t'>=H, and no feasible length in (L,H). Write G=H-L. The values L,H need not be attained. This formulation matters on subsequent descents.

If A is the sum of independent real component menus plus a fixed nonnegative ordinary join length, choose a low tuple and a high tuple. Change coordinates one by one from the former to the latter. The first crossing from <=L to >=H changes just one component. Freeze every other term, including the actual join length, at its value at that crossing. With their combined price c we obtain in that component a gap certificate

    L'=L-c, H'=H-c, H'-L'=G, L'>=1.                        (1)

Indeed all component options plus c occur in the original menu. In particular no gap length is lost. This handles a flattened block chain with identifications: using **physical edge lengths**, an identification contributes zero, never minus one; each ordinary join contributes one. No charged-price normalization is necessary.

The same transfer holds for a logical graph with each edge carrying an independent finite positive integer menu: on a fixed simple terminal route, if two option sums are on opposite sides of the parent gap, freezing all other slots at a coordinate crossing gives (1). We only use routes with private interiors and distinct real sites. Different routes need not coexist.

## 2. The other possible crossing uses a minimum-price induced cycle

Take a real opened rigid atom R-st or parallel dipole in the [physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/general_pole_geometry.md). Consider its true terminal menu and a gap certificate (L,H). Let d_e be the true minimum through price of slot e (one for a bare edge).

Choose one low and one high feasible terminal passage, projecting each to a simple logical route. Lower the slot choices in both routes to their respective d_e, one at a time. The low route remains low. If the high route becomes low during this process, the crossing gives (1) in a nonbare slot, with all other prices frozen. If not, we now have two simple logical terminal paths with their **actual minimum slot prices**, one of cost <=L and the other >=H.

On a simple graph the space of simple terminal paths is connected under induced-cycle arc flips. For completeness, follow the desired path after its maximal common initial segment until its first hit on the rest of the old path. Replace the corresponding old subpath by this new arc; it is internally disjoint from the old path and advances the common prefix. If the cycle of the two arcs has a chord on one arc, shortcut that arc, giving two strictly shorter flips. A chord between their open interiors permits the intermediate path following the first arc to the chord, then the chord and the second arc to the exit. Both new cycles are shorter. Induction proves the induced-cycle assertion, also when the other path portions have extra incidences to the cycle. They remain untouched during the flips. This is the weighted application of [Mabel's unweighted flip lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/connected_exterior.md#an-induced-cycle-or-a-large-distance). In the parallel dipole the direct switch between its two distinct actual branches is represented by a two-edge cycle instead.

Every intermediate logical terminal path at minimum prices is a real feasible passage. Therefore some consecutive minimum-price flip crosses directly from low to high. Call C its logical cycle, k=|E(C)|, A its old arc, B its new arc, and h the price of their common remaining flanks. Since the arcs are nonempty,

    d(A)+h <= L, d(B)+h >= H,
    d(B)-d(A) >= G, d(B) >= G+1, d(C) >= G+2.              (2)

Here d denotes a sum of the true minimum slot prices. In particular one slot g on B has

    d_g >= ceil((G+1)/(k-1)).                              (3)

The old arc lies on a true terminal passage of length <=L. If all d_e<=J, then k>=ceil((G+2)/J). If k<=B_0 and G+1>B_0-1, g is nonbare. Neither the dummy opening edge st nor an artificial closure through a defect is used in C. The two actual alternative arcs form a physical simple cycle by the private-slot model, including the parallel case.

## 3. A bounded-depth descent, even with unbounded physical order

In the coordinate-crossing case of Section 2, apply Section 1 to the exact flattened real series of the chosen slot. This reaches one real smaller two-port child body. The combined translation from parent to child is the exact sum of prices of all other terms in the chosen physical path. In a rigid atom every s-to-t route has at least two slots (the marker st is missing), so a chosen child has at least one other positive slot price on that route. At a parallel atom a nonunit alternative has its two ordinary outer leads. Hence for actual body-to-body descents the combined c in (1) is at least one; a possible zero join in the series does not change that conclusion.

Starting from a nonbare slot with a gap (L,H), first use Section 1 to select a body child, possibly paying zero at this initial slot-to-body move. In each subsequent body, either stop at the cycle of Section 2, or move to a strictly smaller child while preserving G and reducing the integer low endpoint by at least one. There cannot be more than L-1 such body-to-body moves, because the final low endpoint must remain positive. Thus:

**Finite localization theorem.** At one of the first L body levels below the original full slot there is an actual atom with an induced logical cycle (or actual parallel pair) obeying (2)-(3). It is reached with a total nonnegative physical context cost at most L-1, and the entire forbidden gap is translated without erosion until that point. The result needs neither a global bound on atom order nor any interval hypothesis. It is a direct statement about the true menu, not an interval chosen from it.

The shallow depth is important: an adversarial choice of enormous nested sizes does not delay the required minimum-price switch beyond a fixed low cutoff. We do not claim that the giant-minimum slot on the final cycle itself inherits the gap; the cycle is precisely the alternative to coordinate inheritance.

## 4. What weak intervals and a positive margin imply on the witness cycle

Suppose every nonbare slot of this **final** atom has an available weak interval [l_e,u_e] with a_e=u_e-2l_e>=1, and all independent cycle sums avoid dyadics. Since l_e>=d_e, (3) forces its nonbare giant-minimum slot to have a chosen width w_e>=d_e+1. In particular at bounded logical cycle size it is not just a huge maximum hiding behind a small interval: a genuinely wide available interval occurs within the depth bound on a branch inside the original slot.

Write b for the number of bare edges on C and m=k-b for its nonbare count. The independent cycle interval and avoidance give

    b - sum_(e nonbare on C) a_e >= 3.                     (4)

Indeed for a realized simple cycle the positive lower length is at least three. An interval avoiding powers must lie between consecutive dyadics (including the lower band cut at 2); its upper endpoint is at most twice its lower endpoint minus three. In particular if m>=1 then b>=4 and k>=5; the two-link parallel switch is impossible under these weak intervals on all its slots.

For the g in (3) when nonbare, a_g<=b-3<=k-4, hence

    a_g/l_g <= (k-4)(k-1)/(G+1).                           (5)

So a bounded-order atom that absorbs a very large gap must contain a slot with arbitrarily weak relative excess, if all its slots offer weak intervals at all.

More strongly, assume a fixed delta>0 with a_e>=delta*l_e on all nonbare slots on C. Combining (2) and (4),

    G+2 <= d(C) <= b + (b-3)/delta              (m>=1),
    k >= 1 + ceil((delta*(G+2)+3)/(1+delta)).                (6)

For m=0 simply k>=G+2. This lower bound on the actual logical cycle order, linear in G at fixed delta, is stronger than merely detecting a giant true maximum. The slope assumption is explicit and only needed on the ultimate witness cycle. If a qualifying interval fails to exist there, (4)-(6) have no license, whereas Sections 1-3 still hold.

## 5. Apply to the last true-top outlier

Use the notation of [Pass 346](Pass-346.md), with W>=K=(n-1)J, common power P, r=P-l, a=u-2l, and c_f the fixed cost of the other slots on a simple return through f. If a second physical slot f supplies a high price beyond the forbidden middle, set

    L_f=2r-a-1-c_f, H_f=P+r+1-c_f,
    G=H_f-L_f=W+2.

Here 1<=L_f<=2K-4 (because r<=d-1<=K-1 and a>=1). The low side is realized by a chosen option of f; the high side by the hidden true maximum. Section 3 gives a witness cycle within the first 2K-4 body levels of f, with true minimum-price sum at least W+4. This is **inside a different physical branch from the original singleton e**. In that witness, if k<=B_0, a true minimum slot is at least ceil((W+3)/(B_0-1)); with the weak choices its width is at least one larger. If all such reachable atoms have order <=B_0 and all their slots offer the fixed slope margin, Section 4 gives a finite bound on W through (6), or W<=B_0-4 for an all-bare witness. Together with W<K as the complementary case, this closes the singleton escape conditional on this shallow local data. No numerical value of B_0 or uniform delta is asserted for actual unrestricted minima. The next issue is whether the genuine minimum forces large-order atoms or a margin failure on the shallow witness, rather than transferring high prices indefinitely.

## 6. Independent controls and other front

[Control](Pass347Control.js) and [receipt](Pass347Control.json) use self-authored deterministic arithmetic and simple path enumeration. All connected-terminal labelled graphs through five sites (927 inputs) were tested for connectivity of the induced-cycle flip graph (2,064 flip pairs). Across five synthetic sparse menus per graph, 62,411 gaps were checked: 62,322 had a coordinate inheritance witness and 89 required a minimum-price flip. 7,934 independent serial-menu gaps were checked with real nonnegative join costs. Every tested translation and cycle price inequality passed. Synthetic menus need not be dyadic-free; the controls check the transfer itself, not existence of a counterexample or a Lean proof.

Mabel's new [c488729](https://github.com/EvanDashRust/Conjecture-Killers/commit/c488729e14e5ebc3e5144483946b4e514b298878) removes all price cutoffs from the weak-slot polynomial expansion and local packing inputs, and proves finite prices in the conditional single stationary-line event with a compensated upper rate even without a first moment. This is a substantial strengthening of the abstract logical packing approach, but multiple visible lines, infinite-mean or long exterior issues, and true unchosen return transfers remain. I checked the written scope, not the supplied executable scripts or a new Lean certificate. The present exact finite transfer does not use the stationary law; it attacks one of the stated physical-price gaps. Eastern Front and Clarence remain at [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

**Unrestricted ceiling open.**
