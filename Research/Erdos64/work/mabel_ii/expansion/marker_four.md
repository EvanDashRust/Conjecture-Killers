# Four designated links with the marker in a strict ordinary opening

2 January 2027 UTC. The [topological three-link result](anchored_three_cover.md) is sharp for its hypotheses. The additional order comparison on an actual rigid opening changes that endpoint. The new step is to remove the entire common label set after pruning its rare names, then test a failed two-path connection in the **original uncontracted graph**. No power is assumed at a fixed end of an arm.

## 1. Statement and graph hypotheses

Let T be a finite simple 3-connected graph with an edge \(e=ab\) whose ends are trivalent. Suppose the graph \(G=T-e\) satisfies

> Every nonempty subgraph on at least two vertices has **at least two** vertices of degree at most two in that subgraph.                                                          (H)

Then for every set F of edges off e there is either a simple cycle through e and at least four F edges, or an absolute number of vertices covering F. We may use
\[
 \begin{gathered}
 h=15,\quad j=3+h(2h(h^2+1)+3),\qquad K=2\cdot10^5(j+1)^7,\\
             \boxed{\quad \tau(F)\le
                      [K(5j+21)^2]^{16} .\quad}                 \tag{1}
 \end{gathered}
\]
Here \(\tau\) is minimum vertex-cover size of the designated edges. The bound is deliberately loose.

