# Pass 473 — Unrestricted open-path tiles and true raw-price trimming on actual exteriors

29 December 2026 UTC. Mabel has independently assembled [polynomial physical prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/polynomial_logical_prices.md) in the logical circumference with neither V nor W, including the two-track route audited in [Pass 472](Pass-472.md) and its [addendum](Pass-472-Addendum.md). Her [live checkpoint](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/ViseLive29.md) reports an independent review finding no gap; no new Lean proof is claimed. She also removed V/W from the [logical circuit tile cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/unrestricted_tiles.md). Here we transfer that donor comparison to *open* terminal routes having actual external closure, then account for the full raw bill rather than imputing a signed interval to an arbitrary slot. This result is particularly useful in the genuine two-defect-free block ring of a one-defect minimum with a bivalent vertex. It does not bound the logical circumference itself.

We separately checked the recorded new physical circumference rows through 39. This is a finite lower exclusion and not a ceiling on counterexamples.

## 1. The actual exterior condition

Use an ordinary physical derivation below the [one-defect order N](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/terminal_comparison.md) and its actual private slots. Denote the maximum opened logical circumference by M>=3, the maximum true circuit minimum (in the opened graphs, not the markers) by K>=3, and the maximum true circuit price by R>=3. Use P>=3 as a bound for all physical path maxima in the relevant finite family of root derivations and for its actual exterior raw maxima, and put L=1+ceil(log_2(2P+1)). Under Mabel's new polynomial price theorem we may take L=O(log(2M)). Alternatively the earlier quasipolynomial bound gives a larger L. Nothing in the following arithmetic proves polynomial pricing or uses V or W.

Let X be a raw body in the derivation whose terminal passage can be closed by an **actual** exterior of the following form: there are k_ext independent ordinary raw terms and u_ext fixed unit edges such that every combination of these and a true X terminal passage forms a genuine simple cycle of the original graph. Their open supports miss X, and the full support for the comparison has order at most N. Put

    zeta >= max(0,u_ext-k_ext).

This requires an actual exterior, not a virtual marker or the assertion that a fresh smaller comparison can be closed. It holds for every proper raw occurrence: choose a parent logical circuit through its slot, retain each of the companion terms and units in its slot and all the other slots on that circuit. If the circuit has j<=M slots, then zeta<=j+1<=M+1. Indeed the continuing term's slot leaves at most two actual units over the number of companion raw terms; each other slot contributes at most one over its own raw count.

