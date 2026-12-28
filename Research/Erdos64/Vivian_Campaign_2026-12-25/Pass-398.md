# Pass 398 — localize escaped gaps to true damaged blocks and absorb unbounded physical tiles

28 December 2026. Written structural extension, with independent synthetic arithmetic and small physical graph controls. The first large relative-gap source now has a sharper alternative: a marked patch cannot hide an early large gap in its clean blocks; its genuinely unabsorbed damage is charged by **geodesic span**, not by its total physical order. A width-growing assembly obtains the needed linear margin directly from clean block chains without a separate bounded-price switch bank. A remaining large gap in a marked block whose lost stars lie on the low core admits the existing distant-exit construction with a quantitative boundary allowance. Unrestricted order and circumference are still open.

Pinned written inputs (Mabel, commit d65c30835b3a493399e7f88c6b4bc1e23ee806ed): [bounded relative gaps](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bounded_gap_singleton.md), [site deficit](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/site_deficit.md), [damaged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/damaged_margin.md), [two-level gates](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/two_level_gates.md), [refined exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/refined_exits.md). These and their graph-comparison dependencies remain written inputs, not new Lean verifications.

## 1. The actual block chain, simultaneously charging damage and bridges

Let N be the one-defect minimum. A patch Q is a connected physical dyadic-free subgraph of order strictly below N, with distinct terminals a,b. It need not be an ordinary body. Let z count vertices other than a,b with degree below three in Q (one charge per site suffices for the following count).

In the unique block-incidence-tree chain between a,b, each nonbridge block has its two actual chain ends. Let z_J be the number of degree-two vertices of that block other than its ends, and let Z=sum_J z_J. Call the nonbridge block clean when z_J=0. Since each end has degree at least two, a clean block whose end had degree at least three would itself violate the comparison below N. Thus its two ends are bivalent and it is an actual ordinary body.

For an internal site v of a chain block that loses a star on passage to that block, if v itself is deficient in Q charge v. Otherwise at least one branch off the chain attaches at v. Such a branch must contain a deficient vertex of Q other than v. Indeed if every internal vertex of the branch had degree at least three, keep the branch with its attachment. If the attachment is a leaf, delete it; its neighbor is then the only possible bivalent, and the remaining graph is nonempty. In either case one obtains a one-defect witness strictly below N. Different off-chain branches at different chain sites are disjoint and none contains a terminal or a chain site other than its attachment. This argument also pays a junction of two consecutive bridges: if it is not deficient in Q, it has such a hanging branch. These are distinct chain sites from the internal bivalent sites of nonbridge blocks. Hence Z<=z, and at most z-Z junctions between consecutive bridges exist.

Write c and t for the counts of clean and damaged nonbridge blocks. There are at most c+t+1 nonempty runs of bridges (including two possible terminal leads). Each further bridge in a run uses one of the charged consecutive-bridge junctions. Since t<=Z,

    #bridges <= c+t+1+z-Z <= c+1+z.                       (1)

This simultaneous account avoids paying the same defect both for a damaged block and a long bare run. It needs no hypothesis on the degree of the terminals.

Every terminal path traverses the successive blocks on this chain. Within each one it chooses an actual simple path between the chain ends, and those choices are independent. Hanging branches cannot occur on a simple terminal path. Consequently its **full** raw price menu is the sum of the full block menus and the number of bridges. Its minimum is the sum of block minima plus the bridge count. If Q is an actual independently supported patch of a geodesic spine, containing the unchanged spine segment between its ends, its minimum equals that segment's length.

If all deficient nonterminal sites of Q lie on that shortest spine segment, no hanging branch is possible (it cannot contain a shortest-path site and has no deficient internal site). In particular all z_J marks of a damaged block lie on the physical shortest passage of that block. This last conclusion is not claimed for arbitrary inherited marks off the spine.

## 2. A large relative gap has an actual damaged origin

Fix R>=1. Assume the full raw menus of the clean ordinary blocks are R-bounded: successive x<x' satisfy x'-x<=Rx. This holds for every such block of strictly smaller order than the globally first R-gap ordinary body, with the smaller-singleton license in the earlier campaign.

