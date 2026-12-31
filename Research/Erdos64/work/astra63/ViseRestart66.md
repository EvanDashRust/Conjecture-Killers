# Operation Vise · restart 66

31 December 2026 UTC. **Unrestricted Erdős–Gyárfás remains open.** This note resumes [65](ViseRestart65.md) for the arbitrary-degree diameter and first bounded rounded quota, [64](ViseRestart64.md) for variable intervals, [63](ViseRestart63.md) for gaps and the auxiliary comparison and [62](ViseRestart62.md) for near-quadratic logical length. Older work is listed in [the dashboard](ViseFrontier.md). The arguments below are written proofs under their cited inputs, with separate finite tests. No end-to-end formal verification.

## 1. Physical gaps without a binary-height assumption

Use a true ordinary derivation strictly below the one-defect minimum N. Let M be maximum marker-free logical circumference in the derivation and w the starting physical interval width, raised respectively to three and one. At dd8cac8a the [rank-to-price transfer](rank_transfer_mesh.md) gives a common bound
\[
                   O_\eta(w+M^{1/2+\eta}+J)
\]
for all raw and whole slot minima, largest internal price gaps and the excess of each individual logical terminal path's actual minimum above its logical length. Here J is the largest gap in ordinary **logical** terminal lengths over rigid openings. No comparison between the full binary height and M is needed. The proof bounds the numerical number of independent large dense summands. At the first unresolved rank each template uses at most one term of that rank. This preserves the coefficient one in the gap bound along any descent. A full binary tree sustained at a much larger minimum a gives too many genuine reflections for one fixed price on a fair ray. The appeal to [linear starts](linear_consecutive.md) is to many starts of **fixed-length** runs.

With \(1\le w\le M\), the [finite strip partition §10](quantitative_strip_partition.md#10-a-variable-scale-and-the-width-dependence) gives the following bound up to an absolute unevaluated factor for J, hence also for the three physical quantities:
\[
                  M^{1-1/5000}
              +M\left(\frac{w\log^3(2+M)}M\right)^{1/50}.
\]
This is a power saving when \(w\le M^{1-\epsilon}\) at fixed \(\epsilon>0\). The logical theorem actually shortens any nonshortest terminal path with that bound on dropped undirected edges, using [opposite-pair exclusion](opposite_strip_exclusion.md) and [the old parity argument](held_links.md). At \(w=o(M)\) the [qualitative edit theorem](logical_small_edits.md) gives \(o(M)\) even on its liftable sparse-damage comparisons. Keep logical lengths and physical menus distinct. The rank transfer and the quantitative edits use the same original M, not the smaller scale of a chosen descendant.

* [Polynomial marked access](polynomial_marker_route.md) and [fixed runs](polynomial_fixed_runs.md) at d85e2d4e give r consecutive prices at cost \(O_{\epsilon,r}(M^{1-\epsilon/(2\cdot10^6)})\) in every sufficiently large raw or slot when \(0<\epsilon<1/8,\ w\le M^{1-\epsilon}\), for each fixed r. This does not give a run of length proportional to its start.
* [Exterior levels](exterior_levels.md) at 7292be78 allow arbitrary connected deletions anywhere. If q counts exterior pieces and z inner sites with lost star incidences, intrinsic diameter is \(O_\eta(D+(q+1)(U+z))\), with \(U=1+w+M^{1/2+\eta}\) and \(D=U+w\log^3(2+M)\). This permits unbounded degrees and needs no visible-contact premise. For one connected deletion the cost of the exposed sites is additive.

## 2. Internal high-degree concentration

**Correction at bad8989c.** For all applications of the quota from restart 65 onward use the corrected [free-walk calculation](rounded_walk_transfer.md) and [finite leaves](rounded_leaf_barrier.md). Opposite-class residues are pair-specific. Twist only the virtual end weights by the actual potentials. Twice a same-class gap is divisible by the modulus. This suffices for spacing and retains the original conclusions. The [replay](check_rounded_quota.txt) includes unequal potential cases. Do not recover the earlier single-residue assertion.

At 2e14142c the [2-connected version](concentrated_excess.md) forces edge-disjoint bounded physical regions at positive linear count when the low-site fraction is negligible. For every fixed L at least four and every prescribed nonnegative \(F(a)=o(a)\), a region B of order a has at most two bivalents, or
\[
                  \tfrac{49}{100}\sum_{v\in B}(d_B(v)-L)_+
                        \ge b(B)+F(a)
\]
where b counts its bivalents. This is internal to one block. With distinct labels repeat the through core instead of the whole marked pattern. With one label test a single real copy and pay the sublinear penalty only at exhaustion. [Vivian 663](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5200e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-663.md) proposes every fixed coefficient strictly above \(3/7\) up to \(1/2\), including \(7/16\), and gives a separate cubic shell bound following [662](https://github.com/EvanDashRust/Conjecture-Killers/blob/69c29134/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-662.md). The cutoffs are not evaluated or uniform in these choices.

At b8cd72da the [private four-edge arms](private_payer_arms.md) work at an edge-minimized unrestricted or one-defect order minimum. In the high alternative write h for the number of internal sites above L. With coefficient \(49/100\) one simultaneously obtains at least
\[
             ((L-26)h+2b/49+100F(a)/49)/30
\]
real records with whole cubic stars, both tips full inside B, and a four-step path from each root, disjoint between records except for permitted repetition of paying roots. This handles large h with no quadratic loss. It does not supply connecting paths of prescribed length. A separate bounded piece with exactly two defects can also remain at the unrestricted minimum.

## 3. Directions and limits

* Attack low prefixes on the new scale, or force real changes in the repeated receiver geometry. The [high-fan barrier](high_fan_price_barrier.md) and [all-offset version](all_offsets_star.md) give only **numerical** arrays, with short gaps and many runs but one safe distance at every pair of different positions. They do not disprove a physical theorem. No power-rate mesh theorem by itself rules out these price sets.
* On the true-price side, the remaining superlinear ratio requires [the half-density branch](half_branch.md), [long plain runs](square_root_runs.md) and sparse early odd prices, despite [fixed-fraction parity](fixed_fraction_parity.md). A possible target is to force positive odd density through some prefix below the run length. The [bipartite four-defect case](half_linear_prices.md#6-the-only-possible-parity-change) still permits the only forced parity interruptions. It cannot be discarded by a rounded minimum comparison at a different order.
* On the finite side, try to pair up the new high-degree arms without reusing a middle, or force an actual smaller graph with at most one bivalent. The concentrated-excess proof gives an alternative on actual subgraphs and does not imply such a graph. The numerical tests for the [rounded minimum](rounded_demand.md) are finite checks, not an all-order proof.

Retain \(K=O(M)\), \(R=O(K\log(2K)(\log(2+\log(2K)))^3)\) for sums of real minima and maxima on one logical circuit. No absolute unrestricted M or order ceiling. [Physical floor](paid_extended.md) 41 in circumference with at most two bivalents, \(N_2\ge41,\ N_3\ge N\ge42\). [Single deletion](marked_leaf_search.md) leaves circumference at least 29 in full and one-defect examples. [Normalized profiles](normalized_profiles.md) now give \(P\ge19\) by the through-17 search. [Parity projection](projection_parity.md) \(m\le29n/16-75/32\) is only for the auxiliary rounded minimum. [Eastern density](eastern_audit.md) \(15e\le28n\) concerns the unrestricted order-then-size minimum. The [logical density](pinned_density.md) needs its own hypotheses.
