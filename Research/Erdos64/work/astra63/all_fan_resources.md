# A crossing through a different open component on each use

31 December 2026 UTC. This removes the bound on the number of contacts from [the private fan argument](bounded_fan_resources.md). The two relevant rails can have arbitrary lengths within the logical path budget. The other rail and the circuit must still be free of contacts of the specified components.

## 1. The conclusion

Use [the three-arm setup](three_rail_diameter.md). In a genuine simple 3-connected rigid skeleton with marker e, take a simple circuit C containing e. All true slots off e satisfy the ordinary hypotheses with the expansion strictly below N. From three different sites of C run internally disjoint paths X,Y,Z to v outside C, with no further C contact, meeting only at v. Minimize total **logical** length among these fans. Orient the arms from C to v.

Assume \(|C|=o(|X|+|Y|+|Z|)\). Take n different connected open components \(U_i\) after removal of C and all three arms. Require the entire contact set of each to lie on the open rails X and Y, missing their ends, and choose contacts \(x_i\in X,\ y_i\in Y\). The chosen X sites are all different and the chosen Y sites are all different. Let \(h_i\) count **all** different contacts, with arbitrary overlaps between components. Restore the complete true slots in each component and on all its contact incidences. Write \(p_i\) for the greatest physical length of any proper passage between two different contacts, with no other contact visit.

Let w be the largest consecutive width in the price set between the ends of e after omitting e, L bound all simple logical path lengths there and B bound all slot maxima. Suppose for fixed \(\epsilon>0\)
\[
      n\to\infty,\qquad w=o(n),\qquad
      L\le n^{2-\epsilon},\qquad \log(2+B)=n^{o(1)}.
\]
Then for each \(\eta>0\) some fixed K suffices to have \(p_i\le K\) on at least \((1-\eta)n\) of the components eventually. In particular linear lists with physical prices tending uniformly to infinity cannot occur. There is no restriction on logical degrees.

Pass to a contrary sublist of linear size with \(p_i\to\infty\) uniformly, renaming n and decreasing \(\epsilon\) slightly. Any path from the start of X or Y to v in those two arms and the specified components, meeting C and Z only at the proper endpoints, lifts by Z and the arc of C using e, followed by omission of e. Thus every true menu on such a route with other choices fixed is measured against w. The minimum fan has two useful comparisons:

* Every proper passage on one rail has logical length at least its rail span.
* For two disjoint proper crossings in opposite orders, the two logical rail gaps sum to at most the combined logical crossing lengths. Otherwise exchange suffixes and shorten the fan.

## 2. Localizing all the contacts without charging their degrees