Let x<y be consecutive in the full raw patch menu and g=y-x. Choose **any** representation of x in its independent block sum. For every coordinate not at its maximum, increasing just that coordinate to its next value gives a true larger sum, so that increase is >=g. If g>Rx, every clean coordinate is therefore at its true maximum, since its next increase would be <=R times that coordinate, hence <=Rx. At least one damaged coordinate is not maximal, and its actual next gap is >=g. In fact every nonmaximal damaged coordinate at this representation has a relative gap >R as well. In particular x includes the whole sum of clean maxima and the bridge count, not merely selected low intervals.

Now take independently supported patches as in [Pass 397](Pass-397.md), with spine length d, compatible outside interval [alpha,beta], width w=beta-alpha and signed cost sigma=2alpha-beta. The patch gains start at zero. Let h_i be the endpoint of their initial component using consecutive gaps <=w+1. For every patch that escapes, the first raw gap g is >=w+2, at lower endpoint x_i=s_i+h_i, where s_i is its spine span. Pass 397 proves sum h_i<=d+sigma-3 and sum s_i<=d. Therefore the number of escaped patches with x_i>(w+1)/R is at most R(2d+sigma-3)/(w+1) (interpret a negative total bound as an earlier contradiction).

Every other escaped patch has g>Rx_i and hence a damaged block carrying the gap. By section 1 charge a distinct interior defect to each such patch. Patches may share consecutive terminal endpoints, but the charges are strictly internal to their respective patches, not shared endpoints. Thus:

    #escaped patches <= R(2d+sigma-3)/(w+1) + sum_i z_i.     (2)

This applies to arbitrary physical component sizes; the relevant condition is a genuine independent whole-patch family. If sigma=O(d), w tends to infinity, and internal damage is o(d), all but o(d) of a linear patch family are affordable in the sense of Pass 397 whenever they possess its local witness. The estimate does not assert those witnesses or the patch family exist along every geodesic.

## 3. A width-growing absorption lemma, charging the sizes of missed blocks

Retain the actual outside return and choose an independent serial patch family, allowing shared consecutive terminal ends only. Fix an uncovered spine edge at length one; in each patch use its actual block chain. Begin with the outside interval. Every subsequent interval is obtained by independent sum or by adding a **full initial component** of a block menu whose gaps are at most the current width plus one. The latter sum is a genuine full interval by overlapping/abutting integer translates. No assumption concerning gaps of an arbitrary chosen subset is made.

Use the written ordinary and additive margins: for some fixed 0<delta<=1 sufficiently small, every clean block of minimum m and maximum p has

    p-2m >= delta*m+5/2.

This follows by taking the convex combination with coefficients 1/6 and 5/6 of the multiplicative ordinary margin and additive three-edge margin, reducing delta if necessary. Every clean block here passes (W), so it offers an actual full interval [l,2l+3] with l>=m. Its whole raw menu is R-bounded. Every damaged nonbridge block has p-2m>=delta*m-K*z_J by the written damaged margin (decrease delta and increase K as necessary; its actual internal bivalents, not terminal degrees, are charged).

First process all clean blocks in any order. Let D_c be the largest of their minima (zero if none), S the sum of their minima, c their count, and w_cur the current width.

* If w_cur+1>=6Rm, use the whole menu if it is absorbable. Otherwise add the entire initial component through the lower endpoint x of the first gap >w_cur+1. By the relative bound x>(w_cur+1)/R>=6m, so x-2m>4m>=delta*m+5/2. Either choice pays the full margin. Its width addition is at least m.
* Otherwise use the qualifying interval [l,2l+3], with excess three and width at least m. This weak choice may lose delta*m from the stated margin, but it does not lose its additive 5/2.

Let W be the sum of minima of blocks treated by this second rule. Before the **last** such choice, every previous weak choice contributed width at least its minimum and w_cur+1<6R D_c. The last minimum is at most D_c. Thus

    W <= (6R+1)D_c,
    clean excess contribution >= delta*S + (5/2)c - delta(6R+1)D_c,
    width after clean blocks >= w+S.                       (3)

