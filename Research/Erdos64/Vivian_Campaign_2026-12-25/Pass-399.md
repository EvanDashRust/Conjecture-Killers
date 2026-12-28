# Pass 399 — linear physical minimum pressure, whole-slot gap chambers, and descent from a bounded marked core

28 December 2026. Written structural arguments with independent finite controls. A large relative gap now has an immediate physical/logical scale dichotomy, and the low core of the first relative-gap body cannot cut through any outgoing private slot. In the bounded-contact marked-gap branch of Pass 398, sufficiently few original marks and no far exits imply a finite compressed opening; a growing gap there must descend into a genuinely private ordinary constituent with a growing **immediate logical circumference**, not simply a large abstract price. The unrestricted ceiling remains open.

Inputs pinned to Mabel's d65c30835b3a493399e7f88c6b4bc1e23ee806ed: [charged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/first_body_pressure.md), [bounded relative gaps and linear chosen-width bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bounded_gap_singleton.md), [physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/general_pole_geometry.md), [two-level gates](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/two_level_gates.md), [refined exit count](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/refined_exits.md), and [radius law](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/radius_N.md). These are written dependencies, not additional Lean verification.

## 1. Minimum-price pressure on an actual logical circuit

Consider a genuine opened atom with all its outgoing slot menus R-bounded, R>=1. A nonbare slot e has complete raw extrema d_e,p_e, an actual weak interval [l_e,2l_e+1] (l_e>=d_e), and the cited charged margin

    p_e-2d_e >= gamma*p_e-(1+gamma),    0<gamma<=1.

Since the same extrema also have p_e-2d_e>=1 from the weak interval, by a convex combination with weight 1/(2+gamma) on the first inequality each nonbare slot satisfies p_e-2d_e>=eta*d_e, where eta=gamma/(2+gamma). Bare slots cost one.

Fix a simple logical circuit C, with b bare slots and sum S of minima of its nonbare slots. Let D_C be the largest of those nonbare minima (zero if none). Build an actual interval of circuit prices by adding the nonbare slots one at a time, starting with width zero. If current width w has w+1>=4R d_e, absorb its whole menu if possible; otherwise absorb the full initial component ending at x before the first gap >w+1. Since x>(w+1)/R>=4d_e, its excess x-2d_e>2d_e pays at least eta*d_e. Whole-menu absorption also pays eta*d_e. Every such step contributes width at least d_e. When w+1<4R d_e, use [l_e,2l_e+1] instead. It gives positive excess and increases width by at least d_e; its possible lost margin is at most eta*d_e. No choices in distinct slots conflict on this circuit.

As in Pass 398, the sum of minima of all the weak choices is at most (4R+1)D_C: before the final such choice the entire width is below 4R D_C, and the last minimum is at most D_C. Adding the b bare slots therefore gives an actual circuit interval of excess at least eta*S-eta(4R+1)D_C-b. In the dyadic-free host its excess is <=-3. Consequently

    d(C)=S+b <= (1+1/eta)b + (4R+1)D_C - 3/eta
              <= (1+1/eta)|C| + (4R+1)D_C.                (1)

This local estimate uses true minima, not the sum of all maximum options. For an entirely bare circuit use the final relaxed estimate directly; no identification or virtual edge has been introduced. The loss depends only on the largest minimum on this actual circuit, not a logarithmic exception count multiplied by a large price.

Now let M_A be the logical circumference of the particular opened atom (not the maximum over the whole derivation). The cited bounded-gap width theorem, whose width proof uses circuit tests, gives every chosen weak width <=400 R C_gamma M_A, with C_gamma=(1+gamma)/gamma. Thus D_C<=400 R C_gamma M_A. Define

    K_R = 1+1/eta+400 R C_gamma (4R+1).

In particular **every actual simple logical circuit has sum of physical slot minima <= K_R M_A**. On a nonbridge logical block, any two anchors lie on a simple circuit within the block by 2-connectivity. Their shorter minimum-cost arc is an actual physical path of length <= K_R M_A/2. More precisely it is bounded by half the right side of (1) for that circuit, useful even when M_A is very large.

For an ordinary body whose immediate opening is rigid and whose outgoing slots satisfy these hypotheses, its actual terminal minimum is therefore at most K_R M_A/2. In this comparison the maximum circumference of a deeper descendant is irrelevant. The ordinary first-singleton derivations have no parallel node below the stated smaller-body interval comparisons (two nonbare alternatives or one and a unit already give a dyadic). This is an immediate local linear minimum bound, not a bound on the true maximum.

