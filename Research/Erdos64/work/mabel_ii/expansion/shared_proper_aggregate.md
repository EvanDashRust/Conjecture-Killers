# Simultaneous proper intervals on separated open sets

2 January 2027 UTC. The [proper fixed-power comparison](shared_proper_power.md) has a summed-distance version. Instead of one cut in a single region, each open set has its own cut of its actual neighbors. The ambient graph may be connected with many blocks. The low count then enters once, even when the tested sets have many common neighbors and the endpoint blocks overlap. The result supplies actual paths, not just a parity charge on cyclically active classes.

## 1. Statement and guards

Take a simple dyadic-free graph X of order \(n<N\) under strict numerical comparison and with z sites of degree below three. The graph can be disconnected. Let \(U_i\) be pairwise disjoint nonempty vertex sets with \(X[U_i]\) connected. In each test put \(Y_i=N_X(U_i)-U_i\) and split \(Y_i\) nontrivially into classes \(A_i,H_i\). One may extend the result to any number of nonempty parts by retaining **one** prescribed bipartition of those parts. A path is proper when it joins two different sites of \(Y_i\) and its nonempty open part lies in \(U_i\). Use \(d_i\) for the minimum length of a proper path transverse to this cut. Write \(E_i\) for the greatest signed excess \(u-2l\) of an interval of consecutive prices on **one fixed transverse pair**, maximizing over the pairs separately for each i.

