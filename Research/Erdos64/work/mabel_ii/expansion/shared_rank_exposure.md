# Visibility of the internal fan or a long distance after deleting its receiver

2 January 2027 UTC. In [the clock argument](shared_rank_clock.md) one high vertex receives many genuine short arms. We show that the links used on these arms can be tested inside actual affordable terminal paths, unless removing that very vertex makes an individual angular distance large. We then pass to a descendant when many of the used links themselves have large maximum prices.

## 1. First alternative

Use the hypotheses and conclusion of [the single receiver result](shared_rank_clock.md#1-statement). Work at fixed h and along a growing sequence, using subpower notation for all the losses in (2) of that result. For a fixed \(0<\sigma<1/4\) we can require one of the following at the same real y.

* In \(X-y\) there are two surviving neighbors of y at distance at least \(D^{1-\sigma}/2\). At least one neighbor can be taken inside U. The geodesic need not lie in U.
* At least \(D^{1-o(1)}\) of the selected arms remain, and **each logical link on any one of them** has all its true price choices translated by a common cost at most \(D/2\) into the original opening menu. The translation can differ between links. In particular any connected nonempty open branch of such a link, with its two poles, inherits the denial of a k-wide interval through \(D/2\).

The old shortest proper routes at all links and the bounded adjustments were choices at actual tips. Here the visibility assertion is stronger than just the availability of those short options. It does not assert that substitutions on distinct arms extend together to one route.

In both alternatives the arms can be read as simple logical paths in the exposed opening T. Their endpoints are on T. This was proved for the dense case in [the clock proof §4](shared_rank_clock.md#4-at-a-typical-start-both-other-paths-are-at-old-gates), and in the sparse case the starts and the receiving sites were selected on T. For each arm fix one short realization. Their projections are disjoint off y, since every logical vertex visited is a physical site visited. Thus different arms share no link, including links incident to y. At least one marked link occurs on each arm.

### The sparse case

The selected starts are on the lifted terminal passage P. When y is on P use the chosen arm between its two tips on P, with the original two flanks. Otherwise pair it with any other arm from the list, through y, and use the two flanks from the two starts on P. These are genuine simple paths. Minimizing all link prices except the indicated one gives a fixed exterior in this occurrence of cost at most \(mR+2r_0=o(D)\) at each fixed \(\eta\) in the clock argument. The frozen exterior of the occurrence in U costs \(o(D)\) as well. In the diagonal passage to \(\eta\) tending to zero, require both estimates simultaneously.

### The dense case

Use the two cheap old routes \(B_1,B_2\), the main path \(Q_1\) and the time band of width \(W=\lfloor J/20\rfloor\) of the clock argument. Let K in T consist of the small 2-connected graph F of its §2, the old paths \(B_1,B_2\), and P with the marker e. This is a 2-connected support since \(P+e\) and F share at least two sites and the two old paths form a cycle sharing a,b with F. The total number of its logical edges is at most
\[
                   2B+lt+m_2+m+1=o(J)
\]
at the fixed parameters. Take a start x on \(Q_1\) in the chosen band.

Suppose first there is no route from x to a logical K site other than y in \(X-y\) through \(D^{1-\sigma}\). Take the last neighbor of y on the arm from x. At y take also the neighbor along one of the old paths on the way to one of its next logical sites. The two neighbors are different since an equality would give the required route for large D. The second reaches K off y at cost at most R and the first reaches x off y through \(r_0\). They are therefore at distance at least \(D^{1-\sigma}-r_0-R\) after the deletion, finite by 2-connectivity. The neighbor on the short arm is inside U by its support rule. The other neighbor may be a pole.

Otherwise take one such short route \(E\) from x to \(K-\{y\}\), in X avoiding y, and project it to T. The ends of E are T sites, so consecutive T visits use one slot or the exterior marker. Its projection is simple, has at most \(D^{1-\sigma}\) logical edges, and avoids y. A trivial route when \(x\in K\) is allowed. Discard every arm whose projected path has a site on this projected E. Since these arms share only y this costs at most \(1+D^{1-\sigma}\) choices, negligible for the obtained list.

For any other chosen start v use its arm in reverse from y, then \(Q_1\) between v and x, then E. The \(Q_1\) price here is at most W, since both times are in the same band. It avoids y. Erase loops in the portion following the arm, keeping the same final K site, distinct from y. No arm edge or site before v is lost since the entire continuation avoids those sites. Work with the logical projections throughout. They avoid the same sites because the relevant sites of the projection are actual T visits. This gives a simple route between distinct K sites carrying the whole indicated arm. Adjoining it to K leaves a 2-connected subgraph. Indeed one can adjoin separately the successive excursions between K visits.

A cycle through e and any prescribed link of this arm exists there by 2-connectivity. Open at e. Minimize all other links, so the cost in the occurrence away from this link is at most
\[
                      R\big(o(J)+r_0+W+D^{1-\sigma}\big).
\]
As \(J=\lfloor D/(4R)\rfloor\), this is less than \(D/4\) for large n. Adding the fixed \(o(D)\) flanks of the occurrence proves the second alternative. In this reasoning a cycle through two specified links is taken in the logical support, and is then lifted once by private expansions. The projections of the various supporting paths were used only for the connectivity test.

## 2. A bounded descent on the selected stars

Fix \(0<\epsilon<1/4\), and \(a>0\) as in (1) of the clock argument. There is a \(\zeta=\zeta(a,\epsilon)>0\) with the following consequence of that width denial at the original D. At a possibly smaller connected two-contact test, still a genuine subregion of the original test, some cap \(D'\ge D^{1-\epsilon}\) satisfies the same narrow-list premise. In that test either

1. a single internal receiver y in (2) of the clock argument has two actual neighbors at distance at least \(D^{1-\epsilon}/2\) after deleting y, or
2. there are \(D'^{1-o(1)}\) arms in the visible case above, with all the indicated supports and the same receiver y. On each of these arms **every** logical link used in its projection has physical maximum at most \(D'^{1-\zeta}\).

Here and below all asymptotic bounds are along the original sequence with fixed \(\epsilon\). In the second case, every arm in this list has its **entire** projected-route price upper bounded by \(D'^{1-\zeta+o(1)}\), obtained by summing over at most \(r_0=n^{o(1)}\) links. These are genuine prices. To use sums from two such arms together with the path between their starts, note that this path is the lift of a path in T. Its internal sites miss the used links of either arm, since they have disjoint logical interiors and the arms miss the connecting path except at their starts. In the sparse case keep all starts on one side of y if y lies on P. Thus one can use all choices on those two fixed projected arm routes to close this physical cycle. This observation allows the arm arithmetic in [the certified-price calculation](../../astra63/arm_complements.md). It makes no claim that a price having a partner on one arm can be used twice.

To verify the descent choose \(t=\lceil 6/a\rceil+1\), \(\zeta=\epsilon/(4(t+1))\) and \(\sigma=\zeta\) in §1. Suppose the current cap is d. Begin at \(d=D\). On the visible list take the arms containing a link of maximum greater than \(d^{1-\zeta}\). If there are fewer than \(d^{1/2}\) such arms discard them and finish with the second alternative. Otherwise choose one such link per arm. It is nonbare. Take one connected open component through which the indicated maximum is attained. The link has no open exit other than its fixed poles. Its component is a true two-contact open set with both contacts, since the passage attaining the maximum visits them. It has full stars and remains of strict closed order. It also has an actual exterior bypass by the supported marker cycle used for visibility, lifting the marker by its real exterior.

The chosen open supports from different arms are disjoint since their links are different. Select one of smallest open order. It costs at most \(d^{-1/2}\) times the current open order. Its price through \(d^{1-\zeta}<d/2\) still has no interval of width k because the exterior translation has cost through \(d/2\). Continue at this cap in that new test. This is a descent through actual physical interiors, with the same X and h, not a minimality assumption on a logical graph.

During t such steps the cap is at least \(D^{1-t\zeta}\ge n^{a/2}\). Each step cuts open order by a factor of at least \(n^{a/4}\). Consequently t steps are impossible since the initial order is at most n. At any earlier application, the first alternative of §1 has the advertised distance since \((1-\zeta)^{t+1}\ge1-\epsilon\). All clock bounds are available with the same fixed lower exponent \(a/2\), so only boundedly many passages to smaller fixed \(\eta\) are needed here.

This sharpens the location of the obstruction but leaves both alternatives open. In particular the upper bound on all arm prices in the second alternative does not itself give a power, or any priced pair adding to a power, on each arm.

## 3. All link tests near the receiver

There is a version of §2 in which the price cap on individual links holds near y, even away from the selected arms. Fix also \(0<\rho<1\). In alternative 1 allow the deleted site to be any actual vertex of X. In alternative 2 we may then require, with slightly smaller \(\zeta=\zeta(a,\epsilon,\rho)>0\), that every nonmarker link of T with at least one pole at X-distance through \(D'^{\zeta/4}\) from y has all its prices visible as in §1. Fewer than \(D'^\rho\) of these links have maximum above \(D'^{1-\zeta}\).

Here are details. In an individual application let d be the current cap and suppose all distances between surviving neighbors of any one deleted site of X are below \(d^{1-\zeta}\). The receiver y lies on a short logical cycle with the marker. In the dense alternative use 2-connectivity of K in §1. In the sparse alternative with y on P use P and the marker. Otherwise use two realized arms to y and the two P flanks. These starting cycles have \(o(J)\) edges.

Take a shortest weighted T route from y to the indicated pole and follow with the specified link. The first part has cost at most \(d^{\zeta/4}\) by the same actual distance projection, and there are at most \(1+d^{\zeta/4}\) steps in all. Maintain a cycle containing the marker and the current site. If the next edge is already there keep it. If its other end is elsewhere on the cycle take the new edge with the old arc containing the marker. Otherwise let v be the current site, w the new site and u a cycle neighbor of v. In \(X-v\) a path from w to u costs at most \(2R+d^{1-\zeta}\). Use the two current minimum expansions to reach actual neighbors of v, then the assumed angular comparison, allowing a trivial join at coincidence. This projects to a walk in \(T-v\) through that many edges. Simplify and stop from w at first contact with the cycle. This gives an ear starting with vw. Retain it with the old arc through the marker. This is the individual extension of [the geodesic marking test](radial_geodesic_marks.md#4-when-every-link-is-reachable). In case the last link reverses a previous step the same rule applies.

All the steps together have increased the number of logical edges by at most \((1+d^{\zeta/4})(1+2R+d^{1-\zeta})=o(J)\). Thus each specified link has a genuine terminal extension with exterior price below \(d/2\). If at least \(d^\rho\) such links have maximum above \(d^{1-\zeta}\), descend to a smallest one as in §2. Take \(t=\lceil 6/(a\rho)\rceil+1,\ \zeta=\epsilon/(4(t+1))\). The open order drops by at least \(d^\rho\ge n^{a\rho/2}\) as a factor per step, so t steps remain impossible. If an angular distance fails during the procedure it has length at least \(D^{1-\epsilon}\). Otherwise at the stopping stage every projected arm uses only links from this neighborhood, since \(r_0=n^{o(1)}\). Discard at most \(D'^\rho\) arms using any of the exceptional links, by disjointness off y. This gives all conclusions of alternative 2 with the extra neighborhood test.

[Checks](shared_rank_exposure_check.py) and [receipt](shared_rank_exposure_check.txt) test rerouting through a common short support at a designated arm and the finite scale losses in this descent.
