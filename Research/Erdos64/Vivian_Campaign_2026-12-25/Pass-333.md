# Pass 333 — Ring-compatibility certificates with bounded exceptional slots

28 December 2026 UTC. **Written finite certificate strengthening, with independent physical and arithmetic controls.** The previous [menu-only closure test](Pass-332.md) requires every hypothetical string of catalogue menus to have the fixed interval property. That is stronger than what an actual smallest obstruction needs. Some such strings cannot occur at all, because their pieces can be reassembled into a *smaller physical graph* that has no dyadic cycle. Moreover, a large rigid atom permits only a bounded number of exceptional slots if all its frequent types satisfy a weaker compatibility test.

The new certificate permits a finite family of bad slots without losing the degree-free regional bound. It is strictly less restrictive at the slot-test stage than the previous universal test: Section 7 exhibits an exact synthetic catalogue failing the previous test but passing the new frequent-family requirement. Neither a complete invariant catalogue nor a successful true-slot regional round has been evaluated. The unrestricted vertex ceiling remains open.

## 1. A physical ring with precisely controlled cost

Continue with the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/terminal_comparison.md): N is the least order of a nonempty dyadic-free simple graph of minimum degree two with at most one bivalent vertex, or infinity. If finite, the unrestricted minimum lies in [N,2N−1]. Every comparison below is **strictly below N**, and has all degrees at least three except possibly a single new bivalent.

Let P_1,...,P_h be actual full bodies (two distinct bivalent ports, all other vertices of degree >=3), each without dyadic cycles, with orders n_i and exact uncharged simple terminal spectra L_i. Take disjoint copies. For h>=2 join exit to entrance cyclically. At each interface either identify the two ports (cost 0) or join by an ordinary edge (cost 1). To realize total cost c=h+1, use all ordinary joins, subdividing exactly one of them with a new bivalent vertex. Thus every integer c from 0 to h+1 is possible. The sole excluded case is h=2, c=0, with both bodies containing the direct terminal edge (1 in both menus); this would create a repeated edge. No other pair of original edges can coincide: distinct pieces share at most one vertex except for the two identifications when h=2, and then only the two possible direct terminal edges can coincide. No ports within a body are identified with each other. All original nonports retain full degree. An identified port has degree four; a port at an ordinary or subdivided join has degree three.

The new physical order and the noninternal simple cycle menu are exactly

    n_ring = sum_i(n_i−1) + c,
    C_cross = L_1+...+L_h+c.                         (1)

A crossing cycle must use the ring interfaces all the way around. For a join edge this follows by removing that edge; for an identification a simple crossing cycle uses one incidence from each neighboring body. Entering and leaving a body through its same port would repeat it, unless the cycle is wholly internal to that body. This argument also covers the two-body ring with both ports identified when the duplicate-edge exception does not apply. Conversely each choice of one simple terminal path per body gives a simple physical cycle. There are no marker lengths or artificial shortcuts in (1).

**Ring necessity.** If n_ring<N, then L_1+...+L_h+c must contain a power of two >=4 for every licensed c. Otherwise the newly made simple graph is itself a smaller one-defect obstruction. This is an extension of the physical block-ring comparison in Mabel's [serial alignment](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/serial_alignment.md). Here the order test licenses *all* costs in a small multiset, including the one-defect closing cost h+1.

## 2. Local pruning with arbitrary subsets and repeated bodies

Use the physical two-port decomposition from [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1/Research/Erdos64/work/astra63/general_pole_geometry.md). A real nonbare slot consists of a serial chain of k actual child bodies. Let u be the number of ordinary *internal* joins, excluding the two outer leads. The physical order of the chain alone is

    n_chain=1+sum_i(n_i−1)+u <= |P|−2 <= N−3.        (2)

For a simple rigid atom the other two or more logical anchors are outside the chain. For a parallel node both outer leads are ordinary and its two distinct exterior ports are outside the chain. Thus the inequality is valid even in a top body of order N−1.

Choose any submultiset of the actual child occurrences I (not necessarily contiguous), with h>=2. Let p_i=max L_i, so n_i−1>=p_i. Rearrange the chosen bodies in a new physical ring; by (1) and (2) it has order <N for each of the costs

    0 <= c <= min(h+1, u+3+sum_(i notin I) p_i),    (3)

apart from the duplicate-edge exception. Indeed
n_ring−n_chain = c−1−u−sum_(i notin I)(n_i−1) <=2.
This is safe even if the original children touched one another at shared ports: the exact order formula already accounts for those identifications. No assumption about the actual child orders beyond their longest-port lower bounds is needed. Different choices of I can be tested independently; no simultaneous physical realization of all the comparison rings is claimed.

