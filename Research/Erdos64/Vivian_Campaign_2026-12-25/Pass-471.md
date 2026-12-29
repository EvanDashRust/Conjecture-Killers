# Pass 471 — Narrow two-track prices require active cross-track endpoints and real return contacts

29 December 2026 UTC. Mabel's new [whole movement-width estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/movement_width.md) and [narrow price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/narrow_prices.md) reduce superpolynomial physical prices to a local two-path price ratio J. This pass removes the shared-end case completely, removes all unused nonbare same-track slots from the controlling endpoint count, and gives exact deficit and crossing requirements on a shortest pair of actual tracks. We use the previously written ordinary comparisons, with their computer-assisted dependencies. We do not assume V or W.

## 1. Actual data and the shared-end case

Use a rigid opening of an ordinary body below the one-defect order N. Write R_0 for its simple 3-connected logical completion and e for its virtual marker at the two bivalent terminals of the actual body. Take the designated nonbare slot g from Mabel's new theorem: every other nonbare slot can appear on some logical cycle through e,g, not necessarily the same cycle. Let F be the physical graph after omitting the marker and removing the open interior and all edges of g, keeping its two anchors. The menu V consists of total physical lengths of two vertex-disjoint terminal-to-anchor tracks in either pairing, with the common-end trivial path convention. Let

    t=max V, m=min V, w=t-m.

No virtual marker or removed-slot edge is used in these prices. Fix a *minimum* linkage, not necessarily a maximum one.

