# Pass 146 addendum — A second order-14 weak-turn family

**Another restricted minimum-host completion exclusion, not a general theorem.** Pass 146 handled the first-new-square N6 with selected turn {5,6}. The same suppression/scale-transfer method also excludes every completed collection from a different order-14 family, with selected exact turn {5,6,7,9,10,11}. The two families' conclusions are separate: the pooled arithmetic for arbitrary mixtures of the two has not been established.

## Exact family and residual turns

The complete first-square menu data [NewSquareMenus-6.json](NewSquareMenus-6.json) give hexadecimal mask ee0 for {5,6,7,9,10,11}, with minimum and maximum physical order both14. It does not appear in the old degree-six catalogue. As with the first family, order14 forces two S and two order-six Q4 inputs, because pattern3335 is too large and 3344 attains14 only at the smallest input orders. The physical representative of the unique full order-six Q4 signature is established in Pass 146.

Enumerate both cyclic arrangements and all ordered Q4 connector assignments, using direct physical traversal of the representative. There are the same 88 compatible square assignments; eight designated unordered exterior pairs now have the exact selected menu {5,6,7,9,10,11}. Across them the four residual labels have just six possible individual turn menus:
```
[2,3,4,9,10,11,12,13]
[3,6,7,8,9,10,11,12]
[5,6,7,8,9,10,11,12,13]
[3,4,5,6,8,9,10,11]
[4,5,6,7,8,9,10,11,12,13]
[4,5,6,7,8,9,10,11,12]
```
All input profiles are covered: for a single or disjoint ring path system, the local portions are boundary-labelled disjoint matchings and the unique full input Q4 signature determines them. This calculation only needs the individual residual turns, not their pair-disjoint signature.

Native exact replay and data: [N6SecondWeakFamilyReplay.js](N6SecondWeakFamilyReplay.js), [N6SecondWeakFamilyData.json](N6SecondWeakFamilyData.json). The standalone arithmetic construction was executed successfully.

## Removal of singleton connectors and comparison graph

As before take a completed nonempty collection of disjoint copies from this particular selected-turn family, with the other four residual ports attached only to direct links or independent old connector modules.

Every one of the six residual turns plus a direct cost1 has a dyadic. The 3,678 tests of a residual turn plus an actual old connector turn plus2 likewise all have a dyadic. Unlike Pass 146, **there is no possible repeated incidence contact at all**, including a connector loop or direct self-link, so no preliminary double-contact mergers are needed.

The singleton-only incidence graph is a forest. Its turn-plus2 masks have maximum gap5, minimum full-extrema margin1. The exact inclusion-minimal two-mask sums have a contiguous run of width >=4 with margin >=0 (minimum certified seed margin0); hence every simple alternating cycle of two or more modules lifts by adding its remaining masks without losing contiguity or margin. A one-module repeated contact was separately excluded above. Root each singleton-incidence tree at a module, drop one child incidence of every singleton, and replace the remaining two by a virtual link of cost2. Each module loses at most one incidence, since the selected child modules are distinct.

The resulting auxiliary graph on these modules and remaining real ordinary nonsingleton/higher old connectors has minimum degree three. All original contact multiplicities were excluded, and suppressed singleton links are between distinct module vertices. Two parallel direct-like edges (cost1 or cost2 individually) are impossible: all 63 combinations of unordered residual menu types and total link costs 2,3,4 give a dyadic cycle. Thus the auxiliary graph is simple and strictly smaller than any true minimum host containing the completed collection.

## Exact scale transfer

Use the same unit grouping as Pass 146: one actual connector visit plus the preceding module turn and two links, or pair two direct-like steps (cost1/2 each). A simple dyadic cycle of auxiliary length m=2k gives k units with k a power of two. All choices in different modules and different surviving or suppressed connector components are independent and lift to a physical simple cycle.

The exact pooled minimal unit antichain has 21 masks. There are 178 distinct pair sums, all containing a dyadic, and 2,087 distinct four-mask sums, all fully contiguous of width at least36. Every single retained mask has maximum gap4, extrema (a,b) satisfying
```
b >= 15, a <= 21,
2b >= 3a+8,
2b >= 5a-16.
```
The first affine inequality is the additional low-scale check needed because this family does not have the universal b>=16 bound of Pass 146. The other inequality controls the high scale. All are checked exactly by the replay.

For k=2 use the pair scan. For k>=4 choose contained minimal masks, combine four as an interval seed and add all remaining masks; the sum is the full interval [L,U].
- If L<=8k, U>=15k gives the power 8k.
- If 8k<L<=16k, the first affine bound gives 2U>=3L+8k>32k, so the interval contains 16k.
- If L>16k, the second gives 2U>=5L-16k>64k, while L<=21k<32k, so it contains 32k.

All are powers since k is dyadic. Therefore every dyadic auxiliary cycle lifts to a dyadic physical simple cycle. In a true minimum host the smaller simple min-degree-three auxiliary graph must contain a dyadic cycle, contradiction.

**Conclusion:** a true minimum counterexample cannot contain a completed collection of this second selected-turn order-14 family joined at its residual ports through any mixture of direct edges and independent old connector modules. The hypothesis does not cover arbitrary mixtures with the {5,6} family, other weak N6 turns, arbitrary interconnected connectors, or global supply of these completed collections. The unrestricted conjecture remains open.
