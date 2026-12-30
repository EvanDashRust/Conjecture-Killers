# Pass 517 — A forest obstruction eliminates crossed accesses across all source free arcs

30 December 2026 UTC. Follow [Pass 516](Pass-516.md). The preceding crossing repair gave actual long returns even when the originally supplied quota paths crossed other source cycles. We now obtain a stronger growing-quota theorem: **there cannot be many separated crossings at all**, because a cycle in their physical arc projection would itself give a long cycle entirely outside the existing maximal target packing. This applies to all source cycles, not just the singleton-contact class.

When source-target overlap is small, the conclusion is a bank of many direct accesses that genuinely miss the entire source bank internally. They can be paired into numerous long returns using different tips from the original contacts, or used to build one two-price private passage per almost every source cycle after protecting the old shared vertices. The latter passages have large, exact, independently selectable price differences. They do not yet supply the unit-step or dyadic-residue compatibility needed for a final projection contradiction. No absolute vertex ceiling is claimed.

## 1. Reserve all old contacts; use a whole-source quota

Use the following physical comparison. G is finite simple dyadic-free, of order at most the one-defect minimum N. X is a real deletion set of x vertices containing all original degree-below-three sites. In G-X take a packing of cycles of length at least L>=4, maximal under adding such a disjoint cycle. Let W be its whole real vertex set. Thus

    G - X - W has no simple cycle of length at least L.     (1)

The maximum-order or score optimizer is unnecessary for this assertion: mere inclusion maximality suffices. We use the no-log [local cycle/path cut theorem of Mabel](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/local_path_cut.md), the refinement of Pass 515 with bound K=C L^d. In particular any designated vertex-disjoint bank of cycles of length at least L, all of whose surviving components off a cut H have circumference less than L, has total length at most K|H|. No circumference restriction on remote components is required. Both C,d remain unevaluated absolute constants; K here is a polynomial cut cost, not the maximum true minimum price in an ordinary derivation.

Take k vertex-disjoint actual source cycles Q_i in G-X, of lengths s_i>=T>=L. Each meets W by maximality. Denote the set of their **old shared vertices** by B_0 and its order by B. Since the source cycles are disjoint, B is also the sum of their individual contact counts. Reserve all of these vertices, not just one per source in the singleton case. That is, use the flow deletion set X'=X union B_0, and put W'=W-B_0. The two terminal families of the following flow are now disjoint: source starts lie in the physical parts of Q_i outside W, and the target tips in W'.

Give each whole source cycle a quota b, a positive integer. Partition the target W' into groups (bins if useful) of size at most A c_g and capacity c_g, where A>=1 is an integer. Use the split-vertex network of [Pass 515 §3.3](Pass-515.md#33-a-stronger-quota-theorem-for-whole-source-cycles) as in [Pass 516 §1](Pass-516.md#1-weighted-quota-on-singleton-contact-source-cycles), with unit vertex capacity, permitting transit through other source cycles, and stopping a path at the first W' site. No site of any source cycle has been physically altered. The old contacts are globally reserved and cannot be used in any link at this stage.

If

    T >= 2 A b K,                                           (2)

the total original length of source cycles which do not receive the full b units of a maximum flow is at most

    2 K (x+B).                                             (3)

The proof is identical to the weighted cut argument of Pass 516 but with every old contact reserved. For clarity, in a minimum flow cut let k_0 be the number of cut source-cycle quota arcs, costing bk_0, and let t be the flow value. Omit those particular cycles from the bank to which the local bound will be applied; do not delete their physical sites solely because their quota arcs were cut. Delete X', all cut site vertices, and all cut target groups. The resulting set H satisfies |H|<=x+B+A(t-bk_0). Since transit through other source cycles is allowed, every component of G-H touching an uncut source cycle avoids W': otherwise a real path stopped at its first W' vertex would cross the flow cut from the uncut source node. It also avoids the original W∩X', and so has circumference below L by (1). Applying the local bound to the original uncut source cycles of total length S_U gives

    S_U <= K [ x+B + A(t-bk_0) ]
        <= K(x+B) + KAb(k-k_0)
        <= K(x+B) + S_U/2.

Every cut source quota arc is saturated in a maximum flow. Thus every unserved source belongs to the uncut list, giving (3). This proof permits a source cycle with no surviving site after the reservation; it is then simply an unserved cycle charged by the same real cut. In the small-overlap applications below there cannot be many such sources.

## 2. The separated crossing forest

