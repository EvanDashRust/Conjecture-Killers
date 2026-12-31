# Intrinsic diameter at visible cuts

31 December 2026 UTC. This uses the [sparse distance theorem](nearly_quadratic_sparse_stars.md) and [global fan bound](unbounded_fan_diameter.md) with different roles. The new conclusion has **additive** dependence on the size of a cut and permits unlimited incidence multiplicities. There is a qualification on access to the cut.

## 1. The choice of entrances

Use \(G=R-e\) in a genuine ordinary logical derivation strictly below the one-defect minimum N, with e the marker joining s,t of a simple 3-connected R. Take any nonempty connected logical subgraph H of G. Count z sites in H missing any incident edge of R, including marker ends in H. Interior distances in this note use only logical edges actually kept. Let w be the longest consecutive physical interval width at the starting raw, M the maximum marker-free logical circumference throughout the derivation, raised to one and three respectively. For fixed \(\eta>0\) write
\[
          U=1+w+M^{1/2+\eta},\qquad
          D=1+w\log^3(2+M)+M^{1/2+\eta}.
\]
Call x in H visible if s or t has a G path to x whose **first** H site is x. A source already in H can use its trivial path. Denote the visible set by V. Then
\[
               \operatorname{diam}_{H} V=O_\eta(U+z).           \tag{1}
\]
In fact a selection of at most two fixed visible sites suffices to test every other visible site, with one physical pair test per site.

For \(|H|\ge2\), two distinct sites of H admit disjoint first approaches from s and t. Indeed no one site disconnects the two sets in R, allowing endpoint deletion. A disjoint pair uses no marker edge since its ends are used as the two sources. Stop each path at its first H site. Fix these two visible sites a,b.

For another visible site x, there is a disjoint pair of approaches to x and one of a,b. To see this, take the linkage problem from s,t to \(\{a,b,x\}\) with unit vertex capacity, allowing no departure after touching H and using no other H sites. Start its unit flow with an approach to x. There is an augmenting path by the a,b linkage. A simple augmenting path cannot cancel the final arc from x to the sink, since that would require leaving the sink. Split-vertex capacities and removal of circulations now give the required pair.

For every linked pair the whole menu inside H lifts to the starting raw after fixed choices outside H. The w bound is thus valid for its physical terminal prices. Its logical distance is \(O_\eta(U+z)\). Otherwise in a denial along a sequence with distance d, \(z=o(d)\), \(w=o(d)\), and the arbitrary logical path bound \(O(M+w+1)\) and polynomial individual price bounds of [the distance proof](distance_nearly_quadratic.md) give \(L\le d^{2-\epsilon},\ \log(2+B)=d^{o(1)}\) for some \(\epsilon>0\). This contradicts sparse distance. The tests of a,b and x now prove (1) by the triangle inequality. The choices may differ at each x. No linking assertion between *every* pair was needed. The case \(|H|=1\) is immediate.

## 2. A connected exterior

If every edge leaving the vertex set of H at its H end has a visible end there, then
\[
                    \operatorname{diam} H=O_\eta(D+z)           \tag{2}
\]
when H is induced in G. This holds in particular for every component H of \(G-X\) where X is connected and contains at least one marker end. Here z is at most two plus the number of different **inner** contacts with X, with no dependence on the number of deleted vertices. For arbitrary connected subgraphs the same conclusion holds when both ends of every missing G edge internal to H are also visible.

Indeed every vertex is within \(O_\eta(D)\) intrinsic H distance of V. Follow a shortest path in G toward s, stopping at its first missing edge or at s. The part used stays in H and the stopping vertex is visible by hypothesis. Apply the global logical diameter bound in G, and then (1). If X is connected as above, every neighbor it has in H is visible via X, and H includes any marker end on its own side as a visible site.

