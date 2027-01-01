# Many independent terminal changes with a common exterior

1 January 2027 UTC. This makes explicit the number of **separate physical leaf choices** forced by three-edge selection. It is a consequence of [marked slot loss](../astra63/marked_slot_loss.md), [bounded skeletons](../astra63/general_pole_bound.md) and [the descent by number of changes](../astra63/marked_skeleton_limit.md#why-a-lowest-dense-node-has-bounded-substitutions). Long consecutive intervals themselves are known in the repository, including [near the cheap end](../astra63/cheap_consecutive_prices.md). The argument here tracks separate simultaneous modifications inside a specified derivation. No quantitative location is inferred from their number.

## 1. Counting physical leaves

An ordinary body has two bivalent ports, all other sites full, and is simple, 2-connected, dyadic-free and of order strictly below the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction) N, possibly infinite. Fix any genuine [physical derivation](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). At a leaf body, meaning an opening with no child bodies, give the body score one. At each other body use
\[
                 r(X)=\max_{\pi}\sum_{e\in\pi}
                                 \sum_{Y\text{ in slot }e}r(Y).
\]
Here \(\pi\) is a real simple terminal route, using one alternative at a parallel node, and the inner sum is over the actual serial list. Bare slots contribute zero. A nonempty child list can always be reached, by a cycle through its edge and the marker in a rigid completion. Scores are positive and do not increase on descent.

Each leaf has two passages differing by **one**, by [unit variation](../astra63/spare_unit.md). Fix maximizing routes above all reached leaves. Their number is \(r(X)\). They have pairwise private interiors with the possible common successive terminals of the series geometry. Any choice of one path at each produces a simple terminal path, on the same skeleton routes, since at every parent only one simple route and all its actual interface costs are used. In particular an interval of width \(r(X)\) is present. These changes are genuine even when two different selections happen to have the same total.

**Claim.** For each fixed k, the orders of all bodies with \(r(X)\le k\) are bounded by some finite \(b_k\) independent of the derivation. Thus a sufficiently large ordinary body has any prescribed fixed number of independently switchable leaf sections on one terminal traversal.

Induct on k, with \(b_0=0\). Bound all skeletons in the whole derivation at rank at most k. At a rigid opening there are two possibilities.

* If every raw child has score below k, all raw orders are at most \(b_{k-1}\) by induction. Each slot has at most k children, since one route can use the entire slot. Thus every slot maximum is at most \(k b_{k-1}+k+1\), including every lead. [Fixed slot parameters](../astra63/fixed_slot_ceiling.md) bound this skeleton.
* Suppose a child has score k. No other child in its slot is possible. No other nonbare slot can be on a terminal traversal with that slot, or the score would exceed k. By [the three-edge criterion](path_packing.md#the-prescribed-edge-fact) there is at most one incompatible edge. Two different cut partners would contradict 3-edge-connectivity by symmetric difference. If the tested edge meets the marker, the common endpoint has degree three, so the only possible failure is the third edge there. Hence there are at most two nonbare slots. Delete them and the marker, and mark their at most six ends. The remaining bare graph is an actual subgraph and all unmarked stars in its 3-connected completion are intact. The [embedded loss theorem](../astra63/embedded_loss.md) bounds its order.

Parallel skeletons have order two. We have bounded **every** skeleton in the derivation by a constant depending on k. The [whole-body theorem at bounded skeleton order](../astra63/general_pole_bound.md) bounds the entire body, even through arbitrary depth at the same score. This closes the induction. The last step is essential since a parallel alternative can inherit the entire old score.

For a serial chain take the sum of the scores, with no charges for the connecting units. At total score at most k the number of children is at most k and the maximum price is at most
\[
                         J_k=k b_k+k+1 .
\]
This includes chains with either or both endpoint leads. In particular for \(h\ge2\), exceeding \(J_{h-2}\) supplies all h residues by \(h-1\) independent unit changes. Equivalently the order bound at fixed score also works when the tested residue set has at most k members and is proper, by using score at most \(k-1\). No claim of favorable dependence on k is made.

## 2. Marks and arbitrary damage

A true two-contact piece here is a nonempty connected vertex set U with exactly two different exterior neighbors, all its sites full in the graph under consideration. Its passages use the two exterior neighbors as poles and have nonempty open interiors in U. Omit any direct edge between the poles. Under strict comparison such a piece is an ordinary chain. Indeed each pole has one or two incidences, since three would allow a one-defect comparison after pruning the other pole if a leaf. A hanging component would give the same contradiction at its sole joint. Trimming leaf leads and using the terminal block chain gives the ordinary bodies and their actual interfaces.

Take a graph \(X\) strictly below N, dyadic-free, and mark a set Z including all sites of degree below three. If every connected two-contact piece off Z has score at most k, then
\[
                            |X|\le A_k(1+|Z|).                    \tag{1}
\]
Apply the [local price bound](../astra63/terminal_scale_matching.md#2-a-local-order-bound) with \(J=J_k\), since larger price would force larger score in any derivation. Its three-neighbor condition after compression is applied there to unmarked interiors only. In particular a sufficient reason for (1) is the following. Every such piece lies on a real path between marks, meeting the piece from one contact to the other, and for those fixed endpoints some residue modulo \(k+2\) is missing even with the exterior path fixed. Complete substitution would force all the residues if its score exceeded k.

For \(|X|\le N\), the [fixed-price matching theorem](../astra63/terminal_scale_matching.md#1-fixed-price-matching-theorem) gives the following stronger alternative. At fixed k, after padding to three marks when possible, take an inclusion-maximal packing of its bounded candidates at \(J_k\), with all closed supports disjoint and off Z. Then
\[
                    |X|\le C_k(1+|Z|+\#\text{candidates}).
\]
Every candidate is strictly below N by omission of the marks, and contains \(k+1\) independent leaf choices on one traversal. This is a packing of closed supports. Routing even two such traversals onto the same cycle requires a separate argument.

## 3. Fixed residues in an ordinary opening

If a real circuit has chosen private slots and one of their true ordinary chains exceeds \(J_{h-2}\), it gives all residues modulo h on that circuit by itself. In a calibrated interval of exterior lengths with a fixed residue modulo h, this suffices to fill the residue gap provided the required remaining length after substitution is in range. In particular the [stable escape proof](stable_escape.md) uses short actual supports relative to a long prescribed return. On a general circuit there is no such length prescription. Thus the lemma handles a fixed modulus and does not supply an absolute bound on the maximizing logical circumference by itself.