There is an absolute \(a>0\) such that for any fixed \(Q>0\), at some fixed log exponent \(B_Q\), and any \(D\ge2\),
\[
              \boxed{\displaystyle
                \sum_{i:\ d_i\ge D,\ E_i<a d_i} d_i
                    \ll_Q z+nD^{-Q}\ln^{B_Q}(2n) .}              \tag{1}
\]
The constant is uniform over all choices of the cuts, weights \(d_i\) and label incidences. In particular at \(D\ge n^\epsilon\) for fixed \(\epsilon>0\), one can omit the logarithm on increasing the power used in the proof. The conclusion requires [the connected fixed-power comparison](path_signed_scale.md#1-statement) and the disjoint protected-domain assertion (4) of [the all-power estimates](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), for instance through [the unweighted transfer](restart_unweighted.md#4-scope-of-the-alternative).

If X itself is 2-connected of order \(n\le2N\), the same result holds with the protected comparison alone. In this case each individual test may prescribe the ends of **any chosen shortest transverse passage**, using the excess at that pair in place of \(E_i\). For \(z\le\sqrt n\) and the local-log assumptions in the all-power estimates we may then omit the logarithm by using a larger fixed Q, at **every** \(D\ge2\). At large \(d_i\) without a charged failure we can require every integer between \((1+\omega)d_i\) and \((2+\mu/2)d_i\) on the chosen pair, where \(\mu>0\) is the protected gain and \(\omega>0\) a sufficiently small fixed tolerance.

In applications X must contain the ordinary stars at which the exterior set is defined. A missing incidence to an omitted site off X matters only when it leaves a site low **in X** or when the requested cuts do not use the actual \(Y_i\) in X. No assumption of activity on the cycle space is needed here.

## 2. The two-connected case

Fix a shortest transverse passage of price \(d_i\) from x in \(A_i\) to y in \(H_i\), with inner sites p,q just after x and before y. At large \(d_i\) these are distinct. The induced domain \(X[U_i]\) has intrinsic p,q distance \(d_i-2\). Every site u losing any X incidence has a neighbor w in \(Y_i\). If w is in \(A_i\), the distance from u to q in the domain is at least \(d_i-2\), since joining to w and y would give a shorter transverse passage otherwise. At w in \(H_i\) the distance to p has that lower bound. Thus the **whole** domain is guarded and different tests are vertex-disjoint even at their p,q ends.

Apply the protected aggregate estimate in X through exponent \(Q+2\), increasing the exponent further for the local-log assertion. Its interval at \(d_i-2\) gives the interval stated in §1 after restoring the two outside edges, using the protected lower tolerance \(\omega/2\) and taking \(d_i\) large enough. It gives signed excess at least \(a_0 d_i\) with one absolute \(a_0>0\) on fixing \(\omega<\mu/10\). The failure charge has a possible additive constant, which is absorbed by the left side for large D whenever there is a failure. For bounded D use
\[
                           \sum_i d_i\le\sum_i(1+|U_i|)\le 2n.
\]
This proves all the assertions for a single ambient block.

An identical test within a nonbridge block works when only **one** end is a label and the other is a prescribed ordinary vertex. Take the closest reachable label in that block through the specified ordinary sites, trim its one incidence and use that inward site and the prescribed vertex as the two terminals. The guard holds since every missing incidence leads to an eligible label in this version. We use this on a connected component of the block off its labels. When using a two-color test in a block, we take a component admitting both colors, and choose a shortest transverse pair via this component. In either case the ordinary domain is induced in that block and all missing incidences must lead to its listed labels.

## 3. One charge for all block losses

For the general case return to strict order \(n<N\). In X use the incidence forest with one node per vertex and one per block including a bridge, joined by membership. Take t connected pieces each a union of whole blocks, with no block used twice. Different pieces can share joint vertices. If \(z_P\) denotes the low count inside piece P then
\[
                          \sum_P z_P\le z+2t .                  \tag{2}
\]
Indeed replace the block nodes of each piece by one node adjacent to all its vertices, retaining just one incidence per site in the piece. This is still a forest. The replaced incidence subtree on those blocks and their incident vertices was connected and acyclic, as is the star replacing it, with the decrease of edge and node counts equal. In each component with at least one selected node keep the minimal subtree spanning the selected nodes. All nonselected nodes on this subtree have degree at least two inside it. Hence the sum of subtree degrees at selected nodes is at most twice their number, accounting for every low incidence lying in the subtree.

For a low incidence from a selected piece to a site off that subtree, either the site is itself low in X, or more edges are present there. Any attached component off the piece at this site only contains an X-low vertex away from this joint. Otherwise restore its joint and prune that joint if a leaf, contradicting strict comparison with at most one bivalent. For different such incidences the pieces of the forest lying outward from the selected nodes are disjoint. Thus all these low incidences charge at most z, proving (2). In particular this is not an assumption that all vertices with extra incidences remain full after restriction.

## 4. Choosing one or two end blocks of each test

Keep only failing indices in (1), numbering f. For each i choose a pair of opposite labels minimizing **incidence-tree distance** in the original X, and take the chain of blocks between them. There exists a proper path between these two through \(U_i\), by connectedness. It travels in the chain with consecutive sections between the prescribed ends and inward joints. Any simple path between two sites in one common block lies wholly in that block. An excursion elsewhere would have to revisit a joining site.

If the chain consists of one block B, that block contains a component of \(X[U_i\cap B]\) reaching both colors, by this proper path. Choose one such component, and use its closest transverse pair for a two-label test in B as in §2.

Otherwise the blocks strictly between the end blocks contain no \(Y_i\) vertex, since such a vertex has one opposite end strictly closer in the tree. Neither inward joint of an end block is in \(Y_i\). Every middle block is entirely contained in \(U_i\). It contains a site of our proper path in \(U_i\), and a first exit from \(U_i\) in this connected block would visit \(Y_i\). At each end block all labels of \(Y_i\) there have the color of the original end. Use the component of \(X[U_i\cap B]\) containing the inward joint. This component has at least one label neighbor there by the original path. Make the one-label test of §2 from that joint to its closest such label through the component. This choice may change the actual end of the path, preserving its color.

Use the entire intervening block chain as one connected middle piece, with its inward end joints prescribed as terminals. At a common joint use price zero, omitting that piece. This construction gives a sum of two end distances and the middle distance at least \(d_i\), since these three shortest routes concatenate to a proper transverse path. The same holds with the single distance in the one-block case. All subsequent choices in these portions are independent within test i since the blocks have only their consecutive joint intersections. No change uses an internal label. In particular no path used a different open test to gain an extra price.

Use (2) with the **distinct** blocks selected for end tests and the nonempty middle pieces. All middle pieces are disjoint across i. An end block used by one test cannot be inside another's middle piece since the end test always has an ordinary site from its own \(U_i\) and the middle blocks are contained in the other \(U_j\). Thus \(t\le3f\), and (2) applies exactly to this collection. The sum of their orders is at most \(n+3f\) by the same forest count.

## 5. Sum through overlapping blocks

Let \(0<\eta\le1\) be at most the signed coefficient in the connected theorem and also at most the successful coefficient from §2 (decreased for the one-label trim if necessary). Fix \(\beta=\eta/100\). At each chosen end test with true distance \(\ell<\beta d_i\), freeze just its shortest passage. The loss in replacing a hypothetical \(\eta\ell\) by its negative cost is at most \(2\beta d_i\). For all other end tests take D sufficiently large that these blocks are nonbridge and the trimmed distances at least \(\beta D/2\). Test them by §2 inside each actual block. The ordinary domains within one such block are disjoint since each comes from a different \(U_i\). Distinct blocks are charged separately. Summing the protected failures over these blocks, using (2), shows that the total \(d_i\) over indices having at least one such failed end is at most
\[
                    C_Q\{z+f+nD^{-Q}\ln^{B_Q}(2n)\} .          \tag{3}
\]
Indeed \(d_i\le\ell/\beta\) for this failure and \(f\le n\). The low count paid for a block is independent of how many of its end tests fail.

At the other indices the entire interval sum in that test has signed excess at least
\[
                  (\eta-4\beta)d_i-C_\epsilon
                                  (1+z_P+|P|^\epsilon),
\]
with P the middle piece. At an empty middle use the same inequality with zero piece terms. This follows by the connected fixed-power estimate on that single chain and by the chosen end prices. Take \(a=\eta/3\) in (1). Each such failed index has \(d_i\le C'_\epsilon(1+z_P+|P|^\epsilon)\). Use \(\epsilon=1/(Q+2)\). If the last term pays half this inequality then \(|P|\gtrsim_Q d_i^{Q+2}\), so these indices have total \(d_i\ll_Q nD^{-Q-1}\). The others together cost \(O_Q(f+z)\) by (2). Combining with (3), the term \(C_Q f\) is absorbed by \(\sum d_i\ge Df\) at large D. This proves (1).

## 6. The shared-label budget

In particular take the common-label family of [the sampling proof](shared_proper_power.md#5-shared-labels-at-linear-count-using-one-private-joint). Use all its tests in one graph X, keeping its named vertices, with no edges except those of the tests. There is no need for a bound on the number r of common labels in terms of D. The number of private joints is at most one per test and the number of open lows in the chosen tests is b in total. For any sublist of tests at \(d_i\ge D\) with denied proper intervals across their single-joint cuts, take just that sublist for X. At strict order n for its union, (1) gives
\[
                     \sum_i d_i
                         \ll_Q r+b+nD^{-Q}\ln^{B_Q}(2n)          \tag{4}
\]
for sufficiently large D. Indeed the private joints charge at most the number of tests, absorbed for large D. The true contacts in r need be counted only once. No logarithm multiplies r or b. In particular whenever the sublist order is at most \(D^A\) at a fixed A, taking \(Q>A+1\) gives \(\sum_i d_i=O_A(r+b)\).

More generally the same statement works on arbitrary cuts of the common label set **with no private joint**. In that case every label is included in r, and the signed intervals are still on single actual pairs using a single open set at a time. A union of disconnected offers at a repeated pair is not priced as one interval.

In a whole two-connected minimum with its order n and \(z\le1\), §2 gives \(O_Q(1+nD^{-Q})\) on the left side of (1) for **all** D, on the local-log inputs. Taking Q larger and summing dyadic scales gives \(\sum_{\rm denied}d_i^p=O_p(n)\) for every fixed \(p>0\). Indeed at a nonempty sufficiently large threshold the additive constant can be absorbed, and bounded prices have at most n terms. There is no upper order-ratio guard on a selected component even if its contacts are all high-degree vertices. The assertion still concerns the least price across each cut. It gives no estimate for the extent of a forbidden gap high above those minima.

[Controls](shared_proper_aggregate_check.py) and [receipt](shared_proper_aggregate_check.txt) test nonmonochromatic choices in overlapping blocks, intrinsic guards, disjoint open supports and the aggregate loss arithmetic.
