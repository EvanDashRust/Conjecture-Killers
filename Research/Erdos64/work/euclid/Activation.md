# A private unit interval in each fixed relative price band

2 January 2027 UTC. This is a proposed proof under explicit metric and position-graph hypotheses. The application at a minimum uses Mabel's local and rank inputs. The claim gives every **fixed** number of independent unit changes. It does not locate a prescribed integer inside the resulting interval.

The proof builds on [ActiveExit](ActiveExit.md), Mabel's quantitative endpoint construction and the spanning assignment in [LogMesh §6](LogMesh.md#6-one-actual-path). Two differences from a bounded-cover argument matter here. First a comparison of two consecutive capacitated matchings makes the extra similarly sized coordinates sparse enough for simultaneous selection. Second the final turn can be an ordinary exit. In that case two nearby adjustable rungs convert it into a true occurrence of the network.

## 1. Hypotheses and conclusion

Fix \(k\ge1,\ 0<\eta<1/4\). In a sequence of the three tests of [ActiveExit §1](ActiveExit.md#1-physical-setup) let P have price \(m\to\infty\). Include every true ordinary incidence in the two-contact test. Write \(T=m^{o(1)}\) for an ambient geodesic bound, and \(100T\le R=m^{o(1)}\) for an integer offer bound. The active offers are as defined there. A traversal carrying k changes is a simple path with k independent binary choices, each increasing the edge length by one, inside a private network bounded in order by a constant depending on k. All its indicated paths have the prescribed ends and are legal.

For \(Z\) a set off P of at most \(m^{1/2}\) working sites, let J be the graph on P sites with the P edges and every permitted ordinary P link through price R missing Z. Let M consist of both ends and the sites incident to active offers whose full open supports avoid Z. Require the following under the denial of the claimed conclusion.

> For every fixed \(\sigma>0\) there are a positive real c and an integer \(K_0\) such that from **any** \(\sigma m\) or more P sites there are at least cm pairwise vertex-disjoint J paths, each of at most \(K_0\) steps, to M. Trivial paths count. This is uniform in Z for large m.

For example the sparse-loss inequality for \(I\subseteq V(P)-M\),
\[
                        |I|\le A\big(o(m)+|\partial_J I|\big)
\]
with fixed A and uniform error suffices. A vertex cut meeting all paths leaves a reachable set with boundary in the cut, so Menger with deletable endpoints gives a linear number. The total number of positions used is at most \(m+1\), giving the length bound after a constant loss. The paths in J need no simultaneous realization.

**Claim.** For large m there is a permitted path carrying k changes with **all** prices in \([m-\eta m,m+\eta m]\).

Assume the contrary along the sequence. Use \(d=\eta m/100,\ \rho=\eta/10^6\). Fix c and \(K_0\) for \(\sigma=\rho/2\), reducing c below \(\rho/10\) if needed. Put \(K=K_0+1\), allowing one extra step. Fix an integer \(C>100/c\). The matching capacities below use C. All these choices precede any scales.

## 2. Scales and the working interval

Put \(p=(K+2)^2+1,\ F=100(K+4)^3\). Take a fixed integer \(a>100/c\), and positive fixed exponents
\[
            e_1<\cdots<e_{a+1}<1/50,\qquad
               e_{j+1}>10^8 F^{p+1}e_j .
\]
This is a finite list selected backwards. The subpower assumption is used after the list has been fixed. Use \(h_0=\lceil m^{1-e_1/2}\rceil\). If necessary there is an active link to start the selection. Indeed the position hypothesis at \(Z=\varnothing\) gives more than two terminal sites.

Call an active link crossed if some ordinary link of price at most \(10R\) interlaces it with both tips farther than \(h_0\) from both of its tips. If any active link is uncrossed choose one of least span, writing its interval as \([u,v]\). Otherwise take \([u,v]=[0,m]\). In both cases \(v-u>\eta m\). Work on
\[
       D_*=[\max(0,u-h_0),\min(m,v+h_0)],\qquad
       D^\circ=(u+h_0,v-h_0).
\]
Every ordinary link through \(10R\) with a tip in \(D^\circ\) has its other tip in \(D_*\), by the crossing definition. Every active link with both tips in \(D^\circ\) is crossed, by minimality of the selected span or the absence of any uncrossed one. Reserve \(D_*\setminus D^\circ\) as the two end hubs. Positions outside \(D_*\) will be unchanged. All coordinates in this proof are positions of the original path.

## 3. Two resolutions and a capacity comparison

Use nested interval partitions of the integer sites of \(D^\circ\) by cutting \([0,m]\) into dyadic blocks of length \(2^{\lceil\log_2 m\rceil-\lfloor e_j\log_2 m\rfloor}\) before intersecting with the core. There are \(O(m^{e_j})\) boxes at level j and each has at most \(4m^{1-e_j}\) positions. A pair of boxes is rich at j if it carries \(t_j=\lceil m^{e_j}\rceil\) active links with disjoint closed supports, including distinct P tips. Rich pairs have rich parents. Within any such pair the orders are opposed. All matched links have the crossings needed in ActiveExit §3 since the box lengths are \(o(h_0)\). Choose the fixed finite list of surrounding bins there with margin at least \(d/5\) at their interior ends.

Make a bipartite graph with individual core sites x on the left and boxes B on the right. Use edge \(xB\) when x has an actual active link to some y of B and the box pair is rich. Give x capacity one and B capacity \(C|B|\), counting integer sites. Let \(\nu_j\) be the maximum cardinality of an assignment. It cannot increase with j. A finer assignment projects to a coarser one by summing the capacities of the children. Thus for some \(j\le a\)
\[
                              \nu_j-\nu_{j+1}<cm/20
\]
for large m. Fix these coarse and fine levels. Use
\[
                  \delta=10e_j,\qquad w=\lceil 5m^{1-e_{j+1}}\rceil .
\]
By the bipartite matching and cover equality, or by duplicating the right vertices by capacity, take a coarse cover consisting of left sites A and right boxes B in a list \(\mathcal B\), with
\[
                      \nu_j=|A|+C\sum_{B\in\mathcal B}|B|.
\]
In the duplication proof a selected proper subset of the clones of one box would force all its neighbors into the cover, so a minimum cover can omit that subset. In a maximum fine assignment every matched site outside A uses a child of a covered box. Hence **all but at most \(cm/20\) sites of A** are matched at the fine level. Call the unmatched ones exceptional. For each matched x in A fix one actual y for its assignment. In any interval of length D the number of such assigned y occurrences is at most
\[
                                C(D+2w+2).                    \tag{2}
\]
Indeed their entire fine boxes lie in the interval enlarged by w at each end. This bound allows many identical physical y sites.

## 4. Hubs, blockers and the possible terminal steps

Put all boxes of \(\mathcal B\) into the initial hubs, of cost at most \((m+1)/C\) sites. For each nonrich coarse pair take a maximal family of active links disjoint on closed supports. Put all their tips into the hubs and all their open supports into Z. There are \(O(m^{3e_j})\) added tips and \(O(R m^{3e_j})\) blocked open sites. Any surviving active link in such a pair meets an added tip.

For every rich fine pair take a matching as in §3 and choose the direction and common destination of [ActiveExit §4](ActiveExit.md#4-actual-common-destinations-across-different-queries). Add its destination to the hubs. These destinations are a bounded list over all fine pairs. They lie in \(D_*\) since they are reached from the core at price at most \(10R\). For each such pair the offer starts on one of the two boxes, the donor box, and lands at its one indicated hub h. There are \(\Omega_\eta(t_{j+1}/T)\) choices with disjoint open reservations, including the nearby active links on both sides as in ActiveExit §5. Every start is at distance at least \(d/5\) **along P** from h. Representatives can be used within w of any required position in the donor box.

Include the two end hubs. Combine intersecting and consecutive marked ranges into disjoint closed integer intervals. In total there are \(O(m^{3e_j})=O(m^\delta)\) intervals with at most \((m+1)/C+o(m)\) sites. Denote this fixed collection by H.

For robustness also partition the **whole P** into fine blocks before intersection with the core. For each ordered block pair and each of the active and ordinary lists at cap R, if at most \(\lceil m^{3\delta}\rceil\) off-P sites meet every open support, put one such hitting set into Z. For an ordinary link the support is just the actual open path. Each query is made on the original graph. Thus
\[
                 |Z|=O(R m^{3e_j}+m^{2e_{j+1}+3\delta})
                            \le m^{1/2}.
\]
In particular every surviving P link in J other than the separately included P steps can later be requested with tip errors at most w, avoiding **any** set of at most \(\lceil m^{3\delta}\rceil\) previously used off-P sites. This assertion for an active link concerns its whole support. It applies to its price-R realizations. The rich fine matching and the selected exits were chosen before Z and can also be used in the original graph. In fact
\[
                     Rm^\delta\ll m^{3\delta}\ll t_{j+1}/T,    \tag{3}
\]
with ratios tending to zero. Z is a tool for obtaining lists, not a permanent deletion.

Consider any access path in J staying off H and the exceptional sites, starting inside the core and ending at a surviving active tip x. It must remain in the core by §2. If \(x\notin A\), a surviving active witness ends at H. Indeed exits from the core land in its end hubs, a nonrich pair must hit a marked tip, and a rich pair for this left site is covered on the right. We have a **direct active** offer from x to H. If \(x\in A\), use its fine assignment y instead. When \(y\in H\) this is again a direct active offer, available within w on each end from the fine matching. Otherwise:

* For an exit from the x box, keep x as the terminal position, remembering y as its partner.
* For an exit from the y box, append the step from x to y and use y as the terminal, remembering x as its partner. The step can use the active link from the matching with both tips within w. It can be treated as an ordinary step.

Call these two outcomes a **terminal exit**. Its offer goes to h by an ordinary link. Its partner records the location of the opposite active box. The first type of terminal in the preceding paragraph, a direct active offer, needs no partner record. For any family of disjoint original access paths, all fixed position indices in the resulting lists, including the recorded partners, have multiplicity bounded on intervals by \(O_K(C(D+2w+2))\), by (2) and the distinct original P sites. This bound applies even when y is a repeated physical label of different assignments.

## 5. Simultaneous directions

Give each open gap between successive initial hubs one direction from each end, panning inward from that hub boundary. Write q for the number of directions, \(q=O(m^\delta)\). There are at least two disjoint initial hubs by the length of the core and the total site count. Use the simplex
\[
                           u_i\ge0,\qquad\sum_i u_i=\rho m.
\]
Give direction i an open collar of length \(u_i\), clipped to its gap. Let D be the closed union of the hubs and the collars, with endpoints. Put \(B_0=m^{1-10\delta}\). A gap of length l and directions i and j is saturated when
\[
                          u_i+u_j>l-100B_0 .
\]

A direction i is available if \(u_i>0\) and either its gap is saturated, or there is a list of at least \(m^{1-2\delta}\) terminal tuples of one length at most K as follows.

1. Use the terminal-augmented access paths from §4, deleting any initial portions. The original access paths for this list are pairwise vertex-disjoint in J. The first retained position is in the indicated collar, more than \(300 B_0\) from its two ends. Every subsequent position is farther than \(300 B_0\) from D.
2. Any recorded partner is farther than \(300B_0\) from the initial hubs and all collar endpoints. It is allowed inside the collars. It need not be a new position in this tuple.

This is open on the simplex using strict inequalities, the continuity of clipping, and finitely many choices. We claim the open sets cover it. A saturated gap with a positive width settles this at once. Otherwise the positive widths all fit, the collars are disjoint, and their total length is \(\rho m\). There are at least \(\rho m/2\) P sites in them. Use the position hypothesis with Z from §4. From the cm disjoint paths discard any passing a hub or an exceptional site. This costs at most \((m+1)/C+o(m)+cm/20\). Discard also any position within \(301B_0\) of an initial hub boundary or a collar endpoint, meaning we discard the whole path containing it. This costs \(O(qB_0)=o(m)\). Append the terminal data of §4. For an assigned y outside H discard occurrences within \(301B_0\) of the same boundaries. This costs \(O(Cq(B_0+w))=o(m)\) by (2). Assigned y inside H give direct active offers.

Trim at the last occurrence in D, keeping that occurrence. It lies in an open positive collar, and all subsequent positions have the required clearance. This includes the case of starting anew at the appended y. Any partner retained has the stated clearance from H and all collar endpoints. Pigeonhole on direction and length. There remain at least \(m^{1-2\delta}\) tuples on one list. This proves the cover.

Each availability set misses its own zero face. Apply the open simplex covering argument in [Mabel activation_parity §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/activation_parity.md#4-simultaneous-choice-of-collars). Explicitly, label each vertex of successively finer triangulations by a covering set maximizing its distance to the complement. That maximum has a uniform positive lower bound by compactness. The face rule gives a fully labeled simplex by Sperner's lemma. A limit point as the mesh tends to zero belongs to all the open sets by the positive bound. Fix such a vector.

Merge adjacent hubs across all saturated gaps. Their total width is at most
\[
                            m/C+\rho m+o(m),
\]
since the total of the widths is \(\rho m\) and \(qB_0=o(m)\). Enlarge the resulting intervals by \(20w\) at each end inside \(D_*\). Call these the roots. At least two remain, since \(D_*\) has length greater than \(\eta m\). Each unmerged gap has at least \(100B_0\) space beyond its two original collars before the \(20w\) changes. Use only the direction lists from such gaps. A subsequent tuple position far from D cannot lie in a newly merged gap because a saturated gap had at most \(100B_0\) of uncovered length. A recorded partner is either deep in a root or farther than \(200B_0\) from all roots, by its distance from initial hub boundaries. In the former case convert the terminal exit to a direct active offer to that root, using its own fine matching. Forget the partner in that row. In the latter case keep the partner for use in §7.

## 6. Thinning to separated position ranges

This section adapts the spacing argument in [Mabel activation_matching §§4–5](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/activation_matching.md#4-scales-and-tuples). The changes allow the bounded concentration (2) in place of distinct positions at each index, and keep a separate location for the partner box.

Use
\[
                 \alpha_i=100\delta F^i\quad(0\le i\le p).
\]
In any tuple of at most \(K+1\) positions, excluding the extra partner record, there is a consecutive scale pair
\[
                 S=m^{1-\alpha_i},\qquad E=m^{1-\alpha_{i+1}}
\]
with no two positions at distance in \((E,S]\), by the count of pairs. Here \(w\ll E\ll S\le m^{1-\alpha_0}\ll B_0\), with all indicated strict ratios tending to zero. Distance at most E on this tuple is an equivalence relation since \(2E<S\). Use the last representative of the initial class and continue from its next position, taking the last representative of that class, until reaching the end. The first site is unchanged by its clearance inside D, the last site is the actual terminal. All retained coordinates are more than S apart. A transition uses one old edge to within E of the next retained position. This could not have been a P step since \(S-E>1\). It is either an ordinary link available by the blocker test or the appended link in §4, realizable with w movement. The terminal keeps its offer and any partner record.

Fix each direction's scale pair and retained pattern on a sublist, also fixing whether a partner remains. This costs a constant factor. The concentration at every index, including the remaining partner, is at most
\[
                           C_1(D'+2w+2)                         \tag{4}
\]
on any interval of length \(D'\), for some fixed \(C_1\) depending on C and K. In particular one need not choose positions on different original tuples independently to prove this bound.

For each direction isolate the retained coordinates in individual ranges of length \(S/100\), one for each index and one more for the partner if present. Do this one direction at a time. Before treating a direction, discard tuples having **any** of these coordinates within \(2m^{1-\alpha_0}\) of earlier ranges, including partner ranges. By (4) this costs \(O_K(C_1 q m^{1-\alpha_0})=o(m^{1-2\delta})\) rows. Partition the line into intervals of length \(S/100\) and for each coordinate in turn take the most occupied interval. At most \(K+2\) pigeonholings leave at least
\[
                       m^{1-\beta},\qquad \beta=(K+4)\alpha_i
\]
rows for this direction. Indeed the loss in the exponent is at most \(2\delta+(K+2)\alpha_i\), strictly less than \(\beta\). Its retained position ranges, excluding the partner, are mutually separated by \(0.98S\) or more since a single tuple witnesses them all. The partner range may overlap a position range in its own direction. No range can interfere with any **other** direction's ranges even if extended by \(S/10\) on its own scale.

## 7. Two departures and a protected opposite box

Work in one list with positions \(x_0,\ldots,x_\ell\). Here \(\ell\le K\). Set
\[
                d_1=S/100,\qquad
                d_{i+1}=d_i m^{-2\beta}\quad(1\le i\le\ell).
\]
In particular \(d_{\ell+1}\gg E\), since \(F>1+2K(K+4)\). Starting with the whole list \(\mathcal T_{\ell+1}\), construct nested lists \(\mathcal T_i\) downwards for \(i=\ell,\ldots,1\). Keep a row if on **each** side of its \(x_i\) there are at least \(A_*d_{i+1}\) rows of \(\mathcal T_{i+1}\) with that coordinate at distance between \(10E\) and \(d_i\). Take \(A_*=10^6 C_1 2^{K+2}\). Split the line into intervals of length \(d_i\). At either end of the ordered values in one interval at most \(A_*d_{i+1}+O(C_1(E+w+1))\) rows can fail that side's test, by (4), including all ties. Thus the loss at step i is
\[
                      O_{K,C_1}\big((m/d_i)d_{i+1}\big)
                                  =O_{K,C_1}(m^{1-2\beta}).
\]
All lists remain nonempty.

For the inward side of its root choose a row in \(\mathcal T_1\) (the whole list for \(\ell=0\)). Its \(x_0\) is the intended departure. For \(\ell>0\) use \(x_1\) as a new checkpoint, to be reached by the first transition. At a checkpoint of depth i defined by a row of \(\mathcal T_i\), choose two rows from \(\mathcal T_{i+1}\) furnishing one departure on each side in the indicated distance range. If \(i<\ell\), their coordinates at the next index are new checkpoints. Generate all checkpoints at a given depth before proceeding to the next. Require those at depth \(i+1\) in this direction to be separated by more than \(10d_{i+1}\). Each earlier choice at that depth rules out at most \(C_1(20d_{i+1}+2w+2)\) candidates by (4), and there are fewer than \(2^{K+1}\) of them. The constant \(A_*\) suffices. The depth-one checkpoint is unique in its direction. Use closed joining intervals of radius \(2E\) at each nonroot. Incoming errors are at most \(E+w\), smaller than this radius. The placements at the different depths are separated by §6. Two departures at distinct centers of the same depth remain ordered even after their error of at most w. No new checkpoint is inside a surviving root collar.

At the terminal depth the two choices lead back to roots. Finish these departure choices **after** all nonterminal positions and departures in this direction are fixed. For any terminal exit with a recorded partner, impose the following additional conditions.

* Its partner must be farther than \(20E\) from every checkpoint center and every intended departure in this direction. Include the terminal departures being selected. For its own departure this holds by active span.
* Choose the terminal rows successively, keeping the partner of a new row away from previously chosen terminal departures and its departure away from previously chosen partners.

Each required avoidance costs at most \(C_1(40E+2w+2)\) rows by (4), even when the original partner happened to be an earlier position in its own tuple. There are \(O(2^{K+1})\) tests and \(d_{\ell+1}\gg E\). Hence there are enough rows. For a direct root departure at \(\ell=0\) there are no other centers or departures in this direction. For all choices the distance from the roots of a remaining partner was already ensured in §5, and separation from other directions follows from §6. The partner's entire fine box therefore avoids every joining interval and every possible actual departure, even after all errors. It lies wholly on one side of each of those boundaries. There is no comparable restriction on the partner box of an offer already converted to direct activation.

All exposed ends have two different options. A nonterminal alternative goes to its own new child. At a positive depth a terminal alternative goes to a root. At depth zero the end could only return to its own root if the P displacement were at most \(m/C+2\rho m+o(m)\), smaller than \(d/5\). This contradicts the exit margin or active span. The two alternatives at a given checkpoint on its different sides do not need to point to different other checkpoints.

## 8. Realization and price

Use the segment from each joining interval to the next, with the two offered ends just constructed. The root intervals include all enlargement errors. Use a nonidentity spanning assignment from [LogMesh §6](LogMesh.md#6-one-actual-path), keeping the two extreme names as endpoints. At every name the number of outgoing changed ends equals the number of incoming changed ends, since its degree is fixed. If no terminal offer changed, every changed end would lead to a higher depth. Summing the depths over the two sides of the balance makes this impossible. So **some terminal changes**. Choose one of those changes.

Realize the requested links sequentially. If the chosen terminal is an ordinary exit, reserve that exit and its nearby rungs from [ActiveExit §5](ActiveExit.md#5-using-the-exit-on-an-actual-changed-path) first. Take an active family at the chosen terminal if it is direct. Other requests can use a fixed cost option, preserving the open support of the chosen one. There are \(O_K(q)\) requests, costing \(O_K(qR)\) sites, within (3). A blocker-certified request can avoid all earlier supports by §4. A new request from a matching or an exit can avoid them by the disjoint list and (3). All links avoid the original P internally. Their actual ends are in the assigned intervals or within w of the separated starts. There is no need for a disjoint lifting of the auxiliary J paths. Each step actually used is a separate selected offer.

Use the real departures as the ends of the retained middles. For an unchanged end follow the old stub **to the boundary** of its joining interval. For a changed end take the new approach. Join the one or two arrivals in each joining interval by its subpath of P, allowing zero length, with the original outer tails at the two extreme names. No other selected path visits that interval. All retained middles are nonempty. This gives a simple permitted path, including in the two-contact case. The distinguished direct active request, if used, preserves all choices.

For a chosen ordinary terminal exit the fine donor box has a single change at the actual exit start. Indeed the root collar margin or the \(10E\) separation from its new checkpoint leaves room for the whole box. Terminal departures on the opposite side of the same checkpoint have the opposite margin. Other centers and departures are separated by §§6–7. Thus the original P section is retained up to the exit on one side and omitted on the other. The whole opposite box lies away from every joining interval and departure. On that box the assembled path either retains P completely or does not visit it. No off-P link can visit a site there except at one of its already controlled ends. Use the appropriate two of the reserved rungs as in ActiveExit §5. They are disjoint from each other and from the other requests on open sites. This gives one actual path with its k private changes.

The root widths cost at most \(m/C+\rho m+o(m)\), and the surviving root stubs together at most \(\rho m+o(m)\). All finer movements, additional joining widths and tip errors total \(O_K(qm^{1-\alpha_0})=o(m)\). All off-P additions cost \(O_K(qR)=o(m)\) and the single two-rung replacement changes price by at most \(2w+2R=o(m)\). Therefore every indicated choice costs between
\[
                  m-m/C-2\rho m-o(m) \quad\text{and}\quad m+o(m).
\]
Both lie within the required band for large m. This is the contradiction.

## 9. Application and guards

At Mabel [f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181](https://github.com/EvanDashRust/Conjecture-Killers/tree/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion) take a simple 2-connected dyadic-free physical X of order \(n\le2N\), z original sites below degree three, with the strict numerical one-defect comparisons below N. The following inputs are separate assumptions for the application.

* Use the private network and frontier hypotheses of finite_private §1, shared_anchor_local §§1–2, and activation_parity §2, with the respective strict marked tests, original incidences and working-graph guards. In particular for every allowed Z her sparse loss is \(O_{k,\eta}(1+z+\tau_s+R|Z|+|\partial_J I|)\). The binary codimension \(\tau_s\) is in the full X. The bound there uses the absence of the band activation. One can use her original cap for that position statement even if the cap in this proof is enlarged, since enlarging M and J only helps the access conclusion.
* Require \(1+z+\tau_s=o(m)\), \(s\ln(2n)=m^{o(1)}\), and the ambient distance hypothesis \(T=m^{o(1)}\), choosing R large enough after these choices. For \(|Z|\le m^{1/2}\) the error is uniform and sublinear. No bound on how many incidences disappear on deletion of a whole hub is used.
* At bounded z and \(m\ge n^\gamma\) for a fixed \(\gamma>0\), the guarded all-power rank and metric estimates of restart_power or the respective unweighted route and metric_damage §4 are the intended inputs. Selecting successively smaller **fixed** powers along a sequence is justified only after each coefficient and threshold has been fixed, taking a diagonal sequence. No effective uniform constants as a function of a moving exponent follow. The private-network comparison is also a separate upstream dependency.

Subject to these inputs the conclusion applies at every such physical price, including the opening of a cycle at a prescribed edge. This advances from a separated matching to the k adjustments on **one** path. The argument requires full ordinary incidences for the position hypothesis. It does not apply to arbitrary holes after removal of many old labels merely because their original host satisfied that hypothesis.

Quantifiers matter. First fix k and the relative tolerance, then the access constants, then the tower of resolutions of §2. Only then take m large. This does not force polynomial k, a shrinking tolerance, or a particular dyadic length. The proof is independent of a claim that Broken Chain has already been resolved.
