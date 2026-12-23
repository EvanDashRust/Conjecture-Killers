# A strict geometric margin for many long three-contact groups on a geodesic

The argument under **Removing the weak packing hypothesis** below proves the unrestricted geodesic margin under the old ambient and damage conditions. This first part isolates the on-path geometric lemma. In the argument below all three contacts lead to the geodesic. Neither projection of an opened power between the last two contacts nor exclusion of any particular power price is required. Two different exterior contacts and their physical incidence multiplicities are essential.

## Statement in a usable asymptotic form

Let P be a geodesic of length d tending to infinity. Assume the physical comparisons of site_deficit.md hold on the bounded-boundary pieces used below. There are r records with distinct starts a on P and two other, distinct, sites y,z on P belonging to a label set S. They must differ from their own start but may be starts in other records. Different records have disjoint supports off P. In each record the following data occur.

* U is a weak exception as in geodesic_three_cuts.md with exterior x,y,z, with the prescribed one or two incidences at x and one each at y,z at distinct sites v,w of U. The orders used below must be strictly below the one-defect comparison order. This holds for the indicated weak pieces when the ambient graph has order at most N and d grows.
* x is linked to a by a path of length t, disjoint from U, meeting P just at a and otherwise private as part of the record. This includes x=a. Write c for the circumference of the block W defined below. Assume uniformly c tends to infinity and t=o(c).
* Require |S|=o(d) and that the total number of occupied (farther label, side, geometric price class) triples in the same-side test below be o(d). A sufficient condition is |S| log(2d)=o(d). More generally, batches with O(d D^(-δ)) different labels each and all arm scales at most polynomial in D suffice, over geometrically spaced D with minimum tending to infinity. Repeated labels are allowed.

After discarding o(d) starts let V be the union of the P spans of one allowed choice of a label for each record, to be specified. Then P admits simultaneous replacement routes in the components of V with total length at least
\[
                   2|V| + \Omega(|V|) - o(d).
\]
Here |V| counts real length. We have |V| at least r−o(d). The route through each hull is a simple path between its two extremes meeting no P site outside the hull and using only P and the specified private supports. The routes use only o(d) records in total. In particular if r is a positive fraction of d, the result is a positive linear surplus over doubling the occupied hulls.

If the unused portions of P can simultaneously be doubled up to o(d) avoiding these routes, this rules out r of positive density under b≤2d+o(d). That extra hypothesis cannot silently be assumed.

## Physical facts for a weak piece

By the ambient three-neighbor condition each nonempty subset of U has at least three neighbors outside it, among U and x,y,z. If x has one incidence to a site u, put W=G[U]. The three sites u,v,w are distinct in a large U, since deleting a coincident host and the remaining exterior neighbor would separate the rest. W is 2-connected, since after one deletion every component would require at least two surviving contacts, and only three single contacts exist. If x has two incidences put W=G[U]+x including both edges, and put u=x. W−x is connected. After another deletion any component not containing x requires both y and z, so if a separation remains, the complementary U sites have at most the deleted vertex and x as outside neighbors. There is a complementary U site since x had two distinct neighbors. This proves 2-connectivity. All sites of W except u,v,w have degree at least three, and each of the three has degree at least two. In the second case this includes v,w even if either also contacts x. Circumference tends to infinity if the longest path length of U does, by the elementary bypass bound in vine_triples.md.

Use R=max(|a−y|,|a−z|) and the physical P coordinates. Each a-to-label long price is at least c/2 by disjoint approaches from the two distinct W contacts to a longest cycle. Each price is also at least twice its own span minus O(1+t) by site_deficit.md on W with the corresponding two contacts and geodesicity. All these choices stay off P internally. Write T=t+2. Additive O(T) terms below are negligible relative to c. If R<c/8 the farther label gives a price at least 2R+c/4. Henceforth R≥c/8, so T=o(R). Every R tends to infinity after discarding o(d) starts, since bounded R places a within bounded distance of S on P.

