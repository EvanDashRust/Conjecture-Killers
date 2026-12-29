# Pass 496 — Pay the exact-route power budget in the original core, not in its decorations

29 December 2026 UTC. Follow [Pass 495](Pass-495.md). The important new point is a quadratic **physical core** support inequality that is insensitive to the order of private restorations. Earlier exact-route packing gave a quadratic lower bound on the *decorated* region, which could be paid entirely by enormous private sides. We transfer this bill back to actual core vertices unless an explicit bank of inflexible/high-ratio restorations carries a quadratic maximum-price bill. We also give a polynomial local bound on spare power arms without a uniform physical restoration cutoff. Neither result is an absolute upper bound on arbitrary minimum order.

## 1. A true-price budget on any connected retained core support

Use the actual finite comparison of Pass 494, including the common apex v and private full restoration groups at actual bivalent sites. The cap in the definition of F is never a physical edge. For a chosen group at w let A_w be its actual terminal path menu, p_w=max A_w, and

    E_w=max{u-2l: [l,u] is a nonempty full integer interval in A_w}.

Fix constants 0<delta<=1, C>=1. Call a selected restoration **controlled** when

    E_w >= delta p_w - C.                                     (1)

The individual order of a controlled group need not be bounded. For genuine ordinary-slot restorations with a common fixed ratio bound H, the theorem of [Pass 453](Pass-453.md) supplies (1) with delta=c_*/H (decrease it to at most 1) and a fixed C: for sufficiently large maxima p it gives E>=c_* min A>=delta p; in the bounded remaining range use the singleton minimum and enlarge C. Include direct unit restorations by the same enlargement. No claim is made that arbitrary hanging geometry is an ordinary slot. Alternatively (1) itself can be checked directly without any ratio theorem.

Let X be any connected actual subgraph of F, with m distinct physical vertices. Choose a set of restoring joints in X, at least two distinct original joints. Their selected private sides are all outside F, so the interval-pair and mixed fixed-price tests of Pass 495 apply to any simple path in X. Let G be the controlled set, D the other selected joints, and

    P_D = sum_(w in D) p_w.

Use the full menus of the chosen sides, not restricted menus of one chosen path. We prove

    sum_(w in G) p_w <= (C |G| + m + C + P_D)/delta.           (2)

If there are at least two controlled marks of nonnegative E, their closed metric balls in X of radii E are disjoint and each costs E+1 sites (geodesic to another mark). Thus their total positive surplus is at most m, by exactly the Pass 495 proof now in the smaller connected support. Negative surpluses only improve the total. If no controlled mark has nonnegative E, there is nothing to pay.

For the remaining singleton case compare the sole nonnegative-surplus mark i to any other selected mark j. If j is controlled, E_j>=-C and a shortest path of X has length t<=m-1. The pair test

    t >= E_i+E_j+3

gives E_i<=m+C. If j is not controlled, use any fixed actual path in its side, of price c<=p_j. The mixed test gives

    t >= E_i-c+3,

and hence E_i<=m+P_D. These are real cycles: X paths avoid the side interiors, and both sides are private. No uniform surplus bound on uncontrolled groups is being used. In all cases the positive surplus bill is at most m+C+P_D; summing (1) proves (2). When there are at least two nonnegative controlled marks (or none), the additive C+P_D in (2) may be deleted. The condition of two distinct selected marks really matters; a completely isolated singleton menu might be arbitrarily expensive.

In particular if every original restoring site is controlled and there are at least two of them, their **total true maximum price** is O_(delta,C)(|F|), irrespective of total physical side order. This uses no Pass 494 constant Q_B and no self-referential choice of a size cutoff.

## 2. The localized actual arm ledger

