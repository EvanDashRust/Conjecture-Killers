# A rank and price test on the chords of a longest cycle

This is a finite refinement of the [odd-exterior-component budget of Vivian 319](https://github.com/EvanDashRust/Conjecture-Killers/blob/c28e0ac/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-319.md). Its input is a non-Hamiltonian longest cycle C of a finite simple 2-connected cubic graph H. The graph can have arbitrary order. The test retains the **locations** of the ordinary chords and uses actual maxima of private excursions. It needs no spectral hypothesis. For the power specialization use the order condition specified below.

[Thomassen's 2018 theorem](https://doi.org/10.1016/j.jctb.2017.09.008) already gives a chord on every such C. [His 2026 theorem](https://doi.org/10.1016/j.jctb.2026.03.001) gives some chorded longest cycle in every 3-connected graph. We use two individual inputs, [Cameron and Thomassen, Theorem 1.3](https://backend.orbit.dtu.dk/ws/portalfiles/portal/210757716/hkkr_cycles.pdf#page=3) and the optional independent transversal of [Thomassen 2026, Theorem 3 and Corollary 1](https://backend.orbit.dtu.dk/ws/files/433114570/1-s2.0-S0095895626000171-main.pdf#page=4). The rank test concerns the already chorded case.

## One passage per component

An exterior component U is a connected component of H minus the vertices of C. Its feet are the actual sites on C to which it attaches. Each has at least two feet, and all feet are distinct across all the components and the ends of the ordinary chords, by 2-connectivity and cubicity. Every C site has one such role. Let t count exterior components having an odd number of feet. In each odd component set aside **any one** foot. Write T for the set of t sites so chosen, B for the other exterior feet. In particular B is nonempty.

Make a multigraph Q on the gaps of C cut at B. More precisely, take one vertex per maximal nonempty interval of \(V(C)-B\) in cyclic order. Every ordinary chord gives one edge between the intervals of its two ends, allowing loops and parallel edges. Use the ordinary binary cycle rank
\[
                     \beta=|E(Q)|-|V(Q)|+c(Q)
\]
with zero rank for the empty graph. For a pair of feet in B on the same component U let \(b_U(x,y)\) be the greatest length of any simple x,y ear through U, including the two real leads. It is at least two. Put
\[
                       r=(\beta-1)_+ .
\]

**Theorem.** For every such choice T, some component U has a pair \(x,y\in B\) with
\[
                    b_U(x,y)-1\le t+2r.                      \tag{1}
\]
A stronger conclusion is an actual cycle using at least one exterior component, using each such component once and satisfying
\[
              \sum_{\text{used }U}(b_U(x_U,y_U)-1)\le t+2r.    \tag{2}
\]
It visits every site of B and every chord endpoint except possibly the ends of r chosen chords. Every set of r deleted chords leaving rank at most one works. All indicated maximum prices can be used simultaneously.

For example when every component has an even number of feet, one needs at least two independent cycles in Q. More generally if every pair on the left of (1) has maximum at least p, and \(p>t+1\), then
\[
                    \beta\ge1+\lceil(p-1-t)/2\rceil .
\]
Counting all chords in place of \(\beta\) loses information. Chords between different gaps on a forest of these connections can number arbitrarily many without contributing to the bound.

### Proof

Keep all rim edges. Delete a set R of r chords leaving rank at most one in Q, possible by retaining a spanning forest and at most one additional edge. Keep all other chords. At each exterior component create one auxiliary vertex joined to its feet in B. This vertex has even degree, so the odd vertices of this auxiliary graph are precisely B and the ends of retained chords. We call them compulsory. There is at least one odd vertex. For every rim edge f the Cameron–Thomassen theorem gives a cycle other than C containing f and all compulsory vertices.

Every use of an auxiliary vertex on such a cycle selects a pair of feet. That vertex is used at most once, so one may restore an arbitrary real passage through the component, independently for each one. No choice is made at a tip already used by another component. The lifted cycle is simple. There are at most \(t+2r\) missing C sites since every other site is compulsory. Each actual passage contributes \(b_U-1\) additional vertices when maximized. This proves (2) whenever some auxiliary vertex is used.

Suppose an alternative uses no auxiliary vertex. Its omitted rim edges form intervals paired at the used chord endpoints. No site of B lies in an omitted interval, even as its end, since the compulsory B sites must now use both rim edges. Hence in each gap of Q an even number of endpoints of the selected chords occur. Their projection is a nonzero even edge set of \(Q-R\). There is at most one such set at rank at most one.

For this fixed set the complement on the rim is unique. Its boundary modulo two is prescribed at the chord endpoints, so there are at most two possibilities which differ by the whole rim. Both rim edges at any one B site are compulsory here, selecting at most one possibility. Thus there is at most one chord-only alternative. If it exists, take f to be any rim edge it misses. Every alternative through this particular edge must use an exterior passage. This proves the theorem. Notice that the order of the endpoint choices precedes the selection of f. No disjoint paired passage in a single hub was used.

### Rigidity at rank two

Suppose \(t=0\) and \(\beta=2\). Keep **all** chords in the auxiliary graph. With zero omitted vertices allowed, no alternative can use a nonunit connector. Every alternative is Hamiltonian on the rim sites and distinct ones give distinct nonzero vectors in the cycle space of Q, so there are at most three. Every such cycle contains both rim edges at any one B site. By the parity theorem the number of alternatives is odd. It is not one, by taking a rim edge missed by that alternative. Thus **all three** nonzero even sets occur.

Write \(S_1,S_2,S_3\) for their chord sets and \(D_1,D_2,D_3\) for their removed rim edges. Each D is a matching on the ends of its S. Since the S sets sum to zero modulo two, the D sets have empty summed boundary. They all miss the rim edges at B, so the D sets themselves sum to zero. Their union must be a matching. Indeed if two different matching edges met at one site, their symmetric difference would give degree two there in the third D. Consequently the union of all used chords and all removed rim edges decomposes into vertex-disjoint alternating cycles. Every S is a union of the chord sets of whole cycles of this decomposition. Conversely each such individual chord set is nonzero and even in Q. There are exactly two alternating cycles, since their disjoint sets are independent and span both dimensions. Switching either one or both gives an actual Hamiltonian alternative on the rim sites.

In a dyadic-free graph each alternating cycle contains a nonpower number of chords, at least three. Thus the rank-two boundary already requires two disjoint such switches, and (1) also forces some external pair with maximum price at most three. Such a pair must have the same inward neighbor or two inward neighbors joined by a bridge edge. Otherwise two different inward neighbors have a simple path of length at least two inside their component.

## Charging omitted sites to actual turns

One can choose T independent on the rim by taking three candidate feet in each odd component, adding a triangle on each such triple temporarily, and using the cited independent transversal. The added triangles are solely for choosing T. Any other rule restricting the candidate sets must justify that independence separately.

Suppose there are q exterior visits and u ordinary chords used on a resulting alternative, and \(T\) is independent. There are exactly \(q+u\) intervals of missing rim edges since the used connectors have distinct endpoints and the cycle takes exactly one rim edge at each endpoint. In their open interiors at most \(2r\) omitted sites are deleted chord endpoints. Every other omitted site belongs to T. If an open interval contains j deleted chord endpoints, it contains at most \(j+1\) sites of T. Hence at most \(q+u+4r\) rim sites are missing. We have proved
\[
                 \sum_{\text{used }U}(b_U-2)\le u+4r.         \tag{3}
\]
In particular, for rank at most one the payment is by chords **actually used** and is independent of the number of odd components.

There is a third, exact test. Take the symmetric difference of the rim and the auxiliary alternative. After lifting, it is a disjoint union of simple cycles alternating selected connectors with paths of missing rim edges. Indeed at a connector end there is one removed rim edge and its chosen connector, and at every other participating vertex the two incident edges lie on one of the intervening paths. At least one such alternating circuit contains a nonunit ear. In a dyadic-free H, for **every** alternating circuit its missing rim edge count plus the prices of the used connectors must avoid every power of two, for all the independent choices. A circuit consisting just of unit chords and unit missing edges must therefore contain a nonpower number of chords. This tests each circuit separately, not the sum over the symmetric difference.

## A criterion which retains only affordable visits

Here R may be **any** deleted chord set, and use \(r=|R|\), \(\mu=t+2r\). Allow any fixed nonnegative charge \(c(xy)\le b_U(x,y)-1\) for each auxiliary pair. Taking the full value is valid. An alternative can only use pairs of charge at most \(\mu\). A site is protected if it is compulsory, is not an end of a retained chord and is on no such affordable pair. Let Z be all protected sites.

Suppose \(Z\ne\varnothing\). Use the gaps of \(C-Z\) as vertices of a new multigraph. Add all retained chords with charge zero and all affordable pairs with their charges. Keep edge identities, including the carrier responsible for a pair. Then the simple circuits (including loops and digons) of charge at most \(\mu\) in this multigraph **span a binary space of dimension at least two**.

Indeed every alternative covering all compulsory sites projects to a nonzero even edge set of total charge at most \(\mu\), by the preceding argument at Z. Its edge set uniquely determines the rim choices, since both rim edges at any one protected site are required. It also determines the auxiliary turns, with only one visit per hub. Thus distinct alternatives give distinct binary vectors. There must be at least two alternatives, or a missed rim edge of the sole alternative contradicts the parity theorem. In fact the total number of alternatives is odd by applying that theorem at a rim edge incident to Z. Finally a nonnegative-charge even set decomposes into simple circuits of no greater charge. The span bound follows. One need not assume that a circuit found by this necessary test itself lifts if it uses a hub more than once.

## Prescribing power-price pairs

Now suppose the graph is dyadic-free and the order comparisons of [Vivian's power-ear lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/422d197/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-318-Addendum.md) apply on the tested carriers. In particular this holds at an actual cubic one-defect order minimum. If every exterior component has two or three feet, in each choose the largest power p on any actual ear, including two. For three feet set aside the third. This T is not asserted independent. Each hub has two remaining feet, so the matching of prescribed power pairs is literal. The theorem gives
\[
                  \sum_{\text{used }U}(p_U-1)
                              \le t+2(\beta-1)_+                \tag{4}
\]
with at least one component used. This is a finite obstruction in the **opposite direction** to a long-ear supply. If all demanded powers exceed the right side plus one, that cycle cannot be longest. All the actual powers can also replace their respective ears in the alternating-circuit test. More generally this works with other components present, using the smallest \(b_U-1\) for an unrestricted component in place of its prescribed charge.

At a three-edge shore with three distinct inward ports and at most one additional bivalent beyond either pair, [the spare unit theorem](spare_unit.md) gives a unit pair for each visit. Its true order must be below N. At a 2-connected four-edge shore with four distinct inward ports, [the two-spare theorem](fixed_two_spare_step.md) gives a one- or two-step change between any prescribed pair. Fix one alternating circuit, and select the two witnessing realizations per eligible visit. Let the lower total with the actual intervening arcs be L. With j unit and k two-step options on distinct components, every price in
\[
                    L+\{0,\ldots,j\}+2\{0,\ldots,k\}
\]
occurs as a simple cycle. If the parity of L is odd and \(j=0\), one may use [the parity correction](split_parity.md) at any one eligible cubic shore and drop that one step. A power in the resulting even progression or interval gives a dyadic. L includes the full cut edges and need not agree with the selected powers of (4).

## Prescribed simultaneous turns at an even four-foot component

Instead of a hub with four feet, install two separate two-valent auxiliary vertices for a chosen **feasible matching** of its feet. Use distinct inward ports. Such an installation is available for at least two matchings by 2-connectivity of the component. When both links are used, one must have actual vertex-disjoint paths with precisely this matching. One can ensure a one- or two-step difference of *fixed-pairing* totals for this use via [minimum steps](minimum_steps.md) under its additional port-free cut hypothesis.

The parity proof of (2) with this installation charges a single visit at its own maximum minus one. For a double visit use the maximum **joint** price including all four leads minus two. Both the rank proof and (3) remain valid with q counting individual nonunit links. For the affordable-visit test, assign separate nonnegative charges no greater than the respective single charges, whose sum is no greater than the joint charge. The original fixed matching of the auxiliary cycle is feasible by construction. For the alternating-circuit test one may reinstall the pairing for just that circuit when it uses both links, choosing any pairing different from its actual complementary pairing. This may change the rest of the decomposition, but the resulting circuit itself remains simple. A single usage on one circuit admits its ordinary single-visit test independently of any other circuit.

The tests require a non-Hamiltonian cycle so B is nonempty. They are necessary restrictions on a proposed longest cycle, not a uniform bound on \(\beta\), the number of carriers, or any individual odd part.

## An arbitrary-degree incidence selection

All conclusions before the power-price specialization also hold on a longest cycle of a simple graph of arbitrary degrees with the following **selected** data. Choose any matching of its actual chords. Assign every remaining rim site either to one actual incident exterior component, with one fixed attaching edge, or to the initial omitted set T. In each component require an even number of assigned feet (possibly zero). Add no other incidences. Use \(t=|T|\), let B be the assigned feet, and require \(B\ne\varnothing\). In all prices use the indicated actual attaching edges. Conditionally, (3) applies when T is independent on C. All auxiliary degrees on C now agree exactly with the preceding proof, including when T has a forced singleton. Even if two assigned attaching edges use the same inward neighbor the corresponding maximum price is simply two. No simultaneous use of that neighbor is needed. Ignored incidences do not prevent any of the indicated simple cycles from occurring in the original graph.

One may optimize the selection by choosing a matching on the real sites in which two sites can be paired when they have a common incident exterior component. Assign each matched pair to a chosen such witness. A component witnessing several pairs has an even number of assigned feet, and its **one** auxiliary hub still permits just one simultaneous visit. If a perfect matching exists off the selected chord ends, the rank-two rigidity test applies with \(t=0\) in arbitrary degree. This version deliberately permits additional unmatched sites beyond the number of odd incidence components used for [Vivian 321](https://github.com/EvanDashRust/Conjecture-Killers/blob/374dcd2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-321.md). In exchange it maintains an explicit single visit and actual maximum-price control. The cubic theorem above requires no such matching search.

## Control

The [independent checker](check_chord_rank.py) constructs four small 2-connected cubic graphs and enumerates their actual simple cycles. For twelve longest cycles in each graph it tests every set-aside choice and every subset of retained chords. The hub cycles are enumerated directly and each selected exterior pair is priced at the maximum among all its real passages. The [receipt](check_chord_rank.txt) includes 4,576 tests, with 3,254 instances of rank at most one forcing an exterior visit. Four tests have a nonempty protected set and check the dimension of the affordable cycle space directly. The fixtures allow dyadics and test the parity and longestness arguments, not the upper comparison at N. Run with Python 3 and assertions enabled.
