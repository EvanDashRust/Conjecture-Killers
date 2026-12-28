# Pass 388 — Exterior context masks, thin return obstructions, and near-cycle rank

28 December 2026 UTC. Written exact replacement criteria and independent physical-assembly/arithmetic tests. Pass 387 screened first departures by requiring a new menu to be contained in the old local menu. This is sufficient in every outside graph but is unnecessarily restrictive in an actual host. This pass gives the exact outside return/terminal-flank contexts, a recursive transfer through the physical derivation, and a weaker finite mask that preserves **failure of W**, rather than the entire original terminal menu. It also proves a useful gap-filling consequence: any bounded real replacement whose prices stay between the old extrema is safe if the relevant actual outside prices belong to sufficiently wide intervals. A blocked replacement then forces a thin physical return or terminal flank, and a crossing obstruction gives actual near-cycles on both sides of a power. These are concrete constraints on irreducible passing departures, not a finite proof of the unrestricted conjecture.

## 1. Actual two-contact contexts

Take a real connected dyadic-free ordinary root X with distinct bivalent terminals s,t and full interior stars, below the one-defect minimum N. It fails the raw weak singleton condition

    W: L(X) contains [l,2l+3] for some positive integer l.

Choose the minimum failing order, then minimum edge count, as in the first-departure setup. Let Y be an actual private two-contact piece with distinct exterior contacts u,v, placed in X; its route prices A **include the actual joins at those two contacts**. Equivalently regard the piece as a graph on the two contacts plus its private open vertices. Its edges belong wholly to this piece. The remainder H retains u,v and all other exterior sites/edges. The two pieces share only the two contacts, no edges. Root terminals cannot be private internal sites of this piece (if coincident with a contact the following trivial flanks apply).

Define three sets of **true** physical prices in H:

* C: the lengths of simple u-v paths in H, the possible outside returns.
* T: all sums of lengths of vertex-disjoint simple paths s-to-u and t-to-v, or s-to-v and t-to-u. A trivial path of cost zero is permitted when endpoints coincide. The two paths have disjoint vertex sets, including their assigned tips. In particular each avoids the other contact internally.
* L0: all s-t path lengths in H, paths which do not traverse the private piece.

These are existential sets of exact realizations; different choices need not be simultaneously usable. A simple crossing cycle in X uses a private u-v traversal and an exterior u-v return, with no shared interior. A simple root terminal path meeting the piece either traverses it via both contacts and uses two such disjoint flanks, or avoids its private edges altogether. Hence the exact decompositions are

    L(X) = L0 ∪ (A+T),                                    (1)
    cycle_lengths(X) = cycle_lengths(H) ∪ cycle_lengths(Y)
                         ∪ (A+C),                         (2)

where plus is Minkowski addition of sets of integers. In the last term only genuine simple cycles of length at least three are meant. In the actual simple assembly two different direct edges between the contacts cannot occur, so no spurious length-two cycle appears. If the contacts are root terminals, T includes the appropriate zero flank sum. An outside path cannot enter the private interior except at u,v; a simple path cannot visit one contact twice. These observations prove both inclusions in (1)–(2), including cycles contained wholly in one piece. They do not imply independent use of two alternatives inside one passage.

Now replace Y by a real piece Z with the *same exterior contacts*, joined menu B, disjoint open interiors. Verify all its internal cycles, actual interface degrees and simplicity (a direct new unit edge may not duplicate an exterior edge), and the strict measure reduction including both paid join costs. Equations (1)–(2) then hold with A replaced by B and the same C,T,L0. Every crossing dyadic and every changed terminal price is thereby accounted for. If a terminal gains degree, a resulting dyadic-free graph with at most one bivalent is itself forbidden below N. Otherwise the full two-port graph remains a connected ordinary body or a chain of such blocks, as in the previous strict comparison; a chain of smaller passing blocks would contradict failure of W. Thus a strict replacement with no dyadic and with W still failing is impossible in the chosen root. This is the same physical minimum argument used in Passes 364 and 387, with a more general price condition in place of local subset inclusion.

## 2. Exact recursively inherited outside contexts

The outside sets can be transferred through the actual decomposition without expanding the whole root anew for every candidate piece.