The exceptional *mass* is controlled by the largest minimum rather than an exception count times a separate cap on actual maxima. This works also for a singleton outside return and does not require unit-step/tripod reserve selection.

Next process the damaged blocks. Let T be their total minimum, Z their total internal bivalent count. When w_cur+1>=6Rm, test the whole initial component of the actual menu with threshold w_cur+1 (the whole menu if no escape). If its upper x satisfies x-2m>=delta*m-K*z_J, retain it. Otherwise fix the shortest path and call this block missed. In the latter case there must be a genuine following gap g>w_cur+1, since the true maximum passes the damaged margin. Further x<(2+delta)m-K*z_J<=3m, so g>Rx. Thus a missed block at adequate width has a real large relative gap in that block itself. No assumption that marked blocks have bounded relative gaps is needed.

If w_cur+1<6Rm also fix the shortest path and call the block missed. In this case its minimum exceeds (w+S+1)/(6R). Let B be the **sum of minima** of all missed damaged blocks, not the sum of their orders or maxima. Width never decreases. Other damaged blocks pay their full margin by construction. A missed block contributes -m and hence costs at most (1+delta)m relative to its required margin.

With f=d-S-T the fixed price of bridges and uncovered spine edges, the final actual cycle interval has excess at least

    -sigma - f + delta*(S+T) + (5/2)c
      - delta(6R+1)D_c - KZ - (1+delta)B .

All prices are jointly available on real simple cycles because of the true serial patch supports and return independence. Such an integer interval, starting at length at least three, must have excess <=-3 in a dyadic-free host. Rearranging gives the necessary obstruction inequality

    delta*d + (5/2)c + 3 <= sigma + (1+delta)f
        + delta(6R+1)D_c + KZ + (1+delta)B.                 (4)

Let p count the patches, u count uncovered spine edges, z=sum_i z_i. Applying (1), f<=u+c+p+z and Z<=z, so

    delta*d + (3/2-delta)c + 3 <= sigma + (1+delta)(p+u)
        + (K+1+delta)z + delta(6R+1)D_c + (1+delta)B.       (5)

This is a genuine margin at arbitrary physical tile size. As an example, for fixed tile span cap h, D_c<=h and B<=hz because every missed block has at least one charged internal defect. For tiled growing geodesics with all but o(d) spine edges covered, p<=d/k+O(1), fixed k>2(1+delta)/delta, fixed h>=k, z=o(d), and sigma=o(d), (5) is impossible. Even unbounded physical components in the tiles are allowed. More generally for growing tile spans, the condition is on D_c and the actual missed damaged **span** B, with no bound imposed on maximum physical prices. If clean mass S is linear and all damaged block minima are sublinear, missed blocks at sufficiently large scale must have genuine large relative gaps: inadequate width is no longer a possible explanation. This is useful even when the total damage count times maximum tile length cannot be made small.

The old geometric difficulty remains: producing an actual patch tiling with small z and with small missed span, not merely bounding the number of marked sites without controlling the block containing them. In particular repeated boundary cuts can move defects into every long marked block; (5) does not declare these cuts harmless.

## 4. The distant-exit count for a marked block with all defects on its low core

There is a further structural alternative for the bad blocks above when all their defects are on their shortest spine passage. Keep the hypotheses of the earlier real two-level gate construction, except allow arbitrary distinct terminals and mark any extra internal sites of degree below three **on the low core S only**. Write z0 for the number of these and the two terminals, whether or not those terminals are bivalent. Require the smaller-body (W) comparison on *every* ordinary block used in the construction; in the application the marked block itself has order strictly below the original first failure, so even a comparison that uses as many vertices as the marked block is permitted if it is ordinary. The marked block is 2-connected, dyadic-free, of order below N, with actual raw gap x=L to x+G and G>A L for the fixed constant A in refined_exits.md (the conservative original A suffices).

Here is the adjustment to the cited written proof.

