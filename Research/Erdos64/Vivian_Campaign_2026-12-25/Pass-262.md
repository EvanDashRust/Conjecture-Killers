# Pass 262 — mixed identification/edge completion of small cores; arbitrary-degree pocket audit

**Status: OPEN.** This is a new exact finite-order conditional descent, not an unconditional solution or a bound for every small core. The graph-construction argument is written out below and independently tested; the modular arithmetic, collision prohibitions, optimized physical deficit union and square-free weighted pair budget were also compiled in Lean 4.38.0-rc1 without sorryAx. The entire graph construction is not Lean-certified.

## 1. Mixed-cost modular completion

Let K be a nonempty finite simple dyadic-free graph with minimum degree two. Let P be all its bivalent vertices; every unmarked vertex has degree at least three. Set s=|K| and d=|P|. Assume there is an odd integer m>1 and a potential phi:P→Z/m such that for every distinct pair of marked sites a,b, **every actual simple a,b path** in K has length congruent to phi(a)+phi(b). This condition includes paths passing through other marked vertices. If no path exists the corresponding assertion is vacuous.

A permitted pair of ports a,b has one of two prices:
- 0 if phi(a)+phi(b)=0 mod m: identify those sites.
- 1 if phi(a)+phi(b)=-1 mod m: insert an edge between the sites.

These prices are mutually exclusive. Potentials may be the same or different; they are not assumed to have order two. There are two completion theorems.

**Single-copy completion.** If there is a perfect pairing of P into distinct pairs, each permitted with cost 0 or 1, perform exactly those operations. If z pairs have cost zero, the result has s-z vertices, minimum degree three and is dyadic-free.

**Two-copy completion.** If there exists a bijection pi:P→P such that every pair (a,pi(a)) is permitted, take two disjoint copies of K. Match left a with right pi(a). Identify zero-cost pairs and join unit-cost pairs. If z pairs have cost zero, this gives a finite simple dyadic-free graph of minimum degree three on 2s-z vertices. No repeated sequence of copies is needed, even for arbitrarily many ports.

Proof of simplicity, including simultaneous identifications:
1. Each identification class consists of exactly two distinct ports and all classes are disjoint. A same-copy zero pair cannot be adjacent, because its price 1 would contradict phi(a)+phi(b)=0. It cannot have a common neighbor, because price 2 would give the same contradiction (m>2). Between copies neither obstruction is possible initially.
2. A duplicate original edge between two merged classes would supply two original unit edges, say a-c and b-d, where a,b and c,d are zero pairs. The unit-edge conditions give phi(a)+phi(c)=1 and phi(b)+phi(d)=1, but zero-pair conditions make the sum of all four potentials zero. This contradicts 2≠0 mod m. This excludes every duplicate original edge between two merged classes, even across the copies.
3. A unit connector joins ports that are not identified, because the matching spends every port once. In the same copy an existing edge would give sum 1 instead of -1 mod m, contradiction. Across copies the original edge is absent. Unit connectors form a matching, so no duplicates between them occur.
4. Consequently a merged vertex has degree four, each edge-completed one degree three, and all other degrees are unchanged.

Proof of cycle preservation: Let C be a simple cycle of the completed graph. Lift its original-graph edges uniquely to their original labeled copy and original endpoints. At each merged vertex where consecutive lifted edges switch endpoints, insert a zero-cost switch. New unit edges are cost-one connectors. If there are no switches or connectors, C lifts to a simple cycle inside one original copy. Otherwise cut the cycle at all switches and connectors. The remaining runs are genuine simple paths in original K copies, with distinct marked endpoints. Runs cannot be empty: each port is used by exactly one pairing; at a zero-cost switch the two incident original edges both exist. Simplicity of the quotient cycle prevents any repeated original vertex within a run. Its entire length is the sum of these actual run lengths and the joining edge costs. Its residue is the sum of all endpoint potentials plus connector costs. Each joining event contributes zero by the permitted-pair condition, since each path endpoint occurs once at an event. Hence its length is divisible by the odd m. Such a length cannot be a power of two. Internal cycles were already dyadic-free. This proves the assertions.

