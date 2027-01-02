# Signed comparisons on almost all small intervals of a long path

2 January 2027 UTC. This concerns the unrestricted problem, with no assumed progression denial in a terminal menu. We use the deleted cycles of [the density recursion](expander_donor_density.md#3-accounting-for-missing-starts-with-separately-lifted-cycles) to extend [the bounded-gcd price test](shared_edit_reserve.md#3-a-private-window-of-any-bounded-gcd) to **any fixed positive coverage fraction**. The power for the length of an individual interval is chosen after that fraction. In §4 we obtain a common deletion off all paths in the family for signed tests inside the remaining intervals.

## 1. Statement

Use the full physical hypotheses of [the reserve and asymmetric edit](shared_edit_reserve.md#1-asymmetric-activation), with their prescribed-edge, subpower-cost and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) inputs on genuine polynomial-length cycles in a simple dyadic-free graph X of order n. In particular these are applied in X, with subpower original low count and the rank, strict comparisons and bisection at order \(n\le2N\).

Fix \(0<a,c\le1\) and a positive integer g. There is a fixed \(\lambda=\lambda(a,c)>0\) for which the next statement holds at sufficiently large n. Let C be a simple cycle of length \(m\ge n^a\). Take edge-disjoint subarcs having mutually private lists of simple alternatives between their actual tips.

* Each list includes the unchanged subarc. Every price on the list is at most \(n^\lambda\), and the gcd of its differences is positive and at most g. This integer may differ from list to list.
* The interiors of different lists are disjoint and miss all other tips. At one subarc the alternatives may meet the original subarc freely but avoid the rest of C except at that subarc's own tips. Subarcs may have a common endpoint. Every simultaneous selection gives one true simple cycle.

Then the subarcs together cover **fewer than \(cm\)** original edges. The same result holds, with possibly smaller \(\lambda\), on a simple m-edge path whose endpoints have ambient X-distance \(n^{o(1)}\), using the same path-relative privacy. The result requires no diameter condition on the other sites.

## 2. A stop with few surviving whole intervals

Choose a fixed integer j with \(c(3/2)^j>1\), and take
\[
              \chi=1/(300(j+1)),\qquad \lambda=a\chi/20 .
\]
Suppose a cycle as in §1 had at least the indicated coverage. Maximize every interval initially on its own list. The total length and the covered fraction do not decrease, since only covered edges are added in the length calculation. The same alternative lists are available relative to the new longest sections. All further transfers preserve the convention of a longest current option.

Use a current cycle of order M and coverage \(d\ge c\), with \(M\ge n^{a/2}\) as verified below. Every interval has maximum price at most \(n^\lambda\le M^{\chi/10}\). Choose the greatest dyadic D through \(4M/5\), so \(D>2M/5\), and \(G=\lceil M^{1-2\chi}\rceil\). Apply [the asymmetric start and first stop](shared_edit_reserve.md#3-a-private-window-of-any-bounded-gcd) with comparison scale M and one bounded network giving g consecutive changes, at an initial insertion exponent below \(\chi\). A prescribed edge keeps that network usable. The final length \(m'\) and total number V of inserted edges, counting the first activation and every edit, satisfy
\[
                       2G<m'-D\le3G,\qquad V=O(M^{7\chi}).
\]
Indeed take initial loss allowance below \(1/8\). The activated order is then above the stop range and at most \(M+M^\chi\). In [the tunable edit](edit_target.md#1-a-tunable-edit) every order before this stop is comparable with M and the same G fits. Each later insertion costs at most \(O(M^{-1+7\chi})\) times the deletion at its step. Sum by net loss.

Discard every interval whose support, including its ends, meets an endpoint of **any** inserted edge in this whole sequence, and those meeting the bounded reserve or its ends. This costs
\[
                       O_g((1+V)n^\lambda)=o(M)
\]
covered edges, since a site occurs in at most two supports. An undiscarded interval stays whole until its first edge loss, when every edge of that interval disappears together. Indeed at an internal contact between a surviving and a deleted edge the new cycle would require an insertion. In particular any such window present at the stop still admits every option. Every newly visited vertex besides those of the starting cycle was paid by an insertion.

If \(M^{1-\chi/2}\) edges of such intervals still survive, one common gcd \(d_0\le g\) has excess cardinality sum
\[
                           K\ge M^{1-\chi/2}/(g n^\lambda).
\]
Write W for the sum of maximum savings in this class of intervals and b for the greatest individual saving. Thus \(W\ge K\gg G\), \(W\le M\), \(b\le n^\lambda\). Reflect all lists at the chosen maxima and divide by \(d_0\). By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test), multiplying back gives every multiple of \(d_0\) between losses of
\[
                           12 b W/(d_0K)=o(G)
\]
at each end. Use the bounded reserve to make the required saving to D divisible by \(d_0\). That saving is in the indicated range and is available independently of the correction because every retained support misses the reserve and its ends. This gives a true dyadic cycle. Consequently just \(o(M)\) edges of intervals survive the stop.

## 3. Transferring a whole interval to a shorter cycle

For each change of cycle take the edge symmetric difference, partitioned on its edges into simple cycles. Use the members of all these partitions separately. The sum of their lengths, counting multiplicity between steps, is
\[
                       M-m'+2V\le 0.61M
\]
eventually. Their number is at most \(2V\). In fact a member with no inserted edge would have to be the whole earlier cycle, so the rough bound holds even for edge-disjoint old and new cycles. Ignore unchanged steps.

Charge each undiscarded interval at its first disappearance to one member of that step. Such a member has the **whole** interval, since all its edges were deleted and every internal site has degree two in that symmetric difference. Moreover every alternative is available there. The member uses only old sites of the original current cycle or sites of inserted edges, and none of the latter can hit an assigned support. This statement applies even if a member uses earlier inserted edges. No simultaneous placement on two different members is needed.

Drop the members of order below \(M^{1-9\chi}\). Their total length is \(O(M^{1-2\chi})=o(M)\). The retained members carry at least \((d-o(1))M\) assigned edges and have total length at most \(0.61M\). Thus one member is a genuine cycle with assigned fraction at least \(1.5d\). On that new cycle the assigned intervals are edge-disjoint proper arcs and satisfy all the same assumptions. In particular the condition on a **current longest** choice still holds even if the arc was reversed.

Start over with this member. At all j successive steps the order stays at least \(n^{a(1-9\chi)^j}\ge n^{a/2}\). Each step uses only the uniform polynomial-scale geometric inputs. At the end the density would exceed one. This contradiction proves the cycle assertion.

For a path use a simple shortest return between its ends of cost \(n^{o(1)}\). Discard every assigned interval meeting this return anywhere in its support, including its ends. The cost in coverage is at most \(O(n^{\lambda+o(1)})\). Consecutive hits of the return along the old path split it into subpower many sections. Each long section closes with the portion of the return between its actual ends, since there was no other return hit internally. No undiscarded interval in that section meets any part of the return. Sections below \(n^{a/2}\) edges together cost \(o(m)\). Thus if the covered path fraction were at least c, one long section gives a cycle of length at least \(n^{a/2}\) at covered fraction at least \(c/3\). Take the window exponent for that pair of parameters, decreasing it below \(a/4\). This proves §1.

## 4. One simultaneous signed test on each retained interval

Fix \(a>0\), an arbitrarily small fixed \(c>0\) and fixed g. Take a disjoint family of simple paths in X, each of length at least \(n^a\) and with ends at subpower X-distance, with uniform bounds. Simple cycles may also be used. Let m denote their total length. Let \(t=n^{o(1)}\) be a positive integer. For some fixed \(\xi>0\) divide each path or opened cycle into successive disjoint intervals of \(L=\lfloor n^\xi\rfloor\) sites, allowing gaps and a last remainder. In the following statement sum the losses of full intervals, leaving any initially omitted sites aside.

There is a set Z off the entire family with
\[
                                 |Z|\le m L^{-1/2+o(1)}.
\]
Except on intervals covering at most cm edges the following is true simultaneously. On one intact interval I, use **every** simple path between its original ends which avoids Z and the entire path family outside I, and uses at most \(\sqrt L\) sites outside I. With S the set of lengths on that list,
\[
                           t(S-S)\cap[1,g]=\varnothing .        \tag{4}
\]
The same conclusion concerns prices of individual internal replacements with both exterior flanks inside I fixed, including any prescribed orientation. The test gives no assertion at two different end pairs without a real common extension.

Indeed start Z empty and process the intervals in any order. At a failure use at most \(2t\) witnessing paths and the unchanged interval. This list has positive difference gcd through g because that integer divides the indicated positive sum. Add all used off-interval sites to Z before later tests. This costs at most \(2t\sqrt L\) sites per failure. All chosen lists have mutually private supports. Their prices are through \(L+\sqrt L\). Choose \(\xi<\lambda/2\) using the preceding path and cycle statements at a,c. The failed intervals cover fewer than the stated amount even on each path separately. Enlarging Z preserves the tests on all other intervals. This proves the assertion. In a single fixed path test one may permit visits to other paths, paying all sites off that one path in Z. Such an enlargement does not supply a common cut off all those paths.

## 5. Consequence for chords at a fixed power

In particular take a polynomial path of length m with close ends. At each fixed positive fraction c, for some fixed \(\xi>0\) fewer than cm positions can be incident with nonpath edges to another site within coordinate distance \(n^\xi\) on that path. Here is the count. Take the exponent of §4 at coverage loss below \(c/10\), with \(g>10/c\), then choose \(\xi\) less than half that exponent. Tile by its full intervals, omitting the positions within \(n^\xi\) of an end and the last remainder at cost \(o(m)\). In a surviving full interval each proper chord of price one has old span s with \(s-1>g\) by (4). To count *all* such chords with small signed changes, use [the short-contact proof](shared_clock_chords.md#2-multiplicity-at-a-pair-of-bins) as follows.

Divide that interval into bins through \(h=\lfloor g/20\rfloor\) sites. A fixed pair of bins costs at most two chords. In the proof there only **two** differences are needed for equality of small coordinate changes, and one difference at the reversal. Within a bin there is none. A dense simple graph on the bins still gives the [small support test](shared_clock_chords.md#5-a-small-signed-test-with-three-branching-sites). It uses only the sites and edges on this interval and its chords. All real options therefore meet the size requirement of §4, and the final identity uses two differences. Take \(t=2\) or larger. This gives \(O(L/g+1)\) chords per retained interval with absolute coefficient. Choose g sufficiently large after fixing c to absorb that coefficient, before using §4. Since Z was entirely off the path it cannot hide any of these chords. This proves the claim. It also applies on cycles with circular span, cutting at any one point and paying the adjacent positions.

[Finite checks](shared_positive_windows_check.py) and [receipt](shared_positive_windows_check.txt) test the disappearance of whole intervals, symmetric-difference accounting and finite exponents. They do not test the ambient reserve hypothesis.
