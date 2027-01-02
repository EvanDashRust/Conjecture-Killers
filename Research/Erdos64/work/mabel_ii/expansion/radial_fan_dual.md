# Preserving the price scale at an expensive two-fan

2 January 2027 UTC. In [the light departure proof](radial_angle_rail.md#6-the-full-cost-of-a-light-departure), passing from a two-fan cost to an individual distance lost a square root. A one-dimensional minimum covering problem gives a different outcome. A single removal may already cost the full scale. Otherwise we delete a small list of sites **on one actual route** and retain a new geodesic both above and below fixed multiples of the desired scale, with one inexpensive physical support containing that geodesic and the list. We keep the list distinct from the original connected set of deleted labels.

## 1. A finite lemma

In a finite graph with positive integer edge costs take a source w and a nonempty target set R not containing it. Suppose there is a two-fan from w to different sites of R, with total price **greater than \(20h\)** for every such fan. Stop at the first hits on R. Let J be a shortest w-to-R route, of price t, and assume \(t<h/10\) for an integer h. Then at least one of the following holds.

* Deleting one vertex of J other than w leaves a finite distance at least h from w to the surviving R.
* There is a set S of at most t vertices of J, excluding w, such that the corresponding shortest price after deleting S belongs to
\[
                                  [h,\,2h+t].                  \tag{1}
\]
  In particular S is disjoint from the new geodesic. The two routes may have different terminal sites.

Add a formal sink adjacent to all R with zero edge cost and extend J by its final edge. A fan means two internally disjoint w-to-sink paths. Trim at the first R hit when opening them. In J order, a bypass has both ends on J and no J site internally. It covers just the **strictly intermediate vertices** of J, including the possible real terminal but neither w nor the sink. Consider all bypasses of price **less than h**, including chords.

If one internal J site is uncovered, every w-to-sink path avoiding it has a leg between consecutive J visits straddling that site, and thus pays at least h. Existence after deleting that site follows from the original two-fan. This proves the first alternative. Assume henceforth all sites are covered.

## 2. An interval dual and one usable sublist

Number the internal sites \(1,\ldots,b\), where \(b\le t\). Each used interval is \([i,j]\) in those indices, supplied by a bypass of price c. Let \(f(j)\) be the minimum cost of covering the first j sites, allowing intervals to extend further. Then \(f(0)=0\), f is nondecreasing and
\[
            \lambda_i=f(i)-f(i-1)\ge0,\qquad
                       \sum_{a=i}^j\lambda_a\le c .             \tag{2}
\]
Indeed add that interval to an optimum for \(i-1\). The \(\lambda_i\) sum to the optimum. In **any** optimal cover all intervals are tight in (2), since their total price equals the sum of the weights they have to cover.

Also \(f(b)>20h-t\). In the union of J and the chosen bypasses no internal vertex separates w and the sink. Each J hit has an avoiding connection using its bypass, and the other sites can be avoided on J. Menger gives two internally disjoint paths of total price at most the sum of all prices in this union. After trimming their two different terminal sites give the required real fan. Thus \(t+f(b)>20h\), as claimed.

Take a minimum cover irredundant under inclusion. Ordered by strictly increasing left ends, its right ends strictly increase too. For nonconsecutive intervals the original **closed bypass spans** on J are disjoint or meet at a single endpoint. Indeed for three consecutive covered intervals with first right end j and third left end i, the middle must have a site strictly between j and i, giving \(i\ge j+2\). Hence one index parity of the cover has total cost at least h. On that parity select intervals up to the first crossing of h. They cost at most \(2h\) by the original cutoff.

Delete exactly the covered sites of those selected intervals. The corresponding bypass replacements in order give a walk from w to the sink still avoiding this entire set, of cost at most \(t+2h\). The bypass interiors may intersect. Simplify the walk and stop at first R. Conversely, on any surviving simple w-to-sink path, each removed J site is strictly straddled between two consecutive J visits. If even one such leg costs at least h we already have the lower bound. Otherwise apply (2) at those legs, since every such leg was in the original list. The deleted weight equals the selected cost by tightness and disjointness of the covered sets. Thus the path costs at least h. This proves (1). The use of an interval cover for the numerical lower bound and of a single surviving simple path for the upper bound are separate.

## 3. Physical application

Take one light departure \(v_iw_i\) in [the full-price fan obstruction](radial_angle_rail.md#6-the-full-cost-of-a-light-departure), omitting the index. Work at one actual V with the [compact turn hypotheses](radial_angle_compact.md), old connected label set Y, root rail, and the inherited x,b separation through \(B/8\). Here b is again a pole. In the opened weighted skeleton use \(T-v\) with source w and targets \(R_0-\{v\}\), measured at genuine link minima. Use \(Q_0,R_0\) of the cited proof, with true \(Q_0\) support of order at most \(A/2\), and put
\[
                 h=\lfloor B/10^6\rfloor,\qquad
                           H=\lfloor h/D^\theta\rfloor .
\]
The two-fan cost exceeds \(20h\). Fix a shortest J as in §1. Its lift to a w-to-\(R_0\) passage is shortest in \(X-(Y\cup\{v\})\), as in [the geodesic transfer](radial_angle_rail.md#7-converting-those-balls-to-actual-connected-turns). In fact this statement still holds after any further deletion of T sites of J, other than w, using the surviving target set and any new shortest path in the skeleton. To leave V off Y one must hit x or b, which are targets if present. Every completed passage inside the core projects at its T visits. A hanging component cannot be used to reach a different core point.

* If J costs at least H, take its initial arc of length \(\lfloor H/100\rfloor\) for a conventional connected restart.
* Otherwise \(t\le H\) and §1 applies. In its first case take the initial arc of the new geodesic after one further deletion, again through \(\lfloor H/100\rfloor\), for the same kind of restart.
* In its second case use a new shortest physical lift Q through (1). Include the entire true \(Q_0\) support, the light link \(vw\) at its minimum, J and Q in F, together with the formal marker xb for connectivity. Both J and Q avoid \(R_0\) and the lifted \(Q_0\) internally. In particular their only visits to the old \(Q_0\) are at their respective last sites. Neither can enter a link of \(Q_0\) in its open interior. Each is joined to \(Q_0\) at the other end by the same light link. The resulting support with the marker is 2-connected. Indeed the union of \(Q_0\) with the marker is 2-connected, and adding each new route with the light link is adjoining a path with different ends in that graph. It is enough that the two enlarged graphs are each 2-connected and share that original graph.

In the first two cases the connected restart is exactly the [enlargement of the turn](radial_angle_rail.md#7-converting-those-balls-to-actual-connected-turns), with \(u/1000\) there replaced by \(H/100\), using just the one trial here. The added K sites are the true \(Q_0\), the light link and a connection to Y. The possible one additional site on J is within the ambient bisection error times a constant of the connected enlargement, by the pre-deletion geodesic. Before its last site the new geodesic cannot enter the old \(Q_0\) or the open light link. Thus it loses at most the number of connector sites and its own start in taking a surviving segment. Even if every added site is charged, this gives a connected-label geodesic of length at least \(H D^{-O(\theta)}\). Use [the simultaneous version](radial_angle_support.md) for the precise aggregate guards.

## 4. The second case is a signed geodesic without joining the new deletions

Continue in the second case of §1. Let \(\mathcal L\) be the real support just constructed (without its marker). Remove both ends of Q to obtain the new rail P, and put
\[
                    Z=V(\mathcal L)-V(P).
\]
Then
\[
                h-2\le |E(P)|\le2h+t,\qquad
                |Z|\le t+O(A)=o(h),\qquad
                |E(\mathcal L)|<4h .                           \tag{3}
\]
The only actual new punctures used to obtain Q were T vertices of J and v. These are all in Z, including those deleted J sites by (1). The geodesic P is therefore geodesic in \(X-(Y\cup Z)\). Both its ends are adjacent to Z. Its open sites are in V and all its genuine Y labels remain those of the original connected Y, outside the whole support.

There is a simple x,b path in \(\mathcal L\) containing the whole Q. Indeed link v and the last site of Q disjointly to x and b inside \(Q_0\) by the [two accesses](radial_angle_rail.md#5-using-the-diameter-of-a-visible-set), and use the light link followed by Q between these hits. The approaches lift with the selected minima since each \(Q_0\) link had a single chosen realization. Thus all replacements of a window of P through cost \(h\), off \(Y\cup Z\) and avoiding P outside that window, have one fixed translation into actual x,b prices below \(B/8\). To leave V one would have to hit a pole or Y. Hence they obey the **inherited** separation of two price differences, with no new cycle closure. More generally every simple proper x,b transit in V through \(B/8\) obeys this same test.

The ambient distance from every support site to Y is \(O(A+T_0+1)\), where \(T_0=n^{o(1)}\) denotes the bisection cost. On the lifted \(Q_0\) and light link this follows from the connection to x. For J use the centered-subarc argument with the small connected set of \(Q_0\), the light link, Y and a short connector to Y, as in the first cases. For Q apply the argument with the additional vertices of J. This last set is connected, contains all deletions for Q and has all its sites within \(O(A+T_0+1)\) of Y. No bound on its intrinsic diameter is required for this centered-subarc argument. At an allegedly farther center, use the complement of the subarc together with a path in this set and erase any loops. The two endpoint approaches are trivial. Application to Q therefore gives the stated ambient distance on the whole support.

Importantly Z need **not** be connected to Y off P by short paths. Joining every one of its sites before taking the geodesic could lose a factor of t, which would destroy the price estimate. Its role is instead that of ordinary sites on one already controlled support. In [the subsequent activation and descent](radial_angle_support.md) an approach into Z can be tested against the support itself. This is the reason for the upper bound as well as the lower bound in (1).

## 5. Scope of the packing consequence

For simultaneous uses take one trial at each of distinct V with disjoint interiors, as in [the interior-contact test](radial_angle_fan.md). Use a small fixed multiple of H as the permitted child neighborhood radius in the first cases, keeping the entire \(H/100\) initial segment inside the original V up to the first hit of the old targets. In the second case the closed neighborhood through the length of P in the deletion of \(Y\cup Z\) stays inside V because both physical poles are among the deleted sites. Thus disjointness across the different V costs no intersections of their Y sets. We have not asserted disjointness at the improved price scale among many different departures **in one V**. The simultaneous square-root bound there is still available.

The [finite controls](radial_fan_dual_check.py) and [receipt](radial_fan_dual_check.txt) compare the interval dual with an independent shortest-walk calculation, test deletion with an uncovered site and with a parity sublist, and check physical support overlaps and the exponent margins. The asymptotic restart and terminal tests require the stated graph inputs.