**Consequence for the small-core escape route.** At an unrestricted order-minimum counterexample with host order N>2s, no induced K satisfying these potential and pairing hypotheses can occur. It is immaterial whether K's boundary has high physical edge incidence or whether the original host contains the constructed gluing. The new graph is itself a smaller unrestricted comparison. In a qualifying core with a fixed finite order the bound 2s-z is finite and does not depend on the number of bivalents. For d=1 the potentials are unconstrained by pairs; choose zero and identify the bivalent vertices of two copies. This independently justifies exactly 2s-1, including the 5621 comparison in the principal branch at s=2811. For d=0 the original K already is the min-degree-three comparison.

For d=2, the rule gives three simple modular tests: if all terminal path prices p obey p≡0 mod m, choose both potentials 0 (two identifications); if p≡-1, choose both -1/2 (two joins); if 2p+1≡0, choose 0 and -1/2 (one identification and one join). The orders are respectively 2s-2, 2s, and 2s-1. No claim is made that every core has such congruences.

## 2. Exact residue matching criterion in linear time in the modulus

For odd m arrange the residues in the order 0,-1,1,-2,2,...,(m-1)/2. Consecutive sites alternate permitted unit and zero costs; there are loops at the two ends (cost zero on residue 0, cost one on the final residue). This list contains all residues exactly once, and exhausts the maps r→-r and r→-1-r.

Let n_i be the number of ports of the ith residue. For a two-copy perfect matching, count the number of matches in each direction between adjacent residue classes. Across each initial segment of the path, row demand equals column demand, so the two directional counts on its boundary edge must coincide, call that value x_i. Conversely any such nonnegative integer flows and endpoint loops can be assigned to the distinct labeled ports explicitly. Thus the exact feasibility criterion is

    x_0=t, 0<=t<=n_0,
    x_i=n_i-x_{i-1}>=0 for 1<=i<=m-2,
    x_{m-2}<=n_{m-1}.

Each x_i is affine in t with coefficient alternating +1,-1. Intersect the resulting lower and upper integer bounds. This is an exact integer interval, not a heuristic Hall test or a search over d! permutations. Construct the assignment by spending x_i ports in each direction and the remaining ports at the endpoint loops.

For a single copy the same equations hold with undirected pairs between adjacent classes, and endpoint loop counts n_0-t and n_{m-1}-x_{m-2} must be even (each loop-pair spends two ports). This is equivalent to d even and an integer t in the interval with t≡n_0 mod 2. The criterion also characterizes when this particular local method fails: either the two-copy interval is empty, or the parity test blocks the single copy. It does not rule out a different completion, non-affine path spectra, or unrestricted #64.

## 3. Refine the principal branch's repeated-neighbor budget

In an arbitrary finite simple graph J on W, for a nonempty U⊆W record k_v=|N_J(v)∩U| for every v∈W\U. Retain exactly the exterior vertices with k_v>=2, forming V=U∪{v:k_v>=2}. Then

    b(V) <= sum_{u∈U} (3-deg_J(u))_+ + |{v∈W\U : 1<=k_v<=2}|,

where b(V) is the truncated induced-degree deficit sum. Each old vertex loses at most one deficit unit per omitted contact edge, and each omitted exterior vertex has at most one such contact. An included exterior vertex has deficit at most (3-k_v)_+. Therefore an exterior label touching the union once or twice costs exactly at most one unit and one touching it >=3 times costs zero, even if the actual physical edge cut is huge. The bound is an upper bound, which can be strict due to retained exterior-exterior edges and surplus old degrees.

Applied to the principal branch's [truncated transfer at 5b9106d](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b9106dcc43bbd2f9429ebd73275d2ab7d03f7c7/Research/Erdos64/work/astra63/truncated_transfer.md), this improves the generic +3q cost to +q (omit singleton Q labels rather than always including them), preserving the crucial zero cost of Q labels repeated across three disjoint pieces. The volume bound remains s<=|V|<=s+q+2|I|. The exact threshold 8425 for f(n)>6 is independently integer-checked. The small piece cutoff 2808 is unchanged.

New local consequence at an unrestricted order minimum G of minimum degree three: any nonempty U with at most one weak exterior label (one or two distinct contacts) yields b(V)<=1. If b(V)=0, V itself is a smaller min-degree-three witness when proper. If b(V)=1, the unique bivalent site gives a doubled witness of size 2|V|-1 by section 1. Since G has no square, any two old sites have at most one common exterior neighbor. With u=|U|, writing a_2 for number of exterior vertices touching exactly twice and a_3 for those touching at least three times gives a_2+3a_3<=binom(u,2). Under the assumed at-most-one weak label, a_2<=1 and |V|<=u+floor((binom(u,2)+2)/3). Thus if

    2*(u+floor((binom(u,2)+2)/3))-1 < |G|,