Consider a simple physical path in F with a bank of selected genuine power-length arms to v at distinct internal positions. Each arm stays in F up to its final original restoring joint, then uses a path in that joint's selected private group, finishing at v. Allow a direct arm at its own joint. Suppose every F vertex on these arm prefixes occurs at most twice, and every original restoring group's interior is used by at most two of the arms; more specifically no selected joint is the final joint of more than two of the arms. These are the actual multiplicities supplied by the unused-branch construction for exact pieces below.

Let X be the union of the selected route and all the selected actual F arm prefixes, with m=|V(X)|. It is connected. Let p count selected power arms, and select precisely the distinct restoring groups at their final joints for the sum in (2). For p>=3 there are at least two selected joints. Any prefix of zero length is legitimate and contributes no edge; every prefix of positive length is a real simple path. Thus the sum of the physical arm costs a satisfies

    sum a <= 2m + 2 sum_(all selected w) p_w
          <= A m + 2C/delta + B P_D,                          (3)

where

    A = 2 + 2(C+1)/delta,       B = 2(1+1/delta).

Indeed the sum of F-prefix edge counts is at most the total visits to F vertices, at most 2m. The final side costs are at most twice the sum of their maxima. Apply (2) and |G|<=m. Crucially P_D counts only the distinct uncontrolled sides **actually reached** by this selected bank, not all possible expensive groups elsewhere in the graph. This avoids losing track of the physical branch or charging a group twice as an independent source.

## 3. Quadratic physical-core support for exact terminal pieces

