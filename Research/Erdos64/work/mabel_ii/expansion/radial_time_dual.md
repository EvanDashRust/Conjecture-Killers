# A long geodesic on one affordable cycle at any fixed linkage rank

2 January 2027 UTC. We refine the [marginal flow certificate](shared_rank_three.md#2-a-path-equal-to-its-own-distance). An expensive linkage between two sites can expose a long path after deleting some sites of a cheaper linkage. Its full optimum may be much too expensive for the inherited terminal price test. Here we prescribe the price and obtain a geodesic of that length **on one genuine cycle**, at the expense of an alternative using just a bounded number of deletions. The lemma is finite. It does not require expansion, a degree condition or order comparison.

## 1. Data and conclusion

Use two distinct nonadjacent sites a,d of a finite undirected unit graph F. Let \(M_i\) be the minimum total length of i internally vertex-disjoint a,d paths. Suppose a p-linkage exists with \(p\ge2\) and
\[
         t=M_{p-1}<h,\qquad M_p>4ph,\qquad 2\le l<h
\]
for integers h,l. Fix any optimal linkage at rank \(p-1\) with union B. We use distances on vertices. One of the following certificates exists.

1. After deleting at most \(p-1\) internal B sites there is a geodesic of length l on an optimal rank-p arm, within its first \(h+2l\) steps. Only the indicated segment has to avoid the deleted sites.
2. There are two simple a,d paths, each of length at most \(h+3l+t\), whose initial segments \(P_1,P_2\) of lengths h and at most h are disjoint off a. Their remaining flanks avoid **both** segments except at the respective starting sites. Thus one simple cycle contains **all** of \(P_1,P_2\). Each \(P_i\) is an initial segment of an optimal rank-p arm, and is geodesic after deleting
\[
                               V(B)-V(P_i).                       \tag{1}
\]
Both flanks can be chosen inside the old and new optimal paths and two shortest connectors to B, each shorter than l, with internal sites off B. In either outcome a restriction to a subarc preserves the indicated metric. In the second outcome the following separation comes for free. For an integer \(r\ge1\), outside at most
\[
                              (2r+6)(t+2)                         \tag{2}
\]
positions of \(P_1\), every path from such a position to \(P_2-V(B)\) avoiding B costs more than r. Short approaches to a site waiting in a B gate are allowed.

An additional near end may be useful if a genuine support K, 2-connected with a marker, already contains a,d. Adding the two paths in the second outcome to K preserves this connectivity. Each path has two different ends in K, so its excursions between successive hits can be adjoined as ears. They do not have to be disjoint from the other new path. The geodesic claim does not give the distance after omitting a marker from a subarc that itself uses the marker.

## 2. A common time and the number of moving arms

Split each nonterminal site v into an entrance and exit joined by a zero-cost gate of capacity one. Use unlimited unit-price arcs for **both** directions of every ordinary edge, including the edges at a,d, and leave a,d unsplit. The optimum never uses a positive-price circulation. Thus the extra orientations at the terminals do not affect it. All optimal integral flows decompose into actual paths as in [the shortest augmentation proof](expander_short_fans.md#2-a-length-certificate).

Use B as flow, take a shortest residual augmentation from a to d, and use its feasible distance potential \(\pi\), normalized at a. Unreachable nodes can be priced by a large common shift of feasible potentials on their induced residual subgraph. All augmentation arcs are tight, so the same potential is feasible afterwards. In particular
\[
                  \pi(a)=0,\qquad \pi(d)=H=M_p-M_{p-1}.
\]
Every ordinary arc used in **either** flow increases this time by one because both its unlimited forward arc and the reverse of a used arc are available at the relevant optimum. Every used gate in either flow has nonnegative time increment, by the reverse residual gate. A gate of strictly positive increment must occur in **both** flows since a free gate has a forward residual arc of cost zero. Treat the terminals as having the same entrance and exit time.

Thus every new arm and every old arm traverses the entire time interval \([0,H]\), moving one unit per unit time along ordinary edges and waiting for the positive increments at gates. At every noninteger time the waiting sites in the two families are **identical**, including their multiplicities of one. In particular
\[
       \#\{\text{new arms moving}\}=1+\#\{\text{old arms moving}\}. \tag{3}
\]
Exactly one new arm is moving except on at most t unit time intervals.

For an initial segment of a new arm, delete the B sites off that segment. The segment is geodesic. Indeed every surviving path between its ends has time increase at most its length plus the positive gate delays it uses internally. It uses each gate at most once when simple. The possible internal positive delays are a subset of those paid on the segment itself. Compare the potential from the exit of the starting site to the entrance of the last one. This proves (1), and also the corresponding statement for a shorter initial segment with its own deletion. The assertion is immediate at a segment of length zero.

## 3. Closing at low ordinary cost

Let \(\alpha\) be the earliest entrance at which some new arm has taken h ordinary steps. It exists by \(M_p>4ph\). It satisfies \(0<\alpha<H\), since otherwise all p arms have at most h ordinary steps. The times are integers. On each new arm use the last vertex \(z_i\) with entrance time at most \(\alpha\). Its exit time is at least \(\alpha\), by unit ordinary prices. It is neither terminal. Retain the prefix up to \(z_i\), of length at most h, with equality on one arm. All later vertices have entrance time above \(\alpha\).

Put
\[
             E=\{v:\pi_{\rm in}(v)\le\alpha<\pi_{\rm out}(v)\}.
\]
These are internal B vertices and number at most \(p-1\), since they wait at the same time on the old disjoint arms. On a new arm they can occur only at \(z_i\). We seek a continuation from each \(z_i\) to d avoiding all the prefixes except at its own start.

If the remaining length is at most \(2l\), use the original continuation. Otherwise advance \(2l\) steps from \(z_i\) to u. Suppose
\[
                    d_{F-E}(u,V(B)-E)\ge l.                     \tag{4}
\]
Take the last l steps just before u, including u. This subarc avoids E and has no internal B vertices by (4). The same holds for the interior of every shorter route between its ends in \(F-E\), since that route from u would have cost below l. The time increases by exactly l from the first exit to the last entrance on the subarc, and by at most the length on the putative shorter route. This proves outcome 1. No disjointness from E was required on the omitted initial portion.

Otherwise use a shortest connector in \(F-E\) from u to its first hit v of B, paying less than l. A zero length is permitted. The reverse connector gives
\[
                    \pi_{\rm out}(v)>\alpha+l
\]
since \(\pi_{\rm in}(u)\ge\alpha+2l\) and no internal gate on the connector has positive delay. Every internal site similarly has exit time greater than \(\alpha+l\). As v is outside E it has entrance time above \(\alpha\), and the internal sites have that property too. In particular \(v\ne a\). Continue to d along an old arm from v. This tail also stays above \(\alpha\). Erase loops on the continuation. The only prefix site visited is its prescribed start, and its length is at most \(3l+t\).

If outcome 1 has not occurred, keep the h-step prefix and any one other arm. The two chosen continuations meet at latest at d. Stop the first at its first hit on the second and use the portion of the second up to that hit. These two portions and the prefixes give the asserted simple cycle. This use of two prefixes is independent of any path chosen as a cheapest connection after the deletions in (1).

## 4. Counting contacts between the two prefixes

At a vertex of \(P_1\) outside B its time is single-valued. If an r-step route avoiding B reaches a site of \(P_2\) outside B, the two times differ by at most r. Indeed sum the potential test in each direction. Internal gates have nonpositive increments, sufficient for both tests. At the latter time an ordinary step on the second arm has just ended. The first arm must then have been waiting, moving along with another arm, or outside its retained time interval.

For precision remove the first and last \(r+1\) **time units** of the first prefix, and remove all potential times within distance \(r+1\) of any closed time interval for an old ordinary edge. At most \(2r+4\) integer times per such edge are charged. Each remaining time on the first prefix at a vertex off B has its full r-neighborhood, extended by one unit on either side, inside the first prefix. That neighborhood could still contain a long wait of the first arm only by crossing an end of that wait. Such a wait is at a B gate, with old ordinary steps immediately before and after. Both ends are therefore among the removed boundaries. Thus the first arm moves throughout the open neighborhood. By (3) it is the only moving new arm there. The last step of the second arm cannot occur there, a contradiction.

The integer times of the relevant first-prefix sites are distinct. We may also charge all its B sites directly, at most \(t+1\), including a. This fits (2). We use (2) only with paths avoiding B. No corresponding exclusion at a waiting site of a different arm follows from (3).

## 5. Physical location in the ambient graph

These conclusions have a useful metric interpretation. Suppose F is a real two-terminal network, possibly including one unit **formal** marker between its two terminals x,b. Assume all departures into the ambient graph X away from the removed connected label set Y must pass through x or b or a bounded list C of guarded vertices, allowing extra components attached at just one joint. Assume the real edges of F are available in X. Suppose the sites of \(C\cup\{x,b,a,d\}\) each have X distance at most A from Y, and assume the ambient geodesic bisection bound T of [the angular comparison](angle_cluster.md#1-hypotheses-and-the-first-hit-test).

Choose B by successive cheapest augmentations at ranks from one to \(p-1\). Every site of all the old and new paths has X distance
\[
                              O_p(A+T+1)
\]
to Y. This includes the short connectors in §3. To see the assertion at each augmentation, consider consecutive visits of a new path to the previous paths, also splitting at the guarded sites, x,b and the two ends. At rank one there are no previous paths. Each nontrivial open piece has no positive delay inside it and is geodesic between its internal sites after deleting the previous paths. Delete the original guards and Y as well. Any shorter ambient competitor between internal sites remaining after these deletions would stay in F by the boundary condition. A hanging part cannot help it. The marker has no real internal sites.

Join the original guards, x,b and a,d separately to Y in X at cost A each, and include the entire previous linkage. The resulting real set is connected, since a marker use merely splits an old route into real pieces ending at x and b. Its sites have the required distance from Y by induction. Every new real piece has ends in this connected set. At any center farther than \(10(T+1)\) from the set the subarc of radius \(2\lceil T+1\rceil\) is geodesic in X. Any shorter route there still avoids the set, contradicting the preceding deletion metric. The two flanks with a connection inside the set give a walk staying farther than T from the center. A short route to a flank would again stay in the deletion, impossible by geodesicity. Erasing loops contradicts bisection, as in [the centered-subarc argument](angle_restart.md#3-reopening-inside-a-private-ball). This costs \(O(T+1)\) in distance at each rank. Apply the same proof to the connectors in §3, which are shortest, now including the new linkage in the close set and splitting at the actual guard visits. They avoid the E losses, already in the close set.

For outcome 1, adjoin the boundedly many extra deletions E as well as C, x,b to Y by shortest connections. The geodesic of length l in that outcome can be cut at visits to the enlarged labels, losing \(O_p(A+T+1)\) sites at most, also splitting at the formal edge. The interior of a remaining real segment is geodesic in that new deletion. If \(l\gg_p(A+T+1)^2\), take a longest such segment, send each end to the new connected set stopping one edge before arrival, and use a shortest path between the resulting ends in the deletion. Its length is
\[
                     \Omega_p\big(l/(A+T+1)\big),\qquad O_p(l).
\]
The lower bound follows from the real segment's geodesicity, since the additional short connections cost \(O_p(A+T+1)\). Each new end sees a true label. All these paths stay inside the authorized component before hitting an enlarged label, by the boundary assumption. The bracketed-angle use at outcome 2 is developed [separately](radial_time_guard.md).
