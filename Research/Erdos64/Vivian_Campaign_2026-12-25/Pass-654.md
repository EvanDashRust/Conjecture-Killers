# Pass 654 — batch-linear interpolation, finer shell accounting and actual minimum bills

31 December 2026 UTC. **Erdős #64 remains open.** A substantial new written advance by Mabel must be recorded accurately: [near-quadratic logical distance](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/distance_nearly_quadratic.md) and its [sparse-star extension](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/nearly_quadratic_sparse_stars.md) now give L>=d^(2-o(1)) at arbitrary degree with z=o(d) missing-star logical anchors, narrow physical width w=O(d), and subpower log-slot price. Consequently d=O_eta(w+M^(1/2+eta)) in a genuine liftable test. This improves the old 3/2 exponent even without a maximum-degree restriction. It does **not** bound M absolutely; large circumference with small logical diameter is still possible.

Here we strengthen the interpolation tool used in that proof, with credit to Mabel's [multiscale allocation](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/many_height_scales.md), which already uses separate Fourier batches in its diffuse case. We obtain a uniform whole-menu, variable-scale form, use it to sharpen the intermediate shell accounting, and extract an explicit conditional price-vs-order and minimum-bill consequence of the upgraded distance theorem.

## 1. Constant-size logarithmic batches from signed local richness

Use the setting of [high-frequency reserve](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/high_frequency_reserve.md). Fix signed order h>=1 and density delta>0, and assume an available actual integer menu A_i for each index, with

    |h(A_i-A_i) intersect [t_i,t_i+H_i]| >= delta H_i

for a translate t_i, a scale H_i sufficiently large, and repetitions allowed **only for counting** inside the signed set. The menus are independent when ultimately used, or are adaptive master menus with the exact privacy/compatibility hypothesis of that theorem's §4. Let T be a uniform upper bound for the sum of all their diameters, enlarged to at least max H_i and two. It bounds the width of the ordinary sum support, not the distance of their actual first prices from zero. Translation does not affect the argument.

First assume common scale H. We observe the Fourier proof gives numbers c_0,C_0>0 and a common fixed positive integer step G, depending only on h,delta, with the following **batch form**: if at least

    k=ceil(C_0 log(2+T))

rich menus are available, then their actual positive sum contains a progression of step G and width at least c_0 H. This is uniform, not just an assertion along k/log T->infinity.

Here are the quantitative checks in the existing proof. Its divisor optimization gives g in a fixed bounded positive list. Take G to be a common multiple of all possible g's, and for each adaptive master menu select one actual signed representation exactly as in [the conditional attenuation proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/high_frequency_reserve.md#4-adaptive-menus-and-two-concentrated-end-sets). This keeps boundedly many actual unsigned menu entries, not signed numerical differences as inserted choices. For conditional characteristic functions we have

    E(|phi_i(u)| | earlier choices)
         <= exp(-c min(1,H^2 ||G u||^2))

