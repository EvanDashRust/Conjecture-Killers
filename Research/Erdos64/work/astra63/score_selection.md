# Selecting a line that maximizes the actual local prices

**Updated scope.** [The terminal count argument](degree_free_rim.md) now removes the degree hypothesis in the descendants. In this proof use a fixed bound on logical degree only in the current atom of maximum opened circumference. Use the degree-free true maximum estimate in the same rerouting calculation. The [marks on this rim](rim_flags.md) supply the two-level cut input.

Take a family of actual [private body derivations](general_pole_geometry.md#physical-bodies-and-decomposition) below N with growing maximum logical circumference M, measured on the opened atoms without the incoming markers. Count two for a dipole. Assume a fixed bound on logical degrees and **recursive** availability of a weak interval \([l_e,u_e]\), \(u_e\ge2l_e+1\), in every nonbare slot. Keep the actual menu \(A_e\) as well. Use the [ordinary margin](ordinary_margin.md) in the real-slot form (4) of [visible rim](visible_rim.md). All the earlier comparison dependencies of [rim tightness](rim_tight.md) are in force.

At each index take an opened atom attaining M. Eventually it is rigid. An all-bare sequence here is impossible by [bare loss](embedded_loss.md) on the logical atoms with just the two missing marker incidences. Restrict to nonempty sets of nonbare slots.

## An artificial score with a finite, uniform bill

Put \(p_e=\max A_e\) and \(T=\lfloor M^{1/4}\rfloor\). Give the edges positive integer scores
\[
                      g_e=\begin{cases}
                               p_e & p_e\le T,\\
                               1   & p_e>T .
                            \end{cases}
\]
The second score is used only for optimization. It is never asserted to be an available price.

On **every** simple circuit of length j,
\[
                \sum g_e\le (1+(3+\gamma)/\gamma)j+T^2 .        \tag{1}
\]
Indeed reserve T nonbare edges with \(p_e\le T\), or all such if fewer. Their total score is at most \(T^2\). If any more eligible nonbare edges remain, the reserve supplies width T from the chosen intervals. Add the actual extrema on all the remaining eligible nonbare edges to this interval in turn, keeping the chosen intervals elsewhere. Every gap is covered. The signed cost from all other edges is at most j. Hence the sum of \(p_e-2\min A_e\) on the newly enlarged edges is at most j.

Apply (4) of the visible-rim proof and count at most j further unit scores to obtain (1), even with a unit of slack in the numerator.

Call a simple circuit eligible when it has a nonbare edge or has even logical length. Every such circuit has a permitted price of even parity, which need not equal its score. Maximize total score on **one** eligible circuit. There is an eligible circuit with at least \(M/2\) edges. Take a longest logical cycle and, if necessary, a selected edge outside it. Subdivide the edge once, take a two-fan from its subdivision site to distinct cycle sites, stopping on first arrival, and close with a longer arc. This works also if one or both edge ends already lie on the cycle. Undo the subdivision for the edge count.

Consequently our chosen rim C has length m and total score S satisfying
\[
                  cM\le m\le M,\qquad M/2\le S=O(M)             \tag{2}
\]
for a fixed positive c eventually, by (1). In particular the distribution of a uniform site on C is normalized by logical length. The name rim below refers only to C.

## Remote excursions are sparse

For each R count a largest system of vertex-disjoint logical paths with ends on C and open interiors off C, each reaching logical distance at least R from the rim. The count divided by m tends to zero in the successive upper limit over indices and then \(R\to\infty\). The argument is [logical fans](logical_fans.md#packing-consequence-at-bounded-degree), with the following changes.

1. Use its patch-supply argument with \(|A|=m\) for the sites of this one rim. That proof uses the fixed score cap only to compare the number of sites and the maximizing score. Here (2) already does that. The candidate patches are bounded logical cycles, with a nonbare slot on each.

2. On a patch cycle of at most k logical edges and score above \(2k\), for each pair of its three contacts choose the higher-score arc. It has a nonbare edge since its score is greater than k. All three chosen internal scores lie between half the patch score and its whole score. If the patch score is at most \(2k\), use any arc through the designated nonbare edge for each pair. Either choice gives the required comparison with an absolute factor or a factor depending only on k, after adding the private approach scores. In particular a single expensive patch edge cannot invalidate the comparison.
3. Use only the single-rim part of [the tripod estimate](logical_fans.md#the-finite-counting-input), so the bound is \(O(1+S R_0^{-2/9}\log^{14/3}(2R_0))\) when all tripod ears have score at least \(R_0\to\infty\). Every improvement tested there uses at least one of the chosen ears, hence has a nonbare edge and is eligible after closing. An opened rim path has no asserted comparison against alternatives producing an ineligible circuit. No inter-rim inequality is needed and no other disjoint rim is being optimized.

The resulting sublinear bound contradicts the positive fraction obtained from the contrary family, proving the escape assertion.

## Local prices and optimality

Take a subsequential local limit at uniform sites of C. Record the directed line edges, bare flags, actual price memberships, the true maximum and the ends of the chosen intervals, compactifying positive integer values by infinity as needed. By [true rim tightness](rim_tight.md) the line-edge maxima have finite limiting mean. More explicitly, for every fixed H the edges with \(p_e\le H\) contribute at most S for all sufficiently late indices. Their means are bounded by (2) and every limiting line price is finite by tightness. Apply monotone convergence. The line shift is stationary and the assertion holds at each fixed shift.

The lower-price sum condition of [the ear lemma](rim_ears.md) holds on this same rim. If its W from [visible rim](visible_rim.md) is below \(12M\), the sum of upper prices is at most \(m+2W=O(m)\) by (2). Otherwise \(W\ge12m\) and the descendant circumferences are at most \(W/6\). Use [the six-exception bound](descendant_jump.md#a-maximal-circumference-choice). Thus every edge of a 2-connected limiting component has finite chosen prices, even on the event of multiple visible lines. Bounds on the number of lines or ends do not enter this conclusion.

Now suppose that the limiting component is 2-connected and that just one line is visible. This condition can be imposed on an invariant event. Every visible edge then has **finite actual maximum** almost surely. This follows from [the final rerouting proof](rim_tight.md#the-visible-part-and-the-larger-neighborhood), using (2). For clarity, an infinite actual maximum on a bounded ear would supply a positive fraction of bounded witnesses on the finite rim, at slots whose maxima tend uniformly to infinity after diagonal choice. Uniqueness of the visible line permits bounding the separation in rim indices of both tips. Greedy thinning by bounded degree gives a positive fraction with disjoint supports, including the removed intervals on C. Inserting them simultaneously makes one simple logical circuit (thin further to retain at least half the old rim). Its length is at most M, regardless of score or parity, and it still has a positive fraction on the M scale of distinct slots with divergent actual maxima. This contradicts true rim tightness. An edge not on the rim lies on some such finite ear by the two-fan argument.

Write the resulting line as \((x_i)_{i\in\mathbb Z}\). For every simple path Q joining \(x_i,x_j\), \(i<j\), meeting the line only in that interval, one has almost surely
\[
                         p(Q)\le p(P[i,j]),                     \tag{3}
\]
where p denotes summation of **actual maximum prices** and P is the line.

Indeed if a strict improvement occurs with positive probability, it occurs at some fixed span and bounded distance from the root, with all involved prices at most some fixed integer. On the finite rims this gives a positive fraction of improvements in score since \(T\to\infty\). The witnesses check absence of outside rim hits. Their supports can be thinned to linear size with all changes independent as before. If C contains a nonbare edge, avoid one such fixed edge when choosing an improvement. If C is bare, its length is even. Any single change retaining or producing a nonbare edge suffices. For bare alternatives use one improvement of even gain or two disjoint improvements of odd gain. In every case an eligible circuit of strictly greater score results, a contradiction. A countable union covers all finite violations.

The exceptional-edge score of one gives a controlled total **before** optimization while recovering every bounded actual comparison in the limit. The theorem does not assert the absence of multiple lines or an effective bound on a least counterexample.
