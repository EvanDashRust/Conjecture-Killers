# Pass 358 — Cyclic socket repair and quantitative local-menu obstruction

28 December 2026 UTC. **Written arbitrary-contact comparison plus finite matching and arithmetic controls.** This advances the central-block case by a different route from the small connector catalogue. A cyclic matching repair of any number of well-separated bivalent ports creates a strictly smaller graph to which the one-defect comparison applies. Its forced dyadic cycle decomposes into exact physical paths or cycles in the original region. If the small local cycle menus have narrow total width, at least one repair is forced to use a long physical witness, at the scale of the separation. No smaller-singleton interval assumption is needed for this statement. It still does not supply an unrestricted vertex ceiling.

## 1. The separated sockets and their arbitrary number

As in [Pass 356](Pass-356.md), let X be a full ordinary body below the one-defect minimum N, S its real low core and G>=6 its terminal gap. Use one actual connected exterior Y with t>=2 contacts. Keep the contacts and their edges into Y, but omit all edges between contacts. Strip every contact with one incidence into Y and replace it by its unique inward socket. An unstripped contact is itself a socket. Write z_i=1 or 0 according as the contact is stripped or retained. Let K be the retained graph.

All sockets are distinct, of degree at least two in K, and every other site has degree at least three. The comparison below N shows that at least two sockets are bivalent. This holds for any contact count, not just three. The sockets are physically separated: any simple path in K joining distinct sockets, extended by the original stripped leads at its endpoints, either is a proper exterior passage or splits into such passages at other original unstripped contacts. Each proper passage has length at least G; none can be a core edge, since these were omitted. Thus

    dist_K(v_i,v_j) >= G-z_i-z_j >= G-2 = H >=4.               (1)

The argument works even when the path visits other inward sockets. It does not need a path to avoid all other sockets.

We will use the following abstract input, which also applies to a real central block when its actual bivalent route sites are this well separated. K is any finite simple connected dyadic-free graph of order below N, minimum degree at least two, with exactly r>=2 bivalent sites v_1,...,v_r, pairwise at distance at least H>=4. Other sites have their full minimum degree. Choose a subset J of q>=2 of these sites, leaving at most one bivalent unrepaired.

## 2. The cyclic repair

For each v_i in J name its two distinct neighbors a_i,b_i. Remove all the q selected bivalent sites and their incident edges. In any cyclic order on J add the q edges

    b_i a_next(i).

For q=2 these are two cross edges b_1 a_2 and b_2 a_1, between four distinct sites. We refer only to the abstract cyclic ordering of labels; the new edges are ordinary edges of the **comparison graph**, not actual edges claimed in X.

The pairwise separation H>=4 ensures neighbor sets are disjoint, no neighbor is another selected socket, and no cross edge between neighbor sets already exists: such an edge would give a path of length three between the selected sockets. Hence the repaired graph is simple. Each neighbor has lost and gained exactly one edge, and every other surviving site's degree is unchanged. It has at most one bivalent and order |K|-q<N. Connectivity need not survive; each surviving component with minimum degree at least two and at most one bivalent already has the one-defect comparison license. It follows that the repaired graph contains a simple dyadic cycle C. C must use a nonempty set of newly joined edges, because the old part is an actual subgraph of K.

Let D=|C| be the dyadic length and k the number of its new edges. Deleting those edges from C leaves k nonempty vertex-disjoint old paths. Their endpoints are the half-edge neighbors at the selected sockets, all distinct. Restore the relevant original lead from each such endpoint to its old socket. The resulting actual subgraph in K has maximum degree two: the old path interiors are disjoint, and at each restored socket at most two restored lead edges meet. Its components are simple paths between distinct restored sockets or simple cycles, with no artificial nodes or edges. Their exact total physical length is

    D-k+2k = D+k.                                             (2)

If an old path joins neighbors of two different sockets, it gives an actual path segment from one socket to the other of length at least H. After restoring all legs, its containing component is either a physical path containing that segment, or a physical cycle containing both sockets, of length at least 2H (the two arcs between them are each at least H). In any such case D>=H-1, since the old path alone has length at least H-2 and at least one new edge occurs on C.

If every old path instead joins a_i to b_i at the same socket, then every visited socket must use both its new incident edges. The new edges on the socket quotient form a single cyclic ordering, so every socket in J and every new edge must be visited, including when q=2. The restoration consists of q vertex-disjoint simple cycles C_i through their named sockets. Writing c_i for their actual lengths,

    D = sum_{i in J}(c_i-1).                                   (3)

Thus there are precisely two modes: an exact all-local sum of cycle lengths minus one, or a nonlocal real path/cycle assembly with total length D+k. This conclusion, including the count of components, is independent of the parity or degrees of other vertices.

For two repaired sockets there is a more explicit list:
* One new edge on C: a physical path between the two sockets of length D+1.
* Two new edges on C and crossed old paths: a physical simple cycle containing both sockets of length D+2.
* Two new edges and old paths on the same socket sides: two vertex-disjoint physical cycles, one through each socket, with lengths summing to D+2.

