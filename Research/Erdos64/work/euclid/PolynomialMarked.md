# Polynomial prices with the extra test at blocked poles

2 January 2027 UTC. This transfers [PolynomialClean](PolynomialClean.md) to the two successive packings in [SecondPacking](SecondPacking.md). In this note e counts exceptional **sites**, not an edge. The two original poles can be blocked or free in any combination. Paths in the shifted-distance exclusion must avoid the blocked poles; exceptions other than those poles are allowed internally.

## 1. Result

Under [MarkedClean §1](MarkedClean.md#1-statement) with e exceptions, k different prices, maximum m and minimum d, impose the following **additional guard** at each blocked pole x.

> No simple path starting at x, with all later sites internal to F and ending at a nonexceptional internal bivalent, has length \(2^j-1\) for \(j\ge1\).

The test forbids a single edge as well. It need not cover paths through the other original pole. Then one has
\[
     \boxed{\quad m\le M(k,e)=10^{400} k^{300}(e+1)^{150},
            \qquad d\le D(k,e)=M(k,e)/k^2 .\quad}               \tag{1}
\]
This uses the same finite inputs as PolynomialClean plus the indicated extra guard. The guard is on the original network throughout; it will be invoked only for a descendant whose other pole is interior to that original network. We give the modifications in detail, especially where a changed constant-price expansion need not be a simple path.

## 2. The two rigid estimates

Use \(K=k+e+20,\ P=10^{90}K^{100}\). In a rigid node with this data the following hold.

* On a maximum traversal the sum W of the maxima of traversed **nonconstant** links satisfies \(m-W\le m/K^5+P\).
* At a saturated rigid node the common length outside its saturated link is at most P. There is an actual bypass, of price at most P plus the largest minimum of any *other* nonconstant child, taking zero for an empty list.

Here are the checks of [RigidRemainder](RigidRemainder.md). For the first estimate use its same r with the enlarged K. Charge separately constant traversals containing an open exception or incident to a blocked pole. There are at most \(e+2\), costing in total at most \(10^{12}(e+2)^4\) by MarkedClean §2 on each. Also exclude the \(2r\) terminal margins, at most e exceptional anchors, the ends of at most e chord expansions containing an open exception, and all at most \((k+1)e\) anchor contacts of components containing an exception including their incident expansions. The short and long matching counts still use only actual price sets. Thus any remaining exact chord and the three-position test avoid the blocked poles. In counting the other sites remove the open parts of the nonconstant traversals first; only k or fewer runs have to pay for a final incomplete triple. These terms fit in the stated bound. If r is at most three the additive P already suffices.

For the saturated case, the three-edge test and the two equal-path impossibility use only positive weights. In the incident case of RigidRemainder §2, every expanded link of the skeleton minus the common site x has constant price, since each is on a y,u through route. These expansions need not be paths if they contain exceptions. The inherited blocked poles and exceptional expansions require precise accounting. For the removed common site x no such link survives. Any other inherited blocked pole is the terminal y of the constant test and is kept **blocked** there. The interior of an unused link at y has no exit of its own to x, since the expansions are private. A removed component touching x meets the chosen y,u path either at a skeleton vertex counted by the single-hub test, or in an already charged used expansion. In fact an off-path portion inside a used expansion cannot exit through an internal point to a different expansion. At most \(100K^4(k+1)\) skeleton sites need payment, as in the earlier argument.

To avoid requiring the expanded graph after deleting x to be 2-connected, retain the whole expansion of the y,u path and all off-path components that do not touch x, where unused incident links to x are removed first. More explicitly take the 2-connected **skeleton** minus x and the skeleton y,u path. Retain its chords and every whole component off the path except those with a vertex adjacent to x. Attach all their original links and keep **entire** expansions on every retained link. The retained skeleton completed at y,u is 2-connected, since a surviving off-path piece after any deletion must reach the skeleton path. Expansion by two-terminal networks preserves this property when the parent path has more than one edge; if only the single y,u link remains, its own completion suffices. It has constant through price. A site on this retained test whose incidence was lost is a skeleton path vertex paid as above: a direct neighbor of x, or a contact of one of the discarded components. A label y or u itself needs no degree repair. This formulation charges the original e exceptions and the indicated skeleton sites only. Apply the one-price bound of MarkedClean §2 with the indicated inherited pole if present. This bounds the exterior length by
\[
                        10^{12}(e+100K^4(k+1)+2)^3 .
\]
Use the same bypass from a third neighbor. A constant third link costs at most \(10^{12}(e+2)^3\). A variable third link is counted at its own minimum.

In the independent three-edge cut case use the same two completed shores and their actual constant route sets, with at most one additional internal exception at the third cut end and an inherited blocked pole where applicable. The internal skeleton of each shore is 2-connected. Its expansion preserves 2-connectivity: an internal deletion in an expanded link can leave only portions reaching a pole, and the other way around the skeleton still joins both poles. For deletion of a skeleton vertex, each incident expansion remains connected to its other end. Thus its constant bound applies with at most \(e+1\) exceptions. Only the lengths are needed here. For the bypass, the two different prescribed pairs in a shore can require a longer path. Use instead the following bound on its whole logical size.

The shore's y,u prices are constant and every edge lies on a y,u path. Hence every internal expansion has constant price at most \(10^{12}(e+2)^3\). Every simple cycle of the weighted shore costs at most twice its constant y,u price by disjoint approaches. Any simple path in the shore with the expansions at these fixed prices has length at most the square of that circumference bound by the elementary vine proof in RigidPrices §5, applied to the actual expansion. This bounds the two access lengths at the third cut even in the blocked case. Their sum and the constant price bounds fit inside P.

If every other link is constant, replace the saturated child by a unit price for the nominal test of RigidRemainder §2. Use its two local margins to avoid the changed edge in the short clean comparisons, in addition to the earlier exceptional payments. The first estimate in this section, with the same derivation at \(k+1\) and W zero, bounds the nominal maximum by P. For clarity the additive terms before absorption here are bounded by \(10^{50}(K+1)^{60}\): the long matching costs at most \(10^{30}(K+1)^{40}\) occurrences charged at most \(10^4(K+1)^5\) apiece, the constant exceptional traversals cost at most \(10^{12}(e+2)^4\), and the extra unit test costs at most fourteen sites. No clean-strand assertion on a network containing the modified edge is needed. This finishes both rigid estimates.

## 3. Simultaneous induction

At \(k=1\) use MarkedClean §2. Let \(k\ge2\) and induct on all smaller cardinalities, at every exception budget. Bounds may use the whole current e at each child. Write \(M=M(k,e),\ D=D(k,e)\).

At a node of cardinality k without a saturated child, we have
\[
               m\le M(1-1/(2k)),\qquad d\le D(1-1/(2k)).
                                                               \tag{2}
\]
Indeed use [PolynomialClean §2](PolynomialClean.md#2-initial-estimates-in-the-simultaneous-induction) with powers 298 and 300. For variable traversals the applicable sum with exponent a is at most
\[
            10^{400}(e+1)^{150}
                   ((k-1)^a+\mathbf 1_{k\ge3}2^a).
\]
Constant traversals in a rigid node are already charged in §2. At a series node their runs between nonconstant links are themselves constant networks, with the relevant exceptions and pole restrictions. The whole cost of these runs is at most \(10^{12} k(e+2)^3\). For a parallel node use just one child at a time. As before, in the rigid case first infer \(m\le2M\), then use the same skeleton route at the minima for d. For either target the sum of \(P+10^{12}k(e+2)^3,\ 2M/K^5\) and the possible \(2^a\) term with its coefficient is below \(D/(4k)\) for the minimum calculation, and below \(M/(4k)\) for the maximum calculation. This uses \(k+e+20\le (k+20)(e+1)\) and \(2k^3/(k+20)^5<1/16\). The minimum bound in (2) still holds at every saturated rigid node by the second estimate of §2. It holds at every parallel node having a child of smaller cardinality.

Suppose now that \(d>D\). On the way to a saturation at a parallel node, each saturated series movement costs at most \(U=2\cdot10^{12}(e+2)^3\), covering both flanks by the one-price bound. The total cost of the first \(e+4\) such steps is below \(D/(8k)\). At any node reached this way the rigid and small-child cases are excluded by (2), using the same k,e upper allowance throughout. Hence all branches of a high parallel node have the full palette, all are series, and they all lead to a saturated parallel grandchild. Follow the continuation with fewest internal exceptions for at most \(e+1\) steps, reaching zero. If both blocked poles persist, one further movement loses at least one of them since the series branch has another link besides its saturated child.

We may use one further step at zero exceptions, so that either neither pole is blocked, or the sole blocked pole x is still present and the other pole is **internal to the initial F**. Indeed a continuing series movement while x is fixed must move the other pole to a fresh site. If both initial poles were lost, neither can ever return. A blocked pole still present must be one of the original ones. The added cost still fits in the \(e+4\) steps above.

With no blocked pole use [PolynomialClean](PolynomialClean.md) at this new occurrence. The upper bound \(10^{200}k^{120}\) on its maximum is too small even for its remaining minimum. With the single blocked x use the next argument.

## 4. One blocked pole left in the interior test

This step is different from [the exponential proof](MarkedClean.md#4-larger-counts). A high minimum guarantees a long saturated descent, but the quantitative slack in (2) need not last down to the next dyadic level. We use the new guard instead.

Let y be the other pole of the resulting parallel occurrence. Its terminals have degree at least two there. It has a true internal bivalent by the at-most-two-bivalents estimate in [CleanPrices §5](CleanPrices.md#5-at-large-price-only-genuine-double-branches-remain); indeed its minimum exceeds \((12(k-1)^2+2)(k+1)+3\). Every such bivalent is a nonexceptional internal bivalent of the original network.

Add an edge from x to each internal bivalent. No edge duplicates an original one, by the extra test at length one. All sites now have degree at least three except possibly y. The order is strictly below N. Thus there must be a dyadic cycle. It uses x and at least one new edge. With two new edges the remaining path violates the shifted-distance exclusion **avoiding** x. It misses the other original pole because that pole is not in this occurrence. With one new edge the remaining path starts at x, stays thereafter internal to the original network and violates the extra test at length \(2^j-1\). No option is possible. This proves the required bound on d.

Finally descend from the original cardinality-k node to an unsaturated node through any saturated links. The width has not changed. Inequality (2) at the final node, still using the original budget e, gives width at most \(M(1-1/(2k))\). Add \(d\le M/k^2\) and use \(k\ge2\). This proves (1).

### Inductive guard check

Only nodes of smaller cardinality were estimated by the induction on k. Each retains a subset of the blocked poles. Whenever the extra test is needed in such a child, every vertex of the tested path after its blocked start is internal to that child and therefore internal to F. Also, when a blocked pole is removed from an occurrence by passing to its child it is absent from the child graph, including every edge expanded there. Thus the one- and two-edge arguments at the exceptional pole cannot pass through a second blocked site. No assertion of the polynomial bound for an arbitrary blocked-pole network without the extra test is made.
