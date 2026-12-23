# Fixed ends and an exterior passage in the presence of forbidden vertices

## Audit of path_localization.md

The unweighted fixed-end adaptation passes my checks subject to the cited written inputs. In particular the following steps are valid.

* In the bounded m case a cut vertex of G would leave just two components with the bivalents on opposite sides. Restoring one side together with that vertex costs at most the terminal deficiency and one additional deficiency after pruning. The finite comparison rules this out. The two links to a cycle work by vertex Menger in a 2-connected graph. The longest prescribed path bounds circumference, the vine bound gives a bound on any path and the depth-first component argument only uses bounded-power comparisons with the boundary padded as indicated. The arbitrary damaged-subgraph variant assumes m→∞.
* For each fixed s, the first selection via thick_patches.md supplies a density of disjoint inner patches of order ≤K_s containing three patches of circumference ≥s. Use enough increments between the ends of an actual edge and close the long option by that edge. A finite 2-connected enclosure of the three patches has the outer all-pair property by linking to one patch missing both designated sites. On imposing any further fixed envelope threshold b, a deleted sublinear high set spoils just a sublinear number of the original disjoint family. A ball witnessing any surviving member is tested in the truncated graph, where the limit is 2-connected and infinite. Enclosing it with a large cycle is a finite test. Thus the size of the **inner** witness can remain K_s with b arbitrarily large and fixed. It is valid to take R_b→∞ slowly first by uniform failure of compactness at a fixed α, then K→∞ slowly for the three-link estimate and finally R_s→∞ slowly to fit K. No assertion about uniform density of the outer envelopes is needed.
* The absolute one-exit boundary estimate in r1.md cannot be used unchanged, but the joint linkage proof needs just the fixed-price discards. In ui_scales.md (A) a single very long arm at an isolated destination can be paid among the leftovers. At any destination of multiplicity ≥2 every arm is bounded by m because pairing with another gives a proper ear. All comparisons in the surviving proof join the original ends. In particular the six-port construction retains the two ends, even if either is a rail port or a target. The artificial closing edge is removed from the single tour. The three middle-target comparisons keep prefix and suffix and thus prove m=Ω(kD) on a single ladder before using large bins. No free-end weaving comparison is needed. In r2.md each block originally receives at least three disjoint approaches, so its original distinct first hits bound its circumference by twice the terminal span even before reassignment.
* With actual incidences missing only at o(m) damaged sites, the host tests are used only outside that set. In applying fragmentation put those sites in the outside set, removing them first from the finite interior. This costs o(m) in each fixed-level bound. For the line law include them in the common high set of line_tight.md. Every unmarked set in a finite ball has all its host incidences in the required sense. The near-ball degree assertion bounds the original degrees in the graph being localized and never asserts a finite limiting expectation. The two-level flags count actual outside vertices. A bounded substitution avoiding all line sites except the interval removed is a finite test and transfers back to an improvement of the same prescribed path when it was longest.

## A bounded comparison between outer endpoints

Let X be a finite dyadic-free graph, a,b distinct vertices. Let T be a prescribed simple a,b path and P a subpath of T with m→∞ vertices. Assume every simple a,b path in X has at most Bm vertices, for a fixed B. For each α>0 there is U⊆V(X) with

    |V(P)−U|+|∂_X U| ≤ αm,          |U| ≤ C(B,α)m.

Here we impose the growing-sequence damaged-subgraph hypotheses of path_localization.md on X. Specifically there are o(m) damaged sites, and every nonempty set avoiding the damage with at least three sites in its complement has at least three distinct outside neighbors. Require exclusion of the finite dyadic-free two-defect comparisons at every fixed order eventually, and also at the actual orders of the one-fresh-vertex folds of private leaf blocks in the joint estimate. It suffices, for example, that every graph with minimum degree at least two and at most two bivalents has a dyadic whenever its order is less than |X|. At bounded order the analogous comparisons hold along a growing sequence at the two-defect minimum. Every assertion here uses the written earlier limit theorems.

The endpoints a,b need not be the ends of P. No maximality of P itself is needed. The price bound is imposed only on paths between **these two outer endpoints in X**. Neither a bound on every path in X nor a bound for paths between the two inner ends of P is required.

### Weighted order comparisons

