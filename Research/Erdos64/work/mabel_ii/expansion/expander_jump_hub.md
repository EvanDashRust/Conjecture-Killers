# An exterior constant destination is one actual vertex

2 January 2027 UTC. In [the short-jump limit](jump_parity.md#1-data), a constant destination is initially just a point of a rescaled interval. A crossing with an independently moving pair forces all the relevant physical landings to coincide. In particular one gets a genuine punctured geodesic when only such destinations are visible. The crossing assumption below matters.

## 1. Setup and a finite collision

Use a sequence of least upper paths P of high price b in the ordinary or prescribed-edge test of [the gap argument](jump_prices.md#2-a-normalized-set-of-short-jumps). For a prescribed-edge cycle remove that one closing edge and lower both prices by one. Write g for the price gap tending to infinity, normalize P coordinates by g with bounded limiting length, and use the compact set S of limiting jumps of cost \(o(g)\). Use the simultaneous approximation convention of [the parity argument](jump_parity.md#1-data). Every simple path with the two original ends using P and ordinary ears of the allowed kind cannot save a positive amount strictly less than g relative to P. All jumps used below are genuine individual ears, allowed to be chords. In the cycle case they exclude the closing edge.

Suppose \((s,r)\) is movable in S and \(s<r\). This means every neighborhood contains arbitrarily many pairs with all tips distinct. Suppose \(x_1,x_2\) are different sites in a small closed interval \(J\subset(s,r)\) of length below \(1/8\), and \(h\notin[s,r]\). Take two actual sequences of \(o(g)\)-jumps with limits \(\{x_i,h\}\). Then

\[
       \boxed{\text{the two actual tips converging to h
                       are identical for all sufficiently large indices}.} \tag{1}
\]

The assertion also holds along any subsequence. Assume otherwise and pass to one on which the tips are different. The two jumps have disjoint open parts. A meeting would give a walk from the two tips near J of cost \(o(g)\), internally off P, which simplifies to a shortcut saving strictly between zero and g. Their matching order has to be reversed. Indeed strictly increasing order of the two sets of tips gives the single reversal of [the original calculation](radial_jump_gap.md#3-two-families-of-approximately-nested-jumps), saving the sum of the two coordinate gaps minus both prices. Dividing by g the saving tends to \(|x_1-x_2|\in(0,1)\). Strict reversal thus holds **at the actual tips**, even though their two landings at h have zero limiting separation.

Choose five pairs of S with all tips distinct in sufficiently small neighborhoods of s and r, keeping the four groups of coordinates at s,J,r,h separate. Their summed neighborhood lengths, including J, can be taken below \(1/2\). Approximate all five pairs by actual jumps at once. Within this second family the same shortcut and reversal arguments give disjoint open parts and reversed order. Either of the two jumps to h can meet **at most one** of these five internally. Otherwise the two meetings and the portion of the first jump between them join two distinct tips near s at cost \(o(g)\) off P. This argument also covers coincident meeting points by erasing loops. Empty open parts need no removal. Keep two of the five meeting neither of the first jumps.

The resulting four real jumps have private open parts and eight distinct tips. In their actual P order their pairs are
\[
                        (1,6),(2,5),(3,8),(4,7)
\]
whether h is on the left or right. Use the simple path with the original flanks and consecutive visits
\[
                         1,6,7,4,5,2,3,8 .
\]
The passages \(6,7\), \(4,5\) and \(2,3\) use their own P intervals; the four others are the actual jumps. The saved length divided by g tends to the sum of the four within-group spacings. One of them, at h, is zero in the limit. The other three remain positive, and the sum is below \(1/2\). This proves (1) by the original gap. It was essential to test the physical path **before** identifying the two endpoints in the limiting picture.

More generally (1) holds for a constant-destination strip wherever there are five distinct-tip pairs across it in arbitrarily small neighborhoods of two other positions, with the four groups strictly interleaving as above. The two comparison neighborhoods need not approach the crossing from both sides.

## 2. A uniform conclusion at a positive fraction of the gap

Suppose on some nonempty open interval J of limiting P coordinates the partners at **every** position are exactly a common nonempty finite list H, and for each \(h\in H\) the four-jump comparison in §1 applies on J after shrinking it. This holds in particular on \(J\subset(s,r)\) when \((s,r)\) is movable and \(H\cap[s,r]=\varnothing\). The argument also handles a boundary destination if there are five inward approximating pairs with distinct tips strictly across the strip and the destination on the outside: take the **five actual limit pairs** first, with their two coordinate ranges short and disjoint from the destination. This is a condition, not a consequence of movability at an endpoint.

Shrink J within \((0,L)\), with \(L=\lim b/g\), and take its length below \(1/8\). Fix for each h a reference \(x_h\) in J and a sequence of actual jumps approaching \(\{x_h,h\}\) with price \(o(g)\). Write \(y_h\) for the actual P vertex at the h end, suppressing the sequence index, and put \(Y=\{y_h:h\in H\}\). These are different for large indices. Work on a nondegenerate closed interval \(J_0\) in J avoiding the finitely many reference positions.

There is \(\delta>0\) such that eventually **every** jump of price at most \(\delta g\) with one tip in \(J_0\) has its other tip in Y. Here and below membership in a real interval uses the normalized coordinate. Otherwise select a subsequence outside the assertion with price divided by g tending to zero. By compactness it has a limiting pair with one tip in \(J_0\), the other at some h by the assumption on partners. Apply (1) to this jump and the reference at \(x_h\), giving exactly the forbidden landing \(y_h\). This proves uniformity. In addition, for **each** \(h\in H\) there are genuine jumps to \(y_h\) throughout any smaller closed interval \(J_1\) in the interior of \(J_0\), with the following error tending to zero:
\[
  \max_{x\in J_1}\min_{\text{jump }(i,y_h)}
                    \big( |i/g-x|+\text{price}/g\big)=o(1).    \tag{2}
\]
Indeed otherwise take a limit of unserved positions and use the approximants of its pair to h. The uniformity just proved and separation of the different H sites force this exact real endpoint. These jumps have interiors off **all of P**, and thus off all other hubs as well.

Choose a still smaller nondegenerate interval inside \(J_1\), of length much less than \(\delta\) and than its margins to the ends of \(J_0\). Then the corresponding full segment of P, of length \(D\asymp g\), is geodesic in **\(X-Y\)**. In fact a shorter connection would have a first displacement-saving portion between consecutive P visits. Up to that violation its total displacement is bounded by its cost. All reached P positions are still in \(J_0\), so no extreme end can have been reached, even in the test with a forbidden edge. A first violation would be a jump of cost at most \(\delta g\) reaching Y. The same check is valid on a fixed small enlargement of this segment in \(J_1\).

## 3. Long genuine turns

Take the original X and its order and low-count guards from [the gap setup](jump_prices.md#1-results). For each h take two jumps of (2) to \(y_h\), starting in the indicated geodesic at positions separated by at least \(D/2\). Remove their last edges and call the two feet \(u_h,v_h\). They lie in one component of \(X-Y\), and
\[
            d_{X-Y}(u_h,v_h)\ge D/2-o(g)=\Omega(g).             \tag{3}
\]
This follows by joining to the two start positions without any Y vertex. In particular the feet are different. Every simple path between them in this component closes with the same two true incidences at \(y_h\), so its best interval excess is less than two.

If \(|Y|=1\), a shortest path between the feet is an actual long angular geodesic of [the one-vertex test](radial_apex_modulus.md#1-the-local-obstruction). Its endpoints are neighbors of one vertex, and the metric omits just that vertex. At multiple hubs (3) uses the entire deletion. One must not infer that the distance is large after deleting \(y_h\) alone. Nevertheless, applying [the signed distance estimate](signed_power.md#1-result) at this one pair with the fixed number of deleted vertices gives
\[
                         g\ll_{J,H} z+n^{1-\beta}.              \tag{4}
\]
Under the additional hypotheses of [the stronger signed rate](radial_signed_rate.md#1-result), any fixed \(\beta<p/(1+p)\) there is allowed. Terminals of different long turns can be in the same component; only **one** prescribed pair is needed. This is a size restriction on this type of limiting obstruction. It need not contradict \(g/t\to\infty\) at the scale t of the original jump test.

## 4. One variable entrance even with all hubs deleted on the crossing

We give a direct extension of [the punctured modulus argument](radial_apex_modulus.md#3-a-choice-of-direction-with-all-unit-corrections). Use the numerical inputs there and the [bounded private network](finite_private.md#1-local-lemma). Suppose \(g\gg z\ln^2(2n)+n^c\) with the ratio tending to infinity for a fixed \(c>0\); the same proof works under the quantitative rank bound when \(n^c\) is replaced by \(\Psi\) with the stipulated coefficient enlargement. Write Q for the D-edge segment of §2, wholly in \(X-Y\). Fix a positive integer k. In either orientation the midpoint w is the same physical point up to rounding. We will choose one orientation and one \(y\in Y\) for which some \(u=w+O(r)\), in edge coordinates, admits simple passages
\[
                       y\longrightarrow Q_u,\qquad
                        b_0+[0,k]_{\mathbb Z},\qquad b_0=o(D) .  \tag{5}
\]
They have no other Y visit, no later Q visit, and, off y, stay within \(o(D)\) in \(X-Y\) of \(Q_w\). Here one can use \(r=\lceil C_k(1+z+n^c)\rceil=o(D)\) or the corresponding quantitative scale.

Take the window \([w-3r,w+3r]\) on Q. Use as labels its two ends and the actual Y sites. Grow the wave from **only** the middle \(2r\) edges of the window. Use the remaining two flanks for building witnesses only, never to initiate growth. An ordinary site in this wave is any current site outside the labels. Set
\[
            s=\lfloor r/(C_1\ln(2n))\rfloor,\qquad
                          j_0=\lceil C_2\ln(2n)\rceil ,
\]
with constants chosen as in the cited wave, so \(j_0s<r/10\). In each round use every simple X cycle of length at most s making a mixed turn at an ordinary site, one edge in the present graph and one outside it. If the cycle meets at least two labels, add just the portion between consecutive labels containing that turn. Otherwise add the whole cycle. Use the graph before this round for every test.

For ordinary connectivity include only wave edges; for the witness statement add both fixed flanks. The following invariants are useful here.

1. The ordinary graph stays connected. Every ordinary vertex is reachable from \(Q_w\) on its ordinary sites in at most \(3r+js\) steps at round j. Indeed every addition retains the turning site, and the ordinary part of a cycle with at most one label is connected. Every new ordinary site is within \(js\) in \(X-Y\) of the middle \(2r\) steps. Thus no added piece meets either window end or a Q site beyond the window, by geodesicity in that deletion. In particular only the real Y sites can occur as labels on additions.
2. Every wave edge has a witness on a simple passage of price at most \(6r+js\) between two **different** labels, with no internal label. An inserted label-to-label portion already qualifies. For an added cycle with at most one label, use a shared edge of its old witness. A new edge is in an arc between consecutive witness hits on the cycle. Substitute that arc into the witness, which is simple since the open arc misses the witness. If there is a new internal label, split there and use the part carrying the edge. This label differs from both old ends. These are individual witnesses.

In particular at most one fixed-end incidence is needed at a terminal of any chosen witness. Neither an unlimited activation charge at a single site nor a fold of all Y is used.

As in [the unit-frontier proof](expander_front_rank.md#1-lower-bound-for-any-edge-wave), some wave has a sufficiently small fraction of marks, marking all present labels, original low sites and missing-incidence sites. Indeed the rank at s satisfies \(\tau_s=O(1+z)\) by the restart hypotheses at a sufficiently large fixed exponent, or by the quantitative estimate with its logarithmic slack. The wave has at least \(2r\) edges and hereditary linear edge count. If the marked fraction is not small then, for sufficiently large coefficient in r, the number of missing ordinary sites is at least a fixed positive fraction of the current number of edges. The [selected incidence rank](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) gives linearly many independent rows up to the component term, here at most one. Restricting to short generators loses at most \(\tau_s\). Every active selected site gets a new edge from a retained mixed turn. Thus edge count grows by a fixed factor until the local test applies. Choose \(C_2\) large enough, then \(C_1\) for the total distance allowance, and finally the coefficient in r. Otherwise growth would exceed the total number of X edges. These constants may depend on the fixed k and \(|Y|\).

Use [the private network lemma](finite_private.md#1-local-lemma) at \(2k+4\) choices on this wave, with the indicated marks. Its open sites avoid all labels, have all their X incidences and are of bounded total number. Choose a tested edge incident with an open site of the network. On its witness, whose endpoints are labels, the network is traversed properly between its own two contacts. Therefore all the changes are available on this **one** proper label passage, at additive cost \(O_k(1)\). Its open network sites are in the wave, so no variation can reach Q beyond the window.

If the passage runs between a Y site and one window end, orient Q with that end on the right and use the passage up to that end. If it runs between two Y sites, take a path from the left window end along its fixed flank and in the ordinary wave to a first hit of its open part, of cost \(O(r)\). This costs at most the route to the midpoint and then the cost in invariant 1. The approach uses no Y site. It also misses the adjustable network until the first hit: the witness contains both contact vertices and the open sites have no other exit. If the first hit is within the network, use as hit the first contact reached. At worst one unit variation meeting that hit need be lost. One of the two continuations to Y therefore retains at least k adjustments. Orient Q again with the chosen window end on the right. In both cases \(u=w+3r\) in this orientation, and the last parts before the end missing the later Q sites are genuine paths. The selected entrance uses only one Y label.

Finally if the witness itself joins the two window ends, orient it from left to right. By (2) there is a jump from some earlier position to a chosen \(y\in Y\) of length \(o(D)\) whose position is \(o(D)\) before w but separated from w by more than ten times its price plus \(100r\). For instance use the square root of \(r/D\) plus that of the maximum error in (2) as the fractional separation, with distances measured in D units and adjusting a fixed coefficient. Take the reversed jump, then follow Q to the left window end and use the whole witness. Its new wave material lies in \(X-Y\) within \(2r\) of \(Q_w\), so the early jump avoids it by distance along Q in the deletion. The early approach on Q meets the witness only at its left end. Retain k of the unit choices. This proves (5) also here.

## 5. A common large modulus on the original angular subarc

With (5) fixed there is an interval I of length at least \(D/1000\) in the middle third of Q such that, for each fixed integer B and all but \(o(D)\) positions in I, **every local gain of price at most B** in \(X-Y\) is divisible by a common integer \(q>k\). Use the test of [the angular argument](radial_apex_modulus.md#1-the-local-obstruction): substitute between the position and a different Q position in either direction, never using Q outside their intervening closed interval. The gain is over the Q span and is nonnegative by geodesicity. In particular at \(B\le k\) almost all such replacements are exact. The modulus can depend on the graph and B.

Let integer \(\Delta\ge r+k+1\) bound \(b_0\), the distances of the entrance supports off y to \(Q_w\) in \(X-Y\), and both the price and the coordinate error in steps of the jumps of (2) from any prescribed Q position to the chosen y. We can take \(\Delta=o(D)\). Choose a dyadic \(\Pi\in[D/8,D/4]\) and use I from \(w+\lceil D/100\rceil\) to \(w+\lfloor D/80\rfloor\). The proof works for varying \(B\ge1\) as well under
\[
                         B^2(\Delta+B^2)=o(D).
\]
Put \(M=10(B^2+\Delta)\). For each positive gain through B count all supporting starts in I. Call it frequent above \((12B+3)M\) starts. Any list of at most M frequent gains, repetitions allowed, can be installed simultaneously. Select starts more than \(5B\) apart as in [the original greedy test](radial_apex_modulus.md#4-all-sufficiently-frequent-gains-have-a-common-divisor-above-k). The substitutions stay within B, measured in the deletion, of their starts and have disjoint Q intervals.

Target a closing jump to y from a position j near
\[
                      u+\Pi-b_0-4(B^2+\Delta)
\]
in the orientation of (5). Formula (2) permits error at most \(\Delta\) in steps and cost \(l\le\Delta\). Its open part is disjoint from P and hence Y, so it stays within \(\Delta\) of its Q tip in \(X-Y\). All positions of I are strictly between u and j and separated from the entrance and closing supports by order D in that metric. The entrance and closing also miss one another off y. Thus the price \(b_0+j-u+l\) has shortfall to \(\Pi\) between \(4B^2+2\Delta\) and \(4B^2+5\Delta\).

If the frequent list is nonempty and its gcd q is at most k, use between zero and k entrance changes to make that shortfall a multiple of q. It stays between \(B^2\) and M. Every such multiple is a sum of at most M frequent values. Indeed modulo one frequent value a, the positive sums generate the subgroup of multiples of q by finiteness of the cyclic group. A shortest word for the desired residue uses at most \(a-1\) letters, allowing zero for zero. Its cost is at most \(B^2\); finish with copies of a. The actual changes on I now give the dyadic on a single simple cycle, impossible.

Thus the frequent list is empty or its gcd exceeds k. Use \(k+1\) in the empty case. The number of starts offering any infrequent gain is \(O(B^2(\Delta+B^2))=o(D)\). Unlike a single-hub test with uniformly short approaches, (2) alone gives no power rate for \(\Delta/D\). A fixed B needs no such rate. The conclusion here remains conditional on locking **every** destination in the chosen interval. In particular the argument in §1 does not show this for a hub at a boundary approached only from the outside.

## 6. Removing the unknown error of the normalized jumps

In fact one can obtain a macroscopic interval I with a common modulus as in §5 and
\[
                       O_{k,H}(B^2(r+B^2))
\]
exceptional starts, when \(r\ln(2n)=o(D)\), \(B^2(r+B^2)=o(D)\). Here use the §4 rank scale and the strict protected price theorem at distance r. For the polynomial gap premise there one may use a smaller positive exponent in r than in that premise. In the quantitative case leave logarithmic room by enlarging the original threshold coefficient. At bounded z and \(D\ge n^a\) one may in particular take \(B=\lfloor D^\rho\rfloor\) for any fixed \(0<\rho<1/4\), choosing the initial power in r sufficiently small. The proof gives one interval in any specified macroscopic subarc inside Q, with constants for its relative length.

Call a time near when its vertex has X-distance at most \(3r\) from Y. At two consecutive near times with gap \(l>C_\mu r\), for a sufficiently large fixed constant, use the two approaches to Y of cost at most \(3r\), stopping at the first Y site, and trim each from that end at its first Q hit. The hit moves by at most \(3r\) in Q coordinates by geodesicity in the deletion. The two open approaches are disjoint there. On the intervening Q segment strictly inside the gap, omit margins of \(20r\), then use full r-windows. Their poles have X-distance above \(3r\) from every hub, so these are X-geodesics and the open-ball witnesses all avoid Y. The changes avoid the approaches and one another by Q displacement off Y, exactly as in [the single-vertex test](radial_apex_modulus.md#2-access-to-y-at-every-position). The successful length is at least \(l-42r\), with at most \(60r\) fixed cost. Thus the two approaches and the segment permit a power in \([l/2,5l]\). A common Y end is impossible by dyadic exclusion. Otherwise this is one physical power passage between different Y sites.

The largest gap without near times, including initial and final gaps, is \(o(D)\). Otherwise inside a macroscopic such gap take two approaches (2) to the **same** hub from tips at separation comparable to D. Their costs are \(o(D)\) and their interiors cannot meet by Q displacement. Keep the same r-windows, omitting at both ends margins larger than the two approach costs plus \(20r\). They still cover all but \(o(D)\) of the intervening length, giving a forbidden cycle.

Across the long interior gaps take alternate ones. Their power passages are private off Y, by the intervening long gap and the \(O(r)\) distance of each used site off Y from its own Q portion. At any power, at most \(\binom{|Y|}{2}\) passages occur by doubling two on the same pair. Hence the long gaps number \(O_H(\ln(2n))\), and their summed lengths are \(o(D)\) by geometric summation from the largest one. Mark them and the initial and final gaps. Outside them every position has an approach of cost at most \(3r\) to **some** hub, from a Q tip within \(O_\mu(r)\), by trimming as above.

Take \(1+\binom{|Y|}{2}\) widely separated disjoint trial intervals of one common length \(D'\asymp_H D\) in the given subarc, with gaps at least \(D'\) between trials. Fix one common dyadic \(\Pi\in[D'/8,D'/4]\). In each trial choose w within \(D'/100\) of its midpoint such that w and both translations \(w\pm\Pi\) avoid the marked positions by more than \(C_{k,\mu}(B^2+r)\). This is possible at every fixed coefficient: the total excluded length is \(o(D)\) since \((B^2+r)\ln(2n)=o(D)\). For the latter, \(B^4=o(D)\) and the polynomial or quantitative scale premises ensure \(\ln(2n)=o(\sqrt D)\).

Run §4 there. When an initial approach is needed, take one from an earlier tip at separation \(O_\mu(r)\), large enough to clear the wave and both flanks. Its last label determines the actual entrance hub. Thus \(b_0=O_{k,\mu}(r)\) and the entrance has the same radius bound in the deletion. Apply §5 on this trial with \(D'\) in the role of D and \(\Delta=C'_{k,\mu}r\), making the preceding choice of clearance coefficient sufficiently large after \(C'_{k,\mu}\). Whichever direction was used, the desired closing position is near its unmarked translation. The short approach there goes to an actual hub, which need not be the initial one.

If §5's modulus conclusion fails at every trial, the constructions give a \(\Pi\)-passage at each. Coincident ends give an immediate dyadic cycle. Otherwise the interiors of all passages are disjoint off Y by the separation of trials along the geodesic and their \(O(B+r)\) collars in the deletion. Two use the same pair of hubs and form one simple cycle of length \(2\Pi\), impossible. Thus some trial has the required common large divisor with the claimed number of exceptions. No prohibitions were imposed on a graph with several labels artificially combined.

This does not exclude the remaining large-divisor behavior or prove that every possible limiting strip has the locking property of §2. When a separate argument supplies the two conclusions of §2 for a finite actual list Y, §§3–6 require no crossing hypothesis anew.

[Finite checks](expander_jump_hub_check.py) verify 640 positive subgap savings with the two hub locations just one real step apart, 65,640 positive residue repairs and 168 simple doubled powers at shared hub pairs. [Receipt](expander_jump_hub_check.txt). These controls concern the finite geometry and arithmetic only.
