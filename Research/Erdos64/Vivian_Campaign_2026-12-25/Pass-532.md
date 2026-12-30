# Pass 532 — Shared-label power service with conflicts, without full-arm extraction

30 December 2026 UTC. Written extension of the [adaptive fan pass](Pass-531.md), Mabel's [exact-decoration power service](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8daa8a58c3048dff61923c1c1304cdc9aacfe1c/Research/Erdos64/work/astra63/exact_decorations.md#3-large-spokes-and-their-actual-last-parts), [narrow decorations](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8daa8a58c3048dff61923c1c1304cdc9aacfe1c/Research/Erdos64/work/astra63/narrow_decorations.md), and shared-boundary pricing. The full-arm clause of Pass 531 is replaced by actual power paths, sparse unserved sites, and controlled conflicts. In particular this handles the matched two-foot unused-side service of the narrow/exact proofs as given, rather than requiring its second foot to become a new free label. No raw interval assumption or ambient path-length logarithm enters the new bound. Not a full unrestricted certificate.

## 1. Hypotheses and output

Let G be finite simple dyadic-free of order at most N, the one-defect minimum. Let H consist of h actual labels including all deficiencies. Take r vertex-disjoint bare paths off H, covering t sites. Among these sites s distinct stations are served: at each served position i on its own bare path there is a simple path from i to some true label y_i in H of exact price a_i in {1,2,4,8,...}, with interior off all bare paths and H. We allow a direct edge. These prices are real, not prices obtained by assuming that a fold preserves dyadic avoidance.

Partition the stations into g nonempty groups of size at most k. The spoke interiors of stations in different groups are disjoint. Spokes inside a group may overlap completely, but can only meet a bare path at their own base. There is no requirement that a spoke represents a full star; a path through an unused two-foot piece is permitted. No regularity of station spacing or consecutiveness is assumed. In the main service case k=2, groups are the conflict pairs and singletons.

Fix ell>=4 and a maximum-cardinality packing of cycles of length >=ell in G-X for a fixed X subset of H containing the deficiencies. As in Pass 531 let R be the short cutoff and B=B(ell) the error allowance. For any integer T>=C_0B choose the least dyadic P strictly above 4T. Thus 4T<P<=8T. More generally the proof allows any dyadic P>4T.

For each group form the graph of two images of its stations whose prices are <=T. Images are indexed by their bare path, so coordinates from different paths are different vertices. A station at i with price a_i gives one edge with ends
\[
                         i+a_i,\qquad i-a_i+P.               \tag{1}
\]
Let rho be the sum of the ordinary cycle ranks of these group image graphs, counting only their nonempty vertices and edges. This is a purely integer bookkeeping quantity, not a collection of actual graph cycles.

Choose some of the high-price stations (a_i>T), at most one in each group, and pair successive retained stations on each bare path as specified below. Write u for the number of short members of the **one fixed original optimum** lying wholly in components of G-H met by the resulting actual routes. There is an absolute C_k depending only on k such that
\[
 \boxed{\displaystyle
           s+g\le t+\rho+
              C_k\left[P(r+h\log(2P))+\frac{B u}{T}\right].} \tag{2}
\]
In fact if on each bare path all the served stations have the same true label (possibly different labels on different paths), there are no intergroup collisions at all, and
\[
             s+g\le t+\rho+C_k\{Pr+h+B u/T\}.                \tag{3}
\]
The extra low-price term h is not multiplied by P in (3).

For k<=3, rho=0 with no bound on group spans. For k<=5 the same holds if within each group the span of its low-price stations on each individual bare path is at most S and we choose P>S+2T as well as P>4T. In this latter case if S<=A T for fixed A, use P=O_A(T). These facts are proved in §4.

In the conflict-pair case g>=s/2. Thus if s>(2/3+delta)t with fixed delta>0, small r+h and no a priori upper bound on the spoke prices, the short bank is forced to be large. More generally any fixed k with rho=0 yields the threshold s>k/(k+1) times t. In the rank-zero cases put Delta=s+g-t. When Delta>=C_1 B(r+h log(2t)), the choice T=floor(c_0 Delta/(r+h log(2t))) with small absolute c_0 (depending on k, and A when used) gives
\[
                         u\ge c_k\frac{\Delta^2}
                                          {B(r+h\log(2t))}. \tag{4}
\]
The rank-zero hypothesis must hold at the chosen scale; when it does not, use (2) with its actual rho instead of choosing a threshold implicitly from that rank. In the same-label case and rho=0, (3) instead gives
\[
                u\ge c_k\frac{(s+g-t)^2}{B r},               \tag{5}
\]
as soon as s+g-t>=C_2(Br+h); choose T=floor(c_0(s+g-t)/r). All constants are unevaluated. We assume r>=1; otherwise the result is vacuous.

