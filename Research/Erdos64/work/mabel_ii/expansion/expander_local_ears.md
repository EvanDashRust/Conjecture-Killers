# Local heavy ears along a newly exposed shortest route

1 January 2027 UTC. These are additional geometric tests for [the second cut](expander_two_prices.md). A useful point is that a long traversal in the newly exposed link can be tested via the **old** anchors on it. Otherwise two stations of a long ear could have been internal positions lacking the required cycle tests.

## 1. Setting and prices

Use the two skeletons T and \(T'\) and the old anchor graph \(H_f\) of [the projection step](expander_two_prices.md#3-a-second-skeleton-retaining-the-old-paths). Here A and B are the ends of a forbidden range of positive signed prices, \(A\ge1,\ B/A\gg \log^3 u\), with \(\gg\) here meaning a diverging ratio. Allow any bounded number of tested cycle prices in a signed expression, by increasing the fixed coefficient in the signed request when necessary. All cycles below cost \(O(t\ln(2u))\) unless just tested at a smaller scale. A light old edge has price below \(A/2\); a heavy one costs above \(B/2\). The weights of the edges of \(H_f\) are true old minima. In particular any simple path in \(H_f\) costs \(O(t)\) since its links can be taken at the surviving transits inside the new physical region, before decreasing to old minima.

Use an f with the [old boundary exceptions](expander_two_prices.md#4-reaching-a-costly-spot-from-a-light-stretch) excluded. On a minimum-price route R in \(H_f\), mark its two poles and the old sites with approaches to the preliminary deletion D as there. Every internal marked coordinate i admits a signed test for \(2i\). Remove the off-R components touching D and keep the remaining graph F, also keeping all of R. Every site of F except the indicated marks has its **whole T star** in F. R is still geodesic.

An R-ear is a path in F between two distinct sites of R with open part off R, including a chord. It gives twice the price of its span on R as a signed sum of three actual simple-cycle prices. Indeed close R along an alternative obtained from the theta at the two f poles in \(T'\), using a projected route outside f, then close just the ear and its span, and subtract the closure with the ear substituted for its span. These are three simple T cycles. A one-edge span cannot itself be its own chord in a simple graph. In particular no such span lies in \([A/2,B/2]\).

For two R-ears with disjoint interiors and strictly interlacing ends \(i<j<k<l\), twice the overlap \(k-j\) is obtained by adding the two individual ear-cycle prices and subtracting the cycle made of their two ears and the outer intervals \([i,j]\) and \([k,l]\). This cycle is simple. It follows by a subtraction that the doubled starting gap \(2(j-i)\) is also tested. The same test works on reversing R.

## 2. Four-point and nesting exclusions

Take sites \(x_1,\ldots,x_s\) of R in a common coordinate interval I of length at most \(B/8\), at pairwise separations above A. Suppose each has an ear to a target on R lying at distance above \(B/2\) from that start. Group targets into those to the left and right of the interval. The off-R components used at different starts cannot coincide. Otherwise a path through that component would have the forbidden span between their starts. Chords are considered separately as single ears.

Consider right targets in increasing order of their starts. They must occur in **strictly decreasing** order. A strict increase gives the interlacing subtraction. Equal targets give twice the gap between starts by subtracting the doubled spans. Both are impossible. For a pair of successive starts, subtract their doubled spans. The positive difference is twice the sum of the start gap and the target gap. Thus this sum exceeds \(B/2\), and the targets have spacing greater than \(3B/8\). The same holds after reflecting for the left side.

Write r for the number of heavy steps on R and w for its light length. At most r successive disjoint target intervals contain a heavy step. The rest consume the actual light bill w. Thus the number of such far starts on I is
\[
                               O(1+r+w/B).                        \tag{1}
\]
This uses the **light** bill instead of the full length divided by B. One individual heavy edge could have an arbitrarily larger price than B. All these calculations concern one or two actual ears. No pairing has been requested through an already consumed label.

## 3. An inexpensive ear using a specified heavy edge

Suppose C is a component of \(F-V(R)\). Its only T neighbors outside C are on R. Suppose that its edges and incidences to R contain m heavy edges. Any one such heavy edge e belongs to a true R-ear through C of total **light** price
\[
                               O(A(m+\ln u)).                    \tag{2}
\]
No bound on the number or degrees of the R contacts is required. A single heavy chord of R needs no further proof.

First the two ends of e have disjoint approaches in \(T-e\) to different R sites. Indeed \(T-e\) is 2-connected; apply Menger to the two ends and the R sites, with a trivial path allowed at a common site. Stop on first arrival. All open vertices are in C. We now bound a choice of such approaches.

Take the old incidence graph of [the short classes](expander_five_elevenths.md#3-a-light-forest-inside-small-diameter-incidence-groups) after removing the heavy centers. Its girth exceeds \(2B/A\), each light class has diameter and circumference at most A, and no nonsingleton class touching the rest has just two shared sites except for the one possible complementary single edge. In the working setting that exception is impossible by the long T cycle and \(A^2=o(u/t)\). Use the following incidence network.

* Keep the sites in C that are shared between original classes, including endpoints of heavy edges. Add the R contacts as unit terminals. One can add all R sites as terminal nodes.
* Use the whole centers of light classes meeting C, with incidences just to these C sites and to the R terminals contained in the class. Drop a center having no retained internal incidence if not needed. Give a center capacity two, other nodes capacity one. For a heavy edge in C or from C to R other than e use the direct edge between its sites. These direct edges give additional options and do not enter the girth estimate.
* Request two paths from the two ends of e to any two R terminals. Project the two initial paths, replacing each maximal light-class visit by its two incidences and erasing loops. Only shared C sites, needed endpoints and terminal nodes occur between visited classes. This is feasible at rank two. Capacity two does not require a prescribed pairing within a class.

Here are the cut and length details. In the light incidence graph used in this network, each nonterminal site other than the at most \(2m\) heavy endpoints has degree at least two and if of degree two sees a nonsingleton center. Each kept nonsingleton center has at least three incidences. When the class stays in \(C\cup V(R)\) its previous incidences are retained or are R terminals. When it has sites both in C and beyond that union, two different R sites are necessary by 2-connectivity of the class and the fact that C has no other exits. There is also a retained incidence in C. A singleton center has degree two. Thus outside the heavy endpoint exceptions, no path has more than three consecutive degree-two **nonterminal** nodes.

For any set S of nonterminal nodes and its exterior Z in this light incidence graph,
\[
                            |S|\le C_0(|Z|+m) .                   \tag{3}
\]
Indeed the subgraph on \(S\cup Z\) has at most \((1+o(1))(|S|+|Z|)\) edges by the girth test. If b counts edges from S into Z and E the total excess over degree two at nodes of S with higher degree, then \(b+E\le O(m+|Z|)+o(|S|)\) by doubling that bound and the degree sum in S. The total degree of branching nodes of S is at most \(3E\), and other exceptional nodes have degree at most two apiece. Every remaining node lies on a chain of at most three consecutive degree-two nodes between these sites or incident to the boundary. An all-degree-two component off the exceptions and terminals is impossible by the same three-node property. Thus \(|S|\le O(E+b+m)\), which proves (3). Adding the direct heavy edges can only enlarge the exterior. Replacing capacity-two centers by two independent copies with the same neighbors preserves (3) with at most a factor two, by projecting S.

Take a minimum-total-order feasible two-flow with unit gates in the copied graph. Its order is \(O(m+\ln u)\) by the one-direction proof of [short rank](../short_rank.md#1-the-rank-bound). To specify the use of (3), take nonnegative integral delays y from that proof with gate times \(1+y\), distance h and \(2h-\sum y\) equal to the optimal total order. Until time h all finished nodes are nonterminal since every terminal exit reaches the sink immediately. At a level with a active and j finished sites, \(a\ge2\) by the given two paths and \(j\le C_1(a+m)\) by (3), since every neighbor of a finished node is active or finished. Pay two units at the level equally over the active nodes. Each node's cost beyond its delay is bounded by its last payment. At most two units are paid to nodes not yet finished at the final level. For the rest, rank the sites by finishing time. At the last payment for a site of index i, \(i\le j+a\le (C_1+1)a+C_1m\). Charge the first \(O(m+1)\) sites by one each and sum \(O(1/i)\) over the rest. The graph has polynomial order in u, proving the stated bound.

Finally keep the whole light classes used by these two paths and just their chosen heavy edges, together with the required sources and targets. In this actual union, after losing any one vertex, at least one of the two abstract paths still has all its prescribed **site** nodes. Its class turns can be realized by walks after that loss, since a nonsingleton class is 2-connected and a singleton edge needs just its two prescribed ends. Erase repetitions. Thus Menger yields two genuinely disjoint approaches to the two distinct selected targets inside this union, with either pairing. The used centers number \(O(m+\ln u)\). The number of incidences at sites shared by these centers, or used by a selected heavy edge, source or target, is \(O(m+\ln u)\) by the large girth and the fact that only \(O(m+\ln u)\) site nodes can have degree one in the restricted graph. Reoptimize the light runs of the actual two paths independently by [the linkage bound](expander_visit_cost.md), forbidding other occupied shared sites as there. This costs \(O(A(m+\ln u))\). The union can contain sites of the original R that have not been prescribed. Stop at the **first** R visit in each path. This preserves disjointness and distinct ends, and keeps every open vertex in C by the absence of other exits. The paths still miss e since it is a heavy edge omitted from the auxiliary graph. Joining them through e proves (2).

## 4. Simultaneously charging many windows on R

Here a short projection cycle avoids paying separately for all pairs of windows. Let \(C_1,\ldots,C_s\) be distinct off-R components in F or individual chords, each with one or more prescribed contacts on R and at least one heavy edge. Partition the relevant R anchors into v consecutive windows of coordinate width at most
\[
                         B/(100\lceil\ln(2u)\rceil).
\]
Singleton windows at isolated contacts are allowed. Use windows ordered along R, with disjoint site sets. Suppose n selected distinct starts in these windows see an indicated component or chord each; require starts in a common window to have pairwise separation greater than A. There can be no two selected starts in one window with the same assigned component, by the span test. A component assignment may be repeated in different windows.

There is a simple bipartite incidence graph on windows and the assigned components with one edge at each selected start. Its girth exceeds \(20\lceil\ln(2u)\rceil\). Indeed an incidence cycle through j windows joins the two indicated contacts of each component by a proper R-ear. Use the short R interval within each selected window to join the contacts there. The result is a **single simple cycle** with open ears private, since there is just one turn in each distinct component and each window. Each ear costs \(O(t)\). Every doubled ear price is a signed sum of three prices: close the ear along its R interval, close the complementary R arc using an external theta arm, and subtract the original R closure. If a pair of interval ends consists of two consecutive anchors, the ear itself differs from the common edge. All cycles are simple. Thus doubling the new cycle price and subtracting all doubled ear prices gives twice the **sum of the window intervals**, priced in \(O(j)\) tested cycles. For \(j\le10\lceil\ln(2u)\rceil\) this total is between A and B and the new cycle costs \(O(t\ln u)\). This is excluded by the signed request, which allows \(O(\ln u)\) ordinary terms at \(a=1\). Hence the girth bound. In particular there are \(O(v)\) incidences on components used more than once: restrict to those components, use the bound \(e\le(1+c)(v+e/2)\) with some \(c<1\). This follows by the elementary nonbacktracking girth bound, or by using a larger constant in the tested girth and reducing the window width correspondingly. Here the number of relevant vertices is polynomial in u.

There is also an \(O(v)\) bound on the selected starts on components having some contact outside their own window. After paying the multiply assigned components, choose one such outside target per remaining nonlocal start. Independently color windows red or blue and keep a maximum choice of arcs from red starts to blue targets. At least a quarter of the arcs survive. Their graph on the windows, allowing a parallel pair, has no cycle through at most \(10\lceil\ln(2u)\rceil\) windows by the same argument. The red turns have the required positive gaps. At a blue turn the two targets may coincide, giving just a trivial passage at one physical vertex. For a parallel pair the two red contacts are distinct, so this too is a simple physical cycle. Different components or chords supply distinct ears with no shared open site. Even when both ends on the blue side agree, a digon in the physical graph is impossible by simplicity and the distinct red sites. The girth estimate bounds the retained edges by \(O(v)\), proving the claim. These counts require the tested price bound to include cycles of cost \(O(t\ln u)\), as in the actual activation.

## 5. Obtaining many private local ears

Use the [two-price notation](expander_two_prices.md#1-parameters-and-new-request), but now write \(\Gamma=B/A\) and temporarily allow \(\ell\) larger than \(\Gamma\). Assume
\[
             \ell\le\Gamma^{2-\epsilon_0}
\]
for some fixed \(\epsilon_0>0\), with \(\Gamma\) a fixed positive power of t. Suppose \(H_f\) contains fewer than \(\ell\) original heavy edges, all good. Write r for their count on R and w for its total light price. In every light run as in [the old distance argument](expander_two_prices.md#4-reaching-a-costly-spot-from-a-light-stretch), all sites are within light cost \(O(A\ln u)\) of a mark, a pole or an original heavy endpoint. The same proof of the bound
\[
                           w=O(A\ell\ln u)                       \tag{3}
\]
does not need \(\ell<\Gamma\): simply absorb its \(O(A\ln u/B)\) relative term on the left. A path to a mark on R can be charged by coordinate distance using shortestness of R.

Suppose \(w\ge B/4\), and initially \(r<\Gamma/L^{10}\), \(L=\lceil\log_2(2u)\rceil\). Divide the light runs into consecutive windows as in §4 by slicing their distance coordinates, giving
\[
                         v=O(1+r+w L/B).
\]
Use every run including possible singleton anchors between heavy edges. In the preimage of a window the marks cost at most one coordinate interval of length \(O(A)\), including the possible poles separately. Exclude positions within \(C A L\) of a mark or window end, at cost \(O(v A L)=o(w)\), for C a sufficiently large fixed constant. The remaining original route anchors can be sampled at separations above \(10 C A L\) with at least \(c w/(A L)\) selections: each uncovered interval of price adds anchor positions at gaps below \(A/2\), or one can take a maximal separated set and use the total covering lengths.

From each selected anchor follow the light path of the distance argument to a heavy endpoint. Take its last contact with R as the start, shifting the coordinate by at most \(C A L\) by geodesicity. If the endpoint itself lies on R take that endpoint. The selected heavy edge cannot be an R edge by the exclusion of run margins. This specifies a component off R with a heavy edge or a heavy chord meeting that start. The start separations still exceed A within each window. No omitted D contact can intervene in these components, since the off-path components touching D were discarded and all their R contacts were marked. The shifted starts have been kept away from those marks.

By §4, all but \(O(v)=o(w/(AL))\) of these assignments use distinct components whose **entire contact set** is in one window. On each such component the contact span is below \(A/2\), by §1. Different spans are disjoint even as closed intervals, by the spacing just imposed. If the targets of two assignments were chords, their interiors are empty and the same conclusion holds. In each component use (2) through one selected heavy edge. Replace the indicated original intervals by these ears simultaneously. Their ends are in the small contact spans, their interiors in different components and off R. There results a genuine old-anchor path through
\[
                        \Omega(w/(A L))\ \gtrsim\ \Gamma/L
\]
good heavy edges. Its light price is \(O(A\ell L)\), by (2)–(3) and the fact that the heavy counts of these private components sum to at most \(\ell\). The closures used in §4 were only to justify the count. Replacing on R uses no path from any other tested component.

## 6. A stronger blue-edge cutoff

Now take \(1/7<\rho<1/6,\ 2\rho\le y\le(1-\rho)/2,\ x=y-\rho\) and \(A=t^x,\ B=t^y,\ \Gamma=t^\rho\). Choose \(0<\mu<\rho,\ \rho<\lambda<2\rho\) with
\[
                          \lambda+\mu>1-2y,\qquad
                          2y+2\rho+\mu>1 .
\]
Such choices are possible since \(7\rho>1\). In this step we do **not** assume the earlier condition \(\lambda<\mu\) for arithmetically pricing a whole large class. Use the graph comparison, projections and charged red edges of [the two-price proof §§3–4](expander_two_prices.md#3-a-second-skeleton-retaining-the-old-paths) at \(\ell=\lceil t^\lambda\rceil\). Its preliminary deletion D here may be any \(o(k)\) old anchor list containing the heavy-mark and label exclusions. We need no greedy exclusion of paths of \(\ell\) good edges for the following local step. As there \(O(k t^\mu)\) edges are red or exceptional by counting individual costly links or expansions with at least \(\ell\) heavy edges, independent of which larger lists might be tested later.

Among the other new links, consider the ones with either \(w\ge B/4\) or \(r\ge\Gamma/L^{10}\). Each contains a simple old route of light cost \(O(A\ell L)\) and with at least \(c\Gamma/L^{10}\) good heavy steps. Use R itself in the large-r case and §5 otherwise. These routes may be used in separate aggregate chain tests. Distinct new links share only their poles in the old projection. **Trim the first and last old edges of each tested route** to make their vertices disjoint, losing at most two good steps apiece and no additional contact charges. The old heavy open parts and old light connectors are then disjoint even at poles across the tested family. If there are \(m'\ge k t^\mu\) such routes, the true aggregate order is bounded by u, the summed distance by
\[
                         D_*\gtrsim m'\Gamma B/L^{10},
\]
and the old low bill is \(o(D_*)\) since \(A\ell L=o(\Gamma B/L^{10})\). The number of previously used exterior labels is \(o(m')\) at this application. Use the [aggregate armed-bin test](long_links.md#3-obtaining-many-long-clean-portions) with these \(m'\) components and the [partial visits](expander_chain_scale.md#4-partial-link-visits-suffice). The bin exponent b can be chosen so that
\[
                    \max(x,1-\mu-y-\rho)< b<y+\rho
\]
by the second displayed constraint. Indeed the average order per component is \(O(t^{1-\mu})\), and the average distance is at least \(ct^{y+\rho}/L^{10}\). The resulting unarmed visit would contradict the signed individual price gap exactly as in the partial-link proof.

Thus at a cost of \(O(k t^\mu)\) additional red edges one can require simultaneously on every ordinary blue projection
\[
                 r<\Gamma/L^{10},\qquad w<B/4,\qquad
                             2w<A(1+r).
\]
For the last statement subtract twice the good prices from twice the route price by the same short theta argument. The expected request is at \(a=1+r\), within the permitted cost since \(r<\Gamma/L^{10}\). An edge on which the first or second cutoff failed has old total price at least \(B/4\); the individual theta gap forces it above \(B/2\), as required when charging a red link.

This is a **one-edge improvement only**. The next issue is a cycle in the blue skeleton containing \(\Gamma\) or more good steps across multiple blue projections. The old proof excluded even such a path by the earlier smaller-\(\ell\) greedy cut. Those paths are not excluded by this result. In particular this note does not claim a new expansion exponent.
