# Local finiteness, rare flags and ends at uniform path sites

This is a degree-free passage from localization and fragmentation to a law based only on line sites. It uses no bound on the order or degree of the off-line graph and no bound on the mean degree in the resulting line law.

## Hypotheses

Let G run through finite simple dyadic-free graphs. Let A comprise m→∞ sites of o(m) vertex-disjoint paths, arbitrarily oriented, allowing singletons. For every fixed α in a sequence tending to zero assume there are sets U=U(α) and finite constants C_α with

    |A−U| ≤ αm,      |∂_G U| ≤ αm,      |U| ≤ C_α m.

Adding o(m) to these estimates for each fixed α is harmless. The number of vertices of G need have no prescribed relation to m. The hypotheses are simultaneous at the finitely many α used at each step. The U need not be nested.

We use the hereditary linear edge estimate for dyadic-free graphs, including its consequence in many_hub_fans.md for an interior-disjoint packing of equal power prices between hubs. At price two this bounds the number of sites off a set S seeing two or more sites in S by O(|S|). Choose one unordered pair per site. No pair repeats, by square exclusion, and every simple dyadic of the graph of pairs would lift to one of twice its length.

## Truncating the counts of approaches

For fixed positive integers r,K let a_(r,K)(v) count the sites of A reaching v by a path in G of length at most r, including a trivial path, on which **all sites except the final v have degree at most K in G**. There is no condition on the original degree of the endpoint. Then

    Σ_v a_(r,K)(v) ≤ (1+K)^r m.

For each root with a nontrivial permissible path count at most K choices at each step. All degrees in this paragraph and the tightness argument below are measured in the original G.

Pass to a subsequence and choose a single set Y with |Y|=o(m) such that, for every fixed r,K, the a_(r,K) restricted to sites outside Y are uniformly integrable on scale m. That is,

    lim_(L→∞) limsup (1/m) Σ_{v∉Y: a_(r,K)(v)>L} a_(r,K)(v) = 0.

Here are details for the normalization despite the possibly large ambient order. For each r,K and integer j≥1 take simultaneous subsequential limits b_j of the normalized sums over sites with count exactly j. For each r,K the b_j are summable by the displayed bound. Enumerate all pairs (r,K), writing c_i=(1+K)^r for their individual bounds. At stage s take a common increasing threshold L_s→∞ so large that Σ_{i≤s} c_i/L_s ≤1/s. Go sufficiently far in the subsequence that for each of the first s pairs the normalized sum in each stratum 1 through L_s differs from its own limit by at most 1/(sL_s). Use stage s tending to infinity sufficiently slowly. Delete into Y all sites whose count exceeds L_s for at least one of these first s pairs. Then |Y|≤m/s. For any fixed pair the limsup of the retained normalized sum over counts >L is at most Σ_{j>L} b_j by discarding the other deletion conditions. We may enlarge Y by any further o(m) sites, for instance the two bivalents in the minimum application.

In particular for each r,K and ε>0 there is δ>0 such that, eventually for **every** set Z with |Z|≤δm,

    Σ_{v∈Z−Y} a_(r,K)(v) < εm.                                      (1)

Split at fixed L and then choose δ small. Paths used in defining these counts have not themselves been pruned. This avoids changing the test for predecessor degrees when passing to G−Y.

## Tight original degrees throughout each residual ball

Put H=G−Y and choose o uniformly from A−Y. We claim that for every fixed r≥0 the maximum **original G-degree** in the H-ball of radius r about o is tight. The statement does not range over vertices deleted into Y.

For a fixed α and U as above, the number of sites of U with G-degree greater than D≥2 satisfies

    |{v∈U : deg_G(v)>D}| ≤ C' αm + 2C C_α m/(D−1) + o(m),          (2)

where C is the hereditary edge bound and C' absolute. Indeed sites with at least two outside neighbors cost O(|∂_G U|) by price two, and all others have degree greater than D−1 inside U. This proves tightness at r=0 by first choosing α small and then D large at that α.