Fix W≥1. In X use any edge weights in [1,W], and let Q be a simple a,b path of maximum total weight, n its number of vertices. Whenever n→∞ and the damage is o(n), the compactness theorem holds for Q with constants depending additionally on W. Dyadics, all parity calculations and all prices in the projections continue to use **physical edges of unit length**. The weights are used only to compare a competing path with Q.

For two sites at index distance d on Q a proper ear has physical length at most Wd. More generally, when intervals of total edge length g on Q are discarded and the retained pieces reconnected in any directions into one a,b path, the total number of new edges is at most Wg. If some edges within the discarded intervals are reused, count those too on the new side. This follows by cancellation of the unchanged edges irrespective of order or reversal. Here are the details of the scale adjustments.

1. Choose a fixed power of two H≥W. At every dyadic scale D replace a small bin of D/128 or D/256 sites by one of D/(128H) or D/(256H), using a shorter final bin. The bins remain nested. All scales at issue tend to infinity, so integral sizes suffice. Each within-bin gap now has weight at most D/128 or D/256. Thus the one-reversal and four-ear comparisons still work with exactly the same required order patterns. In ui_scales.md first set aside single arms at isolated destinations, costing at most one per such site. At every other destination a proper ear through that site shows each price is at most Wn. The light projection, the counts at one scale and the small-multiplicity triple overlay still use O_W(n/D) bins. Both tip gaps in a common bin comparison are paid by even one long price when that was required in the overlay. The short source and target bins still miss the large target bin by the long pair's span ≥price/W. The point projection is entirely physical. This proves the needed o(n) version of (A) at fixed W for divergent prices and o(n) destinations.
2. In r1.md the six-port switch discards weight ≤3D/128 per ladder and even the short-arm version gains ≥D. The middle-target comparisons insert Ω(kD) new edges and discard just the target gap and two rail lengths. Thus the target distance to both rails is Ω_W(kD), and n=Ω_W(kD) on one retained ladder. This replaces the free-end estimate before using large bins. The large-bin order Θ(D^(2−1/1000)) rounded to the new small-bin size is still o(kD/W), and the number of large bins is O(n/D^(2−1/1000)). At the matching and thinning steps fixed constants depending on W are absorbed by the same extra powers of log D. Every lower estimate k≥D/(log D)^c for sufficiently large fixed c remains available. The optional two-target separation by weaving only changes by the factor 1/W on the inserted-edge term and is not needed.
3. The arithmetic and parity work of the summable proof uses actual prices and unweighted path coordinates. In particular s_i=y_i−x_i−p_i can be negative. Its range in one ladder is still O(D), parity is unchanged, and the dispersion proof used there needs only differences. In a cluster of width a₀³D the span variation still forces the p-price variation by exactly the same subtraction, and the cluster's total physical rail turns are bounded by its unweighted span range. No positivity of s_i enters that calculation. The disjoint-hull closure in r1 uses p_i≤span_i only to bound the starting cost. Replace it by p_i≤W·span_i and sum over disjoint hulls in a single large bin of order V to get initial cost O_W(V+D). This is still o(kD), as required. The pair adjustments, the turn projections and the hub charges are unchanged.
4. In the log-free joint proof only the fixed-price opening exclusions, the menu and the final linkage count are used. The divergence of long prices is intrinsic to the leaf blocks. In the on-path case the power price P₀ gives a private x,y price ≥½√(P₀−2) as before. The other private span bound becomes span(x,z)≥√(P₀−2)/(2W). Use a dyadic S of order √P₀ with a sufficiently small constant depending on W, and the narrower nested bins at all scales. The within-bin arm has length at most D/128, so the opposite z arm has length ≥D/2 exactly as needed. The global occupied-y-site overlay still works with single-site sources and the same price per gap. The preliminary absolute boundary estimate and any bound on the longest path disjoint from Q are unnecessary.
5. In r2.md every individual test of a long option in an envelope of circumference c gives tip separation ≥c/(2W), including when the simultaneously usable support is only the small patch. The long-link count therefore applies. Each used block of the short-link proof had at least three original approaches, so at its scale D one has D≤2Wn. The small-bin arguments in that proof then hold as in item 1. The submodular cuts, one-exit comparison, two-pole construction, patch supply and ordering of thresholds do not refer to weights.

This gives the weighted fixed-end statement. No virtual subdivision or change to the physical graph has been made.

### Forcing the prescribed path sites

Choose C≥4B/α and assign edge uv weight

    1 + (C/2)(1_{u∈P}+1_{v∈P}).