All alternatives have the exact total in (2). They do not assume independent routes through an arbitrary central block. In the all-local case with two sockets the same old paths also produce the same dyadic cycle for the other cross matching; thus testing both matchings is not necessarily two independent obligations.

## 3. The short local menus and a narrow-width obstruction

Take any integer h with 3<=h<=H. For each bivalent site v_i let A_i(h) be the set of integers c-1 for actual simple cycles of length c<=h containing v_i in K. Such a cycle avoids all the other sockets. Moreover any two selected such cycles are disjoint: the distance from any vertex of a cycle of length c to its named socket is at most floor(c/2), and because the shortest socket-to-socket distance is >=H, for two cycles of length at most H we need a strict bound. For odd H this follows since 2 floor(H/2)<H. For even H, an avoiding graph has no cycle of dyadic length but may have even length H; to avoid the equality issue, take h<=H-1 whenever H is even. Equivalently throughout the exact converse below use 2 floor(h/2)<H. Under this strict inequality the distance between cycles is positive. More generally the distance bound for any two actual witnesses is H-floor(c_i/2)-floor(c_j/2). 

For a repair J, a comparison cycle that is entirely local with all c_i<=h exists at dyadic length precisely when the Minkowski sum

    sum_{i in J} A_i(h)

contains a dyadic. Necessity is (3). For sufficiency, choose the indicated actual cycles through each v_i; disjointness just proved allows removing their two legs at each v_i and joining the remaining paths by the chosen cross edges. This is one simple comparison cycle, of the stated length. If no such sum is dyadic, the forced C of Section 2 must yield either a nonlocal path/cycle assembly or a local witness of length >h. In both cases (2) or (3) gives a genuine exact arithmetic relation; we are not merely finding an arbitrarily long path already guaranteed by distance.

Now assume r>=3. In this case each of the r+1 repairs on the full set of sockets or on all but one socket is valid, even with triangles at the neighbors, since no loop repair is needed. If all menus A_i(h) are nonempty, put

    m_i=min A_i, M_i=max A_i, m=sum m_i, M=sum M_i, W=M-m.

**Claim.** If W<min_i m_i, at least one of these repairs has no all-local short dyadic cycle. This holds even if every full integer interval [m_i,M_i] is allowed in place of its actual menu.

Suppose not. Let P be one dyadic in the full sum, so m<=P<=M. For the repair omitting i let P_i be a dyadic in the remaining sum. But

    P_i <= M-M_i = m+W-M_i < m <= P,

so P_i<=P/2. On the other hand P_i>=m-m_i. Sum over i to obtain

    (r-1)m <= rP/2 <= r(m+W)/2,
    W >= (r-2)m/r.

This is incompatible with W<min_i m_i<=m/r for r>=3. The proof uses no assumed equality of the local scales, and no comparison on a weighted or virtual cycle. If any menu is empty, the full repair already has no short all-local witness. Therefore for arbitrary r>=3 we have the dichotomy:

* some bivalent-socket short-cycle menu is absent, or the menus together have narrow width W<min m_i: a repair has an exact dyadic relation with a nonlocal real path/cycle assembly or a local cycle longer than h;
* or the short local menus are collectively broad, with W>=min m_i (a disjunction, not an automatic interval).

Taking h as the largest integer <=H with 2 floor(h/2)<H puts the long witness at the separation scale. A complementary constraint if all repairs admit short local dyadics is useful beyond the narrow case. For a full-sum power P with M<2P, every i has either M_i<=M-P (its omission can still reach P) or m_i>=m-P/2 (its omission must drop to at most P/2). This follows from P_i<=M-M_i and P_i>=m-m_i. Thus the local-only escape permits only small or large menu sites relative to the selected power, not arbitrary intermediate sites.

This is a certificate opportunity for arbitrarily many separated actual defects. It is not a proof that their local cycle menus are narrow in every central block, nor that the long physical assemblies already contain dyadic cycles in K.

## 4. A direct pair comparison and a triangle splice

When r is two or three, choose any two sockets at distance at least H>=4. Identifying them yields a simple graph, merged degree four, at most one bivalent, and strictly smaller order. A dyadic in that comparison graph must use the merged vertex with its two edges leading to different original sockets; otherwise it would already exist in K. Opening this vertex therefore gives a true path between the sockets of dyadic length. Adding a direct edge instead also gives a simple one-defect comparison of order below N. A dyadic must use the new edge, giving a true pair path of length one less than a dyadic. These two separate comparisons do not say the powers are equal, and neither path need avoid other retained sockets.

For a further actual local reduction, suppose a bivalent socket v is on a triangle with neighbors a,b, both of degree three in K. Let x,y be the respective neighbors outside that triangle. Square exclusion forces x!=y, and x,y cannot be adjacent (x-a-b-y-x would be a square). These outside neighbors are not other bivalent sockets by H>=4. Remove the whole triangle and join x to y by a single edge. Every surviving degree is unchanged. The connected smaller simple graph has exactly r-1 bivalent sites. If it has a dyadic D, it uses the new edge; restoring it by either of the two physical routes

    x-a-b-y     or     x-a-v-b-y

