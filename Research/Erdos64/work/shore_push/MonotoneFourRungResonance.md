# A periodic dyadic-free chain of bare 62-rims

**Result.** There is a two-way infinite periodic chain of disjoint 62-cycles, consecutive cycles linked by four private unit edges, with no simple dyadic cycle anywhere. Its incoming and outgoing sockets form two consecutive groups in the cyclic order of the eight sockets, and every matching respects the order inside its group. There are physical degree-two vertices between some successive sockets. Every finite window of full rims is an explicit dyadic-free subgraph. In the distinct convention that consecutive sockets must be adjacent **vertices** on both sides, a pair of consecutive monotone matching edges immediately yields a simple square.

This is an obstruction to extracting a dyadic from a chain subgraph with unused sites. It has minimum degree two. Requiring all its internal sites to have the third incidences of an actual cubic graph adds edges or outside components that can create further cycles. The family is compatible with the positive four-12-rim theorem in `TwelveRimLocalDyadics.md`.

## The physical model

A seam is a four-rung ladder on two rows `a0,...,a3` and `b0,...,b3`, with the four edges `aj bj` of length one. Consecutive sockets on the rows are connected by disjoint physical paths of respective positive integral lengths `x_j,y_j`, `j=0,1,2`. Between successive seam ladders are two private longitudinal paths, one between corresponding first sockets of the neighboring rows and the other between the last sockets. Flipping their two endpoint identifications has no effect on the arguments. Each full rim consists of one row of each of two adjacent ladders and the two longitudinal paths. The two sockets at one end of each connector pair are distinct, and no interior vertices of these pieces coincide. A monotone matching within grouped sockets is exactly such a ladder after orienting the two rows consistently in that seam.

Every simple cycle in a seam uses exactly two rungs and costs `2+sum(x_j+y_j)` over a nonempty consecutive gap interval. The cut between neighboring ladder columns has two physical row edges (one may choose any edge of each subdivided row segment). A cycle meeting both sides must use both. Between its extreme columns all row edges are occupied on both rows and the only possible used rungs are at its two extremes.

Across every longitudinal cut crossed by a simple cycle, both longitudinal paths must be used. A cycle spanning several seam ladders has at each intermediate ladder two vertex-disjoint paths from its two entering tips to its two exiting tips. A same-side pairing there would disconnect it into two circuits. The ladder is planar, with boundary order `a0,a3,b3,b0`, so the two paths go from `a0` to `b0` and from `a3` to `b3`. The first path, from a pair of tips at the same extreme column, must travel along both rows up to exactly one rung `j`, for the same two-edge-cut reason as before. The path at the other extreme ends at some rung `k>j`. The total through cost is therefore

```
2 + sum_{h<j}(x_h+y_h) + sum_{h>=k}(x_h+y_h),    0<=j<k<=3.
```

At each extreme seam of a spanning cycle, the cap is a path from first to last socket of **one** row. It crosses each intermediate column cut exactly once (odd, and at most two). Thus it travels monotonically in column order, using any even subset of rungs. Conversely, all listed cap paths and through choices are simple and simultaneously realizable in different ladders. Combining the two caps, the through pairs and the intervening two rails gives a single physical cycle, even if the longitudinal identifications exchange the global lanes.

## The countercontrol

Take `x_j=3`, `y_j=13`, and the two longitudinal paths of length seven each. Every seam-internal cycle has length `2+16k`, `k=1,2,3`. Every intermediate through choice has length `2 mod 16`. A short-row cap normally costs 9. Switching to the long row over a nonempty interval of `k` gaps changes its cost by `2+10k`. Using all four rungs changes it by `4+20=24`. A long-row cap normally costs 39, with changes `2-10k` and `4-20=-16`. A spanning cycle with `h>=1` longitudinal connector pairs has `h-1` intermediate ladders, and opposite row types at its two caps. Its length modulo 16 lies in

```
-2 + {0,12,22,32,24} + {0,-8,-18,-28,-16}
     = {2,4,6,8,10,12,14} mod 16.
```