Thus a growing host cannot have t comparable to its entire order, r+h=o(t), and a power-spoke bank whose service ratio passes the stated threshold for k<=3. Choose T slowly diverging with T(r+h log(2T))=o(t) at fixed ell and use u<=|G|/ell. This is conditional on the actual availability of the power spokes and conflict bounds, not an assumption that every obstruction has them.

## 2. Remove real intergroup low-price collisions

Work first only with low-price stations a_i<=T. At any station the first image in (1) is strictly smaller than the second since P>2T. Images lie in an interval of at most t_j+P integer sites on a bare path of t_j sites.

If stations i and j on a common bare path from different groups share an image, they have private spokes, so the collision opens a true power return.

* A first-first collision with i<j gives j-i=a_i-a_j, so the two spokes and the intervening bare segment have total length 2a_i, a power at least four. A second-second collision similarly has total length 2a_j.
* A first-second collision of i+a_i=j-a_j+P gives i-j=P-a_i-a_j>0, so the total length is P. The reverse mixed case is the same.

Each route has its interior outside H except the two final label edges. The bare segment is simple and the two spokes meet it only at the distinct starts; their interiors are disjoint by the group assumption. If the true label ends were the same, it would be a forbidden simple dyadic cycle. Consequently every actual collision between groups gives a path between **distinct** H labels, of power length at most P and with bare span at most P. This also handles a spoke of price one.

Select such collisions greedily, always between currently retained low stations. After choosing a collision, delete from the low list all stations on the same bare path at distance at most P from its closed intervening segment, and all low stations in their groups. This includes the two selected endpoint groups. The bare span of each future chosen collision is at most P. Hence its intervening segment cannot meet a previous selected segment: if it spanned that segment from outside the forbidden neighborhood its length would exceed P. Its spokes also cannot share interior with either previously chosen spoke because those whole groups were deleted. Thus the actual power return paths of selected collisions have pairwise disjoint open interiors, including along the bare paths; their labels may repeat.

At most k(3P+2) low stations are deleted per selection. At any fixed price Q the projection on H of this selected family is simple and 2-degenerate: a parallel pair lifts to a cycle of power length 2Q, a dyadic projected cycle lifts with multiplier Q, and a subgraph of minimum degree three would be a smaller counterexample because h<N. Therefore the selection has at most 2h(1+floor(log2 P)) members. The total number of removed low stations d is at most
\[
                             C k P h\log(2P) .                \tag{6}
\]
No global count of possible price exponents was used. In the case that each bare path's stations end at a common true label, any intergroup collision would immediately give a forbidden dyadic, so d=0.

The surviving low image graphs have **disjoint vertex sets across groups**. Within a given group deleting stations deletes edges (and irrelevant isolated vertices), so cannot increase cycle rank. If s_0 is the original low station count and g_0 the number of original groups with a low station, the remaining count of distinct images is at least
\[
                           s_0+g_0-2d-\rho .
\]
Indeed the sum of vertex counts is edge count plus number of nonempty connected components minus cycle rank. Every surviving group contributes at least one component. The loss in edges is d and the loss of groups at most d. These are images indexed by the corresponding bare paths, and their total range capacity is at most t+Pr. Hence
\[
                           s_0+g_0 \le t+Pr+2d+\rho .         \tag{7}
\]
This argument permits arbitrary price repetitions inside a group, does not count a nonphysical collision within an overlapping group, and does not spend the factor log on unrelated long spokes.

## 3. High stations are a bank of genuine long returns

Let s_1 be the number of stations with price >T, not restricted by the low collision deletions. Choose one per group having at least one high station. There are at least s_1/k such choices. On each bare path separately pair successive chosen high stations, dropping at most one per path. This gives b>= (s_1/k-r)/2 actual routes or loops from two high spokes and the intervening segment. Their nonempty interiors are disjoint off H: each spoke belongs to a different group from every other chosen spoke, the bare intervals between consecutive paired stations are disjoint, and no spoke uses a bare vertex internally. If the labels agree the route is a simple cycle with just one H site, otherwise a simple distinct-label path. Each has physical price greater than 2T.

Apply Pass 531 §3 to this bank with every weight one and maximum weight one. Briefly, split each loop at a private interior site into two distinct-end paths, price them and all the other routes jointly at H plus the splitting sites, and rejoin at the fixed sites. Total errors are <=C B(h+b+u). Every good loop is impossible, and good nonloops give a forest on H with at most h edges. All other sources cost error >=eta T, so for T>=C_0B,
\[
                            b\le C(h+B u/T).                 \tag{8}
\]
The route interiors are private, not just private occurrences in an Euler tour. No low collision witnesses need be used simultaneously with these high routes. The two tests are separate inequalities on the same original G and the high-route pricing uses the fixed optimum in G-X. Every group with no low station contains a high station, whence g-g_0<=s_1. Combining (7) with s=s_0+s_1 gives
\[
  s+g \le t+\rho+Pr+2d+2s_1
        \le t+\rho+Pr+2d+C_k(r+h+B u/T).
\]
Use (6), or d=0, to derive (2) and (3).

