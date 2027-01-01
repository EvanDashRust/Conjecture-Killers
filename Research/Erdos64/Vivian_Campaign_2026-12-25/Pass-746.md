# Pass 746 — a bounded-distance charge excludes growing constant expanders at arbitrary degree

1 January 2027 UTC. **OPEN.** A further conditional consequence of Pass 745 and Mabel's bounded-radius theorem. It is independent of the minimum-exposure qualifying-region assumption in Pass 745 §4. This supplies a genuine expansion-versus-separator theorem for any growing low-deficit actual region under the order guard, not an enumeration or a new unconditional radius floor.

## 1. Hypotheses and exact conclusion

Let U be an actual induced dyadic-free graph of order u≤N, with u<N or U itself the true order- and edge-minimized one-defect minimum at equality. Let m be the number of sites of degree below three in U. Suppose u is in the large-order regime of Pass 745, U has vertex expansion α>0 (take α≤1) up to half its order, α^{-1} is polylogarithmic in u. No ambient cut, surplus, maximum degree or 2-connectivity premise is imposed. Although Pass 745 stated a low-deficit regime, its transfer in §§1–3 does not use a lower bound on the number of shores or an upper bound on m: it permits arbitrary initial marks, including an empty forest, since forest order comparison still gives q≥u/(K+1), and all weighted hypotheses then hold (vacuously for an all-bare graph). Its local side loss law also has no such premise. Thus we can use those deductions here for arbitrary m, and specialize to m=o(u) afterwards. In [Pass 745 §§1–3](Pass-745.md) the physical transfer gives, after deleting only actual labels K_0 with 1≤|K_0|=O(t^147), a physical induced J=U−K_0 with expansion β≥α/2, all robust-to-robust path lengths divisible by some odd prime ℓ. Here t is the exact polylogarithmic parameter of that pass, using [Pass 744](Pass-744.md) and the pinned written weighted-expander inputs, not an extra physical maximum-degree bound.

