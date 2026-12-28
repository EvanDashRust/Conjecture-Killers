# Pass 394 — base-connected arm counts and a sparse-access alternative in far central blocks

**28 December 2026. Written structural argument with independent finite controls.** This pass returns to the unrestricted gap obstruction, rather than just reducing conditional price exponents. A new four-power comparison counts private access directions to a long central geodesic even when the arms attach at different sites of a connected physical base and have small *signed* cost rather than bounded actual length. Combined with the earlier retained contact trees and an outward descent, it locates either a cheap actual return or a far block with sparse disjoint low-signed-cost access. The unrestricted circumference and vertex ceiling remain **open**.

Pinned inputs: Mabel's [low core and real trees](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/all_terminal_trees.md), [two-level gates](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/two_level_gates.md), [refined counting and topology](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/refined_price_shortcut.md), [returned exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/returned_exits.md), and [one-center excursion scales](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/geodesic_excursion_scales.md). The earlier graph comparison and depth-cut assumptions remain written inputs, not new formally verified theorems.

## 1. Four powers for arms attached to a connected base

Let S be a connected physical base of diameter <=L, and P a simple path of d edges, with coordinate sites 0,...,d. First assume P is disjoint from S. Consider distinct sites x_i of P and pairwise private access arms from x_i to **distinct** base contacts s_i. Every arm is supported outside P and S except its specified two ends. The arm supports are mutually disjoint (including their open interiors); each offers a full integer interval [l_i,u_i]. No upper bound on l_i or u_i is assumed. The only price constraint on the arms we count is

  2l_i-u_i <= A                                             (1)

for an integer A>=0. Thus a weak nonbare interval is cheap even if its actual prices are very large. For a pair i,j, use any fixed shortest return in S, of length c_ij<=L. The arms and P segment, with g_ij=|x_i-x_j|, give actual simple proper s_i,s_j passages, whose entire prices are available. Suppose their lengths are >=H, so in particular

  l_i+l_j+g_ij >= H.                                        (2)

This is the real proper-passage separation in the gap chamber, rather than assuming that P is a geodesic in the full graph including its exterior. Closing with the S return gives actual simple cycles of every length in

  [l_i+l_j+g_ij+c_ij, u_i+u_j+g_ij+c_ij].

In a dyadic-free host, for H>=72 this interval lies strictly between consecutive powers D_ij and 2D_ij. Put rho_ij=D_ij-l_i-l_j. The strict integer endpoint bounds give

  (g_ij+c_ij-2A+1)/2 <= rho_ij <= g_ij+c_ij-1.               (3)

These tests are individual physical cycles. Four different pair cycles will be compared as integers, never claimed to be simultaneously edge-disjoint.

Let b=floor(H/8), and assume

  3b+2L+3A < H.                                             (4)

Within a coordinate bin of width b on P, all g_ij<b, hence every rho lies in [-A,b+L]. By (2) each D is at least H-b-A. On any four distinct arms in the bin, compare the sums D_12+D_34 and D_13+D_24, and similarly the third pairing. Their l_i terms cancel, and the difference has absolute value at most 2(b+L+A), strictly smaller than the smallest power involved by (4). All powers are multiples of that smallest power, so the integer difference is zero. Therefore the two opposite-pair sums of offsets, and likewise the third, agree exactly.

This amplifies the small-base comparison beyond a star with a common outside center. The true geometry permits the different S returns; it is not an identification of the base vertices into an actual common vertex.

### Peeling the extreme eighths

In a nontrivial group within a bin, let r be its occupied coordinate diameter. If r>4(L+A+1), there cannot be two distinct sites in its first closed eighth and two distinct sites in its last closed eighth. Indeed, take these sites ordered 1,2,3,4. The two within-group offsets have sum

  rho_12+rho_34 <= r/4+2L-2,

whereas the two cross offsets have sum at least

  rho_13+rho_24 >= 3r/4-2A+1.

