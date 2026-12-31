# A cycle-rank test for variable physical intervals

31 December 2026 UTC. This is a finite sufficient test at arbitrary order. It permits different length scales on different edges and, in the cubic application, different length scales on the three turns at one vertex. No maximum length, spacing between scales, order comparison or enclosure is needed for the rank test itself.

## 1. From actual intervals to a dyadic

Let Q be a finite simple graph, with cycle rank \(r=|E|-|V|+\kappa(Q)>0\) and
\[
              M_0=\sum_{v\in Q}\lfloor d_Q(v)/2\rfloor,\qquad
              \lambda(S)=r-r(Q-E(S)).
\]
Here \(\kappa\) counts components, including isolated sites. In particular \(\lambda(C)\le |C|\) on a simple cycle. This is a local sum \(M_0\), unrelated to maximum logical circumference.

Give edges **integer** weights, allowing signs. Write \(A_C\) for their sum on C. Assume \(A_C\ge3\) for every simple cycle C. Suppose on each such C one can realize every integer in
\[
                        [A_C,\ 2A_C-b_C]                       \tag{1}
\]
as the length of a single simple physical cycle. Here \(b_C\) is integral, and the interval must be nonempty. These demands concern each C separately. A whole cycle's choices must be simultaneously realizable.

**Theorem.** A physical dyadic is forced if
\[
       2r\ge M_0,\quad
       b_C\le |C|,\qquad A_C\ge 3|C|/2                           \tag{2}
\]
for all C. In particular the rank condition holds on connected graphs of [rounded demand](rounded_demand.md) at most two. One may weaken the last test to
\[
                      2A_C-b_C\ge 2\lambda(C)-2.               \tag{3}
\]
One may independently replace the first two tests by
\[
                    \max_{\mathcal F}\sum_{C\in\mathcal F}
                            (b_C-1)<2r,                         \tag{4}
\]
over edge-disjoint families of simple cycles including the empty family.