## 2. Absolute and relative gap origins at linear scale

Take a least relative-gap ordinary body X with a raw gap x=L to L+G, G>RL, of order at most the least weak-singleton failure. All strict ordinary bodies used below have the smaller-body interval and R-bound licenses. Every actual slot throughout its derivation has an R-bounded **full** menu, since sums of positive R-bounded menus and nonnegative bridge costs preserve this property.

For an absolute route-menu gap exceeding all constituent gaps use the single-ear exchange lemma of [Pass 392](Pass-392.md). There are two physical logical routes differing on one simple circuit C, with shared part F and alternative arcs A (low), B (high), and the gap g satisfies

    g+(p(F)-d(F)) <= d(B)-p(A) <= d(C).

Using (1) gives an **absolute bound K_R M over the whole derivation**, where M is the largest logical circumference. Indeed each raw body gap is either no larger than the worst constituent gap or is witnessed by such a circuit; at a series sum the same maximum-gap transfer holds. Induct over the actual derivation. This improves the fixed-ratio absolute-gap bound from a product of width and circumference to a linear one without a bound on any true maximum. It is not a gap-free bound when no fixed relative ratio is given.

At X itself, the stronger hypothesis G>RL directly forces the crossing: every individual simple logical terminal route has an R-bounded price sum, so if it offers some value <=L all its values are <=L. Otherwise all are >=L+G. There is both a low and a high route, connected by the shared-prefix exchange procedure. Its crossing circuit C has

    G <= (1+1/eta)|C| + (4R+1)D_C.                         (2)

Therefore a large gap cannot be a small logical exchange unless an actual slot on that circuit has a large **minimum**. For example, if |C|<=G/[2(1+1/eta)], then D_C>=G/[2(4R+1)].

Each nonbare slot on C is a genuine chain of k ordinary children with at most k+1 real unit joins. Each child has an interval of excess at least three; the whole chain offers excess >=2k-1. Every other slot on the same circuit can contribute at least minus one. The dyadic avoidance bound gives 2k<=|C|-3. Since the chain's actual minimum is the sum of child minima plus joins, some child has minimum at least D_C/k-2. Applying Section 1 to that child forces its **own immediate opened atom** to have circumference >=2(D_C/k-2)/K_R. Thus a bounded-length crossing circuit with a growing relative gap passes a large-circumference obligation to a strictly smaller ordinary constituent. For growing |C| this estimate must keep the divisor k; do not assert the child has a circumference comparable to G independent of the circuit.

## 3. Slot-aligned low cores and the genuine signed return cost

At the same first R-gap root, a simple logical terminal route gives the independent full slot sum. If it offers a low path its entire sum is low, as just proved. Every physical vertex and edge of a slot can occur on some actual simple path between its two anchors: each ordinary block is 2-connected (for an edge, add the terminal marker solely to prove existence of a common circuit), and its consecutive chain pieces admit independent terminal paths. No marker is paid in a physical length. Hence the union S of all low physical paths is exactly the **whole physical restoration of the subgraph of low logical routes**. No outgoing private slot can have its interior sliced by the low core. Conversely any physical path with anchor ends projects to a simple logical path because an open slot has just its two contacts, so this assertion is an equality, not only containment.

The exterior components with their contacts in S consist of whole unused slots and logical sites. In particular the real contacts are actual anchors. A logical nonbridge block expands to a physical 2-connected graph: deleting a site within a slot separates at worst its two portions, which can reach surviving anchors via the block's bypass; deleting an anchor uses connectivity of the remaining logical block and every remaining open portion reaches a surviving end. Each physical block node on a logical bridge is either one of its ordinary chain blocks or a unit bridge, and has only two real directions unless an inherited mark lies inside that slot. With all marks on anchors, such nodes cannot be genuine central blocks. Thus a genuine central block in this exterior tree is itself a whole restoration of a nonbridge logical block.

