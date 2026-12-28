# Pass 387 — Exact quotient-and-peel replacements for irreducible first departures

28 December 2026 UTC. Written finite reduction and independent synthetic graph checks. Mabel's new first-departure theorem reduces the problem to an explicitly bounded but unevaluated screen of ordinary bodies. This pass improves the **passing proper departure** part of that screen. Instead of testing only an arbitrary catalogue of smaller graphs, it gives a complete direct algorithm for strict literal subgraphs and for subgraphs of any supplied terminal-preserving vertex quotient, with exact cycle/terminal-menu witnesses. Merging one group of high vertices yields a stronger necessary obstruction in a least failed singleton: every degree-safe group must contain a true exterior power passage or an incompatible switched terminal price. These are real graph reductions, not an assumption of synthetic menu dominance. No global upper bound or counterexample follows yet.

## 1. The actual strict replacement comparison

Use Mabel's [first-departure screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/68c322e23444777c78dcd398a351d2d37bc1bb2a/Research/Erdos64/work/astra63/first_departure.md). Let Y be an actual two-terminal ordinary body with bivalent ports s,t, all other vertices of degree at least three, simple, connected, dyadic-free, below N. It may be a **passing** body (raw menu L(Y) has a weak singleton interval) sitting privately in an order-then-edge minimum failed root. Its own failure may instead be a raw gap or longest-cycle linkage test. Write n,e for its order and number of edges. If proper, its two outer joins have total paid unit cost j in {0,1,2}.

A real connected simple dyadic-free graph Z with exactly two distinct bivalent ports and all other sites full gives a strict replacement for that interface whenever, for some j' in {0,1,2},

    L(Z)+j' subset L(Y)+j,
    (|Z|+j', e(Z)+j') <_lex (n+j,e+j).                   (1)

Order comparison and exact physical joins are as in the cited theorem; a connected chain is permitted, as a smaller genuine ordinary chain below N. In the full least failed singleton, replacing the occurrence preserves all crossed prices by inclusion, and no new dyadic crossing is created. At unchanged root order the edge tie-break applies. In particular a strict subgraph or strict smaller quotient with raw menu inclusion works for **every** old join cost by choosing j'=j. The candidate itself need not fail the singleton test for this argument. A failed raw singleton is never dropped from a global screen merely for having convenient outer joins.

We retain the exact raw menu, not only extrema, parity, or the strongest contained interval. All checks on candidate graphs below must regard real edge lengths, not logical slot counts.

## 2. Complete strict literal-subgraph filter by pinned peeling

Pin s,t and their two original incident edges each. To test whether Y has any strict connected subgraph with these bivalent ports and all its other retained degrees at least three, perform the following graph operation.

For each edge e0 not incident to either pinned port, delete e0. Repeatedly delete any nonport vertex with current degree below three, together with its incident edges. If either port loses an incidence, discard this branch. At the end, if the ports lie in different components discard the branch. Otherwise keep just their common component.

If this operation succeeds it exhibits a real connected subgraph of the right degree type, with dyadic-freeness and raw menu inclusion inherited from Y. It is strictly smaller in order or at equal order in edges because e0 has been deleted. By (1) it eliminates a proper passing departure at all three old join costs, taking j'=j. No arbitrary new body or re-embedding is needed.

Conversely suppose a strict connected subgraph W of the required degree type exists. The ports have degree two in Y, so W necessarily retains every original edge incident to either. Since Y has no isolated vertices, W omits at least one original nonpin edge e0 even if it strictly decreases only the vertex set. Start the deletion with that e0. No peeling step can ever delete a vertex of W: induction shows each nonport vertex in W retains its at least three W-incidences. Both pinned stars persist, and W keeps the ports connected. Thus that branch yields a strict qualifying subgraph (possibly larger than W). This proves completeness for literal strict subgraphs, not just a heuristic of deleting high-high edges.

