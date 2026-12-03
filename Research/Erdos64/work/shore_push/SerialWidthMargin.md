# A uniform terminal width margin for dyadic-free cubic poles

Let H be a finite connected simple dyadic-free two-pole with precisely two degree-two vertices s,t, both nonadjacent, and with all other vertices cubic. Assume F=H+st is 3-connected. For terminal distance d and longest simple terminal length b write Δ=b−2d. Then

    Δ ≥ 3,                  41Δ ≥ 15d−117.

Both bounds concern every order. Their computational dependencies are fixed, small local pieces and the archived ordinary-pole exclusion up to 28. The proof below uses no assumption that H embeds in a least counterexample.

When st belongs to no proper cyclic three-cut of F, the three-lane theorem gives Δ≥d−4 for d≥3. Independently b≥17 by the weighted circumference bound and the two-pole census, so this case satisfies both conclusions. Otherwise take the physical chain of k seams from NarrowThreeConnectedExclusion.md. Use the improved middle charge E=B*−2m−2, where B* is the larger matching sum of maximum passage lengths, m is the smaller matching sum of minimum lengths, and q is the larger matching sum of minima. The chart bound gives q≤E+2. The end charge is E=B_0+B_1−2D with D=d_0+d_1≤E+4. Write B for the sum of all charges. The independent two-track choices of short and long paths give

    2d ≤ 2k + Σ_end D + Σ_mid m,                 B ≤ 2Δ+2.

### The complete small pieces needed for the bounds

For an end of charge E≤6 the cap cycle through the hub-to-root and hub-to-exit edges gives an end path. Weight all cap sites apart from those three forced sites using the adjacent-edge theorem of Liu–Yu–Zhang. If n is the size of the end, then n≤2+(min B_i−1)^(5/4). Since 2 min B_i≤2D+E≤3E+8, such ends have size at most 24. The three-pole census through 25 and its explicit terminal spectra then give only the triangle (E=0,D=2) and the seven-site poles (E=2,D=5 or E=4,D=4). [Three-pole profiles](../reviewer/three_pole_networks.md)

For a middle with four distinct exits, B*=2m+2+E≤3(E+2). Some row or column of the longest-path matrix has both entries ≤floor(B*/2), since otherwise a matching would have sum larger than B*. Every cap cycle through the marked hub edge and that particular incident stem has at most floor(B*/2)+3 vertices. The same weighted theorem therefore bounds the middle order by 1+floor(B*/2)^(5/4), an even number at most 22 for E≤6. For a single overlap w, let the three-pole beyond its unique neighbor z have other ports x,y. Then d_zx+d_zy≤E, since q≥2+d_zx+d_zy. The two paths through w for the cross matching give B_zx+B_zy≤E+2d_xy≤3E. Applying the end size bound to z therefore bounds this underlying three-pole order by 2+(floor(3E/2)−1)^(5/4), at most 15 for E≤6. A double overlap is the two-site rung (E=m=0).

The connected four-pole generation in serial_piece_catalog.py retains precisely the requisite charge and distance inequalities on the actual six oriented path menus. It completes at each eligible even order through 22. This is a superset of the middle pieces with the required core connectivity. The catalog gives the following summaries of all retained nonrungs. Entries repeated under isomorphisms or orientations have been combined.

| E | possible (order,m) |
|---|---|
| 2 | (4,1), (6,3) |
| 4 | (6,2), (8,4) |
| 6 | (8,3) |

All other nonrungs have E≥7. In particular every nonrung costs at least two. For E≤6 its size is at most 2E+2, and each end has size at most 3+2E in that range. Let W be the number of nonrungs, R the number of rungs and T the number of nontriangle ends. Consecutive rungs or a rung next to a triangle give a square. When W>0, R≤W−1+T and W≤B/2−T. If B≤6 then

    |H| ≤ 6+2B+2W+2R ≤ 4+4B−2T ≤ 28.

When W=0 there is at most one rung and the order is at most 16. Both cases are ruled out by the ordinary-pole census. Thus Δ≥3. [Local catalog](serial_piece_catalog.jsonl) and [ordinary-pole census](../physical_dichotomy/atom_replay/two_port_check.log)

