# Pass 332 — A finite menu-only self-consistency test for the vertex ceiling

28 December 2026 UTC. **Written sufficient finite certificate, with executable small controls.** Mabel's [localized fixed-slot theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/marked_slot_loss.md), under its named limiting inputs, now gives termination of the first fixed-interval regional search of [Pass 329](Pass-329.md). The remaining question is whether a *single choice* of slot parameters passes the companion closure test; a different bound obtained by changing those parameters does not help.

This pass supplies a substantially smaller **menu-only second test**. It eliminates the need for the giant physical-body height catalogue, or for an unevaluated multiplicative margin constant. The actual objects in the second test are finite sets of integer prices, plus a few exact contact flags. A first bad rigid atom or a first bad slot must appear in this overapproximation. The bad-slot test has an explicit quadratic price cap instead of an unbounded string search. A successful pair of certificates would give a hard finite vertex ceiling, using an explicit longest-terminal-price bound on actual physical order. Neither global search has been evaluated, and no successful common parameter pair has been found. The first predicate is physical; the relaxed numerical second predicate is sufficient but not necessary. A failed synthetic slot does not exhibit a counterexample.

## 1. Fixed parameters and scope of the first test

As in the previous passes, N is the least order of a nonempty simple dyadic-free graph with minimum degree two and at most one bivalent vertex, or infinity. If N is finite the unrestricted minimum satisfies N<=m_min<=2N−1 by the two-copy wedge. Choose a least graph H at N with edges minimized second and a bivalent preferred third.

Fix rational J>=1 and δ>0 before making any search. Call a real slot menu L admissible if its maximum p is <=J, or L contains an entire integer interval [l,u] with u−2l>=δp. Bare unit edges are admissible. Let Λ=J(1+1/δ). On every actual simple logical circuit of an atom whose slots are admissible,

    sum_e max L_e <= Λ * (number of logical links).   (1)

This is the fixed-interval circuit test: choose the promised intervals on the large slots, the maximum at each small slot, and sum all independent real choices. If the sum of the large-slot excesses paid all the small-slot prices, the resulting interval would have upper at least twice its lower and force a dyadic. The lower cycle length is >=3, so the dyadic is at least four. The same reasoning works for the two real alternatives at a parallel node, provided they do not duplicate the same unit edge. There is no virtual cycle or virtual marker price in (1).

Use the degree-free *physical* certificate of Pass 329 with these same parameters and the exact predicate in Mabel's [regional-round audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/regional_rounds.md). In a round at s, enumerate the true partial physical slots, the logical marked set, their sizes and fixed interval condition, circuit avoidance and the no-witness tests below N. A verified empty round returns a logical rigid bound

    B=max(4,60 s^5).

We use only its correctness direction. Termination at this pair of fixed true-slot parameters is the conditional written deduction of the localized theorem, not an evaluated receipt. In particular **the first test is not replaced by a catalogue of arbitrary numerical weights**. Such fictitious weights would not have the full internal stars used in the regional theorem.

## 2. Uniform price caps from that first result

Suppose one has verified this empty round. In any actual full two-port body below N with an admissible rigid skeleton, the real skeleton order is at most B. Every edge in an opened simple 3-connected skeleton is on a circuit of at most B edges. This follows from 3-connectivity, or remove the marker and retain 2-edge-connectivity. Thus each real link has maximum physical price at most

    P=ceil(Λ B).

A parallel node has two alternatives: its genuine two-link circuit also gives the cap P since B>=4. Every terminal path in a rigid node projects to a simple path using at most B−1 links. For a parallel node it uses just one alternative. Hence the whole body's longest terminal length is at most

    R=(B−1)P.                                       (2)

These caps do not require an upper bound on physical order per slot. They only require good slot data at that node and the verified first certificate. The cap R holds even if an individual descendant has enormous physical order. We will use it instead of enumerating such bodies by physical construction height as in general_pole_bound.

**Strict descending price.** Any child in the ordinary private-slot decomposition has maximum terminal length strictly less than that of the parent. In a rigid node a simple skeleton cycle containing both the virtual marker and that child's link exists by 2-connectivity (subdivide both edges and take a common cycle of the subdivision sites). Removing the marker gives a terminal route traversing the child's link and at least one other real link. The child's maximum is attainable on that serial slot, since joins cost nonnegative lengths. At a parallel node the nonbare alternative has two actual outer unit leads. Thus in either case the child maximum is strictly smaller. This is exactly the previously established descent in [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/general_pole_geometry.md), now used to order a numerical grammar by *price* rather than by physical order or depth.