Let F be an actual exact terminal piece of common through length d, and assume all its original bivalents have exception-free full private restorations as in Pass 494. It may have arbitrarily large restorations and arbitrary actual degrees subject to the exact-piece comparisons. Use the [exact decomposition and unused-branch comparisons](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/exact_line.md#parallel-parts-and-the-unused-branch) and the [both-ends arm theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion). Every simple terminal route has p=d-1 internal positions. Each receives one real selected arm with power cost (including 1 and 2). For an actual bivalent use its own private restoration, with the genuine positive power supplied by the fold in Pass 494. For another position choose one of its traversed parallel parts and use the real unused alternative's power arm from that pole, avoiding the opposite pole.

For completeness the physical accounting is as follows. Distinct unused alternatives of the traversed parts have disjoint interiors, even for nested selected parts: the nested part belongs to the chosen alternative of its ancestor. They miss the interior of the actual selected route. The arms supplied by the unused-branch comparison finish in a group at an **interior bivalent** of that unused branch, not at either outer pole. A simple path to the apex can enter at most one private restoration; it enters at its original joint, then must finish at v because it cannot leave again through that same joint. Only the two selected endpoints of a single unused alternative might use overlapping prefixes or the same final private restoration. This is a matching of possible conflict pairs. Hence every F vertex and every final original group is used at most twice across the bank, as required for (3). This does not assert disjointness within a matched pair.

For every other pair of selected positions i<j the sum j-i+a_i+a_j is not a power, because it is the length of the actual simple apex cycle closed by their two arms on the physical route. Use the [matched-pair tail recursion](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/power_extras.md#tail-recursion) with L=1 and n_positions=p. There are at most r=floor(p/2) exceptional pairs, so its s=2p-r-p+2 is at least p/2+2. It gives

    sum a >= (p/2+2)^2/8 - 1/2 = p^2/32+p/4.

Combining with (3) proves the localized alternative for d>=4:

    (d-1)^2/32 + (d-1)/4 <= A m + B P_D + 2C/delta.            (4)

This applies to a selected bank on **every** terminal route; m counts only the actual original-core vertices in the route plus its genuine arm prefixes. If all final restorations are controlled, the right-hand price term P_D vanishes. Thus

    |F| >= m >= ((d-1)^2/32 + (d-1)/4 - 2C/delta)/A.          (5)

The few smaller lengths are immaterial and need no two-joint assertion. Previous quadratic order payment counted decorated supports; here the quadratic bill is on the physical core ALONE, in the uniform bounded-ratio regime without any bound on decoration orders. It works as well when a mixture of very large restorers satisfies the same affine interval condition directly.

In particular the exact-core subclass with |F|<=K d^(2-epsilon), for fixed K and epsilon>0, and uniformly controlled restorations, has uniformly bounded d and then bounded |F|. This is a conditional finite ceiling without a restoration-size cutoff. More generally whenever the real core support X is subquadratic in d, the uncontrolled sides reached by the arm bank must have total maximum-price mass Omega_(delta,C)(d^2). If an independent true maximum cap P is available on each such side, (4) gives

    |D| >= max(0, ((d-1)^2/32+(d-1)/4-A m-2C/delta)/(B P)).

Round up to an integer when applying it. The estimate concerns selected, actual, distinct side occurrences, not the number of menu values or logical labels. With no bound on those side maxima it does not infer a large number of bad joints.

## 4. Local spare arms have a polynomial price bound, not merely finite order

There is a second useful gain in the exact structure. In any exact piece of through length k satisfying the binary flattened decomposition from exact_line, every simple physical path **starting at one of the two poles** has length at most k^2. This geometric bound is independent of its total physical order.

Proof by induction on k. A single link is immediate. In a flattened series composition, a simple path starting at the first pole traverses full passages in consecutive initial children (cost their actual lengths) and at most one final partial child of length j. It cannot return across a used separating pole. The inductive bound gives at most k-j+j^2<=k^2. For a parallel part k>=3, each of its two alternatives begins and ends with a real unit edge and has an exact middle of through length k-2. A pole-rooted path staying in one alternative has length at most max(k,1+(k-2)^2): either it traverses that alternative, or after its initial lead it ends in the middle. A path can pass once through the opposite pole using one full alternative, then make a partial passage in the other. It cannot return to either visited pole or enter a third alternative. Therefore the total is at most k+max(k,1+(k-2)^2)<=k^2. This proves the asserted upper bound. It is a bound on pole-rooted paths only, not on arbitrary internal-to-internal detours.

Now take a parallel part of common through length k all of whose original internal bivalent groups are controlled by (1). Each genuine branch contains at least two such interiors by the exact decomposition. For any interior bivalent i choose a different interior bivalent j. Both lie on true terminal paths of length k; a route via the same pole bounds their actual distance within the part by 2k. Their pair test gives E_i<=2k+C-3 because E_j>=-C. Thus each of these groups has maximum p_i<=(2k+2C)/delta. An unused-branch power arm supplied by the finite comparison stays inside that alternative until its last actual restorer; it avoids the opposite pole. Its core prefix has length at most k^2 by the pole-rooted path lemma. Its final side costs at most p_i. Consequently one can take the local spare-cost function

    C_spare(k) = k^2 + (2k+2C)/delta.                         (6)

No uniform global decoration cap is involved, no finite census of whole decorated parts is needed, and the selected arm does not use any poor exterior group. The actual comparison remains strictly below N as in the inherited theorem. This supplies an important local compactness input of [the adaptive exact-slot theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/adaptive_slots.md#exact-slots-with-a-local-bound-on-spare-arms). It does not by itself bound the chosen direct power at every original bivalent or prove the long-prefix exclusion with arbitrary costs. Using the extra actual-volume bill to eliminate those large exact nested pieces remains the next step.

## Controls and status

[Controls](Pass-496-controls.js) independently check the metric surplus/price ledger including the mixed singleton case, and enumerate rooted physical paths in complete small binary series/parallel exact fixtures to verify the quadratic rooted path bound. [Receipt](Pass-496-controls.txt). The synthetic metric ledgers do not assert existence of dyadic-free graphs for their parameters. The finite series/parallel fixture checks impose exact terminal length but not dyadic exclusion. The inherited graph-level exact decomposition, spare-arm comparison, interval theorem and matched-pair tail recursion are cited written inputs, not independently Lean-replayed here. The general congruent pieces with nonexact slots and the unrestricted absolute vertex ceiling remain open.
