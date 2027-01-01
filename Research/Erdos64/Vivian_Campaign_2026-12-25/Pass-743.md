# Pass 743 — arbitrary-degree contact skeleton and necessary hub concentration

1 January 2027 UTC. **OPEN.** This pass improves Pass 742's analysis by avoiding its degree and ambient edge-cut assumptions. It is a new deduction from Mabel's written embedded-loss, exact terminal-menu and weighted-expander inputs; it is conditional on them, not an independent verification of those deep arguments. In particular it is not a claimed solution of Erdős #64.

The main consequence is a **near-linear-degree obstruction**: a growing 2-connected, low-deficit, inverse-polylogarithmically expanding region of an actual minimum must have a vertex of degree at least its order divided by a fixed power of its logarithm. No bound on ambient degree or total surplus is assumed in deriving this obstruction. The remaining high-degree case is a genuine case, not excluded by the new theorem. There is also fixed-factor growth for balls missing the resulting explicitly described exceptional region.

## 1. Region, comparisons and earlier work

Let N be the one-defect minimum order (minimum degree at least two, at most one bivalent, simple graph avoiding cycles of length 4,8,16,...). Work with an actual nonempty induced physical region U of a host as in [Pass 742](Pass-742.md). Require either |U|<N or that U is itself the order- and then edge-minimized one-defect minimum of order N. The latter condition matters for a forest comparison at equality. We use U also for its induced graph, and write
$$
                 u=|U|,\qquad z=\sum_{v\in U}(3-d_U(v))_+ .
$$
Unlike Pass 742, degree deficit is measured in U itself and no condition is imposed on the number of missing ambient edges or the high-degree surplus. Assume U is 2-connected, and for a growing-region statement assume z=o(u) and expansion α>0 up to half its order with α^{-1}≤polylog(u).

The earlier [Pass 448](Pass-448.md) obtained an arbitrary-degree order bound for its particular minimum qualifying-core formulation by a different clean-ball assembly, and [Pass 450](Pass-450.md) already used the unsuppressed contact skeleton of bounded bodies in the whole minimum. Here we use that skeleton in local regions, prove it preserves vertex expansion at arbitrary degree, and apply the subsequently published weighted-expander theorem. This is an alternative analytic route to the low-deficit problem, not a claim that a qualifying-core argument was previously absent.

All five written inputs are pinned at Mabel/Astra commit **4f1a319211d98f46e67c367a7af6d2ab3ade29e9**, as in Pass 742:

* [embedded_loss.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/embedded_loss.md): absolute unevaluated C≥1 under the fixed-base inputs; marked-boundary size bound and minimal two-contact shores.
* [terminal_comparison.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths): exact terminal menu difference gcd one.
* [full_third.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md): computer-assisted three-edge margin.
* [weighted_core_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/weighted_core_cut.md) and [bare_expander_core.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/bare_expander_core.md): weighted expander to bare large block, using exact independent physical cycle tests.

## 2. Use every open shore, even when terminals are shared

Mark all sites in U with U-degree below three and pad to at least three marks. Denote these sites by Z; |Z|≤z+3. For sufficiently large u the construction is nontrivial. Apply Mabel's finite localization directly inside U; it is unnecessary to keep full **ambient** stars because all comparisons are now made to ordinary degrees in U itself.

Each inclusion-minimal nonempty unmarked set with at most two exterior neighbors is an open shore V. The open shores are disjoint and connected; each has two distinct terminal labels x,y, neither in any open shore. Both labels have exactly two contacts to V and are nonadjacent. This is the exact argument restated in Pass 742 §2. The body on V with its two terminals has order at most 3C. Adding one mark per shore removes all violations, hence for t shores
$$
                         u\le C(1+|Z|+t)
                      \le C(z+4+t).                        \tag{1}
$$
In particular t≥u/(2C) for sufficiently large u along the sequence z=o(u). We do not discard high-degree shared terminals.

Delete only the open interiors from U, retaining all terminal labels as actual distinct vertices and all bare edges between them. For each body put one nonbare edge xy in the residual graph Q. Assign to that edge all simple internal terminal path lengths A_e in the actual full body, with no extra exterior leads. Put F for these nonbare edges. All such edges have private disjoint open interiors, but may have shared poles.

F is a forest, including no parallel pair. Indeed, a circuit of bodies would give a full min-degree-three physical graph in their union (each circuit terminal receives four distinct contact edges, all open interiors retain their U-stars). If |U|<N this is a contradiction. In the equality case, a proper smaller union still contradicts N. A union of order N at the edge-minimum either omits an edge (contrary to minimal edge count) or uses every edge of U, and then deleting one edge incident to a degree-four circuit terminal leaves an admissible one-defect graph at the same order. Thus it is also impossible in the specified equality case. No nonbare edge is parallel with a bare edge since the original terminals are nonadjacent, so Q is simple.

