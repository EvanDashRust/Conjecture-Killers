# A power saving for all internal physical terminal gaps

31 December 2026 UTC. The [previous result](physical_mesh.md) assumed a small signed excess to show that links cover the path and to handle an opposite pair. Here the **cycle** half of the cut argument suffices for both. Use the actual shortest path as a global competitor for the first step, and the **outer bracketing rung** for the second. Neither the path under study nor its lower neighbor need be short in comparison with total order.

## 1. Statement

Take the physical graph G of [the preceding test](physical_mesh.md#1-result), so \(n=|G|\le2N\) for N the least one-defect order (infinity allowed). G is finite, simple, dyadic-free, with at most \(O(n^{9/10})\) sites below degree three and no upper degree restriction. Delete any \(O(n^{4/5})\) vertices, at arbitrary degrees, leaving F. Then for **every two distinct connected terminals** s,t in F, the largest gap between consecutive lengths of simple s,t paths is
\[
                                O(n^{1-1/100000}).              \tag{1}
\]
The implicit constant can depend on those in the two hypotheses. There is **no upper bound assumed on signed excess or on width**. The theorem also applies to whole ordinary bodies strictly below N and to either actual order minimum. The result does not include the initial distance from zero. For that distance keep the signed alternative in [the cut test](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut).

More precisely use \(g=\lceil n^{1-1/100000}\rceil\). If a simple terminal path P of length m has no strict shortening dropping fewer than g of its original undirected edges, then
\[
                              m-d_F(s,t)=O(n^{.99}).            \tag{2}
\]
This implies (1). If a path at the upper price admits such a shortening, the saving is less than g. Otherwise the shortest price is already close enough.

## 2. A small ball that every outside passage must visit

Keep the scales of [physical mesh §3](physical_mesh.md#3-shortening-links-on-the-tested-path), in particular
\[
                   r=\lceil n^{.95}\rceil,\quad
                   a=\lceil n^{.94}\rceil,\quad R_0=\lceil\sqrt n\rceil.
\]
Use r for the link budget. A link is a proper P-ear of at most r edges shorter than its span, so its span is at least g. Read the coordinates of P from 0 to m. Take a full r-edge interval J with no link tip and let x be its midpoint rounded down. From x any F path of length less than \(r/3\) ending on P has index displacement at most its length. The same holds up to its first P visit outside J, so such an exit is impossible. Indeed split at successive P visits. An index change exceeding the intervening length would give a link beginning in J. Walks work too, by erasing loops in a piece.

Let I be the arc of P of radius a about x. For large n it lies well inside J. Grow a closed ball about I ending at a level \(1\le l\le R_0\) with at most \(\sqrt n\) sites in that last level. Such a level exists by averaging. Write K for the induced graph of this ball. It is connected, and K meets P precisely in the interval from \(x-a-l\) to \(x+a+l\). This follows by prepending at most \(a\) path edges to any approach of cost at most l and using the preceding displacement bound. The distance between those extreme hits is at least a even in F. A shorter path from the first to the second, preceded by \(a+l\) backward edges from x, would also have all its contacts inside J and cost at least the required displacement on each piece.

**Separation.** The two P tails outside K belong to different components of \(F-K\). Otherwise close K via the two P edges at its extreme hits, using the common outside component. [Physical mesh (2)](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut) in its cycle case gives distance \(O(n^{14/15}+n^{5/6})=o(a)\) in K since the last level covers its cut. That case never uses \(E(A)\) at s,t. Thus every s,t path in F visits K.

## 3. Finding a domain with link coverage

First suppose there are **no links anywhere**. Put centers at indices \(r,2r,\ldots,(\lfloor m/r\rfloor-1)r\), using centered r-edge intervals as in §2. Ignore \(m<3r\) where (2) is immediate. Any two centers have F distance at least r. Otherwise a path of length less than r, split at P hits, would yield a link somewhere by total displacement. Every s,t path visits each of the balls just constructed. Their centers have radius of coverage at most \(a+R_0\), so any two visited points from different balls have distance at least \(r-2a-2R_0\). In whatever order a shortest path visits them, this gives
\[
             d_F(s,t)\ge (\lfloor m/r\rfloor-2)(r-2a-2R_0).
\]
Thus the difference from m is \(O(r+n(a+R_0)/r)=O(n^{.99})\), as desired.

Now suppose there is a link. Take any connected component D of the union of the **closed real spans** of all links, as intervals on P. This is a closed interval of length at least g, and any link with even one endpoint in D has both ends in D.

Every r-edge interval J in D has a link tip. Otherwise choose x,I,K as in §2. Some span covers x, and its tips are both outside J, on opposite sides. The link must meet K by separation. From that meeting there is a route to x of length at most \(a+R_0\). Take a route of length at most \(a+R_0\) from x to the meeting inside K, stopping at its first hit on the link. Continue along the link to either tip. The portion along the link on either side costs at least \(r/3-a-R_0\), or the resulting walk to a P site outside J would violate §2. Hence the larger of the two portions costs at most \(2r/3+a+R_0\). **Both** resulting walks cost less than r. Their last P hits before the final tips are in K, since a proper link misses P internally. From these last hits the changes of index cannot exceed the remaining lengths, or there would be a link beginning in J. Both link tips are therefore within \(r+a+R_0\) in index of x. Their separation is less than g, impossible.

Thus after restricting the combinatorial test to D we have the coverage required by the finite partition. Always take **proper ears for the original P**. In this restricted domain the four-jump and reversal tests remain valid because those excursions never visit P outside it. Any shorter path reassembled in the domain using the selected links extends by both fixed outside portions of P. Equivalently, in the geometric proof with D as its initial path, delete all other P sites only when defining candidate ears; no price or damage test is made on this deletion graph.

## 4. Closing a paired region without a terminal excess bound

Apply [the partition with the physical scales](physical_mesh.md#5-finishing-the-finite-partition) on D. Here we detail the only other place in which the previous proof could use a terminal excess assumption.

Use the choice made when ruling out q consecutive small nonrich steps in [the original partition §4](quantitative_strip_partition.md#4-steps-inside-one-rectangle), with \(q=30\) and **one** tested step pair. Stay at least two full steps away from either end of the list and from the middle anchor. Thus we obtain two closed enlarged subintervals X,Y in separate bins, a proper link E with its two tips outside both such that replacing its span retains X and skips Y, and the isolation conditions of [the physical pair proof](physical_mesh.md#4-not-even-one-isolated-pair). For the isolation condition the outside of the pair includes **all P sites**, since a proper P-ear from these interior points to outside D of cost at most r would be a link with a tip in D. The endpoints of D are bin ends and the tested points are farther than r from them. The same check applies after continuing to a tip of E.

There is also a proper link L with its tips **strictly bracketing both intervals**, i.e. one before the first interval on P and the other after the last. Indeed take an earlier anchor of the same ordered rectangle, moving toward smaller coordinates on both rails in their opposite orientations. At least one whole step intervenes, with coordinate increases at least \(R=100\lceil n^{.999}\rceil\) on each rail. The errors of \(2r\) in the running maxima and the enlargements of \(10r\) at both ends are smaller. Thus the true link tips still bracket the intervals. Here the earlier bin is read forwards on P and the later one backwards, as in the finite partition, irrespective of which was named X.

In constructing the near graph K of [physical mesh §4](physical_mesh.md#4-not-even-one-isolated-pair), now exclude the open interiors of **both** E and L as well as P from the distance calculation after a source. The required isolation still holds. In fact the original geometric construction excluded any proper departure of length at most r from a nonexceptional site to a P site outside the pair. A path of length less than \(r/3\) into either open link would extend by at most \(r/2\) edges to an outside tip, producing a prohibited departure after erasing any loops. Thus the very same bound \(O(n^{.952})\) on the cut cover holds. This uses the full proper-ear exclusion at r, and not merely a lower bound of \(r/3\) on the original departures.

Outside K the three pieces of P before, between and after the two intervals are all connected together. The link L joins the first and last pieces. The link E joins the middle to one of the others, since its span contains exactly Y out of the two intervals. Even if the two links meet, the union is connected. The two vertices immediately preceding and following X are therefore in the same component outside K. Their two edges to X can be used to **close** the distance test in K, taking a simple path through this component. The same connection remains outside the smaller induced graph in the sparse case of physical mesh §4. Neither test now uses the end-to-end menu on F.

Hence the sparse separator and dense matching arguments both give their previous contradictions, including the rank lower bound \(\Omega(n^{.991})\) against \(O(n^{.984})\) in the dense case. The rest of [the physical partition transfer](physical_mesh.md#5-finishing-the-finite-partition) operates on D and gives a strict shortening dropping fewer than g original edges, impossible. We must have been in the no-link case of §3. This completes (2), hence (1).

## 5. Consequence and limits

The main applications of (1) are to high-price passages at near-linear physical volume and to cycles through specified surviving edges. Neither a dense list nor small gaps force an exact dyadic by themselves.

The test after sparse deletion measures z **before** that deletion. The proof uses the uniform signed apex result and genuine cycles, and has no bounded-degree step. [Finite controls](check_unqualified_physical_mesh.txt) check the coverage argument, interlacing and exterior connections independently. These are checks of local implications. They are not formal verification of the full chain of dependencies.
