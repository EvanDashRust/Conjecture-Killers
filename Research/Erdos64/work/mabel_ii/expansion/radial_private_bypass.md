# The cost of protecting a short connected part against two further site losses

2 January 2027 UTC. A connected part to be retained need not be 2-connected. After deleting one of its sites we replace the remaining route by a shortest one and cover its internal vertices by an **optimal collection of bypasses**. Middle portions of different bypasses then have a metric separation, even if many of them were needed because of the same original deletion. This gives a larger volume exponent than a square-root split between the two repair prices.

## 1. The cost at compact parts

Use the actual [rigid opening in X](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge) with completed 3-connected T. Use the [one-scale protected intervals](radial_jump_gap.md#1-statement) at r and [the shared repair estimate](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) with \(q=1/(1-\beta)>2\). Suppose the host X has original low count \(z=n^{o(1)}\) and order \(n\le2N\) with the strict one-defect comparison. Let \(r,s=n^{o(1)}\), with \(\tau_s(X)=0\).

Give every link of T its least true physical price, taking the least actual exterior bypass for the terminal marker. All prices are at most s. For the marker this follows by the same odd-incidence generator as for an ordinary nontrivial link, using the given bypass. Recall that logical sites are genuine vertices. The distance between any two surviving T sites after deleting a set of T sites is **exactly** their physical X distance after that same deletion, using these prices. Indeed every logical path has a real lift at its minima, and every physical path projects at consecutive T visits to a logical walk of no greater price. The same test applies to paths between two T sites forbidden to visit a specified other set of T sites internally.

Take j connected subgraphs \(F_i\) in T, each with at least four vertices and at most Z edges, \(Z=n^{o(1)}\). Assume their different vertex sets are at pairwise X distances greater than
\[
                        L=C(r+sZ+1),                             \tag{1}
\]
for a sufficiently large constant depending on the protected slopes. We call the sites of \(F_i\) old sites in its own test. Let \(D\ge n^a\) with fixed \(a>0\). Suppose at **each** i there is no connected logical subgraph J containing \(F_i\) and costing at most D such that after deletion of any at most two vertices of J all surviving old sites are still mutually connected. Then
\[
              \boxed{\displaystyle
               n\ge j D^{\chi-o(1)},\qquad
               \chi=\frac{q^2}{2q-1}=\frac1{1-\beta^2}.}         \tag{2}
\]
All asymptotic estimates are uniform for fixed inputs and the indicated subpower bounds. Costs of subgraphs are sums of their edge weights. The conclusion also applies when no such J with at most D **logical edges** exists because all weights are at least one.

The j tests may be in different openings of the same host, with (1) imposed using their real X sites. No claim of disjointness of all chosen routes across tests is needed.

## 2. What an unsuccessful repair must pay for

Set \(D'=D/(100(Z+1)^4)=D^{1-o(1)}\) and \(\theta=q/(2q-1)\). In a test there are two tasks.

* After deletion of two old sites connect every pair of other old sites by a path of cost at most \(D'\), separately for each request.
* For each single old deletion b and each pair x,y of distinct surviving old sites, keep a connected subgraph in \(T-b\) of cost at most \(D'\) joining x to y **after any one further loss different from x and y**.

Success everywhere suffices. Retain the union along with \(F_i\). There are at most \(2(Z+1)^4\) requests and \(s Z=o(D)\). When no old site is lost the original \(F_i\) suffices, and otherwise the relevant task connects the survivors.

A failure of the first task gives a distance above \(D'\) in X after two deletions by 3-connectivity and the price projection. For the second task let Q be a shortest weighted path from x to y in \(T-b\), and use \(d=|Q|\) for this price, not for the number of edges. If \(d\ge (D')^\theta\) we again have a large distance, now after one deletion. In all these cases use the [connected moving charge](radial_moving_hubs.md#1-the-count) with the actual lifts of \(F_i\) of intrinsic diameter at most \(sZ\). They are disjoint by (1), since each used link has a lift at its minimum within s of an old site. For \(j_1\) such cases this proves \(n\ge j_1 D^{q\theta-o(1)}\). Thus we need only deal with a positive fraction of all tests failing the second task with
\[
                         d<(D')^\theta.
\]
Use j for their number from now on. Fix the failing b,x,y,Q in each one. There are internal logical vertices on Q, since a single weighted edge would already suffice.

## 3. A minimum cover and distances between its middle portions

In test i use \(Y_i=\{b\}\cup V(Q)\), counting only logical vertices of Q. In \(T-b\) take simple paths with distinct ends on Q and otherwise missing Q. Such a path covers each internal Q vertex **strictly** between its ends in Q order. We need a family covering all internal Q vertices. It exists, since for each such vertex w, an x,y path in \(T-\{b,w\}\) has a portion between successive Q hits straddling w.

Choose a covering family minimizing the **sum** of its weighted prices. Each member covers a private Q vertex, so the family has at most d members. If the summed cost were at most \(D'-d\), adjoining the paths to Q gives the second task, impossible. Thus
\[
                            \sum_E |E|\ge D'/2                   \tag{3}
\]
for large n, writing \(|E|\) for the price of a member E. Indeed any off-Q loss leaves Q itself, and at a loss on Q we have the two surviving Q portions and one bypass straddling it.

Order the members by first tip along Q. Their second tips are also strictly increasing, since containment of closed tip intervals would be redundant. Use an actual minimum lift of each member.

1. Each lift is a least-cost path between its two tips with all its open sites off \(Y_i\). Otherwise projecting a shorter witness preserves its tip interval and hence all of its coverage. In particular any portion between interior points is geodesic in \(X-Y_i\).
2. For distinct members E and G in their given order, a point in the middle third of E and one in the middle third of G have distance at least
\[
                              (|E|+|G|)/3
\]
in \(X-Y_i\). Otherwise use the E prefix from its first tip, the shorter connection and the G suffix to its last tip. This walk, simplified and projected, gives a single bypass missing \(Y_i\) internally of cost strictly less than \(|E|+|G|\). It covers every site covered by either member, whether or not their tip intervals overlapped. This contradicts the choice of the family.

Both claims allow intersections of the original physical lifts. No marked path is being spliced through these families.

## 4. All the long costs are in compact original neighborhoods

Put \(A=r+sZ+1\). Then \(Y_i\) has X diameter \(O(A)\), and **every point of every selected E** is at X distance \(O(A)\) from the old sites of this test. Indeed the lift of Q is a geodesic in \(X-b\) with endpoints in the lift of \(F_i\), which contains b. Apply [the connected height estimate](radial_moving_hubs.md#2-each-geodesic-stays-near-its-own-original-subgraph), giving the first claim.

For the second use the following observation. Let Y be any set of X diameter at most h. An actual path with ends in Y, internally off Y and shortest at those ends under that rule stays within \(O(r+h+1)\) of Y in X. To check this call times at X distance at most \(H=10(r+h+1)\) from Y near. Across any gap between consecutive near times join the endpoints by shortest approaches to Y and an X connection between their landings of length at most h, erasing loops. This route costs at most \(3H\) and stays near. It misses the open gap.

A gap of length \(l>100H/\mu\) would therefore close to a simple cycle, where \(\mu\) is the protected margin of [the one-scale premise](radial_jump_gap.md#1-statement). Use consecutive r-windows at least \(10r\) from the two ends, omitting at most \(23r\) steps. The windows are X geodesics by their distance from Y. The protected choices are independent on this gap by geodesicity off Y. They miss the connection inside the h-neighborhood of Y. If they touch an approach, the touched site must be farther than \(H-r\) from Y, so lies on its initial portion of length less than r from the corresponding near time, before any Y hit. The deletion would give a connection of length less than \(2r\) from a window end to this near time off Y, impossible on the original path. If a near time is itself an endpoint in Y then its approach is trivial. Each window gives excess above twice its lower price at least \(\mu r/2\), paying for all uncovered steps and the join in this one cycle. This would force a dyadic. This proves the observation and the second claim by §3.

## 5. Common metric payment

Discard members of price below \(D^{(1-\theta)/2}\). In each family these cost \(o(D')\) in total by its count d. At some dyadic scale \([u,2u)\) there are l retained members with
\[
                    lu\gtrsim jD'/\ln(2n),\qquad
                    l\le j(D')^\theta .
\]
All prices are at most n by physical simplicity. Keep only the tests contributing at this scale, at most l of them. In each contributing member choose 100 sites inside its middle third at mutual spacings at least \(u/500\). By §3 they have this mutual separation in \(X-Y_i\) over **all members of the same test**.

Use the [arrow and girth count](radial_moving_hubs.md#3-removing-interference-between-owners) on the sets \(Y_i\). We give the checks since only their X diameters are controlled. Write \(g=\lceil20\log_2(2n)\rceil\) and \(b_*=\lfloor u/(10^6g)\rfloor\). In particular \(A=o(b_*)\). Call a chosen site of i close if it reaches another \(Y_j\) in \(X-Y_i\) at cost at most \(b_*\). Each such site gives a directed edge to one such j. The site reaches \(Y_j\) at cost at most \(b_*\) off \(Y_i\), and there is an actual path between \(Y_i\) and \(Y_j\) of cost at most \(2b_*\) missing all other sets internally. Indeed take a nearest other set, join by the site's \(O(A)\) approach to \(Y_i\), and trim. This short approach misses all other sets by (1) at sufficiently large C. Likewise **any two sites of \(Y_j\)** are joined by an X path of price \(O(A)\) missing all other sets, by §4 and (1).

No two chosen sites of i target the same set by their spacing and this last connection. Color the contributing tests red and blue at independent fair odds, keeping just arrows from red to blue. A cycle with at most g edges would join the two chosen sites at one source in its own deletion by the approaches to their targets and the rest of the cycle, using the short X connectors inside the other tests. This costs at most \(2b_*+g(2b_*+O(A))<u/500\), impossible. Thus the resulting simple graph has fewer than twice as many edges as vertices by breadth-first growth, and there are at most \(8l\) close sites by expectation.

For each of the remaining sites take the closed ball of radius \(B=\lfloor b_*/4\rfloor\) in its own deletion. They are disjoint by the spacing and [the ball argument](radial_moving_hubs.md#4-one-common-deletion). Namely a meeting between different tests would reach another \(Y_j\) at cost at most \(2B+O(A)\) off \(Y_i\), using its site's short X approach, contrary to noncloseness. All these balls avoid the common deletion of the contributing \(Y_i\). From each center take B steps along its lifted member, still entirely off \(Y_i\). The endpoint distance remains B in the common deletion by §3, whereas in X it is \(O(A)\) by §4. Using [the common metric bound (3)](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) with \(O(l)\) requests and \(O(j(D')^\theta)\) deleted sites gives
\[
             \frac{jD'}{\ln^2(2n)}
                     \ll l B\ll 1+z+n^{1-\beta}(j(D')^\theta)^\beta .
\]
The subpower term is absorbed since \(D\ge n^a\). Solving gives \(n\ge jD^{q-(q-1)\theta-o(1)}\). This exponent equals \(q\theta=\chi\), proving (2). The method paid for the whole path Q in the deletion. It did not require a simultaneous choice of vertex-disjoint repair paths at all of its sites.

## Finite controls and use

[Marked paths on a geodesic](radial_geodesic_marks.md) give the application to the low-price terminal test. The [regression script](radial_private_bypass_check.py) and its [receipt](radial_private_bypass_check.txt) cover minimum bypass families in weighted graphs, the surviving connections at each internal path vertex, the separation of actual middle sites and the exponent calculation.