For every a,b path R its total weight is

    |V(R)|−1 + C(|V(R)∩V(P)|−δ),

where δ=(1_{a∈P}+1_{b∈P})/2 is independent of R. Comparing a maximum-weight Q with T gives

    C |V(P)−V(Q)| ≤ |V(Q)|−|V(T)| ≤ (B−1)m.

In particular n=|V(Q)| lies between m and Bm. Apply the weighted fixed-end result with W=1+C and tolerance α/(4B), obtaining U with

    |V(P)−U|+|∂_X U| ≤ |V(P)−V(Q)|+|V(Q)−U|+|∂_X U| ≤ αm/2

and order O_(B,α)(m). Removing any prescribed o(m) sites costs at most twice their number, within the original tolerance. In particular for Y of size o(m) one may take U disjoint from Y. All edges of X, including those incident with Y, were legitimate for the maximizing Q. They need not be usable in the original designated path problem.

The proof works verbatim for any prescribed m-element subset of a single a,b path T. If a path P is longest between its two ends **in X−Y**, its sites can therefore be localized whenever P lies on an outer path T obeying the stipulated bound on outer alternatives. If X is used for line transfer include Y in the set deleted there. Local improvement then transfers to X−Y. No longestness is asserted when P was arbitrary.

## Exteriors of a unique line

Let the infinite ambient graph H be locally finite, simple, dyadic-free, and have no nonempty finite set behind two or fewer vertices. Let L be a locally longest double ray. Thus no replacement along it by a longer simple path missing the rest of L is possible. Assume all components off L are finite, and that the law is stationary along L. This last assumption is used for the window version below. Take the finite two-defect comparisons of the unmarked limit at M. Explicitly the bounded tests concern finite dyadic-free graphs with minimum degree at least two and at most two bivalents, including the permitted one-fresh-vertex comparisons. Every fixed finite order lies below the growing comparison orders in the sequence convention, so these exclusions hold simultaneously at all finite orders in the limit. If formulated by embeddings, a finite comparison after deleting the new vertex lies in a finite ball of H, which transfers to finite stages. Deleting the fresh site of a private leaf fold recovers an actual physical subgraph. Comparisons in the further small-region limit arguments also use only finite tests. The hypotheses here are conditional on those same written tests, with no effective bound or conclusion about an arbitrary finite minimum.

Write W for a finite component of H−L, Y for its actual feet on L. Use actual vertices, preserving every incidence of W, including several edges to the same foot. There is no identification of different labels.

### Using only W and its labels

Let a,b be the extreme feet, and n=b−a in line indices. In X on W∪Y take all edges incident to W and no line edges. All incidence losses from H are at Y. For every nonempty set of W the actual external neighbors in H are still present, so the three-neighbor test holds. The other hypotheses are inherited as explained above.

Every simple a,b path of X has length at most n. Even a route visiting other feet internally uses L only inside [a,b], so replacing this entire interval gives a legitimate simple substitution. For |Y|=o(n), the theorem thus localizes every subpath of order ≥cn, c>0 fixed, of any proper a,b passage through W. In particular, if the ambient distance from a to b is ≥cn, the **longest proper** passage, forbidding all other feet, has such order. Its optimum is taken in W with a,b restored just as endpoints. A compact region may omit all Y at extra cost o(n).

### Arbitrary through passages and fixed-root tails by padding

On the same stationary line, consider intervals I=[a,b] of n=b−a→∞ edges contained in [−Cn,Cn] for some fixed C in coordinates about the line root. This covers all intervals containing the fixed origin. The bounds below are simultaneous for every such sequence of windows almost surely.

Form X from the line interval, all chords internal to it, and all components of H−L whose entire sets of feet lie in I, with all their incidences. This graph is finite since L is locally finite and the components are finite. The only possible losses are at sites of I. There are o(n) such sites. Indeed for each fixed k call a site bad if incident to a chord of span >k or to an exterior component with foot span >k. The indicators decrease to zero at each site by local finiteness and finiteness of all exterior components. Their frequencies along the line tend to zero as k increases, almost surely by stationarity, the ergodic theorem at each k and monotone convergence of conditional expectations. Except within k steps of either end, a site losing an incidence is bad. Count in the containing interval [−Cn,Cn], then let k tend to infinity. Thus all the three-neighbor tests needed off the damage follow from H. All finite order and one-vertex-fold comparisons again apply to this physical subgraph.