If y<a<z, take a cycle in W through v,w. Each of its arcs has length at least z−y−2. If u can approach the cycle at a first hit different from v,w, use that approach and the two ways from the hit to one of v,w through the other, in separate choices. The sum of these lengths is at least 3(z−y−2), by adding the arc with the hit once and the other arc twice. Otherwise u lies off the cycle and has two first-hit approaches, at v and w, by 2-connectivity. Each can use an arc onward to the other contact in separate choices. The two approaches alone sum to at least z−y−2T by geodesicity (including the cost of the link and incidences would yield that bound with no error). Thus again some a-to-label price exceeds twice its own span by at least (z−y)/2−O(T). The physical y,z are outside the cycle, so using their U hosts internally in an alternative is allowed.

For the remaining same-side case orient the line so a<z<y, with v the host for y after relabeling. If z−a<R/4, then a-to-z alone has price at least R−O(T) via the circumference bound. Indeed a cycle through u,v has both arcs of length at least R−T. This gives the same type of positive surplus at a single label. In the last case z−a≥R/4. Use also that a proper y,z passage avoiding x has price at least
\[
                     (y-a)+(z-a)-O(T).
\]
To prove it take a U site h adjacent to x. Every U site has two paths to y,z disjoint except at the start and avoiding x, by Menger. A one-site obstruction would trap a set of U behind that site and x. This includes deletion of either y or z. Use these two paths at h and geodesicity, since h is within t+1 of a in G. Thus this proper passage does not need the private link at all.

## Preparing alternatives on the same side

Call the single-label surplus cases rich, assign them the displayed label at which the stated surplus is available. Each such assigned ear has length at least twice its span plus one tenth its span for large enough d. For all other records name y the farther label and z the nearer one. In either orientation they obey
\[
    R=|a-y|,\qquad R/4\le |a-z|<R.
\]
Assign y, so the basic ear spanning R has price at least 2R−o(R). For each fixed y and side, group these latter records by R in geometric classes of ratio 1.01. Apart from the two innermost starts in each nonempty class, each a can also call on either of the next two inward starts a' of that class, each with a'-to-y price at least 1.97R and 0<|a−a'|≤R/100. Partners are selected from the original records, before deleting the exceptions, with no need that a partner itself be retained. Two partner candidates are retained to avoid an endpoint coincidence. By hypothesis only o(d) starts are discarded. The batches assertion uses the summability of D^(-δ) log(2D) on geometrically spaced scales. For all records, discard also any start at bounded distance from any label of S, with that threshold tending to infinity sufficiently slowly. This costs o(d) starts and makes all selected spans tend to infinity.

## Augmenting an arbitrary interval chain

Take a minimum-cardinality subcover of each real union component of the assigned intervals, as in geodesic_interval_cover.md. In order the selected intervals have strictly increasing left and right endpoints. Only consecutive intervals meet, including point contacts. Use the basic ears in order with a reversed P segment for each adjacent overlap. The baseline price over V is at least
\[
 2|V|+3\sum o_i + \tfrac1{10}\sum_{\rm rich} l_i - o(d)
\]
where o is overlap length and l selected span. Indeed the basic prices sum to twice the sum of the spans plus the rich bonus minus o(d) by multiplicity at most two. Reverse segments add another copy of the overlaps. The number of selected intervals is o(d) by the lower bound tending to infinity on each span. The union has length at least the number of surviving marks minus the number of components.

A selected ordinary interval automatically has an overlap contribution of comparable size if one neighboring overlap has length at least R/100. Charge those intervals to the overlaps, each overlap used at most twice. Consider all remaining ordinary intervals. In their own direction write them [a,y], with internal z between a+R/4 and y. The basic local operation goes from e to f, where e is the preceding exit and f the subsequent entrance in this oriented chain, using e=a or f=y if the neighbor is absent. In particular
\[
         a\le e<a+R/100,\qquad y-R/100<f\le y.
\]
The basic operation follows P backwards e to a, the ear a to y, then P backwards y to f. No external part of the baseline path uses any other site of [a,y]. We may change this operation using the partner at a' from the same far label.

