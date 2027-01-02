# Pass 908 — Leviathan: exact pair-isolating bank transfers in the three-bank obstruction

Pass 907 gives the real three-bank theta remaining after the long disconnected bounded-strip branch, with two actual exterior connectors. Its complementary cap comparisons leave the pair of a dyadic witness partly uncontrolled. Here a different smaller-order comparison preserves two of the three entire old pair spectra and forces the dyadic on a **specified third pair**. This uses physical transfer of ordinary pieces between the banks, not identification of unrelated connector routes. The result applies for unequal repeated terminal ratios and for identical repeated menus. Equal-ratio incomparable fringes are a genuine residual arithmetic exception.

## 1. Exact transfer without copying physical pieces

Use the physical theta of Pass 907. For a bank i, write S_i for the sum of actual charged ordinary-piece menus X=1+L, each independent terminal path L traversed in its own real component. Its actual connector-to-connector menu is 1+S_i (there is one more real link than pieces). For pair i,j the actual old cycle menu is
```
T_ij = L_ij + R_ij + S_i + S_j + 2,
```
where L_ij,R_ij are the actual connector pair spectra (trivial zero if contacts coincide). A simple cross cycle uses exactly two whole banks and one path in each connector. Internal cycles are confined to their actual constituent bodies.

Choose three distinct indices i,j,k. From i select a nonempty packet of real pieces with exact charged sum menu U and from j a nonempty packet with exact menu V. Denote the remaining true sums by I,J. Transfer **the actual U packet pieces** to bank k; discard the V packet entirely. Retain at least one piece in i and j. Reconnect all three genuine chains by real edges to their original corresponding connector ports. All remaining physical degrees are restored, the original possible defect stays in its connector, and different retained bodies stay vertex-disjoint with distinct own ports. No new duplicate edge arises. The result is connected, simple, and strictly smaller by the physical order of the discarded V packet. Each internal cycle was already present.

Its pair i,k menu is exactly the old menu, since I+S_k+U=(I+U)+S_k. Its pair j,k menu is contained in the old one whenever
```
J+S_k+U  subset  J+S_k+V.                        (1)
```
The simple sufficient condition U subset V is stronger than necessary. Under (1), both pairs involving k are dyadic-free. Minimality therefore forces a dyadic **on the designated pair i,j**, with actual price
```
D = p+q+2+x,   p in L_ij, q in R_ij, x in I+J.   (2)
```
The witness comes from two genuine paths in disjoint original connectors. This is a new pair-specific minimum comparison independent of the location of the defect, and doesn't assume an exponent shared with any other comparison.

## 2. Unequal ratios always admit such packets; exact fringe criterion at equal ratio

For two fixed bounded menu types X,Y with charged extrema a_X,b_X and a_Y,b_Y, suppose b_X/a_X<b_Y/a_Y. Choose positive integers t,s with
```
b_X/b_Y < s/t < a_X/a_Y.
```
The interval is nonempty by the strict ratio. Scale the integer pair by a common positive multiplier until the endpoint margins satisfy
```
t a_X >= s a_Y + K^2,    t b_X <= s b_Y - K^2,
s >= K.
```
The actual s-fold independent Y menu contains [s a_Y+K^2,s b_Y-K^2] by the ordinary unit-pair seed of Pass821. Thus the entire t-fold X menu is contained in it. This implements (1) by transferring X pieces from the lower-ratio bank to the third and discarding Y pieces from the higher-ratio bank. All requirements depend only on K, because bounded ordinary charged menus are subsets of {1,...,K} and there are finitely many types. A fixed K therefore supplies a common finite multiplicity threshold for every unequal-ratio type pair, not a threshold depending on the minimum N. The actual copies must be available in the two selected banks.

When X=Y exactly, equal numbers suffice and preserve pair j,k exactly. For distinct types of equal ratio, choose positive t,s with t a_X=s a_Y (hence t b_X=s b_Y). The two affected j,k sums now have the same extrema. Apply Pass821's exact fringe model to their full bounded bank menus: the central interval is identical, and only offsets below K^2 at the two extremes need comparison. In particular (1) holds if the **old** j,k bank already contains at least K^2 copies of X, because adding t copies doesn't change its capped X multiplicity and discarding Y only reduces capped counts. The same conclusion holds if each added low or high difference from X that is smaller than K^2 can be expressed in the corresponding old fringe monoid using types whose old capacities are at least K^2. For each new offset below K^2 the representation still needs fewer than K^2 positive summands in total, so the indicated old capacities suffice. These are sufficient exact conditions, not assumptions that fringes fill automatically.

Accordingly if each long bank has an arbitrarily repeated type, every pair with unequal chosen ratios (or identical type) can be isolated. When all three ratios are different, each of the three pairs has its own full family of physically isolated witnesses. A same-ratio pair may still admit the exact finite fringe test. A pure ratio argument cannot eliminate all the exceptions.

## 3. The targeted witness is pinned to the lower bank fringe

Let A,B be the original extrema of S_i+S_j and C=K^2. Assume at least K pieces combined. The whole actual central interval [A+C,B-C] is attained. Let a_U,b_U,a_V,b_V be extrema of the removed packets. Choose them with b_U+b_V>=C (enlarge the fixed packets together if necessary; for identical packets this is immediate for enough copies). Since the original pair menu avoids dyadics, the *same* actual connector paths p,q in (2) give
```
x not in [A+C,B-C].
```
But x<=B-b_U-b_V<=B-C. Hence necessarily
```
A-a_U-a_V <= x <= A+C-1,
D-2-A-C+1 <= p+q <= D-2-A+a_U+a_V.               (3)
```
This constrains the designated pair, not the union of all three pairs, and it works for every feasible packet multiplier while the banks retain nonempty chains. For a fixed K and fixed type pair, a fixed packet choice gives a bounded fringe width independent of their total lengths and of both connector orders. Different comparisons need not force the same D. Formula (3) is the relevant new window for the dominant connector from Pass907.

## 4. Exact adversarial equal-ratio warning

The purely numerical menus {3,7,8,15}, {3,9,10,15}, {3,11,12,15} all have charged extrema 3,15 and an actual-in-menu unit pair. They satisfy the additive numerical margin b-2a>=2. If each of the three banks uses only its own indicated type, an equal-count transfer of one type into the third bank can introduce an offset absent from the old pair j,k: the first type has lowest positive lower offset 4 absent from the other two, the second introduces lower offset 6 absent from the other two (4 cannot be combined to make 6), and the third introduces upper offset 3 absent from the other two. For every choice of donor, target and remaining bank, the new fringe is not contained in the old one, even at large counts. This is an arithmetic control only, not a description of realizable ordinary poles or actual counterexamples. It prevents an unjustified universality claim for equal-ratio transfers.

The next useful physical question is whether the finite ordinary types in a true minimum with equal ratio can have these mutually incompatible old fringes, or whether physical minimum-order substitutions already restrict their simultaneous use. For all pairs admitting the transfer the new exact fringe witness holds without those extra hypotheses. The absolute three-bank ceiling, BC-WEAK, BC-STRONG, and Erdős #64 remain open.

[Controls](check_pass908.js) and [receipt](check_pass908.txt) independently enumerate contained unequal-ratio packets, identical packet transfers, central-fringe checks and the incomparable equal-ratio arithmetic example. The physical assembly is the written argument above, not a graph census or a formal kernel verification.