Set \(T=\lceil n^{1-\epsilon/8}\rceil\). Take a maximal matching of proper logical crossings of length above T between X and Y using different \(U_i\), with both lists of tips distinct. Its size is \(O(n^{1-\epsilon/2})\). Indeed [the two-order traversal](almost_linear_rungs.md#1-statement) would place \(r^{1-o(1)}\) of the r whole crossings on a simple logical path for growing r. The bound \(T r^{1-o(1)}\le L\) gives the assertion. Put their tips in S. Discard the matched components and any i with assigned \(x_i\) or \(y_i\) in S, losing \(o(n)\) indices.

In a remaining component call the contacts outside S fresh. Every proper fresh pair has largest **logical** length at most \(2T\). For a cross pair this follows from maximality. For two contacts on one rail approach an interior site of their proper passage from a fresh contact on the opposite rail, stopping at the first hit inside the open part. One half suffices. Consequently
\[
                   h_i\le 4T+2+|S|=O(T).                        \tag{1}
\]
Indeed the fresh contacts on each rail have span at most \(2T\).

Take F to be the logical union of all proper fresh-pair paths, including their ends. Each open site of F lies on a proper passage starting at \(x_i\), and likewise one starting at \(y_i\), by the same first-hit argument. These give logical approaches of length at most \(2T\) avoiding all other contacts. Every component D of the open part outside F attaches at one open joint u of F. This is [the low-contact core](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons): adding a new site joined just to the fresh contacts gives the block through that site by the proper paths after splitting at contact visits. A remaining part hangs at one joint, internal since the open component is connected.



The other exterior neighbors of D are in S, at least two distinct by 3-connectivity. Keep all D incidences with their true slots and fold these other neighbors together, keeping u. Except for \(o(n)\) more indices, this succeeds for every D. In fact take one failure per offending index. A duplicate or new dyadic opens to a path of power length, allowing two, between different members of S, possibly visiting u. The supports are private outside S. Prices are at most \((L+2)B\). At each power two occurrences on the same pair would double that power on a true cycle. The resulting simple projection is dyadic-free since each cycle lifts at that multiplier, so has at most \(2|S|\) edges by the smaller-order comparison. The total loss is \(O(|S|\log(2+(L+2)B))=o(n)\).

By the [one-joint comparison](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons), success leaves exactly two labels, one physical incidence each. For clarity, higher merged degree would give a smaller one-defect example after pruning u if it is a leaf. Restore both labels and delete one with its slot. The true graph on D with u and the other label b now has at most three damaged stars: u, b and at most one interior endpoint of the removed slot.

Its logical distance from u to b is \(o(n)\), uniformly over all these choices. To see the crucial width hypothesis, take b on X and use the approach from \(x_i\) to u in F. Concatenate it with **any** one of the u,b passages and replace the X interval between \(x_i\) and b. The approach and passage are disjoint except at u, no other rail tip occurs, and \(x_i\ne b\). The lift with Z bounds the u,b consecutive width by w. If b is on Y use \(y_i\) instead. Now [near-quadratic length](nearly_quadratic_sparse_stars.md#1-statement) rules out distance \(\Omega(n)\), because \(L\le n^{2-\epsilon}\) and the slot logarithm is subpower. This test does not require an upper bound for the price of the approach.

Each contact in S is either joined to the open part of F by one incidence or reached in some D. Hence on **each** axis all contacts are at logical distance \(o(n)\) from the respective assigned site, by the short proper paths just proved and minimum fan length. The assertion is uniform. We also have an assigned proper \(x_i,y_i\) crossing of logical length at most T in each remaining component.

## 3. Placement using both hulls

Use a box for one component, consisting of the closed contact hull on each of X,Y and the private open component with its contact incidences. Two boxes used together will have disjoint closed intervals in the same order on both axes. A list of such boxes can be visited in that order, using the current rail between visits. A cross passage from the first X contact to the last Y contact switches from X to Y. The reverse type switches from Y to X. A passage between the first and last contacts on X can instead be used when on X, with the whole Y hull free. These statements allow arbitrary intermediate visits to either set of contacts within the box. The same applies with X,Y exchanged. A separate box can always switch rails by an assigned crossing with appropriate tails.

Suppose first that
\[
                                h_i=o(p_i)                       \tag{2}
\]
uniformly on a linear sublist. Fix one proper witness of length \(p_i\) per box. For an X,X witness keep the two outside portions of the X hull, ending at the witness tips, on fixed real lifts. Include the whole component with its contacts and incidences, but no other rail portions. This gives a menu between the X hull ends. Do the same for a Y,Y witness. For a crossing witness use the X prefix and Y suffix in their hulls, or the Y prefix and X suffix, according to the desired switch. Either choice is available, independently of which way the witness was first read. Restrict to one type on a linear sublist, so all menus are installable on one passage by choosing directions in turn, for crossings.

Each rail hull has logical length at most \(p_i\), by minimum fan length. Use [the bivalent-chain count](geodesic_tree_rank.md#1-a-bivalent-chain-costs-one-component-independently-of-its-length). Whenever the two fixed tails have combined physical price \(O(p_i)\), the menu, of maximum \(m_i\ge p_i\), contains \(\Omega(m_i)\) different prices. This applies to the actual fixed ends in either indicated direction. The contacts omitted from a tail are **not** dropped from the graph.



Each such box also contains a slot of diverging maximum. If all slot maxima were bounded by J along some sequence of individual boxes, [marked slot loss](marked_slot_loss.md) on the open component with its contacts marked would bound the logical order by \(O_J(1+h_i)\), hence \(p_i=O_J(1+h_i)\), contrary to (2). Here all unmarked stars are original and intact. The slot can be used on some proper passage between contacts: adjoining a new site adjacent to the contacts makes a 2-connected graph, since after one deletion every open part still sees a contact by original 3-connectivity. Use a cycle through that slot edge and the added site, split at successive contact visits. Thus [fixed consecutive choices](cheap_consecutive_prices.md) supply an interval of diverging width on some box traversal, possibly on a different pair from the dense count. For an initial box the entry axis is free, and adjoining its crossing or same-rail witness with any necessary outer tails allows this interval to be used. A second box can switch to the required axis for subsequent tests, or be passed straight. In particular \(w\to\infty\).

For any selected ordered list with (2) and the stated tail bound, after using two initial boxes this way,
\[
                 \sum_{i\ {\rm later}}\min(w,p_i)=O(w).          \tag{3}
\]
Indeed in each later dense menu keep \(\Omega(\min(w,p_i))\) terms in a window of size \(O(\min(w,p_i))\), by dividing its range. Their difference gcd is bounded uniformly as \(\min(w,p_i)\to\infty\). If the sum in (3) divided by w diverges, keep one common gcd carrying a fixed fraction, translate by the individual minima and divide by that gcd. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test), positive addition gives an interval of width \(\omega(w)\), since the combined diameter dominates the summed counts and the endpoint losses are \(O(w)\). Restoring the bounded step and using the separate initial interval contradicts w. This argument is uniform over choices of the ordered lists.

## 4. Discarding high prices and spacing the boxes

On each arm the nonbare slots of maximum at most w have total maximum \(O(w)\), and only \(O(1)\) slots have maximum above w. Use [the independent list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) directly on that terminal route with Z. If necessary increase the numerical bound w to at least one.

In the case (2) only \(o(n)\) indices have \(p_i>w\). Otherwise take arbitrarily many boxes with assigned tips on both axes separated by amounts much larger than all the \(o(n)\) localization radii and T. This can be done greedily to any fixed number, as each assigned site occurs just once on its axis. Avoid also the \(O(1)\) exceptional slots above w on each axis, at the cost of \(o(n)\) possible indices. The selected orders agree by the inversion comparison for the assigned crossings. The tails in every selected box have combined cost at most \(2p_i+O(w)=O(p_i)\). Consequently (3) bounds their number absolutely, a contradiction.

Keep the remaining linear list, now with \(p_i\le w\). Take closed intervals of radius \(2p_i\) about its assigned contacts in logical coordinates, one on each axis. More generally in this selection it suffices to have \(\max p_i=o(n)\). Avoid intervals containing any exceptional slot above w, losing \(o(n)\) indices. Greedily select in decreasing \(p_i\) subject to disjoint intervals on both axes. Each winner i accounts for \(O(p_i)\) indices since a discarded center lies within \(4p_i\) of the winner on at least one axis. Thus the selected boxes carry
\[
                            \sum_i p_i=\Omega(n).                 \tag{4}
\]
Every box lies within its two intervals and their selected orders agree by the inversion test, since each assigned crossing costs at most \(p_i\) logically. The summed physical uplift on all selected hulls is \(O(w)=o(n)\) by disjointness. Remove boxes with uplift greater than \(\delta_n p_i\), with \(\delta_n\to0\) sufficiently slowly. This loses \(o(n)\) total in (4).

In the case (2) all these boxes have admissible tails, and two initial boxes cost only \(o(n)\) of (4). This contradicts (3). Hence (2) on a linear sublist is impossible.


## 5. Components with many contacts

The remaining possibility, after subselection, has \(h_i\ge c p_i\) for some fixed \(c>0\) on a linear list. By reflection of the roles of the axes and another fixed fraction, at least \(c p_i/2\) different contacts are on X. In this case (1) gives \(p_i=O(T)\), including prices potentially higher than w. Apply the selection in §4 to obtain ordered disjoint boxes satisfying (4) with total uplift \(o(p_i)\) on the hulls of each box. The number of contacts is also \(O(p_i)\) by the geodesic span comparison.

In each box consider all paths between the ends of its X hull in the open component restored to all its contacts and incidences, with only a fixed physical lift of the X hull added. There are no Y rail edges for this test. Write \(m_i\) for the maximum.

If \(m_i/p_i\to\infty\) uniformly on a sublist carrying \(\Omega(n)\) in (4), these boxes already suffice. Indeed the linear terminal count gives \(\Omega(m_i)\) prices since at most \(O(p_i)\) sites could lack full stars. Also there must be a slot of diverging maximum in each open resource including its incidences, by the same marked slot bound as in §3. Otherwise the logical order there is \(O(h_i)\), with bounded slot maxima, and the added X lift contributes only \(O(p_i)\) further length. Thus use the first two boxes for a reserve and the entry adjustment as in §3. That proof gives (3) again for this family with these new menus. This is impossible since, with \(P_*=\max_i p_i=o(n)\),
\[
           \sum_i \min(w,p_i)/w
                       \ge\sum_i p_i/\max(w,P_*)\to\infty .
\]
Deleting two boxes loses only \(o(n)\) from (4).

We may therefore take a sublist still carrying \(\Omega(n)\) in (4) with \(m_i\le C p_i\) uniformly. This dichotomy follows by taking successively larger fixed thresholds if no bounded threshold retains a positive fraction on any subsequence.

Discard all Y contacts from the **choices**. Take a spanning tree of the open component and attach its X contacts as pendant leaves by one incidence each. Make one fixed lift per tree edge, keeping a genuine tree. The logical geodesic comparison gives (3) of [the signed tree count](geodesic_tree_rank.md#2-signed-rank-on-a-geodesic). The physical uplift bound and the upper bound on \(m_i\) apply. Hence the X-hull path set \(A_i\) on just this tree and its rail segment satisfies
\[
        \operatorname{diam} A_i=O(p_i),\qquad
                     |3(A_i-A_i)|=\Omega(p_i).
\]
In particular the widths are \(\Omega(p_i)\) and the difference gcds are bounded uniformly. These actual edits meet the fan only on the assigned interval of X.

Form five successive groups of such boxes each carrying \(\Omega(n)\) in (4), leaving two additional boxes in each gap as possible pivots. This is possible since the largest individual \(p_i\) is \(o(n)\). Every group supplies a progression of width \(\Omega(n)\) and uniformly bounded step on its X interval. Indeed take one common difference gcd retaining a positive fraction of the summed prices in the group. Translate by minima and divide by that gcd. In [signed reserve growth](signed_reserve_growth.md#1-statement) take signed order three, a common height \(H=O(T)\) chosen large enough, scores \(r_i=|3(A_i-A_i)|\) of maximum \(O(T)\) and sum \(\Omega(n)\). We have \(T\log(2T)=o(n)\). Thus the central interval is obtained by genuine positive addition. Restore the step and extend with fixed X portions. Every group uses only its own distinct open components and its own X interval.

By [the single-arm reserve](fan_reserve.md), one of these groups lifts with an independent interval of diverging width: the two links in any gap are the assigned crossings of two distinct gap boxes, and the circuit is small compared with the total arm length. The reserve fills the bounded step, contradicting \(w=o(n)\).

This proves §1. The proof leaves open many passages sharing one original open component, visits by that component to C or the third arm, and repetitions of the assigned tips. It does not count support by a degree bound on the fan.
