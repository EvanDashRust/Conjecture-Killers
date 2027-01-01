# Pass 800 — cut-budget descent, with uniform dependence on the cut limit

**Status: written theorem conditional on the same true-minimum all-scale input as Passes 798–799.** No new unrestricted solution, absolute vertex ceiling, radial floor or Lean verification. This improves the quantitative power saving dramatically and makes the descent useful even for slowly growing parameters. The independent follow-up observation was to choose paths by physical slab span, rather than path-decomposition bags. We checked the component and actual-cut bookkeeping and strengthened the resulting bound to have a constant uniform in the number of rounds.

## 1. General ordered-slab theorem

Work in an actual 2-connected true minimum H of order n under the same hypotheses as Pass 798, and use its cited all-scale theorem
\[
 \sum_{i=1}^{m}|V(P_i)|\le C_0n^{1-\delta}(m+1)^\delta
\]
for any collection of pairwise vertex-disjoint physical paths, where 0<δ<1 is absolute. No other large-scale input is needed for the bounded-degree statement.

Let U be a union of vertex-disjoint actual induced regions, each divided into a linear sequence of slabs, possibly empty. Assume every slab has at most K≥1 vertices, every cut between a prefix and suffix of slabs in the same region has at most k≥0 actual induced crossing edges, and every site of U has ambient degree at most Δ. There is no degree restriction on H outside U. Let Z⊆U contain all vertices exposed outside their own region and z=|Z|. Write x=(z+1)/n. Then

\[
 \boxed{|U|\le C_1 K(\Delta+1)^{1/(1-\delta)} n\, x^{\delta^k}.}
\]

The constant C_1 depends only on C_0, δ, and not on n, k, K, Δ, the number of regions, number of slabs or physical edge spans. In particular for fixed K and Δ the exponent is δ^k, **independent of K**.

### Physical component bookkeeping

Initially delete D_0=Z. The surviving components inside U are actual components of H−D_0, since there is no remaining exposure between regions or to the rest of H. This persists after any further deletions within U. Every such component touches D_i by an actual edge, except possibly the whole connected host (allow one extra component). All deleted vertices have ambient degree ≤Δ, so the number of surviving components is at most Δ|D_i|+1. This includes one-slab components set aside for the final count; they never merge under deletion.

### One round spends one crossing edge at every cut a component spans

For each surviving connected component C, let L,R be its first and last occupied slab in its own region. If L=R leave C alone. Otherwise choose a physical simple path in C from any site in L to any site in R. Such a path must cross every cut separating slab j from j+1 with L≤j<R at least once: its successive actual vertices begin on one side and end on the other. It need not visit any intermediate slab. Long edges spanning multiple slabs are allowed and can spend several cut budgets at once.

Delete all these chosen paths simultaneously. They are physical and vertex-disjoint. We claim after i rounds every surviving component spanning multiple slabs has at most k−i **of its own actual induced edges** crossing any cut within its span. Initially this is the premise. If C' is a spanning descendant of C, its span is a subinterval of its parent's span. The chosen parent path crossed every cut within that subinterval and at least one crossing edge of C disappears when its vertices are removed. The edges of C' are a subset of the remaining edges of C. Hence its own crossing count decreases by at least one on each of its spanned cuts. A component already within a single slab cannot acquire a larger span. This is an actual edge-count descent, not a bound on a formal path or on the number of components formed. After k rounds a spanning connected component would have zero edges crossing a cut that separates two of its sites, impossible. All survivors occupy a single slab and hence have order ≤K.

### Uniform recurrence

Put x_i=(|D_i|+1)/n. At most Δ|D_i|+1 paths are chosen. Their combined order is bounded by the all-scale theorem with m+1≤(Δ+2)(|D_i|+1). Therefore
\[
 x_{i+1}\le x_i+C_0(\Delta+2)^\delta x_i^\delta
 \le A(\Delta)x_i^\delta,\qquad
 A(\Delta)=2+C_0(\Delta+2)^\delta .
\]
Here x_i≤1+1/n≤2, so x_i≤2x_i^δ. If the initial x≥1 the desired conclusion is already trivial. Iterate using the geometric sum of powers of δ:
\[
 x_k\le A(\Delta)^{1+\delta+\cdots+\delta^{k-1}}x^{\delta^k}
 \le A(\Delta)^{1/(1-\delta)}x^{\delta^k}.
\]
The last component count gives
\[
 |U|\le |D_k|+K(\Delta|D_k|+1)
 \le (1+K(\Delta+1))n x_k .
\]
Use A(Δ)≤C_2(Δ+1)^δ to obtain the boxed theorem, with an absolute C_1 once C_0,δ are fixed. The k=0 case follows directly from the last component count. Thus enlarging k does **not** require a coefficient exponential in k.

