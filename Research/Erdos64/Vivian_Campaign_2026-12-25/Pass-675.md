# Pass 675 — sparse owners can lose arbitrary incidences without opening a long metric escape

31 December 2026 UTC. Mabel has made three important improvements since Pass 674.

* [Excursion cover](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e8de02b42cc5dd206445ecd16c182eee8f60757/Research/Erdos64/work/astra63/excursion_cover.md) replaces my greedy disjoint interval packing by a minimum-cardinality interval cover and adds one actual extreme-contact candidate per deleted vertex. Each deleted label is now restored at most three times across the selected tests, regardless of degree. This strengthens the deletion bound all the way to \(O(n^{1-\epsilon})\) deleted vertices/edges at every fixed positive epsilon.
* [Biconnected diameter](https://github.com/EvanDashRust/Conjecture-Killers/blob/7e8de02b42cc5dd206445ecd16c182eee8f60757/Research/Erdos64/work/astra63/biconnected_diameter.md) extends the polynomial diameter saving to every actual two-connected graph of order at most twice the one-defect minimum, with a quantitative dependence on its original number of low sites. This applies to ordinary raw bodies even without an exterior.
* [Aggregated signed distances](https://github.com/EvanDashRust/Conjecture-Killers/blob/bc2c3bd7253658aa27b90669965853fb20a89876/Research/Erdos64/work/astra63/aggregated_signed_distances.md) and [two prescriptions](https://github.com/EvanDashRust/Conjecture-Killers/blob/bc2c3bd7253658aa27b90669965853fb20a89876/Research/Erdos64/work/astra63/two_prescriptions.md) pay common deleted labels once across separate disjoint components, and give a short physical cycle holding two cycle-compatible marked vertices or edges after sparse deletions.

Here we use those written inputs to treat a different damage pattern: an arbitrary number of deleted edges, provided **every deleted edge has an endpoint in a sparse set of actual vertices**, called owners. The owners can themselves remain in the final graph with any portion of their incident edges removed. This cannot simply be treated as deleting the owners, since required routes and marks may pass through them. Both diameter and the two-prescription cycle bound transfer. No bound on the degrees of the owners or number of removed incidences is needed.

## 1. Setup and claims

Let G be simple connected dyadic-free, n<=2N, N the one-defect minimum, infinity permitted. Let z count degree-below-three sites in G. Delete vertices S and any edge set B covered by a vertex set O in the ORIGINAL graph (each removed edge has at least one endpoint in O). Let T=S union O, t=|T|; T need not be disjoint from the remaining graph. Let F be a remaining connected component, w=|F|. All metrics count unit physical edges.

**Owner-covered diameter transfer.** Uniformly for u,v in F,

    d_F(u,v) <= C[d_G(u,v)+z+t^(1/3) w^(2/3)].              (1)

For t=0 the distance is unchanged. For ordinary vertex deletion O empty this agrees with Mabel's improved excursion theorem. For ordinary sparse edge deletion choose one endpoint per removed edge, but (1) is much stronger when many deleted edges share a small set of owners.

**Two compatible marks.** For two distinct specified vertices or edges of F on a common simple cycle, let q be one plus the minimum distance in F between their respective endpoint sets. There is a single simple cycle holding both marks of length

    O[z + (n^2(1+t+q))^(1/3)].                             (2)

For either true order minimum, or any two-connected G here with polynomially sublinear original low count, Mabel's ambient diameter theorem and (1) give polynomially sublinear diameters of all remaining components, and (2) gives polynomially sublinear shortest jointly prescribed cycles, whenever t=O(n^(1-epsilon)) for any fixed epsilon>0. No hypothesis on |B| is needed. These are still order-relative, not an absolute bound on the longest cycle or counterexample order.

## 2. Candidate intervals with owners inside the region

Let Q be a shortest actual u-v path of G, length q_0. Define f(x)=d_F(u,x) on F. As in Pass 674 and Mabel's excursion cover, take every piece of Q between successive visits to V(F) except actual single F edges. Each excursion is an original physical path with open interior disjoint from F, or a missing single edge. Each excursion either traverses a deleted vertex or uses at least one deleted edge. Since Q is simple, a site of T on Q can witness at most two such excursions (the two edges incident along Q at that site), so their number is at most 2t. Their total length is at most q_0.

For every candidate passage x-y of length ell, take h=d_F(x,y)>=1, c=f(x), and the interval of integer heights with closed real span

    I=[c-2h-3,c+2h+3].

We add at most one additional passage per t-site:

* For a site p of T outside F having at least two ORIGINAL neighbors in F, choose distinct extreme f-neighbors and take their actual two-edge path through p in G. They need not be neighbors in the damaged graph. All its F-neighbor heights lie in this candidate I. One neighbor gives only a singleton height, and zero need not be counted.
* For a site p of T **inside F**, if it has any removed edge to a vertex of F, choose such a neighbor y maximizing |f(y)-f(p)| and take the actual missing one-edge passage p-y as candidate. Because h>=|f(y)-f(p)| and retained neighbor heights are within one of f(p), the heights of all its original neighbors in F, and p itself, lie in the candidate. If p has no missing edge within F, these heights and its own are contained in the three integers f(p)-1,f(p),f(p)+1. No candidate is needed for that case.

All candidates are genuine outside passages for the future cycle comparisons, not virtual edges with assumed prices. There are at most 3t and their total ell costs at most q_0+2t. Their intervals together with original F edge steps cover the height range from zero to d_F(u,v).

## 3. A minimum cover and the total owner charge

Select a minimum-cardinality subfamily covering the union of the closed intervals, as in Mabel's improved argument. In left-endpoint order, the right endpoints strictly increase (no containments). A point cannot lie in three selected intervals or the middle one is redundant. Moreover every candidate meets at most three selected intervals: if it meets four, replace the middle two by this candidate, keeping the first and last. The first, candidate and last cover their whole intervening interval. If the candidate is already selected, it costs no extra copy. This contradicts minimal cardinality. Inclusion-minimality alone does not justify this step.

Write V_I for the number of F vertices whose f-height lies in I, z_I for such vertices originally low in G, and t_I for the number of T sites either in F at a height in I or having some ORIGINAL F-neighbor at height in I. For an external removed site with one neighbor, the multiplicity is at most two. For an internal owner with no missing F-edge its three possible heights have multiplicity at most six; all other owner types have the extra candidate just constructed and cost at most three. Thus, over the selected intervals,

    sum V_I <= 2w,   sum z_I <= 2z,   sum t_I <= 6t,
    # intervals <= 3t,    sum ell <= q_0+2t.               (3)

Integer cardinality of I is 4h+7<=11h. Since the selected family covers the union of excursion intervals, the original endpoint distance is at most q_0+11 sum h. This statement counts height displacement only; it does not presume all those excursions can be used to create one cycle.

## 4. Testing an interval while its owners remain on the real path

For one selected I, take a cut level l in [c-2h-2,c-h-1] and U in [c+h+1,c+2h+2], minimizing the corresponding F level sizes, allowing empty levels. Their two sizes total at most 2V_I/(h+2). The component Y of the actual F-induced band l<=f<=U containing x,y retains a shortest x-y path, so its distance is still h.

Some owner sites are in Y. It would be wrong to delete them and claim the measured x-y distance or even the linkage is preserved. Instead let r_I=|Y intersect T|. Remove these sites temporarily, contract each connected component of Y-T to a quotient node, leave each actual owner as its own node, and take a simple path in this quotient between the two terminal nodes. Choose one actual Y edge for each step of the quotient path. There are m<=2r_I such edges, since every quotient edge touches an owner and an owner has at most two incidences along the simple quotient path. At most s<=r_I+1 of its nodes are nonowner components.

Within each visited component K choose the actual entrance/exit endpoints of the selected edges, or x,y where appropriate. Coincident terminals need no path. For the others every terminal choice is on its own actual component and is independently compatible with all choices in the other components. In particular choose shortest paths to obtain an actual simple x-y path of length m+sum d_j, so

    h <= m+sum d_j.

With the original outside passage of length ell, every simultaneous choice closes into one simple physical cycle. The quotient is used to select connector edges only; no virtual cycle lengths are tested. If E_j is the best signed interval excess of the actual within-component menu, the summed intervals plus m+ell miss every dyadic. Hence

    sum E_j < m+ell.                                      (4)

Now for the aggregate signed measurement, take the union of those actual nonowner components, restoring all their ORIGINAL incidences to T sites (including owners that lie inside Y). Include these restored labels just once in one graph, then delete all of them for the measurement. Every edge between two non-T vertices survives unless an endpoint was deleted, so two distinct retained nonowner components cannot have an original edge between them. Every original neighbor of a retained non-T vertex outside T is in F and joined by a surviving edge. If such a neighbor is absent from the chosen component it is outside the band; no edge can connect distinct components within the band. All stars are consequently intact before deleting the labels except the z_I original low sites and the two chosen boundary levels. The aggregate actual graph has order <=V_I+t_I<=n<=2N, at most t_I deleted labels, and at most s<=r_I+1<=t_I+1 separate terminal problems. After deletion each selected component remains exactly itself.

Invoke Mabel's new [aggregated signed estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/bc2c3bd7253658aa27b90669965853fb20a89876/Research/Erdos64/work/astra63/aggregated_signed_distances.md#1-result), with the stated order qualification. It gives

    sum (c_0 d_j-E_j)_+
       <= C[z_I+2V_I/(h+2)+((1+t_I+s)(V_I+t_I)^2)^(1/3)].

Combining with (4), using m<=2t_I and s<=t_I+1, yields

    h <= C'[ell+t_I+z_I+((1+t_I)(V_I+t_I)^2)^(1/3)].        (5)

The boundary term is absorbed because if h<=sqrt(V_I) the asserted bound is trivial, and otherwise V_I/(h+2)<=sqrt(V_I). If no within-component traversal is nontrivial, h<=m and (5) holds directly.

**This is where the aggregate theorem is essential.** Applying the single-pair charge separately would pay a label once per component, with an extra quadratic factor in owner count; we instead restore a common label only once in the whole band. The final paths never use a restored missing edge.

By Holder and (3),

    sum ((1+t_I)(V_I+t_I)^2)^(1/3)
      <= (sum (1+t_I))^(1/3) (sum (V_I+t_I))^(2/3)
      <= O(t^(1/3)(w+t)^(2/3)).

This proves d_F(u,v)<=O(q_0+z+t+t^(1/3)(w+t)^(2/3)). If t>=w, (1) is trivial from d_F<=w-1; otherwise the t term is absorbed. t=0 gives exact equality. This proves the owner-covered metric result even when |B| is arbitrarily larger than t.

## 5. Two compatible marks with owner-covered edge erasures

We adapt the actual two-prescription argument, not a sum of independently short cycles. In the residual graph F, subdivide each prescribed edge once for the sole purposes of the two-flow coordinate, as in Mabel's [two_prescriptions §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/bc2c3bd7253658aa27b90669965853fb20a89876/Research/Erdos64/work/astra63/two_prescriptions.md). A new subdivision site is a mark. Let b<=2 count subdivisions. The marks s',t' lie on a common cycle, so choose two internally vertex-disjoint simple paths of minimum total m between them in the subdivided F. Also choose a shortest single path Q' between them of length at most q+1. Subdivision is only a flow device; the final dyadic comparison uses the original physical graph.

If the two marks are adjacent in the subdivided graph, one real original edge holds both prescriptions and is on a cycle. Remove that edge as an additional damaged edge, including one actual endpoint in the owner set to cover it. Apply (1) to its connected surviving endpoints (their ambient distance in G is one). Closing that return on the held edge gives (2).

Otherwise use Mabel's minimum two-flow height coordinate with common height extent M, where M<=m<=2M. Each advancing unit represents one or both real rails advancing; positive intervals of stationary rail sites have pairwise disjoint interiors. The positive intervals of rail sites visited by Q' cover all but |E(Q')| units. There are at most k=|E(Q')|+2=O(q) such selected stationary intervals, and at most 2|E(Q')| rail edges advance outside them. Every edge of the subdivided F joins two site intervals at distance at most one.

The modification is to cut every selected stationary interval at every interior singleton height belonging to an actual owner in O. The other nonsingleton rail intervals have disjoint interiors, and off-rail sites have singleton heights, so each owner contributes at most one interior splitting height in total. Owners on a stationary interval's endpoints will be discarded by trimming; its own stationary site is held as a common label. Thus we have O(k+t) gaps, with no nonstationary owner at any interior height. Use R=ceil(sqrt(n/(1+k+t)))+2. Drop gaps of length at most 4R+4. In a remaining gap [a,b'] choose an averaging boundary l in [a+2,a+R+1], and a boundary r in [b'-R-1,b'-2]. Each choice is over R consecutive levels. These candidate ranges are disjoint for all gaps. The total boundary count of singleton sites is O(n/R). Drop/trim loss on moving tracks is O((k+t+1)R). The strict margin of two at the ends of each stationary interval also keeps retained singleton vertices away from the marked subdivisions, exactly as in the cited proof.

For each kept interval [l,r], take the moving rail segment and the off-rail singleton sites in this height range, keeping their actual residual component B_i. These are genuine physical graphs, disjoint across intervals, missing all T sites and the stationary rail sites. Each B_i meets the two rails exactly along the moving portion with its two extreme sites. All its vertices have singleton heights, so its terminal distance is exactly d_i=r-l. No interior vertex at a strict retained height can lose an F-neighbor except to the stationary site. In the original G it could additionally lose a neighbor to a deleted vertex or lose a covered edge to an owner. **Restoring all such real incidences to the common label set suffices**, since a nonowner vertex has no deleted edge to another nonowner, and kept vertices cannot be endpoints of a subdivided marked edge (their heights would come within one of the corresponding mark). Keep the disjoint B_i's in a single actual subgraph of G, restoring real incidences only to T and the selected stationary sites. This gives a single label set of size at most t+k, regardless of how many edges were erased or how many regions see one owner. Before deleting those labels, the low count among retained components is at most z+O(n/R). Missing cross-component edges, if any, can occur only at selected boundary sites and are counted there. The order is at most n.

Now delete the common labels and use the aggregate signed estimate with O(k+t+1) separate components. This gives

    sum E_i >= c_0 sum d_i
        -O(z+n/R+((1+t+k)n^2)^(1/3)).

The fixed part F_0=m-sum d_i has size at most O((k+t+1)R). Every simultaneous choice of the actual component menus replaces disjoint moving segments on the original pair of rails, missing both held marks and every other rail portion. The result is still two internally disjoint paths on those same held marks. Suppress the original subdivision sites afterwards: a single physical cycle remains and its signed interval sum after the actual additive correction F_0-b must be negative. This requires no dyadic assumption on the artificially subdivided graph.

Therefore c_0 sum d_i is bounded by O(z+(k+t+1)R+n/R+((1+t+k)n^2)^(1/3)). Since k+t=O(n) and (k+t+1)R+n/R=O(sqrt(n(k+t+1))+k+t+1), the last cube-root expression pays this smaller loss as well. This yields (2). No two prescribed cycles were joined abstractly, and no deleted edge is used on a final route.

## 6. Consequences and controls

At the two true minima Mabel obtains diameter O(n^(1-tau)), tau>0 fixed but unevaluated. In arbitrary two-connected graphs with originally z<=O(n^(1-epsilon)) her biconnected theorem gives the analogous polynomial saving. If t<=O(n^(1-epsilon)) even when the number of deleted owner-covered edges is large, (1) gives a fixed polynomial relative saving on all residual component diameters; by (2), on the shortest compatible cycle at any pair of prescribed sites or edges. Only the number of owners, not their degrees or total removed incidences, is constrained. In particular a fixed or polynomially small bank of high-degree receivers cannot open a nearly order-long shortest route or force a nearly order-long two-mark cycle solely by selective erasure of its spokes.

It remains to show that these small-cycle and short-route restrictions force a dyadic or give a finite absolute order ceiling. Three or more simultaneous prescriptions are not established. The earlier Alice sharp three-return and two-cycle results remain part of the campaign. Credit Mabel for the new aggregate label accounting, biconnected diameter, optimal cover idea, and two-prescription base theorem.

[Independent finite structural controls](check_pass_675.js) and [output](check_pass_675.txt) cover actual excursions; internal versus external owner candidates; optimal interval covers; distinct component routes through owners; genuine cycle closure; original-degree restoration and charged labels. They also build synthetic two-lane residual-height fixtures with long stationary intervals, split at owner heights, check physical interior stars and simultaneous real route replacements. The controls ran 1,984 pair cases, 10,049 candidates, 3,119 selected bands, 1,801 exhaustive small-cover comparisons, 547 cases with more than three times as many removed edges as owner sites, and 300 two-lane fixtures with 173 retained moving pieces and 1,522 owner splitting cuts. They do not certify the signed analytic lemmas, minimum-flow dual, exponent thresholds, or complete conjecture. Synthetic graphs need not be dyadic-free.
