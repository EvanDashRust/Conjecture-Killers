# Pass 313 — Repair the logical ambient locally; scale separation at adjacent tags

28 December 2026 UTC. **Conditional quantitative reduction of the all-diverging W1 cycle from Passes 311–312.** A bounded repair of the logical host allows the existing ordinary gap and short-return theorems to be used directly on two locally folded successful sides, not only on two records with private starts on the old distinguished longest path. This gives a power-saving restriction on each large slot and the price gaps of the larger side, a cheaper physical return at the same scale, and polynomial scale separation for interval-rich tags. We also give a full-cycle arithmetic control for why these gains alone do not prove a dyadic in the remaining tag cycle. No unrestricted numerical jaw changes.

## 1. A damaged logical host may be repaired without adding physical edges

Here is the finite graph observation. Let H be a finite simple 3-connected graph. Form a simple retained logical graph X by discarding sites and edges and possibly identifying some distinguished terminal sites to a single site. Interior retained sites are original sites and remain distinct. All identified sites and all sites incident to a modified/missing edge or a deleted or identified neighbor go into a distinguished set S. Thus for every x outside S, its original H neighbors and all original incidences are retained in X, unchanged (and distinct). Extra retained sites may be marked in S too. Every retained site, including an identified terminal, represents at least one original host site. Assume |V(X)|≥4. Enlarge S to at least three sites if necessary. Add to X the missing edges of the clique on S, defining a **new logical host** H'.

Then H' is simple and 3-connected. To check this, delete any U of size at most two. Every component of X−U meets S−U. Otherwise its nonempty vertex set K contains only unchanged original sites, all of whose incident edges in H are present with original neighbors; all neighbors outside K are thus original sites among U. (An identified terminal is in S, and any neighbor of it would be in S, so such an edge cannot secretly exit K.) Removing those at most two original sites in H would isolate K from remaining original sites: the omitted or marked boundary still contains an original site outside K and U. More directly, if there are no other original sites outside K and U this would contradict the existence of at least one surviving marked site, which either is original or represents a nonempty collection of original sites. This contradicts 3-connectivity. Since the surviving S sites are connected by the added clique, H'−U is connected.

Only vertices of S lose an H' incidence in X. If W⊆X is a retained connected subgraph and T marks the sites of W where an X incidence is not retained in W, its host-damage count is at most |S|+|T|. The observation also applies when the retained X is presented with a boundary set S directly, by checking unchanged stars relative to H at its unmarked original sites; any identified boundary vertex is included in S and represents nonempty original host sites.

