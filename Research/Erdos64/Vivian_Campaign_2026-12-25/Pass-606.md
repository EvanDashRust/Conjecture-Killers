# Pass 606 — Exclude stable moduli 48 and 80 by coupling local and global cheap-residue tests

31 December 2026 UTC. In the genuine fixed-expansion ordinary comparison setting, the smallest two remaining stable moduli are excluded by finite arithmetic plus the previously established physical routing and nested-spoke constraints. The surviving modulus is at least 96, giving the necessary fixed expansion bound **alpha <= 1/47**. This is not a bound on unrestricted counterexample order.

## 1. Exact inherited hypotheses

Mabel's [plain terminal shadow, Sections 4–7](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/plain_terminal_shadow.md#7-all-depth-phases-and-the-two-adic-part) rules out all H not divisible by 16 in the setting of [weighted linear closure §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/weighted_linear_closure.md#5-a-stronger-consequence-inside-a-common-ordinary-derivation). This supersedes the low odd modulus alternatives treated in Pass 604. Retain the full actual-slot, fixed positive expansion, exposure, logarithmic occupation, ordinary proper-body and common M=O(n) qualifications there. The odd part of H exceeds one. Every station in the exact series window has a real power spoke to an actual K label. Put d=H/2 for these even moduli. There are d-1 consecutive internal stations. Distinct selected spokes are private off the (validly folded) label except for a matching of pairs at opposite ends of the same unused parallel arm. The exceptional intervals do not cross; their distance is neither one nor any power of two, and both spoke prices are at least two. These last properties are in [nested power spokes](https://github.com/EvanDashRust/Conjecture-Killers/blob/7fca3fc/Research/Erdos64/work/astra63/nested_power_spokes.md#counting-the-loss-at-overlapping-spokes). If two actual spoke prices Q_i,Q_j give Q_i+Q_j+|i-j| dyadic, that pair therefore must be one of those exceptions. We may allow all such matchings even if some are not physically possible.

Fix a sufficiently small positive price-window coefficient epsilon for the stable H. The retained arm residue set S_i includes all actual cheap prices (up to this fixed fraction of M). Thus the individual small power spoke, if its power is at most epsilon M, belongs to S_i. Matching copies at one actual receiver and stable returns give the exact local restriction of plain terminal shadow:
```
 (S_i+S_i) intersect F_i = empty,
 F_i=P_H+{0,2i,-2i} modulo H,                              (1)
```
where P_H is the set of recurrent power residues (the sign of the two shifts is irrelevant). If the selected power is larger than epsilon M the same source supplies
```
 some e in {0,1}: for every t=e mod 2 modulo H,
                 S_i intersects t+{1,4,8,16,...} mod H.            (2)
```
This second condition uses the physical grid lemma on the actual large raw in the arm, with the other prices at their true minima. No large arm is replaced with a numerical spectrum without that input. The two-lead branch power set in (2) omits 2 itself; a residue of 2 realized by a larger power remains allowed. The station tests may be imposed on all positions simultaneously after the negligible losses of the matching/frequency selections because the fixed expansion makes the link length bounded. We only choose one station option from each matching link when building a cycle.

The fixed-window extension in Pass 604 is also available here: at a surviving section there is a sum B of the separate actual-label directional residue pools, with
```
 (B+B) intersect P_H = empty,
 B-B contains every doubled residue except possibly H/2.            (3)
```
At station i, **some translate of S_i is contained in B intersect (B+2i)**. Indeed the two directional additions differ by 2i; fix a choice at every other label. Both (1) and (3) refer to physically routable choices, not to simultaneous use of different spokes in a single link. The common small window can be taken small enough for both proofs (total arm cost in the finite cyclic program remains below the chosen linear target). The actual unknown translate may differ at each station. Since (2) is invariant under translation, a necessary condition for a large station is that the intersection B intersect (B+2i) also satisfies (2). This is the new coupling between the local power test and the global difference-basis test. Testing either one separately is insufficient.

All implications above are the cited written graph-theoretic reductions. The finite audit below independently tests the resulting necessary system; it does not independently formally verify those reductions.

## 2. Finite station and conflict tests

