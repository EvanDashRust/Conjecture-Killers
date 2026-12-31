# Pass 655 — near-tree complements of upper-window cycle packings

31 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's new [upper-window polynomial](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/upper_window.md) forces a cycle strictly between 3D/4 and D in the at-most-two-bivalent class, independently of the earlier lower-window result. Her [bounded simultaneous obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/path_rank_profiles.md) strengthens the edge-block quota even for arbitrary characteristic-two fields and cycle factors at actual projection ranks. Here we extract a second type of actual cycle family from the upper polynomial: not just a high-score family but one whose **edge deletion leaves a nearly connected forest**. At exactly three bivalents this gives an exact complement tree or odd unicycle, parity restrictions and a drastically smaller finite enumeration. No artificial cycle total is treated as a single simple cycle.

## 1. New general correction-family stability

Let G be any finite simple dyadic-free graph with at least one cycle. Put r=e-n+c(G), M=sum_v floor(deg(v)/2). For every actual length j let D(j) be the least power of two at least j. Take any uniform ratio bound 1/2<tau<=1 satisfying j<=tau D(j) for every simple cycle in G. Thus tau need not equal the attained maximum. Define sigma_tau(C)=tau D(|C|)-|C|>=0.

Mabel's upper score polynomial over the binary field, with u=1+t, is

    P(t)=sum_F t^sum_(C in F)(2|C|-D(|C|)),

where F ranges over edge-disjoint simple-cycle families including the empty family. All nonempty exponents are positive even integers, so P(0)=1. Its degree is at most (2-1/tau)M. The deletion expansion uses edge price t^2 and correction t^(2j-D)u^D at each cycle. For a selected correction family W let H=G minus all edges of W, retaining all vertices, r_H=r(H), and g=c(H)-c(G)>=0. The residual series has order at least 2r_H by the even-set expansion. The order of this summand is therefore at least sum_W D+2r_H.

We retain the exact deletion component count rather than merely upper-bounding rank loss by edge count:

    sum_W |C| = r-r_H+g.

Since P is nonzero, at least one correction summand must have a lower-order bound no greater than deg P (otherwise the entire polynomial would be divisible by a higher power than its degree). Multiply that bound by tau. There exists an edge-disjoint, possibly empty, **actual correction family W** satisfying

    g+(2tau-1)r_H+sum_W sigma_tau(C)
                          <= (2tau-1)M-r.                  (1)

In particular all terms on the left are nonnegative. This is stronger structural information than the original ratio inequality 2tau>=1+r/M. W need not coincide with any family attaining the maximum score of P. All statements here concern genuine deletions, not a quotient with an invented cycle rank.

For example when every cycle avoids the upper window 3D/4<j<D, set tau=3/4 and define the nonnegative INTEGER sigma(C)=3D/4-j (D>=4). Then

    2g+r_H+2 sum_W sigma(C) <= M-2r.                       (2)

At minimum degree two in a connected graph with b bivalents and
E=sum_(degree>=3)(degree-2-floor(degree/2)), the right side is b-2-E. Thus the correction family nearly saturates the cycle rank, leaving very few extra components, very small residual cycle rank, and very small total distance of the chosen cycles below the upper-window boundary. These are physical circuits whose combined edge deletion has the asserted structure.

More generally if every cycle has j<=(3/4+epsilon)D, 0<=epsilon<=1/4 and z sites have degree below three, then the right side of (1) is <=z+2epsilon M. The absolute average-degree bound for dyadic-free graphs used in [absolute window edges](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/absolute_window_edges.md) gives M=O(n); so g, r_H and the sum of the nonnegative relative deficits are all O(z+epsilon n). In particular deleting the correction edges and at most O(z+epsilon n) further edges leaves a forest, with at most O(z+epsilon n) extra components lost at the first deletion. Also 2r<=M+4epsilon M implies the total excess degree above four is O(z+epsilon n): E<=2z+4epsilon M and (d(v)-4)_+<=2(d(v)-2-floor(d(v)/2)) at high sites. If a degree-four site lies on two members of W, all four incidences are deleted and it is isolated in H. Such newly isolated sites account for at most g, except an original component that was already a singleton (which cannot lie on cycles). Any possible exception to that bound arising from all vertices of one original component becoming isolated can be charged by at most twice g, since that component had at least three vertices and gained n_component-1 components. Together with the high-degree count this gives O(z+epsilon n) sites of overlap in this family, without assuming degree three. We do not infer that discarding the few intersecting cycles loses only a small number of physical vertices.