Using a degree queue, each test is O(n+e), so the whole filter is O(e(n+e)). It implements the pinned-deletion obstruction of [Pass 364](Pass-364.md) as a direct finite screen for proper passing departures. The algorithm does not require enumerating 2^e subgraphs. It does not decide whether a smaller graph **not** a subgraph is available.

## 3. Exact spectrum of identifying a group of internal sites

Let U be any set of at least two internal vertices of Y, avoiding both ports. Form the simple quotient G_U by identifying all of U to one vertex z, deleting resulting self-loops, and coalescing parallel edges. All original vertices outside U are distinct. This is an actual proposed graph construction; it is not asserted to preserve avoidance or terminal paths automatically.

### Degree test

For any w outside U, let a_w=|N_Y(w) intersect U|. Its new degree is

    d_(G_U)(w)=d_Y(w)-max(0,a_w-1).

The new z has degree |N_Y(U)-U|, the number of distinct original exterior neighbors. Hence degree type is preserved exactly when this last degree is at least three, each original nonport exterior vertex satisfies its induced degree bound, and both ports have at most one neighbor in U (their original degree is two). In a singleton-pair identification with U={x,y}, this specializes to every common neighbor other than x,y being full of degree at least four and not a port, and the merged degree being at least three. It handles adjacent contractions as well as nonadjacent identifications. For square-free Y the common-neighbor count of two vertices is at most one, but no such simplification is needed in the formula.

### Exact cycle spectrum

For any old simple graph, the cycle-length set of G_U is **exactly** the union of

* old simple cycle lengths of cycles meeting at most one vertex of U;
* lengths at least three of simple x-y paths in Y, for distinct x,y in U, whose internal vertices all avoid U.

To prove this, a quotient cycle avoiding z is an unchanged old cycle. A quotient cycle through z has two different exterior neighbor incidences at z. Choose old preimages of those two incidences. If they use one old member of U, the cycle lifts to an old simple cycle visiting just that member. If they use different x,y, opening at z lifts to an old simple x-y path, all internal vertices outside U, of exactly the same length. Conversely each listed old cycle maps to a simple quotient cycle; each listed path of length at least three does also. A length-two path through a common neighbor would not be a simple cycle after coalescence, which is why it is omitted. Old cycles with two or more U sites need not survive and are not included by default.

For dyadic-free Y this proves the exact test

    G_U is dyadic-free
    iff no real exterior x-y passage between different U members
        has any power-of-two length >=4.                          (2)

It is not enough to test the induced graph outside U alone, nor is it necessary to forbid paths between x,y that traverse another vertex of U (they would repeat z).

### Exact terminal menu

Similarly the entire simple s-t menu of G_U is the union of:

* old s-t path lengths of paths meeting at most one member of U;
* all sums of lengths of **vertex-disjoint** original paths from s to x and t to y, with x,y distinct in U, both avoiding all other U members internally.

Indeed a new terminal path through z either uses the same old preimage on its two incident edges (an old lift), or uses two different preimages (a switched path). The split pieces in the second case have disjoint vertices, because the exterior part of the quotient path is simple and avoids z, and x,y are distinct. The converse lift is exact: concatenate the two supplied exterior paths at the merged vertex. Their two lengths add without a new bridge edge. Disjointness includes the other port and every vertex of the other piece; a path reaching the other port early cannot serve as one half.

The old-lift part is contained in L(Y) automatically. Thus

    L(G_U) subset L(Y)
    iff every switched disjoint pair-sum is already in L(Y).       (3)

Both sides use actual raw lengths including the lengths at all chosen physical slots. Equations (2)–(3) give a complete direct test for this particular quotient, without testing every smaller labelled graph. A passing group quotient of the degree type is connected (identification preserves connectivity), dyadic-free, and strictly smaller in order by |U|-1. It is therefore a real strict replacement, covering all join costs unchanged. Under the comparison with N it may be a chain rather than a rigid ordinary body; this does not obstruct the replacement.

The spectrum identities also let a screen compute the switched pairs explicitly by finite path-mask packing, or just compute the actual quotient menu and compare, as independent implementations. The latter can be exponentially costly for a big graph; it assumes no closure of an arbitrary numerical sumset.