The same statement applies to a gate sub-base when its tested-pair path menus have a gap (H,Q) with Q-H>R H and its tested ends are anchors. For each tested pair, any logical route meeting the low side is entirely low. Thus the low hull is a restoration of whole slots, regardless of how many distinct tested pairs were used. The inherited mark sites at retained incidence directions are anchors: a logical-bridge slot has no interior contact or retained branching site, so its ordinary chain is suppressed without leaving a false mark in its interior. The low hull is induced by the cited disjoint-flank proof. Central blocks at the next level are consequently aligned as well.

For precision, alignment of the **root** requires only G>RL. At the subsequent gates the cited proof gives a forbidden middle between H_i and G_i-K-D, where H_i<=100K, G_i>=G/3 and K=(2R_depth+2)D. The stronger size condition G>10^6(R+1)K suffices for every such gap to exceed R H_i. Require it in addition to the original gate-constant inequalities to use alignment at those later levels. Here R_depth=10^9 is a tree-cut parameter, not the actual menu ratio. One must not infer this extra margin from a bare first departure G>RL. The result applies unconditionally at level zero and at a later level whenever its actual hull gap passes the stated test.

There is an improved return construction at an aligned far central block B (at level zero, or further levels aligned as above). Within any aligned logical turn, use a shortest path **in logical edge count**, not in maximum or minimum physical price. Every nonbare slot on it offers its interval of signed cost 2l-(2l+1)=-1, and each bare slot contributes +1. The total signed cost is at most its logical length, no matter how huge the lower physical price.

Use the actual retained tree flanks as in returned_exits.md. Their distinct real leaves, outside-B support and first-contact truncations remain the same. For each other central block encountered choose such a logical route between the indicated exit anchors; truncate at the first base contact if needed. Because the base is a whole-slot restoration, this truncation is at an anchor and never cuts a chosen variable slot. Noncentral chains use their original weak intervals (or unit edges). If B contains just one base contact, select it as one of the far pair; if none, the two flanks attach at distinct real tips. Use a shortest logical connection in the aligned base. If B has two or more base contacts, choose a pair minimizing their logical distance in that base; the connecting route has no other B contact, hence lifts independently of B. These are actual physical returns, with no virtual identifications.

Let D_log bound the accessible-exit logical distances in the **other** central blocks visited by these flanks, L_log the diameter of the projected current base, and q=4R_depth+10 a safe bound on the total number of tree-turn and chain steps of the flanks. We then obtain an independently compatible outside interval with

    sigma <= q(D_log+1) + L_log.                             (3)

This can be far smaller than the physical diameter estimate in Pass 394, e.g. when all other logical turns remain short but their physical minima are enormous. If the selected physical geodesic has length d and the right side is o(d), (3) supplies the cheap-return hypothesis of Pass 398 even if the return's lower price is huge. If the logical overhead is instead macroscopic, a genuine visited center or base has large logical distance. For a current basis wholly inside an original opened atom, Section 1 further says any such aligned central block with a small logical circuit through its two far anchors must have a large private minimum on that circuit. None of these steps supplies the patch-tiling or sparse-damage hypothesis automatically.

## 4. The bounded-contact marked-gap branch has a finite reduced topology and descends to an ordinary child

Use the marked-gap construction of [Pass 398](Pass-398.md), section 4, with all original defect sites in the low core and z0 counting them together with the two actual terminals. Assume 2<=z0<=10000, the original gate constants at parameter D>=L, G>A D, and that the three-level test has **no** genuine far block at threshold D (so B_far=0). These assumptions are separate from Section 3's alignment. The physical construction here may be applied to a marked gap patch not aligned to the original slots at all.

The new count gives T_0+T_1+T_2<=1300 z0. At R_depth=10^9 the total initial depth-cut degree <=20T_0/R_depth is less than one, so its integer cost is zero. There is no far or formal-only central deletion, since zero formal leaves were initially present. Thus p_1=0. At level one the same estimate implies zero cuts and p_2=0. The cited T_2<=9p_2+3B_far gives T_2=0. There are no off-base regions at that level. The optional width cut of the conservative original proof also has integer cost at most 21(T_0+T_1)/R_depth<1; it is empty. There is no pruning, and the retained compressed graph H is the actual connected 2-connected graph formed by compressing just the genuine noncentral nonbare chains. The cap 10000 is chosen so these integer conclusions hold with the *existing* depth constants; extending it needs a rechecked larger depth parameter, not just a change to the final inequality.