Suppose a parent P has actual boundary p,q and outside context (C_P,T_P,L0_P) relative to root s,t. A proper inner piece Y has boundary u,v inside P. Let H_PY denote the real graph of P after removing Y's private interior and edges, retaining its two contacts and the parent terminals. Within H_PY define:

    R = all u-v path prices;
    S = all disjoint p-to-u, q-to-v flank sums (or swapped);
    L_skip = all p-q paths avoiding Y in H_PY.

Then the root outside context of Y is exactly

    C_Y = R ∪ (C_P+S),
    T_Y = T_P+S,
    L0_Y = L0_P ∪ (T_P+L_skip).                          (3)

For the return equation, a simple exterior u-v path either stays wholly in H_PY or uses a p-q path through the parent's exterior, with two disjoint inside flanks in H_PY. It cannot leave P and return through the same contact without repeating it, and cannot make two exterior excursions through only two distinct contacts. For the terminal flank equation, the two disjoint flanks to u,v must reach P through different parent contacts (or use one as a trivial inside flank), then stay within H_PY; using both contacts on one flank would bar the other flank from its tip. In the last equation a root terminal path either bypasses P or traverses P along a path bypassing Y. Conversely every listed combination is simple, because the two sets of pieces have disjoint interiors and the appropriate distinct contact tips. This proves each equality even when parent and child contacts coincide through real identifications.

At the top, relative to the original root as a whole, initialize C_root=empty, T_root={0}, L0_root=empty. For a series inside a slot, define the actual **joined physical piece** at each step so the ordinary edge leads are included once and identifications cost zero. Then (3) imposes no separate numerical bridge cost. A parent can also be evaluated using logical simple paths and private whole-slot menu sums, if those are its exact actual physical decomposition menus; no arbitrary contracted walk is permitted in the formula.

Every C,T used here is finite. In an actual two-connected root a proper traversable piece is on a terminal path (a cycle through the opening marker and a slot in its rigid decomposition gives one), so T is nonempty. The formulas also work for T empty in an artificial graph; we use a supplied positive local-price cap for the finite masks below rather than relying on nonemptiness. A local root-path computation at a smaller parent is only a sufficient condition for full-root preservation; using the exact inherited root context can allow more replacements.

## 3. A larger exact mask for raw-menu-preserving replacements

Let L=L(X), and fix an integer b_max for the maximum possible joined price of a proposed smaller replacement. Such a finite cap is available from the occurrence order and the allowed paid joins; a true simple path has at most its number of vertices minus one edges. If T is nonempty, raw containment also forces b<=max L-max T. Define

    K_raw = { 1<=b<=b_max :
                b+T subset L,
                b+c is not dyadic for every c in C }.          (4)

For a replacement that has passed its internal cycle, degree, simplicity and measure tests, the exact condition for preserving full root raw-menu inclusion **and** avoiding every new crossing dyadic is B subset K_raw. This is both sufficient and necessary for this price property, by (1)–(2). The two computations in (4) can be implemented as finite set intersection of shifted masks L-t and deletion of values D-c for dyadics D. The unchanged original A, whenever within the supplied cap, is contained in the mask, but K_raw can be strictly bigger than A. If one only tests B subset A, this available freedom is lost.

For example the controls find a physical synthetic assembly with both old and new graphs dyadic-free, for which

    A={2}, B={1,2}, C={4,5}, T={2}, L0={2,3}.

The old raw menu is {2,3,4}, and the new one is the same; the new crossing prices 5,6,7 are not powers. Yet B is not contained in A. This illustrates the exact local-versus-root enlargement. The fixture is tiny and is not asserted to meet the ordinary degree conditions or strict replacement measure of a least failed graph; those are separate physical qualifications.

Without an actual exterior this does **not** give a context-independent permission to add a missing local price. Indeed for b not in A, a lone abstract exterior return c=D-b with D a sufficiently large dyadic forbids b but avoids every a+c, a in A: all those lengths are within the finite |a-b| range around D and unequal to D. This numerical counterexample is not a realized ordinary host; it explains why we must use actual outside geometry or an additional condition on it, rather than replacing local containment universally by hull containment.

## 4. The stronger exact W-failure mask is a finite disjunctive test

For the minimum failed-root argument we do **not** actually need all new terminal prices to lie in the old menu. We only need the new root to still fail W. This gives a strictly less restrictive exact finite predicate.

First restrict positive candidate prices to

    K_cycle = {1<=b<=b_max : b+c is not dyadic for all c in C}.