### Length-eight and length-sixteen cycles between inexpensive pieces

At E=2 the six-site piece U has same-side turn menus {3,4} and {2,3,4}. Two vertex-disjoint passages across it can have total 3 or 4. The four-site overlap piece Z has turns {2,3} on both sides and disjoint passage totals 1 and 2. A zero-length path is allowed at its single shared exit. For E=4 both side menus of every possible piece contain 3 and 5. These properties are checked independently by removing both ends of each eligible marked edge in the cubic catalog through order ten, then enumerating actual simple paths and testing disjoint vertex sets. The E=2 and E=4 pieces all have caps in that order range. [Independent check](serial_turn_check.py)

Two adjacent U or Z without an intervening rung give C8 using two turns of length three and two joins. With rungs between each consecutive pair of three low pieces, a cycle spanning the triple uses eight joins, zero within the rungs, turns at the two outer pieces and a pair of disjoint passages in the middle piece. Either pairing works for this purpose since the end turns connect the tracks at both ends. If the middle is Z, choose outer turns of length three and middle total two. If the middle is U and one facing turn on an outer piece has length two, choose the other turn three and middle total three. In both cases the cycle has length sixteen. Every surviving triple thus starts and ends with U with its {3,4} side facing inwards. A run of five is impossible because its central U would need that side in both directions. Finally no E=4 piece borders a low run: a direct interface has turns three on both sides, and a rung with a turn of length five already makes a physical eight-cycle. Therefore each low run has at most four pieces; any following nonrung outside the run has E=6 or E≥7.

For a nonrung set ρ=15(4+m)−41E. A U contributes 23, a Z contributes −7, and every other piece has nonpositive ρ. At E=6 its value is −141. At E≥7 it is at most 90−26E≤−92. Charge the excess of each low run to its following nonrung, when there is one. This leaves Σρ≤92. Every end satisfies 15(D−2·1_triangle)≤41E: use its known D at E≤2 and D≤E+4 otherwise. With W>0 the bound on R gives 2k≤4W+4−2·(number of triangle ends). Combining these inequalities yields 30d≤152+41B≤234+82Δ. If W=0 the same estimate on k holds apart from two adjacent triangle ends, which already have a square. This proves the stated uniform margin.

For an additional constraint let X be the number of six-site pieces U. At each U independently a shortest through-path can be lengthened by three at the same pair of ports, and a longest through-path can be shortened by one. The menus are {1,4,5} or {2,3,4,5}. Thus d+3i and b−i occur for every integer 0≤i≤X. The same charging argument gives

    22d ≤ 126+46Δ+31X.

Indeed 11(4+m)−23E equals 31 at U and 9 at Z. Each low run has at most two Z (in a run of length at least three none are internal or external). Every following E≥6 piece absorbs at least 18 units after the separate 31X is retained. The two ends contribute at most nine each to 11(D−2·1_triangle)−23E. The last run contributes at most another 18 and 11 times the constant four from the k bound gives 44. The resulting inequality is 22d≤80+23B+31X. All these length statements use simple paths in disjoint physical pieces.

### Consequence for the repeated fork construction

Replace two stems on the same side of K4−st by copies of a pole P and leave all its other edges bare. The operation adds {3,4} to its terminal spectrum S, decreases Δ by two, and creates cycles with every length in S+S+{5,6}. Repeating j times therefore introduces offsets [6i+5,8i+6] on S+S for all 0≤i<j. If the result is narrow, j≥ceil(Δ/2). For j≥3 the union of these offsets contains [17,8j−2]. The three elements 2d,d+b,2b of the original double sum have equal spacing d+Δ. For 3Δ≥d+18, the intervals starting at these three sums plus 17, of common upper offset 4Δ−2, meet or abut. The combined interval reaches from 2d+17 to 4d+6Δ−2 and contains a power of two. Here Δ≥6 follows from 3Δ≥d+18. Thus a 3-connected capped starting pole with d≥273 can never yield a dyadic-free narrow pole by any number of these repeated forks. The estimate on X supplies extra explicit attainable lengths for the remaining finite arithmetic check. The result concerns the stated operation with identical children and does not establish density of arbitrary terminal spectra.