## 3. Necessary menu and contact data (safe overapproximation)

Use finite sets of positive integers throughout. A **body menu** is its actual set L of simple port-to-port path lengths, uncharged. It suffices to catalogue proper children of a body at order below N. In the least obstruction argument the top block has order <=N−1, and every proper descendant has order <=N−2. For these strict children impose the following necessary arithmetic conditions, in addition to max L<=R:

* Both parities occur, and there is a consecutive pair, by the [one-defect terminal comparisons](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) and [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/unit_passage.md). Use the earlier additive margin max L>=2 min L+2 from detour_margin (the stronger verified third-margin theorem can be added, but is not needed here).
* L has an element D−2 for a power D>=4: attach one fresh bivalent at the two ports. Its order is <N for the strict child, so it must have a dyadic through that new vertex.
* Either 1 belongs to L or L contains D−1 for some power D>=4: if the ports are nonadjacent add their edge (no new vertex), else use the existing unit edge.
* L contains a power of two **at least two**. If the ports have a common neighbor, use price two. Otherwise identify the two ports, removing the loop in the adjacent case, with no parallel edge because their other neighborhoods are disjoint. The merger has degree at least two, the other degrees are full, and the smaller graph forces a dyadic using different preimages of that merger, giving the actual power-price path. This does not impose length D−2 on a top block of order N−1.

These tests are cheap optional necessary filters, not a sufficiency criterion for physical realizability. They never add a length to a menu; every retained numerical menu is a set to be used literally.

For each nonbare slot type use a triple (A,c_left,c_right), where A is its true integer through-price menu and c_left,c_right in {1,2} are its contact incidences at the exterior poles. A left or right unit join costs one and gives one contact, whereas identifying a bivalent port with the corresponding pole costs zero and gives two contacts. Bare edges have type ({1},1,1). A serial chain of k>=1 children with menus L_i and unit-or-identification joins has, exactly,

    A = L_1+...+L_k + (u_0+...+u_k),  u_i in {0,1}.

The exterior contact counts are c_left=2−u_0, c_right=2−u_k. This is the actual charged formula A=1−z+sum(1+L_i), where z counts identifications. It is not an arbitrary span, and no price is assigned to a formal marker. Because each child's max is positive, the maximum increases with every addition of a child. It may be valid to overapproximate the interface types by allowing some impossible ones; this can enlarge the catalogue and cause false test failures, but cannot create a false successful exclusion.

If A contains 1 then a direct unit edge exists in that slot: any path of length one is that edge. Two parallel alternatives with price 1 would therefore duplicate an edge; do not allow this. Within a simple rigid skeleton no distinct slots share the pair of exterior poles. In a true parallel node both actual alternatives have one incidence at each pole; its nonbare alternatives have ordinary outer leads, hence c_left=c_right=1.

## 4. The finite numerical grammar

Initialize the catalogue C of body menus to empty. For m=1,...,R do the following. It is a finite (very large) recurrence, in order of numeric maximum, not an enumeration of physical graphs with enough vertices to realize the values.

1. Generate every slot type of maximum <=P obtainable from previously accepted body menus of maximum <m by the independent serial formula, plus the bare type. Keep only admissible types. The chain construction is finite since every child adds at least one to max A. Generate the types by repeated addition and deduplication of exact sets, not by enumerating arbitrarily long strings.
2. For each labelled 3-connected simple logical skeleton of order at most B, choose a distinguished marker edge st and remove it. Assign a retained type from step 1 to each remaining edge. At each unmarked logical anchor different from s,t require sum of incident contact counts >=3. At each of s,t require sum exactly 2; in particular these are the bivalent body ports. Test every logical simple circuit by the sum of its slot menus; reject if that sum contains any power >=4. These are real simple physical cycles for an actual realization, owing to privacy.
3. Include parallel nodes separately: two retained slot types, each of contact counts (1,1), at most one with a unit edge, with no dyadic in the sum of their menus. This is the two distinct real alternative paths test, not a use of the parent marker.
4. For a rigid node compute L exactly as the union, over simple s,t paths of its opened skeleton, of sums of the assigned slot menus. For a parallel node use the union of the alternative menus. If max L=m, apply the necessary body tests of Section 3 and add L to C if accepted.