Choose the partner with a' different from e. The partner is never itself a selected record in the baseline. Its own interval [a',y] was either discarded or strictly contained in the selected [a,y]. Supports of different partners are distinct since at most one selected record for any fixed assigned y and side can occur in the minimum subcover and each partner has only one such label and side. In particular partner links do not interact with basic ears of other selected records, even if a' is a P site used along an overlap, since we replace the whole operation.

* If z<f and e<a', go e to a by P, take the a,z ear, go backwards along P from z to a', take the partner a',y ear, and go backwards from y to f.
* If z<f and e>a', go e to z forwards by P, take the z,a ear, go forwards by P from a to a', take the partner a',y ear, and go backwards from y to f.
* If z≥f, go from e to a' along P in either direction, take the partner a',y ear, take the proper y,z passage of the original record avoiding x, and go from z to f along P. This includes z=f.

These are simple paths. The P segments inside one operation are disjoint except for the allowed joins, using a'<z and e<z. The y,z passage in the last case avoids a even when a=x. In the first two cases the two ears alone give at least \(R/2-o(R)+1.97R\). In the third case they give at least \(1.97R+R+R/4-o(R)\). Against the basic lower bound \(2R-o(R)\) and the two incident overlaps of combined length at most R/50, this improves the certified bound by at least R/3. No comparison against a possibly much larger actual basic price is needed.

Choose a nonconsecutive subfamily of eligible intervals with at least half their total length by parity in each chain. Install the improvements. Their closed intervals are disjoint, and all unchanged connectors outside them still work. This proves the claimed positive margin by the three contributions from rich spans, long overlaps and improved intervals. All improvements use only actual simple paths.

## Scope

If outside the occupied hulls one has disjoint bounded-loss sections on the remaining portions of P with total number of seams and losses o(d), using none of the off-P supports selected, site_deficit.md supplies the required residual doubling. One may allow additional forbidden sections of total length o(d). This argument by itself has not derived such sections without localization. It also requires the private access cost t=o(c) or comparable verified lower prices, and its off-P variant below uses a residual loss budget. The result shows that even when both hubs are on P and the folded pair y,z has no dyadic opening there is substantial gain from the original three-contact geometry.

## Off-P labels and the simultaneous choice

Allow either or both labels to be off P. No such label can be inside a private support of any record. Use an off-P one as the assigned hub whenever there is one, applying the preceding hull construction only to the all-on-P records. Assume also that the off-P hubs number o(d) and the occupied hub classes below have total o(d) as before. In particular this is immediate under the per-batch bounds there, since shortest arm prices are polynomially bounded at the indicated generation. No higher-degree limitation at hubs is needed.

Take the remaining records with assigned hubs and starts **outside V**. For each hub take the common coordinate from geodesic_fan_scales.md in the intervals about its starts of radii their shortest arm prices, clipped to the hull of the starts of that hub. Let R denote the distance of a start from that coordinate. Its longest arm price is at least \((2-o(1))R\), since it is at least \(2R-O(t+1)\) by the same site argument and is also at least c/2. Every hub class just used consists of one hub, one side and one geometric radius bin of ratio 1.01 at radii ≥1. Ignore bounded radii tending slowly to infinity and at most one start per occupied class, costing o(d) starts. Every remaining start has an inward partner **outside V** in that same hub class, allowing the discarded innermost start as a partner. The corresponding interval has length at most R/100.

