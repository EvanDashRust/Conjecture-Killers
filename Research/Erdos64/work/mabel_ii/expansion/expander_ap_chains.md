# The complete-parent fold pays for the number of nested chains

2 January 2027 UTC. This closes the remaining single-power case of [the unused-pole calculation](expander_ap_poles.md#7-what-near-saturation-forces) under a common price and exterior budget. The pole comparison of a *larger* parent need not succeed. Its failure is precisely what bounds the number of disjoint branches. The arm comparisons on the new paths take place inside the successful **unused** alternatives separately.

## 1. Statement

Use [the signed two-terminal setting](expander_ap_poles.md#1-setting), in particular (1) there at an arbitrarily large fixed g. In the aggregate let different bare networks be disjoint outside the actual common exterior Y. Every required decoration is a true full arm, meeting the networks and the other decorations only at its designated base and at Y, allowing the actual contact incidences to different labels. Count as usual the individual decoration at a bare bivalent only once. Use the [clean signed service](shared_signed_service.md#clean-pieces) on each individually successful folded unused alternative. The original host has order \(n\le 2N\), with the strict numerical comparison below N.

Use H to bound the prices of the power offers in [the first image test](expander_ap_poles.md#6-paying-several-failures-at-one-pole) and those given by clean service inside the selected unused alternatives below. This is an **additional price bound**, not implied by an upper bound on the ordinary pole-to-pole prices. Let b be the number of maximizing rails of total length m and y the cardinality of Y. In particular assume the enlarged lists of actual labels in [the repeated-pole charges](expander_ap_poles.md#3-fold-the-unused-interiors-separately) still admit the indicated strict-order projections. It suffices that \(y\ln^2(2n)=o(m)\).

Then on the original maximizing rails all but
\[
             O\big(m/g+b+y\ln^2(2n)+(b+y\ln(2n))H\big)           \tag{1}
\]
sites can be supplied with powers to actual labels, using the offers and matching convention of the pole calculation. In fact,
\[
             \boxed{\quad m\ll b+y\ln^2(2n)+(b+y\ln(2n))H
                          \quad}                                 \tag{2}
\]
at all sufficiently large fixed g. The coefficients in these estimates can be absolute. No degree tie-break on the original graph and no geodesicity are needed.

Indeed denote the error scale in (1) by E. The preceding proof, through [the matched intervals](expander_ap_poles.md#7-what-near-saturation-forces), leaves a family of nested-or-disjoint matched intervals with different endpoints, covering all but \(O(E)\) sites. At each there is one unused alternative U at a visited parallel parent with the following properties.

1. U with the decorations at its internal bivalents has a successful individual fold of strict order. One of its poles v has exactly two ordinary incidences into U. It has a rigid last block with a path link through two at v, so the **ordinary through maximum** r of U exceeds g.
2. The chosen traversal of the parent on the original rail contributes at least one additional incidence at v, different from both of those in U.
3. U has at least three internal bivalents with decorations. These are actual internal bivalents also in the complete parent since U has no other contacts to it.

Only these three consequences are used below. In particular there is no requirement on which side of each ordered interval has its high endpoint.

## 2. Count the leaves using the whole parent

Make a forest by containment on each original rail. Proper descendants have both tips strictly inside the ancestor because we retained a matching. Incomparable intervals are disjoint even at tips. In the visited decomposition their **entire parent occurrences** are disjoint: incomparable interiors lie in expansions with disjoint interiors, and a shared site would have to be one of their tips. A nontrivial visited descendant is traversed within its ancestor. This also shows that strictly nested matched intervals have their parent occurrences in the indicated ancestor order.

For a leaf of this forest restore its **whole parallel parent**, keeping all its alternatives, including the one carrying the original P portion. Restore all decorations of the internal bivalents. Individually identify its Y contacts into one z. The complete parent has at least three ordinary incidences at v and at least three incidences at z, by properties 2 and 3. Every internal site is full: in the bare expansion every internal site already had degree at least two, and those of degree two have their restored arms. The boundaries have been precisely the two poles of this subnetwork. No decoration at either boundary pole is used. In the absence of a duplicate, only the other pole can be below degree three. Its degree is at least two by parallelism.

Consequently at strict order the fold must fail. A duplicate supplies a two-edge path between different actual labels. A dyadic cycle uses the merged z and opens to a power path between different actual labels, since otherwise there was a dyadic cycle in the true host. These physical paths have private interiors off Y across different leaves. This last assertion permits a path through either or both parent poles. They were taken in **different disjoint parent occurrences**. At most a bounded number of leaves require omission because the comparison order is not strict. Indeed, each such leaf uses at least \(N-1\) sites off Y, so there are at most four for \(N\ge2\).

For each fixed price the projected list has at most \(2y\) members by [the equal-power projection](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests). Thus the number of leaves is at most
\[
                           O(1+y\ln(2n)).                        \tag{3}
\]
A single expensive failure on an ancestor was not charged at every descendant. Only a disjoint antichain was tested.

## 3. Open alternate passages along each chain

Partition the matching into chains by continuing a node to its child only when it has exactly one child. End the chain at every branch or leaf and start a new one at each child of a branch. This gives at most twice the number of leaves in all. Write \(I_i=[a_i,c_i]\) for the intervals in one chain, in order from outside in. Use **the maximum ordinary traversal of the unused alternative** at each i. Follow the first from \(a_1\) to \(c_1\), the second from \(c_2\) to \(a_2\), and continue alternating. Between successive traversals take the corresponding old P portion on the right or left side.

This is one simple path. The right joins are disjoint, the left joins are disjoint and all joins occur outside the innermost pair of ends. Each used passage is open off the rail and off all the other unused alternatives. The new paths are also disjoint across chains. For chains below a branch this holds since the parent chain stops at that branch and uses no old rail site strictly inside its interval. Different branch children have disjoint intervals. No original endpoint is required for this path: it can end at the innermost pair and need not return toward the outside.

Write R for the sum of the through maxima over the matched alternatives, and L for the total edge count of the new paths. The real rail segments used as connectors cost in total at most m. If s is the number of matched pairs,
\[
                   g s\le R,\qquad R\le L\le R+m .             \tag{4}
\]

## 4. Service and the second image count

The ordinary prices through U all extend on fixed exterior sections to prices in its original two-terminal network. In particular they satisfy (1) of the pole calculation, even though the alternating chain need not itself extend to the terminals. Apply [clean signed service](shared_signed_service.md#clean-pieces) on each U with its own successful fold **before undoing its labels**. The theorem applies to any maximizing traversal there. This costs at most \(100r/g\) omitted internal sites on a passage of r edges. Restoring each chosen final incidence gives a power at that same base to a true Y site. The supports miss both poles of the respective U and every other selected U. Thus their intersections off Y across all the new rails still cost at most a matching of pairs of offers within individual traversals.

The number served is at least
\[
                        R-s-100R/g\ge(1-101/g)R .
\]
Use one power per served site, giving two images. The matching deletes at most one entry per conflicting pair. Thus at least \(1.5(1-101/g)R\) entries survive. The [two-image upper bound](expander_finite.md#7-paying-for-all-original-low-sites), on the whole list of these disjoint paths, gives
\[
             1.5(1-101/g)R\le L+O((1+y\ln(2n))H).
\]
Indeed the number of different coordinates is charged per **chain** by (3). Every equal-power projection is on the common Y, so the packing error per power is paid only once. This step no longer uses any upper bound on available powers per station, as just one was kept.

By (4), \(R=O(m+(1+y\ln(2n))H)\) at sufficiently large g. Hence \(s=O(E)\). Since only \(O(E)\) sites remain outside the matching, \(m=O(E)\). Absorb the term \(O(m/g)\) by fixing g above the absolute coefficient. This proves (2), with the term \(H\) absorbed by bH on every nonempty instance.

For the coverage formulation (1), already in the matching calculation one has \(f-h=O(E)\) with f the number of failures and h the number of opposite receivers, and only \(O(E)\) pairs were set aside in obtaining the matching. Thus \(f\le s+O(E)=O(E)\). The successful sites have the stated original offers, keeping one per site when several were assigned there. The uniform price allowance on these offers remains a hypothesis. This proof does not turn a power cap times a much larger set of all exterior labels into a small error.

[Controls](expander_ap_names_check.py) and [receipt](expander_ap_names_check.txt) exercise disjoint chain openings, the simultaneous first-hit move and changing the direction of an access to test its last name.