Suppose the assertion holds at r−1. For any ε>0 choose K fixed so the exceptional probability at r−1 is at most ε eventually. Then (1) gives a δ for this r,K,ε, which is independent of α. Choose α so small that α<ε and (1+C')α<δ/3, and only then choose D≥K sufficiently large in (2). Thus Z consisting of ∂_G U and the high-degree sites in U has size ≤δm. Except when o∉U or the previous degree control failed, a route of length at most r in H reaching a site of G-degree >D must either first encounter the boundary or reach such a high-degree site in U. In either case it encounters some v∈Z−Y along a prefix counted by a_(r,K)(v). Formula (1) makes this probability at most εm/|A−Y|. This completes the induction. In particular the order of each H-ball at o is tight by bounded branching on the event of degree control.

A second useful conclusion, requiring just this last tightness, is

    lim_(δ↓0) limsup sup_{|Z|≤δm} Pr[B_H(o,r) meets Z] = 0          (3)

for each fixed r. To see this, restrict to roots whose ball of radius 2r has at most L sites. Any v is seen from distance r by at most L such roots, since they are all within distance 2r of any one of them. The restricted probability is ≤Lδm/|A−Y|. Take L large before δ small. This argument does not bound the degree at a flagged vertex.

## Transfer of the elementary limit tests

Pass to a further subsequence giving a locally finite rooted limit of H with the path labels and the flags below. The paths of A restricted to H have o(m) endpoints and breaks, so by (3) give oriented disjoint double rays, the lines, on the entire root component. No finite directed cycle can appear by local transfer. The root is on a line. Mass transport between all line sites holds with every decoration retained. Indeed at finite stages one can double-count over A−Y for bounded local transports of bounded range, first cutting off both endpoint balls to bound the sums, then removing the cutoffs. Monotone convergence and the usual extension from local tests yield the identity for invariant nonnegative transports. This uses no uniform probability over all off-line vertices.

Mark a site with a neighbor in Y. Multiple losses at one site cost O(|Y|) sites by price two, hence vanish in every fixed root ball. Adjoining one fresh apex to all direct marks in the limit gives no dyadic. For a fixed d=4,8,16,… take a maximal disjoint packing of paths on d−2 edges between distinct marks in H. Extend each by its two actual incidences. The ends in Y cannot coincide by dyadic exclusion. The resulting simple graph of pairs has no dyadic, by equal-price lifting, so there are O(|Y|) paths. Their union hits every witness of that price. Apply (3) for each fixed d and every fixed ball. Ordinary physical dyadic exclusion transfers directly. This argument does not identify the actual finite endpoints in Y with one vertex for arbitrary large witnesses.

At the minimum M take s,t in Y. Every remaining site has original degree at least three. The limit has minimum degree at least two, and at least three counting one direct mark. There is no finite nonempty connected set behind at most one site. For such a set take the set and its optional outside neighbor with all edges incident to the set. Adjoin the apex at the marks in the set if there are at least two marks, otherwise omit the mark. The optional outside neighbor costs at most one unit after pruning a possible leaf. A missing lone mark or a bivalent apex costs at most one further unit. Thus the total deficiency is at most two, and any resulting leaf may be pruned as in the two-defect comparison. A nonempty graph remains, since the original sites each had degree ≥2 even before adding the apex. The finite graph would be dyadic-free by the apex test, impossible at bounded order below M. This is also the local argument of distance_returns.md. No unmarked nonempty finite set lies behind at most two vertices by transfer of all its incidences to the 3-connected completion with another surviving site. These finite tests apply at all sites of the visible component. The comparisons at bounded orders are used in the sequence convention of the minimum argument.

If the original packing was optimal in G, no replacement of a finite line interval by a longer simple path internally missing **all** line sites outside the old interval is possible. Such a path and the interval form a finite test. In H a transferred path would avoid all other surviving A sites and all deleted sites, so it would lengthen the original packed path in G. This implication requires the stated simultaneous avoidance.

## Two levels of flags and at most two ends

Use the vertex version of the fragmentation result in fragment_m.md at each fixed α with A there replaced by C_α and η=α. It supplies a set of at most O(αm)+o(m) sites of U whose deletion leaves components of order bounded by a constant depending on α, with an **absolute** coefficient of αm. Also flag ∂_G U and A−U, and keep all these flags that survive in H. Every unflagged component of H meeting an unflagged line site is now bounded in order. Indeed its line site lies in U and no unflagged route can leave U. Intersecting with H cannot enlarge it. This gives flags on a countable sequence of levels b→0, at most bm+o(m) flagged sites per level, with bounds K(b) on the indicated components. They need not be nested. Retain all levels jointly in the line law. For any level, the bounded-component assertion transfers by local tests at any fixed distance from the root.

Here is the two-level proof of fragment_m.md in this application. Suppose a fixed closed r-ball at the line root separates at least three infinite components with probability ξ>0. Some r must work if the contrary end event has positive probability, by local finiteness. Restrict this event to 2r-balls of order ≤D, losing probability less than ξ/4. Choose a first level b so small that the r-ball meets a b flag with probability <ξ/8 and also b<ξ/(4D). This is possible by (3). On the surviving event every one of the three infinite directions has a b flag reachable within distance l=r+K(b)+2 from the center, in that direction. Follow a ray from the ball into the direction. Before the first such flag the unflagged connected part meets the root and cannot exceed K(b) sites.

Now choose a second level b' so small that the l-ball meets a b' flag with probability <ξ/8. All three first flags are in the same b'-clear component as the root, with paths to the root contained there. Independently label line sites by continuous random variables and keep the successful centers minimizing the label among all line sites of their 2r-balls. They have disjoint r-balls and root probability at least ξ/(4D). The choices are made in the limit and are invariant.

In any b'-clear component meeting lines, contract these selected balls. They are connected and disjoint, and none contains a b flag. Each contracted center separates at least three groups of b flags in that component, because the three directions were distinct even in the entire complement of that center's ball. Other connected balls disjoint from it cannot join those directions. A spanning tree pruned to the b flags therefore bounds the number of selected centers by the number of distinct b flags in the component. Send the two counts uniformly to its line sites. Line transport gives expected normalized center count at least ξ/(4D). The normalized b-flag count is a bounded local test at fixed b', of expectation at most b by finite counting and transfer. Each b flag was counted in at most one such component, and |A−Y|/m tends to one. This contradiction gives at most two ends almost surely.

If edge cuts into finite components everywhere are desired, cut every edge incident to a flag and every edge in the unflagged components not meeting lines. All remaining components are finite. A cut endpoint within radius r of a line root requires a flag within radius r+1. Thus the probability of seeing such a cut tends to zero for each fixed r. The extra edge labels are invariant functions of the joint line law. This gives the cut premise used in line_root_one_end.md, without any estimate on the expected number of incident cut edges at a line root.