The simultaneous access statement of Pass 531 §4 with unit weights also applies to this very bank. In particular for T>=C B R all but O(h) source routes obtain at least cT/(B R) disjoint accesses each to different actual short members, in the grouped quota sense. Independently there are Omega((b-Ch)T/(B R)) direct accesses with no other source hit when b>Ch. These refer to the same selected high routes but need not be realized by the same flow. This carries the original physical short optimum, not an arbitrary packing inside a compare-and-refold graph.

## 4. Small conflict groups have no image-cycle penalty

For one group consider its integer image graph, with one edge for each low station and both endpoints as in (1). There are no loops. Two edges could be equal only if their ordered endpoint sums, equal to 2i+P, were equal on the same bare path. Since station sites are distinct, the graph is simple. Within one bare path each edge has length P-2a_i strictly between P/2 and P. Three real coordinates cannot form a triangle with all side lengths in that range: the longest distance would equal the sum of the other two and exceed P. Edges between different bare paths are not allowed. Hence no triangle. For at most three edges the graph is a forest. This proves rho=0 for k<=3, irrespective of the physical spans of stations in the group.

There is a stronger test for a spatially restricted group. If on each given bare path its low starts range over a span <=S and P>S+2T, all first images lie strictly below all second images for that group on that path. The group image graph on that path is bipartite. It has no four-cycle: let the two first coordinates be x_1,x_2 and the two second coordinates y_1,y_2. The four edges would satisfy y_j-x_i=P-2a_{ij}. The rectangle equality entails
\[
                           a_{11}+a_{22}=a_{12}+a_{21}.
\]
A sum of two powers of two has a unique unordered pair of power summands: if unequal, its binary expansion has exactly those two ones; if equal, the single one at the next power forces two copies of its half. Therefore a_{11} equals a_{12} or a_{21}. The first equality forces y_1=y_2, the second forces x_1=x_2. Both contradict the distinct coordinates. So the bipartite graph has girth at least six. With at most five edges it is a forest. Taking the disjoint union across bare paths proves the claimed bounded-span variant for k<=5.

Larger groups can have nontrivial image circuits. Even for groups of size four without the span condition one cannot simply claim absence of four-cycles: at P=16 one can use edge lengths 12 and 14 cyclically on coordinates 0,12,26,14,0, with powers two and one and four different station coordinates. Translating them by a common positive offset makes all station positions positive. These are integer controls, not actual spokes in a minimal host. Thus the rank term in (2), or an additional geometric restriction, really matters when moving beyond the matching case.

## 5. A separate-label extraction for actual one- and two-foot branches

There is one direct way to supply the power-spoke hypothesis without assuming prior common-apex service. Use the same G,H and bare paths. Let s covered stations be partitioned into g private branch groups of one or two feet. Besides direct edges at singleton feet, a branch group has a nonempty connected open part W disjoint from all bare paths and H, with all its specified ordinary incidences there, incidences to its own feet and to H. Every interior site has degree at least three using precisely these edges. At a two-foot group require exactly one edge from each foot into W, and at least **two label edges** from W to H (the true label sites may coincide). The open parts of distinct groups are disjoint and no supplied branch uses another foot or bare path internally.

For every group fold just its H ends to a fresh apex z, retaining its foot or feet but omitting bare-path edges. A repeated edge or a dyadic gives a true different-label power opening, as in Pass 531; at a two-foot group both feet are leaves in this comparison, so no opening visits either. At a singleton one may use its own base, but distinct groups still give disjoint open interiors. For any T>=C_0B the low failure witnesses (length <=T) cost at most 2h(1+floor(log2 T)) groups by fixed-power projection. Select all higher failure witnesses into a separate actual H-to-H bank. Unit-weight payment (8) applies to them as well, giving <=C(h+B u_0/T) further failed groups, where u_0 counts short members of the fixed original optimum wholly in their touched components off H.

On each successful group obtain actual power service as follows.