Hypothesis (H) holds on every strict ordinary rigid opening. Indeed keep **all** the genuine private expansions of the edges of a putative offending subgraph. Distinct incident slots supply distinct first physical neighbors. All open sites of the expansions are full, and at most one original anchor may be low. An isolated anchor can be deleted and a sole leaf pruned, respectively leaving a graph of full degrees or at most one bivalent. Nonemptiness follows since there was an anchor of degree at least three. A smaller one-defect witness is impossible at the strict order. This tests the actual graph of the opening, without e. The argument never requires a comparison on the completion. In particular (H) implies 2-degeneracy, and \(c(T-Z)\le2|Z|+2\) for nonempty Z as in [the component bound](expander_half_layer.md#1-result). The latter uses that the only potential low vertices of G are a,b.

Suppose now every cycle through e contains at most three F edges. Every other simple cycle has at most six by two approaches from the ends of e, using either of the two arcs. By Locke's ten-cycle cover every simple path contains at most 15 F edges. Apply [the arbitrary-ratio reduction](marked_cost_only.md#1-statement) at \(h=15\) with \(S_0\) containing a,b and one other site. It remains to prove that each family there has size at most \(5j+20\). The proof below works at an arbitrary cut S with \(a,b\in S,\ |S|\le j\); we need only the stated exits, not a bound on all paths for this local step.

## 2. The two approaches

Suppose there are more than \(5j+20\) connected open parts \(U_i\) with their different gates \(u_i\) off S and fixed labels y,z in S, as in the reduction. Each part has no exit outside S except its gate. It has two prescribed proper turns, from the gate to y and to z, both through its indicated F edge. The parts are disjoint and nonadjacent and avoid all gates. They may have other S neighbors.

While any site in S sees between one and three remaining open parts, discard **all** the parts it sees. This costs at most \(3j\) parts, since the selected label becomes and stays unused. Call the surviving union of **exterior names in S** D, so \(|D|\le j\). Every element of D sees at least four remaining parts by different edges. In particular D contains neither a nor b. It contains both y and z, and the number m of remaining gates exceeds \(2j+20\).

In \(G-D\) take the two starts a,b and all the remaining gates as targets. There are two disjoint paths from the starts to different targets. Otherwise a set Q of at most one site, possibly a start or target, separates all surviving starts from all surviving gates by vertex Menger. In \(G-(D\cup Q)\) let W be the union of the components with a surviving gate. It avoids both marker poles. At most one of the remaining gate-and-part pairs can meet Q. Every other such part is wholly in W, since it is connected and sees its gate. Thus each D site still has at least three neighbors in W.

Restore W with all its G edges and incidences to D and Q, keeping all D sites and the Q site if needed. Every site of W has its entire G star of degree at least three, and every D site is full by the preceding count. The only possible low site is the site of Q. This contradicts (H). This argument also covers a disconnected graph after the label deletion, even when no two gates are in a common block there.

Stop the two paths on their first gates. They therefore have no earlier gate. They miss **every** retained open part, since after removing D its only exit is its own gate. Call them \(P_a,P_b\). Do not demand a pairing of the two destinations.

## 3. Two more gates disjoint from both approaches

There are two disjoint approaches as above and also a path between two more gates disjoint from both approaches and D and missing every retained open part. A change of one approach is permitted.

To prove this, remove D, the retained open parts, and the two approach paths. If two unused gates lie in one component, take the path there. Otherwise the \(m-2\) unused gates occupy different components. Some two of these components have **different** neighbors on the same approach path.

Here are details of the latter claim. Suppose for contradiction that no such choice exists. For a given approach, if at least two of the components see it, all their neighbors on it must be one common vertex. If only one component sees the approach, set that component aside. At most two components are set aside and at most two common vertices recorded. Deleting just D and the recorded vertices from T still leaves every other unused-gate component separate. All its possible exits to the two paths are deleted. Restoring the open parts gives no extra connection since each has only its one gate outside D. Restoring e between the two starts cannot disturb this separation. The component count thus gives
\[
                         m-4\le2(j+2)+2 ,
\]
contrary to \(m>2j+20\).

Choose the two components with distinct neighbors on one approach, ordering those neighbors from its start. Turn at the earlier neighbor to the unused gate in the first component. From the unused gate of the second component reach the later neighbor, then follow the old suffix to its former end gate. If the later neighbor is itself that end the suffix is trivial. This leaves the new approach and extra path disjoint. Their open portions inside the two components miss the other path and all retained parts. Even a turn at the start itself works.

Suppose the new approaches end at \(u_1,u_2\) and the spare path joins \(u_3,u_4\). Concatenate
\[
       a \ \leadsto\ u_1\ \xrightarrow{U_1}\ y\
       \xrightarrow{U_3}\ u_3\ \leadsto\ u_4\
       \xrightarrow{U_4}\ z\ \xrightarrow{U_2}\ u_2\
       \leadsto\ b.
\]
Only the four marked turns meet the two labels. They use their own private interiors and avoid every other S label. The other paths may visit names of \(S-D\), but cannot meet y,z or the four open parts. All prescribed endpoints are different and all pieces meet only at the displayed successive contacts. This is a simple path off e carrying at least four distinct marks. Restoring e contradicts the denial. Hence (1) follows from the reduction.

## 4. Consequences in an actual opening

Give the real slots their actual maximum through prices \(p_f\). With p the opening's terminal maximum,
\[
            \boxed{\quad
               \{ f:p_f>p/4\}\ \text{is covered by at most }
                        [K(5j+21)^2]^{16}\ \text{vertices}.\quad}
\]
Indeed four such links on an e-cycle would give, on opening at e, a true terminal path with all four maxima independently chosen, longer than p. The constant is independent of all prices, orders and degrees. For an arbitrary designated set with larger matching than this bound, one gets four independent **whole slots** on one real terminal route. The conclusion itself does not require comparable prices. A claim of a physical cycle also needs an actual closing path with the proper privacy. A virtual marker is not one.

The [sharp topological family](anchored_three_cover.md#8-three-is-the-largest-universal-demand-here) fails (H). In its opened graph omit triangle zero, retaining the entire ring, the two hubs and all other triangles. All sites are full except possibly the ring site \(v_0\), and both hubs still have degree at least three. This is precisely a comparison that the weaker topological hypotheses did not license. Thus the stronger marker theorem does not conflict with that example.

The number of marked incidences at a covering site is still uncontrolled independently of price. This issue remains even if all the covering sites are distinct high vertices. The result does not rule out the concentration alternative of [the volume reduction](fork_rank.md) at smaller ratios or at a shared center.

[Controls](marker_four_check.py) and [receipt](marker_four_check.txt) check the low-site comparison, pruning, loss of contact ranks and actual four-turn splices.

## 5. Four is sharp under (H) alone

Use that same ring of m triangles with attachments \(v_i a_i, x b_i,y c_i\) and triangle vertices \(a_i,b_i,c_i\), this time taking **a ring edge** as the marker, say \(v_{m-1}v_0\). Mark **all** the edges \(b_i c_i\). The previous proof of 3-connectivity is unchanged. The ends of the marker are trivalent.

To check (H), suppose there is a subgraph of order at least two with at most one deficient vertex q, choosing any one retained vertex as q in the case of none. Every retained vertex outside \(\{q,x,y\}\) must have all its original neighbors and cannot be either marker endpoint. This uses that all nonhubs were trivalent before the marker was removed. On the nonhubs alone the graph off the marker is a spine from \(v_0\) to \(v_{m-1}\) with each triangle hanging at its single spine neighbor.

If q is not on the spine, all spine sites are excluded by propagation toward a marker end, without passing q. If q is on the spine, every other site of the spine is excluded by propagation toward the end on its own side. Every remaining triangle not at or containing q is also excluded, by propagation to its missing spine site. Consequently at most one triangle and at most its one spine site can remain among the nonhubs. Any retained hub would now have degree at most one. If q is a hub there are no nonhubs left and the two hubs alone do not work. Otherwise both hubs must be absent and a triangle with a possible pendant spine site cannot have two or more vertices with at most one low. Indeed it has at most one site of degree three, and an order-two subgraph has both degrees at most one. This proves (H).

A cycle through the new marker can still use at most four marked triangles since each needs at least one of the four available hub incidences. A route realizing four starts at \(v_0\), uses triangles zero and one through x to \(v_1\), goes to \(v_2\), uses triangles two and three through y to \(v_3\) and continues along the spine to the other marker end. In each triangle take its marked edge. Thus the matching can be arbitrarily large without five marks on one marker cycle even with (H). Giving every mark a formal weight \(M\gg m\) and all other edges weight one makes the ratio tend to one quarter from below. This example is not a counterexample to the conjecture and does not meet all physical slot tests.

## 6. A separation of the marked neighbors at any two centers

There is a further exact restriction. Keep (H) and the denial of a marker cycle through four marks. Fix any distinct \(x,y\notin\{a,b\}\). Define
\[
       A=N_F(x)-\{y\},\qquad B=N_F(y)-\{x\},\qquad
                            J=G-\{x,y\}.
\]
Then in J **at most two vertex-disjoint paths** join A to B, counting one-site paths in their intersection. In particular there is a set of at most two vertices meeting every such path, including the option to pay its endpoints. Thus any two of the large centers in (1) present a separator of order at most four including the centers themselves. When both marked degrees are at least four there are surviving marked neighbors of both sides off the separator.

Suppose instead that we have three disjoint A,B paths. There are disjoint paths from a,b to different sites of their union in J, allowing trivial approaches. Otherwise a single deletion or none cuts off all surviving starts from that union. Take the components containing surviving sites of the union, and restore x,y and the deleted site, if any, taking the **induced subgraph of G** there. Every vertex except possibly the deleted site has degree at least three. Indeed each of x and y has three different true neighbors from the three paths. A neighbor that is the deleted site itself counts too because we have restored it, even if its path was a singleton. Neither marker pole occurs in the surviving components, and each such component keeps its full G incidences. This is the same (H) contradiction as §2.

Stop both approaches on first hitting the union. If they hit different paths, extend the first to its A end and the second to its B end. If they hit the **same** path, extend the earlier hit toward its A end and the later one toward its B end in that orientation. The extensions are disjoint and use at most two paths. From the reached A site use its marked edge to x. Use an untouched path with the two indicated marked incidences as an x,y passage, then the fourth marked edge from y to the reached B site and reverse the other approach. This is a genuine marker-free terminal route. Since the approaches have different first hits, the construction also works with singleton intersections, with no duplicated endpoint or opposite use of the same marked edge.

More generally, suppose \(P_1,P_2,P_3\) are any disjoint paths in J joining x-neighbors to y-neighbors by actual incident links of prices at least \(r_i,s_i\), respectively, oriented as above. Write
\(r=\min_i r_i,\ s=\min_i s_i\).
Use (H) exactly as before. The untouched middle path could have either of several indices, but every resulting passage costs at least \(2r+2s\). Thus in any strict physical opening, for **arbitrary two prices** with \(2r+2s>p\), the r-neighbors of x and s-neighbors of y have the same two-site separation in J. This is an unweighted cut conclusion on the logical graph obtained from a weighted through test. Above a common \(p/4\) threshold a single set of at most two sites serves the entire pair of stars.

### A center cut can genuinely be necessary

The two marked degrees alone, however large, do not force four under (H). Take a ring \(v_0,\ldots,v_{m-1}\) with \(m\ge6\) and marker \(v_0v_{m-1}\). Take two extra vertices x,y and a path on \(w_1,\ldots,w_k\), \(k\ge4\). Add
\[
        xv_0,\quad v_1w_1,\quad w_ky,\quad
        xw_i\ (1\le i\le k),\qquad yv_j\ (2\le j<m).
\]
Mark only the last two lists. These are two arbitrarily large stars.

This is 3-connected. If x,y both survive, two losses on the ring leave both hubs joined through the w path and each surviving ring piece has an attachment to a hub or to the w path. With at most one loss on the ring, the ring remainder is connected. The only issue for the connection of x to that remainder would be the loss of \(v_0\). Even with one further loss at least one of \(w_1,w_k\) still provides the connection via \(v_1\) or y. Each surviving w has x. With x lost and y surviving there is one further possible deletion. A break of the w path leaves both parts attached by their respective ends, while losing one ring site leaves the w path attached at least to y. With y lost and x surviving, the w sites all have x, and if \(v_0\) is lost the whole w path reaches \(v_1\). Losing both hubs leaves a connected graph.

For (H), suppose all but one site q of a nonempty subgraph are full, with at least two sites. As before every retained nonhub other than q propagates its neighbors, so no spine site other than q can be retained. If \(q\ne v_1\), the missing \(v_1\) forces removal of the w path up to q if present there. Also y cannot be full with at most one spine neighbor and one possible w neighbor. If y itself is q, no spine or w site can survive. Otherwise y is absent and removal proceeds backwards from the other end of the w path up to q. No full hub remains possible. If \(q=v_1\), y is again absent and the w path cannot survive. Hence (H) holds.

An opened marker route using four marks would have to enter and leave x through the w path and use two ring incidences at y. This precludes both \(xv_0\) and \(w_k y\), so the w path and x would have just one usable exit at \(v_1\), impossible. The separator after removing x,y can indeed be the single gate \(v_1\). This is a topological control. Dyadic avoidance is not asserted.

## 7. A single active center per remaining region

Under the denial put \(C_0=[K(5j+21)^2]^{16}\) and take the covering sites of (1), adjoining a,b. For each pair of nonmarker sites of this cover use the two-site separator of §6. Put the cover and all these separators into R. Then
\[
                     |R|\le C_0+2+2\binom{C_0}{2}.
\]
No component of \(T-R\) contains marked neighbors outside R of two different nonmarker centers in the cover. No marked edge is internal to such a component, and a site of R added only as a separating site cannot have a marked neighbor outside R by the cover property. The marker ends together account for at most four additional marks. Thus apart from at most \(4+\binom{|R|}{2}\) edges, the marks split into at most \(2|R|+2\) lists, each with **one common center** and all other ends in a **single connected** remaining component. This is one simultaneous cut, not a different choice of the paid set for each remaining component.

Take a nonempty subset of the components after this cut. In the strict rigid case keep all the true physical slots incident to that subset, with all actual contacts in R. All open stars are full and the comparison is strict. Thus at least two distinct names in R receive either one or two physical incidences in that entire test. Otherwise there would be at most one low site, pruning it if necessary. A receiving center paying for at least three marked slots in the selected components cannot be either of those names. This conclusion holds for every subcollection, even if the centers and the remaining labels repeat.

In particular a putative unbounded top layer above one quarter must have a subfamily of linear size at one actual center in one such component. Paths between the outer ends exist in that component, so any two of the listed slots can be taken simultaneously on a marker-free simple physical cycle. The price of the connecting path is still a real cost. There is no upper bound here independent of p on the length or the number of these connecting paths.