The latter is strictly larger. This contradicts the four-power equality. One of the extreme eighths therefore contains just one site; deleting it decreases occupied diameter to at most 7r/8. Repeat until the diameter is <=4(L+A+1). At that point integer coordinate spacing bounds the remaining sites by 4(L+A+1)+1. If ell(H) is the least nonnegative integer n with (8/7)^n>=H, the number of deletions is at most ell(H)+1. Thus each bin contains at most

  C(H,L,A)=4(L+A+1)+2+ell(H)                                (5)

such sites. The bound works also with bins containing one or no sites. There are at most floor(d/b)+1 nonempty bins. In particular, since H>=72 gives b>=H/9,

  **#arms with signed cost <=A <= (9d/H+1) C(H,L,A).**       (6)

If P contains just one site of S, discard any arm/access using that site and split the remaining sites into the two sides of it. Each tested P segment then avoids the site. The total number of bins across both sides increases by at most one, so (6) is valid with 9d/H+2. This extension requires that the open arms otherwise avoid S, as before. If S and P have multiple intersections, no such two-side argument is made.

No bounded degree, no bound on actual high prices, and no estimate of the number of arms in a whole exterior is needed. The dependence on A matters: arithmetic fixtures with l_i=P0/2 and upper 2l_i-A, with P0 a common large power and all sites in a span <2A, can satisfy all pair-cycle tests. They are not physical graph constructions and show why deleting the signed-cost term from (5) is unwarranted.

## 2. A short-access bank forces many further distant centers

Use one retained chamber tree in the earlier gap construction. Its base S has diameter <=L and all proper real contact passages have length >=H. Central block B is 2-connected, with genuine accessible exits in the retained contact subtree. Each outward direction from B to a real contact uses a path in that incidence tree. Choose a real leaf in the direction. Within every other central block encountered, use a shortest path between indicated accessible exits, and on each nonbare chain use its actual weak interval. Stop at the first real contact as in the stored-flank construction, so no variable chain is cut and no additional base site is visited. Different outward directions from B have private open flanks and distinct real leaves. Let q bound both the number of central turns and the number of bare ordinary units in any such flank, as well as the number of successive central-block nodes in a retained tree path. The depth cut supplies q=2R+3 as a safe value for the earlier choice of R.

Let P be a shortest path in B between two accessible exits, d its length. Write m=min(d,H). Consider access resources supported inside B, each joining a distinct site of P to a distinct accessible exit, which either lies at that same site (trivial access) or is off P. Their private open interiors avoid P and the base, and the endpoint joins to selected outward directions are distinct. Each offers a real simple through interval whose signed cost is <=A/2. A singleton path of length <=A/2 qualifies, as does an arbitrarily long interval with small signed cost. Independence is for this very family: no assumption that an arbitrary set of neighboring vertices can be given disjoint access routes.

First handle the case when B contains two or more base sites. Choose two of them minimizing their distance in the base. A shortest base route joining them has no further vertex of B, since any intermediate base contact of B would give a shorter such pair. Its length is <=L. Their intrinsic shortest route in B has length >=H: if it visits additional base contacts, a portion between consecutive contacts is a proper passage, and edges with both endpoints in the base are not included in this exterior region. Thus this gives a genuine distant exit pair with a singleton compatible return of signed cost <=L. This case is already useful; the following descent is not needed.

Otherwise B meets the base in at most one site. At most one resource uses that site (by disjointness); omit it. If the site is on P split the remaining resources into the two sides of it, as in section 1. Attach the selected actual outer flank to each remaining resource. The resulting arms attach at distinct real base leaves, and the proper passage condition (2) holds. Importantly the exterior arm intervals may be enormous; their signed costs alone matter.

Fix 0<epsilon<=1 and choose

  A=floor(epsilon m/2000),

assuming

  L+ell(H)+q+20 <= epsilon m/2000,
  q <= A/4,   epsilon m/2000 >= 2.                           (7)

These inequalities ensure (4). Bound (6), with the possible extra bin, is at most

  (9d/H+2) C(H,L,A) <= (11d/m)·4(L+A+ell(H)+20)
                   <= epsilon d/4.                          (8)

Indeed the last product is at most 88 epsilon d/2000; the looser displayed constant is deliberate.