## 4. Complete subgraph search inside a supplied quotient

The quotient alone need not pass (2) or (3); in particular an identification can create a dyadic which disappears after a subsequent genuine deletion. We can still search **all subgraphs of the supplied quotient** for a qualifying replacement, without enumerating every edge subset blindly. This works for any partition of internal vertices into prescribed disjoint identified groups, not just one group; in that case we check the quotient cycles and menu directly instead of combining the single-group formulas. Arbitrary uncoupled new labels are not introduced.

For fixed old/new joins j,j', put

    A = { l+j-j' : l in L(Y), l+j-j'>0 }.

A qualifying new raw menu must be contained in A and satisfy the measure condition in (1). If a port degree in the quotient has dropped below two, no subgraph can restore it. Identification of internal vertices cannot increase a port's degree, so any retained port star must have exactly two edges.

The following finite **branch-and-peel** search is complete for subgraphs of this one supplied quotient.

1. Perform the maximal pinned peel of Section 2, then keep the component containing both pins, or reject if the pins lose degree or disconnect. The same induction as above shows no valid replacement was lost.
2. If the retained graph has a simple dyadic cycle, select one actual such cycle as a conflict certificate. Every valid subgraph must omit at least one edge of this cycle. Branch once on each edge of the certificate not incident to a pinned port, deleting it and repeating.
3. Otherwise if a simple terminal path has raw length outside A, select one actual such path. Again any valid subgraph must omit at least one of its edges, so branch on all its nonpin edges and repeat.
4. If no cycle/path conflict remains, test (1). If strict, return this graph as a witness. If not strict, branch on all nonpin edges: any strict subgraph of the current connected full graph must omit at least one such edge. If the conflict certificate has only pinned edges, no branch can succeed.

Every recursive move deletes at least one edge and can also peel vertices, therefore the recursion is finite. In every nonterminal branch, any valid target subgraph W of the current graph avoids at least one of the listed edges; the correct branch continues to contain W after peeling. This is true for an actual path of a forbidden price as well as an actual cycle: deleting some vertices so as to destroy that path necessarily deletes an incident path edge. Thus by induction no valid W is lost. Conversely any returned witness has its actual cycles, exact menu, degree and measure checked, so has no spurious reductions.

This procedure can discover strict replacements even when the unpeeled quotient fails the raw degree criterion, or contains a newly created dyadic, or has extra terminal options not in the old menu. It is more than checking a safe isolated pair contraction. For candidate enumeration of proper departures, one may test the literal filter first; then selected pairs and larger groups, or all finite partitions, with branch-and-peel for each j,j'. Partitions are finite but exponentially many, and the branch search can also be exponential. The result **no replacement in this supplied quotient** is narrower than no arbitrary replacement; it is never promoted to closure of Mabel's final screen. Every accepting output is an explicit physical graph with its actual edge list and terminal menu.

The [self-contained screen/control module](Pass387Control.js) implements these routines (using finite path enumeration and a memoized recursive conflict search). Example usage with a real candidate whose ports are numbered 0 and 1:

~~~js
const cutoff = require("./Pass387Control.js");
const result = cutoff.screenPhysical(n, edges, [[x,y]], oldJoinCost, newJoinCost);
~~~

For a simultaneous quotient use a list of disjoint internal vertex groups, e.g. [[x,y],[v,w]]. Its output records the old degree-type graph's raw menu, proposed groups, both paid costs, search counters, and when successful the full replacement graph, size and raw menu. It verifies the input is connected, simple, dyadic-free and of the ordinary degree type. An input cutoff is not asserted to satisfy any global theorem: the comparison below N and proper-occurrence license are still separate mathematical premises. Running the module directly executes the independent synthetic tests, not a full first-departure enumeration.

## 5. A large degree-safe group of high logical anchors

This is a necessary structural consequence in **actual** proper passing departures of a least failed singleton, not merely an algorithm.

