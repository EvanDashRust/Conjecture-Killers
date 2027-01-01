# The unpaid risk must recur at intermediate prices

1 January 2027 UTC. A restriction not requiring a half-density, width, degree or volume hypothesis on the initial slots. It uses [short activation](activation.md) and [translation at a repeated hub](translation.md), with the written ordinary-body inputs cited below. It does **not** bound M unconditionally.

## 1. Statement

Call a real slot bad at fixed \(J,\gamma>0\) when
\[
                            p_f>J,\qquad E_f<\gamma p_f,
\]
using true whole-slot maxima and best signed interval excess. Price one is not separately exempted in this definition. For a>0 let \(B_a\) be the anchors incident to bad slots of maximum less than \(aM\). For a logical path P let \(r(P,B_a)\) be the maximum number of mutually vertex-disjoint paths from P to \(B_a\), including both ends in disjointness, allowing zero lengths. All paths are in the opening with its marker removed.

In any growing sequence of **qualified** rigid openings with logical paths of length \(\Omega(M)\), one of the following holds after passing to a subsequence.

* At these same openings, for every fixed \(J,\gamma,c>0\), some \(\delta>0\) suffices so that for **each** fixed \(a>0\) eventually
  \[
                        r(P,B_a)\ge\delta M                      \tag{1}
  \]
  for every simple logical P of length at least cM. The starting index may depend on a. The coefficient \(\delta\) does not.
* There are \(\Omega(M)\) disjoint open arms along one path to a common actual label. Each carries a specified slot of maximum \(\Theta(M)\), width \(o(M)\), and internal logical scale \(\Omega(M)\). All other parts of each arm together have a simultaneous fixed choice of price \(o(M)\). **Inside** these slots there are qualified rigid openings with circumference \(\Omega(M)\) for which the first conclusion holds, with respect to their own subtree scales.

Here and below a qualifying test on a family with unbounded M uses constants uniform on that family. At the end of the descent use the opening given by [width rank §4](../astra63/width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure). In particular a growing family of qualified maxima **always** gives a growing family of openings realizing (1), possibly after descending. The smaller class in which no such macroscopic narrow descendants exist already has (1) without descent. Under a full-range moving half estimate with vanishing relative error on all bad slots of maximum comparable to M, the second alternative is impossible by §3.

The fixed parameters in (1) matter. For a chosen \(J,\gamma,c\), one can let \(a\downarrow0\) sufficiently slowly to obtain a linear linkage to bad slots of maximum \(o(M)\). One cannot also take \(J\to\infty\) or \(\gamma\downarrow0\) for free while retaining the same positive fraction. At an endpoint reached by a linkage, the expensive slot is incident. A linkage does not necessarily traverse it, and different reached endpoints can have the same other neighbor.

## 2. Extracting a bounded set of actual labels

Use G as in [activation](activation.md). Fix \(J,\gamma,c>0\). Write B for **all** anchors incident to bad slots. For any P as in (1),
\[
                            r(P,B)\ge bM
\]
eventually for some \(b=b(J,\gamma,c)>0\). Indeed take a minimum vertex cut D. Keep the components of \(G-D\) meeting \(P-D\) and all their edges to D, marking D and any remaining marker ends. No bad slot touches these components. Every unmarked site keeps its whole star, and the original R supplies three outside neighbors for any unmarked set leaving three sites. Thus [marked slot loss](../astra63/marked_slot_loss.md) gives \(|P|-|D|\le C_{J,\gamma}(3+|D|)\), proving the claim. This counts disjoint paths, not degrees.

Suppose \(r(P,B_a)<bM/4\) along a subsequence for some **fixed** a. Call the bad slots of maximum at least aM large. Take the first linkage, trimmed to miss P after its starts. Omit any member hitting \(B_a\), at most \(bM/4\) members by truncation. For each remaining endpoint choose one incident large edge.