**No clique edge is a physical edge or an available slot.** This is only a choice of 3-connected logical ambient for the comparison. All simple paths, actual maxima, circuits and degrees in the physically expanded X are unchanged. The reference [fixed-slot class](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/logical_extremal_mesh.md#class-and-two-length-conventions) and the [paired gap statement](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/paired_gap_rate.md#statement) require a finite simple 3-connected logical host, true slots on retained X, physical dyadic exclusion and order ≤N in X, and the stated host-damage counts. They do not require the addition of the missing host edges to the physical comparison. This is the reason the repair is legal. We use the written theorems with their existing inputs, not a new proof of them.

## 2. Local paired ambient made from old successful sides

Use the original true-slot successful-side shape of [true slot partner](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/true_slot_partner.md#the-terminal-subgraph-includes-both-leads). Take two disjoint old successful sides based at different sites x_1,x_2, with their complete two exit slots and optional leading slot. Connect their actual bases by a bare simple path Q of bounded length l, avoiding their open sides and all actual label sites. The corresponding local paid common fold must succeed in the finite transfer. In particular this holds for the paid alternating-cycle midpoints when all needed contacts are paid and the variable component is as in Pass 311. We work on the growing inputs so the required order comparisons are available.

In each side choose a specified actual exit, retaining the entire body, optional lead and specified last slot, but not the other exit slot. Denote the ordinary terminal subgraph to that exit by U_i. Let A_i be its set of actual simple through prices, b_i=max A_i, d_i=min A_i. To discuss a full tag maximum choose the specified exit attaining that maximum (the larger of the two maxima); there is no need to know which actual label gives it. The two selected exit labels can agree or differ. In the local folded comparison denote their common apex by z. Form X from U_1,U_2, Q, with exactly these exits folded to z. Thus each U_i has a genuine independent outside return via Q and the other entire U_j. In the singleton-center case keep just its specified exit; this is important because folding both old exit edges could introduce parallel logical edges. In all cases X is simple at the logical level, its retained true slots are whole and private, and its physical expansion is simple and dyadic-free by the successful local fold. Its physical order is at most that of the original host material: no pole is copied, and identifying selected exterior ends at z does not increase order.

Take S to contain the connector sites, the two original entries, the merged label z, the old exit socket sites, and any other bounded boundary sites from the precise old successful-side shape. Every other original logical star is unchanged from the actual 3-connected host. In particular losing the other exit is charged at its actual inward socket, not merely at the removed label. This is a bounded set for fixed l; the construction never needs the degree of a remote actual label. Repair H' by Section 1. The two terminal subgraphs U_i and X have O(l+1) sites missing incidence from H'.

If the central nonbridge block of U_i has physical circumference c_i, then c_i≤2b_i by the two-link comparison in true slot partner (the chosen entry and chosen exit socket are distinct inside that block, and both actual leads are included in b_i). The singleton-center version has no central circuit. Every simple logical circuit of X inside U_i therefore has maximum physical lift at most 2b_i. Every crossing circuit uses one terminal passage through each of the two sides and the connecting path, hence has maximum lift at most b_1+b_2+l. Set

    B = 2(b_1+b_2+l).

Both hypotheses of [logical arbitrary return](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/logical_arbitrary_return.md#result) and [paired gap rate](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/paired_gap_rate.md#statement) now apply with fixed damage bound. Thus there are fixed positive exponents alpha,zeta such that eventually for both i:

1. U_i has a logical shortest route whose **sum of all slot maxima** is ≤B^(1−alpha).
2. Its ordinary price gaps, including the first positive price measured from zero, are ≤B^(1−zeta).

Reduce exponents if necessary to absorb strict inequalities and fixed factors. This is a same-scale estimate of the full specified exit menu, not an estimate after deleting an arbitrary part of U_i. The cheap logical route retains whole slots and is not only a single realization of a short physical path. Also every retained edge of X is on a simple logical circuit (the central blocks and the genuine outside return). Apply [the short-circuit-path power bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit) to a single edge, with fixed positive shortness exponent and the bounded damage. There is a fixed chi>0 such that every individual retained slot has maximum ≤B^(1−chi).

No partner record based on the original distinguished longest path is required for these particular *gap and short-return* uses. They are the hypotheses of the repaired local ambient, not the subsequent location counts of true slot partner. We do not assert those location counts in this new host. Actual slots and physical circuits remain from the original paid fold.

## 3. An individual-scale estimate and a near-scale upgrade

If b_i≥b_j then B=O(b_i). Thus for this side at its own scale the first price and every gap are sublinear by a fixed power, there is a whole-slot route with total maximum sublinear by a fixed power, and no individual true slot accounts for a fixed fraction of its maximum. A maximizing route of U_i must have at least a constant times b_i^chi logical edges (decrease chi to absorb the constant from B). In particular its actual logical center/order must grow polynomially in b_i. This rules out a maximum-scale tag whose price comes just from a bounded number of very expensive lead/central/exit slots.

There is also a useful **near-scale** improvement for the smaller tag, exploiting the whole-slot form of the cheap route. Suppose b_j=M≥b_i and b_i≥M^(1−alpha/2), using the alpha from Section 2 after reducing it below 1/2 if desired. Retain all of U_i but in U_j retain only the cheap logical route just found (all its slots). Its maximum and its number of logical steps are at most O(M^(1−alpha)), hence O(b_i^(1−beta)) for

    beta = alpha/(2−alpha) > 0.

Mark every original logical site on that route at which an incidence could be missing; this is O(b_i^(1−beta)) sites, plus the fixed old boundary and the actual connector. Repair a new host on those sites by Section 1. The unchanged stars of U_i are still intact away from its fixed boundary. The new physical ambient is a subgraph of the original successful fold and still has the genuine independent outside return. Crossing circuit maximum is now O(b_i), because the selected return retains all its maxima. The central circuit bound of U_i is unchanged. The gap and arbitrary-return theorems apply with a smaller but fixed damage exponent, e.g. beta/2. Thus the smaller side also has a fixed-power own-scale saving on gaps, cheap-route total maximum, and individual-slot maxima. The proof charged **every** vertex of the restricted companion path as potentially damaged, not just its number of connected components.

Consequently if an adjacent pair does not have widely polynomially separated maxima, both tags receive individual-scale quantitative control. A very small side next to a very large one remains an exception. For a fixed alternating cycle of k tagged midpoints, at least ceil(k/2) of them have a neighbor with maximum no greater than their own (strict two-sided local minima are independent). All those sites obtain the larger-side estimates, even if some other sites are extremely small relative to their neighbors. This is not a bound on k or on the absolute value of any side.

## 4. Interval-rich tags must sit at strong scale minima

Use [damaged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/damaged_margin.md). Each specified-exit U_i is a connected physical graph with only a fixed number of lost star sites: the entry/lead and two inward label socket sites, with the unused exit deleted, old W otherwise complete. Slot interiors retain their full degrees. The same margin for these U_i is also stated explicitly in [true slot partner](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/true_slot_partner.md#the-terminal-subgraph-includes-both-leads). Thus for fixed rho>0,K<∞

    b_i − 2d_i ≥ rho b_i − K.

This assertion uses actual terminal minima and maxima and does not imply that the spectrum between them is an interval.

Let G_j be the maximum gap of the specified actual menu A_j (including gap from zero). If A_i contains an integer interval [a,c] with c−a≥G_j, then

    [a+d_j+l, c+b_j+l]

is a full integer interval of lengths of actual simple cycles in the successful local fold. Indeed translate [a,c] separately by every price in A_j and by l; consecutive translates overlap or abut. Each sum is a simple physical cycle using the two distinct open sides and Q, independent of choices. Its excess is

    c−2a + b_j−2d_j − l.

Positive excess forces a dyadic at least four (actual cycle lengths are at least three). Therefore any such interval in A_i must have

    c−2a ≤ l − rho b_j + K.                                  (A)

This is stronger than an exclusion of positive excess alone: it must have a large *negative* excess when the neighbor is large.

In particular fix epsilon>0. Call a side interval-rich if its specified exit menu offers [a,c] with c−2a≥epsilon b_i. Such an interval has width at least epsilon b_i. In a growing paid adjacent pair with this interval and b_j divergent, Section 2 and (A) imply

    epsilon b_i < G_j ≤ B^(1−zeta).

For large b_i with l bounded this forces b_j>b_i and b_i=O(b_j^(1−zeta)); equivalently the interval-rich side is a strict polynomial-scale minimum relative to that neighbor. This applies separately to either adjacent tag of a residual alternating cycle. Thus no two adjacent tags can both be interval-rich at a fixed positive margin and diverging maxima.

Every side of uniformly bounded logical order with a diverging maximum would be interval-rich. On a maximizing logical route with at most R slots, choose for each slot of price p>J0 its true interval (excess ≥delta0 p); for the others fix their maximum prices. The sum is one independent physical menu interval with excess at least

    delta0 b_i − (delta0+1)J0 R,

hence at least delta0 b_i/2 eventually. This observation also covers a very large leading slot or exit slot by retaining it as it is. Therefore bounded-logical-order huge tags in an alternating cycle, if any, must be isolated and strictly smaller by a power than *both* neighboring maxima. At least half the tags are not of this bounded-body interval-rich kind in any fixed-size such cycle. Local maxima specifically must fail every fixed positive-relative-excess interval test. They also have the distributed true-slot mass and own-scale gap from Section 3.

There is a more local estimate when an entire side is not bounded. On any simple logical entry-to-label route let P_big be the sum of maxima of its slots above J0 and let r_small count its other slots. The same independent interval has width at least delta0 P_big and excess at least delta0 P_big−J0 r_small. Whenever delta0 P_big≥G_j, (A) forces

    J0 r_small ≥ delta0 P_big + rho b_j − K − l.

Thus a route carrying enough large-slot price to absorb the neighboring gaps must carry this much small-slot length/deficit as well. This is not a bound on all physical through maxima; it says precisely why price concentrated in a few very expensive flexible slots cannot sustain the folded pair.

## 5. Why even small ordinary gaps and all four near-power offsets are insufficient by themselves

Here is an independent arithmetic countercontrol for the **entire cyclic family**, not just a pair, to keep the remaining obstacle precise. It deliberately does not claim to realize the menus as degree-constrained graph poles.

Fix even k≥6 not a power of two. Place k abstract midpoint arms around a physical coordinate cycle of length 2k, two units apart. Choose Q a power of two with Q>2k+2. Let m→∞, set R=2^(m+k+1) and choose different powers P_i=2^(m+i), 0≤i<k. Give arm i the menu

    A_i = { n : mQ+1 ≤ n ≤ R, n ≡ 1 mod Q }
            union {P_i+1, P_i, P_i−1, P_i−2}.

Here A_i is the actual price at a hypothetical W1 midpoint, so its hypothetical underlying pole menu is A_i−1. The four numbers ensure that this pole menu hits a power after each individual offset 0,1,2,3. All menus have a unit change and gcd of differences one, maximum of order R (all maxima comparable), minimum growing at most O(log R) and tending to infinity, and ordinary gaps including the first from zero at most O_k(log R). The body/price ratio margin is more than any fixed constant for large m. In particular they satisfy any fixed power-saving ordinary gap requirement with 0<zeta<1. They have substantial arithmetic cardinality without having a large positive-excess consecutive interval.

For any distinct i,j and either connecting arc length l (even, 2≤l≤2k−2), no sum in A_i+A_j+l is a dyadic for sufficiently large m:

* Two regular progression choices have residue 2+l modulo Q, nonzero since 2+l≤2k<Q.
* One regular choice and one special choice have residue 1+l+t for t∈{−2,−1,0,1}. This is at least one and at most 2k, again nonzero modulo Q.
* Two special choices have sum P_i+P_j+O_k(1). Since different powers have largest at least twice the smaller, and both tend to infinity, this lies strictly between max(P_i,P_j) and twice that maximum.

All sums are eventually greater than Q. Thus no small dyadic exception is hidden. The use of both real arc lengths (not a line with only one separation) is explicit. No pair power is produced even though minima are very cheap relative to maxima, true unit alternatives exist, all four individual near-power offsets hold, and the gap condition is much stronger than that supplied by paired-gap. The synthetic model is not a counterexample to Erdős–Gyárfás, not an actual old W body, and does not satisfy untested physical three-port/structural comparison requirements. It demonstrates that repairing the host and gaining ordinary gap control are not by themselves sufficient: one needs e.g. unit alternatives at sufficiently many scales, a long genuine interval, or another physical structural constraint tying the side bodies together. It is not enough to count the two parity choices in a menu.

## 6. Controls, scope and handoff

[Pass313Control.js](Pass313Control.js), [receipt](Pass313Control.json), independently generated:
* 2,859 retained simple logical subgraphs of random wheel-based 3-connected hosts with boundary damage (1,197 folds); all repaired hosts pass literal two-deletion connectivity, 93,220 tests. The test marks all changed original neighbors, and never treats the added host clique as real physical slots.
* 7,000 interval-union tests varying the integer menus, interval and connector; 6,718 positive-excess cases contain a genuine integer power in the sum.
* Sixteen synthetic entire cycles at k=6,10,12,14 and growing m, 42,548 pair-power/residue tests, 6,455,040 literal complement tests at the smaller scales. The exact countercontrol above passes, including both arcs and all four special individual price offsets. These are arithmetic menus only, not graph witnesses.

The new useful step is the *local repair of the logical ambient* and the application of existing paired-gap/short-return estimates without first linking the old tags to private sources on the distinguished path. It does not use the location counts beyond those theorems. All statements retain the fixed true-slot input, successful paid fold and growing one-defect comparison license; the gap/cheap-route estimates have not been replayed end to end in Lean. At finite N these asymptotic results do not give an evaluated ceiling.

This restricts the all-diverging tag case left by Pass 312: it must contain interval-poor tags with distributed logical bodies; every interval-rich tag is a polynomial-scale minimum, while at least half the sites have own-scale gap/route restrictions. The next step must use actual graph structure in those rich logical bodies or a global exact payment/ordering constraint, not just the price gaps. Cross-thread payment, untagged d=4 overhead and the separate finite comparison remain open.

Collaborator heads checked at start and unchanged at the late 00:41 UTC check: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/tree/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/tree/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence). Unrestricted floor40, ceiling open. Written density 1448/775, fully Lean 17/9, candidate 28/15 conditional.
