# Any chosen pair of sockets can visit two of three marked centers

31 December 2026 UTC. This is a vertex version of [the prescribed-edge argument](three_contact_marks.md). It needs neither a minimizing deletion nor an upper degree bound at an inner end. The difference matters if the graph used for the width failure is already fixed. The result does **not** prescribe an incident edge at a marked vertex.

## 1. Geometry

Let R be a finite simple 3-connected graph. Take a nonempty connected open vertex set U with just three different outside neighbors \(x,y,z\). Allow arbitrary incidence multiplicities, writing \(d_z\) for the number of neighbors of z in U. Call a passage proper if its only vertices outside U are its two distinct endpoints in \(\{x,y,z\}\), and its interior is nonempty.

If more than \(d_z\) different sites of U are marked, there is a proper x,y passage using at least two marks. Thus, when each multiplicity is at most two, **three** marked sites suffice to obtain this assertion at every prescribed pair of contacts, separately. There is no required common choice of the two marks used in different passages.

Let H have all edges within U, all its incidences to x and y, and one new marker xy, with no other vertices or edges. It is simple and 2-connected. After deleting one internal site each surviving component of U still sees x or y, since otherwise it is cut off by that deletion and z in R. After deleting x or y use the connectivity of U. Each unmarked occurrence of the new edge in this note is topological only.

Use the ordinary SPQR decomposition of H rooted at its real edge xy, with real edges retained in the skeletons (no singleton real-edge leaves). The triangle case is a single cycle node. Recall the needed conventions.

* Each skeleton is a simple cycle, a parallel bundle on two vertices, or a simple 3-connected graph. Its entering edge is xy at the root, otherwise the edge to its parent. Each other virtual edge represents the entire descendant side attached at its two poles. Expanding the virtual edge means choosing a passage between the poles there.
* Each nonroot side contains a vertex other than its poles. This follows also for a parallel child since in a simple original graph it cannot be composed solely of real edges parallel to the entering edge. A child side with its entering edge added is 2-connected, so a passage between the poles may be taken through any prescribed internal site. Equivalently use a cycle through the entering edge and that site, opening the cycle there.
* Occurrences of an original site form a connected subtree. Consequently vertices strictly inside a child side have no neighbors in H outside that side, other than possibly its two poles. Child sides on incomparable nodes have disjoint open interiors.

In particular each nonroot side has in its open interior a neighbor of z. Otherwise deleting its two poles in R separates the nonempty interior from z, since neither x nor y is in this interior. Thus the number of leaves in the rooted tree is at most \(d_z\), including the case of just the root as \(d_z\ge1\).

Assign each marked vertex to its shallowest node. No assignment is at a pole of the entering edge, so a parallel node receives no assignment. With more than \(d_z\) marks some two are assigned along a common root-to-leaf path, allowing both at the same node. Indeed assign to each mark any leaf below its node and apply pigeonhole.

## 2. The needed skeleton cycle

In a simple 3-connected skeleton, for two distinct edges f,g and any vertex a, there is a cycle through f,g and a. If a belongs to either edge use an ordinary common cycle. If the edges share an endpoint, remove it and join their other ends through a in the 2-connected remainder. Otherwise, with f,g independent and a on neither, take an edge h incident to a. When h meets f or g, delete that common vertex and use a path in the 2-connected remainder through the third edge. These 2-connected path assertions follow by disjoint approaches or subdivision.

For h independent of both f and g apply [the three-edge criterion and cut calculation](three_contact_marks.md#2-the-prescribed-edge-test). Only a three-edge cut can obstruct a common cycle, and there is at most one such h by taking the symmetric difference of two cuts and using 3-edge-connectivity. There are at least three choices of an incident edge at a. This proves the cycle assertion.

At the shallower of the two assigned nodes take f to be its entering edge and a its own mark. If the deeper assignment is strict, take g to be the virtual edge leading there. If both are at this node, take g incident with the second mark, different from f. The node is not parallel, and a cycle skeleton already has the required property. Open the cycle of this node at f. Expand g in the strict case through the other marked site as above. Proceed up to the root using at each step a common cycle through the entering edge and the virtual edge to the child already used. Expand all other used virtual edges arbitrarily. These are legitimate substitutions with disjoint open interiors and no other skeleton contacts. At the root remove xy. This proves §1.

For comparison, in the wheel obstruction of [the edge version](three_contact_marks.md#5-the-common-vertex-obstruction) a route from the forced entry cannot use two marked spokes, even though it can visit many of their trivalent ends. An application to large children must justify a large choice through **any** pair of a visited child's contacts, not just on a predetermined edge of its compressed star.

## 3. Sharpness and finite tests

Even with four exterior incidences the three-mark threshold is sharp. Let U be a complete graph on four vertices \(a,b,c,d\) except for the missing edge cd. Add the triangle xyz and edges \(xa,yb,zc,zd\). This is 3-connected. If a,b are both deleted, c,d still reach z. If one or both survive, the remaining U is connected and at least one of the three disjoint joining edges \(xa,yb,zc\) survives, as does a connected part of the triangle. No proper x,y passage uses both c and d, since it must enter a and leave b with no repeated site and c,d are nonadjacent.

[Finite checks](check_three_contact_vertices.py) and the [receipt](check_three_contact_vertices.txt) enumerate proper paths for assigned subsets in graph-atlas regions through seven vertices and additional wheel and cutvertex examples. The same script checks lexicographic local substitutions on small examples for [the application](large_three_socket_descent.md). These controls check the reported finite cases only, without asserting any of the tested skeletons has a dyadic-free physical realization.