This gives an inexpensive repeat-rank variant. At a given child P_j of order n_j, suppose at least h children of the slot (including P_j itself) have order >=n_j. For each 2<=r<=h, a comparison ring of r *copies* of P_j has order r(n_j−1)+c<=n_chain+2<N for c<=min(r+1,3), as the original total pays at least r(n_j−1). Each such rL_j+c must hit a dyadic. Define the capacity of a menu to be the largest h (up to the string length in a finite test) for which all these repetition tests hold; stop at the first failing repetition, skipping the known duplicated unit case. When the actual children are sorted from largest order to smallest, the child at position h must have capacity at least h. Consequently the capacity multiset sorted from smallest to largest must satisfy cap_i>=i for every i. This follows by the usual sorted matching criterion: if the ith smallest capacity is <i, at least i children can fill only i−1 positions. It is a necessary test, with no actual order information needed.

For example L={6,14,18,31,32,34,39} passes the original lone-body numerical filters. It fails the repeat ring with r=2,c=3 (there is no length 2^j−3 in 2L), so its capacity is one. Two copies in one slot are impossible by (2), even though the numerical sum is a bad slot at J=41, δ=1/10 (max 78 and best interval excess −12). The one-menu catalogue would fail unconditional arbitrary-string closure but has no licensed repetition of length >=2 in an actual slot. No physical body realizing this synthetic L is asserted.

The strict-child filters of Pass 332 are still required on genuine body menus. These extra comparisons strengthen them rather than replace them. The local subset and capacity tests should be applied to a proposed string or its multiplicity vector **before** deduplicating by the final menu and contact flags. A type that has one invalid generator can have another valid generator. It is not safe to retain only the first predecessor of an exact menu and reject it because that predecessor fails a physical comparison.

## 3. Frequent menus in a large atom

Fix a finite proposed set C of uncharged full-body menus, and an integer K>=2. In any one actual atom with all child menus in C, let a be its number of logical anchors (including the two outer ports). For every child the nonport vertices are private, mutually disjoint and not logical anchors. In particular

    a + sum_(all children i)(n_i−2) <= |P| <= N−1.  (4)

Assume a>=2K+1. For any actual submultiset of 2<=h<=K children **anywhere in the atom**, the ring in (1) has order

    sum_(selected i)(n_i−2) + h+c
              <= sum_(all i)(n_i−2)+2K+1 <= |P|.

Hence every cost c in [0,h+1] is licensed by N, except the duplicate direct edge when h=2,c=0. The selected children need not be in the same slot or be mutually nonadjacent in the original atom; the disjoint nonport count (4) is what makes the reassembly comparison legitimate.

Call a subset F of C K-compatible if **every multiset of h menus from F for 2<=h<=K**, with repetition, passes all these ring tests. For the atom define F as exactly the menus occurring at least K times among its children; each such multiset can be taken from distinct actual occurrences, so F is K-compatible. All other menus occur fewer than K times each. Thus at most

    T = |C|(K−1)                                    (5)

child occurrences have rare types. At most T real slots contain any rare type. This is a bound on occurrences, not on degree, physical sizes, or number of logical edges. It uses the real degree restoration of (1), not an arithmetic assertion that the entire atom has a cyclic path for arbitrary selected child menus.

K-compatibility is downward closed. It can be tested by finite multiset convolution. Equivalently, store each failing multiset as a conflict; its support cannot be contained in a compatible family. Only maximal compatible families need be checked below. More detailed certificates may use the actual truncated counts min(K,count_L) instead of a frequent/rare split: any bad string containing a failing multiset of size <=K cannot occur in an atom with a>=2K+1, even for rare types. This extra direct exclusion is optional.

## 4. A weaker finite slot test

Choose rational J>=1, δ>0, a nonempty finite C satisfying the Pass 332 necessary menu filters, and K>=2. As there, define

    M=max_(L in C)(1+max L),
    γ_C=min_(L in C)(max L−2 min L−1)/(1+max L).

