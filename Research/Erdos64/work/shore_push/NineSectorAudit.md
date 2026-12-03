# Nine physical sectors of a reciprocal donor

Use A={1,2}, B={5,6} and C={4,7}. A sector labelled gh omits group g from X and group h from Y. It retains the four rare label-3 sites, all physical incidences between retained vertices and both actual mates.

The entries list all physical dyadic cycle lengths. Repetition records distinct undirected simple cycles of the same length.

| Omitted on X,Y | 272-site donor | 128-site seed 64522 |
|---|---|---|
| AA | 32, 64 | 8, 8 |
| AB | none | none |
| AC | none | 16 |
| BA | none | none |
| BB | 64 | none |
| BC | 16, 32, 128 | none |
| CA | 64, 128, 128 | 8, 64 |
| CB | none | none |
| CC | 32 | 8, 16 |

The standard-library checker `nine_sector_audit.py` checks the matrix ranks, label products and exceptional site types from the incidence data. It then enumerates physical simple cycles in two independent ways. First it searches vertex-simple paths from their least site and requires one canonical orientation on closing. Independently it takes all sums of fundamental cycles of a spanning tree in each component and retains the nonempty connected edge sets. Every binary even edge set of a subcubic graph has degree two at each used vertex, so this criterion is exact. The two methods agree on the complete canonical vertex tuples, including every nondyadic cycle. `nine_sector_donors.json` gives all dyadic witnesses, mate counts and exact cycle-length counts in every sector.

**All nine can miss simultaneously.** On the 128-site reciprocal donor `nine_candidate_642815.json`, the two enumerations find respectively 14,1,22 / 2,0,3 / 26,3,7 simple cycles across the nine sectors in the same row and column order. Every length is nondyadic. See `nine_candidate_642815_independent.json`.

One additional site suffices, and is therefore the minimum for this donor. In the AA sector restore physical X-site 46 and the two edges 103–46–119. The following cyclic vertex order is a physical C16 containing both true mates, with Y numbered from 64.

    0,1,78,13,103,46,119,8,65,64,11,98,15,125,58,75

The general one-site test is exact. If a cycle uses a new site w, removing w leaves a simple path between two distinct retained neighbors of w, of length 2^j−2. Conversely each such path closes by a private two-edge ear. When w is an omitted ordinary site, both mates are in the original sector, so a two-mate witness requires the retained path to contain both. The audit `sector_excursions.py` found 12,11,16,12 successful extra sites in sectors AA, AC, CA, CC respectively and none in the other five. It records the literal cycles in `nine_excursions_642815.json`.

## Bounded branching at any order

Every retained ordinary rainbow site has degree two. A shore's exposed site sees A and B and has degree at most two. Each of its two rare sites sees B,C and its mate; it has degree three precisely when the opposite omitted group is A. The four remaining exceptional centers are one C with neighbor multiset (rare,A,A), one C with (rare,B,B), and two B with (rare,B,B). Consequently the number of degree-three sites on X, with g,h omitted on X,Y, is

    [g≠C][h≠A] + [h≠B]([g≠C]+2[g≠B]) + 2[h=A].

Add the transpose to obtain the total. Ordered A,B,C along both axes, it is

    10  4  8
     4  2  2
     8  2  4

For a connected component with an edge, b branches and t leaves, its cycle-space dimension is 1+(b−t)/2≤6. Thus every component uses at most 63 nonempty binary vectors in the second check, independent of donor order. An implementation can first strip leaves, directly measure every pure cycle component, and suppress all remaining degree-two chains with their physical lengths retained. The resulting multigraph also accounts for circuits represented by a loop or two parallel links.

Even across all components, the number of distinct cycles meeting any degree-three vertex in a sector with b total branches is at most 2^(1+b/2)−1. Each branched component contributes at most F(bᵢ)=2^(1+floor(bᵢ/2))−1 cycles. The total b is even. Pair the odd bᵢ, then combine the positive even totals successively. For two odd or two positive even integers u,v the elementary inequality F(u)+F(v)≤F(u+v) holds. Across the nine sectors the resulting bounds sum to 155. The branching argument gives no uniform bound on the number of separate pure cycle components.