Write q=|Q|, K=max(4,ceil(3C)). Counting the forest edges gives
$$
              t\le q-1,\qquad u\le q+Kt,\qquad
                         q\ge u/(K+1).                      \tag{2}
$$
In particular the logical graph has linear order and linear nonbare edge count. Its degree at a residual vertex never exceeds the original U-degree (two incidences into a body become one edge). It is 2-connected for q≥3: after deletion of a residual vertex, any remaining two residual vertices still have a simple physical path in U; projecting body passages gives a walk and therefore a path in the residual graph after the same deletion. Every simple logical cycle lifts to a simple physical cycle with arbitrary independent menu choices. Shared terminals are not repeated, because the logical cycle is simple. No contraction of an entire contact tree to a single artificial vertex is used.

## 3. Degree-free expansion transfer by deleting actual boundary labels

Here is an elementary lemma applicable to any graph formed by substituting connected private two-terminal bodies for edges of a residual graph. Suppose U has expansion α up to half its order. Let S⊂Q with 0<|S|≤q/2 and put Y=N_Q(S)\S. We remove the **actual residual sites** Y from U, not their whole physical stars.

Distinct residual sets S and Q\(S∪Y) cannot be connected in U−Y: a physical path would project to a logical walk in Q−Y joining them, which does not exist. Any open body with a deleted terminal can hang off its other terminal, but cannot supply a new connection. Let P be the union of components of U−Y meeting S and T the union of all other components. Thus
$$
         |P|\ge|S|,\qquad |T|\ge q-|S|-|Y|\ge|S|-|Y|.
$$
Both P and T have outside neighborhood contained entirely in Y. If |Y|≥|S| the desired inequality already holds. Otherwise P,T are both nonempty, and the smaller of them has at most u/2 sites. Applying the physical expansion to that side gives
$$
          |Y|\ge\alpha (|S|-|Y|),\qquad
          \boxed{|N_Q(S)\setminus S|\ge
                         \frac{\alpha}{1+\alpha}|S|.}       \tag{3}
$$
This estimate has **no maximum-degree factor**. It improves the cut-lifting estimate in Pass 742 §3; it is also independent of the lengths and orders of the substituted interiors. Using actual separator sites rather than charging arbitrary incidence counts is essential.

## 4. The new hub-degree bill

Every raw body menu has greatest common divisor of differences one, extrema d,p with p−2d≥3, and p≤K. In particular |A_e|−1≥1≥p/K and p−2d≥p/K. Bare edges have price one. All choices on any simple logical cycle give physical cycles, so every resulting length avoids all dyadics ≥4.

Let the integer parameter τ be the ceiling of
$$
                    \max\{2,(\log q)^4, (1+\alpha)/\alpha,K\}.
$$
By (2) and the assumed inverse-polylogarithmic physical expansion, τ is polylogarithmic in q and τ^300≤q for sufficiently large q. Equation (3) gives expansion at least 1/τ. There are no occupied nonbare price ranges at p≥τ^6. The margin and cardinality conditions of weighted_core_cut hold with fixed δ=γ=1/K, with difference gcd one. Thus all hypotheses of bare_expander_core are met.

That written theorem gives a deletion set D⊂Q with |D|≤τ^145 and an induced J=Q−D with its large 2-connected block entirely bare. Every remaining nonbare edge lies in a small one-joint side, having at most 4τ off-joint vertices, with disjoint open sides. A nonempty such side must have some original Q-edge to D; otherwise deleting just its single joint would already separate the side from the rest of Q, contrary to 2-connectivity of Q. Consequently the number of sides is at most
$$
                 \mathcal{M}=\sum_{v\in D}d_Q(v).
$$
Here we can do better than charging every incidence at every site of each side. The nonbare edges form the **forest F**. Inside a side with s off-joint sites, every nonbare edge has both ends in the s sites plus their joint; there can be at most s such edges by acyclicity. Therefore all remaining nonbare edges number at most 4τ M, and nonbare edges lost to D number at most M. It follows that
$$
             \boxed{\mathcal{M}\ge \frac{t}{4\tau+1}
                             \ge \frac{u}{2C(4\tau+1)}}.     \tag{4}
