# A complete exterior test for all replacements of a fixed patch

This is the general form of the [simultaneous tree obstruction](simultaneous_exterior.md). It also works for patches with arbitrary internal cycles. The [linked-pairing criterion](finite_descent.md#a-criterion-allowing-different-pairings) gives exact lifting. Here the necessity direction gets **one fixed exterior for the entire family of possible replacements**. Thus the replacement may be selected after seeing the exterior, its orders, every path price and all simultaneous systems of returns. This is a finite test with no growing-order assumption.

## Criterion

Use k distinct labels, \(k\ge3\). Let K be a finite simple graph with no dyadic cycle in which each label is a leaf. Other sites are interior. A different patch F shares the same label set. It may omit labels and allow arbitrary degrees at the others. Both patches meet the exterior only at the labels. For the gluing take simple edges, treating any duplicated edge within the labels as an exterior edge.

Let Q be any perfect matching of a nonempty even subset of labels. For a patch B, let \(C_B(Q)\) be the possible sums of lengths of pairwise vertex-disjoint simple paths in B with those labels as ends. The internal pairing P of the paths is allowed to vary subject to \(P\cup Q\) being connected, counting a common edge twice. This includes the two-label case. Other unused labels can occur internally in F. They cannot in K, since they are leaves.

Fix a bound W at least k. Consider every F of order at most W counting all its labels. The following tests are equivalent.

1. F is dyadic-free internally and \(C_F(Q)\subseteq C_K(Q)\) for every Q.
2. Over **every** exterior for which the K gluing has no dyadic cycle, the F gluing has none.
3. The F gluing has no dyadic cycle on a particular exterior X, the **same X** for all F, constructed below.

For the implication from 1 to 2, decompose any new crossing cycle where it changes sides. Changes occur at distinct labels. Match the exterior segments by Q. The F pairing is linked to Q because the cycle is connected. Keeping the same sum of internal lengths in K gives one simple cycle of the same length. There is no collision at a label used inside the exterior routes, since the K routes can use labels only as endpoints. At least one label changes sides in a crossing cycle, since a cycle cannot meet both color classes of edges without an edge-color change. The two implications using X follow from the construction.

The same test covers a replacement that identifies two labels, as an automatic failure. The single exterior connection of price D between those labels closes on identification. This uses the ordinary convention that the exterior off its named labels is untouched.

## One construction

List every pair \((Q,w)\), \(0\le w\le W\), with \(w\notin C_K(Q)\). Call each such pair a test. Its matching consists of t label pairs, where \(1\le t\le k/2\). There is at least one single-pair test on every two labels, since w zero is absent. Let b be the total number of pairs over the entire list, counting repeats.

At each label grow a full rooted binary tree with one final leaf for each occurrence of that label in a test. The root is the label itself. There are at least two leaves, and all labels will be cubic in the K gluing. These disjoint trees together with K have total order n. Let
\[
              E=b(2n+W)+n+W+10 .
\]
Fix a power of two \(m_0>16k\). Use a different dyadic D for each test, with the smallest \(D_1>16m_0 E\) and each later one at least \(16m_0\) times the one before. For the t pairs in a single test give their routes, counting from label to label, the lengths
\[
        3D/m_0 \ \ (t-1\text{ routes}),\qquad
        D-3(t-1)D/m_0-w\ \ (1\text{ route}).
\]
As in the simultaneous tree construction, subtract the distances in the two assigned rooted trees and put a fresh private path of that remaining length between the two assigned leaves. Each private path has more than two edges. Let X consist of the rooted trees and these paths, omitting the K edges and interior sites.

For every test its designated label-to-label paths are pairwise vertex-disjoint, because the test is a matching. Their exact total is \(D-w\). Therefore a failure of the inclusion for F makes a simple D-cycle in the F gluing. The exterior witnesses use no further labels. An internal dyadic in F is already sufficient.

It remains to check K. A cycle using no private path would be internal to K. Every used private path is taken in full. For a cycle using some such path, take the largest principal D of the tests used. Ignore each final adjustment \(-w\) temporarily, calling the remaining summands the principal prices. Their sum within a test is exactly its D. Over all chosen private paths the actual cycle length differs from the sum of principal prices by less than E, since subtracting the two tree depths and w on each route and restoring all nonprivate edges of the cycle costs at most \(b(2n+W)+n\) in absolute value. The principal sum on all lower tests together is at most \(D/(16m_0-1)\).

* Using a nonempty proper subset of the largest test gives principal sum at distance at least \(D/m_0\) from every power. Without the last route it is \(3jD/m_0\) for some positive integer j, with nonpower multiplier. Powers below \(D/m_0\) are even farther away. With the last route it is above \(3D/4\) and at most \(D-3D/m_0\). Neither the lower tests nor the total error can close this gap.
* Using the entire largest test and any lower route gives actual length strictly between D and \(2D\). Indeed even the smallest possible additional principal price is at least \(3D_1/m_0>E\).
* If only the entire largest test is used, every participating label occurs just once among its paired ends. Thus in each participating rooted tree the only route to anywhere else goes to its root. A simple cycle cannot make a further excursion into a tree without a private path. The K portion must supply a linked system at Q. The only possible dyadic is D, so its price would have to be w, excluded by construction.

This proves the criterion. In particular, a universal procedure allowed to choose **some** bounded admissible patch for each dyadic-free K gluing can work over arbitrary exteriors only if there is **one** admissible patch satisfying the linked inclusions for all Q. Admissibility in this inference means a prescribed family of F depending on K and W, for example degree budgets at the labels. The result does not assert necessity when the class of exteriors is restricted to globally dyadic-free graphs meeting additional degree constraints.

## Degrees and topology

The exterior is subcubic and its contacts have degree two before K is added. If every component of K has at least three labels and after deleting any single site each remaining K component contains a label, the K gluing is 2-connected. The label trees are joined across every pair. Deletion in K away from the labels therefore leaves every site connected to the surviving system of labeled trees. Deletion at a label or in its tree leaves all other labeled trees mutually joined. Any subtree detached away from the deleted site has a route to a different label. Deletion within a private path leaves two stubs, with a route through a third label to replace the lost link.

Suppose the K interior has degrees at least three except possibly one bivalent. The [degree-restoring construction](simultaneous_exterior.md#restoring-all-degrees-through-any-fixed-threshold) can be applied to the extra bivalents of X while keeping K untouched. Its short-price argument only uses the high girth of the base and still applies. For a fixed \(L>\max(W,\max D)\), the resulting graph has the true minimum degrees, avoids dyadics through L, and **every failure of the inclusion for F still makes a dyadic through L**. The longer dyadic above L remains. The separate 3-connectivity check for trees uses their forest structure and is not claimed for arbitrary K.

The construction has two uses. For a positive descent, exhibiting an admissible smaller F passing all the linked inclusions suffices. For a negative local result, it is enough to show that none passes. A single adversarial exterior then defeats the whole bounded family. For the neighborhoods of an actual deleted bivalent and its two nonadjacent neighbors the latter conclusion follows without any search by [tree rigidity](tree_rigidity.md). This still leaves open a comparison using the full structure of an actual minimum.