## 2. Exact parity and complement at three bivalents

Assume now that G is connected, minimum degree two, dyadic-free and avoids the strict upper window, with exactly b=3. The b<=2 case is already impossible by Mabel's [strict upper-window theorem §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/upper_window.md#1-finite-inequality-and-strict-endpoint). Equation (2) forces E<=1.

All exponents of P are even. Its order at one is therefore even, and is at least 4r/3 by the correction calculation. Its degree is also even and at most 2M/3. In this case M=2r+1-E, so elementary rounding gives:

* r=3k+2 is impossible (the even lower and upper bounds cross).
* r=3k forces deg P=ord_u P=4k, for E either zero or one.
* r=3k+1 requires E=0 and deg P=ord_u P=4k+2.

In every possible case P=u^a with a its indicated degree, since P(0)=1. We can eliminate E=1 in the r=3k case. For any top-degree family F write m_F=sum |C|. Its score is (2m_F-4 sum_F sigma(C))/3. Thus when a=4k, m_F=6k+2 sum_F sigma(C); if E=1 then M=6k, so every such family uses full capacity. In particular it uses both edges at each bivalent. Fix one bivalent edge e and restrict P to P_e, families including e. Its top coefficient stays one. Mabel's restricted deletion calculation still gives order >= (r-1)/(3/4)=4k-4/3 (forcing one edge coordinate costs at most one residual rank). Since all exponents are even, the order is at least 4k=a. This would give P_e=u^a, contradictory to P_e(0)=0. Therefore E=0 universally in the three-bivalent class and **the maximum degree is at most four**.

By (2) we have g=0, sum_W sigma=0, r_H<=1 for an appropriate correction family. For the sharper result inspect the leading coefficient at u^a. The exact summand bound of §1 is

    4r/3 + 4g/3 + 2r_H/3 + 4 sum_W sigma/3.                 (3)

### Rank 3k

Only g=0, r_H=0, sigma=0 can contribute to the coefficient of u^a. Each such family leaves a connected spanning tree, has sum |C|=r, and every member has length 3D/4=3*2^j for an integer j>=0. For it the residual even polynomial of the tree is one, and each correction contributes leading coefficient one. Thus an **odd number** of such edge-disjoint families occur.

### Rank 3k+1

Only g=0, sigma=0 and r_H<=1 are allowed at the leading coefficient. The case r_H=0 cannot occur: then sum |C|=r is a sum of multiples of three. Hence r_H=1, sum |C|=r-1. The complement H is connected and unicyclic. Its even-set polynomial at edge factor t^2 is exactly 1+t^(2l) with l the length of its unique cycle. This has order two at one precisely when l is odd; otherwise its order is at least four and it cannot contribute at u^a. Consequently an **odd number** of correction families leave connected spanning unicyclic graphs with odd unique cycle, consisting again of cycles of lengths 3*2^j.

### Actual graph restrictions

The correction family in either case is vertex-disjoint, even though the host can have degree four: deleting both members at a shared degree-four site would isolate that site, impossible in the connected residual graph on more than one vertex. It avoids all original bivalent sites for exactly the same reason. In a subcubic host, all sites of the correction cycles become leaves of H, and conversely every leaf of H is such a site. The other sites keep all their original degree-two or degree-three incidences. Thus a precise decomposition is obtained, rather than only a numerical inequality on cycle lengths.

The entire graph is 2-connected. Otherwise the block tree has at least two leaf blocks, neither a bridge (minimum degree two). Each must contain at least three bivalent vertices considered in that block by the at-most-two upper-window theorem. At most one is its attaching joint; therefore each supplies at least two different original bivalents, contradicting b=3. This shows that the smaller 13- and 15-site checks below are on the full connected class, not just a 2-connected subclass.

