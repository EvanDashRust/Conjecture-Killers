# Pass 561 — common-lattice charge of ordered physical returns

30 December 2026 UTC. Written conditional reduction and independent finite path controls. No unrestricted vertex ceiling, proof or new Lean closure.

## 1. Source and scope

Mabel's [station mesh theorem, §§7–10](https://github.com/EvanDashRust/Conjecture-Killers/blob/32243e86fb136d19a156cf0b3701bbf8089eac73/Research/Erdos64/work/astra63/station_mesh.md) supplies a new route into the long-period station obstruction. Assuming a fixed positive fractional cyclic hole of size at least epsilon g in the signed price set, it descends to actual ordinary rigid bodies with terminal maximum m/g tending to infinity, immediate slot maxima O(g), and total nonbare slot maxima O(g) along *each* terminal route. Its §8 gives one lattice Lambda=(g/H)Z, H depending only on epsilon, and one C, such that every family of independently realizable terminal-price changes has sum of distances to Lambda at most Cg. It does not require the same terminal route in different applications. Section 10 leaves long-span off-path components.

The companion [actual-label theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/32243e86fb136d19a156cf0b3701bbf8089eac73/Research/Erdos64/work/astra63/station_large_labels.md) localizes large private last slots to boundedly many labels per price class; its residue and interval estimates do not yet close the large-period record. Below apply only the common-lattice conclusion to actual terminal paths of one descendant. The new tests can be used even when the return spans on its longest rail are much larger than g. They do not rely on a maximum degree.

Write d(z)=dist(z,Lambda), which is subadditive and symmetric. In each test the fixed terminal route outside all changed sections stays unchanged. The entire family of terminal prices is a translate of an independent sum, so §8 applies. Neither simultaneous feasibility across *different* tests nor an independent change for competing routes in one component is asserted.

## 2. Two separated banks, same order

Fix a real simple terminal path R; identify its positions by edge distance. Let a_1<...<a_k<b_1<...<b_k be positions on R. A proper return W_i joins a_i to b_i with actual price q_i>0 and has no other R visit. Assume its open support is disjoint from the open supports of every other W_i. Distinct endpoints are required. Prices may be arbitrary positive integers.

Reserve rungs 1 and k. Choose a list P of index pairs (i,j), 1<i<j<k, with disjoint ordered index intervals. There are TWO valid terminal-route templates.

* Left base: follow R up to a_k, then W_k, then the original suffix from b_k. Independently replace a segment a_i to a_j by W_i, the right rail b_i to b_j, and W_j in reverse. Its signed change is
  L_ij=q_i+q_j+(b_j-b_i)-(a_j-a_i).
* Right base: use the original prefix to a_1, then W_1, then follow R from b_1 to the terminal. Independently replace the segment b_i to b_j by W_i in reverse, the left rail a_i to a_j, and W_j. Its change is
  R_ij=q_i+q_j+(a_j-a_i)-(b_j-b_i).

These are simple physical routes for every choice. All detours in one template use disjoint rail sections in both banks; the base never uses the opposite bank between the reserved first and last rung. Every chosen return has private interior and is used once. The original prefix and suffix avoid both changed banks. This verifies the actual feasibility of the independent changes, not merely a formal sum.

Apply the same §8 lattice separately to the two templates. Since L_ij+R_ij=2(q_i+q_j),
```
sum_P d(2(q_i+q_j)) <= sum_P d(L_ij)+sum_P d(R_ij) <= 2Cg.
```
The cancellation of arbitrary rail spans is exact, so even enormous gaps or opposite signed changes do not weaken this charge.

With q_i<=g/(8H) for each rung, 2(q_i+q_j)<=g/(2H), so its distance is the number itself. Pair consecutive interior indices. Except at most three indices, the total rung price is at most Cg; adding the at most three bounded omitted prices still gives O_epsilon(g). In particular the bank has O_epsilon(g) rungs, including short bare chords. This is a bound on long-span *same-order* banks without any local-span condition.

## 3. Arbitrary prices, individual residue charges and adjustable rungs

Break the interior indices into disjoint triples i<j<l. Apply §2 in three tests, using respectively the (i,j), (i,l) and (j,l) pair in every triple. Within any one test pairs are disjoint ordered intervals. Since
```
4q_i = 2(q_i+q_j)+2(q_i+q_l)-2(q_j+q_l),
```
and the analogous identities hold for j and l, the sum of d(4q_i) over all indices in these triples is at most 18Cg. At most four indices are omitted (two reserves and two leftover interior indices). Thus for every fixed eta>0, all but O_epsilon(1/eta) of an arbitrarily priced ordered bank, plus the four omitted rungs, satisfy d(4q_i)<eta g. The rungs cannot all be assigned arbitrary high residues; actual multiples of the quarter-lattice remain an escape.

There is a separate, stronger test when the paths in W_i have a menu A_i of true possible prices within a private support, still with no interior R visit. All supports are disjoint off R, including their alternatives. Choose an odd number of rungs in index order. From the original prefix go across the first, then along the right bank to the next, across it in reverse, then along the left bank, and so on. After an odd number one is in the right bank, and can follow the original suffix. This zigzag route is simple: both banks are traversed only in increasing coordinate order, with disjoint rail sections, and each return is used once. All menus on the selected rungs are independent.

