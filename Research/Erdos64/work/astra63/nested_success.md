# Ordinary high linkage and repeated labels must coexist

This is a consequence of [the successful-block proof](successful_block.md), together with a finite completion and an alternative circuit estimate. The completion can be iterated because the price hypothesis is hereditary for the actual slots. No fixed length is assigned to a virtual marker.

## Hypotheses and conclusion

Take a simple 3-connected logical skeleton opened at a distinguished edge. Use [the private physical slot model](general_pole_geometry.md#physical-bodies-and-decomposition) of a dyadic-free full body below N. Only assume the following quantitative condition, with fixed \(J\ge1,\delta>0\).

* Every slot whose maximum physical passage price p exceeds J offers all integers of an interval \([a,b]\) with \(b-2a\ge\delta p\).

This includes the lowest violations at any **fixed** control threshold. It also includes a bare skeleton. Take a longest physical projecting cycle and open it at a least-price slot as in [the route setup](high_route_access.md). Write X for the skeleton without the marker and the opening slot, A for the logical path sites, and m for the physical path order. Suppose the skeleton orders grow.

For \(Y_k=\{v:\deg_X(v)>k\}\) and ordinary vertex linkage including distinct ends, one has
\[
             \lim_{k\to\infty}\limsup_i
                     \frac{\lambda_{X_i}(A_i,Y_k)}{m_i}>0 .        \tag{1}
\]
In fact one can first delete any prescribed \(o(m)\) sites, use surviving starts and require the degree test **after deletion**. At the same time the [two distinct repeated labels](two_path_targets.md) are forced in the original graph. This proves a positive answer on the lower-bound side in this weighted regime. It precludes a vanishing linkage theorem here unless the growing family itself is impossible. It does not supply such a family.

Both demands occur on the same records. On a subsequence linearly many private approaches enter disjoint real regions. Each region has a high site of its own, and also two different exit edges to the repeated labels. For every fixed positive integer h one can require a hierarchy of successful regions of depth h, with arbitrarily large branching at each inner level. The physical orders strictly decrease along descent. The conclusion is for fixed h and growing systems.

## A circuit test that survives a fold

For any actual simple logical circuit Q in an opened body of this class,
\[
                        \sum_{e\in Q}p_e\le L |Q|,\qquad
                              L=J(1+1/\delta).                   \tag{2}
\]
Indeed, sum the indicated intervals on the large slots and singleton maxima elsewhere. A nonnegative excess would give a dyadic by independent passage choices around the simple circuit. Every length is at least three. Thus the large maxima have sum at most \(J|Q|/\delta\).

We specify why this simpler test suffices in the [weighted carrier argument](weighted_carrier_cut.md), which was stated using the signed circuit inequality. In its proof chain take nonnegative edge cost \(p_e/L\) and circuit allowance zero. We do not infer the original signed inequality from (2).

* Logical 2-degeneracy follows by restoring the slots of any minimum-degree-three subgraph. Summing (2) over a uniform even edge set split into simple circuits gives total maximum price at most L times the number of nonbridges in every subgraph. The [price cutoff](weighted_patch.md#logical-weight-and-the-price-cutoff) and [whole small region estimate](return_charge.md#an-entire-small-region) retain this bound. Where child sums are used, \(M_e\le2p_e\) since the sum of longest lengths of the children is at most \(p_e\), and each such length is positive. The bridge count is unchanged.
* The [marked patch proof](disjoint_weighted_patches.md) uses that aggregate estimate, bounded order at bounded passage price, prices bounded on cycles of bounded circumference, and the true intervals on the large slots themselves. Each holds here. In particular there is no assumed disjointness of choices at different incidences of a single cut vertex.
* The longest projecting cycle has at least its physical length divided by L in logical edges, and its least-price edge costs at most L. Bounded projecting circumference would bound every price and hence the physical order as in [the opening argument](high_route_access.md#the-path-and-a-hypothetical-failure). Every logical turn used in the weighted rank count is controlled directly by (2). Clipping, uniform integrability and the physical line argument use only the preceding bounds.
* In [the positive-part charge](high_route_access.md#prices-when-terminal-labels-repeat), for disjoint-interior paths P off the base with distinct ends on the base, the same even-set argument on positive terms gives
\[
          \sum_P\left(\sum_{e\in P}p_e/L-|E(P)|\right)_+
                        \le |E(\text{base})|.
\]
Terminal reuse on both sides is allowed when edges remain private. Thus logical steps still bound actual prices on the selected families. The off-system arm estimates use true physical longestness. Finally the [access interval calculation](successful_block.md#paying-for-the-access-separately) already uses the true intervals only. The separate test for a **smaller route violation** still needs the route theorem applied to the folded pole. It is unnecessary for (1).

Thus successful blocks are available with just (2) and the slot hypothesis that produced it, at fixed parameters.

## Finite completion of a successful block

Write B for the chosen logical block, v for its entry, and p,q for the logical inward ends of the two edges to the two labels y,z. They are different from v. Also \(p\ne q\). Otherwise deleting v and that one inward end in the original skeleton separates the nonempty remainder of B from the outside. The original block is large, with surviving external sites.

Use a fresh r and keep B, replacing the two edges to y,z by pr,qr, with their **original** slot expansions. Call vr the new virtual marker. The completed logical graph K is simple and 3-connected.

* When r is deleted, one further deletion leaves B connected, by its 2-connectivity.
* With r present, after at most two deletions each surviving component of B contains a surviving member of \(\{v,p,q\}\). Otherwise that component has no exit after the same deletions in the original 3-connected skeleton. The exterior has surviving sites. All these components reach r.

The marker ends have degree three in K. The actual opened physical body F has **no edge added for vr**. It is the successful fold, so is simple and dyadic-free. To check the new cycle test explicitly, a crossing at r uses the two separate label edges and opens to a physical y,z path inside this side. Success forbids every dyadic of this form. Cycles missing r were present before. There is no claim of avoidance in a graph with the marker inserted.

The two ports v,r are bivalent, and all other degrees are at least three. The physical graph is 2-connected. Indeed \(K-vr\) is 2-connected, and every slot stays connected to its remaining end upon deleting a logical endpoint. After deleting an interior vertex of one slot every remaining part of that slot reaches at least one of its ends by the series-of-blocks description. The ends connect around a circuit outside the slot. Thus this deletion also leaves F connected. F has strictly smaller order than the parent, by replacing two labels by one and retaining only their indicated incidences. Its price data are unchanged slot by slot since each endpoint replacement is injective on its own slot. The circuit estimate (2) therefore holds afresh with the **same constants**, including on circuits through r.

## The ordinary linkage

Fix any initial sparse deletion \(C_0\), adding the omission ends. Apply [the successful-block result](successful_block.md) with this initial cut. For all selected B the whole block and the approach to v miss \(C_0\), as do the slot interiors in the logical reading. The only possible compulsory losses in B are at v,p,q. In particular B itself is present after deletion. Its logical order tends uniformly to infinity by its circumference.

The maximum degree in each B tends to infinity uniformly. Otherwise take a bounded-degree contrary subsequence of individual B's. Their completions K have bounded maximum degree too and the same slot data. By the weighted carrier cut with (2), they have repeated labels of diverging logical degree, impossible. Alternatively apply the [bounded-degree estimate](controlled_skeleton.md) to the logical subgraph B in K, marking v,p,q and omitting r. Here the original signed inequality holds on B if the parent had it. The signed test on the newly folded circuits is not required by the first proof.

Continue each private approach inside its own B to a maximum-degree site. These are ordinary disjoint paths, including their endpoints. The extensions can be simple since an approach stops at first entry. The targets have the required degrees even after deletion, using internal edges alone. If trimming to the last path hit is desired, B meets A at most at v.

This proves (1). On the extracted subsequence one fixed positive lower density works for **each fixed k** eventually, or equivalently for one sufficiently slow diverging threshold along that subsequence. No uniform positive lower limit on the original sequence, nor a bound at every prescribed diverging cutoff, is asserted. The extraction works anew in any subsequence.

For clarity the joint x of the original return core and its original hanging side W can be kept. The deeper entry v need not be in the core. To see all three adjustable passages for the new labels, if v is off A use the selected B with its three contacts v,p,q, fixed links to the tips, and maxima inside B. If v is on A then \(v=x=a\) and B was the root block, with no child branch. The original eligible patch off A is in B. Link this patch disjointly to v and the two labels by [absorbing exits](two_path_targets.md#if-hanging-components-are-accessible) in the open side with its exits. Take maxima inside the patch with links fixed. In either case the chosen maxima obey the triangle inequalities and avoid the unused tip, and the three separate positive-part charges and multiplicity pruning can be repeated. This is the same-record conclusion through the original x.

## Iterating in actual interiors

Apply the same result inside a sequence of the completed K's. For the new sparse initial deletion include \(r,v,p,q\) and the ends of the new opening slot. These are a bounded number of sites. The next open block interiors and their entries are genuine logical sites of the preceding B. Their exterior labels cannot be r, since r has degree two in the opened skeleton and the labels have diverging multiplicities. The only edges changed by the preceding fold had ends p or q, avoided by the new interiors. Therefore the exit incidences of these next blocks are genuine in the original skeleton. The new approach to the entry also avoids the changed edges. The new P is a path in the smaller physical body and may traverse r. **Do not** lift that entire P through a split r into the original graph.

For each fixed h, the nested assertion follows by induction. For clarity, at the next level prescribe no quantitative threshold on a child's circumference in terms of the parent's. If a fixed branching and minimum block order failed at arbitrarily large individual children for the desired fixed remaining depth, take a sequence of those children. The induction hypothesis yields a subsequence meeting those two fixed requirements, impossible. Thus every sufficiently large child works for those fixed requirements. Increase them sufficiently slowly along the selected top family, whose minimum child order tends to infinity. At each depth keep in the initial deletion any inherited forbidden sites that remain in the current block, costing at most a bounded number per level. Children are disjoint **within a parent** away from the shared labels. No assertion of simultaneous private approaches all the way from the top to all descendants is made. The first entry of a parent could be a bottleneck.

## What this does and does not settle

At fixed slot parameters the two-label case must bring ordinary high linkage and repeat the same geometry inside the selected blocks. To rule out large skeletons it would now suffice to contradict this simultaneous requirement. An arbitrarily high fixed nesting depth is not an infinite descent in a single finite object. There is still no passage from a bound at fixed J to the extinction of all actual N.

Run `python -B check_nested_success.py` with [check_high_route.py](check_high_route.py) available. The [checks](check_nested_success.py) address finite completion, the actual opening and the alternative cost calculation. See [the receipt](check_nested_success.txt). The stationary and geometric inputs are written mathematics.