Call a resource cheap if its full joined arm has signed cost <=A. If a family has at least epsilon d such low-signed **inner** resources, at least 3epsilon d/4−1 of its arms must be expensive after joining the outer flanks. For every such expensive arm the outer flank has signed cost >A/2. On that flank the signed cost is at most its bare ordinary length plus the sum of the shortest central turn lengths (weak chain intervals contribute -1 each, not a positive large price). If every central turn length were <=A/(4q), that outer signed cost would be at most q+A/4<=A/2, impossible. Thus along that distinct outward direction lies another active central block whose accessible diameter exceeds A/(4q).

As the outgoing arms belong to different directions of the retained contact tree, the new central blocks can be selected **distinct**, one for each expensive direction. This is a genuine multiplicity statement for the actual tree, not a count of repeated high-degree target names. Orienting the tree away from an arbitrary parent direction loses at most one of them.

In particular, if the original family has at least epsilon d resources, there are (under (7) and for epsilon d sufficiently large) further outward central blocks of accessible diameter

  > A/(4q) >= a min(d,H),     a=epsilon/(16000q),              (9)

the last inequality using the floor bound A>=epsilon m/4000. There are at least two eligible directions before excluding the unique inward direction. The result works for bounded-length unit approaches or signed-cheap interval approaches; it does not upgrade an arbitrary access path to an interval.

## 3. Finite descent to a far sparse-access center, with no long-return-price assertion

Suppose the same retained tree contains an initial central block with accessible diameter >D, with D<=H. Root the tree at that block. At each visited center choose a geodesic between accessible exits realizing its largest accessible diameter d. If it contains multiple base sites, the cheap-return alternative of section 2 terminates the procedure. If there is no family of at least epsilon d pairwise private accesses of signed cost <=floor(epsilon min(d,H)/2000)/2 to distinct accessible exits, terminate with that geodesic. Otherwise section 2 supplies an expensive outward direction leading to a strictly further central block, distinct from the parent direction, with diameter >=a min(d,H). Continue.

The descent takes at most q central steps because it goes strictly outward in one bounded-length retained incidence tree. It is not an iteration of arbitrary overlapping paths or of virtual gate identifications. At every visited center

  min(d,H) >= a^q D.

Consequently the estimates (7) apply at every step if

  D >= C_epsilon (L+ell(H)+q+20),
  C_epsilon=ceil(32000 q/(epsilon a^q)).                     (10)

This also ensures enough eligible directions after the single inward one and the possible base-site deletion, since epsilon d is large. The terminal outcome is one of:

* a genuine pair of exits at distance >=H with independent outside singleton return of price <=L; or
* a genuine central geodesic P of length d>=a^q D such that there is **no** family of epsilon d disjoint access resources of the indicated signed-cost cap to distinct accessible exits. Trivial accesses then imply fewer than epsilon d direct accessible exit sites on P.

If a starting center has a rich bank, the argument actually supplies many distinct outward subtrees in which the descent can be repeated separately, with the same depth bound. We only use existence of one terminal center. If the final sparse-access center is not the largest in its tree, its outside return can still be expensive. We make **no** claim of an O(d) signed return there unless an independent comparison bounds other central turns relative to its d. The singleton-return case is the genuine cheap exterior conclusion.

The sparse bank condition bounds *distinct, independently realizable* low-signed-cost accesses. It does not bound all marked feet of B, every access of unbounded signed cost, the total number of exits off P, or paths that reuse an exterior contact. Thus ordinary Menger's theorem by itself cannot be used as a length-constrained disjoint access certificate.

## 4. Adapt the existing two refinements to deliver the required scale separation

Here is a quantitative use at the genuine relative-gap source under the earlier smaller-body availability hypothesis. Let L0=L be the original physical low-core diameter bound and G0 the original gap. Put H=floor(G0/3), use the earlier fixed R and q=2R+3, choose D0,D1,D2 successively, with

  D_i=ceil(C_epsilon (L_i+ell(H)+q+20)),
  K_i=(2R+2)D_i,
  L_1=20K_0,  L_2=200K_1.