For a fixed H=48 or 80, write H=16p with p=3 or 5. Then P_H is exactly the nonzero multiples of 16 modulo H. Every small power at least 8 is forbidden by (1), since its double is recurrent. Thus at a station which cannot be large the actual power has to be one of 1,2,4 whose double is outside F_i.

To test the local large option (1)–(2), form the compatibility graph on residues x with 2x outside F_i; retain an edge between distinct x,y only if x+y is outside F_i. For each e and each t of parity e form the clause of permitted residues in t+{1,4,8,...}. Search for a clique which hits every one of the clauses of either parity. At a recursive step choose an uncovered clause with the fewest remaining allowed members; branch over all those members, intersecting future candidates with their compatibility neighborhood. Empty clause rejects. All tests are finite, and a work-limit abort is not an exclusion. This search is exact for the local necessary condition.

For any permitted pattern of possible large stations, consider each cyclic start of a window of d-1 consecutive integer positions. At every station where a large arm has been ruled out, assign one of its allowed small powers in {1,2,4}. Ignore all other stations, granting them arbitrary large offers and imposing no other constraints on them. For increasing forced positions i<j, if the actual gap + Q_i+Q_j is a dyadic, reject unless the gap is neither one nor a power of two, neither price is one, and this pair can be inserted into a matching of noncrossing exception intervals. In particular a position cannot have two such offending partners. This is a necessary relaxation of the physical fold condition. Exhaust the finite assignments. A surviving assignment would be only a numerical possibility, not a full physical construction.

## 3. H=48: complete global clique scan

There are exactly 78,125 maximal cliques of the compatibility graph for (3), before testing doubled differences. Independent complete Bron–Kerbosch enumeration (195,313 recursion nodes) finds 75,392 meeting the difference condition. Any actual B extends to one of these maximal cliques. Enlarging B can only enlarge its translate intersections and make the large-arm necessary test more permissive, so using the maximal cliques is safe.

For each one, test (2) on its intersection with its 2i translate for each of the 24 positions modulo d. A large position must pass **both** this test and the local clique-hitting test of §2. There are just 15 distinct permissive patterns after combining them. For every pattern, and all 24 starts of the d-1=23 station window, the finite forced-small assignment search has no survivor. Thus H=48 is excluded. The scan does not presume one actual label, since the larger intersection contains a translate of every station's cheap set even with many labels. In particular the P604 numerical H48 control for the difference test alone cannot satisfy the combined conditions.

## 4. H=80: a 2,187-pattern coarse audit instead of an enormous clique enumeration

For H=16*5 the same conclusion follows from a stronger simplification. Classify B by its residue classes modulo 16. In classes 0 and 8, at most one site is allowed (doubling must be divisible by 5), because each class contains just one residue divisible by 5. Give both count 1 as a safe upper bound. For opposite classes r,-r, 1<=r<=7, either one is empty or both are nonempty. If both are nonempty, all their pair sums must be divisible by 5, since they are multiples of 16 and must miss P_H. Distinct entries of one class have distinct residues modulo 5, so each has at most one member. If one class is empty the other has at most five members. Therefore the vector of class cardinalities is coordinatewise bounded by one of exactly 3^7=2,187 vectors f:
```
 f_0=f_8=1,
 (f_r,f_{16-r}) in {(5,0),(0,5),(1,1)}.
```
There is no assumption that these upper-count vectors are themselves simultaneously achievable.

For a station i let u_j=min(f_j,f_{j+2i mod16}); this bounds the number of residues of B intersect (B-2i) in class j modulo 16. The alternate sign in (1) and (3) means using B-2i rather than B+2i is harmless: the intersections are translates, and the existence of a parity in (2) is translation invariant. In the cheap hitting condition (2), the only residues of the offered powers modulo 16 are 1,4,8,0. Actual unit, 4 and 8 each give just one shift modulo 80, whereas the powers at least 16 use class 0. For a fixed class t modulo 16 there are five possible values of t modulo 80. If u_t=0 the shifts by multiples of 16 provide none, and the three other shifts must cover all five different t values. Each member in the corresponding shifted class can cover at most one such value. Thus a necessary condition for a large station is that for some parity e,
```
       for every t=e mod2 modulo 16,
               u_t>0  OR  u_{t+1}+u_{t+4}+u_{t+8}>=5.             (4)
```
When u_t>0 we grant unlimited coverage from the high powers; this only relaxes the actual test. Likewise we do not use the full difference property of B in this row. There are only eight resulting permissive patterns modulo the d=40 station coordinates after intersecting (4) with the exact local tests from §2. All 2,187 coarse vectors are covered, all local searches completed (880 local states), and none of the 40 starts of the 39-position window for any pattern has a valid forced-small assignment. Thus H=80 is excluded too.