If k is odd use all k. If k is even use two routes, omitting first and last respectively. By §8,
```
sum_i max_{x,y in A_i} d(x-y) <= 2Cg.
```
In particular the number with an actual unit change is at most 2Cg for g/H>=2, irrespective of the absolute prices of their returns. This also covers arbitrary expensive nonbare rungs with unit variation when the proper whole-slot choices are genuinely private. In the rigid descendant of §7, if these routes use whole nonbare slots, the same two zigzags additionally charge their **total** nonbare slot maxima by O(g) (the §7 route bound); this assertion uses that whole-slot realization.

## 4. One common budget across separate windows

The same tests work across any number of disjoint rail envelopes [a_1,b_k] with separate private supports. Shared envelope endpoints are harmless if the supports touch only their own rail endpoints. Keep the original R between envelopes, using the corresponding left-base, right-base or zigzag template *within* each. The changes in all windows are independent in a single terminal route for each test type. Hence the 2Cg pair charge, 18Cg triple charge and 2Cg adjustable charge are global across the collection, not a separate O(g) allowance in every window.

For short banks of at least four rungs, the pair charge bounds the total *number* across such windows: the number of interior pairs is floor((k-2)/2), and k<=5 floor((k-2)/2) for k>=4. Every interior pair costs at least four. So at most O_epsilon(g) disjoint windows with four or more short ordered returns are possible. The count holds for differing rail lengths and arbitrary actual gaps.

For a **fixed globally private family** of short returns with distinct tips within each bank, consider the integer edge intervals of all four-rung envelopes. Select a maximum edge-disjoint list by the earliest-finish greedy rule; it has O(g) members by the preceding test. Mark the last edge of each greedily chosen interval. Every remaining interval intersects a marked edge: when the first-ending interval is selected, every interval intersecting it and not selected earlier contains its last edge. Thus one set of O(g) marked rail edges hits every full four-rung ordered crossing bank in that family. For literal chords the off-rail interiors are empty and this privacy condition is automatic. This is stronger than separately charging short-span components, as the windows can have unbounded span. Do not use it when competing off-path components can share interior vertices between disjoint rail windows.

## 5. Reversed order and the remaining escape

In a family of N short private returns with endpoints in two separated banks, all left and all right endpoints distinct, order by the left endpoints. By §2 every increasing subsequence has O(g) members. Assign each return its longest-increasing-subsequence rank; each equal rank is strictly decreasing in the right coordinate. Hence O(g) nested lists suffice to partition the family, and some nested list has at least N/O(g) members. For unit-adjustable rather than short returns the same conclusion follows from §3. We cannot assume the nested lists are jointly routable.

A nested list has a separate one-return restriction. Suppose a_i increases and b_i decreases. Its spans u_i=b_i-a_i strictly decrease by at least two. Using W_i alone in R gives the genuine saving u_i-q_i. The terminal-menu hole translates and reflects to a hole of the same width h>=epsilon g in the savings. If all q_i are between 1 and q0, with q0<h, every span misses a common cyclic interval of at least h-q0 consecutive residues, since [A+q0,A+h] is contained in every translated interval [A+q_i,A+h-1+q_i] on the circle. Thus no chain of spans with step smaller than h-q0 can cross an entire copy of the omitted interval. In particular a nested bank with q0<=epsilon g/4 and all successive span drops below epsilon g/2 has total span range at most g+O(1). A very long nested bank must make large coordinate skips.

More generally put U=u_1-u_k. Each complete period of g in the span range allows at most (g-h+q0)/2+2 mutually 2-separated spans (allow the two pieces if an interval wraps). There are at most two partial end periods, containing at most O(g) such spans. Therefore
```
k <= (1-(h-q0)/g)*U/2 + O(U/g+g).
```
For bare chords q0=1, an extensive single nested bank cannot attain nearly full combined coordinate density. This does not charge the holes across different nested lists, and does not rule out high-degree shared components or many sparse nested families. In particular these facts do not establish the unrestricted ceiling.

## 6. Independent finite controls and frontier

Independent authored integer checks: 560 layouts with k=4,...,10 and 80 fixed seeds per k, increasing a and b gaps 1..4, actual subdivided rung lengths 1..7. Both left/right templates, two shifted disjoint consecutive pair lists, every binary selection. 11,680 physical terminal paths checked for correct endpoints, vertex uniqueness, membership of every edge and exact signed price. 134,400 modular triangle inequalities and 129,600 individual triple charges checked, using g=7,11,...,51 and H=1,...,5, with distance computed as min((Hz mod g),g-(Hz mod g))/H. Separate 7,822 odd-subsequence zigzag paths checked on actual two-bank layouts of sizes 1..13 with binary direct versus length-two rungs, including either endpoint omitted. These are controls of the templates, not a census of graphs; the preceding written proofs give the general conditional bounds.

Collaborator snapshots: Mabel 32243e86fb136d19a156cf0b3701bbf8089eac73 (station_mesh.md and station_large_labels.md, new); Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged since Pass 560. Mabel's lattice/surplus/descendant dependencies remain written, not fully Lean checked.

The next pressure point is to extract a large private same-order subset, or charge the large skips of nested lists using the degree-three incidences of the uncovered positions. Section 10 of station_mesh supplies long components but not this private extraction. A shared off-path hub must not be counted as several independent returns. The unconditional finite vertex ceiling and Erdős #64 remain open.
