# Many expensive fans to one reference path can restart in parallel

2 January 2027 UTC. A fan from a foot of one open component to two different rail sites may be expensive even though a single route is short. The [interval dual](radial_fan_dual.md) can be paid **before** a meeting with any other chosen short route. This is the key to using the improved price scale even when many tests lie in a single component. An application to [the extreme contacts](radial_extreme_chords.md) follows separately.

## 1. Finite simultaneous statement

In a finite graph use a set R of terminal sites. Keep distinct \(x_i\in R\) and starts \(b_i\notin R\). Use paths from \(b_i\) to \(R-\{x_i\}\), open off R, and require two disjoint paths apart from \(b_i\) to different such targets for each i. Suppose every such fan has total length above \(20h\), where \(h\ge 100\). For each i the one-path minimum is at most \(t\le h/100\). We also have separate approaches \(E_i\) from \(x_i\) to \(b_i\), of length at most t and otherwise off R. Assume the following.

* The \(b_i\) are distinct. The initial approaches are disjoint, including at their ends.
* All paths from any other \(b_j\) to R missing \(x_i\), internally off R, avoid \(E_i-\{b_i\}\). For i itself any route to the allowed targets avoids \(E_i-\{b_i\}\).

These conditions hold when \(E_i\) is the single edge into the component, or when its interior lies in a private part joined only to \(x_i\) and \(b_i\) in the working graph, with other starts outside. We use unweighted lengths in this proof.

On a fixed positive fraction of the list one of these outcomes holds. At each retained i there is a set \(S_i\) on a single shortest route \(J_i\) to R (never containing \(b_i\)) such that either

* \(|S_i|=1\) and the surviving distance to the other R sites is finite and at least h, or
* \(|S_i|\le t\) and this distance is in \([h,2h+t]\).

In the first option the deleted site may be the terminal of the chosen shortest path. For each i take the closed ball of radius \(\lfloor h/10\rfloor\) at \(b_i\) after deleting R and \(S_i\). The balls are mutually disjoint. We can require in the second option that the balls after deleting \(S_i\) and just \(x_i\) have this same property, since the others of R have distance at least h. All retained routes and balls are in the indicated real graphs.

## 2. Consistent first contacts

Use a fixed ordering of edges to break shortest path ties toward R by the sum of distinct binary edge weights, minimizing the unweighted length first. Thus any shortest subpath off R between given sites of a component of the graph minus R agrees with any other such chosen subpath. In particular intersections of \(J_i,J_j\) among their open-component sites are a single interval on each. The same holds including a common terminal end, in which case the intersection ends in that terminal: the two tails from any meeting are shortest with that terminal fixed and have the same tie rule.

Discard pairs of indices with the last site of \(J_j\) equal to \(x_i\), retaining a third of the list by a 3-coloring of the graph with at most one outgoing arrow per j. When \(J_i\) meets \(J_j\) off R, take their first such site w on \(J_i\). From w some flank of the path \(E_j J_j\) ends in a true R site other than \(x_i\), avoiding \(J_i\) after w. Indeed on opposite traversal orders choose the flank pointing away from the common interval. With a common terminal the backward flank toward \(x_j\) works. When the intersection is a singleton at most one flank can visit the other terminal of \(J_i\). The first-approach privacy ensures that appending \(E_j\) if needed cannot introduce a further \(J_i\) hit except at \(b_j\) itself. If w is not \(b_j\) and the backward flank on \(J_j\) misses \(J_i\) after w then \(b_j\) is not on \(J_i\). Thus an actual exit of cost at most \(2t\) is available.

Apply [the interval proof](radial_fan_dual.md#2-an-interval-dual-and-one-usable-sublist) at i using the same virtual sink and bypass cutoff h. At a first meeting w the just found exit, followed by the formal sink edge, is a bypass covering every J site strictly **after** w, including its terminal. Therefore one of the following holds.

* An uncovered site exists. Pick one as \(S_i=\{c_i\}\). A different \(J_j\) can in principle meet \(J_i\) first **at** \(c_i\). At this option we handle that separately in §3.
* The minimum cover exists. Let w be the earliest meeting over the entire remaining list, considering only meetings off R. The total dual weight after w is at most \(2t\). Discard the covered intervals meeting w, the intervals wholly to its right, and those containing its terminal site if needed. There are at most two covering intervals at any one site of an irredundant optimum, by the separation of nonconsecutive intervals in the dual proof. Thus at most \(4h+2t\) total cost is lost, using dual tightness for the intervals to the right. If there is no such w only the terminal intervals need be dropped. A parity sublist of the remaining intervals still costs at least h. Take the same first crossing as in the dual proof. This gives \(S_i\) wholly disjoint from all the other \(J_j\), with the same distance guarantee. In particular the terminal is not lost in this version.

In the second case a ball meeting \(J_j\) would reach \(J_j\)'s end at extra price at most t by that disjointness. This is impossible, as the latter is not \(x_i\). Thus the balls avoid the other additional losses. A meeting of two balls now reaches the other start and its own original position at additional cost at most \(h/10+t\), since \(S_i\) misses both its short route and its approach. This proves disjointness on the second-case sublist.

## 3. One lost site

In the uncovered case, exclude choices with \(c_i=b_j\) at a different retained j. This costs at most another factor three by the distinct starts. If ball i meets \(c_j\) then this site is not in R or \(S_i\), by definition of that ball. Following the two flanks of \(E_jJ_j\) gives two internally disjoint routes from \(c_j\) to two different R sites, both distinct from \(x_i\) and both of cost at most \(2t\). At least one misses \(c_i\), contrary to the distance at i. Therefore each ball misses every other \(c_j\). If two balls intersect use the route from \(b_i\) to the meeting point and then to \(b_j\), continuing via \(E_j\) back to \(x_j\). This misses \(c_i\) because \(E_j\) is private off \(b_j\), \(c_i\ne b_j\), and \(c_i\ne x_j\) by the terminal exclusion. Again the price is too small. This proves §1 by keeping either of the two cases with more indices.

## 4. When the first distance itself is large

Suppose now that a different list has just one specified foot \(a_i\) at a neighbor of \(x_i\), with finite distance at least t from \(a_i\) to \(R-\{x_i\}\) off \(x_i\). For \(t\ge10\), balls through radius \(\lfloor t/5\rfloor\) from the feet in the graph minus R are disjoint. A meeting would allow a connection at cost at most \(2t/5+1\) to another position \(x_j\). In particular repeated feet are impossible for this list.

The small- and large-distance arguments count different positions. Neither treats a small set of possible initial sites at very high multiplicity as a large family.