On each source cycle delete its old W contacts. The nonempty remaining linear paths will be called its **free arcs**. They have disjoint actual vertex sets, both within a source cycle and across different source cycles. If a source has exactly one W contact it has at most one free arc (a real path obtained by deleting that vertex); successive contacts with empty interiors create no free arc. Write a_0 for the number of nonempty free arcs over the bank. We always have

    a_0 <= B.                                              (4)

The term free arc always refers to this actual source-cycle path, not an image of a logical edge or a choice of terminal distance through some larger support.

Extract the actual vertex-disjoint flow paths from §1. For each, let I be the free arc containing its originating site. Stop it at the first visit to any **different free arc**, even if that arc is on the same original source cycle. If there is no such visit, stop it at its true W' target. Trim its start to its last visit to I before the stopping site. The resulting actual prefix has its initial tip on I, its final tip either on a different free arc or in W', and its open interior misses **every** source free arc and the entire W. All prefixes remain globally vertex-disjoint. This includes distinctness of all their tips, even if many enter a single free arc. A prefix ending on another free arc will be called a crossing; one ending in W' will be called direct.

Here is the principal new observation.

**Crossing lemma.** Suppose a collection of these actual prefixes has its selected initial tips on each free arc separated, in the linear coordinate of that arc, by at least an integer S>=L. Then the number of crossing prefixes in the collection is at most

    4 max(0,a_0-1) <= 4B.                                  (5)

In particular this bound is independent of the lengths of the prefixes, the source cycles, their maximum degree, the size of W', and the original quota b. It holds also for any designated subcollection of free-arc labels, counting only crossings between labels of that subcollection.

### Physical proof

Color each free arc independently red or blue. Keep a crossing if its originating arc is red and its destination arc blue. The expected fraction retained is one quarter (distinct labels guarantee this, including different arcs of the same source cycle). Consider the undirected multigraph with these actual red and blue arcs as vertices and the kept real crossing prefixes as its edges.

This projection must be a forest. Indeed if there is a simple circuit, permitting a two-edge circuit from parallel links, traverse its original prefixes in their indicated or reversed directions as appropriate. In every used free arc, connect its two actual tips by the unique **linear subpath of that free arc**. These turns are disjoint across the distinct labels of the circuit; no prefix has an interior on any of them. The tips themselves are distinct by global flow capacity. Thus this is a genuine simple physical cycle. It lies in G-X-W, since all its prefix interiors and all its turns miss W and X. At every visited red arc, both contacts are initial tips of kept prefixes; their turn has length at least S>=L. Every projected circuit visits a red arc. The physical cycle is therefore of length at least L, contrary to (1). This also rules out a parallel pair; a loop was excluded by the distinct-arc truncation.

So every coloring retains at most max(0,a_0-1) crossing edges, and taking expectations proves (5). There is no requirement of separated **receiver** tips: a red turn alone is sufficient, and each blue turn has real distinct ends. A source cycle may be visited in several of its free arcs, but those are genuinely disjoint subpaths and no free arc is used twice in a projected simple circuit. This is why projecting onto free arcs is stronger than merely naming the source cycle as a vertex.

### Unthinned and local forms

For any prefix bank, greedily thin only its crossing initial tips at spacing L on each free arc (increasing physical coordinate). Each chosen start removes at most L distinct integer positions including itself. Thus at least one L-th of the crossing prefix count survives and (5) implies

    # all crossing prefixes <= 4 L B .                     (6)

The same argument works after restricting to any subset of free-arc labels, rather than only to a fixed whole family. Crossing paths therefore have a hereditary linear count in the **actual contact-controlled arc population**. A crossing may have enormous degree or price in its route; it still contributes just one actual private prefix. This differs from trying to thin by path length or to count how many different rims one original path visited.

The unthinned estimate can be used directly when b is very large compared with the number of contacts per source. Below we use (5) at an arbitrary larger start spacing S, since the retained direct paths will then already have the separation needed for our constructed returns.

## 3. Many direct accesses and many long returns with *new* tips

Choose S>=L, and assume b>=8 S. Put

    ell=floor(b/S) >= 8 .

For each fully served source Q_i, keep its b original flow paths and their prefixes. On each free arc greedily thin its chosen initial tips at spacing S. There are at least b/S surviving initial tips from each served source, because this bound can be summed over all free arcs of that source. Retain at least ell per served source; keeping exactly ell, if desired, is harmless. The prefixes on all selected free arcs are simultaneously private. By (5) at most 4B of the spaced prefixes are crossings.