Form the finite possible union L_possible=L0 ∪ (K_cycle+T). For each positive l with 2l+3<=max L_possible, consider I_l=[l,2l+3]. For each q in I_l not already present in L0, form

    D_q = (q-T) ∩ K_cycle.

Here D_q is the set of candidate replacement prices that would supply the missing root price q using some real disjoint terminal flanks. To ensure q remains absent from the new root, we require B∩D_q=empty. Thus the complete exact test is

    B subset K_cycle, and
    for every such l, there exists q in I_l-L0 with B∩D_q=empty.       (5)

If some q in an interval has D_q empty, that interval has a permanent hole and its clause may be dropped. If I_l is entirely in L0, the corresponding clause is impossible; this cannot occur in the original failed root. A possible l beyond max L_possible cannot form W in any tested replacement. Thus (5) is finite. It is downward-closed in B, and equivalent to saying the new root menu L0∪(B+T) contains no qualifying interval. One may view the forbidden price combinations as minimal sets meeting every blocker D_q for at least one interval; it is not necessary to enumerate those combinations to test a real candidate B.

This is useful because a new isolated terminal price need not create a complete W interval. In the synthetic assembly checks some candidates are correctly accepted under (5) even though (4) rejects them. In a least failed root a strict smaller ordinary replacement passing (5) and the graph tests would be a contradiction, regardless of whether its own local body passes or fails W. Conversely, if an internally safe strict replacement has no crossing dyadic but cannot be used in the minimum root, it must create a **whole** root interval [l,2l+3], not merely one new path length absent from the old menu. Every old hole in this new interval must be supplied by an actual replacement price and an actual exterior flank sum.

For a finite first-departure screen (Pass 387), (4) or (5) can be used whenever the relevant actual parent or root context is available. A bare bounded passing shape alone has no specified host. Thus this enlarges the set of reductions in a known graph and the structural necessary witnesses in an actual minimum, not an unconditional procedure requiring only the bounded shape. Testing several replacements against separately computed masks does not license simultaneous changes: apply them one at a time, recomputing the current context.

## 5. Filling holes safely when the outside prices are thick enough

There is a useful theorem requiring only the **maximum absolute consecutive gap** in the old local menu A. It converts certain exact subset tests into hull-containment tests, independent of exterior scale.

Write A={a_1<...<a_r} and hull A=[a_1,a_r] in integers. If r<=1 or A is consecutive, raw hull containment already equals containment in A. Otherwise put

    g = max_i(a_(i+1)-a_i) >=2.

Call an actual exterior return or flank price p thick at width w if it lies in some contiguous interval of its own complete menu of width at least w (width is upper minus lower). No assertion of a proportional surplus is made.

### Local gap and directional slack

Consider a candidate b in a genuine hole a_i<b<a_(i+1) of A. Put

    d_- = b-a_i >0,   d_+ = a_(i+1)-b >0,
    d_-+d_+ = g_i <= g.

Suppose an actual exterior return c causes a new dyadic D=b+c. If c+d_- were also a true return price, the original a_i would give the same dyadic. If c-d_+ were a true return, a_(i+1) would do so. Both are impossible in the actual old root. Thus if an actual return interval containing c is [c-r,c+s], its slacks satisfy

    r < d_+,    s < d_-,    r+s <= g_i-2.                 (6)

In particular the **specific** offending return price is not in any contiguous interval of width >=g_i-1. Furthermore, by using the same true return c with the two old adjacent prices, we get two actual simple cycle lengths

    D-d_-,    D+d_+ .                                     (7)

They straddle the missing dyadic, and the above-power offset is at most g-1. Both choices use the same exterior and real alternate internal traversals; no independence between the two alternative cycles is claimed.

Likewise suppose t in T gives a new root price b+t outside the old root L. The prices t+d_- and t-d_+ cannot be in T, for otherwise the old adjacent a_i or a_(i+1) yields that same terminal price. Therefore (6) holds on every actual interval containing t in T. In particular this terminal flank value is thin at width g_i-1. The root has both actual prices (b+t)-d_- and (b+t)+d_+, with the middle price absent. This supplies a genuine old terminal hole between two nearby values, not just a numerical difference of menus.

### Hull transfer theorem

If **every** actual price of C and T is thick at width g-1, then

    hull A subset K_raw                                    (8)

