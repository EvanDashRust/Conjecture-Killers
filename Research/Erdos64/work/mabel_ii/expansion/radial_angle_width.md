# Charging an entire low-width obstruction to one physical turn

2 January 2027 UTC. The [cubic-neighbor bound](radial_degree_width.md) singles out a large individual star. A stronger structural test uses **one shortest turn and the stars along it together**. The new input is [the additive repair of a whole forest](radial_forest_damage.md). It avoids spending the damage at a hub once per additional bypass.

## 1. Result

Use X, U, D and all assumptions of [the polynomial width test](radial_degree_width.md#1-the-result), with [joint repair at actual losses](radial_forest_damage.md#1-result) at subpower or sufficiently small fixed power cost. For \(u\in U\), let
\[
                L_u=|\{w\in U\cap N_X(u):\deg_X w=3\}|.
\]
For vertices outside U put \(L_u=0\). For \(b\in U\) and two different neighbors of b let Q be **any geodesic in \(X-b\)** between them.

For any fixed \(0<\xi<1/4\), a denial of an integer interval of width \(D^\kappa\) among the proper prices through D, at sufficiently small fixed \(\kappa=\kappa(a,\xi)>0\), forces at least one of these outcomes at large order.

1. Some \(L_u\ge D^{1-\xi}\).
2. There exists one such \(b,Q\), with \(d=|E(Q)|\), such that
\[
            D^{\xi/2}\le d\ll D^{1-\xi},\qquad
               L_b\gtrsim d,\qquad
                       \boxed{\sum_{u\in V(Q)}L_u
                                       \ \ge\ D^{1-\xi/2}.}     \tag{1}
\]
   In particular Q sees at least \(D^{1-\xi/2}/3\) different true cubic sites of U, by their actual degrees. The poles of U need not be low in X.

For example, if every fixed positive width exponent fails along a sequence, an individual star or a single such turn carries \(D^{1-o(1)}\) different cubic neighbors. Here one can count the union of the neighbors of b and the sites on Q. The second alternative is only needed when the first is absent. There is no assumption that ambient geodesics through a deleted pole stay inside U.

## 2. The actual host and the size of the compact part

Take \(\epsilon=\xi/8\), \(J=\lceil5/a\rceil+2\) and
\[
               0<\kappa<\min\{\epsilon/(8(J+1)),\xi/100\}.
\]
Use \(k=\lceil D^\kappa\rceil\). Assume no such interval and \(L_u<D^{1-\xi}\) throughout. Take the [same exposed rigid occurrence and its host G](radial_degree_width.md#2-a-cheap-rigid-opening-at-this-larger-k), including a shortest true exterior bypass, \(s=D^{o(1)}\) and terminal mark budget \(V=D^{1-o(1)}\). All numerical tests below are at this actual host or its genuine subgraphs. The old assumption \(L_u\le D^\lambda\), \(\lambda<1/2\), was not needed for that exposure step. The descent inequalities use only \((2J+1)\kappa<\epsilon/2\).

The small diameter alternative on its P is impossible. Indeed [the low-count test there](radial_degree_width.md#4-both-diameter-possibilities) uses at most \(D^{4\kappa+o(1)}\) deletions, making \(\Omega(D^{1-\epsilon})\) actual sites low. But the charge (3) there gives at most
\[
                       D^{\max(1-\xi+4\kappa,8\kappa)+o(1)}
                                          =o(D^{1-\epsilon}).
\]
Thus we have its compact connected logical part F with \(Z\le D^{\kappa+o(1)}\) edges which **cannot** be made inseparable on its surviving sites after two arbitrary losses by a subgraph retaining F with \(o(V)\) edges. In context this means that any construction at that cost contradicts the torso path test. Its original diameter in G at link minima is at most \(sZ\). True weighted distances on the logical T and physical distances in G agree on surviving logical sites when deleting logical vertices.

For a G site w put \(l_w\) equal to its number of cubic neighbors inside G. The G-low count is \(O(s+1)\). A site strictly inside the occurrence has \(l_w\le L_w+2\), since every nonpole there has its full X star. The two poles have G degree three, and interior sites of the bypass have G degree two. At any two deletions in G the remaining low count is therefore \(O(D^{1-\xi}+s)\), by square exclusion at the two deleted sites. The [additive distance bound](radial_distance_damage.md#1-result) reconnects any two surviving F sites in T after such a logical deletion at price \(O(D^{1-\xi})\).

As in [the elementary repair](radial_degree_width.md#3-a-direct-small-repair), for every pair of old sites deleted in F, join its remaining components by such paths. The total cost is \(O(Z^2 D^{1-\xi})=o(V)\). For a single old deletion b, choose one logical neighbor of b in each component of \(F-b\) and connect these representatives in a star. Across all b there are \(O(Z)\) requested pairs. We must keep each connected after **one further deletion off F**. Each first path between two such representatives u,w is chosen as a shortest weighted path J' in \(T-b\). Its lift in \(G-b\) has length
\[
                           d_0\ll sZ+l_b+D^{o(1)}               \tag{2}
\]
by the one-deletion count. If b is a pole this is \(D^{\kappa+o(1)}\) at most. Throughout, subpower factors can use sufficiently small fixed power inputs instead.

## 3. One old turn and its actual geodesic

If b is an interior site, take the first physical neighbor along each of the minimum lifts of bu,bw. Extend the chosen lift of J' to these sites along the remainders of the two links, in total at most \(2s\). The resulting path Q is geodesic in **\(X-b\)**. In detail, the first neighbors are different, and the two link interiors miss the rest of the chosen path. To leave either link from that first neighbor off b one must reach its other logical end, at the minimum price of that remaining portion. A possible exterior excursion between the poles of the occurrence can always be represented at its least price, the real marker weight, since b is internal. Thus the weighted geodesic J' pays exactly the remaining distance in X. This reasoning is used only at an interior b.

If the second alternative in §1 is absent, each requested pair obeys
\[
                 \sum_{u'\in V(J')} l_{u'}=O(D^{1-\xi/2}).       \tag{3}
\]
Indeed when \(d_0\le D^{\xi/2}\) this follows just by counting sites. This includes every old pole b. Otherwise Q as above has \(d\ge d_0>D^{\xi/2}\) and \(d\ll D^{1-\xi}\) by (2). The lower bound \(L_b\gtrsim d\) follows there as well. Therefore its sum in (1) is below threshold, and replacing \(L\) by l at logical sites costs only \(O(1+d)\) on this route.

## 4. Cover the turn without paying for the first deletion again

Delete in G the set \(Y=\{b\}\cup V(J')\), using only the logical J' sites. Its cardinality is at most \(d_0+2\). The actual number of remaining low sites satisfies
\[
                         z_{G-Y}\ll D^{1-\xi/2}.                \tag{4}
\]
Pay (3), \(l_b\), and the original low count for those formerly of degree at most three. Every other new low site needs two neighbors in Y. Pairs including b cost at most \(d_0+1\) such sites by square exclusion. A pair on J' with a surviving common neighbor has separation at most **two steps on its physical lift** by geodesicity in \(G-b\). Thus only \(O(d_0+1)\) pairs need be charged there as well. There is no squared cardinality cost in (4).

Use the [minimum total bypass cover](radial_private_bypass.md#3-a-minimum-cover-and-distances-between-its-middle-portions) in \(T-b\) on J'. It covers every internal J' vertex strictly between the tips of some ear, since T is 3-connected. There are at most \(d_0\) members. Each is weighted at true minima. Recall the two metric facts for these actual lifts. Each interior portion is geodesic in \(G-Y\), and middle thirds of different members have distance at least one third the sum of their lengths in the same deletion. Otherwise one cheaper bypass joining their outer tips replaces both, by using a connecting walk, simplifying and projecting to T. Also, by [compact original height](radial_private_bypass.md#4-all-the-long-costs-are-in-compact-original-neighborhoods), every point of all the lifts is within \(O(sZ+D^{o(1)})\) in G of F at its minima. Indeed J' is a shortest path at one compact deletion, and the bypasses are shortest between their fixed Y tips with open parts off Y. The required protected scale with bounded-by-s original damage in G is subpower.

For each lifted member of length \(l\ge40\) request a connection between two of its middle-third sites at mutual distance at least \(l/5\) in the deletion. Around its first site take radius \(\lfloor l/10\rfloor\). These balls are disjoint for all members and the requested endpoints remain connected after deletion. In G before deletion a support of cost at most \(d_0 D^{\kappa+o(1)}\) suffices by the compact height bound. By [additive joint repair](radial_forest_damage.md#1-result), a single support in \(G-Y\) connects them all using at most
\[
                d_0 D^{\kappa+o(1)}
                      +O(z_{G-Y})+(d_0+2)D^{o(1)}
                                 \ll D^{1-\xi/2}
\]
edges, using (2) and (4). Each ball needs a private connection out to its boundary, costing at least a fixed fraction of l. This bounds the summed bypass lengths by \(O(D^{1-\xi/2})\), counting the short members directly by \(40d_0\).

Keep J' and the selected bypasses in T, separately for each of the \(O(Z)\) requests. They give the desired connection after any further loss off F, by routing past a removed internal J' site on the corresponding bypass. Together with the two-old-site repairs this costs
\[
                  O(ZD^{1-\xi/2}+Z^2D^{1-\xi})=o(V).
\]
This contradicts §2. The alternatives of §1 follow.

[The bypass controls](radial_private_bypass_check.py) and [receipt](radial_private_bypass_check.txt) check the physical separation of middle portions. [The two-forest checks](radial_forest_damage_check.py) and [receipt](radial_forest_damage_check.txt) verify independent finite steps of the simultaneous payment.