There are at most 40(T_0+T_1) compressed nonbare chains (the alternating-tree incidence-degree bound is 20 times its leaf count; the looser factor allows both levels). Each link is one real two-contact serial chain of ordinary bodies, and all such interiors are mutually private. Remove their interiors and their compressed edges in H, keeping every anchor and every physical unit edge. Call this actual unit graph U. In the original width-cut proof the retained small priced chains are bridges of the light graph; removing those bridges cannot increase the distances within the resulting components. The remaining large chains were already excluded there. Thus the cited diameter bound for the light graph gives each component of U unit diameter <= r_* = ceil(n*1000 K F^R_depth), using the conservative n,F of refined_exits.md. We take the upper scale of all possible selected bands rather than the value of the unevaluated width cut. This is a finite function of D alone for the fixed depth parameter.

Mark the z0 original sites and the ends of every nonbare chain. Their union has size <= z0+80(T_0+T_1)<=104001 z0. Every unmarked unit site is full in U by the construction's degree check (we removed no other incidences). Each component has a mark, since a component with no marks would itself have minimum degree at least three and order below N. Thus every site in U is within radius r_* of this marked boundary. The written radius theorem, applied to the *physical unit graph*, gives

    |V(H)|=|V(U)| <= B_*
    B_* = max{4, k_(r_*), ceil((C_(r_*)+1)*104001 z0)}

with its constants C_r,k_r. If N<=k_r, the original marked block already has order smaller than k_r; otherwise all the finite tests through k_r hold by definition of N. This uses no order comparison on a graph with compressed dummy slots. Neither radius coefficient has been numerically evaluated here (Pass 330 gives a finite-program route to that evaluation). The claimed bound is on the retained unit topology, not the expanded physical order.

Every chain edge belongs to a simple circuit of H, because H is 2-connected. Using the actual excess for its k ordinary children as in Section 2 proves k<=(B_*-3)/2. In particular the number of private ordinary constituents in this marked-gap decomposition is bounded just in terms of D,z0. Physical size of each is unrestricted so far.

Now suppose the actual marked gap G>R L, with every ordinary constituent strictly below the globally first R-gap source and below the smallest weak-singleton failure (or with those exact smaller-body comparisons otherwise licensed). Each compressed chain has a full R-bounded price menu. All terminal paths project exactly to simple paths in H. A high route exists, and its full menu has minimum >=L+G. Since that route has at most B_*-1 edges, some slot of its route has minimum at least (L+G)/(B_*-1). If this exceeds one, the slot is a nonbare chain. Its actual price includes at most k+1 unit joins, so one of its private ordinary children has raw terminal minimum at least

    (L+G)/B_*^2 - 2.                                       (4)

Section 1 for that child's immediate opened atom now gives its logical circumference at least

    (2/K_R)*((L+G)/B_*^2 - 2).                             (5)

For fixed D,z0, R and charged margin, an unbounded gap in this branch therefore forces an ordinary constituent with unbounded **immediate** logical circumference. The child is a proper physical two-port piece in the original marked gap patch. A minimum, not a speculative maximum, is large. Unlike the absolute price theorem, (5) does not merely infer a large circumference somewhere among all deeper descendants.

The outcome is a three-way reduction of a sufficiently wide marked gap on fixed low-core data: a genuine far center; otherwise a finite reduced topology with bounded gap if all its child openings are bounded; otherwise a strictly smaller actual ordinary constituent with a growing immediate logical circumference. Taking D fixed proves this for that far threshold. Taking D proportional to G/A makes B_* depend on G and one must not claim divergence in (5) without a fixed D. This isolates rather than closes the remaining arbitrary-degree problem.

## 5. Controls and unresolved work

Run node Pass399Control.js and compare Pass399Control.json. It independently checks the charged minima pressure, exact interval sums, true relative low/high route classes on small synthetic menu graphs, whole-slot support, prefix exchanges and their physical price inequalities, the nested gate ratio and zero-cut arithmetic, and the child-minimum extraction. The checks are not a construction of an admissible dyadic-free ordinary body, nor a Lean proof.

The next hard step is a bound on the arbitrary-degree logical opening appearing in the last alternative, or a genuine smaller-context reduction. In particular this pass does not use the fact that a proper ordinary child passes (W) as if it automatically had bounded order. It does reduce that unresolved branch to actual logical geometry at the producer of the large minimum. No unrestricted order bound, proof of Erdős 64, or counterexample is claimed.