## 2. Applications to the actual carving corridors

Pass 798 constructs cubic regions of real slabs K≤45, prefix cut load k≤5, and actual exposed sites z≤20μ. Its old exponent δ^49 arose from the width-49 path decomposition. The stronger result is
\[
 n-271\mu\le Cn((20\mu+1)/n)^{\delta^5},
 \qquad |W|\le C'n^{1-\delta^5}
\]
for one good corridor W (z≤10).

Pass 799 constructs bounded-degree regions of real slabs K≤18, prefix cut load k≤6, and z≤24μ, in the triangle-free-or-triangle-transversal construction. The old exponent δ^23 is replaced by
\[
 n-110\mu\le Cn((24\mu+1)/n)^{\delta^6},
 \qquad |W|\le C'n^{1-\delta^6}
\]
for one good corridor (z≤12). All geometric mark and deletion counts remain unchanged. Because δ∈(0,1), these are strictly stronger power savings and the same linear congestion conclusions hold, with improved functional dependence on exposure. Constants are unevaluated. No numeric absolute upper bound follows.

The argument applies to any future carving threshold k and rooted fragment cap K without putting K into the exponent. It does not require proving a finite two-ended strip state grammar.

## 3. Monotonically growing cut thresholds

The uniform coefficient allows a further statement not available from an unspecified fixed-pathwidth constant. Suppose along a growing true-minimum sequence that x=(z+1)/n→0 and put L=log(1/x). For any fixed 0<η<1, if
\[
 k\le(1-\eta)\frac{\log L}{\log(1/\delta)},
\]
then δ^k L≥L^η and consequently
\[
 \frac{|U|}{n}\le C_1 K(\Delta+1)^{1/(1-\delta)}\exp(-L^\eta).
\]
In particular with K,Δ fixed, such regions cannot cover a positive fraction of a large host. Even variable K,Δ are permitted provided
\[
 \log K+\frac{\log(\Delta+1)}{1-\delta}=o(L^\eta).
\]
For example, if z=O(n^{1-\gamma}) for some fixed γ>0, an ordered-slab corridor bank with cut load up to a fixed fraction of log log n / log(1/δ) and sufficiently small slab/degree factors has vanishing relative volume. This is an asymptotic exclusion, not an unconditional constraint on all balls. Its usefulness depends on actually constructing such corridor banks in the host.

The fixed-k,K result also has a degree-free qualitative version. Use Pass 798's separate sparse-deletion component estimate (2) instead of the degree bound, with all original low sites added to the deletion set. If the initial exposure is o(n), finitely many rounds each remove o(n) actual path sites by the all-scale theorem; the number of final components is o(n). Since each is inside a slab of fixed order K, their total mass is o(n). No uniform quantitative dependence on the unspecified radius_N constants is claimed in this version.

## 4. Geometry controls and frontier

The deterministic checker exercises 480 connected synthetic hosts, 37,286 vertices, 1,337 actual regions and 13,820 slabs (including empty slabs), with 14,222 long induced edges and 5,752 global rounds. It checks component isolation, actual paths, 34,564 crossing-cut checks, 23,413 strict descendant budget checks and 4,325 final component sizes. Maximum tested cut load is 22, slab size 5 and actual degree 9. All passed. These are controls of the combinatorial descent, not a counterexample census or a verification of the cited all-scale theorem. Replay with Node: check_pass_800.js.

The hard remaining question is still whether real unrestricted minimum-failure graphs have enough good corridors, or whether their distributed overlapping reconnections and triangle material must eventually manufacture a power-of-two cycle. Pass 800 removes a substantial loss from the corridor machinery; it does not resolve that question.
