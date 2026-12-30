# A simultaneous separator at every incidence with a distant return

30 December 2026 UTC. The [far-prefix tests](far_prefixes.md) were for a specified matching. We now obtain one sparse cut valid at **all** surviving incidences through which a distant return is possible, including arbitrarily many paths sharing a bottleneck. The two linkage systems in this proof are tested separately. They need not be realized as disjoint paths together.

## 1. Common selection in a finite graph

Take a graph G with terminal set A, disjoint subsets X,Y of A and a list of indices e. Each has a terminal \(x_e\in X\), a site \(w_e\notin A\) and a set of sites \(B_e\). Repetitions of all these data are allowed. For the first test G may be replaced by a fixed subgraph J, with only Y used as targets. In particular we will delete \(A-Y\) there. A common selection must satisfy the following conditions.

* The \(x_e\) are different. The \(w_e\) are distinct and admit disjoint links in J to distinct targets of Y.
* For each e select three starts in \(B_e\), all starts distinct over the selection. The entire start set admits disjoint links in G to A. Trivial paths count.

If a maximal common selection has size k, there is a set S of at most \(18k\) vertices so that at every e with \(x_e,w_e\) surviving and with a path in \(J-S\) from \(w_e\) to Y, the linkage number of \(B_e-S\) to \(A-S\) in \(G-S\) is at most two.

Indeed delete the selected \(x_e\)'s. For purposes of the following two cuts work still in the original graphs. Let W be the selected origins \(w_e\), and U the \(3k\) selected starts. Cut \(O(k)\) sites in J to separate Y from **all** sites w such that
\[
                        \lambda_J(W\cup\{w\},Y)=k,
\]
where \(\lambda\) counts vertex-disjoint paths. This costs at most k by vertex Menger, since all such sites, including W itself, together have linkage number k.