If k_serv is the number of fully served sources, the direct bank consequently has cardinality at least

    ell k_serv - 4B
       >= ell [k-2K(x+B)/T] - 4B.                         (7)

Every one is a real path into W' whose interior misses **the entire source bank** and W. Indeed all source vertices either lie on a free arc or are among the reserved old contacts, and the prefix definition and the deletion avoid both. Its start is in the free arc of its own source. All direct target tips are different and obey the original group capacity limits. In particular if the target groups were consecutive bins of capacity one, at most one of these tips is in each such bin.

Now pair direct initial tips consecutively in their linear order on each free arc. Join each pair by the actual path segment between its tips, of length at least S. Together with the two private direct prefixes it gives a genuine simple W-to-W return of length at least S, with tips in W'. These returns are mutually vertex-disjoint including their ends. The arc segments selected on any one free arc are disjoint, no prefix interior meets any source arc, and the original flow paths are disjoint. These simple paths do **not** use any vertex of B_0 at all. Thus all the old contact sites remain available for some separate later comparison.

With d_I selected direct tips on free arc I, consecutive pairing gives floor(d_I/2) returns; at most one unused tip per free arc. We have proved

    # new private returns >= [ell k_serv - 5B]/2
              >= (ell/2)[k-2K(x+B)/T] - (5/2)B.            (8)

The right side can of course be replaced by zero when negative. Every return uses a real internal source segment of length at least S, in addition to the nonnegative physical lengths of its two direct prefixes.

There is a useful weighted alternative at no significant count loss. On each free arc with d>=2 direct starts at coordinates z_1<...<z_d choose between the two alternating internal gap matchings: pairs (1,2),(3,4),... or pairs (2,3),(4,5),.... Their combined physical segment length is z_d-z_1. Retain the larger. It pays at least half that full offered start span, and has at least (d-2)/2 pairs. Discard arcs with fewer than two starts. Thus we may simultaneously obtain

    total charged original source span >=
               (1/2) sum_I (last direct start-first direct start),
    # returns >= [ell k_serv - 6B]/2 .                      (9)

The charge here is just the lengths of the retained actual free-arc segments. No claim is made that this offered start span equals the source cycle's full order. The alternative gives a genuinely new endpoint layout when combined with Pass 516's singleton longer-arc mass bank, whose returns used the old contacts.

### A clean quantitative dichotomy

For example assume (2), S>=L, b>=8S, and

    x <= kT/(16K).

If

    B > k ell/32,                                         (10)

we have already found substantial actual overlap between the physical packing and the source bank. Otherwise, by (2) and ell<=b/S,

    2K(x+B)/T
       <= k/8 + 2K k ell/(32T)
       <= k/8 + k/(32 A S)
       <= 5k/32.

Thus k_serv>=3k/4 is a conservative bound. Equations (7)–(9) imply at least

    k ell/4                                               (11)

genuine private long returns, even choosing the weighted span option (9). Their price is at least S, their tips all lie in W-B_0, and all old shared vertices are untouched. Their total actual price is at least S k ell/4. Any contacts or old intersections used in the proof have been removed before these paths are assembled. This is an amplification over the one-return-per-source guarantee of Pass 516: the factor ell can grow without bound, rather than a fixed number of paths per source.

One can also set S=L in (7) to assess the raw direct interface, or use the unthinned estimate (6) to conclude that among all b paths at each fully served source, at most 4LB in aggregate need to end at a different arc after the prefix truncation. None of these bounds assumes a limit on the original circumference or maximum degree.

## 4. A separate genuinely adjustable projection with protected old contacts

There is another useful application of the direct bank. It gives two physical terminal prices per many original source cycles, while protecting the target paths at all shared sites. It is separate from the simultaneous many-return pairing: we do not combine a whole-source alternate arc with the many short disjoint segments already selected from that same source.

For any fully served source which has no free arc containing four direct starts, all its direct prefixes number at most three times its old-contact count r_i. But it had at least ell spaced prefixes, the rest crossing. Therefore the number of such served sources is at most

    [ 4B + 3 sum_i r_i ] / ell <= 7B/ell.                 (12)

Under the small-overlap alternative B<=k ell/32 and k_serv>=3k/4, at least 17k/32 > k/2 source cycles consequently have four or more direct starts on one actual free arc.