The method for H80 does not assert that residues in opposite classes are singleton for arbitrary odd parts: it used 5 prime and the recurrent powers generating all its units. Larger two-parts also require different class accounting. No further moduli are claimed excluded in this pass.

## 5. Consequence and collaborative frontier

All remaining H in the stated fixed-positive-expansion regime are multiples of 16 with an odd factor >1, and H=48,80 are eliminated. Hence H>=96, d>=48. In the stable bare central graph, retain expansion (1-o(1))alpha by the rate bookkeeping of [hub difference basis §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/hub_difference_basis.md#5-consequences-and-an-arithmetic-limit). Each central link has at least d-1 interior sites and the closed link with its hanging material has bounded logical order. The same test taking one minimum-degree anchor, its own hanging material and its incident open links has boundary at most its number of neighbors k and order at least 1+k(d-1); for sufficiently large n it is at most half the stable graph. Thus alpha<=1/(d-1)<=1/47. This is a genuine strengthened necessary **logical** expansion inequality, not the earlier physical graph expansion statement or an unrestricted ceiling.

Mabel's branch advanced during this work to [4078763](https://github.com/EvanDashRust/Conjecture-Killers/commit/407876359050793b84d752a2ac54f1d521c93539). I reviewed the new statements, including [costly row reflection](https://github.com/EvanDashRust/Conjecture-Killers/blob/4078763/Research/Erdos64/work/astra63/costly_row_reflection.md), which uses a random continuing ray to charge all earlier reflected companions of a retained true price and obtains O(log M) intervals in exponentially many deep raws; [weighted power closure](https://github.com/EvanDashRust/Conjecture-Killers/blob/4078763/Research/Erdos64/work/astra63/weighted_power_closure.md), which forces growing modulus at certain power-decreasing expansion rates under polynomial physical volume; [growing modulus numerical control](https://github.com/EvanDashRust/Conjecture-Killers/blob/4078763/Research/Erdos64/work/astra63/growing_h_control.md), showing a remaining arithmetic obstruction; and [two-hub index](https://github.com/EvanDashRust/Conjecture-Killers/blob/4078763/Research/Erdos64/work/astra63/two_hub_index.md) with [bounded blocks after hub deletion](https://github.com/EvanDashRust/Conjecture-Killers/blob/4078763/Research/Erdos64/work/astra63/bounded_blocks_after_hubs.md), which gives genuine bounded local reductions in the stated three-connected setting. Also new are polynomial-order terminal run counts, short residue power-saving, geodesic growth, parity blocks, and the prescribed-gap review. Those results have separate hypotheses and remain written, not new formal verification here. Clarence 83e99751 and Eastern 55ced8de unchanged.

## 6. Independent finite receipt

[check_pass606.js](check_pass606.js) generates recurrent powers, local compatibility clauses, local clique hitting search, H48 complete maximal cliques, H80 coarse count vectors, and every forced station window. Its bounded search guards are aborts, not impossibility conclusions. Results:

* H48: 195,313 maximal-clique recursion states, 78,125 completed maximal cliques, 75,392 with the global difference property. 15 distinct resulting permissive patterns, none surviving any window.
* H80: 2,187 opposite-class count vectors, eight permissive patterns, local search complete (880 states), no surviving vector/window.
* Independent replay with cached negative pattern results gives the same counts.

These are exact arithmetic checks of the stated necessary system. Failing a numerical condition proves the corresponding conditional modulus exclusion; surviving a future row would not produce a physical counterexample. The unrestricted vertex ceiling, unrestricted expansion-to-logical transfer, and the growing-modulus case remain open.
