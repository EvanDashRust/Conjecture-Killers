# Every optimum on a cyclic assembly of the 40-vertex caps

Take r≥1 disjoint copies of the archived 40-vertex cubic graph. In each delete any one of the ten monochromatic edges of its archived hard cut. Denote its distinct ends by xᵢ,yᵢ, in either order. Add the r edges yᵢxᵢ₊₁ cyclically, including the last-to-first edge. Every maximum cut of this simple cubic graph contains a simple dyadic cycle with zero or two monochromatic edges. If every cap's own crossing graph avoids dyadic cycles, the cycle can be chosen to go around the entire ring.

## Characterization of the optima

Write s for the number of caps whose terminal colors differ, and j for the number of monochromatic joining edges. The restored base graph has minimum defect count ten. Restoring the deleted edge costs one defect when the terminal colors agree and zero when they differ. Hence each cap costs at least nine plus its indicator of opposite terminal colors. Equality means precisely that restoration gives a base optimum. The cap-type table attests that both terminal parities attain this bound for each deletion.

The color changes from xᵢ to yᵢ in s caps, and from yᵢ to xᵢ₊₁ at r−j joins. It follows that s+r−j is even. Total defects are at least 9r+s+j. Taking the archived equal-terminal cap states and complementing successive copies gives zero joining defects for even r and one for odd r. Thus the optimum is 9r+(r mod 2). Every optimum attains equality cap by cap, with s=j=0 for even r and (s,j) equal to (0,1) or (1,0) for odd r. Conversely any such choice of optimal restored colorings and joining statuses is realizable whenever the terminal colors satisfy that cyclic parity condition. Choose each cap's global complement successively to realize the requested joins; parity gives the last join. In particular all the described colorings attain the minimum.

## Winding menus

An internal crossing dyadic in any cap already proves the first conclusion. In the remaining case the admissible cap colorings are precisely those covered in `hard_cap_menus.json`. The table has ten equal-terminal and sixteen opposite-terminal cases, counted modulo global color reversal with the deletion specified. Every equal-terminal case has crossing paths of all even lengths 14 through 30, and paths with exactly one monochromatic edge of every odd length 7 through 37. Every opposite-terminal case has crossing paths of all odd lengths 17 through 33. The independent check `verify_hard_cap_menus.py` classifies all 1,121 normalized base optima by enumerating dyadic cycles in the restored graph. It verifies the full terminal menus by the bijection sending a simple terminal path to the simple cycle formed by restoring the deleted edge.

A winding uses the r joining edges and a simple terminal path in each cap. The chosen paths have disjoint interiors and distinct terminals, so every independent choice gives a simple cycle. Step-two intervals add without holes. The following intervals list only even lengths, with both endpoints included.

| Case | Path choices | Winding lengths | Monochromatic edges |
|---|---|---|---:|
| r even | A crossing path in every equal-terminal cap | [15r,31r] | 0 |
| r odd, (s,j)=(0,1) | One equal-terminal one-mate path, all other paths crossing | [15r−7,31r+7] | 2 |
| r odd, (s,j)=(1,0) | The opposite-terminal crossing path and crossing paths in every other cap | [15r+3,31r+3] | 0 |

In all rows, L≥4 and H≥2L−4. The three values of H−2L are respectively r, r+21 and r−3. If the even integer L is not a power of two, the previous power is at most L−2, so the next power is at most 2L−4. This proves a dyadic winding in the prescribed optimum.

For r=1 the single joining edge simply restores the deleted physical edge. The winding is a simple terminal path closed by that edge. The odd-ring intervals give [8,38] with two monochromatic edges or [18,34] with none. For r=2 the two joins have distinct pairs of physical ends in different caps, so they do not create parallel edges. They and two simple terminal paths form an ordinary simple cycle, including a crossing C32 by [30,62].
