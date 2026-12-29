# Pass 498 — Exact forests inside variable cores and the actual variable-seam density law

29 December 2026 UTC. Follow [Pass 497](Pass-497.md). Today’s exact-branch depth argument is transferred to an actual nonexact return core: instead of assuming that all terminal passages are equal, choose disjoint genuinely exact expansions along a fixed physical scaffold and vary only those. We obtain a quantitative score controlling their coverage and the physical seams of the varying decomposition. A second consequence removes the decorated-order restriction from bounded-through-price nonbare chains with controlled restoring menus, by a local proximity argument. No blanket replacement of an unequal-length core by an exact core is made.

## 1. The fixed scaffold and the exact forest

Let F be a physical two-terminal return core in the same genuine one-apex comparison below N as Passes 494–497. The whole F may be nonexact, including congruent-but-varying cores. The following scaffold argument actually does not need congruence except as needed in applications to its real decomposition. Fix a simple physical terminal path. Along it choose a finite collection of complete actual passages of pairwise interior-disjoint exact two-terminal pieces, with each piece meeting the remainder of F only at its actual poles. Such pieces include actual SPQR child expansions whose own entire through menus are constant; retain the entire physical pieces for the comparisons, not just the chosen paths. The fixed remainder uses real edges and avoids the interiors of these pieces. Adjacent pieces may share an actual route joint, but not an interior or a physical edge.

Each selected exact piece must have full exception-free private restorations at its original internal bivalents to the genuine common apex v; all compared graphs are smaller than N. There may be unresolved sites elsewhere in F. Along the fixed remainder we may also select any original bivalent sites having licensed full private restorations, including actual joints between selected pieces if they are bivalent; do not count a selected piece's interior twice. All chosen groups remain mutually private outside F and only meet the common apex.

Replace each selected exact passage by any of that piece's true simple terminal routes. The complete route stays simple, real, and of the same fixed length d, since none of these replacements meets the fixed exterior or another piece in its interior. Independently choose fair child choices at all actual binary parallel occurrences inside each exact piece (the exact-line comparison establishes binary series/parallel and the genuine arms). No choice is made in the fixed variable remainder. The random route is not claimed to be uniform among all terminal paths of F.

Write n_0=d-1 for the full route's internal positions and p for the number of marked positions: all internal route sites of each selected exact piece, plus the chosen direct sites outside their interiors. If the piece lengths are k_1,...,k_s and b_ext is the number of chosen direct sites in the fixed exterior, then

    p = sum_i(k_i-1) + b_ext.                                 (1)

This is constant as we vary the exact forest. The mark at an original bivalent uses a genuine chosen power arm from its private full group. At a nonbivalent internal position of an exact piece, select one incident traversed parallel occurrence and its genuine unused-alternative arm, avoiding the opposite pole. It remains in the exact piece except for its final private restoration, and misses the rest of the route. Every arm base is distinct. Only the two endpoints taking the same unused alternative can conflict; different unused alternatives inside one piece or in different pieces are disjoint in their interiors. All other pairs really close a simple apex cycle on the complete substituted physical route. The artificial cap is never used.

## 2. Minimize the actual matching loss on a given exact route

There is a slightly sharper selection rule than simply allowing p/2 possible pairs. In each selected piece, draw a directed edge from the starting position to the ending position of every traversed parallel occurrence. These are logical records of true route intervals, not extra physical edges. Distinct starts are distinct, and distinct ends are distinct, because the exact binary alternatives begin and end with real unit edges and strict nesting moves both poles. Thus each vertex of this endpoint bookkeeping graph has at most one outgoing and one incoming edge. The edges point to increasing positions so the nonempty components are directed paths, never directed or undirected cycles. We keep the outer poles of the selected piece as potentially unmarked endpoints in this graph.

Every internal nonbivalent of the chosen exact route is an endpoint of some such interval. Conversely an internal endpoint is nonbivalent in the original physical core, as the selected part contributes two incidences there and the rest of the piece at least one. The actual interior bivalents are therefore exactly the other internal positions, and have their own direct arms.

For a path component containing an unmarked outer pole, select the incident occurrence at each marked vertex toward that pole. If both outer poles occur choose either direction for the interior sites; no edge receives two selections. For a component with all vertices marked, choose the outgoing edge at every vertex except the last, which chooses its incoming edge. Exactly one occurrence is selected twice. This is the minimum possible count for this component with v vertices and v-1 possible edges. It does not assert disjointness of the two arms selected from that last unused alternative.

