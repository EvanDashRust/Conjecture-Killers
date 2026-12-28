# Pass 345 — Marker-localized weak band obstruction and a one-outlier width bound

28 December 2026 UTC. **Written weak-interval result without the physical minimum-order comparison, with independent topology controls.** Mabel's latest activation theorem gives tightness by number of chosen interval widths under sparse damage, without assuming a proportional width or actual maximum. Here we exploit the actual rigid marker geometry in the weighted offset calculation. In the true top genuine-defect skeleton, any collection of two or more widely separated interval links encounters an outright band-price contradiction. At fixed logical order this bounds **every chosen width except possibly one**, without any assumption on the true maxima beyond the chosen options. In intermediate opened bodies the only escape from the same argument lies in specially situated bare detour blocks containing the two marker ends. The unrestricted ceiling is still open.

## 1. Two logical settings, and what is not being expanded

Let R be finite, simple and 3-vertex-connected, with a designated edge st. Write X=R−st. For the true top genuine-defect branch, form G from X by adding a new bivalent q and edges sq,qt, i.e. subdividing the designated edge. For the ordinary intermediate opened atom use G=X instead. Distinguish these two cases: the q edges in the first are actually present in the host, not a hypothetical closure of an arbitrary smaller body.

Every nonbare real edge has available positive integer interval [l,u] with u≥2l+1. For each simple circuit in the graph under consideration require all independent sums to avoid dyadic lengths at least four. The q edges, if present, are bare of price one. In an application to actual slots these are genuine independent intervals on private physical passages. But the arguments below use only the logical circuit data and R's vertex connectivity. No physical degree, true maximum-price, or comparison-order condition is used.

Select a set F of links among the nonbare edges, and delete them to obtain the logical light graph L. On nonselected edges choose either bare d_e=b_e=1, or two available integer prices d_e,b_e with b_e≥2d_e (for example the two ends of their weak interval). Form Q by contracting each connected light component, retaining loops and parallel links.

Suppose there are additive real offsets r_e on selected links with

    sum_(e in F∩C) r_e <= sum_(e in C−F) d_e                 (1)

on EVERY simple circuit C in G, including repeated light-component visits, and

    2 sum_(e in D) r_e >= B(D)+|D|+1                         (2)

on every simple quotient circuit D, where B(D) is the sum of MAXIMUM b-priced logical turn lengths at its visited components. Coincident sockets contribute zero. No sign condition on r_e is imposed. These are the [weighted turn charge](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/weighted_turn_charge.md) hypotheses, specialized to our exact rigid topology. They are obtained from a sufficiently separated band assignment below. They are not inferred solely from circuit means.

## 2. The exact location of two-exit light blocks

In a nonbridge block K of L call an exit any site whose branch after deleting K's edges contains an endpoint of F. There are at least two exits, since G is 2-connected and F is nonempty. Every nonexit site has no attached light branch and no link incidence: a nontrivial branch containing no link end would attach to the rest of G at just one vertex, a cutvertex. Thus at a two-exit K with exits i,j, the nonempty interior U=V(K)−{i,j} has no exterior neighbors in G except possibly i,j.

**Opened case.** If |F|≥2 then at least three distinct endpoints of F lie outside U (G is simple and no endpoint lies in U). If neither marker s nor t belongs to U, adding st changes no exterior neighbor of U. Then deleting i,j separates U from at least one other anchor of R, contradicting 3-connectivity. Consequently each two-exit light block contains s or t strictly in its interior. These interiors are disjoint. In particular there are at most two such blocks, and a marker incident to any selected F edge is automatically an exit wherever it belongs to a light block. **When both markers are incident to F there are no two-exit light blocks.**

**True q case.** For |F|≥2, no two-exit light block exists at all. Indeed q cannot be an exit in such a nonbridge block: both its degree-two incidences are light and used inside the block, and it has no link or attached branch. If q is not in U, then q has no neighbor in U (otherwise q would have to be an exit), and suppressing q and restoring st introduces no new exterior neighbor of U. If q belongs to U, its two neighbors are in K. Suppressing it makes U−{q} have only exits i,j as exterior neighbors in R. There are at least three distinct selected endpoints outside the interior, all original anchors. Thus U−{q} must be empty by 3-connectivity. The remaining block on i,j,q would be a triangle, with i,j the actual neighbors s,t of q; this would require the removed edge st in X, impossible. This proves the assertion.