Suppose e,g share an anchor x. The marker ends in R_0 have degree three by [physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Write y for the other marker end, z for the other g end and h for the third slot at x. Slot h must be bare: a logical cycle through e,g cannot also use h at x, and all other nonbare slots are compatible with e,g. Thus deleting x from F removes just its remaining one bare edge. The resulting graph is the physical expansion of R_0-x, which is 2-connected since R_0 is 3-connected; restoring the serial two-contact expansions preserves 2-connectivity by the one-deletion test. Its two prescribed terminals are y,z. Both have degree at least two: y retains its two physical incidences, and z retains its other at least two logical slots. All other sites have full degree except possibly the far endpoint of h, which has lost just one incidence and retains degree at least two. This endpoint is distinct from y,z by simplicity of R_0. All other raw interiors are intact.

The whole menu V is now exactly the y,z path menu in that smaller graph. The [one-spare detour theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/spare_detour.md) gives t>=2m. Consequently

    t/(1+w) <= 2.                                      (1)

This eliminates every shared-end instance from the growing narrow-price obstruction. If an incompatible nonbare h is present, it already belongs to Mabel's separate incompatible-slot branch; we have not silently included it here.

Henceforth e,g have four distinct ends. F has degree at least two at these four ends and full degree at every other site. Indeed a g anchor retains at least two other logical edges, and the virtual marker ends were already bivalent in the physical body.

## 2. Remove all same-track active endpoints from the price obstruction

Orient the chosen minimum tracks P,Q from the e ends to the g ends. Position along either rail means the original physical edge count along its chosen minimum-price realization. In particular their positions have integer coordinates. A path in a private slot traverses the whole slot or does not enter it; its interior is private. The paths therefore project to two vertex-disjoint simple logical tracks. They use true minima on every slot: otherwise that slot could be shortened independently in the minimum linkage.

For any nonbare serial slot with k>=1 raw ordinary terms and u actual unit costs, its extrema d,p satisfy

    p-2d=sum_{i=1}^k (p_i-2d_i)-u >= 2k-(k+1) >= 0.    (2)

Here p_i-2d_i>=1+gamma p_i, hence >=2 integrally, and u<=k+1 including identifications. Each slot so used supplies variation at least one by the ordinary detour/one-unit theorem. All present slots in the linkage may be varied independently. Thus at most w nonbare slots are on these two tracks. Their logical anchors account for at most 2w marked sites.

Consider any *unused* nonbare slot with both anchors on the same track. Put a,b for its positions on that track and s=|a-b|>0. The entire slot is private off the two chosen tracks. Replacing the intervening span by its minimum proves d>=s, since the linkage was minimum. Using its maximum and (2) instead increases the total linkage price by at least s. Any set of such chords with mutually vertex-disjoint closed spans on each rail can be used at their maxima simultaneously on the two rails; thus their summed spans are at most w. This is true even if there are many other slots with identical lengths, as only their actual private interiors are used.

On each rail choose a longest remaining chord span, remove all intervals intersecting it (including touching), and continue. Every removed interval has length at most the chosen span, intersects it, and lies in the interval enlarged by the chosen length at both ends. A chosen span of integer length s covers all endpoints of those removed chords within at most 3s+1<=4s integer positions. The chosen spans on both rails can all be used simultaneously and their total length is at most w. Hence

    number of distinct anchors of unused same-rail nonbare slots <= 4w.       (3)

This is a *vertex count* even at arbitrarily high degree; the number of different chords with these endpoints need not be small.

Let Z_hard be the set of distinct logical endpoints of the remaining nonbare slots other than g: the slots not on P,Q and not unused chords of one rail. Every such slot either joins the two rails or has an endpoint outside their union. No other kind remains.

Keep all skeleton vertices but just the bare logical edges, omitting e and g. This is an actual dyadic-free physical subgraph, since each bare edge is an original edge. In its simple 3-connected host R_0 all stars are intact except at the four marked ends and the endpoints of nonbare slots. Applying [embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/embedded_loss.md) with (3) and the used-slot count gives, for its absolute unevaluated constant C,

    |R_0| <= C(5+6w+|Z_hard|).                           (4)

The three-neighbor host hypothesis is at this actual order below N. No added marker edge is used physically.

On a maximizing linkage, the total maxima of all raw ordinary occurrences used are <=2w: their independently available widths are each at least half the raw maximum. The total actual unit charge is at most the number of logical edges used plus their raw occurrence count, at most |R_0|+2w. Therefore

    t <= |R_0|+4w,
    t/(1+w) <= C' (1+|Z_hard|/(1+w)).                   (5)

One can choose among minimum linkages the one minimizing |Z_hard| in (5). This gives a concrete necessary condition on any sequence with unbounded narrow ratio: it must have linearly many **distinct** hard active endpoints, |Z_hard|=Omega(t), not merely linearly many raw occurrences or unused chords along one rail. In particular if every nonbare slot either belongs to the two shortest tracks or has its endpoints on the same one, then the narrow ratio is bounded by an absolute constant, without a degree bound. More generally if a constant bound |Z_hard|=O(1+w) holds, it suffices for the same conclusion. Together with (1) and Mabel's incompatible-step result, this removes the single-rail explanations of superpolynomial prices.

For a direct reformulation of the narrow price theorem, put Lambda=max(2, |Z_hard|/(1+w)) over its eligible disjoint-end problems, minimizing over each shortest linkage first. Take Lambda=2 if no such instance exists. Equations (1),(5) give J<=C'' Lambda; substituting into Mabel's theorem proves

    log(2+physical price) <= C''' (log(2M)+log^2(2Lambda)).         (6)

We have not bounded Lambda unconditionally. It can be large because of active slots off both rails or across them. In particular we do not assert that counting only slots on a chosen linkage would control this parameter.

## 3. A fixed short connector or a small cut forces a broad menu

There is a separate incidence constraint in F itself, not requiring the slot census. Use any physical path A from an e end to a g end occurring in at least one valid two-track linkage. Put a=|E(A)|. In F-V(A), let K_A be the connected component containing the remaining two terminals. They are distinct and connected by the paired track. Define k_A to be its site deficit with those remaining terminals regarded as roots: their positive shortages below degree two, plus every other site's positive shortage below degree three. Let d,p be the true extrema of their simple path menu there. These choices are independently usable with A, so d+a>=m=t-w, p+a<=t and p-d<=w. The [site-deficit comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/5282560b57cde034d5cd1fe032079b4e59cc4b69/Research/Erdos64/work/astra63/site_deficit.md) holds for this connected physical graph of order below N, even with terminal leaves. It gives p>=2d+1-floor(3k_A/2). Hence

    t+1 <= a+2w+floor(3k_A/2).                         (7)

Every charged unit can be paid by an actual incidence from the removed path A to K_A; all other incidences of the component are preserved, and only its designated roots could already be bivalent in F. So k_A is at most that boundary edge count, and is at most twice the number of distinct boundary sites on the component side. The latter uses connectedness and the fact that it has two distinct designated roots: no site is isolated, and a nonroot can have deficit at most two.

For example, if an e end s and a g end z are joined by a bare direct edge, take that edge for A. Such a link can be extended because R_0-{s,z} is connected, and its path between the other e,g ends expands physically. The physical F degree of s is two, so the number of edges from {s,z} to the surviving component is at most deg_F(z). In this case

    t <= 2w + floor(3 deg_F(z)/2).                     (8)

Thus short bare connectors into bounded-degree g ends cannot realize the narrow obstruction; at any such connector surviving a large narrow ratio the opposite anchor must have large actual degree. More generally (7) applies to every extendable short path regardless of its logical shape.

For the particular minimum pair P,Q, let k_P denote the deficit after deleting Q and taking the component containing P, and k_Q vice versa. The actual path P is now shortest in that component, because any shorter path would shorten the minimum linkage. Its maximum extension differs by at most w. Applying the same comparison separately to each yields

    |P|+1 <= w+floor(3k_P/2),
    |Q|+1 <= w+floor(3k_Q/2),
    k_P+k_Q >= (2/3)(t-3w+2).                            (9)

Here |P|,|Q| mean edge lengths, whose sum is m=t-w.

Let D run over the connected components of F-(V(P) union V(Q)) meeting *both* tracks, and let r(D) count their actual edges to the two tracks, with multiplicity of incidences. Let c be the number of actual direct P-to-Q edges. The component of F-V(Q) containing P consists of P and every off-track component meeting P; the only lost edges there run from Q to P or to a mixed component. The symmetric assertion holds for deleting P. Therefore (9) implies

    2c + sum_{mixed D} r(D) >= (2/3)(t-3w+2).           (10)

The sum of distinct component-side boundary-site counts in the two deletion tests is at least (t-3w+2)/3. The counts may include the same physical component on both sides, but never count an incidence as two different deficits within one test. This is genuine cross-contact pressure at a narrow linkage, unrestricted in degree. It is not a claim that these contacts admit a disjoint-path matching of that size.

## 4. Direct bare rungs have monotone order, and every interior one requires a bypass

In the disjoint-end setting, use the shortest P,Q from above. Both paths are induced in F: a physical chord on a single track would shorten that track without touching the other. Consider two direct edges P_i Q_j, P_{i'} Q_{j'} between distinct anchors on both rails, where i<i',j>j' in oriented physical price positions. They give two disjoint switched tracks, by taking the earlier P prefix to the later Q suffix and vice versa. The total becomes

    m+2-(i'-i)-(j-j').

Minimality forces the sum of the two positive integer spans to be at most two, hence exactly two. The original adjacent rail segments and the two direct edges would then form a physical square. Thus no such strict inversion exists. Ordering by P positions, and by Q positions at ties, every direct cross edge is monotone. This includes repetitions of an endpoint; it does not assert that all such edges form a matching.

Now take a direct rung xy between interior **logical** anchors of P and Q. These are real unit edges between logical anchors, not necessarily globally bare slots (a nonbare expansion may itself contain a direct edge). An interior vertex of a private slot cannot contact another track. Deleting x,y in R_0 leaves a connected graph. The earlier vertices of the two tracks and their later vertices are both nonempty. There is a path between those sets avoiding x,y; along that path choose consecutive track contacts in opposite sets. The segment between them has no other track site internally. It does not use e or g, since these join two earlier ends or two later ends, respectively. Expand it physically; its interior remains off the selected tracks. If it were a direct physical edge it would either be a same-track chord or be inverted with the original rung, both already excluded. Hence an actual off-track component D contains the open interior of such a bypass. Its contacts on the rails are either on the same rail on opposite sides of the rung, or on different rails inverted with the rung.

Here is a quantitative bound on how far one component can serve. For any component D of F minus the tracks, let r_D count all its actual incidences into the tracks. Between any two distinct contacts u,v consider the connected subgraph consisting of D and u,v, retaining their incidence edges into D but no other rail vertices or rail edges. Its site deficit is <=r_D. Indeed a lost incidence at an interior site counts at most one, and each selected terminal is incident to at least one retained edge; its possible leaf deficit costs at most one, covered by its own retained incidence. No other original deficient site is in D. Use site deficit again.

* If both contacts lie on one rail at separation S, its actual u,v path menu through D has min d>=S and max p<=S+w, because this is a single-ear reroute of the minimum linkage. Thus S<=w-1+floor(3r_D/2). In particular the entire contact span of D on either one rail is bounded by this quantity (if there are at least two contacts there).
* If they are inverted with a direct rung xy as described, write S for the sum of the two rail separations to the rung's anchors. Every actual D-ear price h gives a switched pair with total m+h+1-S. Therefore 0<=h+1-S<=w, giving d>=S-1 and p<=S+w-1. Site deficit now gives S<=w+floor(3r_D/2).

Set H_D=w+floor(3r_D/2). For any actual matching of direct interior rungs (distinct anchors on each rail), one component D can bypass at most 5H_D+1 of them. The same-rail bypasses have corresponding distinct positions within the contact span on P or Q, contributing at most H_D on each. For cross bypasses, each corresponding P position lies within H_D of some P contact of D, and all its P contacts have span at most H_D (a single contact has zero span). Those positions therefore lie in an integer interval of length at most 3H_D, giving at most 3H_D+1. Summing covers all roles. By the 3-connectivity bypass argument every interior matched bare rung must be served, so its matching size obeys

    # interior matched direct rungs <= sum_{off-track D} (5H_D+1).             (11)

This is only a coverage inequality; a large shared component or numerous components can still pay it. It makes explicit why a giant "rigid ladder" of just direct monotone rungs with no off-track returns cannot realize the narrow obstruction. No property of an arbitrary weighted shortest-path graph has been substituted for physical degree accounting.

## Status and controls

The new obstruction for superpolynomial pricing is disjoint marked edges with Omega(t) distinct endpoints of active slots outside the shortest two rails or between them. Such a configuration also needs the genuine cross-contact pressure (9)–(10), and direct bare rungs must be monotone and supplied with bypasses according to (11). The bound (6) is conditional on the new parameter Lambda; it neither bounds M independently nor establishes an unrestricted counterexample ceiling. The previous actual-ring bound [Pass 470](Pass-470.md) remains conditional. The shared-end and fixed-connector restrictions need no raw V/W comparison.

The separate [controls](Pass-471-controls.js) test minimum two-path linkages in synthetic weighted simple 3-connected graphs, the actual signed swap and span arithmetic, existence of the topological bypass, and the one-spare/fixed-track inequality numerically. [Receipt](Pass-471-controls.txt). They are not tests of the ordinary detour comparison on synthetic weights, nor a formal Lean verification of any cited dependency. No proof or counterexample is claimed.