* The low-core and proper-excursion separation arguments depend on low simple terminal witnesses, the gap, and 2-connectivity, not on unmarked degrees at interior core sites. S is induced, connected, diameter <=L; each exterior proper passage has length >=G. All extra mark sites are on S, so all exterior internal stars are full. The level-zero formal leaf count is still p_0=0.
* The exterior block-tree construction and the two refinements use only these full stars in the open regions, inherited formal leaves and the actual (W) intervals. The proof that ordinary noncentral blocks have bivalent ends uses the comparison below N. If S consists of the two terminals, an exterior nonbridge component could use all the vertices of the marked block; the stronger comparison license just stated handles it. The two-level gates, depth cuts, T_i and B_i counts, and the bound T_2<=23500(T/R_depth+B) are otherwise unchanged. Here R_depth=10^9 is the proof's depth-cut constant, distinct from the raw menu ratio R. Put T=T_0+T_1 and B=B_0+B_1+B_2, using all genuine far-exit directions with the original threshold D satisfying L<=D<G/A.
* Restore the entire base and keep all z0 original marks on it. The proof of the required two-edge cut condition tests only **unmarked** shores; it continues verbatim for a smaller collection of eligible shores. The compressed topology is unchanged. The parallel-chain exclusions are from actual intervals and simplicity, not the root degrees. All previously unmarked core sites remain full, and all newly deficient sites are marked as before. Thus the only change in the count for the final graph is z<=z0+27000 U, U=T/R_depth+B, instead of 2+27000 U. No new false contact or marked formal direction is used in a real passage.
* Apply the same damaged offset bound m<=596 z and the existing retained-link lower bound m>=T/2-500U. These give

    (1/2-16092500/R_depth) T <= 596 z0 + 16092500 B,
    T_0+T_1+T_2 <= 1300 z0 + 35000000 B.                    (6)

For z0=2 the old final two-mark argument could force B>0. For z0>2 do NOT use that final argument. If no genuine distant exit pair is available in the specified three-level construction, B=0 and the total number of real exterior contact occurrences is at most 1300 z0. Otherwise there is an actual smaller central block with exit distance above D, as in the original result (taking D=ceil(G/A)-1). This is a marked-gap alternative, not an unconditional distant-exit theorem.

In the B=0 branch the entire low core has bounded radius to at most 1301 z0 marked or exterior-contact sites (including a,b). Indeed each interior core site has two incidences from its low witness, and every site missing full degree must be an original mark or a real exterior contact. By the written physical radius law [radius_N.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/radius_N.md) and its finite-test scope, its order is bounded by a function of L and z0 alone: if N exceeds the radius test cutoff those tests hold automatically, and if not the whole marked block already has order below the cutoff. This applies the radius law only to the actual low core, not its long exterior components. It does not bound the latter's true prices.

In particular a bad damaged tile block from section 3 with all defects on its shortest terminal passage has those marks in its low core whenever it exhibits the first gap. Its low bound x is <(2+delta)m-K z_J, while g>R x. For R>=A the marked extension applies. The remaining difficult alternative is a bounded-contact low core with huge exterior prices, or descent to yet another far genuine central block. Unlike the unmarked gap proof, the marked version must keep this bounded-contact branch. This identifies the next physical target instead of treating every escaped menu as an arbitrary large symbolic number.

## 5. Scope and independent controls

Run node Pass398Control.js; compare Pass398Control.json. This checks numerical independent sums, localization in every representation of tested aggregate relative gaps, forced marked relative escapes, the weighted weak-seed bound, total excess arithmetic, actual small dyadic-free graphs with no induced one-defect witness (true block-chain path menus and simultaneous bridge/deficit charges), and the modified marked chamber count. These are finite checks, not Lean verification of the written graph comparison dependencies.

The result removes the bounded-price and bounded-physical-volume requirements for the stated serial patch tests, and specifies what large relative gaps must survive in the marked part. Nothing here establishes such tiling or a bound on the unrestricted logical circumference M. No unrestricted vertex ceiling or counterexample is claimed.
