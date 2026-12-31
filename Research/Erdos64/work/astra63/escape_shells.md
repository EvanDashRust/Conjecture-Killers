# Every intermediate shell must receive many distinct incidences

31 December 2026 UTC. Consequence of [shortest-route escapes](shortest_route_escapes.md), [the one-joint reduction](width_distance_power.md), [three-tip traversal](three_tip_path.md), [Fourier interpolation](high_frequency_reserve.md) and [localized return counting](distant_loss_window.md). In particular the obstruction to improving the exponent \(3/2\) to two cannot consist just of many private long ears attached to one high receiver, even if that receiver already lies on the original path.

## 1. Statement

Use a connected logical subgraph of a simple 3-connected R, with all its genuine slots in a simple dyadic-free comparison **strictly below N**. Assume at most a bounded number of logical sites lose any incidence of R, with other stars full. Write \(d_0\to\infty\) for unweighted distance at the two specified terminals, w for the consecutive interval width of the physical price menu, L for the maximum number of logical edges of any simple path, B for an individual slot maximum bound. Fix \(0<\epsilon<1/4\). Suppose
\[
          w=O(d_0),\qquad L\le d_0^{2-\epsilon},
                         \qquad \log(2+B)=d_0^{o(1)}.             \tag{1}
\]
After subselection there is an actual terminal test G inside that same graph with \(d\gtrsim d_0\) its logical distance, bounded damage and width at most w. Its shortest logical path P will have the following obstruction. Put \(f(v)=\operatorname{dist}_G(s,v)\) from the initial site s of P.

For any nonempty fixed finite list of exponents
\[
                              0<\theta<\epsilon/1000
\]
one can take a set \(S\subseteq V(G)\) of size at most \(d^{1-\epsilon/3}\) and at least \(d^{1-o(1)}\) pairwise disjoint connected open regions U **off** \(P\cup S\). They are components there. Each U has an assigned distinct \(x\in P-S\) and satisfies the following simultaneously.

* It has a true P-ear entering at x, through U and leaving at another ordinary P contact. A point of that ear has f-displacement at least a fixed fraction of d from x. Yet every ordinary P contact outside S has f-displacement at most \(d^{1-\epsilon/50}\).
* For each listed \(\theta\), at least
\[
               c_\theta d^{1-\theta}/\log^2(2d)                 \tag{2}
\]
**different sites of U** have an R edge to an actual label \(y\in S\) with
\[
           d^{1-4\theta}< |f(y)-f(x)| <d^{1-\theta}.              \tag{3}
\]
The constants can depend on the selected sequence. The labels may repeat. The edges are genuine before folding. By choosing finitely many exponents with ratio greater than four one can require arbitrarily many disjoint shells. This does not give an arbitrary prescribed growing list at a fixed d.

In particular the original graph in (1) requires maximum degree at least
\[
                           d_0^{1+\epsilon/3-o(1)} .            \tag{4}
\]
This follows by summing (2) at a sufficiently small fixed exponent and dividing by the size of S, then taking the exponent arbitrarily small. All vertices counted for (2) retain the indicated edges in G. Thus at degree \(d_0^{1+o(1)}\) one has \(L\ge d_0^{2-o(1)}\). We have no comparable upper bound on maximum degree at an arbitrary opening.

## 2. Selecting a test that cannot pay for another independent menu

