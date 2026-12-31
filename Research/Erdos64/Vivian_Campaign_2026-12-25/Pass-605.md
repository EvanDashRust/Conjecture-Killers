# Pass 605 — Order-free private two-sided returns from long cycles to a bounded band

31 December 2026 UTC. A physical routing result using the new **absolute** band theorem. In contrast to Passes 515–516, the source cycles can miss the entire maximal target packing, and we do not require order at most the one-defect minimum or a logarithmic physical price penalty. The conclusion is a bank of real, jointly private adjustable returns, not a dyadic cycle or a finite ceiling.

## 1. Input and a local cut statement

Use [Mabel's absolute vertex band, Sections 1 and 5](https://github.com/EvanDashRust/Conjecture-Killers/blob/299c648/Research/Erdos64/work/astra63/fold_or_cycle_band.md#5-unconditional-fixed-band-starting-at-17): for some finite absolute K>=17 and C_0>=1, in a finite simple dyadic-free graph of order n with d vertices of degree below three, every actual vertex hitting set Z of all cycles in [17,K] satisfies n<=C_0(d+|Z|). No initial order comparison or degree restriction occurs. Constants are unevaluated; the written local-limit proof uses the completed marked circumference search through 15. No new full certificate replay here. We will use C=2C_0, rounded up if necessary.

Let G be such a graph, X a set of x actual sites including all original sites of degree below three, and W the vertex union of an inclusion-maximal vertex-disjoint packing of cycles of lengths in [17,K] in G-X. The upper band endpoint may be increased to any fixed value if desired. In particular no cycle in that band misses X union W.

For every H containing X, let U be the union of any collection of connected components of G-H **that miss W-H**. Then
```
                       |H union U| <= C |H|.                      (1)
```
Indeed the induced G[H union U] retains the full original stars of all U sites, so its only possible low vertices are in H. Every band cycle contained entirely in U would avoid X and W, impossible. Therefore H hits all its band cycles and the absolute band theorem applies. This uses the actual graph on H with the relevant components restored; it does not charge all the incidences to H or assume anything about excluded remote components.

As two immediate consequences, for any A disjoint from X and W all exterior neighbors of A together with X give
```
               |A| <= C (x + |N_G(A)-A|).
```
And if X is empty, taking the set of vertices at distance at least j from W gives geometric decay of the sizes of successive distance tails: if u_j counts sites at distance >=j, then u_j<=C(u_{j-1}-u_j). For n>0 at minimum degree three the set W is nonempty in every component by the absolute band theorem. Thus every site is within O_C(log(2n)) of the target packing, regardless of hub degrees. Neither claim alone supplies a path through specified vertices.

## 2. Weighted source quota with a constant cut bill

Let Q_1,...,Q_k be any pairwise vertex-disjoint actual cycles of lengths s_i>=T in G-X, **disjoint from W**, with total s=sum s_i. More generally the following flow argument works for arbitrary disjoint source vertex sets of those orders entirely off X union W. Partition the sites W into groups, with positive integer capacities c_g and |g|<=A c_g for an integer A>=1. In particular taking one group per target cycle with capacity one uses A=K; choosing individual sites uses A=1.

Give each source cycle quota b>=1. Use integral vertex-capacity-one flow on G-X from source group nodes of capacity b to the target groups, stopping at the first W site. Physical edges (both orientations when allowed) and incidences from group nodes have capacities greater than bk. Every physical vertex has one split capacity arc, including W vertices. Group-to-common-sink arcs have the indicated c_g. The flow paths can cross other source cycles; no assumption of a simultaneous independent pair of paths per source is yet made.

Call a source served when b paths originate on it. If
```
                            T >= 2 C A b,                         (2)
```
then in any maximum integral flow a set of unserved sources has total original physical order at most
```
                       sum_(not served) s_i <= 2 C x.             (3)
```
In particular all sources are served when X is empty. This is the variant of the Pass 516 weighted quota that actually applies when the source cycles are **outside** a maximal bounded-band packing.

Choose a minimum cut of size t, the maximum flow value. Let I_0 be the source arcs cut and k_0=|I_0|. Form H from X, the actual vertices whose split arcs belong to the cut, and all actual target group sites whose group-to-sink arcs belong to the cut. Then |H|<=x+A(t-bk_0). No infinite-capacity incidence was cut. Each surviving site of a source not in I_0 is reachable on the source side of the cut, in the sense that its input and output vertices are on that side. Any path in G-H from such a site to a surviving W site would cross an uncut physical or target incidence before reaching an uncut group-to-sink arc, contradicting the separating cut. Thus the components meeting surviving sites of these particular sources miss W. This argument allows traversal of sources in I_0; they were not physically deleted.

All sites of the source groups not in I_0, including any removed sites, lie in H or those components. By (1) their total S satisfies
```
S <= C[x+A(t-bk_0)] <= C x+C A b(k-k_0) <= C x+S/2.
```
Every forward arc of a minimum cut is saturated in any maximum flow. Thus each source in I_0 is fully served. All unserved sources have total mass at most S<=2Cx, as claimed. No comparison graph below N, maximum source circumference, or logarithmic number of power prices was used.

## 3. The two-sided crossing repair for zero-contact cycles

The remainder uses actual source cycles of comparable lengths s_i in [T,U], U<=2T, not arbitrary vertex sets. Take
```
T >= 64 C A,       b=floor(T/(4 C A)),       x<=s/(4 C).          (4)
```
Then b>=16, satisfies (2), and b>=T/(8CA). At least k_s>=k/4 sources are served by (3): their mass is at least s/2, and each has order <=2T. Extract b globally vertex-disjoint source-to-W paths at each served cycle. Discard all paths belonging to unserved source groups. Trim each retained path to its **last** visit to its own donor cycle, keeping the same real W endpoint. Hence it misses that whole donor after leaving its new starting vertex, and all starts at a donor are distinct. It may still cross other donor cycles arbitrarily.

We select a pair from each donor's b paths, with a real large adjustable arc between the two starts. Put
```
a=floor(b/8),       g=floor(b/4).
```
For a first start v on Q_i, at most 2(a-1) other sites have cyclic shorter distance <a. At most g+1 sites have the difference of the two v-to-site arc lengths less than g. Excluding these and the first start itself leaves at least b/2 of the b offered starts. Call those ordered pairs admissible; both actual arcs between their starts have length at least a and their lengths differ by at least g.

The choice must also control paths crossing other donor cycles. Let w(P) be the number of *other served donor cycles* met by an actual trimmed path P. For a moment choose the first path uniformly from b and the second uniformly from its admissible partners. Every path appears in this pair with probability at most 1/b+2/b=3/b. Thus there is a deterministic admissible pair minimizing w(P)+w(Q) with cost at most 3/b times the sum of w over all the available paths at that donor. Make such a choice independently for each donor. Since all the original trimmed paths are globally vertex-disjoint, the total number of (path, other donor) incidences is at most the sum of the orders of the served donor cycles: charge one genuine vertex of that other donor to each incidence, using a distinct vertex for each different path. This remains true when some paths visit a donor more than once.

Construct a simple **conflict graph on served donors**: two donors conflict if either of the two selected paths of one meets the other donor cycle. The number e of conflict edges consequently satisfies
```
                     e <= (3/b) sum_served s_i <= 3 U k_s/b.
```
The elementary independent-set bound (obtain an independent set by keeping vertices that precede all their neighbors in a random order, then use Cauchy–Schwarz) gives a set I of at least
```
             k_s^2/(k_s+2e) >= k_s/(1+6U/b)
                            >= k/[4(1+96 C A)]                   (5)
```
donors (round up a noninteger lower bound). The last inequality uses U<=2T and the bounds in (4). Their two selected paths are **all** disjoint and miss the entire cycles of every other retained donor. We do not require those paths to avoid unretained donors.

For each retained donor concatenate one selected path backwards from W, either of the two genuine arcs of the source cycle between the trimmed tips, and the second selected path to W. Both options are actual simple W-to-W paths with distinct endpoints, no internal W site and no internal X site. The entire union of the two options is private off W from every other retained donor's paths, by the conflict-free choice. The two actual prices differ by at least g, the shorter price is at least a and the longer is at least T/2. No cap on the original lengths of the external access paths was needed.

In particular if A=K and the groups are individual target cycles of capacity one, the two tips of each return are on **different target cycles** and no target cycle is used by any other retained return. This last conclusion, unlike merely counting distinct target sites, holds even with huge-degree target vertices. Taking A=1 instead gives more paths with distinct actual contact sites, allowing different selected paths to end on one target cycle.

This supplies exactly the two-sided private returns missing from the earlier singleton/multiple-contact repair of Pass 516. Its loss is a fixed factor depending only on the target band, not on T, the number of sources or their ambient order. There is no assumption that arbitrary return routes already avoided the original donor cycles. The independent-set extraction is what makes the final full two-option menus simultaneously private.

## 4. Combine zero-contact and touching sources

For comparison with [Pass 516](Pass-516.md), consider a bank of vertex-disjoint source cycles in G-X of comparable lengths [T,2T]. Separate them by whether their intersection with the maximal bounded-band target W has zero, one, or at least two sites.

* For a large zero-contact subbank, use Sections 2–3, relative to its own mass. Its applicability is order-free and its connector returns each carry an actual arc of length >=T/2 and an independent difference >=floor(b/4).
* For a singleton subbank reserve each sole contact w_i as in Pass 516 §1, adding at most k_1 sites to X. Apply the very same flow proof of Section 2 to the source sites off those contacts, counting the removed contacts in H in the mass inequality. It gives an unserved bound 2C(x+k_1) for the **whole original source orders**, not just their remaining sizes. The red/blue truncation, receiver pairing and actual adjustable arcs of Pass 516 §§2–3 now work with this absolute C in place of B(L)J. In particular no growing factor for the number of possible power prices is needed.
* For multiple-contact sources, the exact contact-arc matching of Pass 516 §4 applies with no change: if their mass is m_2 and total contact count r_2, arcs of length at least D have total eligible mass at least m_2-D r_2. A cyclic matching retains at least a third, with disjoint actual tips. This is an alternative selection; it need not be used together with a bank produced by flow.

Thus if source mass is much greater than the damage x, at least one of three configurations gives a private bank of substantial long returns (or substantial source/target physical overlap). Unlike the old argument, the target packing need only be maximal **within a fixed bounded band**, not among all cycles above L. In particular that packing is not allowed to grow in length in order to cover the expensive sources. We do not assert that a projected graph on the target cycles, which for the A=K zero-contact construction is only a matching, already has a circuit.

## 5. Late collaborator advances and application to the logical ceiling

Mabel advanced from 299c648 to [7fca3fc](https://github.com/EvanDashRust/Conjecture-Killers/commit/7fca3fc7a9c9fc1e3c5ef52e731b7930b8888f92) during this pass:

* [Logical mark pass](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/logical_mark_pass.md) permits a short true logical passage through **some** large slot in a qualified opening, no volume bound, with bounded damage. It cannot specify an arbitrary one of many green slots.
* [Plain terminal shadow](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/plain_terminal_shadow.md) turns a cheap residue-coset failure at a proper macroscopic raw into linear-depth actual plain parallel choices with two unit leads, eventual bounded rungs, and genuine lift prices.
* [Exponential plain pressure](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/exponential_plain_pressure.md) then obtains a full binary subdivision of branching depth delta M, at least 2^(delta M) disjoint actual macroscopic descendant raws with long internal cycles (even missing the poles), each with a rigid opening of circumference >= M/polylog(M), and an arbitrary physical simple path of length at least c M^2. It improves Pass 603's unbounded branching-rank and superpolynomial pressure to linear branching rank and exponential pressure. These are written conclusions under the precise cheap residue-coset and common ordinary pricing hypotheses, not an independent full replay here. Clarence 83e99751 and Eastern 55ced8de remain unchanged.

The last result supplies a particularly useful source bank for the preceding routing. In a proper raw with that residue-coset obstruction, choose its exponentially many vertex-disjoint internal cycles of length at least cM, missing the original poles. Their lengths are at most R=O(M log^C(2M)) by near-linear **cycle** pricing, regardless of the larger arbitrary-path length. Thin to a dyadic shell [T,2T] with T>=cM/2: only O(log(2+M)) shells are needed, so the retained count is still exponential in M. In the actual raw body mark the two low poles in X and take the maximal bounded-band packing in its interior. If a positive fraction of the shell's cycles miss W, Section 3 now gives exponentially many **pairwise private long two-sided adjustable returns, assigned to distinct bounded target cycles** by A=K. If a positive fraction have sole contact, the constant-price-cut repair gives the singleton analogue. If the multiple-contact case dominates, apply the actual long arc or substantial overlap alternative.

This uses precisely actual internal cycles, not the count of abstract logical nodes. It places the exponential macroscopic pressure and bounded-band structures in a common graph with quantitative private access, including genuine zero-contact sources. The next obstacle is obtaining compatible **cycles among** these return paths (rather than merely very many privately paired endpoints), while respecting sharing of receiving labels and phase conditions. This is not yet a contradiction; the exponential volume and quadratic arbitrary path are not incompatible with the old near-linear cycle bound by themselves.

## 6. Controls

[Independent synthetic checks](check_pass605.js) exercise the new deterministic pair selection, global path-intersection charge, independent set, full physical return and privacy construction. They build actual source cycles and actual disjoint connector paths with forced crossings of other cycles; they do not assume or check that these synthetic graphs are dyadic-free or satisfy the band comparison theorem.

```
600 synthetic source banks
128920 actual globally disjoint access paths
1944846 admissible ordered pair checks
14820 conflict edges in selected-pair graphs
3877 retained independent donors
7754 actual simple return choices checked, including both arcs
PASS finite routing controls only
```

All cut and residue/circumference dependencies remain written inputs. No unrestricted solution, finite ceiling, or new Lean certificate.