It also holds for every root block on the actual ring of [Pass 470](Pass-470.md#1-real-ring-including-the-terminal-triangle). In the H-q chain the other k-1 blocks are the independent exterior terms and r=k+1-f joins are real units, so zeta<=2. In the triangle-deleted chain take its shorter real return, r=k+2, so zeta<=3. These exterior terms may be arbitrary failing bodies; they are not assumed to pass either raw predicate. Each order comparison for a newly constructed donor ring is strict against a physical support of order at most N.

## 2. An open tile inequality without V or W

Let P_0 be a simple *logical* terminal route of r steps in X's opened atom. Use disjoint nonempty arc tiles as in the unrestricted circuit theorem, but placed along P_0, with lengths <=B. Their connected pieces meet P_0 exactly in the designated arc; the pieces share only possible consecutive arc endpoints, have disjoint physical private interiors, and omit the actual exterior to X. Let v count uncovered logical steps and z_i the charged sites of piece i (arc ends, marker ends, and missing host incidences).

Apply [the unrestricted block-chain reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/unrestricted_tiles.md#2-splitting-into-logical-blocks-before-pricing) in each piece. Retain its chain of blocks between its arc endpoints and mark a hanging joint against an actual missing star in its omitted component. There are at most z_i+1 nonbridge blocks (each block interior otherwise behind its two chain contacts in the 3-connected host) and O(z_i+1) bridges. Arc ends are already charged, so this is O(z_i). The expanded nonbridge blocks remain 2-connected and their only exceptional degree sites are the charged sites and their two passage contacts. Discard every block whose true maximum is below the stated fixed large multiple of its damage count. This uncovers at most O(sum z_i) more logical steps: each arc step itself costs at least one in the original physical realization. Write W for the final uncovered length, so

    W <= v+O(sum z_i).

Use b_j,d_j,s_j for the true maximum, true minimum and logical arc span of each remaining block. It has the same high-ratio, unit-pair and signed-growth properties (2) of Mabel's unrestricted tile theorem. In particular b_j>=s_j; b_j<=P since the substituted route exists physically within X. For an arbitrary selected list S of these blocks with b_j<=H, use

    B_S=sum_S b_j, D_S=sum_S d_j,
    V_S=r-sum_S s_j,
    E(H)=2^38 H (1+ceil(log_2(H+1))).

Choose the fixed bounded ordinary donor of [donor trim](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/donor_trim.md#setup), of order a with minimum passage m, and ratio R_d=a/(m+1). The endpoint-loss theorem gives all prices from D_S+E to B_S-E in the selected independent sum, or an empty interval with the indicated endpoint loss. In the nonempty case retain every unselected logical slot on the original **terminal route** at its full price menu, unpacking those into raw terms and actual paid units. Retain the whole exterior raw list and units as well. The residual overpayment (unit count minus remaining raw term count) is at most V_S+zeta. All these choices now give actual closed cycles by the exterior condition.

On the original support the selected maxima can occur along one physical passage through X simultaneously with full interiors available for the omitted terms and exterior. It has at least the order required by the [donor support inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/donor_trim.md#a-version-independent-of-slot-boundaries). Consequently (3) of the unrestricted tile theorem transfers as

    B_S/2 <= B_S-R_d D_S
           <= (R_d-1)(V_S+zeta)+(R_d+1)E(H)+3a.         (1)

If the selected interval is empty, B_S-D_S<2E and the same weaker upper bound follows without constructing a comparison. The selected block has high ratio by construction, yielding the left inequality. No omitted raw menu was paid by its signed excess.

Here is the arithmetic with the extra exterior bill. Put T'=ceil(C_1 B) with C_1 a fixed large constant. From (1) and V_S<=r the number of retained blocks in a shell U<b_j<=2U above T' is O((r+zeta)/U+L). Summing its logical spans (each <=B) over these doubling shells gives

    Y:=sum_{b_j>T'} s_j <= C_2((r+zeta)/C_1+B L^2).

For the other blocks V_S=W+Y and r-W-Y<=B_S. Their H may be taken <=T', truncated at P. The endpoint bill is O(C_1 B L), so (1) gives

    r<= (2R_d-1)(W+Y)+2(R_d-1)zeta+O(C_1 B L).

Choose C_1 once so that C_2(2R_d-1)/C_1<=1/2, and absorb r. Thus

    r <= C_3 (zeta+v+sum z_i+B L^2).                  (2)

This is the unrestricted tile cut on genuinely enclosed open terminal routes. It is not a cycle test on an arbitrary open path.

## 3. All logical paths in an enclosed opening

For a terminal route P_0, any chord or off-P_0 component has contact span at most M in logical steps: link its extreme contacts through its open interior and close along P_0 to get a simple opened cycle. If it has only one contact it satisfies the same bound. Partition P_0 into consecutive nonoverlapping arcs of length at most B. For each include all chords and off-path components whose contacts belong to that arc, breaking ties at shared arc ends. The pieces have private interiors and cover the whole route. Every discarded incidence on the path is at most M positions from an arc break. All internal off-path stars of retained pieces are full, except the charged marker ends already on P_0. Hence

    v=0, sum z_i <= 2(M+1)ceil(r/B)

(with a harmless larger constant for endpoint marks). Use B=ceil(C_4(M+1)) with C_4 sufficiently larger than the constant in (2). The part proportional to r/B is absorbed. In particular when zeta<=M+1,

    r=O(M L^2).                                        (3)

For an arbitrary logical path in a rigid opening, restore its marker only for the [Locke covering theorem, in the path-price argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/path_price_cut.md#other-paths). Ten simple cycles in the completed 3-connected graph cover each path edge at least four times. A cycle avoiding the marker has logical length at most M. A cycle using it has its terminal-route remainder of length O(M L^2) by (3). Counting the covered logical edges proves the same O(M L^2) bound for arbitrary paths. The parallel dipole has only one logical edge on a simple path. The marker is never assigned a physical price or treated as a dyadic-free exterior.

Thus, with Mabel's polynomial pricing result, every logical path in a properly enclosed opening has length O(M log^2(2M)). This holds without the original W-root assumption in path-price cut. In a hypothetical actual bivalent minimum every root of the real ring has the enclosure above; all proper descendants also have it. For an arbitrary isolated ordinary root lacking an actual return we do not claim (3) by this proof.

## 4. Trim on raw terms, including the cost of bounded raw prices

On one physical enclosed route or actual logical circuit expose all ordinary raw terms A_i and all fixed units u. Let k be the raw count and omega=u-k. The closed menu is the independent sum of the charged menus X_i=1+A_i, translated by omega. Every price in it is a genuine cycle length at least three, so every consecutive interval in it has upper minus twice lower at most -3. Its charge satisfies omega<=r+zeta for the route (<=r for an ordinary circuit).

### High-ratio raw terms

Use [physical detour divergence](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/physical_detour_diverges.md) at a fixed epsilon depending on R_d. There is an absolute H_0 sufficiently large that every raw term of maximum p_i>H_0 has p_i>=2R_d d_i and p_i>=4(R_d-1). This is on each true ordinary body, not on a whole composite slot. Terms with smaller maxima need not have this ratio. The ordinary margin is p_i-2d_i>=1+gamma p_i and its integer consequence >=2.

For any subset S of the large terms with maxima <=H, use endpoint loss E(H) on their raw sum. Omit precisely these terms from the exterior raw count; the physical units u remain. Thus the new residual charge is at most omega_++|S|, where omega_+=max(0,omega). The donor support order holds by retaining all other full raw bodies and taking the selected real maximum along the cycle. The donor comparison yields

    sum_S(p_i-R_d d_i)
       <= (R_d-1)(omega_++|S|)+(R_d+1)E(H)+3a.

The left side is at least half sum_S p_i. By H_0>=4(R_d-1), the term in |S| is at most a quarter of that price sum. Therefore

    sum_S p_i <= C_5(omega_++E(H)+1).                 (4)

This proof does not treat one slot with many raw terms as one high-ratio term. The raw appearances really are independent and the unit count pays identifications correctly.

Take T=max(1,floor((omega_++1)/L)). If T>=H_0, the large terms with p_i<=T have total O(omega_++1) by (4), since E(T)=O(omega_++1); otherwise this range is empty. Above T use successive doubling shells until P. In each shell U<p_i<=2U the number of large terms is O((omega_++1)/U+L)=O(L), and there are O(L) shells. Thus, omitting O(L^2) largest high-ratio raw occurrences, all remaining such raw maxima have total O(omega_++1).

### Low-price raw terms and the exact remaining charge

Let S now be *all* small raw terms (p_i<=H_0), and P_s their summed maxima. Their charged sum has an interval with total endpoint loss at most the absolute constant E_0=E(H_0). Its width is at least P_s/2-E_0, and its signed excess is at least gamma P_s-2E_0. Write G_0 for the maximum consecutive gap of all omitted large menus, or 1 if there are none. If the reserved interval's actual width is >=G_0-1, add each whole omitted menu by overlapping or abutting integer translates. Since every omitted raw charged excess at its full extrema is >=gamma p_i, the resulting cycle interval has signed excess at least

    gamma sum_i p_i -omega-2E_0.

Dyadic avoidance therefore implies

    gamma sum_i p_i <= omega+2E_0-3.                  (5)

In the other case the obstruction is an **actual consecutive gap** G_0>width+1 in one omitted raw menu. This simple distinction has two uses.

First, all raw menu gaps in the considered derivations are at most K without any V assumption. This is the [route switching observation](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima) independent of V: connect routes by replacing logical arcs of single opened circuits, whose true minimum sums are <=K; independently vary each raw choice through its own gap bound by induction down the genuine derivation. The connected chain of integer moves of size <=K forces every consecutive gap in the full menu to be at most K. This argument applies at a root too and never traverses its marker. Thus either (5) holds, or P_s/2-E_0<K, giving in both cases

    P_s=O(K+omega_++1).                               (6)

Second, if P_s exceeds a sufficiently large constant multiple of omega_++1 (absorbing E_0 and the fixed donor constants), then (5) is impossible and an actual omitted raw gap is at least P_s/2-E_0+1. Choose the constant also large enough that this gap exceeds the entire O(omega_++1) bill of nonexceptional large terms in (4). The gap must belong to one of the O(L^2) exceptional large raw occurrences. For P_s>=4E_0 this gap is at least P_s/4. This explicitly localizes the obstruction to replacing K in (6) by the logical route bill: it needs a **large genuine gap in a small exceptional list**, not merely some unspecified negative interval contribution. We do not infer that those raw menus are all sparse or that their gap is comparable to their own maximum.

## 5. Consequences of the raw ledger for enclosed openings

For a genuine terminal route or an opened circuit of logical length r, mark the logical slots on that route containing the exceptional O(L^2) raw occurrences from (4), ignoring any exceptions in the exterior. At most O(L^2) slots on the route are marked. The sum of true maxima of the remaining route slots is at most r+2 times the sum of their remaining raw maxima: their unit count is no greater than the number of raw terms plus the logical length, and raw maxima are positive integers. By (4),(6) it is

    O(r+zeta+K+1).

Use (3) and the same ten-cycle cover in R0. Mark every slot exceptional in any of those at most ten actual cycle/terminal-route tests. All unmarked path edges are covered by tests with retained full maxima and nonnegative costs. Hence for **any simple logical path** in the enclosed opening,

    outside O(L^2) marked slots, sum full prices = O(M L^2+K),
    # slots with true maximum >J = O(L^2+(M L^2+K)/J).             (7)

The K term is essential in this derivation. It is absent in the earlier V-root trimming bound and cannot simply be dropped by quoting polynomial pricing. The new statement is unconditional in V/W and quantitative in the unresolved true-minimum parameter.

For example apply the [weighted return cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/weighted_return_cut.md#finite-statement) to a union of q disjoint actual base paths. Subdivide each slot of maximum >J once, mark its midpoint, and use (7) (allow two extra marked midpoints at the path ends). A vertex cut of size

    O(q (L^2+(M L^2+K)/J)^2)                           (8)

clears all such midpoints from the return core. Replace a removed midpoint by either of its original ends, as in path-price cut; no surviving private route can use that heavy edge, since it would have traversed its surviving midpoint before suppression. Thus (8) is a literal cut in the logical graph. With polynomial prices L=O(log M), choosing J=ceil((M L^2+K)L^a/sqrt(M)) clears those prices at cost O(q M/L^{2a}) for any fixed a>0 and sufficiently large M. It supplies a growing return-core cutoff even when K is not assumed linear in M. It is not an absolute price cap and may be much larger than the V-case cutoff.

## 6. Improvement to the entire genuine-defect ring order ledger

Recall [Pass 470](Pass-470.md#4-from-all-internal-circuit-prices-to-an-actual-order-ceiling-on-this-branch). For each actual root block of the H-q chain, or of the triangle-deleted chain, use its real exterior as in Section 1. All its actual terminal routes satisfy (7) with the common M,K,R over the family of their derivations. Each individual slot of an opened atom is on an actual opened circuit (including each side of a dipole), so its true maximum is at most R. Consequently, restoring the O(L^2) exceptional slots gives the improved root maximum bound

    p_i <= C_6(R L^2+K+M L^2) <= C_7 R L^2,             (9)

since R>=K and R>=M. The bound holds for arbitrary root spectra and any actual path realizing their maxima. The old comparison via shortest unweighted reference routes had p_i<=floor(M/2)R; (9) saves a factor about M/L^2 at large M.

In the actual ring all root block menus are independent. Apply the explicit endpoint-loss theorem to all of them, using (9). Equation (5) of Pass 470 then bounds sum_i p_i by O(R L^3); the physical count k of nonbridge blocks is at most this sum. Every block is of order <=2*3^R by its actual internal physical circumference <=R and the previously proved marked component peeling/treedepth bound. Thus in the selected genuine-defect minimum

    N <= 3+O(R L^3)*3^R.                              (10)

All original joins and identifications are respected; overcounting identified ports only increases the upper estimate. The price bound R<= (2M)^C is now a written result independent of V/W, from Mabel's polynomial-price proof. Equation (10) still needs an independent bound on M to provide a numerical counterexample ceiling. It does not address the separate cubic zero-defect branch by pretending it is an ordinary body strictly below N.

## 7. New unrestricted projection bound for expensive private ears

This is a second consequence, not requiring (3) or the K-dependent trim. In the setting of [weak bins](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/weak_bins.md), let t be the number of vertex-disjoint logical bin paths and take a simple graph of ear connections between them. Each ear is a logical path joining its prescribed bins, with private supports including its tips, open interior off the bins. B>=1 bounds the logical length of every bin and ear. Every projected simple cycle lifts via the bin subpaths between its two incident tips, to one actual simple logical circuit; genuine slot choices remain independent. Let D_bin be the sum of true minimum costs of the whole bin paths. Suppose all physical ear maxima are <=P. Then for H>=C_8 B with a sufficiently large absolute C_8,

    # ears of true maximum >=H
                       = O(t log^2(2P)+D_bin/H).                 (11)

If the disjoint bins are arcs of one real logical cycle, D_bin<=K for the true circuit minimum K. There is **no V or W** assumption on any slot or on the whole ear. The graph of connections must be simple as in weak bins; no assertion here bounds parallel ear multiplicity.

### High-ratio ears

Write p,d for the extremal true prices of an ear, and unpack its actual raw terms and unit costs u. If its logical length is <=B, then u<=k+B, with k its raw count. In particular p<=B+2 sum_raw p_i. Every expensive ear with p>=2B contains a nonbare slot. It has a unit pair, and by independent integer addition of the signed raw menus,

    |3A-A|-1 >= sum_raw (|3A_i-A_i|-1)
             >= sum_raw p_i/(200000 ell(p))
             >= p/(800000 ell(p)),   ell(p)=1+ceil(log_2(p+1)).

Here A is the full true path menu; translations by fixed unit cost do not change signed-set cardinality. The [explicit interval-loss proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) uses exactly a unit pair and such a fixed signed-count bound in its packet calculation (the harmless +11 in the raw bound is absorbed using the unit pair). Enlarging its absolute packet constants to accommodate 800000 instead of 100000 gives total endpoint loss O(U log(2U)) for independent menus of this type with maxima at most U. No comparison on the deficient entire ear is needed for this arithmetic application.

For expensive ears with p>=2R_d d, retain just one shell U<=p<2U, U>=H/2. In a q-edge simple cycle of their projected graph, the omitted raw bin turns cost at most qB units over their raw term count. Each of the q ear menus is actually independent on the lifted circuit. Apply the donor inequality to the combined endpoint interval of their full menus, keeping all omitted bin raw terms untouched. The same support order works: choose all ear maxima and retain the entire omitted bin bodies. It gives

    q U/2 <= sum(p-R_d d) <= (R_d-1)qB+O(U log(2U))+3a.

If the endpoint interval is empty the same upper bound follows from its total width being below twice the endpoint loss. Choose C_8 large enough to absorb the qB term. All simple projected cycles in this shell thus have length O(log(2U)). Any subgraph of this simple projection has a vertex of degree at most its circumference (or at most one if a forest), by taking the end of a longest simple path and closing a cycle using its farthest neighbor. Thus the shell has O(t log(2U)) total edges. Summing over the dyadic shells to P gives O(t log^2(2P)) high-ratio ears. A projected graph that is itself a forest already meets the bound. This argument does not require a balanced subdivision with large branch length, so the interval-loss constant does not have to be paid once per individual ear.

### Expensive ears of bounded ratio

If p<2R_d d, use the same bounded-ratio raw split as [logical heavy order](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess), but for a whole logical path. Choose a fixed large Q_0 compared with R_d/gamma. Call a raw term small-ratio if p_i<=Q_0 d_i; all such individual maxima are bounded by a fixed constant by physical detour divergence. Let P_s be their summed maxima. The count and sum of minima of the other terms are each <=p/Q_0. Hence

    p/(2R_d)< d<=B+2P_s+2p/Q_0.

For p>=C_8 B and Q_0 sufficiently large this gives P_s>=p/(8R_d). Activate all small-ratio terms at once by the endpoint-loss bound at their fixed constant maximum, and keep the others at their actual minima. The signed excess of the resulting consecutive ear interval is at least

    gamma P_s - B - 2p/Q_0 - O(1).

The term B pays logical steps including leads; the count of small-ratio terms is canceled by their raw +1 margin, and each omitted high-ratio term's minimum and count cost at most p/Q_0. Taking Q_0 and C_8 sufficiently large, this is >= beta p for some fixed beta>0 (for example beta=gamma/(16R_d) after enlarging the constants). This is a genuine interval in the complete ear menu. Nothing is asserted about signed excess on an isolated expensive high-ratio raw.

Measure positions of the tips on each bin by the true minimum price accumulated along that bin. Split into groups starting with the first uncovered tip and keeping all following tips at distance <beta H/2 in that coordinate. Repeat. There are at most t+2D_bin/(beta H) groups. Use the subpath between each group's first and last tip as its new bin. These are disjoint; a single huge price jump costs only a new group and no lost ear. The refined projection remains simple, since there was at most one ear joining each old bin pair.

A q-edge cycle of the refined projection of expensive low-ratio ears would lift to an actual circuit. Put every one of its ears on the available positive-excess interval and each bin turn at its true fixed minimum. The total interval excess is at least q beta H - q beta H/2>0. It contains a dyadic, contradicting simplicity and dyadic avoidance of the actual circuit. Hence this refined projection is a forest and has O(t+D_bin/H) such edges. Combining with the high-ratio count proves (11).

This removes the raw V/W hypothesis for a specific **high true price** part of the adjustable projection argument; low-price adjustable ears are not counted by (11). For applications choosing a scale H above the bin minimum bill per bin, the number of expensive ears is only polylogarithmic per bin even with arbitrary raw gaps. The support condition is the same private-ear requirement as weak bins, not a claim of obtaining such ears at every high-degree site.

## 8. New finite lower screen, separately checked

Mabel's [extended ledger](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/paid_extended.txt) closes every physical circumference row 33 through 39. The paired earlier [ledger](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/paid_side_search.txt) covers all other non-power circumferences 3 through 31. Circumference 4,8,16,32 itself supplies a forbidden cycle. This covers the actual class of minimum degree at least two, at most two bivalent vertices, and **no order or degree limit** in the mathematical statement, under the cited search/profile arguments. It is not a lower bound on the largest possible circumference of a counterexample: it excludes the small ones. The latest row 39 records 433,631,461 visits, 27,876,807 tasks issued and completed per Mabel, and no diagnostic failure. We independently replayed the row coverage, child-count identity, data-range, and status arithmetic over the recorded ledgers at this commit. There are 33 nonpower rows, 1,424,891,281 total recursive visits and 8,462,693,254 price rows. The independent arithmetic is not a second large physical enumeration. The structural search assumptions remain those stated in [paid extended](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/paid_extended.md). No conclusion about the running 40 row is made.

## 9. Finite audit refinement of the earlier far-rail prefix transfer

A separate local audit of [Pass 472's addendum](Pass-472-Addendum.md) confirms the first-foreign-rail re-pairing count and gives explicit finite bounds, still under the inherited 7t circumference and separated-rail inputs. With depth r>=1 and s=floor(t/r), u=floor(7t/r)+2, at least k/12 of k disjoint marked I-paths survive red/blue owner coloring and blue-rail pairing as r-long ears with private third paths (1/4 then 1/3). At most s stabbing positions cover the closed ear spans. For a monotone list of h rungs in a class, the third-path attachments to the first and last rungs allow either endpoint half-rung, so every one of the h-2 middle rungs is used without parity loss. Hence h<=u; Erdős–Szekeres bounds each class by u^2+1 including a possible tip at the stabbing point. The marked-path packing is at most 12s(u^2+1), and the cited Kakimura–Kawarabayashi–Marx Theorem 2.1 gives a transversal Z of size at most 24s(u^2+1). If C bounds distinct possible targets, m>=2|Z|+C+6 initial common-target arms ensures two survive in the same I−Z gap, after cut hits, at most four marked-end losses, and at most C maximal-matching losses. The restored piece has at most |Z|+C+1 damaged sites. This is an explicit finite ledger for the local transfer, not an effective global J or M cutoff. The cited detour and separated-rail inputs still require their original hypotheses.

[Controls](Pass-473-controls.js) test the independent endpoint-loss/large-gap alternative on synthetic additive menus, tile contact charging, shell threshold arithmetic, refined-bin and positive projected interval arithmetic, and the published finite ledger data without executing downloaded repository programs. [Receipt](Pass-473-controls.txt). These are finite arithmetic and combinatorial checks, not formal certification of the donor or weighted-price proof. No absolute logical M ceiling, unrestricted solution or new Lean closure is claimed.