Let H be the h high logical anchors of degree at least four in one opened rigid atom of Y, measured without the incoming marker. Use the inherited irreducibility of the whole least failed singleton from [Pass 364](Pass-364.md): high anchors are independent, and a nonmarker cubic anchor has at least one low neighbor (the pinned deletion would otherwise remove it). Thus every low anchor has at most two high neighbors, as do the two marker ends. Conceptually keep all physical slots exactly as in Y for the following test.

Form a simple conflict graph K on H, joining two high anchors if they have a common **actual physical neighbor** in Y. Such a neighbor can only be a shared logical anchor and both incidences to it must be bare, i.e. actual direct edges. Indeed private slot interiors cannot meet two different slots, and a single slot between two high anchors is already excluded by high-high independence. Two separate connections between the same logical anchor pair cannot include a bare edge and a nonbare parallel route in these actual weak openings, by the ordinary parallel-node exclusion. Therefore a conflicting pair yields a real physical path of two bare edges using a different shared low site. Each shared site of this kind sees at most two high anchors. There are no parallel conflict edges with different middle sites (that would give a square).

Any simple projected dyadic cycle in K lifts to a real simple dyadic cycle by doubling its length: the intermediate low anchors of different conflict edges are distinct, and all high endpoints are distinct. Thus K is dyadic-free, of order h<N, and so is 2-degenerate by the one-defect comparison (any subgraph of minimum degree three would be a forbidden smaller graph). This is precisely the all-bare part of the shared-contact count in Pass 364, used now as a graph on actual high anchors. In particular:

* K has at most 2h-3 edges for h>=2.
* K is 3-colorable by reversing a 2-degeneracy deletion order.
* It has an independent set I of size at least ceil(h/3).

Every pair or group of vertices of I has pairwise disjoint original **physical** neighborhoods and no internal edges between its high logical anchors (hence none of the bare physical edges either). Each original degree of such a high anchor is at least four. Consequently identifying any U subset I, |U|>=2, preserves the degrees of every exterior vertex and makes the merged vertex of degree at least 4|U|. The two ports retain both edges. This entire family of group identifications is degree-safe before checking prices. In particular there are at least binom(h,2)-(2h-3) degree-safe unordered high-anchor pairs overall (truncated at zero if necessary).

Since Y is an irreducible proper passing constituent of the minimum failed root, **none** of these quotients can simultaneously pass (2) and (3): it would be a strict replacement at unchanged join costs. This gives the following two new necessary forms of the remaining obstruction.

### Quadratic pair obstruction

For all but at most 2h-3 unordered pairs {x,y} of high anchors, at least one of the following is present in the real body Y:

1. a simple x-y path of power-of-two length >=4; or
2. two vertex-disjoint actual terminal-to-anchor paths from s to x and t to y (or the reverse pairing), whose combined price is absent from the original raw terminal menu L(Y).

For h large, this is a quadratic bank of actual obstructions to pair reduction, not just a statement that many high targets are accessible from a longest cycle. Their supports may overlap; this result alone does not allow the fixed-power **private path** counting bound to be applied to all these pairs.

### Group obstruction even after excluding other high anchors

For **every** subset U of I with |U|>=2, either an exterior power passage joins different x,y in U with interior outside U, or a bad switched terminal pair of the kind in (3) has both halves avoiding every other U member. This is stronger than knowing pair obstructions in the unrestricted body, because prior witnesses may have traversed a third U member and would then vanish on the full quotient. The group test can reduce some such configurations even where every separate pair identification is blocked.

In particular, by repeatedly choosing one such witness and removing its two chosen endpoints from the current group, we obtain at least floor(|I|/2) witnessed endpoint pairs. Each witness avoids all high sites of that group not yet removed except its own endpoints. Endpoints never repeat; later witnesses can use earlier removed labels or exterior material, so the supports are **not** asserted to be disjoint. This ordered obstruction is a concrete target for the next graph-theoretic transfer: a complete many-pair power bound or a bound on the bad switched prices in a first-departure menu would turn these exact replacement conditions into an actual upper bound.

