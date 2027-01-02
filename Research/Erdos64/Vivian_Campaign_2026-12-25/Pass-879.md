# Pass 879 — Leviathan: a cheap-hull path cap, quantitative max-price migration, and the comparable-reference descent

## Refresh and aim

Mabel II [c033e14](https://github.com/EvanDashRust/Conjecture-Killers/commit/c033e14ede9fea2aa0d2e6a17917513bbd62cc09) now gives a uniform protected-scale rate `restart_rate.md` with threshold exp(C (ln n)^{3/4}(ln ln n)^{1/4}) via `restart_amortized.md`. The stated quantitative version **does** assume the weighted multiplicative crossing slope; it is not an evaluated absolute scale and we do not import it unguarded. Archimedes [d8ef6a4](https://github.com/EvanDashRust/Conjecture-Killers/commit/d8ef6a4f7d845eca7cb9eaf2dd68ff13415d1262) `LabelExpenditure.md` pays all actual label names in pair-moderate owners on a true shortest Q, at fixed R, including arbitrary mixed depth (named local and signed guards). His updated `CeilingImplication.md` gives a distinct conditional pair-rectangle target using Mabel's newer exponent. No new absolute ceiling is asserted by either update.

Pass 878 established genuine high-minimum arm descent with actual outside banks. It did not preserve the original **maximum** price and needed reference costs small compared to a chosen minimum. Here we repair those two issues in the cheap-hub regime: we cap *arbitrary* paths in the full cheap hull, not merely shortest approaches, and observe that the chosen cheap reference at an attaining transverse-minimum hub is automatically no dearer than that very minimum. The large-price part therefore cannot hide inside a much cheaper hull, and a very large-minimum arm is a legitimate small-debt descent even when the parent/reference scales are comparable.

## 1. Actual path length anywhere in a complete old-class hull

Use the complete ordinary A-path hull F of Pass 877, where |A|≥2 and every actual proper path between different A labels has length at most a (hence a≥2). F is connected and every A-label incidence is at an ordinary site in F.

**Claim.** Every arbitrary simple path in the ordinary **induced** F, with any ordinary endpoints, has length at most
$$\boxed{14a^2.}$$
A simple path wholly supported in F with at most two end incidences to old labels consequently has length at most J(a)=14a²+2. A singleton class with no ordinary hull has only trivial portions, so the uniform J(a) can also be used for it.

First every induced ordinary edge uv of F belongs to some actual proper within-class path: use the two-distinct-label fan of Pass 877 from its distinct ordinary ends u,v, with disjoint approaches entirely in F. Neither approach can use the other end or the edge uv. Concatenate with that edge. This is true even for induced chords not selected in an earlier witness.

Every nonbridge ordinary block B of F therefore has two distinct through gates on one such proper path. Any simple route inside B between those gates can be substituted there, because the rest of the path meets that block only at its ends by the block-site tree. The two gates can approach a longest cycle by disjoint links and use the longer arc, so the circumference c_B≤2a. Use the standard [2-connected circumference/path bound cited in Archimedes HighRatioDescent §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/241f8996fadc17e5253dbfc20388d70eece77d99/Research/Erdos64/work/archimedes/HighRatioDescent.md#2-the-geometry-supplied-by-1) (the Dirac/vine bound with slack): every simple path in B has length at most c_B²≤4a². At a bridge the bound is immediate.

A simple path Q in F visits distinct ordinary blocks B_1,...,B_k in order, with actual common joints g_j. For k≤2 the claimed bound already follows. Otherwise take the left side in the block-site tree before the central chain B_2,...,B_{k−1}, and similarly its right side. Each side contains a genuine A incidence: some ordinary edge in B_1, respectively B_k, is on a proper A-path, which cannot enter and leave that side through the same joint without repeating it. Choose one such label x at the left and y at the right. If x≠y, every choice of independent gate-to-gate maximal passages in all the intermediate blocks can be used between x and y, extending through the two actual end sides. The summed through maxima in the middle are thus at most a.

If x=y, choose a different old label z (one exists) and one of its actual incidence sites in F. In the block-site tree project that incidence onto the central chain between its two end joints. If it lies on an end side, use z and x from the other end side, as before. If it projects to an intermediate actual joint, use separately an old x,z path from the left and an old z,x path from the right, substituting the maximal through paths in the corresponding part of the chain. These are separate comparisons, not one concatenation across a repeat of x. If it projects to a block center B_j, its physical access meets B_j at a true ordinary site; for each half keep a simple link in that block to the appropriate gate and use all intermediate through maxima strictly before or after B_j. This covers the middle apart from at most that single block by two separately actual distinct-label paths, each of length at most a. The construction requires no disjointness of the two tests; their lengths charge disjoint lists of blocks.

The first and last blocks of Q and the possible one uncharged middle block cost at most 3·4a². All other traversed middle portions cost at most 2a. As a≥2, this is at most 14a². The argument does not treat an arbitrary path as a geodesic or presume the two old labels at the extreme sides are different. It handles a high-degree block by circumference, not by an order or degree cap.

## 2. Almost all actual maximum price migrates to the high residual interiors

Use the separated multi-hull state of Pass 878, with same-class maximum a and cross-class minimum threshold b>a+1, all multi-label hulls formed completely. All residual components have at most one actual gate per old class, and every proper residual passage has minimum price≥b−a.

Take any actual proper parent path between different old classes of price P. Cut it at its visits to the physical hulls (or singleton labels). It traverses r≥1 actual residual passages, with disjoint ordinary interiors, including different visits to the same component. Each passage has true distinct endpoint classes: a proper passage entering and leaving a component through its same sole class gate would repeat that gate and is not a segment of a simple path. Count its two boundary incidences in its actual price. Between those passages lie at most r+1 contiguous hull portions, including the initial and final portions. These can be arbitrary ordinary paths, not the short connectors of Pass 878. Each costs at most J(a) by §1.

Let V be the sum of the real residual passage prices. Then
$$ V\ge r(b-a),\quad 0\le P-V\le(r+1)J(a),\qquad
\boxed{V\ge\frac{P}{1+2J(a)/(b-a)}.}$$
This is an actual compatible decomposition of one path, not a selection of unrelated maximum choices. Whenever a²=o(b), at least (1−o(1))P of that same path lies in the literal high residual interiors and their end incidences. Arbitrarily many hull revisits are covered by charging each real visit to a true high passage, without assuming one visit per class or owner.

Take also a shortest old cross-class proper path of length D (the actual minimum across all classes). If D>2a, the same argument with threshold b replaced by D shows it traverses exactly one residual component: two would cost at least 2(D−a)>D. Thus some residual proper pair minimum lies in [D−a,D]. This identifies a high-minimum carrier of the shortest crossing. It does not assert that the longest path must go through that same carrier.

## 3. The square-small cheap cutoff is licensed by the existing saturation proof

In the bounded-bank branch of Passes 859–860 allow the smaller integer choice
$$K=\left\lfloor\min\{K_*/2,(W+1)/(4R),(W+1)^{1/3}\}\right\rfloor,\qquad
L=\lfloor\theta K\rfloor.$$
Assume the same d,W→∞ and fixed `R,θ` guards. Then K→∞, the selected ears still have gains≥K and pairwise disjoint closed intervals by spacing >2L, so their number is still at most B/K. Discarding within 3L costs at most (6θ+o(1))d (with the earlier 1+η factor in the signed-debt version). The same saturation argument gives the common proper-price hole with a=K+L−1, b=W+S+2. In particular a²=o(b). No new exposure theorem or alignment of dyadic witnesses is used for this change of cutoff.

There is a tradeoff: **only** the short-span branch with actual label span≤L is covered, and that short-span cutoff has been deliberately reduced. The branch of longer spans has not been eliminated merely by choosing K smaller. When the true cross minima between the low-maximum classes are at least b (the separated case of Pass 860), §§1–2 apply to give the price migration with negligible hull cost. If a cross class still has an attained low minimum, the separated-hull construction is not asserted; the Mabel high-band low-union deletion remains the separate route for the mixed branch.

## 4. A cold-hub arm now gives a genuine maximum-price carrier

Use the singleton-gate reference family of Pass 878, with actual gate v_i, hub label set B_i⊂S, high transverse minimum D_i from v_i to any of its hubs, and transverse maximum P_i at the **same family of pairs**. Let all hub-to-hub proper prices in this target Z_i be at most a_i, assume D_i>a_i/2+1, and take |B_i|≥2 (one hub means it is already two-terminal). Remove the complete hull of B_i. Every remaining component that sees v_i has one literal hull gate u and no hub incidences. Every v_i-to-hub proper path uses exactly one such arm A: after entering the hull it cannot leave through an off-hull component and return without repeating that component's one gate, or visiting v_i internally. Thus it consists of a true v_i,u proper passage in A and a single hull tail to a hub.

For all such actual A, write d_A,p_A for their true v_i,u extrema. Appending a short true gate-to-hub tail proves d_A≥D_i−a_i/2. A shortest parent transverse path proves min_A d_A≤D_i. The maximum parent transverse passage and §1 give
$$\boxed{\max_A p_A\ge P_i-J(a_i),\qquad \max_A p_A\le P_i.}$$
The upper bound follows by appending a genuine short hull tail to each maximum arm path. If a_i²=o(D_i) and P_i/D_i diverges, a genuine smaller two-terminal A selected by its maximum therefore carries (1−o(1))P_i. There is no loss of the maximum to an unbounded hub-hull path. All its ordinary stars remain true.

There is also an exact **minimum/maximum alternative**: choose this actual large-maximum A. For any fixed λ≥1, either d_A≥λ D_i, or p_A/d_A≥(P_i−J(a_i))/(λ D_i). In the first branch one can exploit the new reference observation below; in the second branch the large detour ratio itself genuinely migrates into a two-terminal physical descendant, at a comparable (or smaller) minimum. This is not a choice of an unrelated pair to witness ratio.

## 5. The cheapest reference is automatically no dearer than the parent transverse minimum

This is a useful correction to the limitation at the end of Pass 878. In its two-reference selection, for each hub h take the two actual distinct regions with smallest gate-to-hub minima. Exclude at most 2t reference indices. For every nonreference target i and every h∈B_i, the second-best reference price A_h satisfies
$$ A_h\le d^i_{v_i h}.$$
This is simply the definition of the two cheapest true choices and the fact that i was not selected. Choose a hub h* at which the **actual transverse minimum** D_i is attained, so min_h A_h≤A_{h*}≤D_i. This needs no assumption that any reference minimum is asymptotically tiny compared with D_i.

For any cold-hub child A of §4, with literal gate u, use the original genuine gate-to-gate outside bank from v_i to a reference gate at h*, the fixed actual reference passage to h*, and the true h*-to-u hull approach of cost≤a_i (Pass 878 §2). The concatenation is a simple real outside path missing A, and every original bank price is carried. Consequently
$$\boxed{W_A\ge W,\qquad F_A\le F+D_i+a_i.}$$
This is at worst **linear in the parent transverse minimum**, independently of the parent maximum, the number of hubs in the family and the scale of its other reference prices.

Suppose F≤ηD_i, a_i≤ηD_i (or more generally both have fixed O(D_i) bounds). At any fixed λ≥(1+2η)/η the actual large-maximum arm with d_A≥λD_i now has F_A≤ηd_A, retains the original width and is a strictly smaller physical test. This is a legal Pass 861-type high-minimum descent even in the comparable-reference regime, whenever the maximum is owned by a much longer-minimum arm; it does **not** require D_i≫A_i (the largest reference cost over all hubs). If the large-maximum arm instead has d_A<λD_i, §4 gives a true two-terminal high-ratio carrier when P_i/D_i→∞ and J(a_i)=o(P_i). Its inherited debt can be comparable with its minimum. The pure-exposure bounds that require F/d small may not be applied to that second branch without a recovered real reserve.

A further elementary exterior in the first branch is available even if i is a reference: choose a shortest-minimum cold-hub arm A₀ with d₀≤D_i and gate u₀. If the target arm is different, use the true v_i,u₀ path of price d₀ and a fixed hull connector u₀→u of length≤2a_i. This provides a singleton debt≤D_i+2a_i; it does **not** on its own carry the original bank width. The genuine reference-bank construction above is what preserves W for nonreference targets.

## Conclusion and limits

This pass preserves actual expensive mass during cheap-hull descent and removes one avoidable scale-separation assumption in the reference regime. In a nonreference cold-hub target, the large maximum must either enter a strictly smaller high-minimum arm with small normalized debt and the full real exterior width, or enter a true two-terminal comparable-minimum high-ratio arm. The short-span saturation cutoff can be chosen square-small relative to its high band, so the same actual mass estimate is available at the separated-class step. The still-open branches include many-contact hubs with large hub-to-hub prices, long-span owners, mixed cross minima, and the comparable-minimum high-ratio two-terminal arm with exterior debt of its own minimum scale. We have not established BC-WEAK, BC-STRONG or an unrestricted ceiling. The finite geometric and arithmetic transfers use no disputed weighted strict-slope input; the origin of the pure frontier and any later Pass 861 reapplication retain their named guarded inputs.

[Finite controls](check_pass879.js), [receipt](check_pass879.txt) check actual induced-hull edge coverage, distinct ordinary block chains, the intermediate through-maximum budget excluding at most one middle block, the arbitrary-path cap, exact mass migration arithmetic, maximum/minimum transfers and square-small cutoff. These controls do not assert verification of hypothetical minima or guarded inputs.