Require δ<γ_C. By the [quadratic cutoff proof](Pass-332.md#a-quadratic-cutoff-for-the-second-closure-test), every inadmissible string formed from C has maximum physical price at most

    W=ceil(max(M²,(3M²+1+δ)/(γ_C−δ))).              (6)

The previous proof seeds an interval with M−1 consecutive pairs and absorbs the remaining menus, using the exact join translation 1−z. It does not require all strings to pass; it places all failures below W. Thus even if C fails universal closure, the cap remains valid. It also applies to every subcatalogue.

Replace the previous universal closure by the following finite requirement:

    For every K-compatible subset F of C,
    every serial slot using only F is admissible
    at the SAME J,δ.

The bare unit slot always passes. Enumerate strings of maximum <=W by exact menu DP, with all joins and no interval prefilter. One may use canonical count vectors instead of ordered strings because the sums and total joins commute; the two outer join flags still determine the contact counts. If the local pruning tests of Section 2 are used in this verification, they are necessary for actual strings in an actual atom, not for numerical strings, and must retain alternate generators. The simpler test above does not need that extra pruning. The empty compatible subset is vacuous.

In a large actual atom with child menus in C, Section 3 now proves that every bad slot contains a rare child. Thus **there are at most T bad slots**, although the catalogue need not satisfy arbitrary-string closure.

## 5. Apply the regional certificate after removing exceptional slots

Take a verified empty regional round at s at these same fixed J,δ, with the actual retained-slot interval tests and the no-witness comparison of [Pass 329](Pass-329.md#6-recovered-logical-region-and-finite-test-with-no-degree-bound) and [Mabel's exact regional predicate](https://github.com/EvanDashRust/Conjecture-Killers/blob/b50e4ff7a3ac35034c244decd51f844fea2da2da/Research/Erdos64/work/astra63/regional_rounds.md). The extraction's forward implication works for arbitrary partial graphs of fixed slot data and damage d<=a/(20s^5). The previous 60s^5 bound is its three-mark case. The termination proof is conditional on the separate localized-loss theorem; no empty round is claimed here.

In a simple rigid opened atom of order a>=2K+1, remove every bad slot (entire physical expansion, retaining the exterior anchors). Mark its two ends, as well as the two ends of the absent marker; pad to at least three marks. The marked set has

    d <= 3+2T.

All retained slots are actual private full expansions and meet the interval test at J,δ. Every actual simple retained circuit has mean price <=Λ=J(1+1/δ), by the independent cycle-sum interval argument of Pass 332. The removed edges are incident only at marked anchors. Therefore nonanchors and unmarked anchors retain all their physical incidences. Every nonempty logical set off the marks has at least three outside logical neighbors: in the original simple 3-connected skeleton (whose marker has both ends marked) it has at least three since the complement includes the three marks, and none of its incident edges was removed. The result need not be connected. Its physical order remains <N; hence the precise regional predicate is applicable. If a>=20s^5(3+2T), the empty round would be contradicted.

It follows that **every** actual atom whose children lie in C has skeleton order at most

    B=max(4,2K+1,20s^5(3+2T)).                      (7)

Small atoms and parallel nodes are covered without a regional assumption.

We still require a price bound on its full original slots, including those just removed. Put Q=max(ceil J,W). Every slot of maximum >Q is admissible by (6); every other slot costs at most Q, whether bad or good. On a simple physical circuit, substitute the guaranteed intervals on the former and fix the maximum on the latter. If δ times the sum of maxima of the former were at least the sum of fixed small prices, the resulting integer interval would have upper endpoint >=twice its lower and hit a dyadic. Its physical lower endpoint is >=3. Thus every circuit of l logical edges satisfies

    sum of actual maxima <= Q(1+1/δ) l.              (8)

This uses no claim that the removed slots were admissible at J,δ. Every real edge of a simple opened 3-connected atom lies on a circuit of length <=B, also true for the two actual alternatives of a parallel atom. Hence

    P_max=ceil(Q(1+1/δ)B),
    R=(B−1) P_max.                                  (9)

All slot maxima are <=P_max, and the maximum actual terminal price of the whole body is <=R by its exact path projection. The regional predicate is still at the original J,δ, NOT Q,δ; (8) is a separate circuit estimate used only after the skeleton has been bounded.

## 6. A finite invariant-catalogue certificate for a hard ceiling

Unlike Pass 332, one may propose a finite invariant C in advance, without deriving it from only fully admissible atoms at a returned B. Verify the following three finite conditions.

1. The fixed-data regional empty round at J,δ.
2. The compatible-family closure of Section 4 at those same parameters and integer K.
3. With (7)–(9), enumerate all simple 3-connected labelled skeletons of order <=B, with distinguished marker removed, and all parallel atoms. Assign arbitrary slot types made from C with price maxima <=P_max, plus the bare type. **Do not filter by interval admissibility**. Use the exact contact counts, anchor degrees, unit-edge simplicity, physical cycle-sum avoidance and root price calculation of Pass 332. Retain root menus satisfying the strict-child necessary tests and require every one to belong to C.

Step 3 is finite: all sequence sums increase maximum on adding a positive-price child, so every slot has at most P_max children. The state space of exact numerical sets and contact flags is finite. It can optionally use the necessary comparisons above to discard invalid generators. As an overapproximation, it can ignore actual internal orders and additional geometry; success is sufficient, failure is inconclusive. There is no need to enforce the rare count in this grammar, since (7) already bounds the actual parent; including it with correct occurrence provenance only reduces the test.

If all three tests succeed, use induction on the actual finite decomposition tree of any full body of order <=N−2 in a minimum H. The leaves and all later nodes have their proper child menus in C by induction (trivially so at leaves). Sections 3–5 guarantee the parent skeleton and price bounds even if it has bad slots, so it is included in Step 3 and its menu lies in C. The top blocks of H−q of order possibly N−1 also have their children in C. They satisfy (7)–(9) but need not pass the strict-child D−2 filter. In particular their maximum terminal price is <=R. This proof does not assume that a numerical cycle menu used in Step 3 is the menu of a realizable body.

The actual physical-order transfer U(R) of [Pass 325](Pass-325.md#transfer-from-longest-terminal-price-to-block-order) and the serial interval bound of [Pass 332](Pass-332.md#6-why-the-two-simultaneous-certificates-close-the-vise) yield, with J_0=max(6,U(R)), N<=1+3J_0³ in the genuine-defect branch. In the no-defect branch retain the earlier effective embedded-loss bound safely padded as N<=3A_*. Consequently a successful triple certificate gives

    m_min <= 2 max(3 A_*,1+3 J_0³)−1.

These are finite formulas in returned certificate data, with the same named proof dependencies. This is a relaxed sufficient test, not a termination theorem for finding C, J, δ and K. If the regional round is known only for a changed interval condition, it must be rerun for the fixed parameters used in these tests.

## 7. Exact controls and a strict improvement over arbitrary-string closure

[Pass333Control.js](Pass333Control.js), [receipt](Pass333Control.json), written independently without executing collaborator code. It compares predicted ring sizes and cycle spectra against direct physical enumeration on 1,719 constructed rings (13,758 simple cycles; 25 duplicate-unit cases correctly omitted), compares multiset and ordered compatibility on 1,470 subset tests in 250 catalogues, and checks the exact local, repeat-rank and global order budgets in 1,500 arithmetic cases. The synthetic physical bodies in the projection tests need not have full degrees or be dyadic-free; these are controls of (1), not witnesses satisfying N.

A stronger illustrative catalogue is

    A={6,7,8,16,17,18},
    B={16,17,18,19,20,21,25,31,33,36,41,43,47,52,57,62,64,65}.

Use J=77, δ=1/10, K=2. Both pass the original individual strict-child menu filters, and γ_C>δ. Both singletons are 2-compatible but {A,B} is not: A+B has no element D−2 (for relevant dyadics D=32,64 the missing values are 30,62). The ordinary two-lead ring of those two bodies would thus contradict N whenever its order is licensed. In fact the global ring test excludes that pair outright whenever there are at least five logical anchors. Individually both singletons satisfy arbitrary-length serial closure at these same parameters. For A, repetitions h=1,2,3,4 have maximum with all joins 20,39,58,77; h=5 gives the complete interval [30,90] before joins and worst excess 24 at maximum 96. This interval is wide enough to absorb A indefinitely and the excess slope beats δ. For B, h=1 has maximum 67, h=2 has worst excess 23 at maximum 133, and h=3 gives [48,195] before joins, with worst excess 95 at maximum 199 and the same indefinite absorption. Worst-case shifts are all h+1 ordinary joins (they increase price while reducing excess).

Yet the mixed slot with A+B+3 has maximum 86 and largest interval excess −18. The previous full-C string closure fails; the new maximal-compatible-family test succeeds. In actual large atoms this mixed bad pattern cannot be realized by the two-body comparison. For the conservative rare estimate (5) one can use T=2, hence (7) gives B=max(5,140s^5). This example does **not** solve the true catalogue invariance Step 3 or evaluate a regional round; it proves strict weakness of the newly required serial test.

A limit of the method is the earlier C={6,7,8,14,15,16} singleton menu (interpreting C as a family of one set). Its two-copy zero-join sum is still bad at J=18, δ=1/10, but every repeated ring passes: for h=2,3 the cost tests succeed by direct enumeration, and for h>=4 its h-fold sum fills [6h,16h], whose shift by c<=h+1 has positive excess. Increasing K can never eliminate this synthetic singleton by ring tests. No physical realization of any synthetic menu is asserted. Further work must supply a stronger necessary property of actual full bodies or a successful invariant catalogue; neither ring comparisons nor the narrower finite predicate alone establish the final bound.

Branch heads checked at start and end: main d7dc823, Mabel [45d4a0d](https://github.com/EvanDashRust/Conjecture-Killers/commit/45d4a0d028b41f61b366beb22e3ac0d7e8ca2cc1), Eastern [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). None of the collaborator heads changed in this pass. This work uses the exact physical order and shared-port comparison rather than assuming new independent lengths or using a quotient walk. No new Lean certification.