As in [width-distance §6](width_distance_power.md#6-bounded-repetition-and-contradiction), choose a terminal problem in actual subgraphs, along a subsequence, with the greatest possible number of already reserved independent menus. Require the current distance \(d\gtrsim d_0\), damage at most the original bound or three, and each reservation to have a unit pair, excess cardinality at least a fixed absolute fraction of its maximum, and maximum divided by \(d_0\) tending to infinity. Use the coefficient of [linear counting](linear_terminal_unbounded.md) at bounded damage, decreased if necessary. All sums with the whole current menu must lift up to translation to the original terminal test. Zero reservations are allowed. The number is bounded absolutely by [the list test](width_rank_budget.md#1-bounded-rank-along-a-descent). Thus a greatest value exists and cannot be increased on a further subsequence. Write G for this current test. In particular \(L=O(d^{2-\epsilon})\), \(w=O(d)\).

Take a shortest logical path P. By [shortest-route escapes §5](shortest_route_escapes.md#5-logical-version-without-the-signed-test) retain \(c_0d\) pairwise disjoint escapes starting at distinct P sites and changing f by at least \(c_0d\) each. No intermediate P visit is used. Fix \(c_0>0\) throughout, reducing it as needed at the start.

We recall a useful consequence of maximality. Suppose at starts x one has private actual approaches off P to separate joints u, possibly \(u=x\), each with a piece D having just that joint and two distinct labels in a common sparse set as external neighbors. Use exactly the successful geometry of [the one-joint test](width_distance_power.md#4-both-real-exit-choices), with one incidence at either label, full open stars, and all supports private except for possible coincidences of labels. For both choices require distance from u in the respective true reduced subgraph to be \(\gtrsim d\), and both labels to have f-distance \(\gtrsim d\) from the corresponding start. If the number of records divided by the number of labels tends to infinity, this is impossible.

Indeed two approaches to one common off-P label suffice if many records permit an off-P end. Otherwise restrict the starts to an interval shorter than half the given separation, and fix how many choices lie on each side. Two records share the earlier of their two choices. The earlier start can take this earlier label and the later start its later label. Use [the three orders on P](width_distance_power.md#5-local-or-distant-labels), reversing the middle when appropriate. In each case the terminal path uses two actual independent turns. Keep one as the next terminal test, with at most three damaged sites, and reserve the other. Its maximum divided by d tends to infinity by [sparse detour](sparse_logical_detour.md). It has a unit pair and linear count as required. This contradicts maximality.

## 3. Localizing components and excluding cheap independent jumps

Set \(h_0=d^{1-\epsilon/50}\). Cut all P-ears with separated endpoints by Menger between every two nonadjacent blocks of a partition of P into \(\lceil 4d/h_0\rceil\) equal blocks, rounded. Use [the terminal cut](shortest_route_escapes.md#4-ear-cuts-and-true-rung-combinations), allowing the actual ends in that cut. At each pair, a matching of r disjoint ears gives a path with \(r^{1-o(1)}\) whole rungs of logical length \(\gtrsim h_0\) for growing r. Thus at all these pairs together the cost is \(O((d/h_0)^2)(L/h_0)^{1+o(1)}\le d^{1-3\epsilon/4}\) eventually. Call the union \(S_0\). Every component off \(P\cup S_0\) has its ordinary P contacts in an interval of length at most \(h_0\). Here and below ordinary excludes \(S_0\). Components without ordinary contacts will not be needed.

We next make an exclusion **before** choosing the final high excursions. A collection of \(d^{1-o(1)}\) stations could be concentrated in a sublinear interval.

Call a real replacement between two P sites eligible at center x and integer radius r if

* \(10h_0\le r\le\tau d\), x is on P, and the arc to replace lies in \([x-r,x+r]\),
* the replacement uses no other P sites, all its \(S_0\) visits have f in the same window, and every open component of \(G-(P\cup S_0)\) it uses has an ordinary contact in the window,
* with other costs fixed it offers a genuine menu with a unit pair, linear excess cardinality at the coefficient of §2 and maximum at least \(qr\).

Here \(\tau>0\) is sufficiently small at fixed \(c_0\). Take \(q\to\infty\) sufficiently slowly that a genuine terminal test as in §2 with at most three damaged sites and terminal distance at least \(r/20\) has maximum at least \(qr\) for these radii. This follows by uniform sparse detour.

Choices with disjoint **doubled** windows are independent. A common open component would have two ordinary contacts farther apart than \(h_0\). Distinct logical edges have private slots. Their radii therefore sum to \(O(d/q)+O(\tau d)\) by the list bound, since only boundedly many maxima can exceed w. Select a disjoint family of doubled windows greedily by descending radius. The union E of their tenfold windows on P has at most \(c_0d/10\) sites by taking \(\tau\) small enough and then d large. Every eligible center lies within the corresponding union of eightfold windows, since its doubled window meets one of at least its radius.

Discard the open components off \(P\cup S_0\) whose ordinary contact intervals meet that union of eightfold windows. None of the surviving ordinary contacts is an eligible center. All ordinary contacts of discarded components lie in E. Thus the disjoint escapes starting outside E and missing \(S_0\) are still available. Indeed none ends again on P by the first cut. Each stays in the component it entered. We need no full-star claim at E.

## 4. Isolating long ears

After subselection some fixed \(\rho>0\) permits \(d^{1-o(1)}\) vertex-disjoint P-ears through surviving components, each with a site at f-distance at least \(\rho d\) from its first tip. Otherwise at every fixed positive threshold there is a power loss in the packing number. Apply [the excursion cut](width_distance_power.md#2-the-cut-for-long-excursions) at mesh \(1/k\) off \(S_0\) and the discarded components, with terminals on P. Since ordinary contacts of an ear are within \(h_0\), the nonzero path cuts at each two adjacent blocks suffice. At fixed k a path segment reaching height distance \(d/k\) outside their range is such an excursion, so the new cut costs \(O_k(d^{1-\delta_k})\) sites for some \(\delta_k>0\). Let k increase sufficiently slowly to obtain a cut \(S'\) including \(S_0\) with \(|S'|\log(2+LB)=o(d)\) and all unhit ears of f-diameter \(o(d)\).

Apply [the one-joint argument §§3–5](width_distance_power.md#3-finding-private-pieces-with-two-low-cost-omissions) to the available disjoint escapes, dropping those meeting \(S'\). There are still linearly many. Use all surviving P sites in each component as core terminals. The hanging pieces are off P. After omitting those containing original damage, all their R stars are full on restoring \(S'\), since different open components off \(P\cup S_0\) had no edges between them. The fold error is \(o(d)\). All substitutions for the near destinations use the original P and real subgraphs of G. Thus that proof supplies a forbidden pair of independent far turns as in §2. This proves the excursion assertion.

Take one such family of \(d^{1-o(1)}\) ears and apply [forest isolation §1](far_ear_isolation.md#1-a-subcubic-forest-of-ears) off \(P\cup S_0\). Outside \(O_{\rho,\epsilon}(d^{1-\epsilon/2})\) losses all the ears are in different components on deleting an additional set of the same order off P. The fixed factor in \(L=O(d^{2-\epsilon})\) is harmless at [three-tip exponent](three_tip_path.md) \(1-\epsilon/4\). Take S to be the union with \(S_0\). The components U containing surviving open ears are components off \(P\cup S\) of G itself, since only whole earlier components were discarded. Omit those containing original damage. The remaining ordinary P contacts of each are within \(h_0\) of its chosen x and none is an eligible center. This needs no reduction of U to two prescribed ordinary contacts.

## 5. A missing shell would permit a much smaller comparison interval

Fix one listed \(\theta\) and put
\[
       h=d^{1-4\theta},\qquad D=d^{1-\theta},\qquad
       H=\left\lfloor D/(20\log^2(2D))\right\rfloor .
\]
Suppose on \(d^{1-o(1)}\) of the selected U the number of interior sites seeing S at separations in (3) is \(o(H)\), uniformly. Here and below the same proof works on any such large sublist.

Restore all the S contacts of U at separation at most h, with their true incidence slots. Include all ordinary contacts and incidences. On P use the smallest closed interval covering those contacts on P, including any restored S labels on P. Add its P edges with their real slots. No other edges between contacts are required. Use as comparison terminals the two extreme P sites of this interval. These differ because they include the original ear tips. The resulting connected graph \(F_U\) is used with the ordinary slot convention. Every through price is available on replacing just this P interval. It contains a path of logical length at least \(\rho d\) between these terminals via the designated ear and the remaining portions of that interval.

Mark all P sites of this comparison, all restored labels, and the open sites of U seeing the hypothesized small shell. The total is \(O(h+|S|)+o(H)=o(H)\). All missing incidences away from these marks lead to
\[
                     T=\{y\in S: |f(y)-f(x)|\ge D\}.
\]
The start terminal is at f-distance at least \(D-h\) from T. We have \(L\le H^{2-\epsilon/2}\), \(\log(2+B)=H^{o(1)}\), and \(|T|\le H^{1-\epsilon/6}\) eventually. These are the parameters of [the distant-loss theorem](distant_loss_window.md). Its source bins exist by the doubling argument of §6 with radius initially \(D/8\), enlarged by \(22H\) per step up to \(D/2\). The changed fixed factor 20 only gives more trials. If the nonbare sum of a longest physical route is not \(o(H)\), (1) of that theorem already fails by its §2.

Write K for the actual through menu of \(F_U\). We can pass to \(d^{1-o(1)}\) such records with
\[
                          \sup_t|4(K-K)\cap[t,t+H]|=o(H).        \tag{5}
\]
For if this supremum were bounded below by a fixed positive multiple of H on \(d^{1-o(1)}\) records, we can first make an independent run. In each U, include all its incidences even to S and mark the contacts, omitting the P edges. There must be an internal or incident slot of diverging maximum. Otherwise [marked slot loss](marked_slot_loss.md) at fixed cutoff bounds the logical order by \(O(1+|S|+h_0)=o(d)\), impossible by the ear. The three-neighbor condition holds because every internal star was restored. The growth is uniform by selection. The resulting slot has a consecutive run tending to infinity by [the consecutive theorem](cheap_consecutive_prices.md).

The slot lies on a proper passage from x to some other actual contact. To check this, adjoin a formal site adjacent to all contacts in the logical graph. This produces a 2-connected graph: after an interior deletion each remaining open component still has a contact by 3-connectivity of R. The other deletions are immediate by connectedness of U and its several contacts. A cycle through the slot and the formal site yields a passage through the slot, taking the segment between consecutive genuine contacts that uses it. If x is not an end, enter from x at a first interior hit and continue in the direction using the slot. The open part is connected, and a slot incident with x needs no additional approach.

Use a record in the middle third of the x order. If its chosen run passage leads to a P site, use that jump on P, keeping all starts earlier or later than x on the **unskipped** side. If it leads to a label off P in S, require another record with a passage to this label at an earlier start. Only \(|S|\) first occurrences need be discarded for this. Use both passages via that one label and keep the later starts. These constructions miss all the other open U. Discard starts within \(3h\) of the used P endpoints and of the f-coordinate of any used S site. This costs \(O(h)=o(d^{1-o(1)})\) at fixed \(\theta\).

Select starts spaced more than \(3h\) from one another on the retained side. There are at least \(d^{4\theta-o(1)}\). Their whole comparisons \(F_U\) are private since the restored contact heights are in disjoint windows, their ordinary P intervals are disjoint, and their open components miss the original P and S. All the menus and the independent run thus lift on one path. Apply [the Fourier estimate](high_frequency_reserve.md) to the through menus with signed order four. Their total diameter is bounded by \(d(L+1)B\), with subpower logarithm. This supplies a bounded-step progression of width at least
\[
             H d^{2\theta-o(1)}=d^{1+\theta-o(1)}.
\]
The run fills the step, against \(w=O(d)\). This proves (5) by letting the allowed density go to zero sufficiently slowly. In particular neither signed sums nor two separate visits to a restored label were substituted in the physical graph.

## 6. Returning from the comparison to the original path

Apply [the distant-loss conclusion](distant_loss_window.md#1-statement) under (5). Take one single-joint piece W with joint u and two distinct labels in T. Require u and the open W sites in U. Indeed that proof drops components containing marks, including all restored contacts and P sites. The joints are distinct, so we can also avoid the \(o(H)\) marks there. The source bins and short approach give
\[
                            |f(u)-f(x)|\le h+D/2+5H\le 3D/5 .
\]
For either label y write \(r_y=|f(y)-f(x)|\ge D\). The u,y test through W has at most three damaged sites and terminal distance at least \(2r_y/5\). Its whole menu is available with an approach **from x** inside U: reach u without W, since U is connected and W has no open-side entrance other than u. The other contacts lie outside U. We may discard the comparison route altogether. Distinct U give private records at their x even if the comparison intervals overlap.

If y is on P and \(r_y\le\tau d/6\), the x,y jump is an eligible replacement in §3 at radius \(\lceil 2r_y\rceil\), using the variable u,y part. All of U lies in the same earlier component off \(P\cup S_0\) with ordinary contact x. If y is off P with \(r_y\le\tau d/6\), no two records with this y can have their distances in the same dyadic range. Indeed join their arms via y at their two starts. With \(r_*\) the larger distance, take radius \(\lceil 3r_*\rceil\) centered at the first start. The starts differ by at most \(2r_*\). The common y, if outside \(S_0\), lies in the same earlier component as the adjacent open piece. Otherwise its f-coordinate is within the radius. The arms are private off y, and the larger-distance variable part supplies the eligible menu. In both tests the new terminal distance exceeds one twentieth of the radius, and that radius exceeds \(10h_0\) eventually. Both contradict §3.

Discard \(O(|S|\log(2+d))\) records for those possible off-P exceptions. Both remaining labels are at f-distance at least \(\tau d/6\) from their starts, and their reduced terminal tests have logical distance comparable from below to d. The number of records divided by \(|S|\) tends to infinity. This is precisely the configuration excluded in §2. Thus no \(d^{1-o(1)}\) sublist can have uniform \(o(H)\) loss to the selected shell.

This proves (2) with some fixed positive coefficient on all but any prescribed fixed fraction: otherwise diagonalize at that fraction to contradict the last conclusion. Take this fraction below the reciprocal of twice the length of the prescribed list. This gives all requirements simultaneously.

The growth in (4) measures **degree**, not order, and the path bound (1) remains an assumption. Many edges from a given U to one shell need not give many different labels there. Concentrated incidence at many distances from the same start remains possible.