Assume there is no physical dyadic. For each C let \(D_C\) be the largest power of two at most \(A_C\), allowing two. Since \(A_C\ge3\), both equality at \(A_C\) and reaching \(2D_C\) from it are impossible. Put \(s_C=A_C-D_C\). Thus
\[
           1\le s_C,\qquad 2s_C\le b_C-1,\qquad
                      2D_C\ge 2A_C-b_C+1.                       \tag{5}
\]
In particular (3) gives \(D_C\ge\lambda(C)\). Apply [the deletion identity](dyadic_slack_rank.md#2-the-deletion-identity) with the given integer weights, on the **unweighted logical cycle space**. In characteristic two the correction is
\[
                t^{s_C}+t^{A_C}=t^{s_C}(1+t)^{D_C}.
\]
Hence the polynomial \(\sum_{\mathcal F}t^{\sum_{C\in\mathcal F}s_C}\) is divisible by \((1+t)^r\). For clarity, in the expansion on a chosen correction family W the remaining even-support sum is on Q with the edges of W removed, so its order at one is at least \(r-\lambda(W)\). The other factors have order \(\sum_{C\in W}D_C\ge\lambda(W)\) by subadditivity. No parity of a physical lift has been used. The constant coefficient is one by positivity of the scores, while (4) and (5) give degree below r, a contradiction. Under (2) every nonempty family has \(\sum (b_C-1)\le M_0-1\) by disjointness of the edges, and (3) holds as well.

The proof gives a quantitative obstruction without (3). Put
\[
           H=\max_W\left(\lambda(W)-\sum_{C\in W}D_C\right).
\]
Then in the absence of physical dyadics
\[
           2(r-H)\le\max_{\mathcal F}
                                \sum_{C\in\mathcal F}(b_C-1).  \tag{6}
\]
The optimizing families need not coincide.

## 2. What a failure requires at ordinary slots

On a logical circuit of j genuine private slots take any proven intervals \([d_e,2d_e-1]\) of actual prices, with \(d_e\ge1\). This includes a plain edge, and it includes the slots obtained from [the one-unit raw premise](v_only_prices.md#statement). Integer sums on a circuit give (1) with \(A_C=\sum d_e,\ b_C=j\). Suppose \(2r\ge M_0\) and no physical dyadic exists. Then **one edge-disjoint family W** obeys
\[
  \sum_{C\in W}\left(|C|-2\sum_{e\in C}(d_e-1)-1\right)
     \ \ge\ 2r-M_0+1+2(\kappa(Q-E(W))-\kappa(Q)).                \tag{7}
\]
Moreover every member of W has \(D_C<\lambda(C)\) and \(A_C<3|C|/2\).

Indeed (6) gives \(2H\ge2r-M_0+1\). Take an inclusion-minimal maximizer, necessarily nonempty. Removing any one cycle would decrease the objective strictly, so the amount of rank lost on that cycle after deleting the other members strictly exceeds its \(D_C\). It is at most \(\lambda(C)\). Use (5) and \(\lambda(W)=\sum |C|-\kappa(Q-E(W))+\kappa(Q)\) to obtain (7).

This requires low selected starts concentrated on the *same* actual cycles. For example if each nonbare slot can take \(d_e\ge4\), the weight of a bare edge in the sum before subtracting one per cycle is one and that of a nonbare is at most minus five. No such premise is automatic. When all slots are bare, (7) permits an escape and is not an unrestricted proof.

## 3. Using turns instead of edge costs

Now take a connected cubic quotient Q. Replace each site by a private physical region with one specified site for each incident edge. Retain a single physical edge for each quotient edge, with the corresponding ends. A singleton region can use just one site for all its incidences. Require the resulting graph simple.

For each nonsingleton require distinct ports and choose, for each pair \(i,j\), a run of simple internal paths of every length in
\[
                            [a_{ij},2a_{ij}],\qquad a_{ij}\ge1 .
\]
Paths may visit the third port. For a singleton use \(a=0\). For the first case below require at each nonsingleton that its three starts sum to an **odd** number. Use the turn cost \(d_{ij}=1+a_{ij}\), including for a singleton. Define the rational incidence charges
\[
          q_{i}=(d_{ij}+d_{ik}-d_{jk})/2
\]
at each vertex, writing \(i,j,k\) for the three local incidences. The two charges on any turn sum to its d-value. In the first case each of the three charges is integral.

To handle a mixture there is a necessary bookkeeping distinction. A singleton would give **half an incidence unit** at each of its ends under the same formula. The fact that the entire circuit sum is integral would not prove an integer edge representation. The following conditions suffice.

* If there are no singletons, give each edge the sum of its two q-values. The conditions of (2) hold, so there is a physical dyadic.
* For a mixture, use any assignment of integer edge charges whose sum on each cycle is \(A_C=\sum_{ij\text{ on }C}d_{ij}\), if one exists. Require also (3) with \(b_C=|C|\), for instance \(\sum_{ij\text{ on }C} a_{ij}\ge |C|/2\) on every cycle. Then the same conclusion holds.
* More generally one can choose either parity for the sum of the three \(d_{ij}\), provided it is **the same at every vertex**, including the odd value at every singleton. For the odd choice each incidence in the formula for q is half-integral, so sums across edges are again integral. Require (3) as in the preceding item.

The interval (1) on one logical cycle is supplied by the selected runs and its unit link edges. Each visited region contributes just one path, so all choices coexist on that physical cycle. Distinct logical cycles need not lift together. If the cubic quotient has parallel edges, the two-edge circuit has an interval starting at least at three by physical simplicity and with endpoint at least twice the start less two. It already furnishes a dyadic.

## 4. Actual three-port blocks with full menus

Here is one unconditional parity check in this application. Let a region be a finite simple 2-connected graph with precisely three bivalent ports and all other degrees at least three. Assume no square or octagon. With shortest and longest internal lengths \(l_{ij},u_{ij}\) over simple paths, put \(E=\sum (u_{ij}-2l_{ij})\).

We use [the sharp three-port theorem](sharp_three_port_gain.md), namely \(E\ge4\) except for the triangle. A second way to check the common-cycle cutoff uses the previous [separated-theta proof](aggregate_separate_theta.md), [common-cycle arguments](aggregate_common_cycle.md) and [small-pole computation](spare.md). Here are the details of this alternative check.

Assume \(E\le3\). There is a cycle through the ports by the separated-theta result. Take a longest one. As in [the width calculation](cheap_triple_width.md), divide it into three rails at the ports, of lengths \(l_i'\) and total L. Write \(B_i=u_i-(L-l_i')\ge0\) for the improvement on each complementary path. If no ear connects distinct open rails, the separate rail networks have total span at most one. Indeed direct minima bound the distances and sums of the two other maxima bound the longest paths below. The common-cycle proof's small two-terminal fact excludes every nonbridge block in those networks. Only bare rails remain, with no possible internal sites by the degrees, giving the triangle.

With a mixed ear, its two substitutions have summed improvement twice its length. Since \(E=\sum B_i+2\sum(l_i'-l_i)\le3\), every such ear is a single chord and every rail geodesic. Each same-rail network is rigid between its ends by longestness of the chosen cycle and geodesicity. All mixed-chord sockets are compulsory in such a traversal. Otherwise reroute that rail, still making a longest common cycle. A path from the omitted socket to a first interior hit on the new rail, together with the chord, is a mixed ear of at least two edges, impossible. Such a hit exists along the old rail because the two port edges of the rail are compulsory. Thus splitting at sockets gives rigid two-ended networks with all open degrees at least three. The same two-terminal fact leaves only the original rim and its mixed chords.

For two rails at a common port, a chord at distances p,q from it imposes \(1+p-q\le B_i,\ 1+q-p\le B_j\), after naming their indices. Also \(|p-q|\le1\) by geodesicity. Two chords at the same offset would have equal gaps on the two rails. In either complementary path starting on one of these rails and continuing on the third, replace the gap on the starting rail via both chords and the other gap. This gains two on each of two different pairs, impossible. Thus for each pair of rails there are at most \(\max(0,B_i+B_j-1)\) chords. This totals at most three with \(\sum B_i\le3\), except at permutations of \((3,0,0)\), where the bound \(|p-q|\le1\) allows just one on each of two pairs. Every nonport must be a socket, giving order at most nine. The cited small-pole classification now applies since every longest path has at most eight edges. The four nontriangles have distance triples \((2,2,2),(2,2,3),(2,2,2),(2,3,3)\) and maxima respectively constant \(6,6,7,7\), by [the actual path spectra](critical_tile_doubling.md#verification-using-the-actual-short-pole-menus). All have \(E\ge4\), as required.

Consequently a cubic assembly of such regions has a physical dyadic if **each turn has an unbroken menu from its own distance to its maximum** and each maximum is at least twice the distance. Indeed at each nontriangle some maximum is at least twice the corresponding distance plus two. Start at the three distances and raise that particular start by one if necessary to get odd sum. All chosen intervals of §3 are available. The triangle already has three starts one. There are no singleton regions in this conclusion. The factor-two hypothesis here follows from [the spare theorem](spare_detour.md) when each physical region is strictly below the one-defect minimum N and dyadic-free. This does not provide the full intervals. A loop joining two ports inside one region also works directly, since its added edge and the chosen prices give a cycle interval starting at least at three by simplicity and ending at least at twice the start minus one.

### One exact closing price

In §1 allow a single special edge with exact physical length two in place of the interval \([2,3]\). For a circuit C through it, increase \(b_C\) by one. Now if \(2r\ge M_0+1\), all the other edge bounds of §2 hold and (3) holds with these new b-values, a dyadic is still forced. Indeed the family in (4) uses the special edge at most once.

In particular take a connected simple graph of rounded demand three with two **nonadjacent even-degree** terminals. Complete them by one extra logical edge and assign it the two-step closing price, keeping \([d_e,2d_e-1]\) on all old edges. The completed demand is one. If (3) holds on that completion and all actual original cycles avoid dyadics, a simple terminal route realizes \(D-2\) for a dyadic D. This uses only the terminal price arithmetic for cycles through the new edge. One may use a private artificial two-edge path to model it. No assumption that an artificial traversal is available in the original graph enters the result.

[Controls](check_rank_intervals.py) and [receipt](check_rank_intervals.txt) check the price calculations, the parity choices and the separation of degree and rank on small graphs. They are independent of the written implications and do not establish an unrestricted ceiling.
