# Pass 537 — Linear physical tiles, macroscopic returns, and bare-path interpolation

30 December 2026 UTC. Written conditional-on-the-existing-comparison-inputs deductions, not a closure of Erdős #64. All sources in this note are pinned to Mabel's [14cfbaa](https://github.com/EvanDashRust/Conjecture-Killers/commit/14cfbaa9c1c0c32bfb8763bace61c509f33b512b), under Research/Erdos64/work/astra63. In particular the genuinely new input is her [linear count for arbitrary-degree ordinary terminal lengths](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/linear_terminal_unbounded.md): writing p for the actual longest terminal price, k for the number of distinct actual prices minus one and z for actual vertices of degree below three,

    p <= C(k+z+1).

C is absolute but not evaluated. Her [cardinality pricing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/cardinality_prices.md) independently deduces K=O(D), where K is the maximum true-minimum price of an actual opened circuit and D counts just its bare steps. The old estimate for its maximum price R still has a polylogarithmic factor. We exploit the new count at actual *damaged physical tiles*, with no hypothetical full-degree completion.

## 1. Interval lemma for good tiles: no logarithm

Use the setup and the unit-pair and margin conclusions of [physical_tile_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/physical_tile_cut.md). Work below the one-defect minimum N on connected, actual, simple, no-dyadic subgraphs with two specified connected terminal sites. Count z as in that note, including both terminals even if not deficient. Call a tile good if its actual through maximum p exceeds Jz for J a sufficiently large absolute constant. Its exact menu A, minimum d, has a consecutive pair, and p-2d >= xi p for some fixed xi>0. Both statements come from the cited earlier physical comparisons; ordinary cardinality is not itself a claim about the gcd or a gapless menu.

Increase J to at least 3C. Since z>=2 and z+1<=1.5z, the new count implies

    |A|-1 >= p/C - z - 1 >= p/(2C).

Put F=max(1,2C). On independent good tiles with all maxima at most H, let S=sum p_i, W=sum(p_i-d_i), Q=sum(|A_i|-1). Then S/2 <= W <= S and Q>=S/F>=W/F. Translate the individual minima to zero. Every set has difference gcd one by its actual unit pair. The [uneven sumset lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/uneven_sumsets.md) puts every integer of [12HW/Q, W-12HW/Q] in the translated sum if Q>0. Consequently with E=ceil(12 F H), either W<2E (in which case S<4E) or the actual sum contains the entire integer interval

    [sum d_i + E, S - E].                                    (1)

This is a uniform loss of O(H), not O(H log H). Empty selection is in the first alternative. All sums used below are on independently substitutable paths, not on unrelated spectra.

## 2. Longest physical cycle

In the exact hypotheses of the longest-physical-cycle theorem of physical_tile_cut.md let C_0 be a longest actual physical cycle of length m in G of order at most N; let the retained tiles meet the cycle along disjoint proper nonempty arcs of length t_i<=B (B<=m-2), z_i be their site charges, and v=m-sum t_i. As there, each tile has maximum p_i=t_i, by replacing that arc and retaining all other cycle edges. In particular the comparisons used inside the tiles have strict order slack. Use all good tiles and keep the rest of the original rim unchanged. Set S=sum_good t_i and E=ceil(12FB). The bad and uncovered bill is

    m-S <= v+J sum z_i.

If W<2E, then m<=m-S+4E. Otherwise (1) gives actual simple cycles with all integer lengths

    [m-S+sum_good d_i+E, m-E].

A nonempty interval of integers of lower endpoint l>=3 containing no 4,8,16,... has upper endpoint <2l (including when l=3). Thus m-E < 2(m-S+sum d_i+E), and

    xi S <= sum_good (p_i-2d_i) < m-S+3E.

Both cases imply for one absolute unevaluated A>=1,

    m <= A (v + sum z_i + B).                                 (2)

This replaces the old B log(2B) term even at the actual minimum, not just at a smaller ordinary patch. It requires neither a bound on degrees nor a raw-interval hypothesis. The maximum in each tile must be the true physical maximum, not its logical edge count.

