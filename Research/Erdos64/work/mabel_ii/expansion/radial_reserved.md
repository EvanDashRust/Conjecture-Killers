# A single fixed physical edge with adjustable crossings at every chosen scale

1 January 2027 UTC. Combine [the disjoint crossing packing](crossing_packing.md) with the explicit local tests for [length five](radial_free_edges.md) and [length six](radial_cells.md). At any prescribed fixed L, the chosen witness cycle can have a **fixed edge lying in no triangle or pentagon anywhere in the ambient graph**. We do not assert that the fixed edge itself avoids all lengths through L. A new distance argument allows both requirements on one cycle even at high degrees.

## 1. An inductive distance test for exceptions

Let G be an ordinary minimum n with edges minimized second. Use either of the following exceptional sets E of actual sites.

1. The endpoints of all edges in no triangle or pentagon of G.
2. The high sites and the endpoints of all edges in \(F_6(G)\), where \(F_6(G)\) denotes edges lying on no simple cycle of length at most six.

In either case there is an integer c such that every nonempty S whose closed neighborhood avoids E satisfies
\[
                                |S|\le c|\partial_G S|.
\]
Take 69 in the first case by [the actual cut](radial_free_edges.md#4-the-actual-cut). In the second take 561444 by [the six-cycle test](radial_cells.md#7-the-regional-implication), since S and its exterior are then cubic.

Let P be **any actual subgraph** of G. Mark Z in P so all sites off Z have their full original stars in P. Suppose every site of \(E\cap V(P)\) has **P-distance** at most r from Z. Then there are computable \(A_r,k_r\) depending only on c and the nonnegative integer r such that
\[
                      |P|\le A_r|Z|\qquad (n>2k_r-1).            \tag{1}
\]
Here even the case in which most of P has unbounded distance from Z is allowed.

For \(r=0\) run [the finite boundary program](../../astra63/boundary_certificate.md#result) at \(1/(1+c)\) and sparsity two. Let \(A_0,k_0\) be the outputs. In any test S with its closed P-neighborhood off Z, all sites in that neighborhood are nonexceptional, and the test uses its true G boundary. The ordinary sparsity and one-deletion guards hold as in [the two-event application](two_events.md#5-a-vertex-charge-at-every-weak-cut). For the induction take the program outputs at \(1/(1+A_{r-1})\), increasing \(k_r\) to at least the preceding cutoff. For any such S use the subgraph of P induced by \(S\cup\partial_P S\), marking the exterior. Every exceptional site in S meets that exterior along its P-path to Z **before** reaching Z, so has distance at most \(r-1\) to the new marks. An exceptional site among the new marks already has distance zero. All S stars are intact. Apply induction there to obtain the strict rate needed for (1). This proves (1) at all fixed r without invoking a bounded ambient degree.

More generally take any \(Z_0\subseteq V(G)\) and any U inside G. In \(P=G[U\cup\partial_G U]\) mark the original exterior and \(Z_0\cap U\). Also mark each site of \(E\cap U\) at G-distance greater than r from \(Z_0\). An exceptional site at G-distance at most r from \(Z_0\) either reaches a marked site inside or encounters the exterior first. Hence
\[
 \#\{v\in U\cap E:d_G(v,Z_0)>r\}
              \ge |U|/A_r-|\partial_G U|-|U\cap Z_0| .             \tag{2}
\]
The bound pays for distinct labels even when \(Z_0\) includes arbitrarily many high hubs of unbounded degree. This is a distance statement for a fixed r, with unevaluated constants varying with r.

## 2. A fixed edge on the crossing cycle

Take the parameters \(L,J,r,t\) of [crossing packing](crossing_packing.md#1-what-is-simultaneous), with its threshold \(L'\) for equality of the images if applicable. Reserve the same bounded two-terminal W of order at most d with its \(u=\max(r+t,L',3)\) variable copies, and a fixed edge f of its terminal traversal. Let x be its first pole. Use
\[
                             R=2(d+L')+1 .
\]
Obtain the distance constants of §1 for this R and the first exceptional set. Take the packing parameter b of [the original proof](crossing_packing.md#4-packing-independence-and-fundamental-edges) above \(d,3,3A_R\). The case \(n\le2k_R-1\) can be absorbed in the coefficient at the fixed parameters.

Every support P there is an ordinary body larger than \(3A_R\) with its open stars intact. Mark x and both of P's poles. By (1) some exceptional v has P-distance greater than R from those three sites. Its G-distance from x is also greater than R. Any G path leaving P from an interior start must first reach one of P's poles, since the interior stars are full. Take an incident edge e of v on no triangle or pentagon in G. It lies in P, and neither end can be in W. By [the one-edge propagation test](crossing_packing.md#2-one-usable-edge-of-a-short-class-suffices), e and f must belong to different ambient classes at \(L'\).

Use a simple cycle in P through e and f, by two-connectivity. It traverses W exactly once between its two poles since it has edges on both sides. Substitute the reserved terminal traversal with independently chosen through paths in all the selected copies. The cycle still uses e and f, and the interiors of W and its exterior return have no other contacts. All conclusions in the original packing proof hold, including the matching of fundamental witnesses for each of t spanning trees. The designated physical edge e is fixed even before seeing the trees, and e itself avoids every ambient cycle through length five. The fundamental witnesses for the different trees need not equal e.

Using the second exceptional set instead, the cycle can be required to contain a fixed high site or an edge of \(F_6(G)\). In the former case use any one incident edge of the remote high site. If prescribed avoidance marks in the packing include all high sites, only the edge alternative is possible. Those marks still enter the original packing estimate, so this latter family is guaranteed linearly often when the number of high sites and all other initial marks is sufficiently small. This distinguishes a local six-cycle event from equality or independence of the entire cycle's images at a much larger cutoff.

The argument needs only a base estimate away from E. In particular any fixed finite collection of acceptable exceptional sets can be treated separately, or their alternatives combined by taking a union. It does not ensure simultaneous remote representatives of different exceptional sets on the same cycle.
