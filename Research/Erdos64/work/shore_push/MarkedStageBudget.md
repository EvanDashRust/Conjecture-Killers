# Counting positive cells and forcing a long pair of arms

Use the hypotheses and the inductive function `Φ(k)=floor(3k/2)` in [ArbitraryDefectCharge.md](ArbitraryDefectCharge.md). In a simple torso let `r` be the number of cells, `N` the number of ordinary nonbare longitudinal arms, `k_C` the total number of marks inside cells, and `m_e≥1` the numbers of marks on the remaining marked longitudinal arms. Let `A=ΣE` and `Δ=B−2h`.

**Where charge one can occur.** A one-overlap cell has `q≥4`, a two-overlap cell has even `E=2f−2`, and a four-distinct cell with `q≥4` has `E≥2`. For `q≤3` use the four-tip analysis of [WeightedTorsoChain.md](WeightedTorsoChain.md): four unit distances would make a square. Three unit pairs force a five-cycle and charge at least two. With two unit pairs sharing a tip one obtains a physical hexagon. Its four tips have no unused incidence in the cell; only the two other hexagon sites `p,q` can have a spare edge. If one has a spare edge, either it joins them directly or its region has a second attachment by two-connectivity of the parent. The only second attachment can be the other one of `p,q`. The resulting private `p,q` path forces charge at least two as in the cited proof. If neither has a spare incidence, the cell consists of the hexagon and `p,q` are two bivalent sites of the physical graph. The crossing maximum sums then equal nine and the minimum sums equal three, giving `E=1`. In particular the number of charge-one cells is at most `floor(k_C/2)`.

**Total rank.** Write `P` for the positive-cell count. The other `r−P` cells are physically bare rungs. Consecutive bare rungs require an expanded longitudinal arm between them, since two direct joins would make a square. Thus `r−P≤P+1+N+L`, where `L` is the number of marked longitudinal arms. As `2P≤A+floor(k_C/2)` and `A+2N≤2Δ+2+Σ_e Φ(m_e)`,

    r ≤ 2Δ+3−N+floor(k_C/2)+Σ_e(Φ(m_e)+1)
      ≤ 2Δ+3−N+floor(k_C/2)+2(k−k_C).

Each summand in the last sum was bounded using `Φ(m)+1≤2m` for `m≥1`.

At stage `j` let `T_j` be the smaller physical arm minimum. Choose the shorter arm at each longitudinal stage. The selected ends are connected by a simple path inside each cell of cost at most its largest cross distance, at most `q≤E+2`. These choices concatenate to a simple terminal path. Therefore

    h ≤ Σ_j T_j+A+2r,
    max_j T_j ≥ (h−A−2r)/(r+1).

At the maximizing stage both physical arm minima meet that lower bound, and one of the two arms has at most `floor(k/2)` marks. For `Δ≤0` this gives `r≤2k+3` and both minima at least `(h−11k/2−8)/(2k+4)` whenever the numerator is positive. In the two-arm torso both minima are already at least `h`.

**A short exception with two marks.** A one-mark arm of negative surplus `σ=f−2a+1=−1` has `a≤7` when its ordinary sub-blocks have the four exterior sites needed for surplus at least three. If the mark lies between two bridges, their extra unit is the only possible loss; any proper ordinary block costs at least two units net. Hence such an arm is a single path of length two. Otherwise its marked nonbridge block has surplus zero on its two attachment sites, no other nonbridge block can occur, and the [long three-pole theorem](LongThreePoleAndOneExcess.md) bounds the block's distance by five. Its two joins give `a≤7`. In the parallel torso this argument needs four exterior sites for each ordinary sub-block, which holds whenever the opposite arm has length at least three.

For a two-mark pole, the general bound is `Δ≥−2`. Equality is possible in the physical six-cycle with the extra chord `0–2`, taking `1,4` as terminals: its simple terminal paths have lengths three and four. Whenever `h≥10`, equality is impossible. In the simple torso the global charge inequality with `2Δ=−4` forces both marks to be longitudinal; if even one were internal the possible longitudinal loss would be at most one. No ordinary expansion can then occur. All cells are ordinary and `A≤Φ(2)−2=1`, so they are bare rungs. If both marks occur in one arm, its bare opposite gives a short route (at most one internal stage can then avoid a square). If the two one-mark arms occupy different stages, at most two internal stages can avoid squares; choosing only bare arms requires at most one switch and gives `h≤5`. If both arms occupy one stage, the rest is at most two ordinary terminal caps, contributing `c` to distance and `2c` to the maximum. Equality `max(f_1,f_2)=2min(a_1,a_2)−2` forces both one-mark arms to have `σ=−1` and equal minima. Thus `h≤7+2=9`. The parallel case with `h≥10` similarly forces one mark in each arm, since an ordinary arm of minimum at least `h` cannot have `f≤2h−2`. Both arm minima are `h` and both have `σ=−1`, again impossible. This gives `B≥2h−1` for `k=2` at `h≥10`.

These are written deductions about physical poles. No new graph census or Lean verification is used.