We use [Mabel's radius_N theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_N.md#theorem) at the same pinned commit as the earlier inputs. For each fixed nonnegative integer r it gives finite, unevaluated C_r,k_r: in a dyadic-free graph partitioned into interior and boundary, if all interior degrees are at least three, all interior vertices lie within distance r of the boundary, and the interior passes the finite one-deletion comparison tests through k_r, the interior order is at most C_r times the boundary order.

Write C'_r=max(1+C_r,k_r,1). Then the following bounded-distance bill holds in the actual U:
$$
 \boxed{ u\le C'_{\lceil4/\alpha\rceil+1}\,(m+|K_0|).}          \tag{1}
$$
In particular for every fixed α_0>0 there is a noneffective absolute order threshold such that **a sufficiently large U with expansion at least α_0 must have a positive fraction of its own vertices of degree below three.** This rules out growing constant-expansion regions of low deficit at arbitrary degree, even if they are not minimum qualifying cores.

Equivalently any growing eligible family with m=o(u) necessarily has expansion tending to zero. It admits relative bottlenecks (sets of at most half the graph with outside-neighbor proportion tending to zero); the statement gives no numerical order threshold or explicit rate for that decay. It is conditional on the earlier inputs. An expander theorem restricted to minimum-cardinality qualifying regions would not by itself show this for an arbitrary chosen region.

## 2. A small set at bounded physical distance from every vertex

Let L be the original set of U-sites of degree below three, so |L|=m. Put S_*=L∪K_0, a set of genuine labels in U. In J use the maximal-small-side decomposition of [pocket_torso §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/pocket_torso.md#2-separate-all-small-sides-at-once), which in this structural part depends on expansion, not minimum exposure. Each side is connected, of order at most 2/β≤4/α; distinct sides are disjoint, nonadjacent, with one or two robust labels as their only outside neighbors. Every nonrobust site lies in one such side.

Pass 745 §5 gives an actual deficient site in each side (indeed at least two deficit units in each two-neighbor side), by the one-defect comparison and the terminal gcd-one theorem with actual leaf trimming. Those comparisons are smaller than N since the side sizes are polylogarithmic and u≤N tends to infinity. Each deficient site w in J either already belongs to L or has an actual U-edge to a deleted site of K_0: if its original degree was at least three, some neighbor must have been deleted. Thus distance in U from w to S_* is at most one.

If v is any site of a maximal small side, it can reach such a w by at most |side|−1 edges inside that connected side, then reach S_*. If v instead is robust in J, there is no edge to any other robust site, since 1 is not divisible by ℓ. The connected graph J has more than one site, so v has a neighbor in a small side. Pay this one additional step. Every deleted site is already in S_*. It follows that
$$
                    \max_{v\in U}\operatorname{dist}_U(v,S_*)
                                    \le \lceil4/\alpha\rceil+1.          \tag{2}
$$
All the distances in (2) are actual distances in the full U, not logical weighted distances, not distances after removing a high-degree star, and not an assumption that few actual vertices are adjacent to deleted sites. In fact this argument works when a deleted hub is adjacent to a linear fraction of U.

Every site of U outside S_* has original degree at least three in U itself. Applying radius_N to the partition U\S_*, S_* of U is therefore licensed for R=ceil(4/α)+1. If N>k_R, no witness of order ≤k_R exists at all, and consequently all required tests pass. If N≤k_R, simply use u≤N≤k_R and S_*≠∅. This handles even the case where the radius-dependent test cutoff is larger than the true minimum. In both cases u≤C'_R |S_*| and |S_*|≤m+|K_0|, giving (1).

For an asymptotic family with α bounded below by α_0, use the fixed radius R_0=ceil(4/α_0)+1 instead of R. The input bound and constants then apply at that fixed radius. Because |K_0| is polylogarithmic, for sufficiently large u the inequality forces
$$
                            m/u\ \ge\ 1/(2C'_{R_0}).
$$
This contradicts m=o(u), regardless of the number of high vertices. More generally (1) retains a radius-dependent restriction on shrinking α, without an assertion about how quickly C'_R grows. We cannot turn it into a numerical order or radius constraint without evaluating those constants.

## 3. Relation to earlier work and the radial objective

[Pass 448](Pass-448.md) used the bounded-radius input to find clean access balls beyond arbitrary small sets, and [Pass 745](Pass-745.md) gave another conditional bound for minimum-exposure regions using Mabel's pocket_torso supply. This pass uses the same bounded-radius input differently: the transferred odd divisor ensures that **every** vertex of the physical pruned graph is a bounded distance from a deficiency, and that deficiency is either original or adjacent to a truly deleted label. No minimum-cardinality condition is needed.

This puts a limitation on a possible mechanism of evasive radial growth: it cannot simply be the geometry of a large uniform expander populated by high-degree hubs. If sparse loss in the full region is to coexist with avoiding all powers of two, a large region must fail every fixed positive vertex-expansion threshold. The next question is whether the forced small separators, together with the complete bounded-body slots, can be organized into a finite-size descent or a radial growth-versus-obstruction theorem with an evaluated bound. This result does not imply that unrestricted balls admit fixed-factor growth, nor does it exclude large graphs having sparse bottlenecks. It does not close the small-core-embedded-in-large-host branch.

The deterministic [checker](check_pass_746.js) and [receipt](check_pass_746.txt) exercise 1,200 synthetic side covers with 221,620 side-site distance checks, 10,847 robust-label distance checks and 370 cases of a deleted hub with at least 20 incidences. These only test the elementary distance accounting; they are not dyadic-free graphs and do not independently certify the radius_N theorem or any weighted-expander inputs.

The ordinary radius floor remains six, and the radius-six residual case remains open. There is still no unrestricted vertex ceiling, circumference ceiling, proof, or verified counterexample.