with c>0 fixed; replacing g by G costs only a constant since ||G u|| <= (G/g)||g u||. The uniform density/frequency input is [the small-divisor frequency test](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/small_signed_intervals.md#2-a-scale-and-its-small-divisors). No dependence on physical translation or T occurs in c. Thus the mean absolute product of k functions is bounded by the same expression with c*k.

Fix a small constant 0<kappa<1/8 and put tau=kappa/H. Choose C_0 large enough that c k kappa^2 >= 6 log(2+T) for natural logarithm, adjusting the constant if another base is used. The expected integral of the product off ||G u||<tau is then <=(2+T)^(-6). There exists one actual realization achieving this integral bound. Even in the nonadaptive case we may use this same method. For a residue class modulo G containing a maximum of the resulting sum distribution, project to its sequence x_j of probabilities. The Fourier identity in that proof (average over the G arcs) gives high-frequency L1 error <=(2+T)^(-6) on ||v||>=tau, not a pointwise worst-case estimate. Its maximum satisfies ||x||_infty>=1/(T+1) since the support has at most T+1 integer sites in total.

Use the same fixed smooth cutoff at scale tau. Its convolution kernel has sum of absolute adjacent differences O(tau), by twice integrating by parts. Thus

    |x_(j+1)-x_j| <= C_1 tau ||x||_infty + 2(2+T)^(-6).

Here T>=H; the latter error divided by ||x||_infty is O(H^(-5)) and can be absorbed into O(1/H). Starting at a maximum, at least c_0 H consecutive grid coefficients are positive for H sufficiently large (integer rounding absorbed in c_0). Those are actual positive sums of freely compatible retained menus. This proves the batch statement with a fixed, sufficiently large C_0, rather than requiring the ratio k/log T to diverge. In adaptive cases each batch is tested conditional on all previous selections, so earlier retained options remain freely summable with later ones exactly as stipulated. There is no assertion that arbitrary interacting menus are adaptive-compatible.

## 2. Variable scales: linear aggregate width up to a logarithm

For common H, split n menus into k-sized batches. Each supplies width >=c_0 H on the same fixed step G. Fix the incomplete last batch arbitrarily. The progressions concatenate by ordinary integer addition: no coefficient canceled, no menu used twice. Thus

    width >= c_0 H floor(n/k).                             (1)

This is linear in n/log T instead of its square root. It is the general form of the successful batching already present in Mabel's many-height-scale diffuse proof; the novelty here is the constant ratio and uniform statement for arbitrary menus and scales.

For unequal scales H_i, in the fixed independent-menu setting partition by dyadic buckets b<=H_i<2b. Splitting a window of length <2b into at most three intervals of length b supplies fixed density at scale b, with delta decreased by an absolute factor. Use the same k (enlarged for this factor) and the same common step G. If different steps were used in different batches, thin each progression to the common multiple G of its bounded possible steps: this loses less than G width, absorbed at sufficiently large b. Within a bucket containing n_b menus we obtain floor(n_b/k) independent progressions, each of width >=c b. Incomplete buckets together discard weighted scale mass at most 4 k H_max, since sum of distinct dyadic b's is at most 2H_max. Formally

    sum_b b k floor(n_b/k)
            >= (sum_i H_i)/2 - 2 k H_max.

Consequently the entire actual ordinary sum contains a fixed-bounded-step progression of width at least

    c [ (sum_i H_i)/log(2+T) - C H_max ]_+.                 (2)

A zero lower bound means merely a singleton is guaranteed; all constants depend only on h,delta. For example if sum_i H_i/(H_max log(2+T)) tends to infinity, the width is Omega(sum_i H_i/log(2+T)). This is especially useful when many local comparisons have different window widths and highly translated true prices. Adaptive cases with a predetermined compatible batch schedule of scales obey the same proof conditional on the previous batches. We do not reorder arbitrary dependent master-menu calls or reuse a single pair of dense bookends in every batch. A separate consecutive reserve of at least G terms converts the progression into an ordinary interval. Alternatively a long bounded-step progression itself contradicts the sparse local signed-window hypothesis. Small consecutive width by itself, without filling, does not forbid a bounded-step progression.

## 3. Deeper signed sparsity on the genuine isolated returning ears

Consider the setup of [near-quadratic distance §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/distance_nearly_quadratic.md#2-isolated-two-entrance-regions), now with the [sparse-star extension](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/nearly_quadratic_sparse_stars.md). Retain d^(1-o(1)) actual private returning ears, each logical length >=rho*d, with respective starts on a geodesic P of length d. Suppose L<=d^(2-epsilon) for a fixed epsilon>0. Let F(d)=2^{O(sqrt(log(2d) log(2+log(2d))))}=d^o(1), from the [almost-linear rung theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/almost_linear_rungs.md).

The maximum overlap of their closed contact intervals is at most

    1+O(L F(d)/d) <= d^(1-epsilon+o(1)).

This retains the exact subpower loss as in Pass 650, instead of the convenient weaker exponent 1-epsilon/2: ears through a common cut point are disjoint rungs between the two P rails except possibly the one at an endpoint. Their length is >=rho*d. The rung theorem and L give the bound. A greedy interval coloring gives at most this many disjoint classes.

Let w=O(d) and log(2+P_*)=d^o(1) for a bound P_* on all actual physical prices in tested paths. In the actual reserve construction of Mabel's §3 (including its sparse-star fix), preserve a growing consecutive run with the same disjoint placements and retain a sublist of size d^(1-o(1)); after reserving a middle jump and dropping the affected contacts, a disjoint interval class still has size at least d^(epsilon-o(1)). Its whole through menus can be added independently on one simple path with the run unspent.

Consequently for **every fixed** 0<eta<epsilon, on the retained bank we can enforce sparse signed windows

    sup_t |4(K-K) intersect [t,t+H]|=o(H),
               H=d^(1-epsilon+eta),

uniformly on a sublist of size d^(1-o(1)). Indeed if a fixed positive density on that scale occurs on a bank of size d^(1-o(1)), make the same independent reserve and disjoint class, then use (1): progression width at least H d^(epsilon-o(1))=d^(1+eta-o(1))>>d. The independent growing run fills G and contradicts w. Diagonal selection supplies the stated sparsity. This is deeper than the older square-root aggregation permits. It does not pretend the interior-activation theorem can automatically use that small H; its constraints on L, the cut size, and B still apply independently. The improved signed sparsity is a potentially useful additional input in the arbitrary-through-path/gap problem.

## 4. Uniform thinner shell accounting, with a growing disjoint list

This strengthens the intermediate shell obstruction from [escape shells §§2–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/escape_shells.md), using the same saturated test and eligible-center exclusion. It is an implication about that setup, not an additional possibility claimed to exist after the newer near-quadratic proof rules out the bounded-width contrary sequence. The purpose is to separate the scale loss from the routing loss for future nongeodesic variants.

Assume the original isolated U bank from §4 there has r=d^(1-o(1)) records, S size <=d^(1-epsilon/3), ordinary contact diameters h_0=d^(1-epsilon/50), all required restored stars for that proof, and the same actual missing-shell comparison and reserve placements. In this section r counts records, not a radius. Let Lambda=log(2+P_*)=d^o(1) for a uniform physical price bound in those comparisons, and choose omega=log(2d). Fix 0<theta_lo<theta_hi<epsilon/1000. For **any sequence** of outer radii D with

    d^(1-theta_hi) <= D <= d^(1-theta_lo),

put

    H(D)=floor(D/(20 log^2(2D))),
    F_d=d Lambda omega/r,       h(D)=floor(H(D)/F_d).

The factor F_d=d^o(1) tends to infinity (r<=d+1). We have h=o(H), h>>h_0+|S|, h=o(r), D=o(d), and all power conditions of the missing-shell test still hold: L<=H^(2-epsilon/2) eventually, log(2+B)=H^o(1), |S|<=H^(1-epsilon/6), the first terminal f-distance at least D-h from far T. Rounding changes bounded terms only.

For every fixed loss fraction gamma>0 there is c_gamma>0 so that, for all sufficiently advanced d **uniformly over the entire indicated D range**, at least (1-gamma)r records have >=c_gamma H(D) different interior sites with an actual edge to one of the S labels at height distance strictly between h(D) and D. This is stronger than prescribing only finitely many exponent-separated shells.

Proof: if false, pass to a sequence of D values and >=gamma r bad records each with o(H) such sites, by letting the claimed coefficient decrease. Restore the near labels of heights <=h and ordinary contacts, include their actual P interval, mark the restored P positions/labels and the o(H) affected sites. This is exactly the comparison F_U of the missing-shell proof. The total marks O(h+|S|)+o(H)=o(H). All omitted incidences away from these marks lead to T at height distance >=D. To get the required signed sparsity, assume some fixed positive local signed density occurs on a positive fraction of these records. Use the same private reserve choice in a middle-third record as in Mabel §5, avoiding first occurrences at off-P labels (at most |S|) and discarding O(h) starts near spent labels and endpoints. Any such exclusions cost o(r). Spacing the retained starts by more than 3h gives n>=c_gamma r/(h+1) private F_U through comparisons with all genuine independent lifts, restored heights in disjoint windows. By (1) their progression width is

    Omega(H n/Lambda) >= c_gamma d omega >> d,

and the independent growing run fills the bounded step. This contradicts w=O(d) for every fixed positive signed density. Thus diagonal selection leaves a positive fraction of original bad records with uniformly o(H) signed windows.

The actual distant-loss theorem now applies to those same comparisons and delivers the two far real exits at one joint. The rest of Mabel §6 is unchanged: the source-bin approach height bound uses only h=o(D), H=o(D); the one-joint labels at distance >=D either give an eligible jump within the initial spatial exclusion or, after discarding O(|S| log d) repeated near choices, both are macroscopically far and supply the forbidden additional independent reservation. The count O(|S| log d) is o(r). This is a contradiction along any attempted violating sequence D, proving uniformity with a positive coefficient at each fixed gamma.

One can now select a growing disjoint list at every sufficiently advanced d, not merely a prescribed fixed list of distinct exponent shells. Starting at upper D=d^(1-theta_lo), take successive outer D' smaller than h(D)/2, stopping at d^(1-theta_hi). The ratio D/h(D) is at most a constant times F_d log^2(2d), whose logarithm is o(log d). The number of disjoint shells therefore tends to infinity (at least a constant times log d/log(2+F_d log^2 d), minus one). With gamma=1/4, at each chosen shell >=3r/4 records are good. Averaging over the whole finite list shows at least r/2 records are good on at least half its growing number of shells. This is an aggregate guarantee, not a claim that every good record is good in every shell. No uniform numerical coefficient for the upstream marked graph theorem was supposed. The proof explicitly retains the eligible-center exclusion and the full-star restoration placements.

## 5. Upgraded physical minimum: pay with actual order or the half-power logical scale

Mabel's [restart 62](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/ViseRestart62.md#1-main-result-at-2fe42215) already observes that the sparse-star near-quadratic result upgrades [physical minima §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/physical_width_minimum.md#2-working-at-a-common-scale) from M<=X^(3/2-epsilon) to M<=X^(2-epsilon): a liftable test of distance comparable with X has z=o(X), w=O(X), L=O(M+w+1), log B subpower, so violates the new theorem. This includes the final deleting-all-P-edges-not-in-one-chosen-route comparison, where the damage is only o(X), not bounded. Credit this extension to Mabel; it is not a new independent proof in this pass.

The binary height alternative has the following explicit order charge. Let Y be an ordinary raw body strictly below N, n its actual order, a its true minimum, M maximum logical circumference in its derivation, w its actual consecutive width. For every fixed eta>0 there is a (possibly ineffective) constant C_eta such that along all those derivations

    a <= C_eta [ w + M^(1/2+eta) + log(2+n) ].              (4)

Indeed a denial sequence forces a->infinity, w=o(a), M<=a^(2-epsilon) for some fixed epsilon>0 depending on eta, and log n=o(a). By the upgraded physical-minimum alternative there is a full incompatible binary tree of height Omega(a) in an actual proper occurrence. Each of its 2^height literal distinct leaf raw occurrences contributes at least one actual interior vertex, private across the tree leaves by the physical decomposition. The subtree lies inside Y. Hence log n>=Omega(a), contradiction. Equivalently the logarithm of actual physical order can be replaced by an upper bound on the available full binary height. This is not a logical-vertex bound on raw internals: the leaves belong to different physical descendants, and a bound on the order of each individual logical skeleton cannot be substituted for n.

### Real minimum bill of a prescribed route, conditional on that order or height

Use width w of the starting ordinary derivation, M its maximum opened logical circumference and n the total actual physical order available there. Let Q be any simple terminal route in an opening whose options lift into that starting menu, with ell logical steps. Expand its slots to their actual independent raw occurrences and unit leads/joins. The number of fixed units is at most ell plus the number k of raw terms, by the ordinary series convention. The [width-list bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/989a1d67451a60b2b9c9d5f1fbfa572a9cb8e542/Research/Erdos64/work/astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) on genuine raw menus gives at most O(1) terms of maximum above 4w, and sum of maxima of the remaining terms O(w). The latter also bounds their count and their true-minimum bill. Each large term has width <=w and its ordinary physical minimum obeys (4) with its own actual order <=n and logical circumference <=M. Together,

    d(Q) <= ell + O_eta(w+M^(1/2+eta)+log(2+n)).             (5)

One may replace log n by the maximum available full incompatible height in this argument as well. For arbitrary simple logical paths in a rigid opening whose costs are covered by the width-rank test, cover the path slots by the fixed number of circuits and terminal arcs in that test; apply the same independent-list bound per covering arc. No assertion that a single actual terminal route traverses every arc simultaneously is needed just to upper-bound this nonnegative sum of minima. The unit count remains ell plus the raw count on the original path.

This is a conditional bill sharper than the earlier O(M) gap scale if width, physical log order (or binary height), and route length are all small. It identifies a precise further gap lemma: if a terminal path reconfiguration uses successive exchanges whose two exchanged logical arcs have total length at most ell0 and whose menus lift as required, (5) bounds the minimum-price changes by O(ell0+w+M^(1/2+eta)+log n). Combining that with a bound on individual child gaps bounds the overall terminal gap along the reconfiguration: move to each route's minimum via genuine independent slot changes, then exchange minima. Without a guarantee on such short exchanges, or a bound on the binary height, this does not independently improve the universal K=O(M) gap bound.

## 6. Audit and receipt

The proof of the newer near-quadratic theorem uses the actual conditional longest route through v, uniform-height rather than time-weighted regularity, the occupied-label guard to free receivers, and the decreasing-scale allocation with no reused label. The sparse-star extension specifically avoids falsely inferring low merged degree with interior damage; it pays off-core damaged components by discarding their anchors locally, finds the reserve in the core that really has through paths, then applies the activation theorem on intact pieces. These are written dependencies and individual finite replays, not a formal machine-certified resolution.

Our standalone numerical check verifies 600 actual ordinary sums of mixed-grid progressions after thinning to a common step, 1,000 variable-scale bucket budget cases, 1,000 exponent inequalities and 400 adaptive-shell arithmetic rows. It does not test the analytic high-frequency estimate or prove the multiscale geometry. This pass strengthens the interpolation tool and provides an explicit conditional minimum bill, but neither an absolute circumference or vertex ceiling nor a proof or counterexample to #64 has been established.