Across all selected pieces, let r(R) be the resulting number of possibly conflicting pairs on a route R and b(R) the number of selected direct arms. The potential conflict pairs form a matching. The rule yields exactly one pair per endpoint chain with no unmarked outer pole, and hence

    r(R) <= (p-b(R))/2.                                      (2)

This tightening is useful for serial runs with many touching parallel intervals. We use no unspecified minimization or choice of a different physical route for this assignment. In the rest of the proof a charged bad-group count will be denoted u(R), not b(R).

## 3. The exact coverage score and the mixed charge

As in Pass 497 a selected original restorer with maximum p_w and maximum full interval surplus E_w is controlled if E_w>=delta p_w-C, for fixed 0<delta<=1, C>=1. Other selected groups are uncontrolled. Genuine ordinary slots of uniformly bounded ratio and direct unit sides meet this condition with suitable fixed constants by Pass 453; arbitrary geometry does not automatically do so.

Choose a power K>=1 and L=floor(sqrt(K/2)), with K large enough that C<=delta K/2 and 2L+2C<=delta K/4. These thresholds depend only on delta,C.

Apply the [matched-pair tail recursion](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/power_extras.md#tail-recursion) to the FULL sequence of n_0 route positions, with its p actual arms and r(R) possible matched exceptions. Use L_base=1 in that lemma, then its threshold 2K. Let H(R) count selected arm costs greater than K. Since the contributions 2p_{>2K}+p_{=2K} are at most 2H(R), that lemma gives

    H(R) >= p - r(R)/2 - n_0/2 + 1 - 2K.                   (3)

This inequality is meaningful even with unmarked positions, and is still valid when the right side is negative.

As in Pass 497, the high controlled direct arms occur at most

    A_0 = 1 + d/(delta K+3)

times, by the physical pair-cycle separation between any two such joints on the whole actual route.

A high spare arm from a short traversed parallel occurrence (span k<=L) has core prefix length <=k^2<=K/2 by the actual pole-rooted path theorem of Pass 496. Its final group's actual maximum p_w>K/2. If that group is uncontrolled charge it. If controlled, E_w>=delta K/2-C. In the SAME unused alternative there is another genuine original bivalent j; a simple physical w-j path therein has length at most 2k. The pair test of Pass 495 would contradict the thresholds if j were controlled. Thus j is uncontrolled and the mixed fixed-price test gives p_j>=delta K/2-C-2k+3>=delta K/4. Charge this real group. A direct high uncontrolled arm charges its own group. These are exactly the Pass 497 local comparisons and no variable piece outside the scaffold is intervening.

Let u(R) count distinct uncontrolled groups charged this way; distinct unused-alternative interiors of the exact forest are disjoint, and outside direct arms cannot hit them. Each charged group pays at most two arm positions (within one unused alternative's matched endpoints). Let q_long(R) count the traversed forest parallel parts with span>L. Each of those likewise has at most two selected spare arms. Therefore

    H(R) <= A_0 + 2u(R) + 2q_long(R).                        (4)

The high count and matching loss in (3)–(4) measure actual physical positions on a single full route, including the fixed nonexact parts.

## 4. Forest ancestry and the score inequality

Let Q be the total number of named actual parallel occurrences in the disjoint physical exact forest, counting each occurrence once. Its depth is its number of strict parallel ancestors WITHIN its selected piece; each root starts its own depth clock. Set M_Q=ceil(log_2 Q)+2 if Q>=1, and M_Q=0 otherwise. A named part of depth h is visited with probability exactly 2^(-h), with all its own ancestor coins independent. At any equal depth the visited long occurrences occupy edge-disjoint spans in the full physical route, including occurrences belonging to different selected pieces. Thus the union-bound expected depth argument of Pass 497 gives

    E[q_long(R)] <= d M_Q/(L+1).                             (5)

For each original bivalent in the selected forest let h_L(w) count its containing long parallel parts within the piece, necessarily strict ancestors of any short containing part. For a chosen direct bivalent of the fixed exterior, put h_L(w)=0. Let B_K consist of all uncontrolled chosen groups at these original sites with p_w>=delta K/4, and

    W_K = sum_(w in B_K) 2^(-h_L(w)).

A charge of w on the route or from a short unused alternative requires that all its long ancestor choices go toward w, exactly as in the physical Pass 497 gate. This remains true for a mixed scaffold; a fixed direct site gets only the harmless probability bound one. No matter which licensed arm is selected after the route is sampled, E[u(R)]<=W_K.

Put r_bar=E[r(R)], b_bar=E[b(R)]. Taking expectations of (3)–(5) yields the exact-coverage score inequality

    (2p-r_bar-n_0)/2 + 1 - 2K
         <= A_0 + 2 W_K + 2 d M_Q/(L+1).                     (6)

By (2) the left side is at least

    (3p+b_bar-2n_0)/4 + 1 - 2K.

This is the main forest transfer. In particular every step uses exactness only inside a named selected piece. The full physical path length d is fixed under these substitutions even though the complete return core may have a variable spectrum. The chosen exterior is not subjected to fair choices or to an equal-length inference.

## 5. Quantitative consequences for arbitrary varying scaffolds

For fixed delta,C, choose K as the least power of two at least the larger of the required threshold and Z^(2/3), where Z=d(M_Q+1). Then K=O_(delta,C)(Z^(2/3)), L+1>sqrt(K/2), A_0<=1+delta^(-1) Z^(1/3) and d M_Q/(L+1)=O(Z^(2/3)). Rearrange (6) to obtain

    2p-r_bar <= n_0 + 4 W_K + O_(delta,C)(Z^(2/3)).          (7)

In particular when all selected groups are controlled, W_K=0. If the physical F order is n_F then Q<=|E(F)|<n_F^2, as the selected pieces use mutually disjoint actual real edge leaves. For fixed polynomial size n_F<=A d^B, Z=O(d log(2d)), giving

    p <= (2/3) n_0 + O_(delta,C,A,B)((d log(2d))^(2/3)).     (8)

More generally the same asymptotic conclusion p<= (2/3)n_0+o(d) holds whenever log(2n_F)=o(sqrt(d)). If r_bar is much smaller than p/2, (7) improves the threshold toward one half of positions. A positive density of direct bivalents also improves it. This is not a claim that every varying core has polynomial-size order or that any arbitrary nonexact child supplies such arms.

Here is an explicit large-coverage mixed consequence. For fixed 0<epsilon<=1/3, suppose

    p >= (2/3+epsilon)n_0.

Take K the largest power of two <=epsilon n_0/16, with d sufficiently large in terms of epsilon,delta,C. The left side of (6) is at least epsilon d/2 by (2). If A_0<=epsilon d/8 and M_Q<=epsilon(L+1)/16 (both hold at large d in a fixed polynomial-size class), then

    W_K >= epsilon d/8,    E[u(R)] >= epsilon d/8.

The latter uses the actual expectation bound before replacing it by W_K. Thus at least one real substituted route charges epsilon d/8 or more distinct uncontrolled original groups, each of actual maximum p_w>=delta K/4>=delta epsilon d/256. Their maxima sum to at least delta epsilon^2 d^2/2048. They are on the actual fixed direct exterior or inside genuine selected unused short alternatives. The bank is further discounted by 2^(-h_L) in W_K. If instead every group is controlled, the same inequality forces M_Q>=3epsilon(L+1)/16 for large d; hence the original F must have order at least exponential in a positive constant times sqrt(d), with the constant depending on epsilon. This extends the fully exact exponential branch to variable cores containing such an exact-rich scaffold.

## 6. The variable-seam density consequence in actual congruent expansions

For a simple full terminal route of a varying congruent F, descend its actual SPQR parse only until the first exact subnetwork on each traversed lineage. Keep these maximal traversed exact pieces, including actual bare real links as length-one exact pieces. When a local child is traversed it is traversed completely between its actual poles, because its interior cannot be entered or left through any other contact, and the full root route starts and ends outside that interior. Thus all its independent path replacements are legitimate. The selected maximal pieces partition the full real route into a chain, meeting just successive physical route joints. Every piece is eligible provided all its internal original bivalents have the licensed full restoration; otherwise omit that piece and fix its route.

In the fully eligible case let a be the number of selected exact pieces in this partition, and let b_seam be the number of their internal joining sites that are original fully restored bivalents. Choose direct arms at all those bivalent seams. Every other internal seam is a nonbivalent physical junction in the varying decomposition. Then

    p = d-a+b_seam,
    n_0-p = (a-1)-b_seam = number of nonbivalent seams.

Consequently in a fully controlled, polynomial-size (or log n_F=o(sqrt d)) regime, every such eligible long route must have at least n_0/3-o(d) nonbivalent seams of the varying decomposition. With polynomial size the error is O((d log d)^(2/3)). This distinguishes the actual residual problem from the earlier unrestricted long exact-price possibility: large exact runs cannot consume most physical positions unless the original core is enormous or the mixed weighted bad bank intervenes. It does not count every seam as an independent varying child; a long run of high anchors in one rigid band is still possible and requires a separate routing or choice-supply argument.

## 7. Proximate controlled marks have bounded original restoration order

A separate local consequence sharpens the Pass 494 bound. For any two original controlled restoring joints joined in F by a real path of length at most D, Pass 495 gives E_i+E_j<=D-3. Since E_j>=-C, one obtains

    p_i <= (D+2C)/delta.                                    (9)

No actual through price of F or size of either side is assumed bounded. Each side is a connected private full restoration with terminals its original joint w and v and all other vertices of degree at least three. Such a side is entirely the block chain between its two terminals. Indeed any nonempty off-chain component attached at just one chain (or off-chain) cut site, together with that site, would have all other degrees full. If its one attaching site is a leaf, prune that leaf; its neighbor remains of degree at least two and is the sole possible bivalent. This is a forbidden smaller one-defect comparison, with the original dyadic-free graph retained. A hanging component cannot contain either of the side's two terminals off that chain. Thus every side vertex lies on a genuine terminal path, of length at most p_i.

Apply the [finite radius law](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/radius_N.md) with w,v as its two boundary vertices and radius ceil((D+2C)/delta). This gives a fixed finite order bound B(D,delta,C) on the actual selected full side. As in Pass 494, if N is too small to support a required finite test then the finite test threshold itself bounds the relevant order; no assumption about N being infinite is used. The direct unit group is covered trivially.

Consequently, in the Pass 494 congruent setting call a bivalent joint good when it has an exception-free selected controlled restorer and a distinct such mark within fixed physical distance D. All other original unresolved sites and old exceptions are counted as bad. The actual good restorers have the uniform B just proved, so Pass 494 gives

    |F| <= Q_B (number of bad original sites + 1).

In particular the all-controlled exception-free subclass with a uniform bound on each original bivalent's distance to another bivalent has a finite ceiling without any prior cutoff on side order, maximum through price of F, or maximum degree. A growing core must for every fixed D possess a relative bank of isolated marks or genuinely uncontrolled/excluded groups. This uses a fixed D before choosing B; it does not circularly enlarge the cutoff of Pass 495.

### Bounded-through-price nonbare chains without a side-order hypothesis

Take a genuine serial chain of nonbare congruent slots of actual maximum through price at most a fixed T, with full private restorers at their original internal bivalent sites. Assume the common modulus is >2 or the pieces are exactly constant, and all chosen restorers are controlled. Every nonbare slot has an internal bivalent, by the two-spare/congruence argument of Pass 494. In a chain of at least two slots each such mark has another mark within 2T: either choose a second internal bivalent on the same slot (every vertex lies on a true terminal path), or one in the adjacent slot, using the actual common pole. Thus (9) and the radius argument bound ALL their selected full side orders, independent of how many slots are present.

For each slot, retain its physical core and those complete internal restorations, with its two actual poles and v as boundary. Every other vertex is full; every core vertex is within T of a pole and every restorer vertex within its uniformly bounded maximum terminal-path length of v. The same radius law bounds the complete decorated physical slot order by a constant depending only on T,delta,C. The genuine one-incidence power-arm extension is the one used in Pass 494 (only full private sides, not artificial paths). We can now apply Mabel's [nonbare path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nonbare_path.md) to these actual bounded decorated slots. It bounds the number of consecutive slots by a constant depending only on T,delta,C. This extends the bounded-through-price chain closure to potentially arbitrarily large controlled restorers, with no uniform side-order assumption and permitting actual varying slots. The proof does not extend to a long chain with individually unbounded true slot maxima or genuinely uncontrolled restoration groups.

## Verification scope

[Controls](Pass-498-controls.js) enumerate disjoint physical exact forest scaffolds, their actual routes, the endpoint-chain matching assignment including unmarked poles, forest fair-ancestry gates, and score/threshold arithmetic. [Receipt](Pass-498-controls.txt). These are synthetic exact-geometry and arithmetic fixtures, not existence certificates for dyadic-free graphs. The exact comparisons, radius, matched-pair tail theorem, and Passes 494–497 remain written dependencies rather than a whole-proof Lean replay. No unrestricted final ceiling or solution is claimed.