These choices are nondecreasing, and D_i>=L_i. Assume the explicit, very large separation condition

  H>=72,    G0>10^6 K_2.                                    (11)

For fixed epsilon,R this is an additional sufficient condition on the gap. In particular it holds eventually if G0/(L+log G0) grows without bound. It is not licensed for ordinary finite ratios.

Use the existing first stopping-level proof of [returned exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/returned_exits.md), but with exit test D_i and local low hulls depending on K_i. At each level perform the depth cuts, discard the augmented two-direction centers as there, then trim to surviving real leaves **before** the distance test. If an accessible pair exceeds D_i in some active central block, stop the refinement and use its retained incidence tree. Otherwise build the low hulls with length cutoffs 10K_0 at level zero and 100K_1 at level one.

For this adaptive choice the quantitative checks of the original two-level proof still apply:

* At level zero the fixed outer flank cost for tested pairs is <=K_0, base diameter <=L<=D0. At level one fixed cost <=K_1 and current base diameter <=20K_0<=20K_1. Thus hull cutoffs 10K_0, 100K_1 respectively exceed fixed return plus 2D_i, exactly what the preceding-power band argument needs. The available pair construction and physical disjoint flank argument are unchanged.
* Each induced low hull has diameter <=twice its cutoff. Proper minimum losses at each refinement are at most K_i+D_i plus its cutoff; their sum is less than 204K_2. Condition (11) keeps proper minima >=G0/2 after the first refinement and >=G0/3 after the second. Hence uniform H works at every level.
* If no level stops, all active center distances are <=global D2 and all fixed costs in the one-, two- and three-interval tests are bounded by the original 300K_2 allowance. The resulting equal pair powers and impossible triple sum are exactly the earlier third-shallow-passage obstruction. No artificial price is assigned to a discarded direction.
* In the zero-exception count and whole-circuit comparison of the earlier proof, all now-short turns are bounded by D2, base and unit fragment diameters by the original global K_2 allowances. Depth counts, charges and marks are unchanged, and total fixed shortest-turn cost of each relevant projected circuit remains <=30K_2. The link width and band upper tests follow from (11) with those global bounds. The original zero-exception contradiction therefore applies. This imports that physical topology/cut theorem; it does not rely on contracting distinct contacts into an actual vertex or on the base containing every arbitrary path.

Thus there is a stopping level i with an actual accessible exit distance >D_i. The retained tree of that block has the required q depth, its base diameter <=L_i, and the actual proper passage minimum >=H. Also D_i<H by (11). Apply section 3 with its own L_i,D_i. We obtain the cheap-return or sparse-access alternative on a geodesic of length at least a^q D_i, which is large relative to L_i+ell(H). This is the reason for using different thresholds across the two refinements: selecting a block just beyond a common fixed global threshold need not make the last low hull small relative to its geodesic.

All uses of smaller ordinary two-lead intervals are precisely those of the original gap gates. Multi-contact central blocks in the resulting theorem are **not** promoted to ordinary two-terminal bodies. This still has an inconclusive structural alternative, but it removes the possibility that every sufficiently distant selected geodesic is saturated by cheap independent accesses to its inherited contact tree.

## 5. Joint absorption on an actual contact-tree passage

There is a related useful arithmetic restriction that preserves full menus of inexpensive-gap central turns. On a fixed actual leaf-to-leaf route through a retained tree and a fixed compatible base return, let the independent chain intervals plus all fixed costs form an interval [u,v] of width w=v-u. For each traversed central block B_i, keep its exact actual menu between the two specified exits, with true minimum d_i, maximum b_i, largest gap g_i. The center supports are disjoint; this is one path in the incidence tree, not a sum of independently chosen ancestor returns that overlap.

Start at [u,v]. Whenever a center has g_i <= current width+1, add the whole menu, maintaining a full interval, and enlarge width by b_i-d_i. Repeat to stagnation. Let I be the absorbed centers and J the remaining ones. Use only the minima of J. The resulting physical cycle interval must have excess <=-3:

  v-2u + sum_{i in I}(b_i-2d_i) - sum_{j in J}d_j <= -3.

