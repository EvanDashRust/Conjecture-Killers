# Two matched rails for which every hole gives the same two nondyadic periods

Take `k≥2`, `g=4k−1` and any odd integer `t≥3`. The two rails are disjoint cycles of length `n=gt`, with a spoke between the copies of every label. The red rail lists `0,...,n−1` in order. In each successive block of `g` labels, the blue rail fixes every local odd label and lists even labels according to

    π(2i)=2((i+2) mod 2k),     0≤i<2k.

The same local permutation with the appropriate block offset is used throughout. The spoke matching preserves the parity of the physical rail coordinates. Remove the two copies of any matched label `h`, use the unique perfect matching on each remaining rail path and retain every surviving spoke. Every resulting component is a physical cycle. For **every** `h` their lengths and multiplicities are

| Physical cycle length | Multiplicity |
|---|---:|
| `4k` | `t−1` |
| `4(2k−1)` | `(t+1)/2` |

Here the period of a component is one quarter of its physical length. After contracting all surviving spokes, rail edges of the two matchings alternate. A component with `2a` contracted labels has period `a`.

## The decomposition into blocks

Moving a whole block forward is an automorphism of the pair of rails and the matching. It suffices to describe the hole by its local label in one chosen block. The position of that label has the same parity in the two rails. In a railing with one hole, the edges following the hole are selected in consecutive disjoint pairs of sites. Thus boundary joins are used in both matchings at the same block cuts. In the hole block no outside joins are used if its local label is even, and both the left and right joins are used if it is odd. Each intact block has a join at exactly one of its two boundaries. Consequently an even local hole produces a punctured single block plus `(t−1)/2` intact dimers. An odd local hole produces a punctured triple, its middle block being the one with the hole, plus `(t−3)/2` intact dimers. This includes `t=3`, where the joined triple has unused boundary edges between its two ends.

In an intact block write `j` for the even label `2j`, so that its index lies in the cyclic group of order `2k`. Every odd label has one red and one blue partner within the block. Its red partner has index `j` and its blue partner has index `j+2` because the odd labels are fixed in the second rail. Suppressing the odd labels therefore gives the two directed step-two cycles on the even indices, with a single edge missing. The missing edge starts at the red terminal left unmatched within the block, and ends at the blue terminal. The block contributes one closed orbit of period `k` and an alternating path of `k` even and `k−1` odd labels. In a dimer the two open paths close together, giving the additional period `2k−1`.

For a middle block punctured at the local odd label `2r+1`, the hole occupies the same position in both orders. The internal surviving odd labels have red partners with indices `1,...,r` before the hole and `r+1,...,2k−2` after it. Their blue partners are again two steps later. Thus the missing edges start at `0` and `2k−1`. These indices belong to the two different step-two cycles. Each opened cycle has both loose ends at the same physical boundary, since the unmatched blue index at that boundary is the red one plus two. Each closes with the open path from its own adjacent intact block. The period multiset of the triple is `k,k,2k−1,2k−1`.

For a punctured single block the even local hole has label `2r`. In either rail the fixed odd sites, in their natural order, pair in order with the even sites after omission of the hole. This follows by pairing leftwards before the hole and rightwards after it. The list of the `2k−1` surviving even sites in the blue rail is a cyclic translate of their red list. Before deletion the blue list starts two positions later, so after deletion its displacement is one or two. More explicitly it is one when `r` was one of the two skipped initial indices `0,1`, two when `r≥2` (if `r=2`, the first surviving blue index is `3`, still at position two in the reduced red ordering). Both translations are relatively prime to `2k−1`. The single punctured block therefore has one period `2k−1`. Counting the dimer and triple contributions proves the table.

## Dyadic rail targets

For `k=3` the period is eleven and the blue block is

    4, 1, 6, 3, 8, 5, 10, 7, 0, 9, 2.

For every `a=5(2r+1)` with `r≥0`, `2^a+1` is a multiple of eleven because `2^5≡−1 mod 11`. Set `t=(2^a+1)/11`, which is odd and at least three. This gives rails of the required length `2m+1` for `m=2^(a−1)`, at infinitely many orders starting at `m=16`. The only matched-hole physical lengths are 12 and 20. The full graph does contain a physical 8-cycle. Use the red edge with labels 4 and 5, the blue rail segment `4,1,6,3,8,5`, and the spokes at 4 and 5.

At `m=32`, an additional certificate takes five copies of the length-thirteen block `2,7,12,1,4,11,6,9,0,5,8,3,10`. Its dimer has periods `7,3,3`. Even local holes give period six or two periods three, and odd local holes give `13,3,3` or `7,3,6,3` in the punctured triple. The same block applies whenever `2m+1=2^(6(2r+1))+1`, since `2^6≡−1 mod 13`.

`check_odd_matched_blocks.py` independently reconstructs all full physical edges and follows the resulting cycles for every hole on rails of lengths 33, 55, 77, 99 and 65. `odd_matched_block.js` checks the single-block, dimer and triple certificates, with explicit local types in `odd_matched_block_11.json` and `odd_matched_block_13.json`.
