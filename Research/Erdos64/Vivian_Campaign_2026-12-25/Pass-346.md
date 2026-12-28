# Pass 346 — The single wide outlier forces a second, hidden metric outlier

28 December 2026 UTC. **Written singleton reduction with an exact abstract characterization, actual spectral gap and metric-radius transfer.** Pass 345 bounds every chosen width except one at fixed true-top logical order. We now identify precisely what that last escape would require. In a real genuine-defect top rigid body it forces an enormous missing interval in its physical exterior, a long induced cycle, and a DIFFERENT slot whose ordinary internal radius is comparable to the outlier width despite its bounded chosen interval. This is a nontrivial physical transfer of the remaining obstruction. No uniform order ceiling or solution is claimed.

## 1. Singleton band law, including the exact abstract converse

Use the true top setting of [Pass 345](Pass-345.md): a simple 3-connected R with marker st subdivided by the actual defect q, each other logical edge realized by its private slot, all circuit choices avoiding dyadics. The original unit edges sq,qt are retained. Let e be one nonbare edge with chosen interval [l,u], excess a=u−2l≥1 and width W=u−l. Use just the single selected link e. Its exterior logical graph is the opened G−e, with all other slots present. Put finite chosen price menus on all those slots; bare and small interval menus are examples. Their chosen return set S consists of all real e-endpoint path prices obtained by independent choices on simple logical returns in G−e. Write d_c=min S, b_c=max S. The following abstract calculation needs no degree or one-defect comparison; it applies whenever all the returns with the selected link make true simple circuits.

Suppose W≥b_c. For every y∈S the independent full circuit interval is [l+y,u+y], with the power D_y strictly below it. Its lower gap gives

    0 < D_y−l < y <= b_c,

and D_y≥W+2 from the length of its width. All such powers are multiples of P_0, the least power at least W+2. There is at most one multiple in (l,l+b_c); therefore D_y is a common power P. Write r=P−l. The two strict endpoint tests are then exactly

    r+1 <= y <= 2r−a−1.                                      (1)

In particular 1≤r≤d_c−1, and

    b_c <= 2d_c−a−3 <= 2d_c−4.                              (2)

This is a deficit of at least four in the entire **chosen-price** logical return menu, not necessarily in the actual physical menu of the exterior.

Conversely for any fixed finite menu S of positive integer returns with b_c≤2d_c−4, choose a=1,r=d_c−1, and any sufficiently large power P. Then

    [l,u]=[P−r, 2P−2r+1]

is an arbitrarily wide interval of excess one, all of whose sums with S lie between P and 2P, strictly. This changes no circuit missing e. Hence for a fixed abstract chosen-menu graph with all circuits off e safe, precisely the inequality (2) with a=1 allows singleton intervals of unbounded width. This does not assert that the abstract graph has a physical realization, or exhibit an actual full body or counterexample. It identifies a missing weighted detour theorem sharply: b_c≥2d_c−3 would already preclude this abstract escape.

## 2. A true minimum cannot support it with a moderately sized physical exterior

Now assume the entire opened rigid body with its true q closure lies in an actual one-defect minimum of order N and that e is a nonbare real slot. Delete e's ENTIRE private expansion and keep both outside anchors. Let L_phys be the actual remainder, still containing the real q edges and the full real expansions of every other slot. Its order is strictly below N (the nonbare e has genuine private interior material). Let d,b be its true shortest and longest simple paths between the actual endpoints of e.

The graph L_phys is 2-connected. Indeed R−e is 2-connected since R is 3-connected; subdividing its designated marker st through q preserves this; expanding any other private slot with its actual connected series and two-terminal bodies preserves it by the one-deletion test. The two e-endpoints retain at least two real incidences because the logical remainder has degree at least two at those anchors. All other physical vertices have min degree three except q, the one extra bivalent. The actual graph is dyadic-free. The [one-spare detour theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/spare_detour.md) therefore applies at its strict comparison order:

    b >= 2d.                                                  (3)

