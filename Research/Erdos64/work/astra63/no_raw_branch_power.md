# Real power arms from a decorated branch with occasional missing sites

29 December 2026 UTC. This is a physical one-defect comparison with no raw interval hypothesis. A label b can be an actual site. Under a simultaneous successful fold it can also be a common exterior site with the genuine label retained on unfolding each particular power path. The comparison uses fresh graphs, so require the one-defect comparison through their orders. In the \(N=\infty\) applications this is automatic.

## Missing sites on one ray

Use a bare simple path starting at v. At successive distinct positive depths
\[
      1=r_1<r_2<\cdots<r_s,\qquad r_{j+1}-r_j\in\{1,2\},
                                   \qquad r_s-r_{s-1}=1
\]
take physical arms to b off the path, meeting each other only at b. An arm may be a unit or a connected graph with at least one incidence at each end and all interior degrees at least three. The entire displayed physical configuration is simple and dyadic-free. Write \(A_i\) for the set of actual arm lengths at depth \(r_i\).

**Claim.** Some \(A_i+r_i\) contains a power, allowing two. That route from v uses just the prefix through depth \(r_i\) and the arm there.

If the first arm contains a direct edge, use two. Otherwise make two bare rails starting at a fresh pair of sites joined by a unit rung. Attach the first arm at this same pair. Move between successive levels by advancing one rail by one when the gap is one and both rails by one when it is two. At each level attach the corresponding arm as a private rung. Use the entire arm, identifying its two ends with the rail pair and keeping its open interior. The resulting graph is simple. Distinct levels have different pairs of ends. A site shared by several successive levels is a single rail site.

Every internal rail vertex has its two rail edges and at least one incidence into a rung. A starting site has the additional initial unit, and is full even if it never moves since then it has at least two arm incidences. At the final pair only the last advancing site can be bivalent. These are the true degrees before any contraction of an arm.

Any simple circuit leaving one arm must traverse that arm just once between its endpoints. Beyond circuits within individual arms, a simple cycle here uses exactly two rungs. Indeed the selected rung ends on either rail must be paired in consecutive order by disjoint rail segments. Ties give a trivial segment. Both rails give the same consecutive pairing, so four or more rungs would give separate cycles. With two arm rungs the price lies in \(A_i+A_j+r_j-r_i\) for \(i<j\), already excluded by a real physical cycle in the old graph. The one-defect comparison therefore forces the initial unit rung with some arm i, giving the claimed price \(1+(r_i-1)+A_i\).

In particular a branch with marks at depths \(1,3,4\) works, though the depth-two site may have no private arm at all. The ordinary first-two test is the case \(1,2\). No bound on any of the arm orders, costs or relative gaps has been used.

### Two boundary sites

There is also a useful variant when all gaps are two. More generally let the bare path have distinct end sites v and w, total length d, and at least two arms, the first and last at distances one from the respective ends and all gaps one or two. Either d is a power or some arm with its distance from **one** end gives a power. Indeed add a final unit rung at the pair of the last arm as well as the original initial unit. If either end arm is direct take two immediately. Otherwise all rail sites are full. The two unit rungs together give length \(1+(d-2)+1=d\). With only the final unit the same calculation as at the first unit applies from w. The construction uses just d rail sites and the original open arm interiors.

For instance along three consecutive short links of the half-length graph below, one obtains a power arm at one of the two outer vertices via at most five bare steps to the selected mark. This uses d equal to six. The conclusion applies even if neither of the first two-edge and last two-edge contact positions individually supplies a power at its neighboring outer site.

## Terminating at a full two-terminal block

Another ending is possible. Allow arbitrary gaps one and two from the first depth one through the last marked depth \(r_s\), with no condition on the final gap. Now the path may end at x just one or two steps beyond \(r_s\). Take a two-connected bare block J at x, disjoint from the path except at x, with physical arms to b at all its bivalents except possibly x and one other site y. These arms are private in the same sense. Assume at least two such arms at sites other than x and y. Retain only the indicated arms of J. The full configuration is again simple and dyadic-free.