Every simple logical path uses only \(O_a(1)\) large slots by [clipping](../astra63/clipped_routes.md). Thus there is a bounded set Z containing both marker ends, the ends of all large P edges, and a transversal of every proper P-ear through a large edge, by [activation §3](activation.md#3-a-macroscopic-scale-use). Let T be the return core on \(P-Z\) in \(G-Z\). There is no large T edge. Drop linkage paths hitting Z. If a chosen endpoint is in T, its large edge either runs to Z directly or enters a hanging component W there. Otherwise the endpoint is in a hanging W, reached at its unique joint. In every case use the stem prefix to this joint x (the endpoint itself in the direct case). These prefixes have distinct joints, and the chosen nondirect W are different since every W has only one joint.

Keep W with its incidences to x and Z. If this arm has **any** bad edge of price below aM then one can extend the stem inside W to an inward endpoint of such an edge, stopping at x if appropriate. These paths are disjoint for the different affected indices, since stems stay in T. Thus at most another \(bM/4\) indices are lost. No actual incidences of the remaining pieces were deleted for this accounting. This is crucial when the price cutoff is fixed while taking the limit.

Apply the [one-joint and shortening arguments](activation.md#2-the-general-activation-lemma) with this bounded Z. At most \(O_a(\log(2M))\) of the chosen W have more than two label incidences. The shortened stems, outside \(o(M)\) losses, have \(o(M)\) logical steps, stay in T and avoid Z. Each remaining arm has a passage through a large slot to some actual label z. When all other label incidences are omitted this passage is in a connected test with at most three damaged sites. Every nongreen edge in the test passes the fixed cheap or positive-excess criterion, since we removed arms with any smaller bad edge. Thus [short activation](activation.md#2-the-general-activation-lemma) yields a passage through **some** large edge with \(o(M)\) steps. For a direct edge take it as is. Concatenate with the stem. At each resulting arm fix one such large edge and minimize all other slots at total cost \(o(M)\) by [short minimum pricing](../astra63/shadow_prices.md#1-results-and-scope). The slots in the passage need not be the ones originally assigned at the linkage endpoints.

Since Z is bounded, one actual z receives a positive fraction. When z is on P take one side of it, excluding z itself. Realize P at minima, of total cost \(O(M)\), again by clipping and the individual minimum bound. At distinct physical positions \(x_i\) the indicated arms now give
\[
                   A_i+A_j+u_i+u_j+|x_i-x_j|                   \tag{2}
\]
as real simple cycle lengths, with \(u_i=o(M)\), \(A_i\) a genuine whole large slot. Only two arms are used on a cycle. The sublists kept for z can depend on a, which is fixed.

## 3. Forcing many narrow descendants

The [ordered translation theorem](translation.md#3-a-star-much-more-expensive-than-its-rail) excludes a positive fraction with \(p_i/M\to\infty\) uniformly. Thus on a positive linear sublist \(aM\le p_i\le C M\) at some fixed C. Under the moving half premise at those prices, [many scales](many_scales.md) directly contradicts (2), since the offsets \(u_i\) are negligible and \(K=O(M)\).

Without that premise almost all these slots have width \(o(M)\). Otherwise two of a positive fraction with width at least \(\epsilon M\) have position gap \(o(M)\). Take \(p_i\le p_j\) and an interval of width w in i starting at l. Its translates by j fill an interval by [the mesh theorem](../astra63/circumference_mesh.md#3-descent-and-scope). After the costs in (2) its excess is at least
\[
                       2w-p_i+p_j-2d_j-o(M)>0 ,
\]
since \(l\le p_i-w\) and the slot minimum \(d_j=o(M)\) in this qualified opening. This is impossible.

Let \(L_i\) be the maximum marker-free logical circumference over the actual raw constituents of i and their subtrees. There must be a positive fraction with \(L_i\gtrsim M\). Otherwise on a linear sublist \(L_i+w_i=o(M)\) uniformly by diagonalization, so [uniform windows](../astra63/uniform_windows.md#1-results) gives the same half premise on their ranges, contradicting (2). We have obtained the arms of the second alternative. They also cost \(\Omega(M^2)\) physical vertices in their open supports by disjointness.

In any one of these slots choose the raw occurrence realizing \(L_i\). Its whole terminal menu translates into the slot, so its width is \(o(M)\). Its own subtree scale is \(L_i=\Theta(M)\). Use [the lowest macroscopic opening](../astra63/width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure) inside this raw. There the common width and the maximum of the strictly lower logical scales are both \(o(L_i)\). The opening is qualified by width or as a proper occurrence. A failure of (1) there for **any** fixed \(J,\gamma,c,a\) and the corresponding b would repeat §2 and force a further positive fraction with internal scale comparable to \(L_i\), which is excluded by the choice of opening. This proves (1) there. One can do this in an arbitrary sequence of the indicated arms, so the argument does not rely on a chosen large volume in just a single arm.

Finally, the quantifier in §1 follows by fixing the coefficient \(b/4\) for each \(J,\gamma,c\). Either the assertion holds at the original openings for all fixed parameters, or there is a fixed failed test on a subsequence and we use that test for the descent. No simultaneous extraction for a continuum of tolerances is needed.

## 4. Eliminating a price gap without a star hypothesis

For instance fix \(J,\gamma,c,a>0\). In a class of qualified attaining openings, suppose fewer than \(\delta M\) anchors are incident to bad slots of maximum below aM, with \(\delta=b(J,\gamma,c)/4\) and \(0<c<1\). Suppose all remaining bad slots with maximum at least aM have the full-range moving lower half test up to \(o(p)\), with no condition of exact rounding and no bound on their degree. Then M is bounded by §§2–3. A sufficiently small **fixed** error in units of p suffices by taking a contrary sequence of errors tending to zero. This conclusion only needs that lower test in each fixed bounded range of \(p/M\) above a. An arbitrarily high tail is controlled separately.

If the price-gap hypothesis holds also at the selected lowest macroscopic descendants, with their own common scales and an applicable positive c there, the moving half input itself is unnecessary. One must have the hypotheses at the descendants for this last implication. A smaller opening does not inherit a missing price range solely from the larger one.

See [the transfer from an arbitrary initial root](hereditary.md). The result is a necessary supply of genuine intermediate slots on **disjoint accesses**. It does not bound the number of such slots, or give a cycle carrying three prescribed ones if they meet at a single hub.
