# Pass 351 — Robust maximum-scale bound and a degree-free separator charge

28 December 2026 UTC. **Written reduction using Mabel's new bounded-current-degree assembly, with independent finite topology controls.** Mabel has established a finite, unevaluated order bound when a maximum-scale atom is bounded in current logical degree and all recursive weak slot intervals are available. We extend its growing contradiction to any bounded-degree **fragment** of an actual atom with a long cycle and few damaged sites, not necessarily an original atom or a retained maximum-score rim. This gives a necessary lower bound on the number of distinct vertex-disjoint approaches from any maximum-scale cycle to high-degree hubs. The separator counts charge a retained site once, not the degree of an excluded hub. The new reduction is not the unrestricted bound.

## 1. Scope of the new bounded-degree result

At [Mabel's just-committed theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/recursive_width_bound.md), actual private derivations start with an ordinary full 2-connected dyadic-free body of strict order below the one-defect minimum N. Every nonbare slot at every stage must offer a genuine interval u>=2l+1; all bare edges have price one. M is the largest logical circumference of the **opened** atoms anywhere in that derivation, including dipoles of circumference two. For every fixed Delta and eta>0, a bounded-current-degree (<=Delta) opened atom having circumference >=eta M forces a finite bound on M. Bounded circumference forces bounded *all* atom orders, and the whole-body theorem then bounds physical root order. There is no degree condition on proper descendants of the qualifying atom. This is a non-effective existence bound under the recursive interval and preceding comparison dependencies, not a proof of their unconditional availability or of N=infinity.

The following strengthening isolates the precise additional damage tolerated by the same proof.

## 2. A fragment theorem, with a local hierarchy scale

Let R be the current opened simple rigid skeleton of such a derivation (remove the incoming marker st). For a subgraph K of R, keep only actual complete private slot expansions for retained edges. Call a retained vertex damaged if it loses any original logical incidence, and include every retained original marker end in the damage set. Additional marks can be included freely. Each unmarked logical vertex retains its entire original star. In particular its full physical star is retained after expansion, not merely its degree count.

Let M be any common upper bound on logical circumferences of the opened atoms below **all slots retained in K** and on logical circumferences of K itself. We may use the original derivation's global M, or this smaller local scale:

    M_K = max(circumference(K),
               largest opened circumference below any retained slot).

For fixed Delta>=3 and eta>0 there exist epsilon>0 and a finite threshold T with the following property:

    max logical degree of K <= Delta,
    K has a simple cycle of at least eta M logical edges,
    at most epsilon M distinct retained sites are damaged
                => M <= T.                                (1)

The constants keep the same comparison, recursive interval and geometric hypotheses as the new Mabel theorem. Equivalently no sequence with M tending to infinity and a positive fraction of the M scale covered by a cycle in degree-bounded fragments can have damage o(M). This is a fragment version of the growing theorem; it does not claim a fixed numerical epsilon from the stationary proof.

### Block localization without a degree charge

Consider a contrary sequence with M growing and damage z=o(M). Restrict to the block U of K containing the specified long cycle (first restrict to its connected component). Mark the damaged sites already in U. Every nontrivial dropped branch at an articulation of U contains a damaged site strictly away from the attachment. Otherwise its nonempty interior consists entirely of unmarked vertices with all original rigid stars and has just one exterior neighbor in K, contrary to 3-connectivity of the complete R. More explicitly, every nonempty set avoiding the marks has at least three distinct exterior neighbors as long as the original complement has at least three sites, since each lost incidence is marked and the opening marker ends are marked. Pad the marks by at most three sites of the long cycle if necessary to ensure the complement condition. Thus branches missing all marks are impossible. Mark each such attachment once. The disjoint dropped interiors pay for these new marks, so the total number of projected marks on U is at most z+3. The marked-neighbor hypothesis now holds in U, which is 2-connected and still contains the entire long cycle. No incidence degree of an omitted vertex appears in the marking charge.

Every logical pattern in U still expands to an actual subgraph of the original body of strict order below N. All full slots, their true menus, and the circumference scale of their lower hierarchy remain intact. The bound on M need only cover the retained slots, not any deleted sibling or a different branch of the root derivation.

### Select an eligible, truly optimal rim INSIDE U

If U is entirely bare, [embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/embedded_loss.md) bounds its order by an absolute constant times one plus the marked-site count, impossible since it contains a cycle of length >=eta M. Otherwise a nonbare edge of U outside the long cycle can be joined to two distinct sites on that cycle by the usual two-fan from its subdivision point, in U. The resulting proper ear through the nonbare edge plus the longer old arc yields an eligible simple cycle of length at least eta M/2. If the nonbare edge already lies on the long cycle, take the long cycle. Eligibility means a cycle with a nonbare edge or an all-bare even cycle.

Use the cutoff score of [score selection](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/score_selection.md): an edge with actual maximum p<=floor(M^(1/4)) has score p, and all other edges score one. Maximize total score over eligible simple cycles of U. The same per-circuit estimate in that proof gives the upper bound c_0 j+O(M^(1/2)) for any j-edge cycle, since it uses independent true prices on the circuit and the ordinary slot margin. Our eligible comparison has score at least eta M/2. The chosen rim consequently has m comparable to M and score O(m). Here optimality is **within U**, not merely an approximately longest rim retained after a deletion, and not assumed to be longest in logical edges.

### Reuse the full growing contradiction at the exact required hypotheses

The five steps of Mabel's assembled proof now apply to U and its chosen rim with o(m) marks:

1. [Degree-free rim tightness](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/degree_free_rim.md) needs only the M bound on current circuit lengths and the actual recursive descendants of slots used by a circuit. Every tested or rerouted circuit lies in U, and all its real slots are retained, with their independent prices and strict comparison order. No hypothetical marker or cut-incidence completion is used for a price.
2. The [logical fan and remote-return test](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/logical_fans.md) uses bounded degree, the three-neighbor condition off o(m) marks, the real order comparison, score-optimality and the comparable rim scale. All hold in U. At a topological completion the padded marks can be joined only for connectivity; it never supplies a through-price choice or a real edge of U.
3. [Price fragmentation](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/price_fragmentation.md) allows initial damage independent of the selectable small deletion fraction. [Rim flags](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/rim_flags.md) explicitly allow o(m) initial marks under these same neighbor, degree and comparison assumptions. They therefore give the two-level cuts, line-site transport and the at-most-two-ends law for the uniformly rooted chosen rim of U. Bounded-degree neighborhoods of these roots miss initial damage with probability tending to one. The finite-set three-neighbor property holds in the limit.
4. The finite true-price mean and ear control yield the hypotheses of [visible line transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/visible_line_transfer.md). The [score line closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/score_line_closure.md) uses the resulting relative line optimality, end count and price law. Its finite rerouting comparison needs only that competing cycles are in U and have the same score rule, which is true. Nothing requires U to have been an entire original rigid skeleton. Thus the single visible line is one-ended, 3-connected, with all complementary components finite and true maximum prices available.
5. The [true tile proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929/Research/Erdos64/work/astra63/true_tiles.md) explicitly allows o(m) original marks and actual physical realizations with full stars off the marks. Each fixed tile has its entire internal components and menus in a single finite pattern of U, expanded in full. Its lost-star charges use actual degrees (at most three deficit per marked site), not a bound on the number of omitted incidences. It realizes a simple actual dyadic cycle after tiling the finite eligible rim, including the separately checked all-bare parity case.

This contradicts dyadic avoidance in the actual original body. Hence no M-growing, o(M)-damage sequence satisfies (1). If no constants epsilon,T existed, take epsilon=1/i and T=i to obtain such a sequence, proving the stated positive existence threshold. The conclusion is non-effective in the same sense as Mabel's assembly. In particular it does not turn her conditional bounded-degree ceiling into an unrestricted numerical ceiling.

## 3. An actual high-hub approach count

Use an original opened atom R with a simple logical cycle C of length >=eta M, where M can be the whole derivation maximum. For fixed Delta>=3 let

    H={v in V(R): degree_R(v)>Delta},
    R_low=R−H,
    A=V(C)−H,
    B=N_R(H)−H.

Here B consists of distinct **low** neighbors of the high sites, even when many omitted hubs meet the same neighbor. Let nu be the largest number of mutually vertex-disjoint A-to-B paths in R_low. If A intersects B, zero-edge paths at the common sites count. Both endpoints count in the disjointness. We put no restriction on how many of these paths' B endpoints can be adjacent to the same high hub. These are ordinary graph paths, not claimed to be actual compatible passages within remote slots; the test is entirely topological.

By finite vertex Menger (or vertex-splitting integral max flow), there is a set Z of nu **low sites**, possibly including sources and destinations, meeting every A-to-B path in R_low. Build a bounded-degree fragment K as follows:

* keep all Z and every connected component of R_low−Z that meets A−Z, with all edges of R_low between kept low sites;
* restore the high sites of the original cycle C using **only its rim edges** involving these restored sites.

The entire original cycle is in K, including actual real edges between successive restored high and low sites. Every kept low site outside Z has all its original incidences: it cannot be adjacent to H, since it lies in a component meeting A−Z but missing B; and every low neighbor is in that same component or in Z. Restored high cycle sites have degree two in K, so max degree of K is <=Delta. Mark Z, the high restored rim sites, and the at most two retained opening marker ends. Thus

    #distinct damaged sites of K <= nu + |C∩H| + 2.        (2)

This charge is independent of how large the degrees in H are, how many high-high edges were omitted, or how many excluded incidences share the same contact. It also allows low neighbors of a huge omitted degree to be retained as marks without charging their lower neighbors. They are not deleted before applying the fragment theorem.

Applying (1) to K yields the following necessary condition in every putative growing maximum-scale sequence, under the same recursive weak-interval hypotheses: for each fixed Delta and eta>0 there is c(Delta,eta)>0 such that on **every** such long cycle, for sufficiently large M,

    |C∩H| + nu >= c(Delta,eta) M.                          (3)

If the left side could be o(M), (2) would violate the fragment theorem (using the original M as a valid bound on retained descendant circumferences). This is stronger than saying one maximum-degree vertex must grow. Unless linearly many rim sites themselves have degree above a fixed cap, linearly many disjoint low-side paths lead to high-degree hub contacts. In particular no o(M)-size set of low sites can separate the long rim from its high-degree environment. These are the independent approaches now targeted by the remaining arbitrary-degree argument. We have not bounded their lengths, prices, or hub-label repetitions.

There is a localized variant: if a long cycle and its retained degree-capped fragment have local hierarchy scale M_K rather than the larger global M, then (1) applies at that smaller scale whenever the cycle is comparable to M_K. The retained descendants, not the omitted high-degree branch, determine this hypothesis.

## 4. Two immediate degree-bill consequences

Define the total logical excess above the cap in R,

    E_Delta=sum_v max(0,degree_R(v)−Delta).

A greedy edge pruning makes R bounded-degree while preserving every edge of any prescribed simple cycle C: whenever some vertex exceeds Delta, delete a non-cycle edge incident with such a vertex. Such an edge always exists because C supplies at most two incidences at that vertex. Every deletion reduces total current excess by at least one, so there are at most E_Delta deletions. Each removed edge has at least one endpoint in the original high set H; its other endpoint contributes at most one new low mark. Thus the number of distinct degree-damage sites is at most |H|+E_Delta<=2E_Delta, plus two marker ends. All retained slots keep their true expansions.

Similarly simply removing H and restoring C's high sites with only their cycle edges charges at most |C∩H|+|N_R(H)−H|+2. Both are legitimate degree-capped fragments. Applying (1) gives, for every fixed Delta and eta>0 in an unbounded-M sequence of qualifying atoms,

    liminf E_Delta/M > 0,
    liminf (|C∩H|+|N_R(H)−H|)/M > 0.                      (4)

The first bound is on the integrated tail excess, not the sum of all incidences at high-degree sites. In particular a fixed number of diverging-degree hubs with total degree o(M), or any tail pruning with o(M) distinct marked boundary sites, cannot supply the exceptional maximum-scale atom. These consequences do NOT imply that the high-degree tail has a uniform positive lower bound as Delta increases: the constants can deteriorate arbitrarily with Delta. Ordinary first-moment degree integrability normalized by M does not by itself contradict (4).

For a possible next proof one should charge the paths of (3), not simply assert a uniform bound on degrees. For example a large group approaching one repeated hub could give many shortcut pairs on the scored rim; a dispersed group may produce a balanced active projection. Both would require further disjointness/price arguments. The present result is the rigorous alternative preceding such a split.

## 5. Independent checks and scope

[Control](Pass351Control.js), [receipt](Pass351Control.json). Synthetic graph controls start by testing 3-connectivity of 376 labelled small skeletons, remove one marker, then keep 1,128 cycles. For 2,988 cap tests the cycle-preserving excess deletion charged at most the stated number. In 2,988 high-hub separator tests (minimum separators enumerated and checked independently by integer vertex-split flow), the extracted fragments retained all 4,312 tested unmarked stars and passed the distinct-site charge. The block projection check passed on each; 1,861 cases restored high rim sites and 4,789 overlapping terminal incidences supplied trivial separator paths. These controls exercise topology only, not dyadic-free realizability, the stationary laws, or a new Lean theorem. No external scripts executed.

The new [bb3aafd](https://github.com/EvanDashRust/Conjecture-Killers/commit/bb3aafda5446d5bd8cb1427ac2a64bf9d3f25929) is a significant conditional advance for the upper-side campaign: the weak-recursive class is bounded at bounded current degree on the maximum scale, with no descendant degree restriction. I checked the five-step dependency chain, including the claimed finite comparison and the sparse-mark conditions in the flags and tile proofs; the full analytical assembly remains written with earlier computer-assisted dependencies, not independently kernel-certified. Our fragment result is a new transfer of the assembled growing implication, rather than a claim to have re-proved every dependent theorem. The main unresolved tasks remain the weak interval availability in an actual unrestricted minimum and the charged high-degree approaches in (3). The Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the start of the pass.

**Unrestricted ceiling open.**
