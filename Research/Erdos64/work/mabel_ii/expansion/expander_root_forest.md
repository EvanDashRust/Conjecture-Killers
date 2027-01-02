# A linear family of short activated approaches from a long cycle

2 January 2027 UTC. We use the [small-deletion regime](puncture_local.md#2-two-regimes). Short paths to private networks need not already be extendible in the direction of arrival. We keep a separate set of sites for each initial approach and use a two-fan there if the far end is trapped. The result has private adjustments followed by paths in a common forest. Its later price tests must handle the shared tails explicitly.

## 1. Result

Let X be simple, 2-connected and dyadic-free of order \(n\le 2N\), under strict comparison below N, with \(n^{o(1)}\) sites low in X. Use [the bounded private test](finite_private.md#1-local-lemma) at one adjustment. Suppose that after deleting any \(n^{o(1)}\) sites every finite distance between surviving sites of original X-distance \(n^{o(1)}\) is still \(n^{o(1)}\). All estimates can be read on growing sequences, so the maximum over any list of such tests is also subject to this condition. In the [puncture comparison](puncture_local.md#2-two-regimes) the other alternative already provides a polynomial geodesic at a small connected puncture on a subsequence.

Let C be a simple cycle of order \(m\ge n^a\) at fixed \(a>0\). One of the following holds.

1. There are \(\Omega(m)\) disjoint bounded private networks already traversed by C, at two different contacts each. Their unit choices stay compatible on C.
2. At \(\Omega(m)\) different C sites x there are paths offering two consecutive prices through \(n^{o(1)}\) to the **first** site of a rooted forest, with the same entry in both options. Their open parts avoid all of C and the forest, and the two-choice supports off their entries are disjoint between starts. Each path has an open site. The forest meets C only at its distinct roots, no root is a chosen start, and every tree has height \(n^{o(1)}\). Extending any one option to its root gives a simple C ear, but paths extended to a common root can share a terminal portion.

## 2. Short disjoint approaches

Take S to be the union of the **open sets** of all connected nonempty two-contact networks of size at most \(D_1\) with the proper unit change of the finite private lemma, using all X stars on the open sites. Thus for any \(B\subseteq V(X)-S\),
\[
                        |B|\le C(1+z+|\partial_X B|),             \tag{1}
\]
where z is the original low count. Apply the private lemma in the graph induced by B and its exterior neighbors, marking all those neighbors and all original lows. An output would have its open set in B, contrary to the definition.

Any such network meeting C openly is traversed between its two contacts just once. Moreover an intersecting or adjacent pair of their open sets has union with at most two outside neighbors, by submodularity of outside size and 2-connectivity for an intersection, or by absorbing at least one contact of each in the disjoint adjacent case. The union is bounded and therefore has exactly two outside neighbors at large order. All its open C visits lie on a single arc of length at most \(2D_1+1\). Consequently if \(|S\cap C|\ge c_0m\) at any fixed small \(c_0>0\), taking actual visits sufficiently spaced along C gives case 1. This also prevents either selected contact from lying openly inside another chosen network. Shared contact names can be avoided by increasing the spacing.

Otherwise put \(A=V(C)-S\), with at least \(m/2\) sites. There are \(j=\lfloor c_1m\rfloor\) disjoint paths from A to S, for sufficiently small fixed \(c_1>0\) depending only on (1). A smaller cut E leaves at least \(|A|-|E|\) sites in the components meeting \(A-E\), all disjoint from S and with exterior in E, impossible by (1) since \(z=o(m)\). We require also a price bound.

Use [the minimum-order clock](expander_short_fans.md#2-a-length-certificate) on such a minimizing family. Only the elementary flow certificate is used. Write \(H\) for the marginal order. There are positive integer durations \(b_v-a_v\), obtained from the unit site costs by delays at used gates. The intervals of adjacent sites meet. All A sites start at zero, S sites finish no earlier than H, and along every used path the total duration is H. The sum of all the delays is \(jH-M_j\le jH\), where \(M_j\) is the minimum summed order.

For \(0\le t<H\) integral put
\[
           B_t=\{v:b_v\le t\},\qquad E_t=\{v:a_v\le t<b_v\}.
\]
Then \(B_t\cap S=\varnothing\), its whole exterior lies in \(E_t\), and \(|B_t|+|E_t|\ge |A|\). By (1) there is a fixed \(\rho>0\) such that \(|E_t|\ge\rho(m+|B_t|)\) at all these t, using \(z=o(m)\). The sum over t of the counts of members of \(E_t\) not finishing at \(t+1\) is at most the delay sum. Decrease \(c_1\) below \(\rho/4\). Then at least half the times satisfy
\[
                 |B_{t+1}|\ge |B_t|+(\rho/2)(m+|B_t|).
\]
This forces \(H=O(\ln(2n))\). All j paths therefore have this order bound. They have no internal hit of A or S, by minimality. Choose \(c_0<c_1/4\), dropping paths ending at \(S\cap C\) at a cost of at most \(c_0 m\).
## 3. Assigning private sets to prefixes

At each remaining S end choose one witnessing open set \(W_i\). Its entrance contact \(a_i\) is the preceding vertex on the path, outside S. The \(a_i\) are different, including when a prefix has length zero. Keep the disjoint prefixes \(P_i\) from the C starts \(x_i\) through \(a_i\) only. All open \(W_i\) avoid every \(P_i\), since their sites belong to S. Denote the other contact by \(b_i\).

In the graph on the indices joining intersecting or adjacent open sets, every component has at most two indices. A connected triple would have union with at most two exterior neighbors by the union calculation of §2 applied twice. But the three distinct \(a_i\) are outside S and see it. Thus openings meeting C account for at most \(2|S\cap C|\) indices. Decreasing \(c_0\) further if needed, omit these and take one member of each remaining component, retaining \(\Omega(m)\) indices. Their open sets are pairwise disjoint and nonadjacent.

Put
\[
                         T=V(C)\cup\bigcup_i V(P_i).
\]
For each i let \(D_i\) consist of \(P_i\) and all components of \(X-T\) whose contacts are entirely on \(P_i\). Include also \(x_i\) in the list \(J_i\) of sites of \(P_i\) seeing outside \(D_i\). The sets \(D_i\) are disjoint. Their only possible contacts to the exterior are through \(J_i\). Each \(q\in J_i-\{x_i\}\) has a path to \(T-P_i\) otherwise off T and outside \(D_i\) after q. Use the outward incidence, which either reaches that target directly or enters a component with a further contact outside \(P_i\).

We need two cases according as \(W_i\) is or is not inside \(D_i\). Write \(D_i^+=D_i\cup W_i\). These sets too are disjoint, since any component containing \(W_i\) sees \(a_i\) and the selected open sets are disjoint.
## 4. If the opposite side is private to this prefix

Suppose \(W_i\subset D_i\). There are disjoint paths from \(a_i,b_i\) to different sites of \(J_i\) within \(D_i-W_i\), allowing trivial paths. Indeed a cycle through one edge at an open site of \(W_i\) and a C edge exists by 2-connectivity. Split at consecutive C hits around the open site. The resulting C ear traverses \(W_i\) between its two contacts. In each direction out of the traversal, stop on first reaching \(J_i\). This is possible since the only C site of \(D_i\) is \(x_i\).

We can obtain such paths of total subpower order. In \(X-W_i\) there is already the path \(P_i\) from \(a_i\) to \(x_i\). After further deleting any one of its sites, a connector from the remaining contacts to a surviving member of \(J_i\) exists by the disjoint paths just proved. Both ends have X-distance \(O(\ln(2n)+D_1)\), so a shortest such connection costs \(n^{o(1)}\) by the puncture assumption. Stopping at its first \(J_i\) hit keeps it in \(D_i-W_i\), since an exit would have to pass through \(J_i\). The union of these connections with \(P_i\) has subpower size and no one-site blocker, counting the ends too. Menger supplies the two disjoint paths.

Require one of their terminal sites to be \(x_i\). Follow \(P_i\) from \(x_i\) to its first hit on either path, and use this part instead of the old portion from that hit to \(J_i\). The other path is disjoint from this change. We have a simple route from \(x_i\) to a different \(q_i\in J_i\), through \(W_i\) and inside \(D_i\), with a unit change and all costs subpower. This assertion does not require avoiding every other member of \(J_i\) on the route.

Take a path from \(q_i\) to \(T-P_i\) as in §3. It can continue to C off \(P_i\), using a different prefix when necessary. The complement of \(x_i\) on C is connected, so a site adjacent to \(x_i\) on C is reachable even after deleting \(W_i\) and \(P_i-\{q_i\}\). Its X-distance to \(q_i\) is subpower. Thus the outward part can be chosen short by taking a shortest path after those deletions and stopping at first hit of \(T-P_i\). It stays out of \(D_i\) after \(q_i\), since no private component of \(D_i-P_i\) could be entered and then left without repeating \(q_i\).

## 5. If the opposite side already escapes

Otherwise some component containing \(W_i\) in \(X-T\) also sees \(T-P_i\). The second contact \(b_i\) cannot lie on \(P_i\). The prefix \(P_i\) followed by the network traversal gives two unit-separated options from \(x_i\) to \(b_i\) with all sites before \(b_i\) in \(D_i^+\). If \(b_i\in T-P_i\), the required new terminal is already reached. Otherwise there is a route from \(b_i\) to \(T-P_i\) outside \(W_i\cup P_i\). Indeed a path through the component to a further T contact must leave \(W_i\) at \(b_i\) since its only other contact is on \(P_i\). As in §4 continue to C then to a neighbor of \(x_i\) along C. The puncture assumption in \(X-(W_i\cup P_i)\) again supplies a short path. Stop on first reaching \(T-P_i\), giving a route with all sites after the private traversal outside \(D_i^+\).
## 6. Common suffixes without changing the chosen two contacts

In both cases denote by \(p_i\) the first site outside \(D_i^+\) on the indicated extended arm. This is the first outward neighbor after \(q_i\) in §4, and \(b_i\) in §5. Up to \(p_i\) the two options are distinct by one edge and have the same endpoint. Their open parts are in \(D_i^+\) and miss C. There is an open site even if one of the available prices could have used a direct edge at a private network: use the two proper options in the definition of S.

After \(p_i\) follow the indicated continuation up to its first outside T hit, meaning the hit of \(T-P_i\), including \(p_i\) if applicable. If that site is on \(P_j\), use its prefix backwards to \(x_j\). This continuation from \(p_i\) meets at most one of the other \(D_j^+\). Here are the possible meetings.

* An ordinary part private to \(P_j\) can be entered only via \(P_j\), and \(p_i\) outside T cannot be inside such a part. In §4 it is adjacent to \(q_i\). In §5 it is in the nonprivate component of \(W_i\).
* A meeting with some other \(W_j\) before T requires the exit at \(a_j\) on \(P_j\). Indeed the entrance can only be at the other contact if T has not yet been hit. The initial \(p_i\) itself cannot be an interior site of \(W_j\) in §5 by nonadjacency. In §4, if \(p_i\) is an interior site of \(W_j\), the entrance at \(q_i\) was its other contact and again the exit is at \(a_j\).
* The final backwards portion uses only \(P_j\). If the first hit was an unassigned C site there is no such portion and no meeting with any other \(D_j^+\).

Independently color each index red or black with equal probabilities. Retain red i when its at-most-one other index is black or absent. Some choice retains at least one quarter of the indices. The continuations from the retained \(p_i\) therefore avoid **all** retained \(D_i^+\), including their initial sites \(p_i\), by the above cases.

Delete the retained \(D_i^+\) and take a multisource shortest-path forest toward the surviving C sites, restricted to the paths of the \(p_i\) to their roots. The height is subpower by the continuations. Rooted paths can share tails but the retained two-option prefixes are private, their entries are the first visits to this forest, and the remaining C sites are met only as roots. This proves case 2. The disjoint prefixes and the unit changes do not rely on a simultaneous use of paths along a shared tail.