There is a power route from v to b within this branch. Make the same two rails, extending by the last one or two steps to a final pair. Attach J with its arms as the final rung with endpoints x and b. At x the block supplies degree at least two and at b the two indicated arms supply degree at least two. Both ends thus become full on the rails, leaving only y possibly bivalent. The earlier argument applies. Within this last rung all cycles are old, and a price used between x and b is an actual x-to-b path there. We do not claim that it misses y.

Without any initial path or marks one can take \(v=x\). Keep J with its arms. If x has a direct edge to b take the unit, and with a common neighbor take two. Otherwise identify x and b. The result meets the comparison, hence supplies the required power.

If x is at depth one and there are no earlier arms, place this final block at the initial pair with the unit rung. Its endpoint degrees already suffice.

We will also use the case where the ending site y of J is a **shared exterior site**. For this variant assume a nonempty initial path and merge y into b in the final rung only, making the final two contacts x and this merged site. The old y and b have no direct edge, since the retained arms are based only at interior bivalents. A duplicate adjacency after merging yields a two-step path between y and b. A new direct edge between the final contacts that would duplicate the initial unit yields a two-step path between v and y. Otherwise simplicity and the same degree condition hold.

The forced dyadic now gives a genuine power path between two of
\[
                                  v,\ b,\ y
\]
missing the third internally. Within the last rung a forced new dyadic opens to a y-to-b path. A cycle between it and an earlier arm either lifts as before, or traverses up to y instead of b, giving a y-to-b path via the earlier arm. A cycle between the last rung and the initial unit instead opens from v to y or b. The final contact is used only once as an endpoint in each such transit. No concatenation of two separately chosen prices inside J is assumed.

## A degree bound for congruent bare networks

Let K be a bare finite simple two-terminal network, either a single edge or 2-connected on adding its terminal edge. At each internal bivalent put one private physical arm to the same exterior site b, with the degree and simplicity assumptions above. Require the whole physical graph to be dyadic-free. Let P bound its longest simple path length. Suppose
\[
           \text{all simple terminal passages in K agree modulo }g>2.
\]
Under the one-defect comparisons,
\[
                   \boxed{\Delta(K)=O((1+\log_2 P)^2).}           \tag{1}
\]
The constants are absolute and include [bare embedded loss](embedded_loss.md). For \(g\ne4\) the degree bound improves to \(O(1+\log_2 P)\). The hypotheses include arbitrary two-lead arms and require no interval on a through menu. K is the bare part of the network, so its degree does not count the extra arm at a bivalent.

It suffices that the order of K with all its arms be strictly below N. The new rails through a terminal level of depth r have \(2+(r-1)=r+1\) sites in total, no more than the r-edge original prefix with b. The arm interiors cost the same as before. In the block ending count x among the rail sites and the other sites of J just once. Mergers and prunings only decrease order. For a successful simultaneous fold ensure the same comparison at the folded order. A fixed path bound must include the realized powers after unfolding.

### Terminal degrees and the rigid band