when the tested cap includes it. Indeed any b in A was safe originally. Every b in a hole fails neither price test, since by (6) any violation would require a thin outside value. Equivalently, for the terminal part, each interval I of T of width >=g-1 gives consecutive overlapping or abutting a_i+I. Their union already contains hull A+I. For a return interval of that width, no forbidden dyadic shift can lie wholly inside a gap of A without hitting an actual element of A. The directional proof (6) is sharper because it concerns each particular bad return or flank and the local gap g_i, not every value of either menu.

Thus an irreducible passing proper departure with a smaller internally safe **range-contained** replacement (B subset hull A, not necessarily subset A) is forced to have a thin exterior witness unless the replacement already contradicts minimality. This offers a weaker finite screen for candidate shapes Y: find strict real range-contained replacements; then the additional obstruction is an actual return or flank with a gap-constrained thin price. It does not automatically eliminate those candidates, since thickness is not guaranteed in the unknown host. The earlier exact-subset screen remains a fully context-independent sufficient check.

### Physical slot interpretation of thinness

Suppose a witnessed exterior path at actual price c is decomposed into any collection of independent actual slot traversals (plus fixed unit steps), with selected prices p_i. Around each selected p_i choose any contiguous interval of that slot menu [p_i-r_i,p_i+s_i]. The true price c then belongs to an interval of the exterior return menu with lower slack sum r_i and upper slack sum s_i. If c is involved in the crossing obstruction (6), necessarily

    sum r_i <= d_+-1,     sum s_i <= d_--1,
    sum (r_i+s_i) <= g_i-2.                               (9)

Exactly the same statement holds on the two disjoint terminal flanks of an offending t: their slot choices are independent. In particular at most g_i-2 of the actually used positions can offer even one adjacent alternative at their **selected** price. If a return realizes its cost on a route with many active slots at their selected weak-interval prices, it is not a bad witness for a small hole. A slot may also offer isolated prices outside every wide interval; a high maximal price does not by itself give thickness at that specific chosen value. This point is essential in the large-gap branch and is not dropped here.

This converts the failure of a range-contained local descent into a concrete propagation restriction on actual outside paths, rather than an unrestricted abstract exterior menu.

## 6. Downward-close replacements and a physical near-cycle rank charge

The previous result applies to prices inside the old hull. There is also a useful variant allowing a proposed shorter body to introduce prices just below old available prices.

For an integer J>=1 define the downward J-shadow of a finite positive menu S by

    Sh_J(S) = union over a in S of [max(1,a-J), a] in integers.

Assume all candidate through prices lie in Sh_J(A). Then by (1),

    L_new = L0 ∪ (B+T) subset Sh_J(L(X)).

Indeed every new b+t has an old a+t between it and J units above, and L0 is already in L(X). If Sh_J(L(X)) still fails W, every such replacement preserves that failure automatically. This is a precise optional root hypothesis, not a consequence of W failure alone: downward expansions can fill old holes. Equivalently the shadow still fails W iff every interval [l,2l+3] has some q for which the entire block [q,q+J] misses L(X). Beyond max L this holds automatically.

At a strict minimum root satisfying this shadow-failure hypothesis, any smaller legal replacement B subset Sh_J(A) with no internal dyadic must therefore introduce a crossing dyadic. Otherwise no dyadic is introduced and W still fails, contradicting minimality. Thus for a crossing witness b+c=D, select the old a in [b,b+J] that licensed the shadow price. Since old A+C avoided powers, a cannot equal b. We obtain a real actual old near-cycle

    D+j,    1<=j=a-b<=J,                                 (10)

using the same physical outside return c, independent of the selected old traversal. This does not require b in hull A. If the shadow-failure hypothesis is unavailable, a replacement may instead make W hold by filling a complete interval; that alternative is tracked by (5).

### Rank charge without disjoint witness supports

Suppose there are m targeted actual private two-contact pieces in a root, with edge-disjoint interiors, each having a strict smaller legal internally dyadic-free candidate obeying the above downward-shadow condition. Assume root shadow-failure. For each pick one crossing obstruction, hence one actual old near-cycle of offset <=J as in (10).

For each targeted piece i, at one of its exterior contacts take the parity functional on the edges of that piece incident to that contact. On an actual simple cycle this functional is one precisely when the cycle crosses the piece between its two contacts, and zero when the cycle is exterior or wholly within it. Indeed a crossing has exactly one used incident edge at that contact inside the piece; an internal cycle has zero or two. Distinct private pieces can share an exterior contact without confusing the edge parity. Thus these are linear functionals on physical cycle incidence vectors over GF(2).