## 3. Additional necessary parity structure of high-score families

The high-score family and the correction family are different objects; keeping them separate yields an additional constraint. In the r=3k case with E=0 we have M=6k+1. For every top-degree score family F the identity above gives

    m_F=6k+2 sum_F sigma(C) <=6k+1,

hence m_F=M-1 and every member has exact upper boundary length. Such a family can omit at most **one** of the three bivalent vertices, since each omitted bivalent costs one unit of capacity. Let x_0 in the binary field denote the parity of the number of these families covering all three bivalents, and x_i the parity for families omitting bivalent i only. All top families number odd. For any edge e at bivalent i the whole restricted polynomial P_e is zero: the restricted order lower bound is a rounded up to even, the degree is at most a and the constant coefficient is zero. Therefore its leading coefficient is zero, showing x_0+sum_(j!=i) x_j=0. Subtract from the total parity to obtain

    x_1=x_2=x_3=1,  x_0=0.                               (4)

Thus **each** bivalent separately has an odd number of top-score families omitting precisely it, not just some one omitted vertex.

Also every neighbor of an original bivalent has odd original degree. If its neighbor had even degree, deleting their edge e lowers M by two. But P_e=0 implies P_{G-e}=P_G since the scores of all surviving cycles are unchanged, whereas deg P_{G-e}<=2(M-2)/3<a. Contradiction. With maximum degree four the neighbor must therefore have degree three.

For r=3k+1, every top-score family covers all available capacity and consists of upper-boundary lengths, since M=6k+3 and m_F=3a/2+2sum sigma. At any bivalent edge e the restriction has degree a, top coefficient one, no constant term and even order at least a-2. Hence P_e=t^2 u^(a-2). The same polynomial is obtained when requiring two specified edges at distinct original bivalents: the two forced coordinates cost at most two rank units, giving even order at least a-2; the top families all satisfy both. If k=0 the same follows directly from the degree-two polynomial and zero constant. These identities are useful finite necessary filters. They do not claim that a collection of cycles meeting them must be dyadic-free or realizable.

## 4. An explicit geometric filter on every upper-boundary correction cycle

In either residual type H is connected and avoids the edges of every correction cycle C of length m=3D/4. Let a be the length of a chosen shorter arc between two distinct C vertices and let there be a simple path of length ell between them in H with open interior off C. Both arcs with that path close genuine cycles. The complementary arc gives length m-a+ell. It cannot lie strictly above m and at most D, since that interval consists of the forbidden upper window together with the dyadic endpoint. Thus

    ell <= a   or   ell >= a+D/4+1.                        (5)

This applies to every such actual return, including ones sharing exterior tree branches in separate comparisons. In the subcubic case all C sites are leaves of H, so no simple H path between two of them has another C vertex internal; every such path obeys (5). In particular consecutive C leaves require ell>=D/4+2 (the retained tree cannot contain the same removed edge). At circular distance two the option ell<=2 is also impossible: ell=2 closes a square and ell=1 would connect two leaves by their own edge in a connected graph with more sites. Thus they require ell>=D/4+3. This is a constraint on actual leaf distances in the tree or unicycle, not an approximation by graph diameter. It can be used to prune candidate complement trees before testing all cycles.

## 5. Exact finite subcubic control through seventeen sites

The new correction structure gives a small exhaustive representation for b=3 that is much more economical than arbitrary labeled graph search at the intermediate orders. Treat this as a finite screen for the additional upper-window exclusion, not a new circumference or order floor for unrestricted #64.

At maximum degree three, n is odd, r=(n-1)/2. Orders 5,11,17 are excluded already by r=2 modulo three. For n=3,7,9 independently enumerate simple labeled degree-sequence graphs, fixing sites 0,1,2 as bivalent and the remaining sites degree three. When choosing the still-open edges at the least-index unsatisfied vertex, try all increasing neighbor lists of the required remaining size. Prune only an impossible remaining degree capacity or an actual forbidden simple cycle closed by a newly added edge. Check connectivity at completion. The full enumeration returns:

| n | valid connected graphs (labeled with fixed low sites) |
|---|---:|
| 3 | 1 |
| 7 | 24 |
| 9 | 0 |