every nonempty U must have at least two weak exterior labels. This uses actual vertex incidence rather than a potentially much larger physical edge cut. It does not force every core to contain such a U.

## 4. Additional audit of the anchor-density step

The external result used by the principal branch is correctly scoped: Liu and Montgomery, [A solution to Erdős and Hajnal's odd cycle problem](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf), Theorem 1.1/Corollary 1.3, guarantees a dyadic cycle at sufficiently large average degree. A graph formed by a single fixed power-length menu of pairwise disjoint physical interiors on anchors Y is simple (duplicate pairs would close a dyadic) and dyadic-free (any dyadic skeleton cycle physically lifts to the same length times the common power). Its edges are therefore O(|Y|). The external theorem is applicable to this particular skeleton; it does not assert #64 at degree three.

At an actual order minimum, one can eliminate the unspecified Liu–Montgomery constant in that step: if |Y|<|G|, every fixed-power pair graph is 2-degenerate. Otherwise it has a nonempty induced minimum-degree-three subgraph strictly smaller than G; minimality supplies a dyadic which lifts to G as above. For |Y|>=2, this gives at most 2|Y|-3 edges per price (delete vertices of degree at most two, reserving the final two sites). There are only eleven power prices 2,4,...,2048 up to 2809. Consequently the total volume of good pieces is at most 2808*11*(2|Y|-3), with the zero/one anchor edge cases trivial. In particular the written anchor-density implication for an order minimum has an explicit coefficient independent of high-degree sites and external average-degree thresholds. This variant does not replace the external theorem in the arbitrary-host (not order-minimum) statement.

The new principal commit [7385874](https://github.com/EvanDashRust/Conjecture-Killers/commit/73858749767b9ff91e1016b9ef8792595a0749ba) reports separate three-port turn, budget, and nonbipartite assembly controls; it does not purport to close the arbitrary-degree stable-modulus dependency or the small-core escape. I reviewed its description and diff, not independently replayed its scripts. The main principal proof still depends on stable modulus/prescribed-anchor routing, two-compatible-slot selection and nested-spoke construction. The present audit formally establishes the local deficit estimate, numerical comparison and anchor compression; it does not yet certify those deep dependencies.

## 5. Verification

Independent Python checker ModularCoreCompletion262.py: exhaustive residue multisets through eight ports at odd moduli 3,5,7,9,11 compared with independent bipartite augmenting matching and single-copy recursive pairing; independently reconstructed physical graphs with actual path-residue checks, enumerated all simple cycles, checked graph simplicity, degree and exact order; independently tested truncated deficit charge and the numeric threshold. Physical control fixtures intentionally have original K4 cycles; the check concerns every new/crossing cycle and does not claim a dyadic-free minimum-degree-three example.

VivianModularLedger262.lean is self-contained (Lean Std); its root crossing_not_dyadic verifies the cycle-length ledger after physical decomposition, and the roots no_parallel_zero_pairs, no_zero_pair_loop, no_shared_neighbor_zero_pair, no_duplicate_unit_connector, optimized_site_cost, optimized_site_cost_min, truncated_loss_le verify the arithmetic of those obligations. This is not a Lean proof of the graph quotient itself, nor the whole principal transfer.

**Actual receipts.** 107,779 residue multisets: 6,596 cross feasible, 3,591 single feasible, 3,005 double-only. 81 physical builds (19 single-copy, 62 two-copy), 118 identifications; all 8,127 internal and 272 crossing cycles enumerated. 12,000 randomized deficit controls, strict in 2,121. The new Mathlib-based `VivianTruncatedPocket262.lean` certifies the actual graph inequalities optimized_deficit_union, exterior_pair_budget, paid_weighted_size_bound and small_weak_contact_pocket. These roots and the arithmetic roots were replayed in a fresh kernel: **6,842 transitive declarations**, three standard axioms only, zero unsafe/partial/sorryAx. This is a standalone replay of the new modules, not a cumulative replay of Pass 261 or of the principal branch.
