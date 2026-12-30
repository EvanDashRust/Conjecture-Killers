# A short common interval of origins forces almost double the bypass deficit

30 December 2026 UTC. This is a local extension of [individual clearance](individual_clearance.md). The arms may intersect the bypass arbitrarily often. Its old span can be arbitrarily large relative to the price of the arms. We use score only, so the local statement requires neither an arithmetic menu nor a hypothesized smaller-order comparison.

## 1. Four origins

Let C be a maximum-score simple circuit in a finite simple graph with each step of score at least one. Let I be a C arc from a to b containing y strictly inside, and Q a proper C-ear from a to b. Write
\[
                           g=w(I)-w(Q)\ge0.
\]
Take at least four proper C-ears from distinct origins \(x_i\) to y, disjoint from one another except at y and each of score \(D_i\ge D\). Call them arms. The origins avoid the strict interior of I, but either end of I is allowed. Assume all pairwise distances between origins **along the complementary arc** are at most \(\delta\). It suffices to have cyclic score distances at most \(\delta<D\), since a short arc between the origins cannot contain y by score maximality of C.

Then
\[
                         g\ge 2D-2(2\delta+4)^2.                  \tag{1}
\]
There are two useful variants.

* If each arm has at most h logical steps, then \(g\ge2D-2h\delta\).
* More generally, let \(L_i\) be the sum on arm i of the scores of its steps **strictly greater** than \(\delta\). Then \(g\ge2\min_i L_i-\delta\).

For example, four origins with \(\delta\le\sqrt D/16\), \(D\ge1024\), rule out \(g\le D\). At bounded h one may instead use \(\delta\le D/(4h)\). In the mixed-score application a logical slot of large score is **one step** in these statements. Its internal physical order is irrelevant.

## 2. The return core of the bypass with the arms

If two arms miss the open interior of Q, replace I by Q and the intervening complementary gap of those two origins by their arms through y. This gives a simple circuit even when the two deleted arcs share a boundary endpoint. In the case of complementary arcs with both endpoints in common, Q and the two arms themselves make the circuit. The added arm score is at least \(2D\) and the old gap cost is at most \(\delta\). Hence \(g\ge2D-\delta\), proving all the assertions in this case.

There remain at least three arms meeting the open interior of Q. Use just such arms. Let \(t_i\) be the **first interior hit from y** on arm i, equivalently the last open hit from \(x_i\). Its remaining arm tail to y has score at most \(g/2\). Indeed this tail and either Q portion back to a or b give proper C-ears. The two old portions of I to y cost at least the respective new scores. Add these inequalities. This test works even if \(x_i\) is a or b.

Retain just the path \(Q^\circ\) after dropping its two endpoints, and the initial arm portions \(A_i\) from \(x_i\) to \(t_i\) inclusive. Use the union of these edges, not an induced subgraph. Call this graph S. Its only sites on C are the indicated origins. Each is a leaf, including an origin equal to a or b, since the Q edges incident to its endpoints were dropped. The \(A_i\) are disjoint including ends. Every simple path in S between two distinct origins has score at most \(\delta\). It meets no other origin internally, so it is a proper C-ear and one can replace the old complementary gap.

Take the return core K in S on these leaves, the union of all simple paths between distinct ones. The core is connected. Adding an auxiliary vertex adjacent to every leaf gives a 2-connected graph, since after deleting any original vertex each other site can still reach a surviving leaf by following one side of a defining path. Every component of \(S-V(K)\) attaches to just one site of K, by [the return-core property](r2.md#the-return-core-and-a-separator-lemma). Directly, two distinct attachments have disjoint links within K to different leaves by the 2-connected augmentation, so connecting the attachments outside would put more sites in K.

The intersection of \(V(K)\) with \(Q^\circ\) is a nonempty interval along that path. Indeed some Q vertex is required to connect distinct arms, and leaving the core and then returning to it would use two different attachments of one outside component. In particular **at most two** of the \(t_i\) lie off K. Each open end portion of \(Q^\circ\) beyond this interval lies in one off-core component. Two different \(A_i\)'s going from their origins to sites of that portion would have to visit its same unique attachment. This is impossible by their disjointness.

For a remaining \(t_i\) in K the entire \(A_i\) lies in the core. It cannot leave K and return. No edge of S joins two core vertices without belonging to K, by the same two disjoint links argument. In particular every step of this entire prefix has score at most \(\delta\), since it occurs on some defining path of K.

## 3. Length of the long prefix

The 2-connected augmentation has circumference in score at most \(2\delta+4\), giving its new edges unit scores. Indeed a cycle through the new vertex has score at most \(\delta+2\). A cycle missing it admits two paths from it with distinct first hits and disjoint except at the new vertex. Keep the longer cycle arc between the hits to see the same upper bound on half the circumference.

The [elementary vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits) gives a score bound of \((2\delta+4)^2\) on every simple path there. The argument works directly with positive scores at least one: the covering cycle and each omitted interval have score bounded by the circumference, and the number of bypasses is at most the score of the covering cycle. This is the only quadratic loss.

Thus the arm with its last open hit in K has score at most \((2\delta+4)^2+g/2\), proving (1). A prefix consisting of at most h steps has score at most \(h\delta\) instead. All steps of score greater than \(\delta\) on this particular arm belong to its final tail, so their total is at most \(g/2\). Together with the two-miss case this proves the two variants as well. More than one arm can meet Q repeatedly. No simplicity claim is made for a union of full paths chosen at different tests.

## 4. Counting consequences at one receiver

In a family of arms to a given y to which the *same* I,Q apply, at most three origins fit in each score interval of length \(\sqrt D/16\) for \(D\ge1024,\ g\le D\). For variable arm scores and different witnesses use the following version. Given a subfamily whose origins all lie in an arc of length \(\sqrt D/16\), if I contains none of them strictly and \(g\le D\), there are fewer than four members of score at least D.

Even if only each individual arm has such a witness, at most six of them can have their origins on one such short arc J. Suppose there are seven. Use the witness at the fourth origin in order on J. The arc J misses y. The complement of the witness interval's strict interior contains this fourth origin. In the linear order of the rim opened at y that complement is an interval. If J is cut by both ends of the complement and neither side of the fourth origin in J is wholly retained, the complement is contained in J. This is impossible: Q has score at most that of the complement by the other one-ear comparison. Also \(w(C)\ge2D\) by any one of these arms. Therefore \(g\ge w(C)-2w(J)>D\). One entire side in J is consequently retained. This puts the fourth origin and the three on that side outside the strict interior of I, contradicting (1).

Here an individual witness means that its arm's origin is outside the strict interior of I, the receiver is strictly inside it, and its deficit is at most D. In a shell \(D\le D_i<2D\) with individual \(g_i\le D_i\), split into a fixed number of narrower geometric shells \(E\le D_i<5E/4\). Use \(g_i\le5E/4\) for the median argument. Its proof still works with \(\delta=\sqrt E/16\) or, for h steps, \(\delta=E/(4h)\), since \(2E-2\delta>5E/4\) and the common-arm estimates contradict these deficits.

In particular the analogous count is at most six per arc of length \(E/(4h)\) for at most h logical steps. It is at most six per arc of length \(\delta\le E/8\) for arbitrary step count if the steps of score greater than \(\delta\) on each arm have total score at least \(3E/4\). The last assertion uses the second variant of §1. The distinction is between the number or scores of the logical steps and the number of true edges used inside a slot.

The [finite check](check_bypass_core.py) and [receipt](check_bypass_core.txt) test the return-core assertions for a model of arbitrary repeated intersections. They do not verify the asymptotic inputs of the companion counts.
