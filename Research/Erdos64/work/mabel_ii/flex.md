# A quadratic order comparison up to two logarithms

1 January 2027 UTC. This strengthens [two passes](two_pass.md) under the **full-range** condition. The proof uses [the one-unit toll](unit_toll.md), [the arm theorem](arms.md), [the flow estimate](growth.md#2-a-finite-flow-estimate) and a new minimization with repeated interior sites. Repetition is only between paths and only for the auxiliary minimization. The proof below extracts private paths before making any physical test which requires privacy.

## 1. Statement

Take a sequence of qualified rigid openings of circumference at least \(c M\) under the ordinary comparison strictly below N, with \(M\to\infty\). Keep the conventions of [two passes §1](two_pass.md#1-statement). In particular n counts logical sites, J and \(\gamma>0\) are fixed, effective units require a genuine price one, and we may disregard arbitrary slots with a total of \(o(M)\) incident sites. On every remaining slot require one of
\[
   p\le J,\quad E\ge\gamma p,\quad
   \left\{p\ge H,\quad |A\cap I|\ge |I|/2-o(p)
                                  \quad(I\subseteq[1,p])\right\},       \tag{1}
\]
where \(H\to\infty\) and the loss is uniform relative to each maximum. Let F be the set failing the first two tests among the nondisregarded edges. Then
\[
                 \boxed{\displaystyle n\gtrsim
                        \frac{M H^2}{\log^2(2+H)} .}              \tag{2}
\]
There is **no restriction** on the number or degrees of the hubs. This includes a fixed-tolerance statement. For some positive fixed constants \(\epsilon,\delta\) and a fixed threshold, if both H and M exceed the threshold and losses in (1) are at most \(\epsilon p\) on all windows, with at most \(\epsilon M\) exceptional sites, then \(n\ge\delta M H^2/\log^2(2+H)\). Otherwise send both thresholds to infinity and both constants to zero.

Use the maximum mixed-score rim C of [two passes](two_pass.md) at the original, unrestricted prices. All paths and vertices in this proof are logical unless specified. We will use two consequences there.

* By [the first extraction](two_pass.md#3-a-first-bank-returning-to-c), there are \(\Omega(M)\) proper C-ears through F, with disjoint open interiors and no common edges. Orient them with distinct starts and with those starts disjoint from their final contacts, which may repeat. They avoid disregarded edges.
* A linear number in M of such private C-ears with \(o(H)\) steps is impossible by [arms (2)](arms.md). For ears we only need distinct starts, not the separation of end roles, since that separation is available by random coloring. Private arms ending at \(o(M)\) sites off C with a nonbare step and diverging true maximum also number \(o(M)\), by the [exterior test](../astra63/off_rim_price_tail.md#5-consequence-for-ordinary-arms). The latter arms must have no visits to other designated receiving sites, which we check in each use.

## 2. Choosing the exceptional labels

Suppose for a contradiction that the ratio in (2) tends to zero. For each dyadic band \(s\le p<2s\) on F with \(H/2\le s< H^3\), fix a cover \(Y_s\) by \(O(1+n/s)\) sites as in [the unit-toll calculation](unit_toll.md). For all remaining higher bands together take one cover Z of size \(O(1+n/H^3)=o(M)\). Let
\[
             Y=Z\cup\bigcup_s Y_s,\qquad
             h=|Y|=O(1+n/H),\qquad D=V(C)\cup Z .
\]
For the bound on h use the pooled high-tail estimate there, or the union bound \(O(\log(2+H)+n/H)\), which also suffices below. In the latter convention include \(O(\log(2+H))\) in h. A band starting below \(H^3\) uses \(Y_s\) even if some prices exceed \(H^3\).

Drop initial ears meeting Z off C or starting in Z. At most \(O(|Z|)\) are lost by privacy. Let T be the set of their remaining starting vertices. Thus \(T\subseteq V(C)-Z\) has size \(\Omega(M)\). The ends of these ears are in \(D-T\).

## 3. Permitted shared visits and cancellation

Use families of edge-disjoint simple paths in the opening, avoiding all disregarded edges, under these rules.

1. The ends belong to D. Every site of T is a path end exactly once. An individual path serves either one such end with the other in \(D-T\), or two such ends. End uses in \(D-T\) are unrestricted. Each path contains an F edge.
2. At an **internal** vertex y on a path we may flag the visit when \(y\in Y\) and **both** adjacent path edges belong to F. At most one unflagged interior visit is allowed at each vertex across all paths. At any vertex in D all internal visits must be flagged. Each end use at D is separate from these restrictions.

Initially just take the selected ears with no flags. Minimize the **sum of the logical lengths** over all allowed families. The paths can share vertices. A flag is only an accounting convention and does not declare that any cycle visits the site more than once.

The total number f of flags is at most
\[
                              f\le h+|T| .                       \tag{3}
\]
Indeed form a multigraph on Y, inserting one edge for each path segment between successive flags. There are no loops by simplicity. If there is a cycle, including two parallel edges, erase the corresponding original segments. At each flagged vertex, the number of remaining half-edges from flagged visits is even, since a cycle removed two of them there. Pair them arbitrarily, preserving every surviving unflagged transition and every terminal end. This gives trails and closed trails in the graph of actual edges. Remove closed trails and discard trails with neither end in T. Every changed trail used for T has a surviving flagged join, so has an F edge. A trail without such a join follows its unchanged full path. The terminal pairs are distinct at their ends, since a retained trail has an end in T and no such site was a terminal twice.

A repeated vertex of a trail can be simplified by removing the section between occurrences. If both are internal then at least one of them was flagged, so at least one of the newly consecutive edges is in F. Two flagged visits leave a flagged visit. With one formerly unflagged visit one may keep the new visit unflagged. This consumes no additional unflagged occurrence. A terminal repeating internally is in D, so the internal visit is flagged and the new terminal incidence lies in F. These operations therefore keep an F edge on every simplified trail and maintain the rules for all paths. This contradicts minimality, since at least one nonempty segment was erased. The flag multigraph is a forest, proving (3) by adding at most one first flag per path. This cancellation does not use a physical projection of a nonsimple trail.

## 4. Why too many short paths are still impossible

In any such family only \(o(M)\) paths can have length \(d=o(H)\) or less, for any such uniform bound d. Otherwise take a linear list and orient from a distinct T end on each. Stop at the first further visit to D, so the path still has an F edge. Indeed a newly terminating visit was flagged. The open portions now miss all D sites.

From these paths consider both the original truncated routes and the following two-prefix route. At a common **interior** visit join the prefixes of two paths from their distinct starts, provided the prefixes meet just there. This gives a proper C-ear through F since at least one of the incoming edges is on a flagged visit. All these routes cost at most \(2d\) steps. Choose a maximal family using each source index at most once and with pairwise disjoint open interiors. The selected routes to \(Z-C\) are \(o(M)\) by the exterior test, since their interiors avoid D. The others are \(o(M)\) by the arm test. All their starts are distinct. The original paths were edge-disjoint and each supplies at most one piece, so no repeated edge has been introduced.

Let U be the union of the **open** selected routes. Each unused path must hit U in its open part or it could be selected. Stop it at its first such hit. Two of these prefixes cannot meet before their hits. Otherwise trim them to a first common site with no earlier intersection, for instance minimizing the sum of their prefix lengths. Their two-prefix route would be available, missing U. Thus the new prefixes are private except for coincident hits.

If the set of hit sites is \(o(M)\), at most one unflagged arrival per site can be discarded. The remaining linear family has F on its last steps and misses the hit set before arrival. These private arms to sites off C violate the exterior test. Otherwise take one per different hit site and pair consecutive hits along each selected route, losing at most one per route. Join each pair of prefixes by the intervening segment of that route. This gives disjoint C-ears, of at most \(4d\) steps. Each contains F. A flagged arrival supplies it directly. At an unflagged arrival, the visit to that site on the selected route came from a different path and was flagged, so **both edges** of the selected route there are in F. This holds even at the join of two selected prefixes, since both their original visits must then have been flagged. The intervening segment has positive length. The resulting linear number of private short ears is impossible. This proves the assertion.

In particular the minimizing family has total length \(m\gtrsim MH\), by this argument and \(|T|\gtrsim M\). Indeed a contrary list whose mean length is \(o(H)\) has a linear number of such short paths. Also \(m\le 2n\) by edge disjointness and 2-degeneracy. There are only \(O(h+M)\) occurrences of sites of \(Y\cup D\) in the family. Use (3), at most one ordinary visit per Y site and at most \(2|T|\) end occurrences.

## 5. Reaching the cover a second time

Delete \(Y\cup V(C)\), disregarding the exceptional edges. Delete their exceptional sites as well if desired. Use as starts B the surviving sites of the minimizing paths and as targets the remaining vertices incident to F in the **original** opening. There are \(m-O(h+M)\) or more different starts by §4 and the visit rules. In particular \(|B|\gtrsim m\), because \(h+M=o(m)\) under the denial of (2).

Apply [the finite flow estimate](growth.md#2-a-finite-flow-estimate). Its expansion condition follows exactly as in [the marked comparison there](growth.md#3-short-access-to-an-unpaid-spoke). Every set avoiding the targets uses only edges passing the fixed test at its incidences, apart from disregarded edges. Restore all these incidences, including edges to the deleted vertices, and mark the outer boundary, the initial deleted sites, the marker ends and the exceptional sites. This costs the boundary and \(O(h+M)=o(m)\) further marks. The path packing gives \(\Omega(m)\) disjoint approaches of length
\[
                              O(\log(2n/m))=O(\log(2+H)).
\]
Trim at the last B visit. If exceptional sites were deleted, the resulting approaches avoid them as well. Thus no interior vertex lies on any minimizing path. At each reached target append one F edge. Its other endpoint y is in Y, specifically in its own \(Y_s\) or Z, because Y was deleted. As each target is different and lies outside Y, the extended paths Q have distinct starts, and are private except for their final sites. Each has length at most \(A=O(\log(2+H))\), with F on the actual last edge.

Discard any Q using an edge of the minimizing family. It must consist of that single edge because internal visits to the family were excluded, and this edge is incident with a Y occurrence. This costs \(O(h+M)=o(m)\). Every remaining Q starts at a unique interior site of a minimizing path. Its last point can be on that or another path, including at a D site.

## 6. Minimality controls every repeated destination

For one minimizing path P and one destination y, the number of Q starts on P with that destination is at most \(2A+1\).

* If y lies on P, a single Q can replace the section from its start to y. At y a formerly flagged visit still has two F edges since the last edge of Q belongs to F. An unflagged visit can stay unflagged. The start is outside Y and D. The path remains simple and has F. Hence every such start is within A steps of y in P order.
* Otherwise join any two such starts via their Q's through y. Replace the section between the starts by this path, flagging the new internal y. This is permissible even when y is on another path, is a site of C or is serving as an endpoint elsewhere. The two Q's are private off y, and their interiors meet no minimizing path. Thus the two starts have distance at most \(2A\) along P.

For **all** destinations in Z together the same \(O(A)\) bound holds per P. If two such starts are more than \(2A\) apart, remove the open middle and connect the two old outer portions separately to Z along their Q's. Keep just the new paths serving a T end. These start at their original T sites and end in \(Z\subseteq D-T\), possibly both at the same Z site. If a Q destination is already on the retained outer portion, stop there at the first hit of that destination from the T end. It was then an internal D visit, so the incoming edge lies in F. In all cases the new paths satisfy the rules with smaller total length. This proves the bound and disposes of \(O(MA)=o(m)\) high-band records independently of how many high bands occur.

## 7. The final circuit selection

Fix a remaining dyadic s. Split the minimizing paths at all \(D\cup Y\) occurrences, omitting those vertices. The remaining paths are mutually disjoint by construction. Subdivide into bins of logical diameter at most \(\sigma s\) for a sufficiently small **fixed** \(\sigma>0\). Their number is
\[
                        O_\sigma(M+h+m/s).
\]
Use the bipartite projection of bins against \(Y_s\). Each occupied pair costs at most \(2A+1\) of our Q's by §6. Keep one representative for each pair. This simple graph is a forest. Indeed a simple circuit has r distinct Q's with \(r\ge4\). Use the true Q's, one visit per actual label and the joining interval in each visited bin. All bin sites avoid all labels. A bin turn may have zero length. The open Q supports miss every bin and each other. Hence this is **one simple logical circuit**, with independent physical prices on its real slots.

Use just the r last F edges of the Q's in [the unit-toll inequality](unit_toll.md#2-keeping-the-entire-exterior). It is valid for this subclass even if additional F edges occur elsewhere on the cycle. The number of outside logical edges is at most \(r(A+\sigma s)\). But (2) of that note gives a lower bound \(c_2 r s\) for sufficiently large s. Choose \(\sigma<c_2/2\). Since \(A=o(H)\) and \(s\ge H/2\), this is impossible. No toll has been charged by the price of a clipped or artificially displaced path.

There are \(O(\log(2+H))\) bands left. The forest bound summed over them and §6 give
\[
   m\ \lesssim\ A\big((M+h)\log(2+H)+m/H\big)
       \ \lesssim\ (M+n/H)\log^2(2+H)+m\log(2+H)/H .
\]
If using \(h\le O(n/H+\log(2+H))\), the additional logarithm in h is absorbed since \(n/H\gtrsim M\) and \(H=O(M)\) by the first bank and [the large-price exclusion](arms.md#2-two-reductions-on-the-price-of-one-path). The last term is \(o(m)\). With \(m\gtrsim MH\), this contradicts our denial of (2).

This proof makes no assumption on the number of different large prices at an actual star. A circuit of an auxiliary graph is used physically only in §7 after checking all coincidences. The flag forest in §3 serves a different, purely combinatorial purpose. The bound still leaves logical orders large compared with \(M H^2/\log^2(2+H)\) and requires actual window data. It is independent of a finite first-failure test.