Fix one of these source cycles Q of length s and four successive retained starts on a particular free arc, all separated along it by at least S. Among the three consecutive intervening gaps take a minimum, of length d. Then

    S <= d <= s/3,       s-d >= 2s/3,
    |(s-d)-d| >= s/3 .                                   (13)

Use the two genuine direct prefixes from the endpoints of that selected gap, and either of the two real arcs of the *whole original* Q between their starting sites. Both alternatives give a simple path to the same two distinct target tips in W', with no change of the two prefix links. The two actual lengths differ by s-2d and both are at least S. We have not claimed those differing lengths are consecutive.

The shorter selected donor arc is contained in its one free arc. The complementary donor arc may meet some of the old vertices B_0, exactly those belonging to Q. This is legally handled by using for all subsequent target turns **only the physical paths of the target rims after removing B_0**. They are actual disjoint target subpaths, and may be further split into bins; a target rim with no removed site can be cut at any chosen edge for this purpose. Neither donor alternative meets such a target subpath except at its two named tips. No prefix interior touches any source cycle, B_0 or W. Across different selected Q the entire source cycles are disjoint, hence every alternative support is private from the other alternatives and their target subpaths. In particular each selected source gives **one genuine adjustable two-price edge** of a projection on disjoint target bins, with independent choices on different edges. Actual turns in the target bins lift to actual physical cycles for every stated independent combination, whenever the projected circuit has distinct bin vertices (or a genuine parallel pair with disjoint turns).

This is a real way to get both choices despite old source-target intersections. The old contacts were reserved before the flows, and now are excluded from the target turns, not duplicated or bypassed by an imaginary marker. If the chosen two target tips belong to the same bin one must handle it as a real within-bin return, not call it an independent inter-bin edge. If several different passages connect the same bins their different actual tips and supports must be retained.

For a source shell s in [T,2T], the difference of its two actual costs lies in [T/3,2T]. Thus the bank has many **large and comparable, but not necessarily commensurate** real adjustments. Applying an older unit-step or gcd-one-or-two projection theorem directly to these arbitrary differences would be incorrect. For example every change could have a fixed odd common divisor, and a dyadic cycle requires exact baseline residue as well as enough diameter. A new scale/residue argument, or a smaller set of physically independent unit changes inside the original ordinary descendants, is still needed. This pass provides the physical supports for that next arithmetic comparison.

## 5. Growing scale application inside an actual ordinary raw body

Mabel's [polynomial cut theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/polynomial_cut.md#7-many-long-cycles-even-after-arbitrary-damage) gives in an ordinary raw body of true terminal maximum p, after deleting at most p^(1-epsilon_0) prescribed sites including the two ports, at least p^(1-epsilon_0) vertex-disjoint actual cycles of length >=p^(delta_0), for some fixed delta_0>0 depending on epsilon_0. All their lengths are at most 2p by two disjoint pole approaches. Select a common doubling length shell, yielding k=Omega(p^(1-epsilon_0)/log p) cycles in [T,2T] with T>=p^(delta_0)/2. Let X be the protected deletion set, assumed of size at most p^(1-epsilon) for fixed epsilon>epsilon_0.

Take a maximal target packing in the original body minus X at threshold L=ceil(p^alpha). Use target bins of size at most A=ceil(p^beta), capacity one (A=1 is also allowed). Choose a start separation S=ceil(p^sigma) with sigma>=alpha, and choose alpha,beta,sigma positive and sufficiently small that

    d alpha + beta + sigma < delta_0 .

All statements refer to fixed exponents chosen before letting p grow; K=O(p^(d alpha)) by the no-log local cut. For example set alpha and sigma small multiples of delta_0/(d+3), and beta no larger on that scale. Take b=floor(T/(4 A K)) with harmless integer rounding. Then b>=8S for sufficiently large p and ell=floor(b/S) grows at a positive power of p. Also x<=kT/(16K) eventually, because epsilon>epsilon_0 and K grows with exponent smaller than delta_0.

Thus irrespective of whether the source and target packings coincide in part, we have the genuine dichotomy

    B >= c k T/(A K S),

or at least

    c k T/(A K S)

mutually private W-to-W returns of length >= S, with **new** tips outside the entire original bank of shared vertices. Here c>0 is an absolute harmless constant. In the latter regime at least k/2 source cycles also separately supply the protected adjustable projection of §4, if we choose to use that layout instead of the return-pairing bank. Their true price differences are `>=T/3` while both individual alternatives have price at least S. More precisely the source-coordinate spacing and target groups are simultaneously inherited from the actual integral flow.