All 24 seven-site graphs are one isomorphism type: an outer triangle, a central cubic vertex, and three private two-edge spokes from that vertex to the triangle vertices. Its bivalent sites are exactly the three interior spoke sites, and every pair has a common neighbor. Its actual cycle lengths are 3,5,6, so it is indeed dyadic-free and upper-window-free. Thus it is a genuine exception to extending the unmarked two-bivalent upper-window theorem by one defect, **not** a counterexample to #64.

At n=13 one has r=6, so the correction family consists of either one six-cycle or two triangles (total length six). Its complement is a spanning tree with six leaves, four degree-three internal sites and three bivalent sites. Suppress the three bivalents. The four internal sites of the resulting cubic tree induce a tree on four sites, hence either a path or a claw; attach enough leaves to give them degree three. Enumerate all allocations of the three subdivisions among its nine edges (165 each). Add either a six-cycle on its six leaves (60 cyclic orders up to rotation and reversal) or the two disjoint triangles (10 partitions). These exhaust the topology of all possible correction complements by §2. The resulting 23,100 graph instances (11,550 for each core tree) all have a forbidden upper-window or dyadic cycle.

At n=15 one has r=7 and a connected unicycle H with odd unique cycle, again six correction leaves. On suppressing the three original bivalent sites H becomes a cubic unicyclic multigraph with six degree-three sites and six leaves. Its unique core cycle uses between one and six degree-three sites; a loop or a double edge is allowed in this compressed accounting (all tested restored graphs are simple). At each core cycle site attach one rooted full binary tree, with the branch leaf counts forming a positive ordered partition of six. Generate every ordered full binary tree at each branch (overcounting symmetries is harmless), every allocation of three bivalent subdivisions to the twelve compressed edges, and retain only simple residual H with an odd and nonforbidden unique cycle. Again add one six-cycle or two triangles on its six leaves. The full search tests 971,180 restored graphs from 132 ordered core/branch templates. All fail. There is no unexamined shape within those conditions; choices that would give loops or parallel edges after physical restoration are rejected before cycle testing.

Hence every connected simple dyadic-free upper-window-free subcubic graph of minimum degree two and exactly three bivalents through order 17 is either the triangle or the seven-site three-spoke graph. Both have the property that any two of their bivalent sites share a neighbor. This is a useful **bounded spared-mark test** for the vertex-transfer route, where two marked bivalents cannot have a common neighbor. Larger orders and degree-four vertices remain open; no numerical absolute bound is inferred from the asymptotic upper-window loss theorem.

The direct small-degree search and co-packing search are separate standalone JS implementations. The latter uses bitset simple-cycle checks for exact forbidden physical lengths and never treats a sum of two cycles as one. A necessary geometric filter (5) can accelerate future orders, but was not needed to prune these enumerations.

## 6. Frontier and scope

Mabel's [absolute window-edge theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/absolute_window_edges.md) and [simultaneous cycle blocks](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/simultaneous_cycle_blocks.md) force bounded physical window cycles and bounded 2-connected obstructions at any degree with negligible low-site count. This is edge-disjoint in general, not necessarily vertex-disjoint. [Path rank profiles](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/path_rank_profiles.md) now permits arbitrary characteristic-two fields and factors on admissible subsets of cycles at actual projection ranks, with a repeated-map linear-algebra transfer. Its necessary parity family at some degree j>=3 in a subcubic graph remains a promising separate local obstruction. Do not infer global feasibility of its labelled data from the existence of a physical graph. The present pass instead focuses on an unconditional physical decomposition implied by the upper-window polynomial, with no assumption on order minima or labels.

A direct next target is to exploit the complement tree/unicycle structure and forbidden leaf-distance interval (5) at larger b=3 orders, or combine the exact leading coefficients with the new local path-rank factors. The new complement forest family does not follow merely by choosing the highest-score packing, and upper-window avoidance is an **extra** assumption. Erdős #64 itself does not forbid these upper-window lengths; on the contrary, both windows are necessary for any true counterexample. No unrestricted ceiling or end-to-end Lean proof has been established.