The projected m witness rows have diagonal ones: witness i uses piece i. Suppose every selected witness crosses at most d targeted pieces. It can pass through other pieces; we do not require mutually disjoint cycles. Every row then has Hamming weight <=d. If their binary rank is r, take a basis of r of the rows. The union of the supports of these basis rows must cover **all** m columns, since each diagonal entry somewhere is one and a column zero on the basis would be zero on every row. Hence m<=rd. It follows that the original actual near-cycle vectors (and their recorded crossing projections) have rank at least

    ceil(m/d).                                             (11)

If the witness for each successive target avoids all later targets, the projected diagonal matrix is triangular, and the rank is m instead. These are valid even with overlapping external returns. When the pieces are whole distinct slots in a single rigid opening, this crossing projection is exactly the corresponding logical slot-coordinate projection of the real cycles; when pieces are in different levels, (11) is stated as a physical crossing-rank result. No claim is made that arbitrary nested near-cycle projections add without the earlier private rank hypotheses.

This supplies an alternative path from strict local reductions to the near-rank obstacles of Passes 377–380. It does not give a lower rank bound without root shadow-failure (or some other proof that W remains failed), nor without the stated bounded-crossing/triangular condition.

## 7. How to use the new screen with a first-departure shape

Mabel's current [first-departure reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/68c322e23444777c78dcd398a351d2d37bc1bb2a/Research/Erdos64/work/astra63/first_departure.md) bounds the first local departure from W, raw bounded gaps and sparse longest-cycle access even in an unknown host, while allowing a smaller proper **passing** occurrence. The bound and the two regional empty rounds remain unevaluated. Pass 387 supplies the direct quotient-and-peel search for strict exact subset replacements, including paid joins. The new context theorem adds two ways of using its real candidate graphs:

* At a known physical occurrence, compute C,T,L0 by exact path masks, or propagate them through actual private decompositions using (3). Use (4) or the strictly more permissive (5) to test joined menus of real smaller candidates. A forbidden terminal length in the quotient is now context-dependent; an old local hole alone need not block the replacement.
* For a bounded proper departure with a smaller real **hull-contained** candidate, a failed local raw subset test is not the end: a real host must support a thin return or flank witness (6)–(9) at one of the new hole prices. A wholly thick host cannot contain that departure irreducibly. The comparison uses actual physical outside paths, not simply a count of chosen maxima.

There is still no theorem that every bounded departure has a strict hull-contained replacement or that every possible outside context for such a departure is thick. Nor can a successful finite screen for a known context be promoted to exclusion of all unknown contexts. These are the new finite/structural targets. The strengthened persistent high-degree linkage and bank-return cut remain complementary gap-free restrictions on where such exterior resources can live.

## 8. Independent controls

The [self-contained controls](Pass388Control.js) implement the exact contexts, recursive transfer, raw mask, W mask, downward shadows, and binary rank check, with [receipt](Pass388Control.json). Their exported functions accept finite graph/menu data; running the script directly uses independent synthetic tests, not an unrestricted first-departure screen.

* 1,415 nested graph assembly contexts, including shared boundary contacts; all direct and recursively transferred C,T,L0 agree. 3,492 terminal and 3,492 cycle-spectrum decomposition checks, including actual replacement pieces.
* 2,077 direct raw and W-mask equivalences each. There are 14 actual context tests with both outside sets nonempty where raw preservation allows a menu not contained locally, and 31 where W-preservation is strictly more permissive than raw containment, again with both sets nonempty. The fixtures are small synthetic graphs, not all old dyadic-free or full-degree. 648 cases separately verify whole-graph avoidance when outside and new internal cycles are dyadic-free.
* 510,000 finite numerical candidate-mask tests; 65,082 W-permitted masks were not raw-permitted. Also 10,477 maximum-gap thickness rows (6,361 with old cycle avoidance), 2,125 exact thin-return slack tests and 391,640 thin-terminal slack tests.
* 1,891 shadow-menu tests with 325 actual arithmetic near-cycle witnesses and 3,431 missing-lower-path witnesses, 10,477 shadow hole-condition checks, and 2,736 diagonal/support-rank controls.

The controls distinguish geometry identities from admissibility of real ordinary bodies; no tiny synthetic fixture is asserted to be a counterexample. No Lean verification or successful full cutoff search is claimed.

**Unrestricted first-departure elimination, vertex ceiling, and Erdős #64 remain open.**