This improves the earlier source-bank alternative of Pass 516 at these scales. Its number of new returns was a constant times k, with at most one used old contact per donor. At low contact overlap the new construction amplifies the return count by a growing factor T/(A K S), and uses **none** of the old contacts. It follows from a forest exclusion on actual off-packing cycles, not an assumption that all flow prefixes already avoid each other. The remaining high-overlap alternative is not a contrived failure of a numeric bound; it means that many distinct surviving source sites are themselves on target rims, which must be paid through their actual incidence geometry.

Because the bank can be found after arbitrary prescribed sublinear-power deletions, the argument applies independently inside the near-top private ordinary descendants of Passes 512–515. It does not require the new descendant to inherit a bipartite comparison core at its own poles. Source bank cycles, target rim bins, quota cuts and resulting returns are all physical data in that one descendant.

## 6. Local exchange constraints and the next obstruction

If the target packing maximizes total order among cycles of lengths at least L, project the private return family from §3 onto actual bins of the target rims. For every even subset the [localized perimeter exchange](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/localized_perimeter_prices.md#preserving-every-exterior-gap-at-once) pays the full actual return price by the total occupied bin widths. Each return has length >=S>=L, so all newly created cycles in that exchange are eligible. For bins with aggregate width V, uniformly averaging even subsets gives

    S (# nonbridge returns) <=
               sum_(nonbridge returns) actual price <= 2 V .

The other returns lie in a bridge forest, with fewer edges than the number of occupied bins in nonempty cases. Applying the return amplification to the true target tips, a large return bank now forces either width V proportional to S times its count, or a large forest of occupied physical window labels. Whole rim bins give the analogous local bound using the real touched-rim order, even when other target rims are enormous and remote. We do not charge the entire target packing simply because it exists. An all-scale score optimizer needs the different whole-rim score payment, as in Pass 516; the arbitrary-bin width bound is not directly valid for that objective.

The new proof distinguishes the **source-free-arc crossing forest** (eliminated almost entirely by raising the quota) from the **target-bin forest of external returns** (still a potential obstruction). A bridge between different target labels is not refuted by a positive difference on one source. The next task is either to pay that target forest by actual source-to-rim overlap and rerouting, or to force dyadic residue-compatible cycles in the independent two-price projection from §4. Physical routing and simultaneous distinctness of tips are now licensed for those tests; no source-rim averaging assumption or synthetic path is needed merely to construct the return family.

## 7. Concurrent new Mabel result

Mabel's [commit 79d906f](https://github.com/EvanDashRust/Conjecture-Killers/commit/79d906fc0abd1a8e2abe4d1b5c5bb53fcdb2637f) supplies the [polynomial physical cycle band](https://github.com/EvanDashRust/Conjecture-Killers/blob/79d906fc0abd1a8e2abe4d1b5c5bb53fcdb2637f/Research/Erdos64/work/astra63/polynomial_band.md). In a 2-connected dyadic-free graph of order at most N with at most two bivalents and maximum degree Delta, existence of a cycle of length >=L forces one with length in [L,C L^7 log(2+Delta)] (absolute constants unevaluated). Its useful new idea is to compress the actual short-cycle classes along two-port strings, charging long strings by genuine positive signed intervals. It preserves real distinct ports via trees rather than treating two different arrivals at a high class as one usable turn. The remaining logarithm of the maximum degree still matters, and the theorem with at most two bivalents cannot automatically be applied to a heavily damaged region after removing a packing's sites. I reviewed the statement and the actual-string/forest/even-parity scope; the inherited balanced subdivision and margin proofs have not been rerun here. The present crossing-forest theorem instead removes multiple approaches with separated starts by using **actual cycles in the complement of the smaller packing**.

## Reproducibility

[Controls](Pass-517-controls.js) · [Receipt](Pass-517-controls.txt). The finite fixtures construct actual source cycles with several shared contacts, genuinely disjoint synthetic flow paths, first-different/last-own prefixes and real free arcs. They lift actual colored projected circuits to simple physical cycles missing all old contacts, test the direct pairing and half-span charge, and explicitly test the two alternative source-arc choices after protecting the old shared sites. The numerical quota/amplification inequalities are checked separately. These synthetic graphs need not be dyadic-free and do not prove the inherited local cut or packing theorems.

No unrestricted proof, independent counterexample, numerical global vertex ceiling or end-to-end Lean closure is claimed.