For a direct justification, minimize \(|\partial R-W|+|W-R|\) over \(R\subseteq V(J)-Y\). The minimum equals k by the [closed neighborhood expression](three_start_cut.md#normalization), with \(\partial R\) the outside vertex boundary. The function is submodular, so the union of all minimizing R is itself minimizing. Adding w can fail to raise the minimum only if w is in W or the closed neighborhood of some minimizing R. The largest minimizer thus handles all such sites at once. Its boundary and W sites outside it give the advertised cut.

In G apply the [three-start cut](three_start_cut.md#statement) to U, deleting at most \(15k\) further sites. It handles every e with
\[
                         \lambda_G(U\cup B_e,A)\le3k+2 .
\]
For any unselected e not already covered by these two tests or sharing a selected origin, the first linkage can be enlarged by w and the second by three starts of \(B_e\). For the latter, start with the old flow and augment it three times, never giving up a used source arc. This keeps the old \(3k\) prescribed starts and permits independent choices of the new three. If \(x_e\) is also new, this contradicts maximality. The union of these three deletions costs at most \(17k\), proving the claim. Alternatively include the selected \(w_e\)'s explicitly at cost at most \(18k\).

## 2. A universal first cut on the stopping rail

Work in the logical domain of [the stopping placement](far_bare_returns.md). Use the same preliminary deletions including protected sites and the cut leaving every proper A-return bare. As in [far prefixes](far_prefixes.md#1-one-common-choice-of-scales), take
\[
             d=2^{(\log_2 m)^a},\qquad V_j=2^{(\log_2 d)^{10^{-j}}},
                    \quad 0<a<1 .
\]
Include initially up to \(O(m/V_{25})\) other deletions. Take A for the surviving rail sites with the original logical coordinates, deleting all rail edges in the path tests. References to the full ordered A in pricing and in choosing bin positions always use its original undeleted locations.

**Claim.** There is one further deletion making the total deleted set H of size \(O(m/V_{27})\) with both properties below.

* There is no direct surviving chord of span at least d.
* For **every** surviving incidence xw from A to an off-rail w, if some proper return begins with xw and has span at least \(2d\), then the closed neighborhood of w in the residual test graph admits at most two disjoint links to the surviving A sites.

Here and below thresholds can use the integer ceiling of d. First hit direct chords by deleting both ends of a maximal matching, costing \(O(m/V_6)\) by [direct turns](ordered_donor_turns.md). Cover all ordered terminal pairs of separation at least \(2d\) by \(O(\log(2m))\) tests on disjoint sets X,Y, all of whose cross separations are at least d. For instance use bins of d consecutive **original** positions, then \(2d,4d,\ldots\), from the same origin. At one scale the separation is at least twice and less than four times the bin length. The two bin indices then differ by two, three or four. Use residue classes of indices modulo six with cyclic distance at least two, in either order.

In each test use every xw with \(x\in X\) as a candidate e of §1, taking \(B_e=N_G[w]\) and \(J=G-(A-Y)\) in the current test graph G. The first linkage of a common selection yields a matching of proper returns of span at least d, by stopping at first Y hits and prepending the xw edges. The second linkage then witnesses that matching's simultaneous triple count at least the selection size. By [the first rank bound](far_prefixes.md#1-one-common-choice-of-scales), its size is less than \(m/V_{26}\). We do not require the links of the two witnesses to miss one another. The union of the §1 cuts over these tests costs \(O(m\log(2m)/V_{26})=o(m/V_{27})\). A proper return witnessing the premise in the final graph would still witness the first test in the appropriate graph after its own §1 cut. Deletion cannot increase its other linkage number. This proves the claim.

## 3. Removing all variable first prefixes of step one or two

For each incidence satisfying the premise choose a two-site separator of \(N[w]\) from the surviving A in the test graph, allowing either end in the separator. It has precisely the form \(\{x,v\}\) of [the first-site proof §2](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces). In fact the trivial approach from x forces x, and following the far return from the first site after w forces v strictly beyond w. Write U for the component at w after the two deletions. It misses A and its only neighbors outside H are x,v. Every proper return starting xw must pass v. There is a path from v onwards to a far A site with no visit to U after v, allowing the possibility that v itself is that site. Therefore every x,v passage through U is bare and can replace the initial part of this return.

Call the incidence active if two such passages differ in length by one or two. We can enlarge H once, to size \(O(m/V_{37})\), so that **no** surviving incidence leading to a return of span at least \(2d\) has an active chosen prefix.

Use the same bin classes X,Y, restricting to active incidences. Take a maximum family of disjoint proper routes starting at x in X by such an incidence and ending in Y. Its size is the vertex Menger number using x as sources, only their allowed outgoing incidences, and A sites forbidden internally. Indeed use separate layers for sources, the interior and sinks, with both orientations on interior edges, and original site capacities. Allow vertex cuts at X,Y. Each selected route has a corresponding U whose fixed suffix starts at v. All selected U's are disjoint, nonadjacent, and miss every other route, by exactly the argument for a matching in [the rank test §2](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces). For instance another route entering U could not get between distinct other rail tips using only the boundary x,v off H, both on the selected route. Thus the two alternative prefixes of each selected record have the required simultaneous privacy.

Use the split of [far prefixes §2](far_prefixes.md#2-no-adjustable-initial-part) at span \(V_{28}\), price \(V_{36}\). The extra deletions are \(O(m/V_{27})=o(m/V_{28}^2)\). By [the adjustable tail](adjustable_bare_tail.md) and [the short-prefix test](private_prefix_changes.md) each matching costs
\[
                 O(m/V_{36}+nV_{36}^{-\xi}\log^{10}(2n)).
\]
The union of Menger cuts over the bin tests is therefore \(o(m/V_{37})\). Every remaining incidence xw meeting the premise already had a chosen U and v before this enlargement. Its surviving far path still passes v, so v has not been cut. Replace U by its residual component at w. Every x,v passage in it was already a passage in the old U. This justifies retaining the same inactive separator without a recursive test.

## 4. Simultaneous wings at every remote component

Let C be a component off the entire A and H, with its remaining A contacts. If the diameter of those contacts in original rail positions is at least \(4d\), then for **each** contact x and every edge xw into C the preceding conclusions hold. Indeed one of the extreme contacts is at least \(2d\) from x, and a path through C reaches it. The claim persists with the same v on passing to any smaller residual component still having that diameter. A separator with \(v\in A\) is possible only if the component has just the two contacts x,v.

Choose one incidence per contact under consideration. In a C with three or more contacts, regions at different contacts are disjoint and nonadjacent. To see this take \(U_i,U_j\) at \(x_i\ne x_j\). If they intersect, a path from \(x_j\) into the intersection internal to \(U_j\) must pass \(v_i\), hence \(v_i\in U_j\). Similarly \(v_j\in U_i\). Their union then has no neighbor outside H except \(x_i,x_j\), impossible for this connected C. If disjoint but adjacent, the ends of the joining edge would have to be \(v_i,v_j\), giving the same impossibility. A boundary v may still be shared without entering either open region.

In particular select one such incidence per **rail site** that has any. Among the chosen (x,v) pairs a matching of failed folds at the actual H labels has size \(O((1+|H|)\log(2m))\). When C has two contacts and the selected terminals of two records are those contacts, keep only one of those records for this estimate. This loses at most a factor two. For larger C use the disjointness just proved. Every failed fold opens at distinct H names, as in [the individual tests](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces), and for a matching the resulting openings are private off H. Summation of fixed-power projection gives the estimate. The endpoints of a maximal such matching cover all remaining selected failures. **This charges the endpoints, not the number of failed incidences sharing one v.**

This distinction matters when trying to supply a power arm at every site of A. Even when the individual test succeeds, the arm through U can visit v. A common cut and the low-rank condition alone do not give simultaneous disjoint arms through a shared v. The two-contact case also allows a conflict between the two ends. Both require separate treatment in any near-total service argument. The long matching and two-end theorems concern selected disjoint paths, with the additional privacy they supply.

The [controls](check_common_prefix_cut.py) and [receipt](check_common_prefix_cut.txt) test the common-selection separator and small remote-component geometry. These are checks of local logic and do not formally verify the asymptotic inputs.
