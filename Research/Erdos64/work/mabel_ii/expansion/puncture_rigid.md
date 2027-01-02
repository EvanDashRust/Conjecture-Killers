# Isolating a bare return core when no small puncture has a long turn

2 January 2027 UTC. We use the narrow-price test in [the affordable rigid extraction](radial_affordable_rigid.md#1-statement) and its own hypotheses, including the strict physical guards. The alternative [metric reduction](puncture_local.md#2-two-regimes) will be applied in X itself. The purpose is to handle even marked ears of **arbitrary** length or ordinary price.

## 1. Statement

Use a connected genuine two-contact open region U of strict closed order below N, all its open stars full, with an exterior bypass. Suppose the largest proper terminal price is at least \(D\ge n^a\), for fixed \(a>0\), and the prices through D contain no interval of width \(k=n^{o(1)}\). Enlarge k to at least two. Use the simple 2-connected dyadic-free X at \(n\le2N\) with subpower original low count, the [geodesic marking test](radial_geodesic_marks.md#2-a-geodesic-collects-marks) including embedded loss, and the [short marked path and torso tests](shared_rank_three.md#3-only-the-marked-anchors-need-three-disjoint-repairs).

Suppose we are in the second regime of [the puncture comparison](puncture_local.md#2-two-regimes), meaning all surviving pairs originally at subpower X-distance stay at subpower distance under any subpower vertex deletion. Pass to subsequences as needed. Take an exposed rigid occurrence supplied by the extraction, T its genuine 3-connected simple skeleton, e its marker, and \(R=n^{o(1)}\) an upper bound for minimum prices including the real bypass and for a unit pair on each nonbare slot. Mark the nonbare links other than e. Use \(J=\lfloor D/(4R)\rfloor\), reducing J by a fixed factor if needed for the frozen exterior. Every logical route through J links between the ends of e avoiding e has fewer than k marked links.

Then the following hold.

* The entire T has subpower weighted diameter. All connected pairs still have subpower distance after any subpower deletion of vertices and links. **Every** simple path of at most \(J/2\) edges, with arbitrary ends, has fewer than \(6k\) marks. Every individual link other than e has all of its physical prices extendible at a fixed exterior cost \(o(D)\) into the original test, though the prices themselves can exceed the cap.
* At one path, use any simple path P of at most \(J/4\) links in T. Provided \(v=|T|\le D^{2-\delta}\) for some fixed \(\delta>0\), some set Y of at most \(\sqrt v\, n^{o(1)}\) logical vertices containing both ends of e has the following property. In \(T-Y\) every edge on **any** simple path between two different surviving P sites is bare. In fact Y can include the tips of the nonbare links on P. The assertion concerns all paths regardless of their cost.
* **No additional order hypothesis on T is needed for the family version.** For any fixed \(0<\rho<1/2\), one can choose the occurrence with extraction tolerance below \(\rho/8\) and find q disjoint paths, each with \(D^{1-\rho}\) or more sites, on m sites in total. Deleting at most \(m D^{-c}\) sites for a fixed \(c=c(a,\rho)>0\) leaves every path between surviving sites of this family bare. This includes all cross pairs. A collection of bare connected cores retains \((1-o(1))m\) actual rail edges in long portions. The intrinsic diameters and all actual exits are treated in §7. A subpower-size deletion is not asserted in this conclusion.

The high endpoint conclusion of [the clock argument](shared_rank_clock.md) remains separately available. We do not presume this is the same label. The suppressed marker supplies no physical edge in any of the returned bare graphs.

## 2. Protecting small sets

For any \(n^{o(1)}\) sites of T at mutual weighted distances \(n^{o(1)}\), there is a subgraph of cost \(n^{o(1)}\) retaining connectivity of those sites after deletion of any two vertices. Include any prescribed subpower list of edges as well. Indeed for every pair use §3 of [the metric reduction](puncture_local.md#3-fixed-rank-demands-with-no-pairing-specified) for three internally disjoint paths, or just the direct edge on an adjacent pair. The real projection in §4 there applies. The subgraphs can overlap freely as they certify only connectivity of the union. With fewer than four protected sites add enough along an incident connected support of bounded logical length.

First the diameter cannot grow as a fixed positive power. Otherwise take a weighted geodesic and the subpower initial segment in [the marking lemma](radial_geodesic_marks.md#2-a-geodesic-collects-marks), giving a path through at least \(6k\) marked edges on a support of subpower weight. Its starting site can also be taken at an endpoint of e, by the triangle inequality. Protect this path and both ends of e. The next paragraph gives an impossibility. Consequently all distances are subpower, and so are all remaining finite distances after the further deletions by [projection and edge deletion](puncture_local.md#4-projecting-to-a-physical-skeleton).

Here is the common contradiction, also for any simple path of at most \(J/2\) edges with at least \(6k\) marks once the diameter conclusion is known. Protect both ends of \(6k\) of the marked links on the path and the ends of e. Keep e itself, the entire path, and the protecting paths. This costs at most \(J/2+n^{o(1)}<J\) **edges**, since the original path is counted only by edge count. The marked links and e are real edges of T. Remove hanging parts off the protected set and suppress the wrong side at each separating pair, as in [the compact torso proof](shared_rank_three.md#3-only-the-marked-anchors-need-three-disjoint-repairs), preferring real protected edges to parallel replacements. At a separating pair there is a unique side containing the protected sites away from that pair. Both sides contain an actual bypass in the current 2-connected graph. The procedure preserves 2-connectivity and inseparability after two losses by projection. The subpath between the extreme retained marked links projects to a simple path keeping all \(6k\) of them. A suppressed side can be visited only between its two contacts since the path's ends are retained.

Use [the path cover](expander_cut_torso.md#3-an-actual-price-cap-inside-one-block) in this simple 3-connected torso. One cycle has at least \(4(6k)/10>2k\) marked edges. If it uses e, open there. Otherwise join the ends of e by two disjoint paths to different cycle sites, stopping on first visit and allowing trivial paths. These paths do not use e since they use both starts disjointly. Take the arc carrying at least half the selected marks. Lift this **one** route by undoing the suppressions in reverse order, keeping the actual protected edges. It misses e and has at least k marks. It uses at most the total support edge count, a contradiction.

## 3. Visibility

In T take any one link other than e and protect its ends and the marker ends as in §2, retaining both links. In a common 2-connected block of this short union these links are on one simple cycle. Indeed after a one-site loss all remaining protected sites stay connected. Hence all protected sites belong to the same block, and so do the specified edges. Opening at e gives a terminal path through the prescribed link at subpower cost on all **other** links by the price bound R. Lift and use the exterior of the rigid occurrence. This proves individual visibility with one fixed translation for each link. In particular any one open component of such a link with a maximum at least \(D/2\) inherits a k-wide interval denial through \(D/2\). All tests are in ordinary physical graphs, with neither a count of the marker as an adjustment nor a uniform choice of a final color on a merely formal fold.

## 4. Every short marked return

Take P of length at most \(J/4\). Put the two marker ends and the ends of all marked P edges aside, at cost \(O(k)\). A marked ear means a path with two distinct P tips, otherwise off P, using a marked edge and avoiding the set put aside. In any family with disjoint vertices of marked ears of length through t,
\[
               6kt\le J/4,\quad t\ge1
                      \quad\Longrightarrow\quad
                            \#\text{ears}=O(k^3).                \tag{1}
\]
Indeed \(6k\) disjoint closed tip spans would give one simple path with that many marks by replacing the indicated portions, at cost at most \(J/2\) edges. Otherwise fewer than \(6k\) positions hit all spans by the interval rule. At each such position discard any ear tipped there. Across the two sides of that position order the remaining ears by their first tips. If at least \((6k)^2\) remain, choose \(6k\) monotone in their other tips, in one order or the other. Traverse the ears alternately, joining consecutive ones on whichever of the two portions of P has just been reached. Those joins on each side are disjoint by monotonicity. This is one simple path through \(6k\) marked edges of length at most \(J/2\), contrary to §2. This proves (1).

Consequently at **any** such t one can remove just \(O(k^3(t+1))\) sites including the initial set so that all remaining marked ears cost more than t. Indeed remove all vertices on a maximal packing. For this removal alone one can use any subpower t. A subpower bound for all finite distances after this removal does **not** by itself imply that all these distances are at most the chosen t. We use a separate finite cleanup.

## 5. All components at once

For a finite graph of order v and a positive integer r, deletion of at most \(O(v\ln(2v)/r)\) vertices suffices to make every feasible rank-one or rank-two demand in any surviving component cost at most \(C r\ln(2v)\). Disjointness includes ends, trivial paths are permitted and no pairing is prescribed. The stronger version with the small suppressions in [the gate lemma](expander_gate_slabs.md#1-the-cut-alternative) also works for each fixed rank and suppression bound.

Apply that cut lemma repeatedly and continue in **every** remaining component. At a split costing b sites, let C be a child of largest order. At least \(c r b\) sites of the old graph lie outside C by the disjoint paths in the cut lemma. The bound still holds if nothing remains by using its slab witnesses. Charge \(1/(cr)\) to those sites now. Every charged site either disappears or moves to a component of order at most half its previous one, so it pays \(O(\ln(2v))\) times. This proves the cleanup bound. More precisely its cost is also at most
\[
                            O(P_r\ln(2v)),                       \tag{2}
\]
where \(P_r\) is the packing number of paths of order at least r in the original graph. Indeed group the witness paths by the number of earlier nonlargest-child steps to their paying node. Within one class, earlier witnesses miss the largest child and therefore all descendants reached with the same count. Incomparable nodes have disjoint sites.

First remove the maximal short packing of §4, then apply this cleanup with \(r=\lfloor t/(10 C\ln(2v))\rfloor\), using t large compared with \(\ln(2v)\). Let Y contain all deletions. No marked edge remains on a simple path joining two distinct surviving P sites. Otherwise take that edge and the two previous and next P visits, using an endpoint itself where applicable. Its ends admit two disjoint approaches to different surviving P sites in the same component. Take the cheap rank-two family. Its two paths cannot use the specified edge since its ends are the two starts. Trim each to first P contact. The resulting marked ear has length at most t, impossible already before cleanup. If one end was a P site the corresponding approach is trivial. If both were, a marked P edge was put aside and a marked chord already contradicts §4.

In particular the cost is
\[
              |Y|\ll k^3(t+1)+\min(v/r,P_r)\ln(2v).              \tag{3}
\]
Take \(t=\lceil\sqrt v\rceil\) for \(v\le D^{2-\delta}\) and the polynomial-length path under consideration. This satisfies (1) and gives the stated bound. At small v with \(t=O(\ln(2v))\) use the trivial removal of all v sites.

## 6. Choose the path count at the same time as the two lengths

Fix \(0<\rho<1/2\) and use the affordable rigid extraction at a fixed tolerance smaller than \(\rho/8\). This ensures a path of order at least \(D^{1-\rho/4}\). The following argument uses \(|T|\le n\le D^{1/a}\) but **no smaller volume bound**.

Write \(A(t)\) for the maximum number of vertex-disjoint paths of order at least t in T. Divide \([1-\rho,1-\rho/2]\) into \(s=\lceil 16/a\rceil\) equal intervals of length \(\Delta=\rho/(2s)\). At some successive endpoints \(\lambda,\theta=\lambda+\Delta\),
\[
            A(\lceil D^\lambda\rceil)
                          \le D^{1/8} A(\lceil D^\theta\rceil).  \tag{4}
\]
Otherwise multiply the ratios, obtaining more than \(D^{1/a}\) since the final count is at least one. Take \(q=A(\lceil D^\theta\rceil)\) disjoint paths, trimming each to \(l=\lceil D^\theta\rceil\) vertices. Set \(m=ql\), \(r=\lceil D^\lambda\rceil\), and
\[
                          t=\lceil 10 C r\ln(2n)\rceil
\]
with the cleanup coefficient of §5. We have \(t/l\le D^{-\Delta+o(1)}\) and \(6k(l+t)=o(J)\). Mark as initial deletions the two marker ends and all endpoints of marked edges on these paths, \(O(qk)\) sites by §2.

Use ears with any two different tips in the union of these rails and interiors missing **all** the rails. We claim that every disjoint packing of marked ears through t avoiding the initial sites has size \(O(q k^3)\). Those with tips on one rail cost this much by (1) separately at each rail. For cross ears form a graph on the q rail names. Fewer than \((6k)^2\) disjoint ears use any given pair of rails. Otherwise choose \(6k\) monotone in their two tip orders and traverse them alternately, as in §4. Furthermore the underlying simple graph has fewer than \(6kq\) edges. Otherwise successively prune degrees below \(6k\). A nonempty remainder has a simple path of at least \(6k\) edges, by taking a longest path. For its first \(6k\) steps choose one ear apiece and on each internal rail join successive tips by their rail subpath. This is **one simple path**, since the rail names are different, the ears have disjoint supports, and they do not use any rail internally. Both constructions cost at most \(6k(l+t)\) edges and have at least \(6k\) marks, contrary to §2. This proves the claim.

Remove the vertices of a maximal such packing. After this removal run the cleanup on every component at r. The surviving graph has no marked return at all between different surviving rail sites, by the rank-two test of §5 applied to their union. Let Y be the total deletion. By (2) and (4),
\[
 \begin{split}
               |Y|&\ll q k^3(t+1)+A(r)\ln(2n),\\
             |Y|/m&\le D^{-\Delta+o(1)}
                          + D^{1/8-\theta+o(1)} .
 \end{split}                                                     \tag{5}
\]
In particular we may take \(c=\Delta/2\). This pays the cumulative deletion over all components and includes every losing mark, irrespective of its degree. The scale selection is why (3) no longer needs to be small relative to just **one** path.

## 7. The genuine bare part

Work in \(T-Y\) with T now still denoting the logical skeleton. Take the return core on all surviving rail sites, including them even when isolated. Use [the core property](return_volume.md#2-the-entrance-set-and-its-return-core), which is purely graph theoretic here. The induced core is bare by §5. Off it each adjacent component has exactly one joint. Any simple path in \(T-Y\) between two core sites stays in the core. It follows from the last cleanup that in each connected core piece all intrinsic distances are at most \(Cr\ln(2n)\) in actual edges. This latter assertion uses the cleanup in T, not a diameter assumption after deleting the potentially larger Y.

The old paths retain at least \(m-q-2|Y|\) edges in at most \(q+|Y|\) pieces. Losing all pieces below \(D^{c/2}\) sites still costs \(o(m)\). In particular these are long actual paths in the bare induced graph. At the one-path estimate of §5 with a path of length \(D^{1-o(1)}\) and \(v\le D^{2-\delta}\), the longest recovered piece has at least \(D^{1-o(1)}/\sqrt v\) edges by the same count.

Write C for the entire bare core with all its components and mark every C site incident with a logical edge leaving C in T. All unmarked sites are full in C and each nonempty set off the marks with at least three logical sites in its complement has at least three neighbors there, by 3-connectivity in T. Thus [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) gives at least a fixed positive fraction of \(|C|\) marked sites. We may pad with three marks if necessary. Every C site is genuine, and each retained edge is an actual unit edge. This use of the bound is below the original strict cutoff.

At each of those marked sites choose either a slot to Y or, if there is no such slot, a component of \(T-(Y\cup C)\) attached at that site. The latter has contacts to at least two different Y sites since a separation through that joint and just one other site is prohibited in T. Keep its whole physical expansion including the slots from the joint and to Y, with no edges between the contacts. This gives a connected open part, disjoint from those at other joints, with all open stars full. There are no marker ends in the open part. The true comparison on the individual fold identifying its Y contacts has strict order. Failures give power-length paths between actual Y labels, two for a duplicate, as in [the fold count](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests). They use disjoint interiors across different chosen joints, so at most \(O(|Y|\ln(2n))=o(m)\) choices fail. Selecting one failure at each possible joint gives the same bound on exceptional joints even before choosing which branch to use. In a successful comparison the joint and folded site each have at most two incidences. Therefore **exactly two** logical exit slots to different Y names occur and each uses one incidence at its last site.

Every selected branch admits an approach from its joint to either label through \(O(R(1+r\ln(2n)))\) actual edges, by shortest paths to its penultimate logical site in \(T-Y\), and then the last link. Such a shortest path from its joint stays in the branch after leaving the joint. A direct slot has price through R at minimum. These are approaches with no C interior. There are \(\Omega(|C|)\) different starts in total. In particular some actual label has \(\gtrsim |C|/|Y|\) such starts. They need not be on a single surviving rail. The projection statement at a branch is separate from any claim about how many prices on the two labels are the same.

[Checks](puncture_rigid_check.py) and [receipt](puncture_rigid_check.txt) test the ordered joins, the packing scale, and the component charge. The proof still allows many large true prices on the remaining attachments. It does not establish that the uncovered bare part has almost all stars intact **within** that part.