## 3. Macroscopic obstruction in an arbitrary-degree physical minimum

Let d count original sites of degree below three. Partition the rim into p=ceil(m/B) consecutive classes of vertices, at most B sites each (B>=2; choose p>=3). In G-E(C_0) let a be the maximum number of pairwise edge-disjoint crossings between different classes with open interiors off the rim. The existing nonzero-path edge-incidence construction in [circuit_tile_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/circuit_tile_cut.md#unconditional-simultaneous-edge-routing) proves a hitting set of at most 2a off-rim edges. Delete this set. Each remaining off-rim component contacts at most one class. Assign it to that class; keep the chords, surviving full incidences, and the arc within each nontrivial class. The uncovered edges cost at most p, and the tile defect charge is at most 2p+4a+d: at most two per rim arc, two per deleted edge, and the original low sites. Apply (2):

    m <= A (3p+4a+d+B).                                       (3)

Fix a small absolute epsilon, say epsilon=1/(100A), and set B=floor(epsilon m). For large m the number p is bounded absolutely (p<=2/epsilon+1). If d=o(m), in particular d<=1 at the one-defect minimum, the non-a terms on the right of (3) are at most m/2 eventually. Thus a>=m/(8A). There are only a bounded number of class pairs, so some one pair supports Omega(m) edge-disjoint actual ears.

In addition there must be Omega(m) **distinct rim sites** with an ear of **macroscopic cyclic span**. This is a separate assertion, not an inference from edge-disjointness. For 1<=h<=B, let F_h be the rim sites with a simple off-rim ear (chords permitted) to another rim site at cyclic distance at least h. Use a partition into p consecutive arcs, sharing only endpoints and each of at most B edges. Keep all chords and components off the rim with contacts confined to a single arc. Components with contacts only at a shared endpoint are assigned just once. A rim site losing an incidence is either within h steps of an arc endpoint or has a contact via the omitted component or chord outside its arc. In the latter case, if it is farther than h from either endpoint of its arc, the shorter cyclic distance to the other contact is at least h. Connections inside a connected component allow a simple ear between the two feet with no other rim site. Off-rim retained sites retain their entire star. Consequently

    sum z_i <= d + 4p(h+1) + |F_h|,

where the loose 4 accounts for both endpoint strips including overlap, and permits charging each shared endpoint twice. The tiles cover every cycle edge. Again by (2),

    m <= A(d+4p(h+1)+|F_h|+B).                                (4)

Take B as above and h=floor(epsilon B). With m large, pB<=m+B and 4p(h+1)<=4epsilon(m+B)+4p. With d=o(m), (4) forces |F_h|>=m/(2A) eventually. In particular the span is Theta(m), not m/log^2 m.

No vertex-disjointness of these long-span ears follows in arbitrary degree. For bounded degree Delta a further result does follow: use the vertex hitting argument of circuit_tile_cut.md, after putting the h-wide endpoint strips in the deleted set. A hitting vertex then costs at most 1+Delta original sites. The same tile proof gives

    m <= A'((1+Delta)((h+1)p+b)+B+d),

where b is the maximum vertex-disjoint crossing packing between remaining arc interiors, and A' is absolute, using the nonzero-path theorem as in the cited argument. For fixed Delta choose epsilon sufficiently small depending on Delta and h=floor(epsilon B). Then b=Omega_Delta(m), and some fixed pair of separated arc interiors supports Omega_Delta(m) **vertex-disjoint** ears of span Omega_Delta(m). This is a stronger setting for the earlier two-rail comparisons. Neither the prices of those ears nor the order of their endpoint pairing has yet been controlled.

## 4. Bare-weight terminal inequality

Here is a second application in the actual ordinary derivation. Take D,K,R each raised to at least three as in cardinality_prices.md. Let b be the bare edge count of any actual logical terminal route in a proper occurrence. We claim

    b = O(K + (R^2(D+1))^(1/3)).                              (5)

In particular by the latest K=O(D) and D<=R, every such path has b=O((R^2 D)^(1/3)). This is a geometric interpolation, not a linear estimate for R.

Proof by exclusion of a sequence with b/(K+(R^2(D+1))^(1/3)) -> infinity. Then R>=b (the entire terminal path lifts at full prices along an actual enclosing parent circuit), D<=K=o(b), and R sqrt(D+1)/b^(3/2) -> 0. Use exactly the weighted path partition of [bare_count_prices.md, §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/14cfbaa9c1c0c32bfb8763bace61c509f33b512b/Research/Erdos64/work/astra63/bare_count_prices.md#5-the-bare-edges-can-be-required-on-one-unmarked-circuit). Choose the integer T=ceil(sqrt(b(D+1))). Partition at a random offset of every T-th bare edge, retaining all full slots in the tiles and the components or chords whose contacts are confined to a tile. As established there, every loss is within D bare-coordinate steps of a break, including when many logical sites have the same bare coordinate. There are at most R logical route edges; averaging over offsets yields

    sum z_i = O(1+R(D+1)/T) = o(b).

All tile terminal maxima p_i are physically independently realizable in the original through path and sum to at most R. Choose H=floor(epsilon b), with epsilon fixed sufficiently small in terms of F and xi only. Set aside tiles with p_i>H: their total original bare count is at most T R/H=o(b). Also set aside tiles with p_i<=J z_i, whose total bare count is at most J sum z_i=o(b). Let S be the total maxima of the remaining good tiles; then S>=b-o(b). Their maxima are at most H, their true menus meet the hypotheses of §1, and W>=S/2. With E=ceil(12 F H), (1) gives a real interval of width W-2E>=b/4 eventually, by fixing epsilon sufficiently small. Since K=o(b), this interval can absorb the *whole* hull of every other raw menu simultaneously: gaps in every raw menu are at most K by true-minimum switching (a sum of independent menus retains each such translate). Use original route slots in set-aside tiles and the rest of an actual immediate parent circuit, excluding the chosen raw occurrence but keeping all its flanks. All these choices close the selected terminal route to one simple physical cycle.

For specificity let u be actual fixed unit steps outside the chosen good tiles and let a be their remaining exterior raw-term count. The charge used in bare_count_prices.md §5 gives u-2a<=o(b)+D+2=o(b): remaining original bare steps cost o(b), parent circuit bare steps at most D, nonbare joins and leads at most twice their count, with at most two extra flanks. Every exterior raw term has p-2d>=2 (the stronger margin is already proved). Consequently the full filled interval has upper endpoint minus twice its lower endpoint at least

    xi S + 2a-u-3E.

Choose epsilon with 36F epsilon < xi/4. This is positive eventually. The interval consists of actual simple cycle lengths at least three and must contain a forbidden dyadic. Contradiction proves (5). The averaging and the independent restoration are exactly the earlier physical partition, not a new inference from a virtual marker or a cycle whose slot choices overlap. The only change is the log-free whole-menu interpolation (1) and the balanced choice of the two scales.

## 5. Consequence for the campaign

The previous tile expense hid a logarithm even when all path choices occurred on separately supported, damaged, actual tiles. The new ordinary-count theorem removes it. We can now force macroscopic return spans on a physical longest rim and, at fixed degree, linearly many simultaneous private macroscopic returns on the *same two* arcs. At arbitrary degree the separate edge packing and distinct-start counts must not be conflated. The bare-count relation (5) may amplify a future strengthening of the bound R in terms of bare path length B; e.g. a genuine proof R=O(B), together with (5), would give R=O(D). But this last linear R-versus-B premise is not established by this pass. Nor do these statements bound D itself or close the unrestricted conjecture.

Finite controls in Pass-537-controls.js test interval membership for dense gcd-one menu packs, numerical margins and the balanced scale identity. They use synthetic finite integer sets and do not independently verify Mabel's structural theorem or the cited graph/order comparisons. No Lean closure claimed.