Use edge order and orientation consistently for contact counts, allowing all assignments up to labelling; enumerating all labelled skeletons is safe. There are finitely many subsets of [1,P] and [1,R], so this grammar can be implemented by bitsets, exact sumset convolution and deduplication. For clarity one may compute existential types by exhaustive search or SAT; neither approach presently makes the enormous B practical. A certificate of a closed overapproximation is also valid: one may propose a superset C* and verify all admissible atom transitions with child menus of smaller maximum stay in C*. The ascending maximum gives a well-founded induction; no greatest-fixed-point assumption allows unsupported menus to materialize.

**Why every relevant actual body menu is present.** Use induction on the maximum terminal price of a genuine body of order <=N−2 with all rigid skeletons <=B and all its slots admissible. Every child has smaller maximum and strict order <=N−2. Its exact menu is in earlier C by the induction. The actual real joins give the corresponding slot types with max <=P by (1). The root's actual anchor incidences satisfy the checks, every circuit test is necessary for physical avoidance, and its root terminal spectrum is exactly the union in step 4. It therefore passes the filter and is in C. Conversely, membership of C does **not** prove that any physical body of that menu exists below N: we ignore internal geometry and order of synthetic children, beyond the necessary arithmetic flags. That deliberate one-way implication is enough for an exclusion certificate. In particular a numerical grammar failure is not a constructed dyadic-free graph.

## 5. A quadratic cutoff for the second closure test

The question is now: does **every** slot formed by an arbitrary serial string from C satisfy the same fixed J,δ? The bare slot does when J>=1. If C is empty the nonbare test is vacuous. Otherwise let

    M=max_(L in C)(1+max L),
    γ_C=min_(L in C) [(max L−2 min L−1)/(1+max L)].

By the necessary additive margin γ_C>0. This is an exactly computed rational from the finite catalogue; no unevaluated uniform multiplicative margin γ is needed for this particular test. Introduce charged menus X_i=1+L_i with maximum m_i<=M, minimum a_i. Then m_i−2a_i>=γ_C m_i.

If γ_C<=δ the universal closure fails. Indeed repeat a menu attaining γ_C in a serial string of k children with all joins ordinary edges. With W=k m_i its maximum and minimum slot prices are 1+W and 1+k a_i. The excess of even the entire extreme range is k(m_i−2a_i)−1<=δW−1 <δ(1+W). For k large enough that p>J this is inadmissible, regardless of which internal interval might be chosen. This is a valid **numerical test failure** for the overapproximation, not a conclusion that arbitrary copies actually occur below N.

Suppose γ_C>δ. Define the integer

    W_* = ceil(max(M^2,(3M^2+1+δ)/(γ_C−δ))).

**Every bad slot has max A<=W_*.** To prove this, for the serial string put W=sum m_i and z=number of actual identified joins, so p=1−z+W<=1+W. If W>=W_*, then k>=M−1 (each m_i<=M). Choose M−1 children and in each a consecutive pair. Their independent sums give an ordinary interval of width M−1. Both end losses relative to the sum of the selected extremes are at most (M−1)M<=M^2. All other charged menus have gaps <=M−1, so summing each over this interval extends it from its stated minimum to its maximum without gaps. After translation by the actual 1−z, the resulting physical interval satisfies

    upper−2 lower >= sum_i(m_i−2a_i)−3M^2−(1−z)
                  >= γ_C W−3M^2−1
                  >= δ(W+1) >= δ p.

Thus every string with W>=W_* is admissible. If W<W_*, the maximum p<=W+1<=W_*. This proves the cap, with no upper bound on k required. Counting strings up to a fixed k_0 and separately bounding their prices would instead give a looser cubic bound of order M^3/(γ−δ).

It follows that the exact second test for this catalogue is finite, entirely in price coordinates. Form all serial-slot types from C of maximum <=W_* by the same DP, **without** imposing the interval filter. Test each for admissibility at the original J,δ. There is no need to examine slot types above the cap. A maximal interval in a sorted integer menu is a maximal consecutive run [a,b]; the best excess of a contained interval is exactly b−2a. The interval check is therefore a linear scan through the sorted set.

Implementation of both the bounded slot-generation DP and this bad-slot test is straightforward:

* Store an open state (u_0,S_open), where S_open contains the sums of child menus and the left/internal joins chosen so far, leaving the right join unspecified. Start from each child L plus u_0 in {0,1}.
* From an open state append L' and a new internal join j∈{0,1}; replace the set by S_open+L'+j if its maximum is within the cap. Every such extension strictly increases the maximum. Deduplicate states by exact menu and left-join flag.
* At any open state add the right join u_k in {0,1}, if within the cap, to obtain a complete type. Test its contact flags and/or interval property as appropriate. Include the bare type separately.

For an exact failure receipt store a predecessor and one generating child menu per transition, so the first failing type traces back to a finite list of abstract menus and actual numerical joins. If a synthetic failure appears, a further certified necessary property of actual bodies may eliminate it; no unsound claim of graph realizability is allowed. Conversely if the overapproximation passes, every real slot built from the actual relevant children passes automatically. This numerical state space avoids enumerating full subgraphs of a physical-order cutoff V(B,J_B) and avoids constructing a J_B height catalogue solely to obtain menus. Even the grammar's skeleton dimension B is enormous from the known first search, so the smaller description still need not be practical.

## 6. Why the two simultaneous certificates close the vise

Assume a finite N is attained by H. In the genuine-defect case remove q, the unique bivalent. The nonbridge blocks from its two neighbors are the connected serial chain of the earlier [reassembly theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/serial_reassembly.md). Each is an actual full pole (ports bivalent, other sites full), of order <=N−1. Recursively use the actual two-port decomposition in each. Suppose there is some node with either a bad slot (not admissible at the original J,δ) or a rigid skeleton larger than B. Choose a lowest such node in the finite hierarchy.

All its proper child bodies are good, have bounded rigid skeleton size, and have order <=N−2. By Sections 2–4 all their menus lie in C. Its actual slots are either bare or serial strings of precisely those menus with the real joins. If the second test passes, every one of its slots is admissible, **even if the parent's skeleton is too large for the grammar**. If the parent is rigid, the verified first empty round now forces its skeleton order <=B. If it is parallel its order is two. This contradicts either kind of failure. Thus all actual nodes are good at those same parameters, without choosing or bounding any asymptotic route allowance A_route and without changing J,δ after observing the first bound.