* A direct edge has price one. For a nonunit singleton merge its foot with z. A duplicate at the merged site already gives a two-edge foot-to-z path. Otherwise the merged degree is at least two (the two distinct terminals were both incident), and every interior site remains full. The comparison is strictly smaller in order than N, because the successful fold has order at most N and the merger decreases it. Its forced dyadic must open through the two distinct preimages, producing a true power spoke in the successful folded group. Unfold only its last edge to the actual label.
* For a two-foot group with feet a,b and z degree at least two in the successful fold, remove b, which is a leaf, and merge a with z. If their incidences coincide at a neighbor, there is a two-edge spoke already; otherwise the merged site has degree at least three. Only the former neighbor of b can have lost degree, at most one. The same strictly smaller comparison forces a cycle opening from a to z, missing b, of exact power price. Repeat with a and b reversed for a spoke from b. Their interiors may overlap only within this very group, which is allowed by the matching-conflict statement. Unfold each final edge to a real label. Any alleged cycle not opening between the preimages would have existed in the successful fold, which is dyadic-free.

Thus every successful group supplies all of its stations with actual power spokes satisfying k<=2. If f groups failed, at least s-2f stations and g-f groups survive. Apply (2) to the successful group service. Write u_* for the number of short members wholly in the union of the original G-H components touched by either high-price bank (failure openings or routes paired from successful groups). The two banks use the same fixed optimum, so u+u_0<=2u_*; they need not be simultaneously rerouted. We obtain
\[
       \boxed{\displaystyle
        s+g\le t+C\left[T(r+h\log(2T))+\frac{B u_*}{T}\right].} \tag{9}
\]
No station need be consecutive to another served foot, and no successful global fold is assumed. In particular this closes the growing dense-service branch when all but o(t) stations are covered by these private one- or two-foot components, t is comparable to the total order, and h+r=o(t). This is an actual extraction condition rather than merely a hypothesis that arbitrary adjustable prices happen to include powers.

For clarity about the remaining two-foot case: if there is just one H incidence and one incidence at each of the two feet, merging all three distinct leaf ends to one fresh site either creates a two-edge duplicate opening or gives a smaller graph with full degree-three merged site and all interior degrees at least three. Its forced dyadic opens between some two of the three original ends. Therefore such a three-port component offers either a true power spoke at one of its feet or a true power ear between both feet. It need not give a spoke at **each**. A collection of these latter weak groups has not been included for free in (9). Different components offer private ears, which can be separated into their own structural test. In particular a power ear between two occupied rail starts is not a H-spoke in the image argument. This isolates the precise three-port obstruction to extending this extraction further.

## 6. Consequences and the application to unused-side power service

The choice of T in (4) is a direct rearrangement: Delta<=t, so log(2T)<=log(2t) at the stated choice. Choose its positive proportionality constant sufficiently small so the term involving P(r+h log(2P)) is at most Delta/2, and require Delta large enough to ensure T>=C_0B. The remaining term implies u>=c Delta T/B. In (5), Delta=s+g-t with rho=0 and h charged only additively; the same argument uses denominator r instead of r+h log(2t). These conclusions use the bank associated with that chosen threshold.

In the exact and narrow-decoration arguments the power service provides one spoke at every or nearly every internal site of the selected passage. Its only possible overlaps off the apex lie in matched pairs at the two poles of a single unused side. It explicitly avoids the other pole on each served route. That is the k=2 condition here; no far pole has to be reclassified as a label. The one real apex is the destination of every such spoke. Remove the two bare terminals from the rail and place them together with the apex in H to protect possible deficiencies. The spokes avoid the bare rail internally and miss those terminals. Take the actual decorated comparison itself as G and any fixed maximum packing in G-X as above. The near-total service gives s+g-t>=ct for an absolute positive c. Applying (5) to this comparison with r=1 forces Omega(t²/B(ell)) distinct short members at every fixed ell, in the components of G-H touched by a bank of Omega(t) actual long routes. This is a short-cycle packing bill, not merely a count of physical vertices, and does not attribute a long unused-side prefix to its last decoration. The exact/narrow theorems separately give information about the individual large decorations; this pass makes an independent demand on one global optimum of the actual comparison.

More generally, if many such successful services unfold into different real labels while retaining private spokes between groups, the shared-label estimate (4) works, and there is no need to check that all unfolded arms share an apex. For rho=0, a service ratio exceeding k/(k+1) by a fixed amount and r+h=o(t) excludes that bank from occupying a positive fraction of the entire order of a growing candidate. This is a substantially weaker extraction requirement than a fully armed consecutive path system. It still does **not** assert that arbitrary large counterexamples admit the requisite actual power service, or that actual adjustable arms always contain a power. The latter would be a change from a true menu to an unlicensed offset.

Controls independently test the collision identities, integer image graphs including triangle and bounded-span four-cycle exclusions, explicit rank-positive fixtures outside the span hypothesis, and the greedy deletion/projection accounting. No synthetic control is claimed to be a one-defect counterexample. The comparison and pricing dependencies remain written, not mechanically verified end to end.