Every blocked center now has an **actual** gap g_j> w+sum_{i in I}(b_i-d_i)+1, so by [Pass 392](Pass-392.md) (unit edge case) it contains a genuinely large chordless exchange cycle, isometric outside its common flanks. This is stronger than declaring each center with initially large gap unabsorbable. Under Mabel's separate [damaged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/damaged_margin.md), with z_i actual internal deficient sites counted for that turn and fixed absolute delta,K, absorbed centers satisfy b_i-2d_i>=delta d_i-Kz_i. Hence

  delta sum_{i in I}d_i <= 2u-v + K sum_{i in I}z_i
                           + sum_{j in J}d_j -3.

In particular for an individual far center with compatible actual return of width at least its largest true gap minus one, full absorption gives b<=2d+sigma-3, sigma=2alpha-beta; the damaged margin then implies Kz>=delta d-sigma+3. A small signed return together with sparse defects cannot support the whole menu. Failure of this conclusion requires either actual damage or a true internal gap large enough to outgrow the reserve. Neither a general bound on z nor a bound on all signed costs of access paths follows from section 3; this is a separate necessary constraint.

## 6. Internal arithmetic addendum: charge by actual child multiplicity

A background arithmetic review of [Pass 393](Pass-393.md) gives a modest further improvement to the compact expansion, independent of the structural result above. Let S=M²+1, J=max(G,S), T=M²W, as there. A proper child's raw designated lower endpoint l is at most the baseline lambda of its containing actual slot (all other raw bases and joins are nonnegative). The qualifying trimmed interval at that slot gives lambda+1<=W. This uses the bound on exact qualifying widths; it does **not** require the entire untrimmed sum of raw intervals to have width <=W.

At a branching refinement of k retained children the fixed price is <=M²+k: count the bare logical edges, plus one extra ordinary interface per nonbare logical slot in addition to the k interfaces charged to children. Their combined number of bare and nonbare logical edges is <=M². The added baseline is therefore <=S+k(W+1). A unary refinement adds at most S+W (its advance start <=S and new raw base <=W). Before a final overshooting refinement the cumulative term growth is <2J. Since a branching increases term count by k-1 and a unary by one, the number of intermediate refinements is <2J and the sum of k over intermediate branchings plus number of intermediate unary steps is <=4J. Thus their baseline cost is <=8J(S+W). Pay the first branch separately at T, initial unary prefix <=128ST+S, and a last overshooting refinement separately at <=2T. This gives

  D <=132 ST+8 J(S+W).

The unchanged two-bank inequality p<=3D+4 applies to a large frontier. At a frozen small frontier, all pending maxima <=M² and unary maxima <=S, so p<=D+2JS. The pure unary shared leaf has gain <=S. Thus, taking the minimum with the earlier bound when useful,

  **p <=512(ST+J(S+W)) <=2^76 M^35**

under the same prior W<2^32 M^17. The exponent improvement alone does not establish any independent circumference ceiling and is included here to maintain the exact internal ledger, not as a separate claimed breakthrough.

## 7. Controls and precise limitations

Run `node Pass394Control.js`; compare `Pass394Control.json`. It tests synthetic arm ratios, actual pairwise cycle interval arithmetic, millions of four-power equalities, peeling and multibin counts, clustered examples that require the signed-cost allowance, adaptive thresholds/descent inequalities, the child-count charge, and partial actual integer sumset absorption. The synthetic prices, access names and tree counts are not presented as actual physical bodies or a Lean certification.

The structural target next is the remaining far sparse-access block. Sparse *short or low-signed-cost* disjoint access is not sparse total damage: a large set of marked feet may reach accessible exits only by long, expensive or mutually interfering routes. A new physical marking/return argument must bypass or exploit those routes, or transfer enough bounded unit changes to exact cycle closure. The earlier persistent distinct-linkage theorem applies to a maximum logical circumference cycle, not automatically to this selected central geodesic. No full transfer or unrestricted bound is claimed.
