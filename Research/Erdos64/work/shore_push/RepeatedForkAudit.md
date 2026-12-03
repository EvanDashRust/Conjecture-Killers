# Independent audit of the repeated-fork exclusion

I checked the all-orders reduction in SerialWidthMargin.md and RepeatedForkExclusion.md against the hypotheses of an ordinary cubic two-pole with distinct nonadjacent terminals and 3-connected cap. Its inputs include the existing three-lane theorem for the capped end pieces, the weighted adjacent-edge cycle theorem, and the archived finite local censuses at the bounds quoted there.

## Changes required by the audit

For an end exit used by a globally longest terminal path, its own minimum length may exceed the global terminal distance. A loop up to the global distance is justified only for the exit used by a shortest path. The current fork_end_test.py loops to the global maximum for the longest-path calculation. The other exit's minimum is at most (1+(L-l)/2), so its more generous original bound is sufficient. The global cap order test now uses integer fourth and fifth powers. These changes retain both reported maximal menus.

For Chiba–Ota–Yamashita Theorem 3 take the terminal, used exit and unused exit as the three distinguished vertices. The end is 2-connected and every remaining site has degree three. The theorem yields two distinct lengths differing by one or two. Its definition assigns degree minus infinity when all vertices are distinguished, so the separate direct triangle calculation is necessary. [Primary source, page 3](https://arxiv.org/pdf/2008.09783#page=3)

## Arithmetic and physical checks

The mixed cycles at stage i+1 give precisely the required interval of shifts ([6i+5,8i+6]) of the original double path sum. From i=2 onward the intervals meet or abut. Under (3Δ≥d+18) the three intervals based at (2d,d+b,2b) also meet or abut. The final interval contains a dyadic because (4d+6Δ-2≥2(2d+17)-2) and its endpoints are integers. The margin (41Δ≥15d-117) implies the overlap condition whenever (d≥273).

The independent script repeated_fork_independent.py imports no project code. It tests forbidden sums by interval membership, then enumerates every subset of the residual admissible lengths, at most eleven lengths including the two fixed endpoints. The two end tests are recomputed with both local minima allowed to range all the way to the global maximum and all feasible other-exit distances. It gives 19 initial serial parameter pairs and these two maximal possible terminal menus, both at d=14 and Δ=4.

| Menu | Permitted pair of lower bounds on end orders |
|---|---|
| 14, 15, 16, 17, 23, 24, 31, 32 | (3,27) |
| 14, 15, 16, 17, 24, 30, 31, 32 | (3,3), (3,27) |

For primitive caps the four parameter pairs are (7,3), (7,4), (8,4), (8,8). The two primitive configurations needing an ear have the same 18-site skeleton with terminal-to-terminal lengths 7,7,7 for the short passages. Its labelled site 7, two steps from site 2 on the first length-five lane, is a spare site. Cubicity and 3-connectivity require an ear to another spare, allowing a one-edge chord. The independent script constructs each entire augmented graph and enumerates its actual simple terminal paths and new cycles. All 193 candidate ears for the first menu and all 219 for the second fail.

The serial chain estimates use a square to exclude consecutive rungs and rungs incident with triangle ends. A pair of consecutive low pieces requires a rung. Three low pieces separated by two rungs make a 16-cycle if the middle piece is Z, or if either facing outer turn has length two. Thus a surviving low triple can only consist of three U pieces, with hard ends facing inwards. Five consecutive low pieces would require both sides of the same middle U to be hard. The bounds of 92 in the first charging sum and 18 after retaining the explicit U contribution in the second follow without assuming the existence of long chains. A last uncharged low run is included in both constants.

Both d=14 menus omit 18. A U middle contributes +3 to the global shortest path and its triangle end independently contributes +1, excluding U. A large end costs at least seven of ten. With a nonrung, this leaves exactly one nonrung, at most one rung and an end distance sum at most twelve for the large end, giving (2d≤23). Without a nonrung, (2d≤18). With two triangle ends, (2d≤4+Σ(4+m)) over nonrungs when there is at least one. Each non-Z saves at least two from (4+m≤5E/2), giving (2d≤27). With only Z pieces, three would force an eight- or sixteen-cycle, so the distance bound holds with at most two. This eliminates the serial survivor.

The conclusion covers all orders and all iteration counts for identical children starting at a 3-connected cap. The independent check does not regenerate the three-pole and two-pole censuses and is not a Lean certificate of the graph theorem.
