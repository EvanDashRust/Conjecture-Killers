# Pass 328 — Effective small-region reduction at fixed slot cost and bounded skeleton degree

28 December 2026 UTC. **Finite written reduction under named earlier inputs; finite controls.** This pass removes the independent bounded-passage-price assumption from the expanding case of [Pass 327](Pass-327.md) and then uses it to break *any* bounded-degree, fixed-circuit-cost rigid skeleton into explicitly bounded pieces with arbitrarily small total loss of anchor stars. The bound on the piece size does not depend on the size of the original skeleton. In particular the sparse-separator alternative of Pass 327 is now an effective finite extraction, not a repeated assumption that separators remain small at each level. A potential pays for the cut vertices of large branching components without multiplying the boundary loss at each recursion.

We give a finite certificate search for the bounded-degree fixed-cost branch. Its termination uses a localized form of Mabel's written [controlled skeleton theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/controlled_skeleton.md); the verification of an empty round needs only the new finite extraction and named earlier finite inputs. The search is not evaluated. Neither unbounded degree nor uncontrolled cost feedback is solved. No unrestricted ceiling or proof of the conjecture is claimed.

## 1. Model

Let Q be an actual simple 3-connected rigid torso in a dyadic-free full two-terminal body of physical order below the one-defect minimum N. See [the physical model](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_geometry.md). All usable slots are complete private expansions, a bare unit edge or a series of real two-port children with the actual joins. The parent is virtual. Discard a prescribed set D0 of at most d0 logical sites including both parent endpoints (d0 is fixed). Any additional omitted slot must have both ends in D0. Let Δ bound the maximum degree of Q, and suppose every actual simple logical circuit C off D0 satisfies

    sum_(e in C) p_e <= L |C|,                         (1)

