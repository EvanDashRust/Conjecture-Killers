# Strong residual connectivity excludes a large receiving group

31 December 2026 UTC. Written application of [pinned-prefix progress](pinned_prefix_progress.md), [the two-entrance cut](two_entrance_cut.md) and the existing [online price correction](ordinary_repeated_vines.md#3-the-online-correction). The underlying cut arguments use the [extremal sparse root](extremal_sparse_root.md). We distinguish counts relative to H on a fixed reference sequence from those needed after shrinking the reference.

## 1. A graph of affordable transitions

Use the hypotheses of [pinned-prefix progress §1](pinned_prefix_progress.md#1-claim). In particular the reference lengths of P and Q are \(o(H)\). Both paths have positive length because e and g have disjoint ends. Logical rail indices start at zero at e and increase toward g. For a fixed \(\tau>0\) make a finite directed graph on all the **positive** indices of both rails, still distinguishing the rails.

* There are arcs down each rail to every smaller positive index.
* From an index i on either rail there is an arc to any positive index b on either rail if a proper passage from an index a **strictly below i on the first rail** to b has at most \(\tau H\) logical edges. It has no interior rail visits and uses no rail edge. Here \(a=0\) is allowed. All passages are in G with both markers absent.

For every fixed \(\tau>0\) this graph is eventually strongly connected.

Indeed take \(\eta\) small enough for the two-entrance theorem and then a sufficiently small fixed threshold for the repricing result in both directions. It suffices to prove connectivity for thresholds arbitrarily close to zero, by inclusion of the arc sets. Suppose on a subsequence there is a proper sink strongly connected component. Being closed and containing all predecessors along the rails, it is a pair of initial sets of positive indices. Let i,j be their last indices on P,Q respectively, with zero denoting an empty set. At least one index is positive and the two cannot both be the final indices of their rails. Thus the strict prefix union A and strict suffix union B in [two-entrance cut §2](two_entrance_cut.md#2-an-elementary-chain-from-one-rail-to-the-other) are nonempty. No proper passage of at most \(\tau H\) steps crosses from A to B. Such an arc from the top index of its starting rail would leave the sink.

When both indices are positive, the directed reachability from \(Q_j\) to \(P_i\) gives a crossing from \(Q_{<j}\) followed by P bypasses as in the second hypothesis of [pinned-prefix progress](pinned_prefix_progress.md#1-claim). Use the last departure from Q. On P record the initial landing and then just the successive strict record highs up to i. At any such rise the departure is strictly below the preceding record, as required, even if some intervening transitions were suppressed. These short movements can overlap physically. Apply the repricing result to get a private chain of total length at most \(\eta H\). The same holds from \(P_i\) to \(Q_j\). There is no chain requirement when one index is zero.

The two-entrance theorem now supplies a path of \(o(H)\) steps from A to B avoiding the two boundary sites. Trim it at successive rail visits. An original rail edge cannot cross that cut. Thus there is a proper short crossing of the cut, impossible. This proves the assertion. It is important that connectivity is required of the positive inputs. Input zero has no further backwards move.

## 2. Exact group hypotheses after a possible diagonal

Suppose that on such a sequence there are n private rungs, all from different P sites to the same site \(w=Q_j\), with \(n\to\infty\). Their interiors avoid both rails and each other. Hold all rail prices at minima, and write x also for the physical P coordinate of a rung's start. Let its selected price be \(p_x\le H/32\). Require that \(x+p_x\) and \(x-p_x\) each be injective. The actual supports use whole slots.

Let k be the number of different ordinary linkage totals through \(H/3\). Assume \(k=o(n)\). We also require that any list of \(O(k+1)\) mutually disjoint logical paths off the rails meets only \(o(n)\) indicated rung interiors. A sufficient condition is that there is a set Z of \(o(n)\) logical sites such that after omitting \(o(n)\) rungs meeting it at a start or internally, every component off the rails and Z contains interiors of only a bounded number of remaining rungs. Indeed the paths split into \(O(k+1+|Z|)\) pieces in those components. One does not delete rungs merely because their terminal w is in Z.

**Claim.** Such a group is impossible. A trivalent marker terminal cannot be w, since each rung uses a different edge there. In particular j is positive. Drop the at most two P endpoints and let i be a median retained start index. Use a sufficiently small fixed threshold \(\tau\) for repricing with \(\eta\) as small as needed below.

There is no proper passage of at most \(\tau H\) steps from \(P_{<i}\) to \(Q_{>j}\). Its true minimum is at most \(H/100\) by choosing \(\tau\) small. After dropping the rungs touched by this one passage, take its crossing with the P prefix and Q suffix at its ends. Cross the other way at any indicated rung strictly later than i on P. The varying part of the total is \(p_x-x\), giving \(\Omega(n)\) affordable linkage totals. Likewise there is no such proper Q bypass strictly spanning w. Install it in Q and use the first and any later untouched rung as a detour on P via w. The same injectivity gives the contradiction. All these comparisons use at most two indicated rungs and have total below \(H/3\). A fixed passage meeting a rung inside a true slot has a shared logical site unless they are the very same direct edge. The latter coincidence is impossible in the strict tests.

Apply §1 from the input j on Q until first reaching \(P_{\ge i}\) or \(Q_{>j}\). The latter cannot be first by these two exclusions. Take the last transition from Q and keep record highs on P. Again [pinned-prefix progress](pinned_prefix_progress.md) supplies a genuine private chain of total off-rail cost at most \(\eta H\), from some \(Q_l\), \(l<j\), to an index at least i. This use does not presume that the newly priced chain is made from the same short movements or even from their union.

## 3. A whole affordable list through the median

Use the notation \(b_0,(a_t,b_t)_{1\le t\le m}\) of [the chain lemma](two_entrance_cut.md#2-an-elementary-chain-from-one-rail-to-the-other), with actual physical coordinates on P and prices \(c_0,c_1,\ldots,c_m\) of the crossing and bypasses at minima. Take the chain only up to its first arrival of index at least i. Every choice made below is affordable. Indeed the bypasses of either parity of t have disjoint open P spans, allowing equality at consecutive ends within that parity. Install them together on P. Each of the two resulting simple paths has at most \(\eta H+o(H)\) logical steps. Thus by uniform short-minimum cost, with \(\eta\) chosen sufficiently small, the sum of **all** these bypass costs is at most \(H/50\). The first crossing costs at most \(H/100\) separately. The other rail portions and one indicated rung will fit under \(H/3\). No physical upper bound has been inferred by summing individual little-oh estimates on an unbounded list.

Write \(s_t=b_t-a_t-c_t\), of either sign. Two consecutive bypasses strictly overlap in the order
\[
               a_t<a_{t+1}<b_t<b_{t+1}.
\]
The reversal using them both and P back across the overlap gives a saving which differs from \(s_t+s_{t+1}\) by twice the positive overlap. At least one of these two savings or the reversal is nonzero. Use such changes independently for pairs starting at \(t=1,4,7,\ldots\), whose full spans have disjoint interiors. These are genuine P replacements with Q held, so \(m=O(k+1)\). Drop indicated rungs whose open interiors meet this chain, at cost \(o(n)\) by §2. Also drop the chain endpoints. There remain \(\Omega(n)\) rung starts strictly before i.

For each such start x take the first arrival \(b_t>x\), with \(t=0\) allowed. Use the [chain linkage](two_entrance_cut.md#2-an-elementary-chain-from-one-rail-to-the-other), exiting at x via the designated rung to w. On the continuing P path after \(b_t\), freely install any nonconsecutive list \(E\subseteq\{t+2,\ldots,m\}\) of future bypasses. This is legal since \(a_{t+2}\ge b_t\), two nonconsecutive bypasses share at most an endpoint on P, and all the open supports are disjoint. On the other paths only earlier P positions have been used. The total cost, up to a constant independent of all choices, is
\[
                 x+p_x-\sum_{u=1}^{t}s_u-\sum_{u\in E}s_u .      \tag{1}
\]
Indeed the P parts removed are the successive intervals \([a_u,b_{u-1}]\) and \([x,b_t]\), so their total length is \(b_0-x+\sum_{u=1}^t(b_u-a_u)\). The deleted Q gap and first crossing have fixed costs.

Apply [the online correction](ordinary_repeated_vines.md#3-the-online-correction) with \(D_t\) consisting of all \(x+p_x\) for this index t, shifting the indexing by one and prefixing a zero saving for \(t=0\). It gives at least half the size of the union of the \(D_t\)'s in true linkage totals. That union has \(\Omega(n)\) different elements by the other injectivity. This contradicts \(k=o(n)\) and proves §2.

## 4. Returning to one fixed small reference

Suppose an extremal sparse sequence exists. Choose the rigid stops and green-ear changes with arbitrarily small fixed positive \(\lambda\) in [the extremal construction](extremal_sparse_root.md#2-a-rigid-occurrence-without-macroscopic-exterior-cost). At fixed \(\lambda\) the actual linkage has size \(\Theta_\lambda(H)\) and its cost at minima is at most \(\lambda H/3+o(H)\). Use the disjoint-mark case. If the two marked edges meet, one rail is a singleton at a trivalent e pole, so any private list of rungs with a common receiving site has bounded size.

On some such sequence there is **no linear family** of private crossings of the following kinds, in either direction:

* fixed bounded prices,
* power prices available through \(H/128\), or
* sets of at least two available prices of cardinality at least a fixed positive fraction of their offered maximum, that maximum at most \(H/128\).

This is a statement of existence of a sufficiently favorable sparse-opening sequence if the extremal assumption holds. It need not hold at every prescribed reference size. To verify the quantifiers, suppose arbitrarily small fixed choices had a subsequence with a linear family. At that fixed size use [dense receiver concentration](dense_receiver_concentration.md) with linkage cutoff \(H/2\), also using its short-price version. We obtain one receiving site with \(n=\Omega_\lambda(H)\) arms. Their two signs can be made injective on a still linear sublist by the power test, the selection in §2 there, or a common bounded price. From [the six-foot separator](six_foot_transversal.md#4-meaning-for-two-available-tracks) the sufficient interference condition of §2 here holds, with \(o(H)\) marked vertices and at most five indicated interiors per surviving component after dropping the touched rungs. For the two signs use the same reference prices on the rails throughout.

Now choose \(\lambda\to0\) by selecting one sufficiently late member of each of these countersequences. Keep explicitly \(n\to\infty,\ k/n\to0,\ |Z|/n\to0\), the vanishing ratio of the number of dropped rung interiors to n, and the vanishing normalized reference length relative to H. The true path-maximum constant is uniform by the cycle cover and \(p_X/H\to\rho\). The short-minimum estimate is also uniform on this diagonal, by [the short edge-deletion proof](sparse_rigid_sealing.md#2-a-large-raw-in-a-short-expensive-passage) on the original H scale with the same bounded number of marker losses. For the nonbare bound at cutoff \(H/(2\rho)\) require its uniform supremum divided by H to tend to zero in selecting these late members, possible by the fixed-size extremal conclusion. Thus all hypotheses of §§1–3 hold on the diagonal. No positive lower bound on \(n/H\) on that diagonal is needed. The contradiction proves the assertion.

The third case concerns the specified menu and the actual available prices on its own support. It does not imply that an arbitrary single bare passage of diverging price has a second option. Both here and in the preceding reductions the proof is mathematical and depends on the cited comparison and limiting arguments.

[Finite controls](check_residual_receiver_exclusion.py) and [receipt](check_residual_receiver_exclusion.txt) test the transition graph, sink cuts, single-rail shortest residual chains, endpoint ties, internal departures and the exact weighted suffix identity on small logical graphs. These graphs are not asserted to have the physical hypotheses. The finite controls do not verify the asymptotic comparisons, existence of a sparse opening or the height-band argument.
