# Every colored image of the honeycomb theta has a short circuit

The boundary of the four unit faces at (0,0), (1,0), (0,1), and (0,2) is a 16-cycle. The additional color-one edge from the row at (0,2) to the column at (1,2) splits the perimeter into paths of 5 and 11 edges. The generator independently reconstructs all lattice coordinates from the perimeter's color word and checks the boundary edge set.

`HexThetaImage.lean` proves `Erdos64.HexTheta.image_has_short_circuit` in Lean 4.33.1 with Std. It applies to any placement of the 16 sites in two arbitrary vertex types, including infinite types. Each of the three color relations is a partial matching. No injectivity of the placement, extension of the patch, or global action is required. The conclusion gives a closed alternating trace on 2, 4, 8, or 16 edges. Both its lists of vertices are duplicate-free. At length two its two edges carry different colors.

At each of 29 states the proof gives a literal circuit candidate. If two of its sites agree, the matching property propagates their equality across each common-colored edge. The proof contains typed transport terms for all 124 possible same-side collisions, each invoking a previously proved state. If all sites are distinct, the selected edges give the stated trace. The Lean kernel checks these proofs directly. The finite JSON serves to regenerate their source.

The stronger kernel theorem `Erdos64.HexTheta.rigidity` shows that any collision among the eight rows or among the eight columns already forces a circuit with 2, 4, or 8 edges. If all three lengths are absent, the placement embeds the theta, including its simple 16-edge perimeter. This bound is sharp for the chart itself, whose only simple circuit lengths are 6, 12, and 16.

In the application the row and column images are the disjoint physical sets X_A and X_C. Each compressed edge uses its own physical middle on Y. Thus inserting these middles doubles the trace length and gives a simple physical C4, C8, C16, or C32. For a 2-edge trace the two different colors correspond to different middle groups. For a longer trace, an edge cannot recur because both side-lists are duplicate-free. This last subdivision implication is the ordinary graph argument; the pinned theorem proves the colored trace itself.

Replay with `python work/shore_push/kernel_hex_theta.py` and `lean +leanprover/lean4:v4.33.1 work/shore_push/HexThetaImage.lean`. The logged axioms are `propext`, `Classical.choice`, and `Quot.sound`.