Select in decreasing R greedily, forbidding repeated hubs or overlapping closed selected intervals. The counting argument of geodesic_fan_scales.md charges at most \(2.04R+1\) remaining starts per selected interval, including its own. To recall, rejected starts at the same hub have coordinate within R of the center. Other rejections due to overlap lie within \(2R/100\) of the selected tip. The two ranges together have length at most \(2.04R\). Denote by r' the number of assigned-hub starts outside V before negligible discards. Hence \(\sum R\ge (r'-o(d))/2.04\).

Join each selected pair through its hub. The resulting price exceeds twice its span by at least \(3.9R\) eventually. Each component of V meeting one of these intervals is swallowed whole, since both new ends are outside V. Drop its entire route. The total length of dropped components is at most \(\sum R/100\); the pressure on these components is therefore small even if there are many failed interactions. All other components and the selected hub ears are simultaneously installable. The two off-P links of a return have different starts and are private outside the hub. Hubs are distinct across the selected returns. The union B of V and the selected return intervals has o(d) components.

For instance the on-P proof gives the bonus \(|V|/200-o(d)\): long overlaps give at least .015 of the sum of spans they pay for, the rich gain is .1 and the improved contribution at least 1/6 on its eligible set. Using the same argument on the components retained after dropping, there is consequently a simultaneous bound on B of
\[
                    2|B|+|V|/200+1.8r'-o(d).
\]
One can fix a route on every original V component before the dropping step and keep this same estimate by choosing the alternating subfamily separately within each component. Every start except o(d) is either in V or among the r' exterior starts. In particular \(|V|+r'\ge r-o(d)\). The conclusion is useful with residual costs. If the complementary P subpaths can simultaneously give twice their total length minus \(1.5r'+o(d)\), one gets a strict positive margin whenever r has positive density. There is **no** need to double every unmatched outside-hub start for free.

# Removing the weak packing hypothesis

**Written deduction.** Under the assumptions of geodesic_dichotomy.md, without q and with no degree bound, there is a fixed positive margin \(b\ge(2+\gamma)d\) for large d. The argument uses geodesic_three_cuts.md with a different treatment of the hanging pieces and geodesic_scales.md on a union of intervals of P. This is an asymptotic written argument, conditional on the cited structural and physical comparisons, not a resolution of #64. The proof below also deals with the residual doubling issue in the first part of this file. No t3_density input is used.

Suppose \(b\le2d+o(d)\). We will localize a subcollection of the P sites and obtain simultaneous strict bonuses precisely where localization would otherwise fail.

## Shortening disjoint approaches

Let T be the terminal core for an interval I in a section F of terminal maximum l. Suppose vertices x in T are linked by disjoint paths within T to distinct sites a of I. Trim the links at I. They can be chosen with the same ends and each of length at most 2l.

Indeed minimize total length. Index a link from a at zero, and suppose its length exceeds 2l. From x return to the first site of I on a terminal path through x, in at most l edges. Before first hitting the initial l-edge portion of its own link this return cannot hit another link or a site of I other than a. Otherwise take its last contact with its own link up through that first foreign hit. The contact has index greater than l. Follow the link to that contact from a, then the return to the other link, then the prefix of the other link to its I site (or stop for a direct hit on I). This is a proper I ear of length greater than l, impossible by trimmability into an end-to-end route. Thus the return hits the initial portion without meeting any other link or any different I site. It and that prefix give a walk of length at most 2l from x to a missing all other links and internally missing I. Erase loops, contradicting minimality. The same argument allows trivial links.

## Splitting with a moving threshold

Use the section setup, split lemma and global labels from geodesic_three_cuts.md. Use nominal scale \(D_j=(d+1)/k^j\), fixed k large with \(\log_k 3<\min(\delta,.02)\). Take
\[
 \rho=.005,\qquad \kappa=.02,\qquad \beta=.04,\qquad \theta=.08.
\]
At scale D discard sections with \(l>D^{1+\rho}\) before the new hanging tests. This still costs \(O(dD^{-\rho})\) P sites. The hanging invariant at D after the tests, in place of the fixed w there, is

* each hanging component has all its vertices within \(D^{1+\kappa}\) of its attachment by paths in the component plus attachment,
* every simple path of that component has length at most \(D^{2+2\kappa}\).

As in that proof all marks are in T. Initial trimming and the gap lengths are unchanged. In particular the original root section after initial trimming has no hanging components.

At a split use the two bounds \(l\le D^{1+\rho}\), \(B\le D^{1+\beta}\) as before. The distance R in its counting proof is now \(O(D^{1+\kappa})\) by the first invariant. The same interference coloring and replacement show that the B discards cost \(O(dD^{\kappa-\beta})\). Every path inside the parent costs \(O(D^{2+2\kappa})\) by the second invariant and the old core block bound. Here and in the following estimates a factor depending on k between adjacent scales is harmless. The split parameter is \(K=O(D^{.12})\). Thus at this split the bills per parent are
\[
 O(D^{.48}),\quad O(D^{.92}+(1+a)D^{.24}),\quad
 3u+O(D^{.48}+(1+a)D^{.24})
\]
in the old order. Global off-P labels accumulated through scale D cost \(O(dD^{-.52})\), so the total a at a scale is \(O(dD^{-.50})\), by proximity allowing a factor \(O(D^\kappa)\). Global P labels cost \(O(dD^{-.08})\), so the total p costs \(O(dD^{-.06})\). The projection and ordinary charge below thus cost \(O(dD^{-.05})\) per generation including the logarithm in price.

Here are the details of the new tests at a **child** of nominal size D, before going on to split it. First remove every hanging component containing a mark, transferring the mark to the attachment. Remove any hanging component violating either invariant if its attachment is already marked. At every other joint with any violation choose one violating component U. Use exactly the folded test and the direct two-edge test in geodesic_three_cuts.md. If these produce an opening, pay one ordinary mark at its attachment for discarding all violating components there. Only one opening per such joint is needed. Its price is polynomial in D by the previous parent path bound. The projection cost is just as in that proof and is included above. Every remaining selected U gives a weak exception with the three contacts x,y,z of the first part of this note. Here the two labels y,z are outside the child. In that notation
\[
                       c\ \ge\ c_0 D^{1+\kappa}
\]
for an absolute \(c_0>0\). For the path violation use the bypass inequality in W. For the distance violation use a cycle in W through the entrance u and a far site, losing at most one for a pendant x-to-u edge.

Measure the maximum number of vertex-disjoint links from the remaining unpaid joints to the section's P interval in T. If this is at most \(D^{.97}\), take a minimum separating set J in T of at most this order, including allowance for starts or ends. In T−J retain the components hitting the interval minus J. Restore J with marks, keep the entire interval, and take the component of the interval in this induced graph. Restore all allowed hanging components at retained sites except the violating ones at newly marked sites. All retained unpaid joints are in J. No retained core vertex outside J loses an edge of T except possibly an already marked one, since all its T neighbors were in its component or in J. No loss at a missing hanging component escapes the marks. Recompute the core and discard any hanging component with a mark, transferring to its attachment. There is no new unmarked hanging component violating either invariant. In fact any new hanging component containing an old T vertex must contain a mark. Otherwise all incidences of its old T vertices within the old T have been retained, so it was already attached to the rest of the old T through at most its one current attachment. This contradicts being off the P interval yet on an old end-to-end path. This verifies the invariant at an extra charge at most \(|J|\). Partial charges from any ordinary marks transferred in this step need no second payment.

If the linkage exceeds \(D^{.97}\), save a disjoint linkage with the short-link conclusion above, one violating weak U for each linked joint, and **drop this entire child** from further splitting. Call it an active interval, and save its nominal D on each of these records. We have
\[
                 t\le 2D^{1+\rho}=o(c)
\]
uniformly as D tends to infinity. All supports of such records are disjoint outside P apart from their labels, even across different generations. The active sections are dropped completely, the links are in the terminal cores, bodies are in separate hanging components, and earlier off-P labels are never restored in descendants. A label on P may be a start elsewhere. This is harmless for the chain argument, which uses start privacy only off P, distinct starts, and distinct positions for a record's own three contacts. The chain proof chose partners of distinct coordinates avoiding the incoming cut. In particular no new incidence with an unused label is traversed. A direct use of an off-P hub misses the other supports internally. All three prices and the distances from the starts to their assigned labels along these supports are polynomial in D, by the path bound in the parent. The number of distinct labels y,z used at a given active scale, combining all active sections at that scale, is \(O(dD^{-.08})\).

Thus all retained sections satisfy the recurrence
\[
  Z_{j+1}\le 3Z_j+O(dD_j^{-.03})
\]
without an exception term. The old nominal-size calculation still holds. Other than the active intervals the total lost P length at scales down to a terminal scale M is \(O(dM^{-\rho})+o(d)\). At that scale the union of surviving sections minus labels and marks provides an outside boundary and extra P losses of size \(O(dM^{-.03})+o(d)\), and order \(O_M(d)\) by radius_N.md, exactly as before. One uses this order assertion only for fixed cutoffs M. All levels can be run by the same choices down to a fixed large lower cutoff, so the surviving P sets are nested.

## Separating the scales that escape

Index scales from the smallest fixed cutoff, taking the last scale \(D_*\) in \([M_0,kM_0)\) and using \(D=k^jD_*\) upwards. Pass to a subsequence where the fractions of P lost to active intervals at each fixed j converge. Their sum is at most one by disjointness. Choose \(j_*\to\infty\) so slowly that the sum of absolute errors in these fractions for \(0\le j\le j_*\) tends to zero, and the scale at \(j_*\) stays within the construction. Let A consist of the P sites surviving through level \(j_*\), stopping the descent there for this definition. The discarded active intervals above and including that level are called escaping. The other discarded P sites before stopping have order o(d). The sets A consist of o(d) intervals since all final intervals have length growing uniformly.

On A there is (L) **relative to A**, with d as normalization. Indeed continue the same splits to any fixed sufficiently large j. Apart from the ordinary losses \(O(d(k^jM_0)^{-\rho})+o(d)\), the additional active cost as a fraction is bounded by the tail of the convergent fraction sum from index j, plus o(1). This tends to zero with j. The boundary and order assertions at that fixed cutoff were proved above. This yields (L) at every tolerance. All rates are subsequential, which suffices in a contradiction proof.

## Strong sections on A

When \(|A|=o(d)\) no such sections are needed. Otherwise pass to \(|A|\ge\epsilon d\) and apply the strong-section proof in geodesic_scales.md with the following changes.

1. Root uniformly on A, which consists of o(d) intervals of the actual P, with (L) and o(d) endpoints. Use fragment_n.md and line_tight.md with these as the designated paths. The entire P still limits to just the one isometric line of A. Every other P site in a bounded ball lies within a bounded index difference by isometry, so either it belongs to the same interval of A or the root is near a break, of vanishing probability.
2. Take the weighted fixed-end optimum Q exactly as in geodesic_scales.md, rewarding **all** P edges. Its intensity on the visible component is at most the same constant divided by \(\epsilon\), and the probability that it has no shared edge is at most \((C-1)/(\epsilon W)\) by the same comparison. The arguments on its flags, ends, positive speed and finiteness of off-Q components use just this finite intensity, ordinary isometry, T3 and the bounded-weight comparison. Thus they apply unchanged in this law. The finite owner rules and loss calculations transfer on the single limiting line without any requirement that all sites of the original P were sampled.
3. Use the same truncated section rules at starts in A, requiring the whole n-window inside one interval of A. Only o(d) starts fail for this reason for fixed n. As before choose disjoint intervals by a residue of the true P index. This gives bounded sections with true loss fraction arbitrarily small covering all but arbitrarily small fractions of A. Only this conclusion, and not the simultaneous isolation argument, is needed here.

For avoidance one can use the actual construction of A. At the stop defining A, let \(Y_*\) be the union of the global labels so far, all internal marks in the surviving sections and all initial damaged sites. This has order o(d) by the estimates above. Include it in the exceptional set Y in line_tight.md from the outset. Every component of \(G-Y\) touching A lies in the union of the surviving sections at this stop, since all unmarked surviving vertices have all their incidences within their section or to its exterior labels. The truncated section constructions take place in \(G-Y\). They therefore miss the off-P interiors of **all** the earned active records and the off-P hubs used below. Indeed the dropped active sections are disjoint from all surviving sections, and the off-P hubs are global labels in \(Y_*\). This avoids any need to reprove isolation for the relative version. Passing from the fixed-order sections to simultaneous doubling outside a union of o(d) occupied intervals of P now loses at most an arbitrarily small linear error. Discard sections hitting interval endpoints and sections inside the occupied intervals, then apply site_deficit.md on each remaining section. Take the fixed tolerances to zero after taking the subsequential limit.

## Paying whole escaping sections

We now use all the saved records of the escaping intervals. The care needed is that a section may have only \(D^{.97}\) starts for order D, and that two connected P labels can be arbitrarily far from its own scale D. We pay the whole section, not just the starts.

Use on-P records first, meaning those with both labels on P. Assign one label as in the geometric proof above. Call an escaping section short if any such assigned span in it is at most \(D^{1+\kappa/2}\). The **total length of short sections is \(o(d)\)**. For each such section associate the real neighborhood of radius \(3D^{1+\kappa/2}\) of its chosen start. Choose disjoint neighborhoods greedily in decreasing radii, so their triples cover all these sections. Inside each chosen neighborhood the corresponding ear has price at least \(c/2\gg D^{1+\kappa/2}\) by the circumference argument. These replacements can be made simultaneously, since their actual spans lie within the neighborhoods and all off-P portions are private. Thus the sum of the chosen \(D^{1+\kappa}\) is \(O(d)\) by b. The sum of lengths covered by the triples is consequently o(d), with D tending uniformly to infinity. Ignore all short sections henceforth.

In the other escaping sections discard the two exceptional on-P starts per class of the chain proof. Use separate classes for each **nominal D**, so the number discarded per scale is \(O(dD^{-.08}\log(2D))\), by the label and polynomial price bounds. The additional discard of short spans in the chain proof is unnecessary here. Use the same construction of V on the remaining on-P records. It gives at least \(2|V|+|V|/200-o(d)\) simultaneously on its components. Use the alternating choice separately within each component.

Call an escaping section covered if it meets a V component of length at least \(D^{1+\kappa/2}\). All sections with a remaining on-P start are covered. All covered sections **outside V** together cost o(d). For each component, a covered section assigned to it has length at most D, uniformly little-o of the component length. Only the two ends of the component can protrude, with each such protrusion at most this small fraction of its length. Sum over disjoint components. For this assertion and below real intervals and counts of integer positions differ by o(d) at the seams.

In sections not yet covered, assign every remaining start to one off-P label h of its record. Let f(h) be graph distance from the original s. For each such record i form
\[
                 R_i=\max\{ c_i/16,\ |a_i-f(h)|\}.
\]
As before its available private price to h is at least \((2-o(1))R_i\) uniformly. This follows from geodesicity (\(f(a_i)=a_i\)), the price bound twice minimum minus \(O(t_i+1)\), and the price at least \(c_i/2\). We have \(R_i\gg D_i\) and \(R_i\le D_i^{O(1)}\). In each nominal scale and for each h, group radii into classes of ratio 1.01. Within each class group the starts in spatial bins about f(h) of width .005 times its lower radius. There are absolutely boundedly many bins since all points are within 1.01 times the lower radius of f(h). Ignore singletons, still at a cost \(O(dD^{-.08}\log(2D))\) starts per nominal scale. After both discards the total size of uncovered escaping sections with no remaining start is at most
\[
     \sum_{D} O\big(dD^{-.08}\log(2D)\,D/D^{.97}\big)=o(d).
\]
All sums here are over the geometrically spaced escaping scales. The same budget was sufficient for the on-P payment.

For every remaining start choose a different partner in the same spatial bin of the same hub, nominal scale and radius class. The candidate interval uses them as ends, and has length at most \(R_i/100\). Select greedily in decreasing \(R_i\), forbidding both intersection of the closed candidate intervals and use of a repeated h. Each selected i gives a private simple return through h with price at least \(3.9R_i\). The two arms are disjoint up to h and avoid P internally. Selected pairs use distinct records because they have disjoint intervals.

Write \(T=\sum_{\rm selected}R_i\). The **whole lengths** of the still uncovered escaping sections total at most \(2.1T+o(d)\). Indeed assign each such section with a candidate to the selector blocking any one of its candidates, or to that candidate if selected. A blocker of radius R covers starts at its own hub lying in \([f(h)-R,f(h)+R]\). On an overlap rejection the rejected start is within \(.02R\) of the selected start, lying itself within R of f(h). The assigned sections may extend these endpoints by only \(o(R)\) since their nominal D is little-o of the blocked radius which is at most R. Consequently a single interval of length at most \(2.1R\) covers all its assigned sections. The sections are pairwise disjoint. This is why no factor \(D^{.03}\) is lost in this estimate.

Remove every V component meeting any selected pair interval. The length removed is at most \(.01T+o(T)\). Indeed V components strictly inside such an interval cost its length at most \(.01R\) in total. Each component at either endpoint has length less than \(D^{1+\kappa/2}=o(R)\) because both partners are from uncovered sections, and they have the same nominal scale. These estimates apply also if both tips lie inside one component.

Let B be the union of the remaining V components with the selected return intervals. All routes through B concatenate on P. The total price there is at least
\[
                     2|B|+ |V|/200 +3.8T-o(d).
\]
For this arithmetic each new return earns at least \(3.9R-.02R\) beyond doubling, and the lost V bonus is at most \((.01+o(1))T/200\). Also \(T=O(d)\) by simultaneous installation, and the number of B components is o(d). Outside B the part of P not belonging to A has length at most \(2.2T+o(d)\), by the bound on uncovered escaping sections, the lengths of dropped V components, and the ordinary discarded sites. Keep that part unchanged. Use the previous strong sections and their automatic avoidance to double the rest of P outside B with loss o(d). More explicitly, first install the routes on B, then preserve them while using the bounded-order sections for the remaining portions of A. All off-P parts of the installed ears and two-arm returns lie in the dropped active sections or at old outside labels. The sections used for doubling in A were taken after deleting the stopping boundary, so cannot meet those parts. If A is o(d), keeping the entire complement unchanged already gives the same bound up to o(d).

We conclude
\[
                 b\ \ge\ 2d+ |V|/200+1.6T-o(d).
\]
In a rigorous sequence argument one takes any fixed accuracy for the strong-section step after passing to a convergent subsequence of \(|V|/d,T/d,|A|/d\), then lets this accuracy tend to zero. Thus \(|V|+T=o(d)\) by the assumed upper bound. All escaping sections together have length o(d), so A has length \(d-o(d)\). Relative (L) is now the full (L). The original geodesic_scales.md proof and geodesic_dichotomy.md preclude this sequence. This proves the proposed margin.

The construction uses the near-doubling assumption essentially in paying the escaping sections. It does not establish (L) for arbitrary \(b\le C d\). The argument for the geodesic margin requires every cited hypothesis including \(z=O(d^{1-\delta})\), all order comparisons and the physical three-neighbor condition.
