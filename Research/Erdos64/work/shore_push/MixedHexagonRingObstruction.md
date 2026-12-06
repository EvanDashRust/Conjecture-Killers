# Mixed hexagon rings and physical third-arm repair

## Model

Take k ≥ 3 pairwise vertex-disjoint unit edges J_i (indices modulo k) with tips 0,1. From the tips of J_i run two private, internally vertex-disjoint paths to the tips of J_(i+1), mapping x to x xor c_(i+1). Different sectors have disjoint interiors. In each ordinary sector i∈U the lengths from tips 0,1 are 1,3 respectively. In a straight sector i∈B both lengths are 2. Thus each sector and its two seam edges form a physical hexagon. Put z=|B|. All degrees are two or three. The ring itself has 4k sites.

Every once-winding cycle picks one path x_i per sector. It uses the seam edge J_i exactly when the path tips there differ. All 2^k choices are simple since disjoint sectors meet only at the two tips of their common seam. Their lengths are

    L(x) = k+z + 2|{i∈U : x_i=1}| + Σ_i(c_i xor x_(i−1) xor x_i).

For completeness, any physical cycle uses a constant parity of paths per sector, by summing its degrees on one seam. In even parity, if some sector is unused, the doubled sectors form one nonempty proper contiguous run, since the cycle is connected. Its end seams are used, its internal seams unused, and its length is 4j+2 for a run of j sectors. If all sectors are doubled, no seam edge is used. This gives a single cycle of length 4k precisely for odd total twist. With even twist it gives two separate once-winding cycles, already counted. A cycle cannot consist of seam edges alone.

## Exact endpoints

Increasing any ordinary spin from 0 to 1 increases the sector cost by 2 and changes the two adjacent seam contributions by −2, 0 or 2. For the global minimum set all ordinary spins to zero, and for the maximum set them all to one. Between successive ordinary sites, let q be the number of intervening transitions (one plus the number of intervening straight sites) and σ the parity of their twist bits. If the ordinary end spins agree, the possible mismatch counts are all integers of parity σ in [0,q]. Indeed, choose the mismatching transitions freely subject to their parity and recursively recover the intervening straight spins. For q=1 this simply fixes the mismatch. The groups are independent, even when there is only one ordinary site, in which case the two ends of its one group denote the same fixed spin. Therefore exact endpoints are k+z plus the sum of the smallest group counts, and 3k−z plus the sum of the largest. With all sites straight the total mismatch count ranges through [0,k] in the total twist parity.

If two straight sites are consecutive, **every** value of the required parity between those endpoints occurs. For any fixed ordinary spins, the mismatch rule still holds with σ adjusted by the two end spins. The free group containing consecutive straight sites has at least three transitions, so each resulting fixed-ordinary interval has numerical width at least two. Flipping one ordinary spin changes each cost by 0,2 or 4 for identical straight assignments, so both endpoints move by at most four. Neighboring intervals on the ordinary cube cannot leave a missing value of the required parity. Its connectedness yields the conclusion. The all-straight case follows directly.

## Three defects suffice to miss every dyadic

For k=2^m+1, m≥3, take B={0,3,6}. Put c_i=0 exactly at these three sites and c_i=1 otherwise. The three straight sites form three disjoint two-transition groups; each has exactly one twist and hence contribution exactly one at either extremizing assignment. All k−6 other transitions have fixed mismatch one there. This gives

    min L = 2k,           max L = 4k−6.

These values lie strictly between the consecutive powers 2k−2 and 4k−4. Rectangles have length 4j+2≥6. Total twist k−3 is even, so there is no extra double-lane cycle. Hence the whole explicit physical graph avoids **every** dyadic, although the fraction (k−3)/k of ordinary hexagons tends to one. Degree-two sites on its private paths prevent it from meeting the minimum-degree-three target. This refutes a forcing rule for the bare two-rail ring even when only three sectors are straight. Imposing an exclusion on the choices at a pair of cells cannot restore a cycle inside this graph. Identifying sites or adding chords to the physical graph is a different construction.

## Theta cells as physical replacements

Suppose b≥1 consecutive straight cells are actual copies of a theta with three internally disjoint arms, each of length 3. In each copy the two interfaces are the middle unit edges of two different arms. Apart from the common interface edges the cells have disjoint vertices, and their unused third arms are private. Each of the b+1 distinct interfaces can be traversed or skipped once, including the two terminal interfaces.

Between the inner tips a cell either stays on the same pole side, cost 2, or switches pole via the third arm, cost 5. Let T count internal pole switches and V count traversed interfaces. After accounting for fixed geometric twists let s be the required parity between the prescribed external tips. The available physical lengths include all

    2b + 3T + V,   0≤T≤b, 0≤V≤b+1,  T+V ≡ s (mod 2).

Every assignment of the switches and interfaces of the appropriate parity traces one simple path. It progresses through cells in order, uses any interface at most once, and meets its two distinct tips only when traversing their common edge. In a run alone all simple terminal paths have this form: each cut between a seam and the two adjacent poles has two edges, and a terminal path crossing the cut uses odd parity, hence exactly one. Within the remaining pole region the third arm is the only pole-to-pole connection. This also applies with single forbidden third arms removed.

For b=1 the normalized possibilities are s+{0,2,4}. For b≥2 and each T, the possible 3T+V form a parity interval. When T increases by one the next lower endpoint rises by at most four and the current upper endpoint is at least 3T+b. Consecutive intervals therefore touch or differ by at most two. Global minimum and maximum are s and 4b+s. Hence the cost is exactly 2b+s+{0,2,...,4b}.

To protect a chord incident with the middle seam of an unused third arm, fix that cell's internal switch to zero. This avoids both tips of the unused middle seam. In the same formula take T≤b−1, leaving a menu containing 2b+s+{0,2,...,4(b−1)}. In a hexagon with ordinary private arcs, protection of a chord on the long arc instead freezes its spin to the short arc. These conclusions require that avoiding the two indicated sites suffices for physical disjointness from the other cells. They do not assert independent cell-by-cell use of two copies of the same seam. When suppressing a run, the effective bit s represents the transfer of the whole interval and adds no extra edge.

## Reproduction and scope

Run `python work/shore_push/vivian_replay/mixed_hex_ring.py` from the research directory. See `vivian_replay/mixed_hex_ring.log` for the output. At k=9, direct simple-cycle DFS on all 36 physical vertices agrees with the full cycle histogram. The larger specified k use the exact spin transfer and the proved even-occupation classification. All 5,440 labelled mixed profiles for k=3..6 satisfy the endpoint formula, and all 3,792 with adjacent straight sites fill their parity interval. Direct simple-path DFS in every run of b=1..5 actual theta cells for both relative endpoint phases verifies the cost table, both unprotected and at every single protected cell. These are written arguments with finite computational checks. No Lean theorem is claimed here. The outstanding structural issue is when a straight turn in a graph of minimum degree at least three genuinely supplies a private third arm or another controlled physical detour.