where p_e is the largest real passage length in that slot, and L>=1 is fixed. By the [fixed-data circuit test](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/nested_success.md#a-circuit-test-that-survives-a-fold) this holds with L=J(1+1/δ_slot) if every slot of maximum exceeding J supplies a full interval with excess >=δ_slot p_e. The signed lowest-route bound sum(η M_e+z_e)<=|C|+K0 also implies (1), with L=1+(1+K0)/η, since p_e<=1+M_e. The constants are fixed before the extraction.

Every nonbare slot is assumed to have a genuine pair of selectable physical lengths differing by one or two, as given by the [two-port difference input](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_geometry.md) and the actual sum-and-join rule. The two prices may initially be enormous; we do not assume a bounded pair.

Use the unevaluated returned constant A>=1 from Mabel's [effective embedded-loss comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/effective_embedded_loss.md). Its premise on a physical graph of order <=N is that any nonempty subset off a marked set Z, with at least three other sites, has at least three distinct outside neighbors; the conclusion is n<=A(1+|Z|). Round A upward to an integer. No property of a graph with the virtual parent physically inserted is used here.

## 2. Two finite graph facts

**Every block inherits expansion.** Let W be connected, of vertex expansion α in (0,1], meaning |∂S|>=α|S| for 1<=|S|<=|W|/2. For a nonbridge block B of W, every component of W−B has exactly one attachment in B. Assign each such component to its unique attachment; this partitions W into fibers indexed by B. For S⊆B of size at most |B|/2 put T=∂_B S. The union of the fibers of S has outside neighborhood T in W. If this union has order <=|W|/2, then |T|>=α|S|. Otherwise take the union of fibers of B−(S∪T). This union has order <=|W|/2 and outside neighbors contained in T. It has at least |S|−|T| sites. If it is empty the desired bound is immediate; otherwise expansion gives |T|>=α(|S|−|T|). In either case the induced block B has expansion at least α/(1+α)>=α/2. This is true for arbitrary blocks, not just a giant block.

**Large prices force long detours.** Let B be a simple 2-connected β-expander on b sites. For any edge e, B−e is connected, and its outside neighborhood for a set of size at most b/2 decreases by at most one. Grow a ball from either endpoint of e in B−e. Until size at least 2/β (or more than b/2), connectivity adds at least one vertex per round. Thereafter each round grows by factor 1+β/2 until exceeding b/2. Two such balls meet. The detour plus e is an actual simple circuit of logical length at most

    32 β^(-1) (1+ceil(log_2 b)).

This generous bound follows from log(1+β/2)>=β/4 for 0<β<=1. By (1) and positivity of all prices, each p_e is bounded above by L times that length. Thus even if the slot order or its maximum price was not bounded beforehand, the full passage menu in a large expanding block has a polylogarithmic price cap. No price of a bridge is inferred.

## 3. The finite decomposition theorem

**Theorem.** For fixed Δ,L,A,d0 and rational 0<ε<=1, there exists an explicitly computable K=K(Δ,L,A,d0,ε) such that any Q as above, of order n>=K, admits a deleted set D containing D0 with |D|<=εn, all components of Q−D having order less than K. This assertion depends on the written hypotheses of Pass 327 and the embedded-loss coefficient; it is not a growing-law compactness conclusion.

Define

    h(m)=1+ceil(log_2 m),  δ=ε/[4(Δ+1)],  α(m)=δ/[8 h(m)^3],
    C=8A,  Qamp=1+Δ C,
    R(m)=C_R h(m)^4,
    C_R=ceil(max(10000,Δ,16A,1024 L/δ)).

Take K large enough so that, for all m>=K,

    m/[1+Δ/α(m)] >= R(m)^1000,
    h(m)>=2C,
    2+ceil(log_2(8 h(m)^3/δ)) <= h(m)/(2 Qamp),       (2)
    d0[1+Δ h(m)] <= ε m/2.

These are finite computable threshold conditions, not an oracle search over graphs. For example set K=2^H. Use 2^(h−2) as a lower bound for m on each integer h level. The polynomial on the right of the first inequality has degree at most 4003 in h, with nonnegative coefficients; its ratio at consecutive h is <=(1+1/h)^4003<2 once h>=8006. The third inequality follows eventually by logarithmic domination (one can replace its left side by 3+log_2(8/δ)+3 log_2 h, whose ratio to h decreases for large h). The last inequality is linear versus exponential on h levels. These observations give a terminating integer search for a sufficient H using rational upper bounds on logarithms; no numerical output from this astronomical cutoff is asserted.

Process induced connected components W of Q minus the vertices already deleted. Stop processing a component of order m<K. Write t(W) for the number of original Q edges between W and already deleted vertices. It is positive for any nonempty W, since D0 is nonempty and Q is connected. All components sharing an old deleted label still count their respective incidences separately.

### Sparse cut

If W has S with 1<=|S|<=m/2 and |∂_W S|<α(m)|S|, delete Z=∂_W S and process the surviving components. Charge |Z| against the vertices of S. Each vertex subsequently charged in this way lies in an induced component of order at most half that at its preceding charge. The subproblem on the other side can be large, but its vertices did not pay for this cut.

### Expanding component

Otherwise W is an α(m)-expander. Take a vertex-weighted centroid of the block-cut tree of W (each joint counted once at its articulation node; all other sites at its block node).

An articulation centroid would have at most Δ branches each with <=1/α(m) vertices, since each has a single exterior neighbor in W and size <=m/2. This contradicts the first inequality of (2). Thus choose a block centroid B. Its off-block components each have order <=m/2, one attachment, and consequently order <=1/α(m). There are at most Δ per attachment, so

    b=|B| >= m/[1+Δ/α(m)].

In particular B really is 2-connected, not a bridge. Every off-block component has an original edge to Q−W, since otherwise its lone attachment would disconnect Q. The distinct branches are private, so their number is <=t(W). The number of B sites adjacent outside W is also <=t(W).

By Section 2 the block B has expansion at least α(m)/2. Every actual slot in B has maximum price at most 64 L α(m)^(-1) h(m)<=R(m). Also α(m)/2>=1/R(m)^2, ceil(log_2(2b))<=R(m), Δ<=R(m), and b>=R(m)^1000. These are exactly the scale hypotheses of Pass 327.

Let k be the number of nonbare B links. Apply the embedded-loss bound on the actual bare-edge graph of just the B anchors, marking the B sites adjacent outside W, all attachments of off-block components, and both ends of every nonbare link. Every other anchor retains its complete Q star, so any tested set retains at least three distinct exterior neighbors by the original 3-connectivity. This graph is physical and has order below N. Therefore

    b <= A (1+2 t(W)+2k).                             (3)

If t(W)<b/(8A), then k>=b/(4A) since b>=4A. Thus k>=R(m)^330 by (2) and the choice C_R>=16A. The real menus of these marked links have the required short step, and Section 2 bounds *both* selected prices. The weighted-expander theorem of Pass 327 would produce a simple physical dyadic through B. Because this is forbidden, the expanding case necessarily satisfies

    b <= C t(W).                                     (4)

Delete all B anchors and recurse on the off-block components, each of order <=1/α(m). This is a different kind of deletion than the sparse cut: it can cost many vertices at one step, but (4) pays for it with actual previous boundary incidences. All new components have h at most h(m)/(2 Qamp) by (2).

### Amortized charge (why the boundary does not blow up)

At all stages give an active component W potential h(|W|) t(W). Include stopped components in the potential or discard their nonnegative potential. Removing a set Z inside W leaves old boundary incidences on surviving vertices and adds at most Δ|Z| new ones. At a sparse cut the total potential increase is at most Δ h(m)|Z|, since sizes do not increase. At an expanding deletion the total number of surviving boundary incidences is at most Qamp t(W), and all surviving components have h at most h(m)/(2 Qamp). Their total potential is at most h(m)t(W)/2. Its drop is at least C t(W)>=b by (2),(4). Thus every expanding deletion is fully paid by the decrease in potential.

Sum the inequalities over the whole recursion. The initial potential is at most Δ d0 h(n). The sparse deletion cost plus any potential increase is at most

    (1+Δ h(m))|Z| <= δ(Δ+1)|S|/[8 h(m)^2].

For a single charged vertex the positive integer h values at its consecutive sparse charges strictly decrease, even if there are other expanding deletions or sparse cuts not charged to it in between. Hence its sum of inverse squares is <2. The total sparse charge is at most δ(Δ+1)n/4=εn/16. The total count of deleted vertices, including D0, is therefore at most

    d0[1+Δ h(n)] + εn/16 <= 9 εn/16 <= εn.

All operations strictly reduce each processed component; the recursion terminates. This proves the finite decomposition. In contrast, simply counting attachment losses at every level without the potential would produce an uncontrolled multiplicative factor.

## 4. Actual bounded-size regions with nearly all stars

For a stopped logical component W, retain its anchors and restore the complete slots of its internal **nonbridge** links. Mark the sites adjacent to D and both endpoints of each omitted bridge. There are at most 2t(W) bridges: contract the nonbridge components of W to a tree. Every tree node of degree at most two has an original edge to D, since Q is 3-edge-connected and D0 is nonempty. The branching nodes number at most the leaves. The same bound covers a single contracted node. Thus the number of marked anchors in the restored region is <=5t(W). Summing over all the stopped W gives <=5Δ|D| marked anchors, while at least (1−ε)n anchors survive. Apart from the marked anchors, each physical vertex retains its full original star. No large-price bridge is retained.

Every restored link lies on a logical circuit of length <K in W, so its maximum passage price is <=LK by (1). Use the [Pass 325](Pass-325.md#transfer-from-longest-terminal-price-to-block-order) explicit bound U(P) for the order of a full two-port child with maximum terminal path length <=P; the one-defect comparison is licensed in each child. Alternatively use Mabel's bounded-price order lemma. Take P=ceil(LK). A composite slot has at most P children, whose longest path lengths sum to at most P; its actual joins have nonnegative length and identifications only reduce its sites. The deliberately generous bound

    F_slot(P)=P[U(P)+2]+2,
    F_region(K)= K + Δ K F_slot(P)

bounds the full physical region. This uses no bound on the ratio of slot order to passage price. Each retained slot is restored *entirely*, not merely at its maximum-length path. The physical regions are disjoint and every unmarked anchor's logical star is also full. Their marked ratios relative to logical sites have weighted average at most 5Δ ε/(1−ε). At least one nonempty region attains that upper bound. All subsets of its logical vertices away from its marks with at least three other sites have at least three distinct exterior neighbors, inherited from Q.

This produces actual bounded finite regions with arbitrarily low relative anchor damage at fixed Δ,L,A,d0. It is not a proof that such a region has no two-site cuts among its private slot interiors. The embedded-loss theorem cannot be applied to the whole physical expansion as though it were 3-connected.

## 5. Finite certificate search for the fixed signed-cost branch

The following provides a correctness reduction for a finite exhaustive test. Fix rational η>0,K0>=0, Δ,d0 and A. Use L=1+(1+K0)/η. For integers s>=2 take ε=1/[20Δs] in Section 3 and compute K_s and F_region(K_s). Enumerate all finite **abstract** partial skeleton/slot graphs with logical order r<K_s and physical order <=F_region(K_s), testing:

* Simple logical graph of maximum degree <=Δ; a marked set Z, |Z|<=r/s; every unmarked logical vertex has degree >=3. Every nonempty subset off Z with at least three outside logical sites has at least three distinct exterior neighbors.
* Each real slot is a bare edge or a private series of full two-port children and actual allowed joins as in Section 1. The full physical graph is simple and dyadic-free; all nonanchors and unmarked anchors have full degree at least three. Each nonbare slot has the required real one-/two-step choice. The signed cost inequality holds for every logical circuit. Each slot maximum obeys the computed cap.
* There is no one-defect witness *anywhere* of order at most the physical order of this candidate. This condition is a finite graph enumeration, not an assumption about the value of N. A found witness, separately verified, would itself give a counterexample by the wedge equivalence.

This is a finite but impractical enumeration. On the first empty round return K_s. If an actual large torso with these fixed data existed, Section 4 supplies a region satisfying every row, with |Z|/r<=5Δε/(1−ε)<1/s. It is of order strictly below N because it is physically a subgraph of the original body. Consequently any verified empty round proves n<K_s for the specified branch. This certificate verification needs the finite extraction above and named finite inputs, not the termination argument below. One must still compute the constants and evaluate a round to obtain a numeric cutoff.

**Termination input and transfer audit.** Mabel's controlled-skeleton result (linked at top) gives a qualitative bound r<=C_(Δ,η,K0)(1+|Z|) in the embedded bounded-degree setting. For using it in this search one needs its localized version for the abstract predicate just stated, since the unknown original torso is not enumerated. The following are the relevant ambient-use checks:

* Every unmarked logical subset with at least three exterior sites has the same three-neighbor premise used in the weighted patch and remote fan packing. Pad Z by at most three logical vertices to cover the small-complement exceptions. A node of the bridge forest of degree at most two must meet padded Z; this follows from the same premise. All physical stars off the flagged anchors are full by the slot tests.
* The comparisons in the [weighted patch proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/weighted_patch.md) use the order license: every fixed-size fresh comparison is below N along an unbounded sequence of these candidates, by the last finite test. Pruning missing slots and marking their endpoints preserves the logical boundary property. Their private interiors and the full-star condition outside flags are literal in the predicate. No actual completed marker is used in a cycle or path-price test.
* In the last step of the controlled-skeleton proof, suppose a bounded physical set U containing an anchor x has at most two exterior sites, with no flag in U. For each exterior site that is an anchor remove that anchor in the logical graph. For each exterior site inside a slot remove one endpoint of that slot other than x. At most two logical sites are deleted. The remaining logical reachable set at x stays in U: every remaining slot traversal has a physical realization missing the exterior sites, since any slot containing one of those sites was disabled. The reachable anchors avoid all flags. Along a growing sequence there are at least three exterior logical sites outside the bounded set. This violates the three-neighbor property. This supplies the anchor-protection step without a phantom completed torso.

These checks identify why the controlled-skeleton argument is local to the partial graph; I have not independently replayed the full analytic proof of its underlying fan, line and stable-expansion lemmas. **Under that localized written theorem**, termination follows: if every round were nonempty, one candidate per s would give |Z|/r→0. There must be at least one mark by the full-star and last-order conditions, so r>=s and r→∞. This contradicts its qualitative loss coefficient. The empty-round verifier itself remains valid even if the localized termination input needs further repair.

This is an effective path to a bound at **fixed degree and fixed signed price cost**, not a procedure deciding the unrestricted conjecture. In particular the upper threshold in a lowest-route violation changes its cost parameters; there is no established self-consistent choice of A_route. An arbitrary degree bound for lowest rigid torsos has not been proved either. These dependencies cannot be removed by increasing the threshold after the certificate has returned.

## 6. Independent controls and collaborator status

[Pass328Control.js](Pass328Control.js), [receipt](Pass328Control.json) check expansion inheritance and short detours on 1,100 synthetic connected graphs, 3,010 blocks, 8,895 detours, and 1,100 centroid configurations; 42 paid branches and 120 bridge forests of synthetic induced subgraphs of 3-connected hosts; 20,000 boundary-potential transitions and 20,000 shrinking sparse-charge histories. These are finite controls of the graph and accounting claims, not a model check of the giant thresholds or of the conjecture. The recursion and finite certificate are written mathematics, not Lean certification.

Mabel advanced to [be10d47](https://github.com/EvanDashRust/Conjecture-Killers/commit/be10d47fe700c45975281d98f3c0a84c3f5bcb9d). Her [fixed-slot ceiling](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/fixed_slot_ceiling.md) now integrates the untagged and all tagged regimes **under fixed slot parameters and their prepared growing-law hypotheses**, including the exact continuing and finite-template cases. I read her integrated proof, scope warning and selected finite/junction transfer audits. Her own [finite scope](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/finite_scope.md) explicitly says that the result is not an unrestricted finite ceiling: the qualitative bound B(J,δ) does not provide a self-consistent route threshold or an evaluated finite certificate. The present independent finite extraction addresses part of that issue at bounded degree. It avoids the growing-law assumption in the correctness direction of a finite test, but depends on the fixed constants and leaves its computation unevaluated. Eastern 55ced8d and Clarence 83e9975 unchanged. Main at start e2df377. The unrestricted vertex ceiling is still open.