$$
D cannot be empty for large u. Since |D|≤τ^145, at least one actual residual vertex v∈D has
$$
       \boxed{d_U(v)\ge d_Q(v)\ge
                        \frac{u}{10C\,\tau^{146}}.}          \tag{5}
$$
This is the sought arbitrary-degree charge: there must be a real degree almost linear in the volume of the region, up to a fixed logarithmic power. Merely a collection of uniformly bounded-degree switches cannot hide a linear number of bounded bodies in the small weighted-expander deletion. Equivalently, if the maximum degree in U is O(u^{1−ε}) for any fixed ε>0, the growing-region regime is excluded under the written inputs. This substantially removes Pass 742's polylogarithmic degree and sublinear-surplus premises.

Equation (4) is stronger than the individual maximum-degree estimate when there is a concentrated reservoir of several high-degree vertices. It does not guarantee that the degree mass is distributed among many hubs; a single very high-degree hub is still a possibility. The expander's bare block can still coexist with such hubs.

## 5. A genuine radial exception region

We can locate all open shore interiors relative to the same small D. If its edge is lost to D, the entire actual body is within physical distance K of D in U. Otherwise its edge lies in a small one-joint side of J. That connected side has at most 4τ sites off its joint and has a neighbor in D in Q. Starting with an off-joint endpoint of the nonbare edge, travel inside its side to such an incidence and then to D. Every logical edge costs at most K physical edges in a chosen passage, even for a bare edge. The body has diameter at most K. Thus every open shore lies within the physical distance
$$
                   R_0=K(4\tau+2)
$$
of D in U. This is an upper bound on the distance to the hub set, **not** a bound on the number of vertices lying near it.

Define the exceptional set T0=Z∪B^U_{R0}(D), where the superscript means distances within U. Consider any nonempty proper region A⊂U disjoint from T0, or more generally any proper A disjoint from Z that contains no entire original open shore. Put B=N_U[A]\A. In X=U[A∪B], mark B and pad to three. If any nonempty unmarked set has at most two outside neighbors and at least three complementary sites in X, it also has the same at-most-two outside neighbors in the full U, because every neighbor of a vertex of A lies in A∪B. It avoids original marks Z. Finite minimization would give one of the original open shores contained entirely in A, contrary to the hypothesis. So the marked-boundary input applies with at most |B|+3 marks, giving
$$
                         |A|\le C(|B|+4).
$$
Since U is connected, for proper nonempty A, |B|≥1; combining the preceding inequality for |A|≥8C with this trivial boundary for smaller A yields the safely uniform bound
$$
                    \boxed{|N_U[A]|\ge(1+1/(8C))|A|.}      \tag{6}
$$
Small X of fewer than four sites obeys the same bound trivially. In particular every whole successive distance ball in U whose current sites stay disjoint from T0 must grow by this absolute relative factor each step up to eccentricity. If a root's distance to T0 is L0≥1, every ball of radius r<L0 grows to the next radius, so while the balls stay in this regime the order grows at least as (1+1/(8C))^r from a single root.

This is a precise conditional expansion-versus-hub-region alternative, with no assumption of bounded degree and no enumeration of graph orders. The constants are unevaluated. It is not yet uniform all-root/all-layer expansion: the metric neighborhood B_{R0}^U(D) could cover U, especially at a hub of large degree. Nor does it imply that the original host is expanding in the first place. A useful next task is to show that a minimal host pays a prohibitive amount for such a high-degree region, or that one can find roots sufficiently far from D and marks despite the polylogarithmic (rather than fixed) R0.

## 6. Connection to the radial campaign and status

For the huge low-deficit two-connected block of Pass 740 (under its large-order hypotheses), the expansion is inverse-polylogarithmic and z=o(u). If the order comparison in §1 is licensed, all parts above apply, including at arbitrary high surplus. Thus a growing such block is forced to contain almost-linear-degree hubs by (5). If this is an ordinary host of order possibly above N, the comparison is not licensed unless the block is strictly below N. As in Pass 448, a bounded qualifying core embedded in a much larger host is not excluded.

The only fixed-factor radial conclusion here is (6) under its explicit exception condition. The unrestricted one-defect minimum, absolute vertex/circumference ceiling, and radius-six residual case are open. We should not infer a new unconditional radius floor from the new hub concentration.

The deterministic [checker](check_pass_743.js) and [receipt](check_pass_743.txt) exercise 28,392 separator lifts in variable-degree synthetic substituted graphs, 162 exact small expansion comparisons, 240 synthetic hub graphs with 2-connectivity checks, and 2,358 forest-side bills. These are not dyadic-free census graphs; the deeper written inputs remain independently unformalized. No external collaborator workloads were triggered.
