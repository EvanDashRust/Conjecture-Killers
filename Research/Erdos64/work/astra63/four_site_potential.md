# The four-site count for order-preserving reassembly

**Finite lemma.** This is a different choice of representative from [the two-deletion count](separator_potential.md). It permits retargeting a full three-contact side to **any** eligible exterior logical site. It is also compatible with moving charged joins along serial strings.

All graphs are finite simple undirected. For a graph H call four distinct vertices robust as a set if **each pair** remains connected on deleting any at most two other vertices of H. The deleted sites may include the other members of the four. Count unordered robust four-sets by \(J_4(H)\). No requirement that the four induce a connected graph is made.

In the [one-defect convention](terminal_comparison.md#exact-reduction), minimize order N then edge count then prefer a bivalent, then **minimize** \(J_4\). In the unrestricted case minimize order m then edge count then \(J_4\) within minimum degree three. One may next minimize the degree-square sum. No equality of the two order minima is assumed.

## Why a physical marker suffices

In a simple graph a robust four-set has **three internally vertex-disjoint paths between each pair**, including an adjacent pair. For a nonedge this is the vertex form of Menger's theorem. For an edge uv, if deletion of uv left no two internally disjoint u,v paths, some set D of at most one other vertex separates u,v in the edge deletion. There is another member x of the four outside D. If x is outside the u component, deleting v as well as D separates it from u in the original graph. If it is in the u component, delete u and D instead to separate it from v. Both contradict robustness. Thus the edge and two other paths suffice. Conversely the three paths imply the deletion property.

Let A have terminals a,b and J consist of A together with another piece B meeting it only at a,b. If a robust four-set of J meets the open interior of A, it misses the open interior of B, since deleting a,b separates them. Its four vertices must be robust in the simple cap \(A+ab\), with a pre-existing edge kept once. To see this, project surviving connections after any deletion by replacing a traversal outside A by ab. If a terminal was deleted, a simple path in A with ends there understood as surviving sites cannot make any such traversal.

Conversely every robust four-set in the cap is robust in J if B has a simple a,b path. Use the three paths just proved for the tested pair. At most one uses the cap edge, because its ends would otherwise be shared interior sites, or it would have to be the direct path twice. If the edge is virtual, replace it in that one path by an actual B path. All three resulting paths are internally disjoint. Even two deletions **inside the physical replacement** therefore spoil at most one path, and an internal deletion there and another elsewhere spoil at most two. No route is required to pass through a deleted pole.

Consequently for pieces both providing a terminal path,
\[
                         J_4(J)=J_4(A+ab)+J_4(B+ab).             \tag{1}
\]
A four-set cannot be contained in just the two common sites. In this formula a direct edge is used for connectivity only. It is never used to assert a cycle price.

## Exact accounting on an expanded rigid skeleton

Suppose the whole ambient H is an expansion of a simple 3-connected graph T with n logical sites. More explicitly, each logical edge has a physical two-terminal realization with private interior, disjoint from all other interiors and all logical sites. Its ends are precisely the given logical pair, and there is a passage between them. All incident edges of interior sites stay in that piece. A bare edge is allowed. Write \(C_e\) for the corresponding simple cap. Then
\[
                  J_4(H)=\binom n4+\sum_{e\in E(T)}J_4(C_e).    \tag{2}
\]
Every four-set touching an interior is counted by just that cap, since its endpoints have an actual outside route through the other slots. Every four-set made solely of logical sites is robust by the physical replacement of three disjoint logical paths. This proves the count even if the same two logical sites would be endpoints of many paths under consideration, since different tests are not simultaneous.

The global expansion hypothesis holds at a rigid node of [the physical decomposition](rigid_connector_budget.md#three-possible-operations) when the **whole real exterior** is used as the slot at its marker. At the initial \(H-q\) it includes the two edges at q. For a serial subblock, connect its ports around the other parts of the chain and the available exterior route. For a child in a parallel branch use the two leads and the other alternative. For a child inside a rigid slot choose an actual return in the logical graph opened at the parent marker. The opened graph is 2-connected. The slot lies on a cycle in it. The rest of the cycle with its actual passages, and the serial portions on either side of the child, give its exterior route. The disjointness conventions keep that return away from the child's open interior. At each stage all remaining physical edges off the child form the new exterior piece, which is allowed to be much larger than the body.

### The reassembly test

Keep the same logical vertex set. Retain each physical slot up to renaming its two ends as any two **different** logical sites, without changing its interior. Demand simplicity and the original degree-class constraints. Keep the old defect unchanged if present. This can give parallel **logical** slots, provided physical simplicity is retained. The slot upper bound in (2) remains valid even without an outside route, by the forward projection in (1). No new robust four-sets involving interiors are possible in the count. If the resulting logical graph has two surviving logical sites separated by deleting at most two other logical sites, at least one formerly robust four-set of logical sites is lost. Indeed take any quartet containing the two separated sites. Every physical path between logical sites projects to a walk in the new logical graph, including after this deletion. Hence \(J_4\) **strictly decreases**.

Order, edge count and the original defect status are unchanged. Thus this new graph necessarily contains a dyadic cycle, unless a higher-priority condition was violated in making it. All its slot interiors are as before, so any such cycle projects to a simple logical circuit with the actual chosen transits, including the possibility of two parallel logical slots. Conversely any such circuit lifts to one simple cycle using any independent slot prices. This is an order-preserving comparison. It uses the entire old exterior of the original rigid node for the marker if a cycle traverses it.

### Where the square-sum tie-break still applies

In arbitrary allowed retargetings the right side of (2) remains an upper bound. Thus if order, edge count and defect status agree, a strictly smaller degree-square sum suffices when ordered **after** \(J_4\). The same holds when a slot consists of serial two-terminal pieces of unchanged type and only ordering, reflections and paid positions of joins are varied. In fact the simple cap of a serial string with its end edge has \(J_4\) equal to the sum of the cap counts of its constituents. To see this, any four-set touching a private constituent interior is confined to that constituent and its endpoints, and the rest of the string plus the cap edge supplies its outside path. After suppressing the constituent interiors to single slots the remaining logical graph is a cycle, possibly a digon or a single edge after simplification. Its vertices do not supply a robust quartet. Thus the counts agree even when some of the joins are identifications. The same argument works for a ring of such pieces, and for a string between two otherwise unchanged parts with a return outside the string.

In particular in the [moving-unit operation](shore_forest.md#moving-a-unit-from-the-far-end), the old and new graph are rings of the same two pieces, one shared join and one ordinary join. Both pieces supply their terminal passage. In the application H is 2-connected, so the return through the real exterior exists. The count is unchanged, and the subsequent degree-square improvement is legitimate. The preference for a defect applies **before** this count. Healing the only bivalent at equal order and size does not by itself give an earlier graph, although if a high site remains, deleting an edge at it does.

No simultaneous maximization of \(J_2\) is required or inferred. A same-order move which changes the private slots, or touches a vertex in the interior of the old exterior-marker piece, needs its own proof that the count has not increased before using the degree-square criterion. In particular an arbitrary high-to-defect rotation from a different choice of representative does not automatically pass.

Applications to multiple simultaneous sides are in [batch retargeting](batch_retargeting.md).
