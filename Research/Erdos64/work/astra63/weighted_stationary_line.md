# A bounded change in the objective on a stationary line

Use the [physical line hypotheses](controlled_skeleton.md#the-line-cannot-contain-an-anchor) in the growing one-defect comparison regime. Keep the full mass-transport identity between line sites jointly with weights and cut decorations, stationarity at line sites, local finiteness, dyadic exclusion in ordinary physical units, the two levels of finite-fragment flags, no marks, full stars, at most two ends and no finite side behind a single site. Give actual edges weights in a fixed finite subset of \([1,K]\), as part of the decorated law. Require that no finite subarc of a designated line admit a simple replacement with larger **weight sum**, missing the rest of the lines. The weights affect only this optimality. No cycle or finite comparison uses their sum in place of length.

**Written implication.** The same structural chain conclusion holds, with a maximum-weight traversal in each traversed cell as in [the earlier proof](chain_density.md#the-limit-must-be-a-chain). Thus a positive fraction of roots cannot be logical anchor sites admitting the three disjoint exits in that application. This note gives the changes needed for a weighted objective. It uses the prior line, integer, crossing, and damaged detour arguments.

## Reduction to one stationary line

When a two-ended graph has no cutvertex, the [two-ended line calculation](line_root_two_ends.md) still excludes it. For more than one line the proof did not use a length objective. For the unique line the use of optimality is to give finite mean bounds for proper passages between successive selected guards, including extensions across a fixed number of guard gaps. The bound becomes K times the former bound: complete the passage on the guards to a replacement, whose ordinary length is at most its weight and whose weight is at most that of the original interval. The ensuing integrability, matching and frequency arguments are unchanged. With cutvertices the two-ended chain conclusion already follows from the one-site condition and the line-root transport as before.

In one end, the graph is 2-connected and the [one-ended theorem](line_root_one_end.md) gives a unique line with positive ordinary ambient speed v. In particular, using the physical order coordinates on L,
\[
       d(L_i,L_j)=v |i-j|+o(n)\qquad (|i|,|j|\le n)
\]
uniformly. We work almost surely in the corresponding stationary law.

The [sparse feet and off-line finiteness proof](line_unmarked.md#sparse-feet-without-integrability) works with this objective. An infinite block attached through two line feet still supplies unbounded lengths for a fixed span, impossible. In the distinguished positive-density component, consecutive connections have length at most K times their foot gap, so the expected charge on the original line for the second line is still finite. The escape-to-opposite-ends argument needs only that the step costs be sublinear relative to position. In the [tripod bound](line_unmarked.md#a-deterministic-packing-estimate) use the tree path weights divided by K for all pair comparisons and dyadic binning within the estimate. They are additive tree distances between \((a/K)|i-j|\) and \(|i-j|\) on the selected feet. Use a fixed constant in place of two for the positive stem when needed. The reversal and four-ear paths still improve because the weight divided by K on a skipped line gap is at most its ordinary length. The estimate only bins these real costs and counts tripods. There is no integer adjustment or dyadic cycle test in this use. Thus its bound with \(a/K\) and the same two-level flag argument exclude infinite components off L.

## The two ordinary rates

For an integer interval \([i,j]\) keep its line sites and all edges between them, together with every component off L whose **entire set of feet is in that interval**, including all its contacts. This graph is finite by local finiteness and the preceding conclusion. Every such component has at least two distinct feet by 2-connectivity. For \(i<j\) let \(a(i,j),b(i,j)\) denote the minimum and maximum actual simple lengths between the endpoints in this graph. Put both equal to zero at equality. We have
\[
        d(L_i,L_j)\le a(i,j)\le j-i\le b(i,j)\le K(j-i).
\]
The last inequality follows from weight optimality. Graphs for consecutive intervals sharing one endpoint meet just there. Thus a is subadditive and b superadditive. By the subadditive ergodic theorem there are stationary rates \(v_0,w\) for a and b respectively. Almost surely, uniformly over \(-n\le i\le j\le n\),
\[
                  a(i,j)=v_0(j-i)+o(n),\qquad
                  b(i,j)=w(j-i)+o(n).                           \tag{1}
\]
Indeed for any fixed accuracy the sites from which the forward estimate holds on all lengths above a fixed threshold have positive limiting density for some threshold. This follows by conditional averaging since these events increase to full probability. Stationary prefix subtraction gives sublinear maximum gaps between these good starts in the window, allowing a slight enlargement. For b, comparison with a good start just before i gives the upper estimate by superadditivity, and a good start just after i gives the lower. For a use subadditivity and the cost at most the length of the short intervening interval to put the inequalities in the opposite directions. For intervals shorter than the errors use the direct linear bounds. Intersect over countably many accuracies.

We claim \(v_0=v\). At fixed k, look at a shortest ambient route from a site to its k-th successor. For increasing R some such shortest route belongs to the retained graph of the interval enlarged by R on both sides, eventually almost surely, since it uses finitely many finite components. Use the minimum inside this enlarged graph as cost. It decreases to the ambient distance and is at most k. In a long interval concatenate these choices every k steps, leaving straight portions at both ends of length \(O(R+k)\). The choices need not be disjoint. The resulting walk stays in the retained graph of the whole interval. Erase loops to get an upper bound on a. Averaging over k possible offsets and applying the stationary ergodic theorem bounds \(v_0\) by the conditional expectation of the enlarged cost divided by k. Take R to infinity and then k to infinity. Bounded convergence of the conditional expectations, or a common a.s. subsequence, gives \(v_0\le v\). The opposite inequality is immediate.

## Filling between the rates

For each fixed positive \(\epsilon\) and spans S bounded below by a positive fraction of n in the window above, simple replacements attain every integer in
\[
                   [v S+\epsilon n,\ w S-\epsilon n]             \tag{2}
\]
of the line parity, and both parities if the graph is nonbipartite. Along a sequence of off-line components W with foot span n tending to infinity the replacements can avoid the **whole** W.

Use the [stationary switch supply](line_speed.md#stationary-ingredients). The existence of a finite change of two in the bipartite case and one otherwise does not require ordinary maximality. In passing to bounded supports on the line use the finite-radius thinning of [the line proof](line_unmarked.md). After enlarging its line interval any finite switch is a pair of paths in a retained graph, by adjoining the straight end portions and including the feet of every component used in either option. Thus such switches with a common finite interval bound have positive frequency for some bound in the realization. In particular \(w>v\), by choosing a positive density of disjoint such intervals, realizing both choices on each, and bounding the resulting difference by \(b-a\) on the whole window.

Choose fixed k so that the invariant conditional average of
\[
                |a(0,k)/k-v|+|b(0,k)/k-w|
\]
is sufficiently small. The choice is possible by bounded convergence, again with a common a.s. subsequence of k. Tile by k-edge intervals using a favorable offset for the **sum** of these two errors. Prefix subtraction and averaging over all k offsets give total absolute length error below \(\epsilon n/4\) uniformly for macroscopic intervals. Reserve \(\lfloor\sqrt n\rfloor\) disjoint bounded switch intervals first and omit tiles meeting them. The omitted tiles, ends and reservations cost \(o(n)\) in this estimate. Fill unused portions with the original line. Every retained tile or reservation uses only its own contained graph, so choices on disjoint intervals are simultaneous. The excluded component W cannot occur on a bounded tile or reservation once n is large. Move from all minima to all maxima one tile at a time, with jumps at most Kk and even in the bipartite case. The independent switch grid has diverging width and step one or two as appropriate. Its translates overlap, proving (2).

## Why an arbitrary subear still has the right bound

There are finite components W off L with extreme feet \(a\le0\le b\) and \(n=b-a\to\infty\), by the [opposite-tail argument](line_unmarked.md#a-degree-free-non-strict-speed-bound). In brief, join the two tails outside successively larger central intervals using one-endedness. A consecutive pair of opposite-side visits to L cannot be a chord at diverging span by positive speed. Use its whole off-line component. These components have \(o(n)\) distinct feet by the same stationarity argument there, using frequencies of sites incident to finite components of large order and positive speed to bound the order needed to span n.

For **every** two distinct feet \(i<j\) in such a W and every proper ear in it of length p we have
\[
                 v(j-i)-o(n)\le p\le w(j-i)+o(n)                \tag{3}
\]
uniformly. The lower bound uses ambient distance. For the upper, W is contained for the entire interval but **not** for either of its flanks \([a,i]\), \([j,b]\). Neither flank contains both extreme feet. Use independent maximum paths on both flanks and the prescribed ear in between. This gives
\[
                       b(a,i)+p+b(j,b)\le b(a,b).
\]
Here b with arguments denotes the maximum function. Apply (1). This is why the upper rate for whole intervals also controls the required subarcs.

Adjoin to W all of its actual feet and just the incidences into W. Its deficit for the two extreme feet is \(o(n)\), since all off-line sites are full. The longest path between the extremes is at most \(w n+o(n)\) by containment, and the shortest at least \(vn-o(n)\). The [damaged detour margin](damaged_margin.md) in its connected version gives \(w\ge(2+\eta)v\) for a fixed positive \(\eta\). Thus \(0<v/w<1/2\).

## Applying the separation of foot prices

Normalize foot coordinates by n and all physical passage lengths and powers by \(wn\). The limiting speed parameter is \(v/w\). Equation (3) gives the two limiting price bounds of [foot phases](foot_phases.md#continuity-and-cuts), and (2) gives the open-interval exclusion there with this parameter. Parities were checked before normalizing. For the Hausdorff continuity estimate a first-hit connection to a proper ear changes its length by at most w times the displacement plus \(o(n)\), by (3) applied to the ear between the old and new feet. Thus the same limiting Lipschitz statement holds. The weighted crossing inequalities concern real passages, have sublinear errors and divide by the same \(wn\). The limiting dyadic grid is still a translate in scale of powers of two. These are the inputs of the isolated mixed pair conclusion.

For [the middle-window exclusion](mixed_window.md) the new P there is an **ordinary longest** proper path between actual feet of a mixed pair, chosen separately inside W. Its physical length is \(w\) times the actual foot span plus \(o(n)\). Use that rescaled span as the unit for all physical prices in the middle-window argument. The feet still have their own span as coordinate unit. All limiting inequalities there use (3) and the same scaled prices, with an \(o(n)\) term disappearing before the strict comparisons. Exact maximality in the middle of the new P is ordinary maximality of this new path, including the chord and three-contact savings, and does not concern the objective on L. Thus the same contradiction excludes a mixed pair. This rules out one end.

The result only relaxes local longestness to a bounded additive edge weighting. It does not allow a distortion on each path chosen independently. In particular a two-ear reversal still has to gain after retaining all its unchanged, possibly reversed sections. The earlier unweighted geometry and detour bounds remain proof dependencies.
