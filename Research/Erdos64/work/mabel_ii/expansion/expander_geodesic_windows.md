# Many cheap unit adjustments on a single physical geodesic

2 January 2027 UTC. A geodesic supplies many seeds for the [frontier rank test](expander_front_rank.md). Short generators need only stay near the seed, even if they revisit the original geodesic before or after the seed. Keeping a formal edge between two farther sites protects the final splice. This gives a quantitative local interval at distances well below the square root scale. Its width can be much smaller than the distance.

## 1. Statement

Use X simple, dyadic-free and 2-connected on \(n\le2N\) sites with at most one below degree three, under strict one-defect comparison and the [guarded quotient inputs](radial_uniform_turn.md#1-parameters-and-statement). Write \(p=1/(1-\delta),\ q=1+p>2\). Assume the [local alternative](expander_local_alternative.md#1-the-local-alternative) with its physical dependencies. Fix an integer \(k\ge1\).

Take an integer \(R\ge3\). A window consists of a geodesic of length \(3R\), with its initial and final R steps regarded as buffers. A successful window has a simple path between the same ends of price at most \(4R\), containing k vertex-disjoint bounded ordinary unit changes under which **all** choices have prices at most \(4R\). Its supports lie on the original window or at distance at most \(R/2\) from the middle R steps. The nonports of the choices have full X stars. Every choice extends safely with the fixed exterior of **any geodesic** containing that window.

For a family of windows having pairwise vertex-disjoint middle portions the number failing this test satisfies
\[
                   \boxed{\displaystyle
                        \#\text{failures}\ll_k
                            n R^{-1-q}\ln^{2q-1}(2R).}          \tag{1}
\]
Nothing is required of the buffers of distinct tests. The tests individually are not asserted independent. Along one geodesic, however, consecutive windows with nonoverlapping interiors admit their changes simultaneously.

In particular if a shortest path P between two actual sites has length d, then, for \(0<\epsilon\le1/4\), the actual terminal lengths in \([d,(1+\epsilon)d]\) contain consecutive integers of interval width at least
\[
        \boxed{\displaystyle
            c\,\epsilon\,
              \frac{d\, (d/n)^{1/q}}{\ln^{\,2-1/q}(2+n/d)}-1 .} \tag{2}
\]
The implicit threshold is uniform over all d and actual terminals. This is a near-minimum interval, without a claim that it starts at d. It has unbounded width at fixed \(\epsilon\) as soon as
\(d^{1+q}/(n\ln^{2q-1}(2+n/d))\to\infty\).
At that point one can also take \(\epsilon\to0\) sufficiently slowly.

## 2. Why a seed stays useful

Fix a family of failed windows. Start J with all their middle R-step paths. It has \(m_0=R\cdot\#\text{failures}\) edges. Grow by adding every actual simple cycle of X of length at most
\[
                       D_j=\lfloor R/(100(j+1)^2)\rfloor
\]
sharing an edge with the previous J at round \(j=0,1,\ldots\), for at most \(C_0\lceil\log_2(2R)\rceil\) rounds. For bounded R absorb (1) by disjointness. At large R all thresholds exceed two. Each edge reached has a chain of edge overlaps from a particular initial middle, at a sum of generator lengths at most \(R/50\).

For such a designation take the **whole original window** of this seed and adjoin a formal edge between its ends. It is a simple cycle in the augmented graph. Along the overlap chain use the [edge marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices), retaining that formal edge. Each intermediate result is a simple cycle. Its other edges lie in the window or on the paid generators. Thus any new sites are at distance at most \(R/50\) from the original middle, and the cost away from the formal edge is at most \(3R+R/50\). This is true even if the generator leading to a designation met other parts of the original window.

Mark all sites of J missing X incidences and its possible X-low site. If the marked fraction were below the fixed constant of [the local alternative](expander_local_alternative.md#1-the-local-alternative) at \(2k+4\), one of the following would hold.

* A bounded adjustable cycle Q is present. Designate one of its edges, obtain the marked cycle just described and join its segment containing the marker to the better complementary Q arc. Discard the at most two bodies meeting the cut sites. At least k whole choices survive by [the two-arc proof](expander_edge_tail.md#2-retaining-a-specified-edge). All Q supports are at bounded distance from the designation, so neither window endpoint is among them for large R.
* A bounded adjustable open set U with two true contacts is present. Designate an edge incident with U. All of U and its contacts again have bounded distance from that edge, and hence miss the endpoints of the resulting window. The cycle through the marker must traverse U properly. Replace its transit by the adjustable one.

In both cases the cost stays at most \(3R+R/50+O_k(1)\). Removing the marker yields a genuine simple path between the window ends with all alternatives within the stated support. In any geodesic containing this window, a site strictly outside the window has distance greater than R from its middle, by geodesicity of every subpath. Thus the replacement misses the entire exterior, and extends the indicated way. We have found a successful starting window, a contradiction.

## 3. Rank and independence

It follows that at each round the physical frontier has size at least a fixed positive fraction of the order, since every component has at least \(R+1\) sites. The number of connected components is at most the order divided by \(R+1\). The [frontier rank estimate](expander_front_rank.md#1-lower-bound-for-any-edge-wave) and hereditary sparsity give a fixed multiplicative increase of the edge count whenever \(\tau_{D_j}\) is below a sufficiently small fixed fraction of the order. But
\[
                      \tau_{D_j}\ll
                         nR^{-q}(j+1)^{2q}\ln^{2q-1}(2R)
\]
by the [localized rank tail](expander_basis_moment.md#1-statements), with [its numerical comparison audit](expander_front_rank.md#2-the-compact-union-at-arbitrary-scales). If \(m_0/(n R^{-q}\ln^{2q-1}(2R))\to\infty\), this is negligible compared with the accumulated geometric factor times \(m_0\), uniformly in j. Taking \(C_0\) large gives a contradiction to the linear edge bound. This proves (1).

Take windows consecutively along one geodesic. The distance between different middle portions is at least \(2R\). Hence the allowed new supports miss each other. New supports also miss all exterior geodesic vertices of their own windows, including all other windows except a possible common endpoint. All changes on the successful windows therefore act independently on one actual simple path. This is where geodesicity, not just internal disjointness of the original middles, is used.

For (2) use \(k=1\) and
\[
             R=\left\lceil C(n/d)^{1/q}\ln^{2-1/q}(2+n/d)\right\rceil
\]
for a sufficiently large absolute C. By (1) at most \(d/(12R)\) tests fail among the \(\lfloor d/(3R)\rfloor\) consecutive windows. Indeed one may choose C uniformly large because \(\ln(2R)\ll\ln(2C)\ln(2+n/d)\). If \(d/R\ge12\), at least \(d/(6R)\) windows succeed. Take \(\lfloor \epsilon d/(2R)\rfloor\) of them. Combining their choices with P elsewhere gives a consecutive interval of at least that width, paying at most R extra per window and keeping at least the true distance. For \(d/R<12\) use the singleton at d and decrease c in (2). This proves the assertion.

## 4. A protected bank and a forbidden short sweep

Here is one direct use, where the outside routes need not themselves be geodesics. On a geodesic P take a fixed central portion of length \(d\ge1\) and \(0<\epsilon\le1/4\). Use R from §3. Call the union U of this central portion and its closed \(R/2\)-neighborhood protected. Fix
\[
                          J=\lfloor\epsilon d/(2R)\rfloor
\]
when \(d/R\ge12\). There exist **one** fixed replacement family in U and \(0\le a\le\epsilon d\) such that it changes the length of any P segment containing this portion by every integer of \([a,a+J]\). Indeed take exactly J successful windows there. Changes off them are never required. The protected family has \(a+J\le\epsilon d\).

Suppose there are exterior paths joining pairs of P sites, each with open interior off P and off U, with the intervening P segment containing the central portion. Let \(l_1<\dots<l_s\) be the prices of the resulting simple cycles before substitution. Every interval \([l_i+a,l_i+a+J]\) consists of actual cycle lengths. Therefore if
\[
                           l_s\ge 2l_1+\epsilon d
\]
some consecutive difference in the list must exceed \(J+1\). Otherwise the union covers twice its lower endpoint and contains a power of two. This uses only one exterior path at a time and the very same adjustable bank on P. In particular, at fixed \(\epsilon\) and \(d^{1+q}\gg n\ln^{2q-1}(2+n/d)\) with diverging ratio, bounded-step exterior sweeps at that span are impossible if they avoid U.

For shorter sweeps, each individual dyadic in \([l_1+\epsilon d,l_s]\) already forces the same gap. This latter version pays no slack on \(l_s\) since the replacements on a geodesic never decrease its length. If the exterior crosses U, neither conclusion follows without a separate disjointness argument.

## 5. The exponent in a family with short supports

Take any list of \(s\ge1\) geodesics of length at least d, vertex-disjoint in X. Assume every one has the short-sweep obstruction of §4 with the following adjustable premise. For each individual geodesic, there is a subsegment of length d and a list of exterior paths giving the stated span, missing its closed \(R/2\)-neighborhood except at endpoints. Assume all successive baseline price gaps are at most \(\epsilon d/(4R)\). Use **one** R for the whole list, with \(d/R\ge12\). In each subsegment fewer than \(\lfloor\epsilon d/(2R)\rfloor\) windows can succeed. Thus at least \(d/(12R)\) windows fail there, using \(\epsilon\le1/4\). By (1)
\[
                            n\gtrsim s d R^q/\ln^{2q-1}(2R) .     \tag{3}
\]
Here the geometric hypothesis need only be verified at the chosen R, not every smaller threshold. The gaps premise is nonvacuous for \(d/R\ge4/\epsilon\). In particular a proportional protected radius and bounded gaps force \(n\gtrsim_\epsilon s d^{1+q}/\ln^{2q-1}(2d)\) whenever the stated premises coexist. The family comparison does not require disjointness among the exterior paths of different tests.

## 6. Checks

Run `python -B expander_window_checks.py` with NetworkX. The [script](expander_window_checks.py) verifies 900 marker moves, 800 simultaneous geodesic replacements and 3,000 exterior sweep comparisons. The synthetic choices check simultaneous support and exact intervals. They are not examples with the full degree or dyadic hypotheses. [Receipt](expander_window_checks.txt).
