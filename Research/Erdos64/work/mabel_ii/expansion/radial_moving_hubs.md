# Angular detours with a different bounded deletion at every test

2 January 2027 UTC. The angular excursions in [the marked-ear proof](radial_affordable_ears.md) may use different deleted pairs and meet one another in any manner. The compact **original** pieces containing those pairs can be chosen disjoint. This allows a simultaneous volume bill via [a single repaired support](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) and a variant of [the high-girth turn test](expander_hub_moment.md#3-approaches-to-other-vertices-of-h).

## 1. The count

Use a simple 2-connected dyadic-free X of order n at most \(2N\) with z sites below degree three. Require strict numerical comparison, a protected interval at some fixed distance-scale parameter \(r\ge20/\mu\) as in [the one-scale statement](radial_jump_gap.md#1-statement), and the [shared metric estimate](expander_shared_metric.md#1-statement) with exponent \(\beta\), writing \(q=1/(1-\beta)\). In particular every fixed \(2<q<1+p\) is available at the stronger inputs there.

Let \(A_i\) be j pairwise disjoint connected subgraphs, each of intrinsic diameter at most t. For nonempty \(Y_i\subseteq V(A_i)\), \(|Y_i|\le k_0\) at a fixed integer \(k_0\), assume there are two sites of \(A_i-Y_i\) connected in \(X-Y_i\) at distance at least d. If
\[
                          d\ge C (r+t+1)\ln(2n)
\]
at a sufficiently large constant depending on the slopes and \(k_0\), then
\[
                 \boxed{\displaystyle
                        j\ll z\ln(2n)/d+
                                 n\big(\ln(2n)/d\big)^q .}       \tag{1}
\]
The label count is bounded **per test**. The total number removed in the accounting can grow with j. No site degree is bounded.

## 2. Each geodesic stays near its own original subgraph

Let \(P_i\) be a shortest such route in the deletion. Every point of \(P_i\) has X distance at most
\[
                          A=C_0(r+t+1)
\]
from \(A_i\). The scale here is in X, even though the length d is measured in the deletion. To verify this call positions within \(3r\) of \(A_i\) in X near. Both ends are near. At two consecutive near times of gap l take shortest connections to the set from those times and join them within \(A_i\) by a route of price at most t. This walk of cost at most \(6r+t\) misses the entire open \(P_i\) interval between the times, since every site of the walk is near. Erase loops. If \(l>30r\), the resulting path and that geodesic interval make a genuine simple cycle.

Tile the geodesic interval with r-windows more than \(10r\) from both ends, omitting at most \(23r\) steps in total. Each window is an X geodesic, since all its sites have distance greater than \(3r\) from \(A_i\). Each open replacement and its witnesses avoid \(Y_i\), so geodesicity in \(X-Y_i\) makes the replacements independent on their rail. They miss the middle route inside \(A_i\). They also miss each short connection into the set. Otherwise they could reach the corresponding near time in less than \(4r\) steps off \(Y_i\), by following that connection back before its first hit on the set, contrary to geodesicity. Each variable window gives a signed excess at least \(\mu r/2\) by the protected interval hypothesis. If l exceeds a sufficiently large multiple of \(r+t\) these windows pay for both collars and the entire closing price, forcing a dyadic in their actual cycle interval. This proves the asserted distance bound by comparison with a nearest near time.

## 3. Removing interference between owners

Take \(g=\lceil20\log_2(2n)\rceil,\ b=\lfloor d/(10^5g)\rfloor\). Increase the coefficient in §1 so \(A\le b/100\). On each \(P_i\) choose 100 sites, all at least \(d/5\) steps from both ends and with mutual spacing at least \(d/300\). This is possible even if \(P_i\) has exactly d edges by using a centered portion.

A chosen site x of i is close to another owner if some \(A_j\), \(j\ne i\), is reached within b in \(X-Y_i\). If so fix one such site and its route. We get a directed edge from i to an owner j with the following two properties.

* There is an actual path from \(A_i\) to \(A_j\) of price at most \(A+b\) with open part missing **every** owner.
* The chosen x reaches \(A_j\) in \(X-Y_i\) at cost at most b.

Indeed take a shortest approach from x to \(A_i\) in X at cost at most A, and a shortest approach to a different owner in the deletion. If the former already touches a different owner, use its segment from that contact to its last site in \(A_i\), choosing the contact closest to \(A_i\). From x to this contact no \(Y_i\) was used. Otherwise join the two approaches and trim at the last \(A_i\) before first hitting a different owner, erasing loops as necessary. An initial x already in a different owner is allowed. These operations prove both properties.

Two different chosen sites of owner i cannot give the same directed pair, since the two approaches in the second property and a connection within \(A_j\) would join them in the first deletion at cost at most \(2b+t<d/300\). Color the owners independently red or blue with equal probability, keeping only edges from red to blue. This gives a simple graph of girth greater than g. On a shorter cycle the two chosen sites at any source i on it could use the second property to reach their distinct targets. Join those targets along the rest of the cycle using the first property and actual connections of cost at most t through the intermediate owners, also joining at the two targets. This walk avoids \(Y_i\) and costs at most \(2b+g(A+b+t)<d/300\), impossible. No simplicity of this lifted walk is required for a metric contradiction.

A simple graph of girth exceeding g on at most n vertices has fewer than twice as many edges as vertices by breadth-first growth after pruning sites of degree at most two. Thus at most \(8j\) chosen sites were close, by expectation over the colors.

## 4. One common deletion

Let \(B=\bigcup_i Y_i,\ |B|\le k_0j\). Use every nonclose chosen x of i as a center. In \(X-Y_i\) take its closed ball of radius \(R=\lfloor b/4\rfloor\). Every such ball misses every \(A_j\) for \(j\ne i\), by noncloseness. Different balls of the same owner are disjoint by separation along the geodesic. A meeting of balls of two owners would let x reach the other owner at cost at most \(2R+A\) in \(X-Y_i\). Indeed use the second center's short route in X to the first hit on its own owner. That route misses \(A_i\) since otherwise the second center would be close. This proves disjointness across the entire family.

From x take R actual steps on \(P_i\) to an endpoint w. This segment stays in the indicated ball and hence in \(X-B\). Its distance there is exactly R by its original geodesicity in \(X-Y_i\). The X distance of x,w is at most \(2A+t\) by §2. The corresponding open balls in \(X-B\) are disjoint. Thus [the common metric bound (3)](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) gives
\[
                      jR\ll z+n^{1-\beta}j^\beta ,
\]
since \(R-(2A+t)\ge R/2\) and at least \(92j\) centers were retained. Solving the two possible charges proves (1).

## 5. Many different rigid openings

Use the parameters in [the physical application](radial_affordable_ears.md#5-actual-returns-on-the-exposed-skeleton) at bounded z, \(D\ge n^a\) for fixed \(a>0\), and \(t_{\rm ear},k,R_{\rm slot}=n^{o(1)}\). Suppose on each of h different exposed skeletons, private except for one possible shared vertex, a marked ear packing of size \(N_i\) is chosen as there. Write \(m_i\) for their exhibited path lengths. Delete at most one of the disjoint failure subgraphs there per skeleton if it meets the possible shared vertex. The rest expand into pairwise disjoint connected subgraphs of order at most \(1+Z R_{\rm slot}\), each containing two hub sites to delete. Use (1) at
\[
             t=Z R_{\rm slot},\qquad d=\lfloor\Lambda/2\rfloor ,
             \qquad r=n^{o(1)}
\]
by the physical lifts in that proof. Here \(\Lambda=D^{1-3\rho-o(1)}\), \(Z=D^{\rho+o(1)}\), so the scale condition of §1 holds for the indicated \(\rho<1/5\). It follows that
\[
    \sum_i N_i
       \ \le\
       D^{o(1)}
         \left(\sum_i m_i D^{-\rho}
              +h D^\rho+n D^{-q+(3q+1)\rho}\right).           \tag{3}
\]
For example suppose \(m_i\asymp D^{1-\epsilon}\) and a fixed positive fraction of these paths have \(D^{1-\epsilon-o(1)}\) marked ears in their packings. We may take \(\rho\) arbitrarily small and fixed. Formula (3) requires
\[
                     n\ge h\,D^{1+q-\epsilon-o(1)}
\]
in exponent notation. This means each fixed smaller exponent holds eventually, first taking \(\rho\) sufficiently small. With \(h=\Omega(D)\) separate arms the exponent for n is thus at least \(2+q-\epsilon\), for every available fixed q.

The ear packing premise is genuine. A bounded number of physical hubs could still carry many of the marked contacts in the different short witnesses. The separate linear volume count for expensive terminal arms does not imply this particular packing.

## Finite controls

Run [the reproducible checks](radial_affordable_check.py) with Python and NetworkX. The [receipt](radial_affordable_check.txt) covers signed step sums, aligned margins, marked bin orders, zigzag simplicity, projection rank, two-site repair and moving deletion balls. These controls test the indicated finite steps and do not establish the asymptotic assertions.