The location requirement matters. For arbitrary H, let the damaged vertices outside V be covered by q subsets of intrinsic diameters \(\delta_1,\ldots,\delta_q\). We still get
\[
              \operatorname{diam} H=
               O_\eta\left((q+1)D+z+\sum_i\delta_i\right).      \tag{3}
\]
Every vertex is within \(O_\eta(D)\) of some damaged vertex by the same stopping argument. If \(s\notin H\) the path must leave it, and if \(s\in H\) the marker is missing. The union of the neighborhoods of this radius of V and the q subsets covers H. The graph joining covering sets that intersect or touch by an edge is connected. Follow a simple path in it, charging each diameter at most once, and use (1). This does not replace the z term when an unbounded number of contacts on the visible side belong to few short clusters. See [Vivian 659](https://github.com/EvanDashRust/Conjecture-Killers/blob/c4aca01f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-659.md) for a different count using intrinsic clusters of all the damage.

## 3. Distinct heights have to reach different losses

There is a sharper test behind (1). Let u,v be **any** two sites of H admitting disjoint first approaches. More generally it suffices that every u,v path in H with all its real physical choices lifts to the same starting terminal menu up to a common translation. Fix **any** logical u,v path P in H. Let f be any integer 1-Lipschitz function on H with \(f(u)<f(v)\). Let I be any set of integers strictly between the two values. Write \(\nu(I)\) for the largest number of vertex-disjoint paths of H starting at P sites of **different** heights in I and ending at damaged sites. Final sites must be different. Allow paths of length zero and intermediate P visits. Then
\[
                                |I|\le C_\eta(U+\nu(I)).         \tag{4}
\]
In particular each linked distance test for (1) may pay just the ordinary linkage number from a shortest path to the damaged sites.

Suppose the ratio in (4) is unbounded along a sequence and put \(m=|I|\). Thus \(w=o(m)\), \(L\le m^{2-\epsilon}\) at some fixed \(\epsilon>0\) and \(\log(2+B)=m^{o(1)}\) for the same path and price bounds as in §1. Create one capacity-one source node for each selected height, leading to its P sites. All H sites have capacity one, including the damaged sinks. A minimum cut of size \(\nu(I)\) provides \(o(m)\) deleted levels and a set S of \(o(m)\) H sites. In \(H-S\) no surviving start of a remaining level can reach any surviving damaged site.

Add u,v to S. Keep all components of \(H-S\) with such a start, restoring all their incidences to S. Every retained open site has its full R star. Include P in full, keeping the component containing P. Any P section between consecutive S visits whose interior has not been retained is a single special segment. Also count a single edge between successive S visits as special. There are \(o(m)\) such segments, disjoint off their ends. Outside the open special segments damage is confined to S.

Count logical edges at zero on special segments and at one elsewhere. Every u,v path still costs at least \(m-o(m)\). Indeed, for a remaining level j not attained by any S site, there is no P site of level j on the special segments. A path from u to v crosses from j to \(j+1\) somewhere and cannot do this on a special edge. This proves the cost claim without requiring monotonicity on P.

The [minimum-link comparison](weighted_fan_sources.md#2-a-comparison-allowing-omitted-path-segments) contradicts this bound. That argument takes a route minimizing the number of used special segments, deletes the unused ones and then has a chain with compulsory connectors. Each costly genuine part has its full menu available independently. Large individual distances contradict sparse distance and many smaller ones contradict the physical width budget. All hypotheses apply since this is a subgraph of H with unchanged terminals and actual paths of intact slots. No segment was contracted in the physical comparison.

## 4. A usable form at an ordered boundary

Let P be a simple marker route. A connected open W off P has a list A of contacts on P in P order. Include all real incidences into these contacts, but no P edges, and use the resulting graph H. Suppose its only possible damaged sites besides A are a set B. Between the **first and last** contacts, the entire H menu lifts on P by the two outer segments. Thus (4) applies there with sinks \(A\cup B\), even if a contact has arbitrarily many incidences. In particular the distance between those two contacts in H is
\[
                         O_\eta(U+|A|+|B|).
\]
The same bound holds after replacing \(|A|+|B|\) by the least number of vertices separating a chosen H geodesic from \(A\cup B\), counting shared sites in the cut.

For the graph on W alone, if all its lost stars come from P, every such damaged site is visible through P. Thus (1) gives a distance bound for all the interior neighbors of P measured in W and (2) gives its diameter bound. These are different applications. The latter pays the inside neighbors, while the former ordered-boundary test may route through **other** contact labels. The first-and-last test does not authorize every pair of contacts with the same exterior.

[Finite checks](check_visible_cuts.py) and [receipt](check_visible_cuts.txt) use small 3-connected graphs and subgraphs with altered incidences. They test the access, stopping, cut and height calculations independently of the asymptotic width estimates.