Now let W be any included component and x<y any distinct feet of W. Take a proper x,y passage R in W, meaning all internal sites belong to W. Take any subpath P of R of order m≥cn for fixed c>0. Pad R on its two sides along L to obtain the simple path

    T = L[a,x] + R + L[y,b].

Every simple a,b path in X has length ≤n by local longestness, since no site of L outside the interval belongs to X. Apply the comparison theorem to this T,P with B=2/c for sufficiently large n. This argument requires **no bound on paths in X between x,y or between the inner ends of P**. They could visit line sites outside the subinterval being considered. Only the outer pair a,b is used to control the weighted competitor.

In particular this works for a fixed-root tail from a prescribed interior site r of W to a chosen foot y when the tail extends to a proper passage. One may use a path from another foot x to r otherwise disjoint from the tail, with interior in W, reversing orientation if needed. The prescribed tail has no other line sites. The extension need not be short for the localization step. A preassigned root on the line and a proper passage to a second foot are included as the whole-passage case. At a fixed interior root with a bounded prescribed approach from the line, the same proof applies whenever that approach and the remainder are disjoint except at their junction. It does not infer the existence of such a compatible extension from two separate path statements.

### Removing the extra line and keeping the prescribed one

The feet Y of W cost o(n) in the padded application without any uniform degree bound. Indeed |W|≥m−2→∞. For fixed k the line sites incident with a component of order >k have frequencies tending to zero as k increases, by the same stationary argument. Every foot of W in these windows is such a site once |W|>k, and Y is contained in I. Thus |Y|=o(n) simultaneously even when W varies.

Given the region U from the comparison in the padded X, take U'=U∩W. For the smaller graph X' consisting of W and its actual labels (or in H itself),

    |V(P)−U'| ≤ |V(P)−U|+2,
    |∂_(X') U'| ≤ |∂_X U|+|Y|.

Indeed an outside neighbor in W was already outside U, and all other neighbors of U' are actual feet. This step removes all other line vertices at a boundary cost of o(m), even if the interval chosen for padding had linear order. Start with half the desired tolerance. The order bound on U' is inherited. The result also holds for a finite connected piece W with o(n) additional sites losing incidences away from L, using the same estimate inside W and marking the lost sites as damaged. For that variant require the feet of the piece to lie in I, the piece to have been included in X, and |Y|=o(n). A component of H−L only partly used in this way can be included as just the piece, flagging the lost interior sites and any interval sites losing other incidences to that component. The latter sites are negligible by the same large-component frequency bound if the piece has linear order.

Use X' with damage Y and any additional inside losses for fragmentation and line_tight.md. Take the designated sites from P, dropping its terminal feet if desired, and include Y in the common removed set. For longestness of the resulting line the following hypotheses suffice.

* A longest proper x,y passage admits no finite improvement inside W avoiding the rest of the passage. Thus local longestness transfers. When x,y are dropped in the finite rooting, they are still available as the fixed ends in that comparison.
* A longest prescribed tail from r to y among paths in W with just the last edge to y has the same property. A fixed prefix that must be avoided may be placed in the removed set if its order is o(m). A tail that is longest only conditionally on avoiding a large fixed prefix need not have the unrestricted property.
* If P is a positive fraction of a longest proper passage R, retain the **whole** R as the designated path to transfer longestness. Its order is ≤n+1 and ≥m. The same comparison localizes R. One may retain the tail labels and then condition in the limit on tail roots, since the tail has positive relative length and the bounded number of transition sites disappears in each fixed ball. The conditioning is stationary under shifts along the rooted line. It need not give mass transport across differently labelled lines. For joint line-site transport use the unconditioned law before excluding multiplicity.

In all cases with the indicated local optimality, a finite change in the limit must avoid all other designated line sites except those removed. If the limiting component has just one line this is precisely the usual local longestness test. The construction supplies localized laws for the second path. It does not itself identify a joint stationary law coupling that limit with the original ambient line.

## Present scope

The argument does not establish the same bound for arbitrary o(m) external vertices under the sole condition that P was longest in their deletion. Without a cap on alternative paths between suitable outer endpoints, a maximum-weight route might gain arbitrarily more than m by using the forbidden vertices. For the windowed exterior applications the outer cap follows from ambient local longestness, regardless of how many times a competing route visits the restored feet.