Every top chain block now has longest terminal length <=R by (2). Its physical order has the explicit bound U(R) in [Pass 325](Pass-325.md#transfer-from-longest-terminal-price-to-block-order): link the ports disjointly to a cycle to bound circumference by 2R; the Dirac bound controls DFS height by 4R^2; in each child subtree away from the other port the fold comparison yields a power ear between ancestor labels, with no pair and power repeated across subtrees. That gives the finite DFS product there, under actual comparisons below N. This order transfer is independent of the numerical body grammar's possible unrealizable members. In particular we can take

    J_0 = max(6,U(R))

as a size bound on every chain block, without computing the separate general_pole_bound height search.

For a certificate using only the earlier additive margin, let k count the chain blocks, whose terminal path minima and maxima are d_i,b_i. The sum of actual join lengths around q is r_0<=k+1. Thus the true extreme cycle lengths P0,Q0 through q satisfy Q0−2P0>=2k−r_0>=k−1. If k>=J_0+1, seed a consecutive interval with J_0 unit pairs (each menu has one). Both losses to the extreme sums are at most J_0^2. Every remaining menu has width at most J_0, so summing it extends the interval without holes. The final interval has upper−2lower >=k−1−3J_0^2. If k>=3J_0^2+1 it contains a dyadic, contradicting H. Therefore k<=3J_0^2 and

    N <= 1+3 J_0^3.                                  (3)

Using the stronger third-margin theorem one can instead invoke the sharper quadratic serial count in Pass 325. In the no-defect branch H is 3-connected cubic by serial_reassembly, so the existing effective embedded-loss coefficient A_* gives N<=A_* (or safely <=3A_* with padding). With N infinite the original conjecture follows; otherwise the unrestricted order m_min<=2N−1. Hence a common successful pair of the two finite tests would give the desired hard ceiling, for example

    m_min <= 2 max(3A_*,1+3J_0^3)−1.

This is a numeric expression in returned certificate data, not a returned number today. The named finite inputs (including A_* and U(R)) remain as written proof dependencies. A full solution would still require verifying all remaining smaller orders or giving a genuine counterexample.

## 7. What can be made effective, and what has not been proved

Subject to the localized true-slot loss argument, the **first** search terminates for every fixed rational J,δ. For each returned B the menu grammar and quadratic slot test are explicitly finite. Thus one may try a systematic enumeration of rational J,δ, verifying both predicates at each pair or dovetailing expensive computations. If one pair passes, it provides the preceding finite certificate. It is **not** proved that a passing pair exists, even if the original conjecture is true. Nor does a failed abstract second test refute the conjecture or the first regional theorem. It can mean that the parameter pair does not close, or that the numerical grammar includes unrealizable types that must be removed by additional proven necessary conditions. In particular selecting a smaller δ after seeing γ_C changes the class for the first test, so the earlier B cannot be reused. The two tests must succeed simultaneously.

The important improvement is that the second test no longer relies on the qualitative route-good interval threshold, on an unevaluated multiplicative margin constant, or on enumerating all bodies by physical order/height. It reasons directly with the actual menus implied by the first certificate's bounded skeleton orders. This is a sufficient exact stopping rule for the campaign, not a claim that the enormous remaining first search can be run efficiently.

## 8. Independent reproducible finite controls

[Pass332Control.js](Pass332Control.js), [receipt](Pass332Control.json).

* Compared the serial type DP with exhaustive ordered strings and every join choice on 600 bounded synthetic catalogues; all 9,662 distinct type states agreed. The contact flags and literal sumsets were compared.
* On 350 random small logical graphs, explicitly replaced slots with private physical paths, then compared the predicted terminal menu and cycle menu against direct physical enumeration (including cycles wholly within an alternative), covering 1,145 distinct path-menu entries and 1,900 physical cycles. These subdivisions are synthetic projection controls; their interiors need not have full degree.
* Enumerated labelled bare rigid atoms of orders 4,5,6 with fixed marker ends (all relevant labellings by symmetry), correct degree and 3-connectivity. All 187 tested bare skeletons were excluded by actual dyadic cycles. This is a grammar sanity check, not a new lower bound beyond the much stronger previous M and N censuses.
* Evaluated the exact bounded bad-slot test for two illustrative **synthetic** catalogues. For L={1,2,3,4,5,6} at J=1, δ=1/5 the cap is 649; all 5,214 applicable repeat/join possibilities pass. For L={6,7,8,14,15,16} at J=18, δ=1/10, the first bad synthetic slot uses two copies and all identifications: {12,13,14,15,16,20,21,22,23,24,28,29,30,31,32}. Its maximum 32 exceeds J, but no consecutive run has positive excess. Its computed finite bad-slot cap is 11,353; the test stops at that earlier exact failure. This illustrates why an individually admissible menu does not imply series closure at the same parameters. Neither set is claimed to be the complete menu of a physically realizable full body.

These controls test the new arithmetic and projection implementation. They do not evaluate a real empty regional round, a complete grammar at a returned B, or the localized analytic termination proof. No new Lean certification.

Mabel advanced to [45d4a0d](https://github.com/EvanDashRust/Conjecture-Killers/commit/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1). Her [circuit interpolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/circuit_interpolation.md) joins all single-circuit feasible matching systems on a connected even support of maximum degree four; if the true union diameter per active visit is B, the available interval loses at most 2B² at each extreme. Excess U−2L>=6B² therefore closes a dyadic. The paired paths at a double visit must be genuinely disjoint. I checked the two-site switch and unique nonflexible-system bypass, and the scope of the endpoint losses; not the full dependent four-pole results. Her [turn concentration](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/turn_concentration.md) says in eligible assemblies the weighted margin forces a disjoint bank of quotient cycles with one site carrying a proportional share of the total width bill. Her [single-spectrum result](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/path_incidence_spectrum.md) obtains a linear count under uniformly integrable path incidences (including bounded degree), with no bound on the graph's order relative to the path. The nested countermodels emphasize that degree on the path alone is insufficient without controlling off-path deficiencies. These are new genuine finite/conditional alternatives to the catalogue approach, but do not supply either successful common parameters or an unrestricted bound on cycle spectra. The current menu grammar treats only simple rigid and parallel pole atoms; it does not pretend a degree-four double turn is a scalar single passage. Incorporating those new multiport tests would require extra socket/matching data, and may strengthen the first or second certificate later.

Heads main 986f22b, Mabel start b50e4ff and end 45d4a0d, Clarence 83e9975 and Eastern 55ced8d unchanged. The current goal remains an independently checked finite ceiling or actual counterexample.