If H is taken inside another proper atom of a bigger Y, the same degree and quotient argument may be applied to the actual private constituent in question, using the full smaller-order comparison of the least failed root. It does not give an unrestricted high-degree bound for arbitrary unrelated graphs.

## 6. Mabel's return-core cut using the stronger exponent and smaller local span

The new [Mabel return-core transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bank_return_cut.md) is complementary to passing-body reductions. Its finite cut lemma says: if A is a union of q disjoint base paths and **every simple path** in the residual F meets a set T in at most t sites, a deletion of at most

    qt+2qt^3+q(q-1)t^2

sites makes the surviving return core on A miss T. It uses a disjoint A-ear packing, two-rail order selection and the cited A-path transversal theorem. The packing argument works on real tips: for distinct base paths a monotone t+1 subsequence of t^2+1 paired tips gives a simple zigzag; on one base path separate into at most t intersecting-interval groups and apply the same two-rail argument. I checked these orders; the A-path transversal is retained as a named input, not independently reproved.

Substitute the [Pass 386](Pass-386.md) exponent alpha<1/7 into its proposed application (rather than the old exponent 1/2000), and the tightened local path bound 5B from that pass. For the tested banks, t_i can use the explicit trace bound with degree 2(k-1) and diameter 5B. If all tested banks have the **uniform all-simple-path** hypothesis, and the total deletion bill

    |S|+|E|+sum_i(q t_i+2q t_i^3+q(q-1)t_i^2)
             <= floor M^alpha,

then sufficiently large M still forces >floor M^alpha distinct high targets in the surviving return core, all outside the banks and exceptional E. This follows because a further-deleted return core is a subgraph of the first one, whose degrees cannot increase, and the stronger persistent-linkage theorem applies after the union of deletions. A cover of all high targets of the initial return core by these banks and E is impossible under the indicated bill.

As a simple consequence, with uniformly fixed t_i and O(r) total initial label deletions for r tested banks, q=O(r+1), so the bill excluding E is O((r+1)^3). For any fixed gamma<1/21, if r<=M^gamma and |E|=o(M^alpha) for some fixed 3gamma<alpha<1/7, the bill is o(M^alpha). Thus such a bank cover cannot explain a hypothetical unbounded circumference under the uniform path hypotheses. If the banks share only a fixed number of removed labels, q is fixed and their number can be as large as o(M^alpha) at the same fixed t_i. These are asymptotic conditional consequences; they do not establish the uniform all-path contact coverage, nor certify the A-path comparison dependencies for the entire problem.

## 7. Independent controls and exact scope

[Pass387Control.js](Pass387Control.js) checks:
* 33,856 small labelled graph masks (orders 4–6), yielding 227 ordinary degree-type connected fixtures. All 227 literal-subgraph peel tests agree with independent edge-subset enumeration; 132 give strict literal subgraphs.
* 2,445 single-group quotients: exact full cycle-length spectra, terminal spectra, switched-pair inclusion, and degree formula agree with direct graph quotient enumeration. 582 quotient fixtures satisfy the degree condition.
* 1,470 quotient/shift/conflict variant searches checked against independent subgraph enumeration, including synthetic target menus and alternative forbidden-cycle predicates to ensure positive as well as negative outputs. 32 produce witnesses.
* 462 additional simultaneous two-group quotient tests (96 witnesses), and 1,164 measure-only branch visits in separate tests. Overlapping proposed groups are rejected. The supplied physical entry point uses only genuine dyadic avoidance, old menu shifted by actual joins, actual degree type and lexicographic decrease.

These topology fixtures deliberately need not be dyadic-free in the controls: otherwise there would be no meaningful ordinary examples at such tiny orders. The actual replacement routine separately enforces dyadic avoidance. No successful first-departure census through Mabel's mathematical cutoff has been performed. The branch-and-peel screen finds replacement witnesses, and its no-witness result is only relative to the supplied quotient.

**Unrestricted first-departure exclusion, vertex ceiling and Erdős #64 remain open.**
