# Commuting matchings on the two retained row groups

Retain X rows from A and C in a regular reciprocal smoothing. Every Y site supplies one two-edge route between the two row classes. The Y groups A, B, C give three perfect matchings, each with its own middle sites. Delete the X centers U,V and the C-matching route at the exposed X site. Every remaining route uses original physical edges. In fact, an A- or B-edge moved on the X side has its X endpoint at U or V. The potentially moved A-edge at a Y center U or V is used only in a route whose other half is an added C–C edge; the X endpoint of the latter is U,V, or exposed. The same deletions remove every C–C addition. The B–B reconnections cannot occur in these routes. The physical graph therefore contains the uniform two-subdivision of the remaining multigraph. Two parallel edges lift to a genuine square, since their Y middles are distinct.

Normalize the C matching to the identity, and suppose the two resulting permutations commute. On each orbit they act as translations on a finite abelian group. Write 0 for the identity shift, a,b for the others. The ordinary abelian Haar bound gives a cycle of length 4, 8, or 16 in a simple orbit. An orbit with parallel edges already has a 2-cycle. Each witness has at most eight right vertices and at most eight identity-matching edges. For an orbit on n sheets with u deleted right vertices and e deleted matching edges, n>8(u+e) therefore leaves a surviving translate. The same reasoning applies when a single circuit has a nontrivial translational stabilizer by counting group elements with multiplicity.

The independent finite replay in `audit_commuting_ports.py` uses the order w of a, the order h of b modulo a, and the residue s in hb=sa. These enumerate each rooted ordered orbit type once. The code tests the 491 types with wh≤24, using a DFS at a single origin, and tests each translated witness against root deletion patterns. Every simple cycle has a translate through the origin, and edge identities distinguish parallel pairs. The maximum surviving sizes are given below. Empty budgets orbits are excluded by the preceding bound.

| Removed right sites | Extra edge removed | Maximum orbit sheets | Maximum total sheets |
|---:|---:|---:|---:|
|0|0|0|0|
|0|1|0|0|
|1|0|1|1|
|1|1|2|2|
|2|0|3|3|
|2|1|6|6|

The last line is sharp for the punctured commuting-matching model. On the cyclic group of order six use shifts 0,1,3, delete the right sites 0,1 and the identity edge at 5. There is no square or octagon, and fewer than 16 vertices remain. Sharpness for the abstract model makes no assertion about a reciprocal donor realizing it. The replay also checks every surviving route against the original edges for all 24 stored smoothings of the 32-site donor. Its output is in `audit_commuting_ports.log`.
