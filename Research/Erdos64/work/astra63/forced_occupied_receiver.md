# The distant receiver is on a track and expensive to bypass

31 December 2026 UTC. Use [distant price receivers](distant_price_receiver.md) for a maximum clipped-score linkage. Write \(U\) for the sum of the two rail scores, each logical step costing the smaller of w and its maximum. The purpose of maximizing these scores is to make the activation test below available even when the true price of a slot is much larger. It never equates a clipped score with a physical price.

## 1. The simultaneous bound

On one source flank take distinct stations \(x_i\), with paths to a common y through different W of [the sparse bins](sparse_linkage_bins.md). Write \(r_i\) for a lower bound on the score of some such path, with the actual indicated ends. For instance if (1) of the receiver theorem holds, take
\[
                             r_i=\min(w,c b_{W_i}).
\]
Indeed some available path has at least \(c b_{W_i}\) actual edges. Clipping its slot maxima gives at least this minimum. The lower bounds diverge uniformly on the selected list. The inequality \(w\to\infty\) follows already from the reserve g. The open logical paths are off both rails and avoid \(Z\), the sparse off-path cut.

Suppose an alternative linkage with the *same two marks* misses y and retains m of the indicated stations on one of its tracks, with their open paths avoiding both new tracks. If its total score is \(U'\), then with \(r=\min r_i\) over the retained list,
\[
                      (m-1)(2r-(U-U'))\ \le\ U'
                                              \qquad(m\ge2).     \tag{1}
\]
Indeed take any two of these stations and replace their joining section on this new track by their two arms via y. Their W's, hence their open supports, are different. The substitution remains a linkage. The replaced score must therefore be at least \(2r-(U-U')\). Sum over consecutive stations in the **new** order. The replacement tests are separate; each requires only one use of y.

In particular y cannot be off both original tracks on a linear list. Apply (1) to the original linkage itself, using \(U=O(M)\). More quantitatively, if a new linkage misses y, keeps a linear number of the stations and intersects the open supports of just \(o(M)\) of them, then
\[
                            U-U'\ge 2r-O(1),                     \tag{2}
\]
by using the better of its two tracks and the uniform lower bound before restriction. This conclusion still holds if \(U-U'\) is spent across both tracks and if their terminal pairing changes.

A bounded number of proper connections off the two original rails meets only \(o(M)\) of the indicated W interiors. Indeed each such path splits at visits to Z, and every remaining open piece is inside one component off the rails and Z. This uses no upper bound on the size of any W.

## 2. Bypasses at the actual location

For the linear list at a fixed label in [the receiver result](distant_price_receiver.md#1-statement), y is on a rail. It is not an e terminal, by degree. It could still be an end of g. Every single proper bypass of y on its rail which leaves a linear sublist of the x stations in place must lose at least \(2r-O(1)\) in score against that rail segment, by (2). If the two flanks differ this applies to every such bypass. On the same flank the bypass can for instance stay inside a window of radius less than half the guaranteed separation. No proper bypass strictly spanning y on a bounded score interval is possible eventually. The same holds for any fixed number of disjoint proper connections producing an alternative linkage missing y, whenever a linear sublist survives. If y is a mark endpoint such linkages do not exist in the first place.

The cost in (2) need not be a positive fraction of M. No comparable loss is claimed for a route which changes the marks, or one omitting most original stations.
