# Linear-degree obstruction at every sublinear headroom

2 January 2027 UTC. This concludes the [fair rail construction](shared_fair_core.md). At a repeatedly used opposite pole, folding that pole onto the exterior labels in the unused side is **forced to fail**. The forced paths have a sparse common list of real ends even if the unused sides themselves have unbounded order.

## 1. Result

Take either the simple cycle lengths or the simple path lengths between two fixed terminals of a dyadic-free simple graph of order \(n\le2N\), with the one-defect test valid strictly below N. Let the largest length be \(m\to\infty\), and assume \(z=o(m)\) sites below degree three. Suppose no saving is strictly between W and H, with
\[
                    W=o(m),\qquad H\ge\epsilon m
\]
for fixed \(\epsilon>0\). Then
\[
                              \boxed{\Delta(G)\gtrsim_\epsilon m .}       \tag{1}
\]
More precisely the prescribed longest route contains a real hub q. In one portion of that route replace the rail by another genuine through path, keeping the remaining exterior, losing at most W in total length. From \(\Omega_\epsilon(m)\) distinct stations of that new rail to q there are real simple paths of a **common power price** \(P_*\asymp_\epsilon m\). The interiors miss the whole modified route and are disjoint. Hence \(n\gtrsim_\epsilon m^2\), and in a 2-connected host the [guarded path bound](radial_uniform_all.md#1-statement-and-order-convention) at \(p=1/(1-\delta)\) gives
\[
                                  n\gtrsim_\epsilon m^{1+p} .          \tag{2}
\]
These conclusions require neither a polynomial order bound nor a logarithmic saving in W. The vertex on the original longest route is the hub, while the starts can lie on the replacement.

In particular if \(\Delta=o(m)\), a gap between consecutive prices \(a<b\) with \(m-b=o(m)\) has \(b-a=o(m)\). In a sequence of 2-connected hosts the same follows if \(n=o(m^{1+p})\) under the indicated input. This concerns the tail of the spectrum. It does not assert a uniform mesh at an arbitrary height.

## 2. Split the requests by opposite-pole count

Use the bin and rail P of [the fair construction](shared_fair_core.md). Here \(a\asymp_\epsilon m\) is its original length and P has length in \([a-W,a]\). Keep one available assignment at each site classified in §3 there, preferring the original bivalent or a good free split to a bad one. Exclude the nonskeleton positions and visited nonbare-slot endpoints of §6 there, losing \(o(m)\) sites. At a request x of a bad free split U let y be its opposite pole. Both are skeleton sites. Give y its number of such requests. Put
\[
                  K=\lceil\sqrt m\rceil,\qquad
         Y'=\{y:\ y\text{ has more than }K\text{ requests}\}.
\]
Thus \(|Y'|\le m/K\) since requests are internal positions. Discard also the sites x of \(Y'\) from the requesting list. The counts defining the classes need not be recomputed.

The requests with \(y\notin Y'\) cost \(O_\epsilon(m^{3/4}\ln(2m))\) sites. Indeed by [the antichain count](shared_fair_core.md#5-the-spectrum-of-bad-intervals), the bad intervals lie in \(O_\epsilon(\ln(2m))\) nested chains. Divide a chain by orientation, taking the requesting poles x to be the left ends after reflection. These are different, and each right end y of a retained low-count request appears at most K times. Suppose the chain has s such requests. Order them by increasing x. Keep ranks \(1,1+K,1+2K,\ldots\). The right ends of this sublist are strictly decreasing by monotonicity and the count bound.

Take the largest even initial list of the retained ranks. In successive pairs take the maximum passage of the unused outer side, then P backwards to the inner right end, then the maximum passage of the unused inner side back to its left end. Between pairs move forward along P to the next requesting pole. The result is one simple path when the list is nonempty. All the connectors are in separate gaps between strictly nested ends, and the unused sides are disjoint off those ends. Its endpoints are skeleton sites, so its length is at most \(5m\). The maximum of every unused side is \(b_U\), since the split is free. This is at least its selected span on P, which at rank i is at least \(s-i+1\) by distinctness of the nested left ends. Thus \(s=O(K+\sqrt{mK})\). For example when \(s\ge8K\), at least \(s/(4K)\) retained ranks lie in the first half and survive the even rounding. This proves the claimed cost. No bound on the degree of a pole entered this calculation.

## 3. At every high-count request a private fold fails

For each remaining request x with \(y\in Y'\), take the **unused** side V of its free split, with the whole chosen decorations of every bivalent internal to V. These bivalents are actual bivalents of the split and of the undecorated graph F, since a free split loses no incidence internally, and there were no current marks there. Their decorations are among the original private ones to Q.

Regard x as the only ordinary end. Treat y and all the Q labels as a single new apex t, retaining all incidences in this test. Vertex x stays distinct. Different such tests have private open sets outside \(Y'\cup Q\), **including x**. Indeed spare sides of visited splits miss P internally and never share interior vertices. They use different decorations, at internal sites off P. The x positions are distinct, none in \(Y'\), whereas every y here is in \(Y'\). There cannot be two retained requests at one bad split, because a second would start at y. The original Q labels are outside P and never occur internally. We can discard at most \(O(1)\) tests of order reaching N, since the nonapex sites are disjoint and \(n\le2N\).

Every other test has a duplicate or a dyadic. Suppose otherwise. The undecorated V has at least two bivalents strictly inside. For \(h_U>0\), its length maximum is \(b_U>1200h_U\) and its spread is at most \(h_U\). In a bare through graph of strict order the [two-rail estimate](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) gives
\[
                         b_U\le8(12h_U+j)+1
\]
with j its true internal bivalent count. The bare comparison has the required order since V with y is contained in the current test on restoring y in place of t and omitting the decorations. This estimate does not require the original block U to have strict order. If \(h_U=0\), a path side has length at least three as in the fair construction. A nonpath side has at least three internal bivalents by [the fixed-terminal two-spare step](../../astra63/fixed_two_spare_step.md) on any nonbridge block of its terminal chain. This proves the count in all cases.

Thus t has at least three incidences, one from the actual y end of V and one from each of at least two decorations. They are different since the test has no duplicate. All vertices apart from x are full. Vertex x has positive degree. If x is a leaf, delete it. At most its neighbor is now bivalent, all others full. Without pruning there is likewise at most one bivalent when x has degree at least two. This contradicts the strict one-defect test. This use of two **different** internal decorations is essential. Their prices do not need to be comparable.

A duplicate or dyadic opens to a simple path of power price at least two between **different** real labels of \(Y'\cup Q\). In fact a same-label duplication cannot arise from distinct edges of the original simple graph, and a same-label dyadic would already be a forbidden cycle. The opening has no other label in it and may use the private x. Its price is at most \(5m\) since every end is a skeleton site. At a fixed power these paths project to a simple dyadic-free graph on \(Y'\cup Q\), by disjoint open sets, with no repetitions by the doubled-price test. This projection has at most \(2(|Y'|+|Q|)\) edges by strict comparison. Its order is \(o(m)<N\), since \(m\le n\le2N\). Summing over powers costs \(O_\epsilon(\sqrt m\ln(2m))\) requests. This proves that **all** the bad free requests can be omitted at \(o(m)\) total cost. We never use the merged apex t as a vertex of a physical closure.

## 4. Selecting a common large power

There remain at least \(0.95a\) equipped stations at original bivalents or poles of good free splits. Use the complete source described in [the bivalent test and good pole test](shared_fair_core.md#4-which-free-poles-remain-usable-immediately) for each. It is simple, dyadic-free, of strict order and full off its two terminals except for at most one bivalent. One terminal is x, the other an apex folded from Q. The opposite leaf where relevant has already been deleted. All genuine prices to that apex use just one final edge to one real member of Q. Each price is at most m by substituting the arm between its endpoints on the modified route, leaving all other portions unchanged. Such a substitution is one actual terminal path, or one actual simple cycle on restoring the initially omitted edge. Even if the closing cost outside is small, the original maximum m still bounds the whole price.

Different sources are private off their last labels apart from a possible matching of conflicts at opposite poles of one split. Use [the two-image least-power argument](shared_min_power.md#4-the-least-powers) directly on this P. There are no temporary prices. Explicitly, if at least \(0.8a\) stations possess two prices \(u_i,v_i\) at Q with \(u_i+v_i\) a power at most \(2\xi a\), equality allowed, use the images
\[
                         i+u_i,\qquad i-u_i+S
\]
where S is the first power above \(4\xi a\). Here i is the actual coordinate along P. A like-sign collision gives a power by substituting the companion at the larger-price station. A mixed collision gives S. A conflicting pair of distinct sites has at most one image coincidence, so deleting one entry per such pair leaves at least \(1.2a\) images. Their range has at most \(a+8\xi a+1\) positions. Pair different entries within each bucket. At least half of the excess number are now in pairs. Each pair uses two different nonconflicting arms and the rail segment between them. The equal-label case is a forbidden power cycle, since total two is impossible at distinct stations.

At each power D, greedily retain pairs with disjoint closed rail intervals and no conflicting arms across pairs. This costs only \(O(D)\) candidate pairs per retained pair since their intervals have length at most D, each position occurs at most twice, and the conflicts are a matching. For the true labels only \(\binom{|Q|}{2}\) pairs remain possible, since a repeated pair closes at \(2D\). Summing over powers D through S costs \(O(|Q|^2 \xi a)\), a contradiction for sufficiently small fixed \(\xi>0\). Consequently linearly many stations lack even one such small self-sum to Q. Their least powers, using one and two if available, are between \(\xi a\) and m. Choose one common power \(P_*\) and one common actual final label q on a linear list. Keep just one station from any remaining conflict pair.

The resulting paths are genuine and disjoint except at q. Their last edges are different, giving (1). Upon omitting the last endpoint they give \(\Omega_\epsilon(m)\) vertex-disjoint paths with lengths \(\Omega_\epsilon(m)\), giving the quadratic order requirement immediately and (2) by the cited bound. Moreover as in the least-power proof one may retain a linear list with **bounded** numbers of complementary prices at each individual label. At one fixed label the image \(i+x\) of prices x with a partner there is injective, by using that partner at the first of two colliding independent sites. Its range is \(O(m)\) and \(|Q|\) is bounded.

## 5. What is still required

This argument uses an actual high route with an empty range below a sublinear upper tail. It does not select such a range at every minimum. Nor does it forbid a linear degree in a general minimum. The movement to the new rail used only width at most W. Thus length equality and exact decomposition inside every retained spare side are not part of this conclusion.

[Finite controls](shared_fair_check.py) and [receipt](shared_fair_check.txt) cover 2,406 actual vines, 18,550 simultaneous substitutions, 1,386 nested zigzags and 1,767 power openings in folded tests. These check selected finite operations independently of the asymptotic graph inputs.