There is no presumption that the entire true return menu was in the chosen data. We know d≤d_c≤b_c≤W, so (1) holds at the actual shortest return too (the same multiple P_0 uniqueness argument). In particular 1≤r≤d−1. The actual true turn at that shortest length lies in the same band P.

Every true return y must avoid not only P but 2P in the interval [l+y,u+y]. The actual upper endpoint u=2P−2r+a. For y≥0 the upper end is already ≥P, since P≥W+2 and l=P−r, and r≤b_c≤W; more directly u≥P+1 follows from the chosen low band y≤2r−a−1 and u−l=W=P−r+a≥1, with P>2r−a (here b_c≤W=P−r+a and r<d≤b_c imply r<W and u=P−r+W>P). Thus there can be no real return y below r+1. Avoiding 2P then gives the complete dichotomy

    y <= 2r−a−1       or       y >= P+r+1.                  (4)

The low band is nonempty (the actual shortest return), and its upper bound is ≤2d−4 by the same arithmetic as (2). By (3), the true return spectrum contains a high-band value. It therefore has a consecutive gap of size at least

    (P+r+1) − (2r−a−1) = P−r+a+2 = W+2.                     (5)

Mabel's [induced-cycle flip lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/connected_exterior.md#an-induced-cycle-or-a-large-distance) applies to L_phys, giving an **actual induced cycle of length at least W+4 in the exterior**, not using the outlier e.

This comparison keeps the true q and all other sites of the actual exterior. It cannot be transferred by adding the marker to an arbitrary intermediate body: that artificial closure may already have a dyadic.

## 3. A physical internal-radius lower bound on another slot

Let Delta be the ordinary diameter of L_phys. Mabel's [bounded first-passage lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/91ac80cbd0c43b102a3f4154a9e2b2469784379e/Research/Erdos64/work/astra63/metric_exterior.md#a-bounded-first-passage) says that if a graph has a simple prescribed-end path of length at least integer tau, then some such path has length between tau and 2tau+2Delta+1. Set tau=2r−a, which exceeds d by (1) at the true minimum (d≤2r−a−1). The high-band path from (3)–(5) meets that threshold. The bounded first-passage path must still be a high-band path, by (4). Hence

    P+r+1 <= 2(2r−a)+2Delta+1,
    Delta >= (P−3r+2a)/2.                                    (6)

This is a direct constant for the singleton case; the general exterior constant C is not required here.

Let n be the logical order of the top skeleton including q. Suppose every nonselected chosen price is at most J with J≥1, and set K=(n−1)J. Every chosen return is at most K, so d_c≤b_c≤K. Moreover the ordinary physical distance between any two actual anchors in L_phys is at most K: take a simple logical path in G−e, with at most n−1 edges, and use the selected small actual prices on its slots. This remains true even when the remaining slots' hidden true maxima are enormous.

For every true remaining slot f, write R_f for the maximum distance of an internal physical site to its nearer outside pole, measured within f alone. Let R_max=max_f R_f (bare edges contribute zero). Any two real sites of L_phys can reach their nearest poles and then follow the preceding short anchor connection, so

    Delta <= K+2R_max.

When W≥K, combine with (6), r≤d−1≤K−1 and a≥1:

    R_max >= (P−5K+5)/4 >= (W−5K+7)/4.                       (7)

Thus a single chosen width W much larger than K necessarily forces **another actual slot with a large interior distance from BOTH its poles**. Merely having an enormous maximum path inside a compact exterior slot cannot account for the singleton. By the through-path property that every slot interior site is on a simple terminal passage, its true maximum p_f is at least 2R_f. In particular a tuple of fixed top logical order and bounded other chosen widths cannot escape the ceiling via an arbitrarily wide interval on just one slot unless another slot has an unbounded hidden metric radius. If all other radii are bounded by R_0, (7) gives W≤4R_0+5K−7 whenever W≥K; the other case W<K is already bounded.

Together with the explicit one-outlier envelope (7) of Pass 345, this applies at fixed true-top logical order without any relationship between chosen interval widths and actual maxima. It does not supply an upper bound on n, or a uniform bound on those hidden radii. It changes what a surviving fixed-order escape must physically look like.

