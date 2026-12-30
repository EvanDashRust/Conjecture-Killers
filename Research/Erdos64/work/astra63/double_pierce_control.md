# A limitation of two independent wire insertions

30 December 2026 UTC. Negative control of a possible shortcut in the modular correction at a pierced pattern. It does not affect [the successful three-step proof](three_step_wires.md), where one wire carries all residues.

Suppose a line has pairs of disjoint closed intervals, called frames, and an extra connection from each frame to either of two fixed sites a,b on the line, outside all intervals. One wishes to use two **different** frames with one connection each, one at a and one at b. Only one outward port of each used frame can be released. Delete two intervals of the original line, each running between consecutive named sites or frame intervals, so as to release a,b and those two ports, retaining both old ends and both selected frames intact. The hope was that some pair of frames would always work regardless of order, even allowing arbitrary pairings inside a used frame.

This hope fails already at the order
\[
              a,X_1,X_2,\ldots,X_k,Y_k,\ldots,Y_2,Y_1,b ,
\]
with frame i consisting of \(X_i,Y_i\). Even if unused frames are ignored, compare two selected indices \(i<j\). The named order is \(a,X_i,X_j,Y_j,Y_i,b\). Since the segment across the two original ends is unavailable, the deletions must start at a and end at b respectively. They must therefore release ports on \(X_i,Y_i\), requiring two connections at the same frame. This violates the proposed rule. The failure persists for arbitrarily many nested frames with just these two occupied labels. This is a limitation of that specific two-deletion scheme, without any asserted obstruction in a full graph.

The [order check](check_double_pierce.py) and [receipt](check_double_pierce.txt) also test order patterns where two labels need not agree across frames. The test fixes one homogeneous pair-order type, permits ties in the matching label roles, and checks the induced orders of three through five frames. It requires two different active frames and a third untouched one and tests whether the remaining exterior links their two contracted nodes. The nested example already fails before this last connectivity test.
