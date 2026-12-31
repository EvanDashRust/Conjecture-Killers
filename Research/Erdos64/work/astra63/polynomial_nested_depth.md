# A polynomial penalty for nested degree-two cuts and for arbitrary raw descents

31 December 2026 UTC. A written argument using [the ordinary two-track bound](ordinary_two_tracks.md), [actual cap geometry](general_pole_geometry.md), [uneven interpolation](uneven_sumsets.md), [the aligned count](mixed_aligned.md) and [Vivian 667 §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/c80c9fa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-667.md). The new point relative to [nested cost](nested_cost.md) is that a gap of the clock between inexpensive active positions is itself occupied by genuine movements or by ordinary two-lead columns. These two alternatives are tested in different ways.

## 1. Claims

There are absolute \(C<\infty\) and \(\eta>0\) as follows.

* In an actual **minimum one-defect** graph H of order N, allowing arbitrary degrees, consider a strictly nested sequence of physical two-edge shores avoiding the designated possible defect. Let h count changes of series class of their boundary pairs, and W the number of sites in the difference of the outermost and innermost shore. Then
\[
                           h\le C(1+W)^{1-\eta}.                 \tag{1}
\]
  The constants do not depend on the orders of the individual annuli or on any fresh-leaf hypothesis.
* In any genuine ordinary derivation strictly below N consider a descending chain of l moves from a raw to one immediate raw term of one of its slots, choosing any term at each step. Openings are rigid or parallel, with series flattened. There is **no maximizing assumption** on this descent. With \(W'\) the difference of the two endpoint raw orders,
\[
                         l\le C(1+W')^{1-\eta}.                  \tag{2}
\]
  More precisely one may use the clock cost T of §2 in place of \(1+W'\). This is a bound in terms of travel and cross prices, even for very large unvisited parts of the physical graph.

No claim is made on the number of strict two-cut inclusions within a single series class. The exponent in this proof is unevaluated because the linear ordinary counting constants are unevaluated.

## 2. The real moves and the arithmetic data

Write \(U_i\) for the full menu of the movement outside the chosen child, meaning the prices on its two through flanks, including all traversed leads and joins, for every possible template using the child. Put \(\Delta_i=\max U_i\). Every choice on one descent extends any one price of the last child to a genuine price at the start. All \(U_i\) are sets of positive integers.

A plain move is a parallel opening with one raw term on the continuing branch and two leads. Here \(U_i=\{2\}\). All other moves are called active. At every active move
\[
                  |U_i|-1\ge\beta\Delta_i,\qquad
                     \gcd(U_i-U_i)\in\{1,2\},                    \tag{3}
\]
where \(\beta>0\) is absolute and can be reduced below \(1/10\). This is [ordinary movements §5](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) and [the small-step test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). We spell out why the maximum in (3) is the **conditional** maximum, even when the chosen term is not maximizing in its parent.

* On the continuing slot the other raw terms have an independent ordinary sum. Each has a unit step and linear count, and the number of fixed units is at most the number of other terms plus two. At a parallel split these are all the costs.
* In a rigid opening the remaining cost is an independent two-track total V between the marker ends and the ends of the chosen slot. If all other nonbare directions are compatible, [ordinary two tracks §1](ordinary_two_tracks.md#1-statement) gives \(\max V=O(1+|V|-1)\) for exactly these linkages, independently of whether the slot is used in a maximizing template. In the incompatible case use the two independent shore turns of the same small-step test, each nonsingleton term having a unit step and linear ordinary count by the one-spare and terminal results there. In all cases excess cardinalities add at least under independent addition. The step one or two at every active move absorbs the remaining additive constants.

For each chosen reference \(u_i\in U_i\), take the actual connector of [the caps](general_pole_geometry.md#bounded-advance-positions-on-a-clock), of price \(p_i\), at prefix displacement \(a_i\in[0,u_i]\). These data are actual integers. The upper cap costs \(p_i+a_i\), the lower \(p_i+u_i-a_i\). One may always find the connector by joining the two selected tracks outside the continuing slot, trimming to the final and first hits. The rigid skeleton stays connected on deletion of marker and slot. An identified pole costs zero at the corresponding join. At a parallel opening use the opposite branch. For a plain move take \(a_i=0\) and choose \(p_i\) equal to 1 or a genuine power at least four as in [the opposing cap comparison](general_pole_geometry.md#a-maximizing-descent). The two leads on a nonbare opposite branch are part of this price.

Thus at any \(i<j\) **all** sums
\[
              p_i+u_i-a_i+\sum_{i<k<j} U_k+p_j+a_j             \tag{4}
\]
are costs of simple physical cycles. In particular one can choose independently at every strictly intermediate move. These are the two distinct end caps, with one actual nested traversal through all intervening levels. Two uses of the same cap or of a shared terminal are not required.

Use
\[
                         T=2+\sum_i(\Delta_i+p_i).
\]
When specifying a cutoff before choosing the references, one may first bound each \(p_i\) by a positive integer \(P_i\) valid for the required reference and use \(P_i\) instead in T. In fact the choice below uses only \(\Delta_i\) to determine the references and works with the actual resulting T. If the order drop at a move is \(w_i\), then \(\Delta_i\le w_i\): on a parent template the step count outside the child equals the number of visited sites outside the child. The chosen connector has length at most \(w_i+1\), since it is simple and meets the child only potentially at its two ports. Consequently \(T\le 2+3W'\).

We will prove that the number r of active moves obeys \(r=O(T^{1-\eta_0})\) for some absolute \(\eta_0>0\). In each run of consecutive plain moves the two unit leads compose to an aligned list with pair prices \(2(j-i)+p_i+p_j\). The [mixed aligned count](mixed_aligned.md#counting-lemma) using just its U and E cases gives, for each dyadic \(S\ge8\),
\[
                       l-r\le 14T/S+(8S+6)(r+1).
\]
Indeed drop the columns with \(p_i\ge S\) as holes, of total count at most \(T/S\). Optimizing at a dyadic comparable to \(\max(8,\sqrt{T/(r+1)})\) gives
\[
                          l\ll\sqrt{T(r+1)} .
\]
This will prove (2), with \(\eta=\eta_0/2\).


## 3. Centering the ordinary and even summands

For an active menu \(U_i\) write \(m_i=\min U_i\) and choose an actual middle entry as \(u_i\). Put \(\theta=\beta/4\). When \(\beta\Delta_i\ge4\) use \(\lambda_i=u_i\). At smaller active moves use \(\lambda_i=(m_i+\Delta_i)/2\). In both cases
\[
         m_i+\theta\Delta_i\le\lambda_i\le
                                      \Delta_i-\theta\Delta_i .  \tag{5}
\]
For the first case count the entries on either side of a median, using their distinct integer positions. For a plain move use \(\lambda_i=u_i=2\). These choices can all be made before T is measured.

Here is a simultaneous interpolation rule for **any sublist** of active moves with summed maxima L and individual maxima at most H. There is an absolute A, depending only on \(\beta\), such that the list sum contains every integer of parity \(\sum u_i\bmod2\) at distance at most
\[
                            \theta L/2-AH                       \tag{6}
\]
from \(\sum\lambda_i\). A negative radius requires nothing.

Separate the summands by their individual difference gcd \(g=1,2\). In each nonempty group subtract the individual minima and divide by g. The normalized sets are primitive, their widths are at most \(H/g\), and the sum of their excess cardinalities is at least \(\beta\) times their summed normalized widths. By [uneven addition](uneven_sumsets.md#an-uneven-sumset-test), after restoring the translations the progression of this class from summed minima to summed maxima, apart from \(12H/\beta\) at each end, is available. For \(g=1\) take just the parity of the references in this class. For \(g=2\) this is already the class's unique parity, including when its individual prices are all odd.

Take a class with summed maxima at least \(L/2\). In the other class, of summed maxima \(L'\), if \(\theta L'\ge16H/\beta\), choose an attainable value of its reference parity within one of its summed center, using (5). Otherwise the actual references themselves give a value within \(16H/(\beta\theta)\). An empty class contributes zero. The larger class supplies all remaining required integers of its own reference parity by (5) with the endpoint losses above. This proves (6), for example at \(A=100/(\beta\theta)\). The centers need not themselves be available. In particular no member of a one-parity list has been changed by a spurious unit.

Use physical prefix sums \(F_i=\sum_{k<i}u_k\) and arithmetic coordinates \(X_i=\sum_{k<i}\lambda_k\). Color each connecting station by the bit
\[
                             F_i+p_i+a_i\bmod2 .
\]
For two stations of the same color the expression (4) with the reference interior has even parity. The center obtained by using all \(\lambda_k\) in the interior of (4) differs from \(X_j-X_i\) by at most \(4B\) whenever \(p_i,p_j,\Delta_i,\Delta_j\le B\), by the displayed cap bounds. This uses
\[
                 p_i+p_j+u_i-a_i+a_j-\lambda_i
\]
for the signed discrepancy. If we vary only some of the active interior moves, every other inner move must be genuinely fixed at its center. This is automatic for plain moves and for \(\beta\Delta_k\ge4\). Formula (6) then applies with the same parity test.

## 4. One interval with many marked origins at every fixed subdivision

Suppose there is no polynomial saving for r. Take a sequence with \(T\to\infty\) and \(r=T^{1-o(1)}\). Indeed a failure for every exponent permits a choice above \(T^{1-1/j}\) at arbitrarily large T for each j. Put \(B=T^{1/10}\). Mark the origins \(X_i\) of active moves with both \(\Delta_i,p_i\le B\), retaining a larger of the two color classes. At most \(T/B\) active moves failed one of the two bounds, so we have \(T^{1-o(1)}\) marks, spaced by at least one.

Choose a fixed dyadic integer
\[
                             K>10^7(A+1)/\theta^2 .
\]
Some half-open dyadic interval I of length \(D\ge T^{.95}\) has at least \(T^{.93}\) of the retained marks in **every** one of its K equal consecutive children. For a proof start with the half-open interval of length the first power above T from zero. If no such I exists, at each level remove one low-count child from every remaining parent, iterating on the others while the parent length is at least \(T^{.95}\). There are \(O_K(T^{.05})\) parent tests over all levels, by the geometric sum of numbers in the full subdivision. Removed marks therefore cost \(O_K(T^{.98})\). Remaining length falls by the factor \(1-1/K\) at each of \(\Omega_K(\log T)\) levels, so is \(O_K(T^{1-c_K})\) for some fixed \(c_K>0\). Every final child still has length at least \(T^{.95}/K\), so its capacity by spacing is at most twice its length. This is impossible.

Write \(I=[x,x+D)\) and let \(J=[x+D/4,x+3D/4)\). Its entire length is tiled by the clock segments \([X_i,X_i+\lambda_i)\), clipped at its ends. No segment in the interior between any two retained origins in I has length more than \(2D/K\), since it contains no marked origin strictly inside and would otherwise contain a whole child strictly inside. The arithmetic coordinates are used for this argument only. We test sums on physical templates.

## 5. Dense and sparse active travel

If active segments occupy at least \(D/100\) of J, take a retained origin in the child immediately before J and one in the child immediately after J. They have the same color. Among their strictly intermediate moves the active summed maxima are at least \(D/100-B\), discarding a possible contribution of the first endpoint segment. Each such active maximum is at most \(2D/(\theta K)\) by (5) and §4. Apply (6) to **all** those active moves. The available radius around the center of (4) exceeds
\[
                             2D/K+4B
\]
for large T by the choice of K and \(B=o(D)\). The origin difference is within \(2D/K\) of the power \(D/2\). This forces that even power in the actual cycle test (4).

Otherwise, apart from length \(D/100+2T/B\) in J, we are on plain columns with \(p_i\le B\). Each plain column occupies exactly two clock units, so the price cutoff costs at most the stated \(2T/B=o(D)\) in length. Choose a real t in
\([x+D/4,x+D/2)\)
such that
\[
                            t,\quad t+D/8,\quad t+D/4
\]
all lie in those cheap plain columns. This is possible by the union bound since \(3(D/100+2T/B)<D/4\). Two of the three columns have the same color. Their origins are different and their gap is within two of \(D/8\) or \(D/4\).

Between these two endpoint moves vary just the active moves with \(\Delta_i\le B\), independently of their cap prices. Every omitted interior move is fixed at an actual center, by construction. At least \(T^{.93}\) active moves are used, since the gap contains a whole child of I strictly between the endpoint origins. Apply (6) with \(H=B\) and \(L\ge T^{.93}\). Its radius is larger than \(4B+2\), so the even power from the selected pair is again an actual price in (4). The endpoint columns play no part in the independent changes.

These cases contradict the chosen sequence. Thus r has a fixed polynomial saving, and the aligned calculation of §2 proves (2). The argument does not infer a polynomial bound for a sparse list on a clock with unaccounted gaps. Every gap in (4) was filled by actual movements.


## 6. Refining an actual chain while retaining its last shore

Use the setting of [Vivian 667](https://github.com/EvanDashRust/Conjecture-Killers/blob/c80c9fa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-667.md). Fix nested proper physical two-edge shores avoiding the root. These are connected induced subgraphs, their two inward ports are distinct and bivalent within the shore, and all other sites retain their H stars. These assertions use bridgelessness, 2-connectivity and comparison strictly below N on each shore. We detail the selection of **one** ordinary raw descent to control the whole depth, because the original annuli need not be single canonical steps.

Retain one shore per series-class run, preserving the order of inclusions. A cycle using one edge of a series class uses every member. For nested shores \(U\supset V\), their cut classes agree exactly when there is no U-terminal bypass of V. Indeed a bypass closes outside U on a simple path in its connected complement, allowing a trivial path if the two outer edges have a common outside endpoint, missing the inner cut. Conversely every cycle through the outer cut must traverse a U-terminal path, and if it meets V it uses its two cut edges. This includes containment of a U port, in which case the two cuts share that crossing edge. Thus returning to a class after a different one is impossible: a bypass already available also avoids all still smaller shores. The retained list
\[
                             S_0\supset S_1\supset\cdots\supset S_h
\]
has pairwise distinct cut classes. We may bound its shell cost by the original W, whether or not the first and last representatives were the original extremes. All \(S_1,\ldots,S_h\) miss the two ports of \(S_0\).

Take \(h\ge2\). If \(S_0\) is not 2-connected, use its series of nonbridge blocks and unit bridges. Each terminal block is nonbridge by the bivalent terminal degrees and absence of a one-contact side. Every nonbridge block is a genuine raw by [the physical decomposition](rigid_connector_budget.md#three-possible-operations). The two boundary edges of \(S_1\) are inside \(S_0\). Removing them isolates \(S_1\) from both outer ends. Unless they are both in a single nonbridge block, both must be bridges: deleting just one edge in any one nonbridge block leaves it connected. Two such bridges would be in the outer cut class, since a cycle using a bridge in this chain must leave \(S_0\) and every passage across \(S_0\) takes every bridge. Therefore \(S_1\) lies in the interior of one nonbridge block and misses its poles, which still have their separate chain connections to the outer ends. Begin at this block. If \(S_0\) is a raw, begin there instead.

Maintain one current raw containing every remaining listed shore, all missing its poles. Its open interior has all original H incidences. If a rigid opening is used, each remaining shore misses every skeleton site. Otherwise a nonempty proper set of skeleton sites would be inside the shore. Every skeleton edge at its cut, other than the marker which misses that cut, would have to traverse a boundary edge of the shore on every representative passage. Different edges have disjoint edge supports. This contradicts 3-edge-connectivity of the completed skeleton. Hence all the shores are inside the open part of the same slot by connectivity and nesting. At a parallel opening all of them are inside one nonbare alternative, also a series slot with its two leads. The two slot endpoints are missed.

In this slot each remaining shore either lies in one nonbridge block missing its two poles, or has two bridges of this **slot chain** as boundary. This follows from the same two-edge calculation: an unseparated nonbridge block remains connected, the two poles of a block containing both removed edges still reach the respective outside ends of the slot, and the open part has no other exterior incidences. Shared vertices in the series chain cost zero and are not counted as bridges. Every physical cycle containing one bridge of this slot uses the entire slot between its endpoints, hence uses all its bridges. Here the slot can have other material on either side of a given block, but it contacts the rest only at its outer endpoints. Thus all the bridge-pair cases have one series class, and there is at most one such remaining shore. It must come first: a shore contained strictly inside a block away from the poles cannot contain one bounded by bridges, since no slot-chain bridge is incident within that open block.

While at least two shores remain, discard the first one if it is the bridge-pair case just described. Take as next raw the one nonbridge block of the slot containing the remaining shores, with both its poles missed. This is exactly one move of §2 and discards at most one listed shore. If no shore was discarded the strict decrease in physical order still gives progress. The process reaches one remaining shore after at least \(h-1\) moves. That shore is \(S_h\), still entirely inside the terminal raw of the descent. In particular **nothing inside \(S_h\)** has been paid for by the moves. Their total order drop is at most W. Apply (2) to this descent to obtain (1).

The closed supports of different alternative choices at a move need not be disjoint. The comparisons use one template per move, with true powers and interiors, and one cap at each of two different end levels.

[Finite controls](check_polynomial_nested_depth.py) and [receipt](check_polynomial_nested_depth.txt) check centering and parity, placement counts, collar estimates and the alignment of physical nested cuts in synthetic pole chains. They are separate from the all-order arguments.
## 7. All moderately sized advances have subpower total fraction

Here is a weighted strengthening on the **elementary** clock. For every fixed \(0<\epsilon\le1\) there is an \(\eta_\epsilon>0\) such that
\[
        \sum_{\Delta_i\le T^{1-\epsilon}}\Delta_i
                             = O_\epsilon(T^{1-\eta_\epsilon}). \tag{7}
\]
In this formula include both plain and active advances and measure T as in §2. The term "fraction" refers to the fraction of T, which includes cross prices. We do not assert that their fraction of just \(\sum\Delta_i\) tends to zero.

The plain part follows from (2) in its T formulation. Deny the active estimate along a sequence with total \(T^{1-o(1)}\) at this cutoff. Write \(U=T^{1-\epsilon},\ B=T^{1-\epsilon/2}\). Excluding the moves with \(p_i>B\) loses at most \(UT/B=B\) weight. On the remaining active origins of maximum through cost at most U place
\[
              \lceil\lambda_i\rceil
\]
points at unit spacing starting at \(X_i\), strictly before \(X_i+\lambda_i\). These are counting positions, not new contacts. Since \(\lambda_i\ge1\), points in different segments can be closer than one, but a half-open unit interval contains at most two points: a segment start is at least one unit from every other start, and only one earlier segment can contribute another point. They total \(\gtrsim_\beta T^{1-o(1)}\) by (5). Keep one color as in §4, assigned at the original origin. Use the same K, increasing it once to accommodate the constants in (6) if necessary.

Section 4 now supplies I of length \(D\ge T^{1-\epsilon/8}\) with at least \(T^{1-\epsilon/4}\) retained counting points in each child. Indeed the total discard over a failed selection is \(O_K(T^{1-\epsilon/8})\), and the final uniform capacity factor two is harmless. At this length \(B=o(D)\). Every marked child thus contains a true origin after a loss of at most \(U+1\) counting points belonging to a segment entering the child from the left. At least a constant multiple of \(T^{1-\epsilon/4}\) active maximum weight starts at true retained origins in each child, since each origin pays at most \(\lceil\lambda_i\rceil\le\Delta_i\) points.

Use the very same two cases in §5. In the dense case choose **true** retained origins in the two indicated children. The displayed bound \(2D/(\theta K)\) on every interior maximum still follows from the existence of true origins in every child, without any use of a fictitious repeated station. In the other case apply (6) with \(H=B\) to the active interior moves of maximum at most B. Their summed maximum is at least a constant times \(T^{1-\epsilon/4}\), from any child strictly inside the chosen gap. This dominates \(4B+2+AB\), so the same power is obtained. This proves (7).

For instance, with T bounded by a constant multiple of the sum of movement maxima and tending to infinity, almost all that sum lies on advances above \(T^{1-\epsilon}\), at most \(T^\epsilon\) such steps. In general, if the clock is charged by a larger upper budget \(T'\) for the same sums, the proof works verbatim with \(T'\) replacing T. Thus the conclusion at the threshold \((T')^{1-\epsilon}\) is an upper bound in terms of that larger budget, even when the two budgets are not comparable.