Here the base contributes `14h+2(h-1)+9+39 = 16h+46`. Every spanning cycle uses at least two positive cap lengths and 14 longitudinal edges, so has length greater than 16. A cap uses at least the sum of the shortest three gap lengths (nine). Seam-internal cycles have length at least 18 and are also nonzero modulo 16. Consequently all dyadic lengths are excluded. A second example uses gaps `4,28` and two longitudinal arcs of length 15 to produce 126-rims and a modulus-32 obstruction. It is also independently checked by the script below.

## Why odd residue obstructions alone cannot work in this geometry

Allow arbitrary positive integral lengths repeating with period `p`. Write `R_i` for the sum of the two longitudinal connector lengths between seam `i` and the next one. Let

```
P = sum_{i in a period} R_i + 2p,
g = gcd(P, all x_{i,j}+y_{i,j}).
```

Following the basic cost-two through choice at every intermediate seam gives the period increment `P`. The differences between available through costs and two are nonnegative. Together they generate precisely the same integer subgroup as all the facing gap sums: on each ladder the leftmost gap sum and the rightmost gap sum occur separately, and the first two together occur, so their integer differences give the middle gap sum. Actual additions to the baseline modulo `P` realize the entire subgroup generated by these local choices. Indeed, in the finite cyclic group all inverses are nonnegative multiples. Each required occurrence can be made at a separate repetition of the appropriate seam phase. For any fixed choice of end phases and actual cap paths, sufficiently many untouched full periods thereafter increase length by exactly `P`, preserving vertex simplicity. It follows that **every sufficiently large integer in the resulting class modulo `g` occurs**, and the eventual simple-cycle spectrum is the union of the finitely many such classes. This uses genuine two-path returns in each seam and two genuine end caps.

Start and end at the same phase in different periods. Choose a two-rung cap switch over the same nonempty gap interval on both ends. The changes in row length cancel between the opposite row types and the four unit rungs add four. The two cap costs sum to `sum_j(x_j+y_j)+4`. The baseline across full periods is `NP-2` before these caps, so every sufficiently large length congruent to `2 mod g` occurs. In particular there are infinitely many actual dyadics whenever `4` does not divide `g`. For any odd modulus `q`, actual cycle lengths also realize a dyadic residue modulo `q` at unbounded sizes, even when `4|g`: the progression `2 mod g` intersects `2 mod q` infinitely often, and `2 mod q` is attained by infinitely many powers of two. The countercontrol relies on the power-of-two part of the period and genuine cap arithmetic.

## Sharpness at period one

For even `g`, write `m=g/2` and let `S` be the six sums over nonempty contiguous subsets of the three `x`-gaps at a chosen seam, reduced modulo `m`. Write `z=x_0+x_2`. For identical end phases at opposite rows the complete set of attainable residues is

```
{ 2(a+b-1) mod g : a in {0,2+z} union {1+s : s in S},
                     b in {0,2-z} union {1-s : s in S} }.
```

This is precisely the list of zero-, two- and four-rung cap choices above, since `y_j` equals `-x_j mod g`. For `g=4,8,12` the displayed sets meet the eventual dyadic residues in every case. The supplied checker tests all `2^3+4^3+6^3 = 288` triples, targeting respectively `{0}`, `{0}` and `{4,8}`. Therefore any periodic dyadic-free example must have `g>=16`. At period one each of the three facing gap sums is at least `g`, and `R=P-2>=g-2`. Its rim length is at least `4g-2>=62`, with equality in the example. At any period the average rim length is at least `3g+2`, so an average below 50 forces arbitrarily large actual dyadics. No optimality for periods greater than one is claimed.

## Independent physical check

Run `python work/shore_push/monotone_rim_resonance.py`. It constructs the four complete finite rims (ordinary edges between actual vertices), generates the full 13-dimensional binary cycle space using fundamental cycles of a spanning tree, and independently walks every even subgraph to test physical simplicity and edge count. For the 62-rim graph it obtained 248 vertices, 260 edges, 224 degree-two and 24 degree-three sites, and 1,434 simple cycles with minimum and maximum lengths 18 and 206. No simple length was dyadic. These finite checks supplement the all-window written proof. No Lean verification is claimed.