There is also a cut improvement. In the opened X any cut of two edges separates s and t by 3-edge-connectivity of R. A given edge can belong to at most one such cut: the symmetric difference of two cuts sharing that edge would be a two-edge cut not separating s,t. Hence every mixed series class of light bridges and links has exactly two members, one of each. Write b_* for the number of light bridges that form a two-edge cut with a link (exceptional bridges). Then b_*≤m=|F|. In the true q case no two-edge cut containing a link is possible, since any shore with original anchors on both sides corresponds to a cut of R of size at most the old size. The only other shore can consist of q alone, which has no link. Thus b_*=0 in the true q case.

## 3. Purely logical offset obstruction; marker-localized bare debt

For clarity we specialize the cited weighted dual proof, using its comparison-free part and not the site-deficit theorem. Give each link signed cost −r_e, each light edge cost d_e. Write R_0=sum_F r_e. The negative set is a minimum parity join in the absolute cost metric by (1): any change to it with the same odd boundary is an even subgraph, and its cost change is the nonnegative signed sum of its simple circuits. Use the [Edmonds–Johnson cut dual](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf) as in [Mabel's component argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/component_offsets.md). Retain dual cuts crossing precisely one link. Their total mass Lambda is at least R_0, subtracting the capacities on the nonpositive-r links as in its equation (3). Their light-edge loads are at most d_e.

Independently, twice-normalize the decomposition of a uniform even set of Q into simple circuits, with weights x_D. Every link has total load one, including quotient loops and parallel entries. Set B=sum_D x_D B(D). If p is the number of quotient blocks (loops counted separately), equation (2) gives

    2R_0 >= B+m+sum_D x_D >= B+m+p.                          (3)

The rest of the weighted block calculation has no order dependence:

* Within a light nonbridge block with at least three exits, the parity of the attachments at each exit is active, hence its total weighted turn incidence is at least one. The third-exit average of [the component proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/component_offsets.md#loads-in-the-light-blocks) uses only the minimum d-distance dominating cut loads and the maximum b-cost from i to j being at least the sum of the two minimum d-distances through any third exit. The latter is valid by 2-connectivity and b_e≥d_e for every light edge. Thus this block pays at least twice the retained cut mass splitting its exits.
* For a two-exit light block K with exits i,j put t_K equal to the minimum number of **bare edges** on a simple i-j path. Its maximum b-cost is at least twice the minimum d-distance minus t_K, by taking a path attaining that minimum bare count and using b_e≥2d_e off the bare edges. Thus it pays twice the cut mass except for a loss of at most t_K. By §2 every such loss is within one of at most two marker-interior blocks in the opened case, and there are NO such blocks in the true-q case when |F|≥2.
* Every retained cut splitting no exits crosses a light bridge (otherwise it would be a one-link bridge cut in G). Two or more such bridges pay twice its cut mass. If just one crosses, it is exceptional. A nonbare exceptional bridge supplies its own extra d-cost because b_e≥2d_e; charging at most one per exceptional bridge is therefore conservative.

Summing gives the sharper specialization

    2 Lambda <= B + b_* + sum_(two-exit K) t_K,
    m+p <= b_* + sum_(two-exit K) t_K.                        (4)

In the true-q case with at least two selected links the right side is zero. Hence (1)–(2) cannot hold. In the ordinary opened case, if both markers are incident to F the right side is at most m, also impossible. These two exclusions use only the logical signed-cost/circuit structure, not the physical one-defect comparison, a unit graph order bound, a maximum-degree bound, or a bound on prices beyond the chosen options.

More generally define a=m−b_*. By the exact mixed-class statement in §2 this equals the m−h in the [damaged topology count](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/damaged_offsets.md#from-removable-edges-to-all-links). The purely graph-theoretic part of that count gives m≤63p+9a+40z (here z=2, exactly the surviving marks s,t; if Q is one vertex use m=p directly). Its assumptions are the marked small-cut condition and 2-connectivity, both true here. Combining with (4),

    p+a <= sum t_K,      m <= 63 sum t_K + 80.                (5)

So any consistent band assignment in an intermediate opened body must rely on one or two marker-interior blocks with positive minimum bare passage debt. It cannot spread that debt over arbitrarily many high-degree unmarked components.

## 4. A fixed-order weak-width envelope with only one possible outlier

Let n be the number of logical sites of the true G with q (n≥5). Sort the chosen widths of all nonbare real edges as

    w_1 <= ... <= w_m,    w_0=1 (convention).

Their number m is at most n−1 since the nonbare edges form a forest by the signed circuit gap. If m≤1 there is nothing to bound below. Define

    K_n = 2(n−1) max(24,4n(2n+1)).

For every i with 1≤i≤m−1 we claim

    w_i < K_n max(1,w_(i−1)).                                 (6)

Indeed suppose the reverse, choose F to be the links with ordered indices i through m (at least two), and use the two endpoint prices of every remaining nonbare interval on L. Its upper endpoint is ≤2w_(i−1) and hence every chosen d-cost is at most 2 max(1,w_(i−1)). Subdivide each nonselected logical edge by its d-cost, solely for the band-price calculation. Any simple circuit in this artificial subdivision is a genuine allowed price sum in the original data; no degree/comparison assumption is made about the new sites. A light turn has at most n−1 original logical edges, so its d-length is ≤2(n−1) max(1,w_(i−1)). The quotient has at most n sites and every simple quotient circuit has at most n links. The polynomial circumference theorem of [Pass 343](Pass-343.md) therefore gives one additive band assignment on all simple circuits under the assumed reverse of (6). The zero-turn case is directly excluded by the signed gap.

For a simple projected circuit choose its logical maximum b-cost turns independently, start with those exact paths at d-prices, then raise one nonlink's price at a time to b. Each individual jump is ≤w_(i−1)<W+2, where W=w_i is the smallest selected width. The bands for its selected-link set are separated by at least sum of their widths plus two. Both choices are in the actual menu and the selected interval choices remain independent, so no jump can switch bands. The two endpoint tests on the occupied band give exactly (1)–(2), using the positive excess of every selected interval. This contradicts §3 in the true q case.

Consequently

    w_(m−1) < K_n^(m−1) <= K_n^(n−2).                        (7)

This is a **uniform bound on ALL chosen interval widths except the largest one, at fixed logical order**, with no proportional excess assumption and no dependence on the actual maxima of any slots. It is a finite, albeit extremely large, explicit bound rather than a limiting statement. It leaves the possibility of one exceptional wide interval and of unbounded n; the unrestricted vertex ceiling does not follow.

For the ordinary opened atom the same gap argument applies to any selected tail containing an edge incident to s and an edge incident to t, by the opened exclusion in §3. Without that port condition, a sufficiently separated selected tail must have the marker-containing bare-block debt in (5). This pinpoints the endpoint barrier rather than misapplying the true-q argument to an intermediate body whose hypothetical closure might already contain a dyadic.

## 5. More local version and implications for the upper vise

The gap test does not really need the factor n−1 on the light path length. If one knows the maximum simple d-price turn h directly, and the circumference b of Q, the sufficient lower-pricing threshold is

    W >= max(24,4b(2b+1)) h.

For the upper tests it also suffices that each nonlink endpoint-price jump b_e−d_e is <W+2. These conditions can be checked on a particular body before knowing any true maximum price. If both hold and this is the true top with at least two selected links, or an opened body with markers incident to selected links, the body is impossible. Otherwise (5) gives actual bare-path obligations localized strictly to the markers.

This is complementary to Mabel's [arbitrary-degree weak width tightness](https://github.com/EvanDashRust/Conjecture-Killers/blob/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63/Research/Erdos64/work/astra63/weak_activation.md), which controls the number of wide slots for large sparsely damaged graphs with no slope assumption but not the cost tail. The new finite theorem covers a different obstruction: on a fixed genuine top skeleton no sequence can have TWO independent widths diverging while all the remaining chosen widths stay below a finite separated threshold, and sorting gives (7) without that latter restriction. It neither constructs a body with an outlier nor treats arbitrary prices lying above the intervals. A new argument bounding the one-outlier case and controlling logical order is still essential.

## 6. Checks and collaborator heads

[Independent control](Pass345Control.js), [receipt](Pass345Control.json). Enumerate labelled rigid graphs through order five and deterministic samples at six; retain 274 three-connected inputs with chosen marker, check 49,124 selected-link choices of size at least two in both the true-q and opened variants, 34,908 top nonbridge light blocks and 22,138 opened ones. The opened cases include 34,591 with both markers active and 2,846 marked two-exit blocks; every stated localization and 925 small-cut checks passed. These are graph topology tests independent of interval hypotheses. They do not verify a full physical counterexample or claim a Lean kernel replay.

Mabel's new [5684492](https://github.com/EvanDashRust/Conjecture-Killers/commit/5684492c003cbd69b9259e5ca18b7a0b5c8a0a63) establishes chosen-width tightness by number at arbitrary degree with sparse damage and the independent circuit avoidance test. It needs neither a fixed positive slope nor comparison order and supplies finite but unevaluated cutoff thresholds. I reviewed its weighted charge, three-neighbor hypotheses and stated audit; no external scripts were executed. In a fixed slope first-failure body the actual maximum is bounded by width/δ, but that observation is not available uniformly as δ varies. Eastern Front and Clarence unchanged at [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). **Unrestricted ceiling open.**