gives two actual simple cycles of respective lengths D+2 and D+3. If r=2 the comparison forces this conclusion outright. This differs from simple suppression at a nontriangular socket, which restores an odd D+1 cycle; at a triangle socket suppression by an edge already present would not be legal.

For r=3, a dyadic-free spliced graph is a smaller two-deficient connected chain. Under the **stronger smaller-singleton hypothesis of Pass 357** its remaining two socket menu with stripped leads has base interval [l,2l+a0], a0=3-z_i-z_j. Every actual base path either lifts with no change or has both lifts of increments two and three, according to whether it uses the new edge. In the genuine gap setting l>=G-3. Use returns P in S avoiding the third original contact if unstripped and otherwise all returns. Define

    A = { y in P : y-2 in P or y-3 in P }.

If p+y is dyadic for a base price p in the interval and y in A, choose return y for an unchanged path and choose one of y-2,y-3 with its corresponding lifted path otherwise. This makes a physical dyadic cycle in X. Therefore the following condition is impossible for a dyadic-free spliced graph:

    A nonempty, max A-min A <= 2L+a0-2,
    max A > 2 min A-a0-3.                                      (4)

Indeed its forbidden translated intervals form a contiguous integer union since l>=G-3>=2L-3, and the common band endpoint test is the same as Pass 357. This implies the consecutive near-dyadic socket cycles D+2,D+3 when (4) holds and the triangle neighbors are cubic. It is a conditional obligation, not a contradiction for general K.

## 5. Finite controls and degree restrictions

The [control](Pass358Control.js) checks all half-edge matchings on every nonempty subset of a cyclic repair's edges through q=7. After retaining only alternating connected circuits, it tests the exact restoration degree and length, and the fact that a fully local pairing has to use all selected sockets. Across q=2,...,7 there are 90,939 circuit records, exactly one fully local connected pairing per q. This is a complete abstract matching control, not a search over actual K. It also evaluates 1,248,936 narrow integer interval-menu instances with r=3,...,6, minima 1,...,7, and total widths strictly less than the smallest minimum. Of them 269,177 admit a full-sum dyadic; none can also admit all r deletion-sum dyadics. These tests use the interval relaxation and do not presume actual graph realization.

A collaborator independently screened the remaining Pass 357 finite profiles by actual physical degree; we reproduced the counts. All twelve two-deficient survivors have the third contact unstripped, nondeficient in K and separating the two selected contacts in S. It has at least three outside incidences and at least two core incidences. Nine records require degree >=5, two >=6, and one >=7. More generally any such no-return branch of Pass 357 requires degree >=5 at any cutoff. The core separates there into exactly two components, one containing each original terminal: every core vertex is on a simple terminal-to-terminal path and a component with neither terminal would require repeating the separating site.

The maximum-degree-three and maximum-degree-four necessary screens leave 12 and 62 labelled records respectively; all are three-deficient. In the cubic slice all three sockets are stripped and bivalent. Eleven and 59 of those records respectively have an odd-socket-cycle obligation from Pass 357. This degree screen counts necessary interfaces, not full graphs. For the triangle splice condition (4), among the 74 surviving three-deficient labelled records with L>=3, 21 profiles imply 22 triangle-socket obligations if the two triangle neighbors are cubic; the control checks 90,028 base-length arithmetic cases through 4096. None of the eleven cubic-X labelled records with L>=3 passes (4), so that finite cubic slice is not eliminated by it. The exact data are retained in the [receipt](Pass358Control.json). No new Lean result is claimed.

## 6. Connection to central exit gaps and next target

Mabel's new [commit f036b65](https://github.com/EvanDashRust/Conjecture-Killers/commit/f036b65d238f52a10731202e3cd366c4b8af2caa) strengthens yesterday's central diameter argument in [central_exit_gap.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/f036b65d238f52a10731202e3cd366c4b8af2caa/Research/Erdos64/work/astra63/central_exit_gap.md). Under the smaller noncentral chain interval tests and previous damaged-offset inputs, for G>2L+36Hd (here her H=100000), exceptional central blocks carry a positive fraction of contact directions: T<=2300 B. A block is exceptional either because two actual exits have distance >d, or because a new true large path-length gap with low cutoff <=2d occurs between two of its nearby exits, witnessed by a real exterior interval. The new physical diameter bound is G<=2L+36H max(1,Delta). Her theorem does not declare the new multidefect region an ordinary body.

Sections 1-3 here apply directly to separated bivalents in actual regions without the ordinary-singleton license, complementing that exit-gap descent. In the nearby-exit branch, the additional bivalent sites can be carried by the new core or by its exterior. A useful next step is to localize those marked sites: every marked site near a terminal but outside a new low core has a route of length <=d to some core contact; two distinct contacts in the same exterior cannot both be that close when the new gap is >2d. The disjoint short contact neighborhoods may allow a marked, rather than ordinary, descent. This needs to be established with the actual cut, degree and path tests and is not claimed here. For the separated branch, the broad-local-menu escape of Section 3 and the nonlocal exact-length assemblies are the new targets; merely enumerating larger small interfaces would not close the ceiling.

Unrestricted ceiling remains open.