Take the [reduced rooted decomposition](clean_strands.md#decomposition-and-clean-pieces). The congruence passes to each expansion by substitution in a fixed terminal path. Any nonpath subnetwork arising there has at least three internal bivalents. Indeed a nonbridge block on its terminal chain would otherwise give a [fixed-pair two-spare step](fixed_two_spare_step.md), contrary to the congruence. Every other block can be held fixed. The internal bivalents in this calculation retain their entire bare stars from K, so restoring their private arms supplies at least three incidences at b. Hence the degrees of both poles in the bare subnetwork are at most two. If one were greater, only the opposite pole could be deficient, and a leaf there can be pruned. This gives a forbidden smaller one-defect graph. The same degree upper bound holds trivially for paths.

At its first appearance as a nonpole, a site introduced in a series node has degree at most four by these pole bounds. Parallel nodes introduce none. In a rigid node a nonpole has bare degree at most twice its degree in the skeleton. The real outer terminals have at most two links besides the marker by the pole bound. Thus in every ordered band there are at most four incidences to its two local terminals, including the ends of the whole rigid node. Each site of the band has at most two such incidences by simplicity of the contracted band.

Fix v in the interior of one band. Each internal link has a weight w with \(g\mid 2w\), by [the band identity](interior_weights.md). Here w is the length of a genuine route in its expansion. In particular no such link is an ordinary bare edge. Call a link short if its bare expansion is exactly one path of two edges. This can occur only at \(g=4\). Call all other internal links long, including **all** nonpath ones irrespective of their shortest routes.

### From v through a chain of short links

Take any simple path of short links from v to a site w, allowing \(w=v\) for the empty path, followed by one long link \(wy\). Suppose y is outside the initial path. We claim a power path from v to b within this branch. Every short link supplies its interior mark, giving the odd depths along the initial path.

If the long link is a path, use the first two interior sites. They are bivalent, and give the required final unit gap. If the link is not a path, take the block chain of its expansion up to and including its first nonbridge block J in this direction. With at least three initial bridges we can again use the first two interior sites. Otherwise let the number of initial bridges be \(p=0,1,2\). When \(p=2\) keep the intervening bivalent as one further mark. The distance from the last mark to x, the entry to J, is now one or two, or x has depth zero or one in the case of no preceding marks. All internal bivalents of J except the two chain contacts have arms. At least three are present by the fixed-pair comparison on J. Apply the block ending above. If the far chain contact of J coincides with y, only the unmerged version was used so far. The bound permits a passage through y in this case.

For a nonempty short-link prefix we also have the three-label version. When y is reached in the final J, merge y and b as above. In all other cases the original construction already gives the v-to-b power avoiding y.

Put \(L=1+\lceil\log_2(2+P)\rceil\). The long links directly incident with v have pairwise disjoint interiors, different far ends and disjoint decorations outside b. Even when a route uses a far end, the routes meet only at v and b. Two distinct such power routes of equal length at least two would make a real dyadic cycle. All the retained arms are at internal sites, so the prices are at least two. Thus at most L long links are incident with v. This already treats \(g\ne4\).

### The half-length graph when \(g=4\)

On the band's interior vertices let H have just the short links as edges of unit length. It is simple and dyadic-free, since a dyadic here would lift to twice that length using the private two-edge paths. No claim is made about arbitrary contracted networks. Let T be all sites except v incident to a long internal link. Take a maximum family of simple paths in H from v to T, disjoint except at v, with different final sites. Stop at first hits. Write t for the number of paths. By vertex Menger there is a set Z of size t excluding v which blocks all such paths, allowing deletion of targets. Take S to be the component of v after deleting Z in H.

In \(H[S\cup Z]\) mark Z, v and the sites meeting either local terminal in the band. At most four such terminal incidences occur. Every site of S other than these marks keeps its entire star of the 3-connected capped band. Indeed it misses T and therefore all its internal links are short, with other ends in \(S\cup Z\). The boundary-three test holds on the marked subgraph by the 3-connected cap whenever there are at least three sites left outside a tested set. Apply [bare embedded loss](embedded_loss.md) at this genuinely dyadic-free unit graph of order below N. Consequently
\[
                             \deg_H(v)=O(1+t).                    \tag{2}
\]

For each first-hit w take any incident long link \(wy\). Discard those with \(y=v\), at most L in all. A remaining y cannot be an internal site of any retained prefix, since y belongs to T. It can be another first-hit site. Thin by a factor at most three to prevent that collision: if y is another w, direct an arc to that record. Outdegree at most one gives a 2-degenerate underlying graph, so a largest color class of a 3-coloring suffices. We now have disjoint branches except at v, b and possible equalities among far y's.

One branch per distinct y gives disjoint v-to-b powers, allowing that y on the individual path. There are at most L distinct y's. Within one group having the same y, use the three-label version independently on every member. Each resulting power path uses one pair from \(\{v,b,y\}\) and misses the third label internally. Its length is at least two, because the original selected edges include no direct edge between any two of these three labels. The open supports are disjoint including at all other skeleton sites. At a fixed pair and price two paths would make a physical cycle of twice the power. Hence at most \(3L\) members have the same y.

This gives \(t\le L+9L^2\), proving (1) by (2) and the earlier degree accounting. In particular the internal high site in a stationary strip with genuine private arms cannot have degree above this scale in the absence of a through variation of difference gcd one or two. The statement gives a polylogarithmic restriction and does not provide an absolute degree cutoff.

The [finite rail control](check_no_raw_branch_power.py) and [receipt](check_no_raw_branch_power.txt) check degrees and all simple quotient circuits for both principal endings through seven rail advances. These are finite wiring checks. They do not check the graph comparisons or realize any hypothetical physical arm family.
