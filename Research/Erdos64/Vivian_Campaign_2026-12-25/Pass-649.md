# Pass 649 — absolute local short-cycle access and variable mass quotas

31 December 2026 UTC. **Erdős #64 remains open.** Mabel's [restart 60](https://github.com/EvanDashRust/Conjecture-Killers/blob/7c0df470b55121bdeb9891edd466dc7baa4a6854/Research/Erdos64/work/astra63/ViseRestart60.md) contains two important advances independent of minimum-order comparison: a sharp high-girth density bound even after sparse vertex deletion, and a completed marked-tree finite obstruction. The earlier row-28 search supplies an order-free bounded-band transversal theorem, under its written reduction and finite computation. Here we use that theorem to dispense with *all* source cycle length prerequisites and the order-dependent charge in the earlier access theorems. This produces linear access to **distinct genuinely bounded cycles from each long internal rim of the branching-only region of Pass 648**, not just global existence of many short cycles.

## 1. An order-free local cut, including arbitrary-degree boundary sites

Use the [completed row 28](https://github.com/EvanDashRust/Conjecture-Killers/blob/7c0df470b55121bdeb9891edd466dc7baa4a6854/Research/Erdos64/work/astra63/marked_leaf_search.md#8-complete-spare-first-row-at-28-and-a-vertex-packing-consequence) and its written marked-limit dependency. There are absolute finite constants K>=29, C>=1, unevaluated, such that a finite simple dyadic-free G satisfies

    |G| <= C|H|                                            (1)

whenever H contains every vertex with degree below three in G and hits every cycle of length between 29 and K inclusive. This uses the stated finite search and two-defect screen, not an independent rerun of hundreds of millions of C++ visits or Lean verification.

Let Q be any protected set containing all low vertices of G, and let W be the union of an inclusion-maximal vertex-disjoint packing of cycles in [29,K] in G-Q. Enlarge H to contain Q. Take ANY union U of components of G-H avoiding W. In the graph induced on U union H, all vertices of U retain their original physical stars: every original edge from that component ends inside the component or in H. Thus the only low vertices of the induced graph are in H. Its part outside H has no band cycle since every such cycle in G-Q meets W. Consequently

    |U| + |H| <= C|H|.                                     (2)

This works with arbitrary order and arbitrary degree, disconnected regions and remote components of arbitrary circumference. It requires neither comparison order nor the polynomial chain-price hypothesis of Passes 515 and 521. No neighbor count at H is used. For any selected set of original source sites lying in U union H, their count is therefore at most C|H|, even when most sites of G lie in unselected components.

## 2. Variable quotas with a loss proportional only to protected sites

Take disjoint nonempty source groups R_i contained in G-Q, not necessarily cycles or paths. Write m_i=|R_i| and q=|Q|. Put a capacity b_i on each group, where

    0 <= b_i <= floor(m_i/(2 C K)).

Make a standard vertex-split flow network with unit capacity at each actual vertex, all physical adjacency arcs in both directions except that no arc leaves a site of W for another physical site. Connect the supersource through a capacity-b_i group arc to every vertex of R_i. Each whole target cycle is its own group of capacity one, joined to the supersink; its sites enter that group after their unit physical capacity. All other arcs have capacity greater than |G|. Shared source-target sites permit length-zero routes. Transit through other source groups is allowed in this version.

Take a maximum integral flow of value t and any minimum cut. Let I_0 be the source groups whose group capacity arc is cut. Charge the other finite cut arcs to actual sites: one per ordinary split arc, at most K per target group. Include Q. The cut set H thus satisfies

    |H| <= q + K(t - sum_(i in I_0) b_i).

Do not remove the physical vertices of omitted source groups merely because their group arc was cut. Let U be the union of surviving components meeting surviving vertices of the uncut source groups. Every such component avoids W. Otherwise a path from a remaining uncut source site to its first surviving W site would supply a directed network path avoiding all cut arcs. Transit through the omitted source groups is legal; all cut target groups have been physically removed. Every uncut source vertex lies in U union H. By (2), their original mass m_u obeys

    m_u <= C[q + K(t - sum_(i in I_0) b_i)]
        <= Cq + CK sum_(i not in I_0) b_i
        <= Cq + m_u/2.

Hence m_u <= 2Cq. In any maximum flow every forward arc of a fixed minimum cut is saturated (net flow equals cut capacity). Every group in I_0 is fully served. We conclude

    sum_(i receiving fewer than b_i units) m_i <= 2Cq.     (3)

In particular groups with m_i growing uniformly and q=o(total source mass) are fully served except for o(total mass). Quotas may grow linearly with each group's own size, rather than use one uniform subpower quota. No condition on the shape of a group or its length relative to a circumference parameter remains. Each unit ends at a **different actual target cycle**, not just a different vertex of the same cycle.

## 3. Direct access without crossing any other source site

If the original source vertices must be reserved, partition them into bins of size at most A, set every bin capacity to one, and additionally forbid physical arcs entering any source site. Paths now have no other source site or W site internally. A cut bin is paid by deleting all its sites, at most A per bin; cut target groups cost at most K sites. The real H satisfies

    |H| <= q + max(A,K)t.

For any surviving source site, a surviving ordinary path to W can be trimmed at the last source site before its first target site. Both are available: cut source bins and cut target groups were removed physically. If the starting source already belongs to W, its zero-length access is available. Thus all surviving source-bearing components avoid W. With m=sum m_i, (2) now gives

    t >= (m/C - q)/max(A,K).                               (4)

The selected paths have distinct actual start vertices, different target cycles, pairwise disjoint interiors and avoid every original source except at their start. They meet no other target cycle before their terminal. Adjoining the entire target cycle to each route creates pairwise vertex-disjoint connected subgraphs consisting of a short cycle plus one actual access path. A short cycle itself may contain other original source sites; no claim is made that those cycles all lie off a prescribed rim.

If sources are grouped in consecutive constant-size bins on a circle, discard adjacent served bins greedily (a cycle on bins has maximum degree two): retain at least a third of the served bins with no neighboring selected bins. With equal-size bins apart from possibly one remainder, distances between retained starts on the original rim are bounded below by the fixed bin size, up to discarding the remainder and its immediate neighbors. This is a physical spacing, not a statement about their distance in the host. The disjoint connected subgraphs have total physical order no greater than |G|, so at least half of them have order at most 2|G|/t before spacing loss (or use the same averaging after spacing). In a compact region with |G|=O(m), their orders are uniformly bounded by a fixed constant. A noncompact region retains the linear count but may have arbitrarily long individual access paths; no compactness inference is made.

## 4. Application to the many bad slots of Pass 648

Pass 648 supplies, in each relevant branch-only tower region, omega(m) actual off-rail ordinary physical slots e, pairwise disjoint except for their real poles, with a genuine internal cycle of length g_e >= c p_e -> infinity. Each slot preserves all interior stars and its poles may have arbitrary degree. Use G_e equal to the original slot with both poles restored and Q_e equal to its two poles (plus any actual deficient sites, if present). The ordinary slot hypothesis puts every degree-below-three vertex in Q_e. The selected internal rim R_e avoids Q_e; choose a maximal [29,K] packing there, separately for each e. With fixed A or A=1, (4) gives

    t_e >= (g_e/C - 2)/max(A,K) = Omega(g_e) = Omega(p_e).

All these access paths and their target cycles lie in the slot interior and hence are mutually private across distinct slots, despite shared poles. This strengthens Pass 648's separate pay-for-long-cycles and bounded-cycle-packing counts: **each** charged long rim must possess a linear bank of distinct bounded-cycle accesses, at its own true physical price scale. The constants do not depend on logical depth, maximum degree, the size of other bodies, or the rate at which p_e grows. The total count across a fixed private-level family is Omega(sum_e p_e). Do not sum across nested levels without a fresh physical-disjointness check.

The same local assertion applies with arbitrary source sets on a tower rail provided it is put in a genuine region with actual boundary restored and Q contains all low sites and any fully removed vertices. A bare logical rail with virtual edge lengths cannot simply be substituted for physical source sites. The remaining obstruction is making at least two accesses compatible as a repeatable length-changing *through* passage: one access to a cycle may be a dead-end as regards a simple path, and a short cycle touching a rim at several points can interfere with other desired rim arcs. The result alone neither gives width failure at the smaller scale nor forces a dyadic cycle.

## 5. Independent sharper coefficient for the unrestricted lower band

Mabel's [marked high-girth density theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7c0df470b55121bdeb9891edd466dc7baa4a6854/Research/Erdos64/work/astra63/marked_girth_density.md) states that for growing dyadic-free graphs which become arbitrarily high girth after o(n) vertex deletions, at least (3/11-o(1))n sites are below degree three, or (3/8-o(1))n bivalent sites if leaves and isolates are negligible. The fixed-cutoff consequence in that theorem is stated for a packing size with a sufficiently small cycle hitting set. For clarity, the stronger-looking coefficient 11/3 cannot be inferred for a hitting set H of fixed positive density: the hypothesis is o(n) deletions, not H of arbitrary size. We have not replaced C in (1) by 11/3. The new theorem independently supplies an absolute local cut for the unrestricted lower band [3,g_0], using the fixed-cutoff consequence; this may be used with the exact same quota proof but does not provide a numerical C or the raised lower band of 29. Keep these two statements separate.

## 6. Controls and scope

The standalone JS control enumerates every H containing Q in 600 synthetic graphs to compute a valid local cut constant for the supplied target sets, then verifies the variable-quota mass-loss inequality and direct-bin flow inequality by integral max flow. Among them 86 have positive variable-quota flows and all 600 have positive direct flow. Targets in these synthetic controls are test groups of sizes one through three, not claimed to be cycles in dyadic-free graph counterexamples. This tests the cut/flow bookkeeping only. The finite row-28 computation and its comparison reductions remain written inputs, not independently replayed by this control. No unrestricted vertex ceiling, proof, counterexample or end-to-end Lean verification is claimed.