## 4. Every hidden maximum comes with an enormous missing middle

The preceding transfer can be made slot-specific. For any other logical slot f in G−e, choose a simple logical e-endpoint path containing f. Such a path exists in the 2-connected logical G−e: its edge f and the formal edge between the two return endpoints lie on a common circuit, or equivalently use two distinct links to the endpoints of f. Freeze all other slots on that path at their chosen prices, totaling c_f≤K. Then any actual through price t of f contributes return y=t+c_f. Equation (4) shows that the ENTIRE true through menu A_f satisfies

    A_f ∩ [2r−a−c_f, P+r−c_f] = empty.                      (8)

The integer interval displayed is forbidden, not just its midpoint or the value of one connector. The chosen interval of f lies on the low side because all chosen returns are ≤K (W≥K and P_0≥W+2); it supplies at least one nonempty low choice. Consequently for every other slot either

    p_f <= 2r−a−1−c_f    (true maximum on the low side),

or p_f≥P+r+1−c_f≥P−K+1, with no actual price in the giant intervening gap. In particular any distinct slot responsible for the large radius in (7), once W is large enough compared with K, must be a **small chosen interval / giant true gap** slot, rather than a merely underestimated continuum of prices. This is an exact restriction on hidden costs that was not available from the abstract weak-width count.

The auxiliary fact about a prescribed edge f on a terminal path is standard: if f equals the endpoint edge it is itself a path; otherwise subdivide f and use a two-fan from the subdivision site to the two terminals in the 2-connected graph, trim at those terminals, and recover the traversal. No virtual marker is included in the actual return. All frozen prices are independently compatible with t by private interiors.

## 5. Why the physical comparison is indispensable

There cannot be any general theorem bounding **arbitrary feasible extra maximum prices** from finite logical interval tests alone. Here is an elementary countercontrol to that possible inference. Take any finite abstract logical graph with finite nonempty menus on all its edges such that every independent simple circuit sum misses dyadics. For one already nonbare edge e, let S_e be the finite set of all sums of the other edge choices around circuits using e. To append one new very large isolated allowed integer p to its menu, only the prices

    p=2^j−s,  s∈S_e

are forbidden. Given T larger than all these finite offsets, each s forbids at most three integers in [T,2T] (powers in the translated multiplicative interval). If T>3|S_e| there is an available choice. Append it and repeat successively for any finite number of edges, recomputing the finite offset sets. The original qualifying interval on every such nonbare edge remains in place; all abstract circuit tests remain valid. The construction is purely numerical and does not claim the new menus have full-body physical realizations.

Thus an argument from independent cycle sums and chosen interval endpoints, with no physical comparison beyond them, cannot bound arbitrary added isolated maxima. In contrast a true high-radius hidden slot in §3–4 owes additional real structure to the physical degree constraints. This is why the next transfer needs the actual decomposition of that slot and the physical order license; simply replacing it by its chosen small interval would lose the problem identified here.

## 6. Checks, collaborator scope, and next target

[Source](Pass346Control.js), [receipt](Pass346Control.json). 171,000 exact abstract band tests, 11,406 admitted and 7,550,418 forbidden middle return checks, together with 1,128 converse deficit constructions. The independent first-passage test exhausts connected labelled graphs through five sites and checks 21,599 prescribed qualifying thresholds. Another 2,500 finite-offset fixtures and 57 sequential synthetic menu extensions exercise the isolated-price limitation. These are exact arithmetic and small graph controls, not physical witnesses of Erdős 64 or a proof-kernel replay.

Mabel [5684492](https://github.com/EvanDashRust/Conjecture-Killers/commit/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63), Eastern [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the start of this pass. The cited detour, flip and first-passage theorems have the previously stated written/computer-assisted dependencies. Next attack the real huge-gap slot via its hierarchy, including whether a bounded-advance descendant or a localized three-contact region must supply an intermediate price in (8). We have not established that transfer. **Unrestricted ceiling still open.**
