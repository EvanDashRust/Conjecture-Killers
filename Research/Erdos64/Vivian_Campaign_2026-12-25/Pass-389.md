# Pass 389 — Thin exterior prices have finite extremal signatures and a bounded ancestor horizon

28 December 2026 UTC. Written improvement of Pass 388 with independent sumset controls. A blocked range-contained replacement forces a thin exterior price. This pass proves that whenever such a price is assembled from sufficiently many bounded variable passages, its bounded contribution is within a fixed distance of **one common extremum**. Its possible nearby changes have an exact finite count signature, independent of the number of passages. Consequently deep holes of a local menu cannot be protected by a long chain of bounded, adjustable exterior passages. This gives a conditional finite ancestor-context horizon for the bounded first-departure screen. It does not impose a uniform depth or price cap on the unknown host.

## 1. Setup: actual thin prices for a replacement gap

Use the actual two-port replacement context of [Pass 388](Pass-388.md). In an order-then-edge minimal failed weak singleton root, an ordinary proper passing departure Y sits at two distinct contacts, its joined raw menu A. Consider a real strict replacement Z with joined menu B contained in the integer hull of A (but possibly not in A), all internal cycles, physical degrees and strict measure checked. For any new b in a hole a_-<b<a_+ between consecutive old prices put

    d_- = b-a_-,     d_+ = a_+-b,     g=d_-+d_+ >=2.

If this price is blocked in the raw-context test, then either it gives a dyadic b+c through some actual external return price c, or a missing root terminal price b+t through some actual disjoint terminal flank sum t. Write z for that exterior price. The previous directional slack conclusion says

    z+d_- is absent and z-d_+ is absent
        in the corresponding full exterior menu.          (1)

Indeed either change would lift the same crossing or terminal path using one of the two old local choices a_-,a_+. Every contiguous interval of exterior prices containing z therefore has width at most g-2; more specifically its upper slack is <=d_--1 and its lower slack <=d_+-1. The same applies to any independently realizable sub-menu of this exterior price that contains z. A blocker in the weaker W-failure mask also requires new terminal prices to fill a complete old interval hole; each such new price is subject to the terminal version of (1).

Decompose this particular real return or pair of terminal flanks into independent traversed pieces. We may freeze all the other choices, keeping their actual total cost c_fixed. Consider m variable pieces whose menus A_i have true diameter at most H, for a fixed integer H>=1. These need not be the largest pieces, nor need all exterior pieces satisfy the cap. Fixed unit steps/ordinary identifications are part of c_fixed. We work only on this one physical support on which all the menu choices can be made independently, so no overlapping alternative paths are multiplied together.

Write d_i=min A_i, p_i=max A_i, D=sum d_i, P=sum p_i. The variable menus are nonconstant. For an exterior witness write z=c_fixed+x, with x a true member of the independently assembled sum S=sum A_i. The total width W=P-D. All statements below are invariant under translating the individual menus. In a first-departure application one may use the bounded proper-body menus of Mabel's descendant cap, or any bounded subset encountered by a real exterior route. No bound on the total exterior order or on the frozen prices is assumed.

## 2. An explicit central interval with bounded endpoint loss

First suppose each A_i contains at least one pair of consecutive integers, as it does on a genuine chosen weak slot or a passing child. Let G be the largest absolute gap between successive elements of these finite menus (1<=G<=H). Put r=G-1 and assume m>=r.

Reserve any r terms, using one actual adjacent pair on each. Their sum contains a full interval of width r. Now absorb all remaining terms in full: every successive price gap is <=G=r+1, so their translates of the existing interval overlap or abut. Starting with width r, it cannot decrease. We obtain a full interval

    I=[D+ell,P-u] subset S,
    ell,u>=0,     ell+u <= E0=(G-1)(H-1),                 (2)

of width at least m. Indeed on each reserved term choosing a pair loses its actual diameter minus one across the two endpoints, at most H-1; all nonreserved terms extend the interval at their true extrema. Each nonconstant term contributes at least one unit to its width. If G=1 the empty reserve is allowed and the ordinary sum is a full interval already.

This is explicit and needs neither relative gaps nor a density theorem. It can be improved for known menus by reserving actual longer intervals and summing their endpoint losses only until their width pays the largest gap. The coarse constants in (2) are convenient for a finite signature.

Now suppose m>=max(G-1,g-1). The interval (2) has width at least g-1, so by (1) a thin witness x cannot lie in it. Thus

    x-D < ell <= E0,   or   P-x < u <= E0.                  (3)

In particular the bounded contribution lies within a fixed absolute deviation of **one common side**, not merely close to an individually chosen small interval in each piece. If it is the low side, at most E0 of the actual selected terms can have used a price above their own minimum. Every such choice contributes at least one to x-D. If it is the high side, at most E0 used a nonmaximal price. The claim holds for every representation of x as the sum of these selected prices, not just for a preferred maximizing route.

This strengthens Pass 388's count of actually adjustable chosen positions. A witness may initially select isolated prices outside the known weak intervals. By changing the internal choices on the same real independent support, (2) nevertheless forces it to be near one common extremum whenever many bounded variable terms are available. No real exterior passage has been shortened or replaced by this argument.

### An alternative smaller loss under the known physical amplification theorem

For genuine private terminal spectra with the gcd-one and bounded-deficiency hypotheses of [Mabel's logarithmic amplification](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/logarithmic_amplification.md), the whole ordinary sum has an interval with total endpoint loss O_z(H log(2H)). If its guaranteed remaining width is >=g-1, the same proof gives (3) with that smaller loss bound. This is an optional written dependency, not a new evaluated loss constant. The elementary explicit (2) is sufficient for the main finite claims.

## 3. Exact finite local signature even when the route is arbitrarily long

Normalize each bounded variable menu at one chosen common side. On the low side define Q_i={a-d_i:a in A_i}; on the high side Q_i={p_i-a:a in A_i}. These are subsets of {0,...,H} containing zero. For a thin witness satisfying (3), let e=x-D (low side) or e=P-x (high side). Let K=E0+J for any specified local shift radius J>=g-1.

For each of the finitely many normalized types Q, retain its multiplicity **capped at K**. The ordinary sum of these capped menus, truncated to {0,...,K}, is exactly

    (sum_i Q_i) intersect [0,K].                            (4)

This does not approximate a residue distribution. Any representation of a nonnegative integer k<=K uses at most k positive terms in total, because every positive term is at least one. All unused copies can contribute zero. Thus removing copies beyond K of any one type loses no such representation. Conversely every representation from capped copies is valid in the original sum by zero-padding.

Consequently for every |delta|<=J, the availability of the actual shift x+delta **by changing only these bounded terms** is decided exactly from that finite signature:

    low side:  e+delta lies in the truncated sum (4);
    high side: e-delta lies in the truncated sum (4).

Negative target values are impossible. At a low-side thin witness e+delta<=E0+J, and the high-side formula has the same bound. The fixed contribution c_fixed does not enter the calculation. In particular the two forbidden changes +d_- and -d_+ in (1) must both be unavailable by this exact bounded-part test. Dynamic programming over {0,...,K} with the capped menu multiplicities computes it.

Even the small-m case is finite independent of the length of the whole exterior route. If m<max(G-1,g-1), then the number of bounded variable terms is at most max(H,g), their total width is at most H max(H,g), and their normalized current sum and all relevant shifts fit in a fixed finite signature (use the whole bounded-part normalized sum). If m=0 the normalized sum is {0}. Thus **every thin witness has a finite exact local signature for its bounded contribution**, whether there are few or arbitrarily many such terms. The other choices may remain unbounded and are frozen in this statement. The absence of a required shift in this bounded-part signature is necessary for a real obstruction, not sufficient if some large piece or alternative exterior path can also vary.

This finite signature is stronger than simply recording that the selected price is near a minimum or maximum. It distinguishes every particular local hole offset, even when different bounded menu types occur at different places in the physical route.

## 4. Deep holes cannot be blocked by a long enough bounded adjacent-pair bank

There is a useful simple directional consequence, requiring no search through the finite signatures. Continue the adjacent-pair setting. Define

    F=(H-1) max(0,H-2).

At a low-side witness at most E0 positions differ from their own minima. Every unchanged position has a normalized adjacent pair p,p+1, for some integer 0<=p<=H-1. At the high side use reversed normalized menus, making the same statement about unchanged maxima.

If N unchanged menus have the same chosen p,p+1, each of them offers {0,p,p+1} as valid changes from that common extreme. For p>=1, by choosing q of the N positions to change we get all values in [qp,q(p+1)]. The intervals for q>=p-1 abut or overlap. If N>=p-1 their union contains

    [p(p-1), N(p+1)].                                    (5)

For p=0 the available interval is [0,N]. The changes are realized on distinct actual positions. This elementary consecutive-pair argument also proves the usual conductor bound p(p-1) without using a repeated menu at a physically unavailable position.

By pigeonhole there are at least ceil((m-E0)/H) unchanged positions with one common p. Consequently if

    m >= max(G-1, g-1, E0+H(g-1)),                         (6)

every integer delta in [max(1,F),g-1] is an available **upward** change at a low-side thin witness, or a **downward** change at a high-side thin witness. In fact (5) can give a stronger directional bound from the actual counts of each pair type. The coarse uniform conclusion follows since N>=g-1 and p(p-1)<=F. If the stated delta interval is empty the consequence is vacuous.

For d_->=max(1,F), a low-side witness satisfying (6) realizes z+d_-, contradicting (1). For d_+>=max(1,F), the high-side alternative realizes z-d_+, also contradicting (1). We have proved a real central-hole transfer:

    If both distances from b to its adjacent old prices are
    >=max(1,F), no exterior witness using at least the number
    (6) of independently variable bounded adjacent-pair menus
    can block this replacement price.

This conclusion retains **arbitrary actual values on all other exterior pieces**, by freezing them. For a new price closer to one end of a local gap, a long bounded witness may remain, but its allowed extremal side is constrained: large d_- excludes the low side, large d_+ excludes the high side. In the one-sided cases the exact signature (4) gives the remaining finite test. A strict real hull-contained replacement introducing only sufficiently deep hole prices can therefore be blocked only by some exterior route or flank pair with too few such independently variable bounded pieces, or by an internal degree/cycle/size failure already excluded before the price test. This is not an assertion that all old gaps are large or that every exterior route satisfies (6).

### A finite count of crossing-blocked local prices on one route

Fix the actual exterior support and **one fixed assignment on all other pieces**. Its bounded sum S has the central interval (2). If m>=max(G-1,g_max-1), where g_max is the greatest consecutive gap of the local menu A, every new hull price b blocked by a crossing dyadic uses some x in the integer fringe S-I. This fringe has at most ell+u<=E0 values, since it lies in the two end intervals of those lengths. For each fixed fringe price x, the dyadics D for which b=D-c_fixed-x lies in hull A are in an interval of length diam A. There are at most 1+floor(log_2(diam A+1)) of them: k distinct positive powers differ from first to last by at least 2^(k-1)-1.

Hence at most

    E0 * (1+floor(log_2(diam A+1)))

different local new prices can be blocked by crossing dyadics on this particular exterior support with this one frozen assignment. If the absolute cycle prices exceed the local diameter so the dyadic spacing is bigger than that diameter, at most one dyadic is possible at each fringe value and the factor is one. The same fringe restriction holds for bad terminal flanks, although a fixed t can leave several missing root terminal prices and does not have the dyadic count factor. These are bounds per support/assignment, not a global count across arbitrary choices of the large menus or arbitrary overlapping paths.

The physical core in this argument is the exact sum with true bounded spectra, not an interval or a chosen price substituted for every possible traversal.

## 5. General bounded gcd-one advance menus, without an adjacent pair in each

For an ancestor-context application it is helpful to allow bounded variable menus of a weaker type. Assume their diameters are <=H, each normalized difference spectrum has gcd one and each offers two prices differing by one or two. They need not all have an adjacent pair. These hypotheses occur in rooted terminal comparisons and in the nonplain advance analysis of [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), on the actual licensed paths. We will only invoke the result for menus verified to meet these hypotheses.

If m>=H+1, reserve H+1 terms. When some reserved term has an adjacent pair, start with it and choose a pair of difference at most two on every other reserved term. Width one absorbs a step of two by abutment and thereafter widths grow, so the reserve gives a full interval of width >=H+1.

Otherwise choose H of the terms at their differences of two, yielding a step-two progression of width 2H. In the remaining term choose a pair whose difference is odd, possible by gcd one, of positive size <=H. After adding that pair the two translated progressions have opposite parity and give every integer on their overlap interval of width at least H. This uses exactly the chosen real independent pairs. Absorb all other menus in full. As a result an actual central interval has

    total endpoint loss <= E1=H(H+1),   width >=m-1.     (7)

This is the finite reserve argument of the terminal comparison, restated for these exact contexts. No common parity of the extrema was assumed.

Hence if m>=max(H+1,g), the same near-extremum conclusion (3), exact capped signature (4) with K=E1+J, and fringe count apply, with E1 in place of E0. We also have a directional version without an adjacent pair. For a normalized type Q subset {0,...,H} of gcd one, let a be its least positive element. Every residue modulo a is reachable by adding the positive generators of Q; the finite directed residue graph is strongly connected since their gcd together with a is one. Choose a shortest simple residue path of at most a-1 steps; its integer sum is at most H(a-1). Any delta>=H(H-1) is at least that representative, so can be realized by that path plus nonnegative copies of a. It uses at most delta positive terms. Thus with >=g-1 occurrences of the same normalized type at the relevant extreme, every delta in [max(1,H(H-1)),g-1] is a realizable directional change.

There are at most 2^H possible normalized types (zero is included). At most E1 terms differ from their common extreme at a thin price. Therefore the analogue of (6) is the explicit bound

    m >= N_*(H,g)
       = max(H+1, g, E1+2^H(g-1)).                       (8)

If both local distances d_-,d_+ are at least max(1,H(H-1)), a witness with at least (8) such gcd-one bounded menus cannot block b. The finite multiplicity signature is even more useful than the coarse exponential threshold: given actual normalized types one can test the two required shifts directly, instead of pigeonholing all potential types. The named logarithmic physical improvement of Section 2 can reduce the endpoint loss if its full hypotheses apply.

## 6. Conditional finite ancestor-context horizon

We now use the exact recursive context formula of Pass 388. Along the genuine actual chain of private occurrences from a root to a proposed replacement piece Y, let S_i be the true parent terminal flank sum menu for traversing the indicated child, and R_i its true return menu within that parent but outside the child. Include the actual physical joins once at each step. If depth is d, unrolling the exact Minkowski recursion gives

    T_d = S_1+...+S_d,
    C_d = union over 1<=j<=d of (R_j+S_(j+1)+...+S_d).   (9)

Thus every possible crossing return closes at one particular ancestor j; that return may be long, but the intervening advances are independent actual menus. This is not just an inequality between extrema. A crossing cycle either stays inside that ancestor's opened remainder or goes one level farther; the unique first closing ancestor in each actual realization gives its term in the union. Alternative decomposition of the same numerical return price is allowed.

Suppose a strict real range-contained replacement B for Y passes all internal graph/degree/measure tests. Assume its new prices b in local holes are all deep in the sense d_-,d_+>=max(1,H(H-1)). Fix g_max as the maximum consecutive gap of its old joined menu A. Mark an ancestor step qualifying if its actual S_i has nonzero diameter <=H, gcd one and an actual pair of difference one or two. Put N0=N_*(H,g_max). On a proposed crossing return in the j-th term of (9), freeze the selected price in R_j and every nonqualifying S_i in its actual realization. The other S_i are exactly independent bounded menus of Section 5. If at least N0 of these occur after j, none of the deep new local prices can give a new crossing dyadic. Similarly for terminal flanks, if the full chain has at least N0 qualifying advances, their actual sum cannot block such a price in the root raw-menu test.

Therefore:
* A crossing obstruction to this replacement must close at an ancestor with **fewer than N0 qualifying steps** between it and Y.
* If at least N0 qualifying steps lie on the chain to the root, a new terminal-price obstruction is impossible.
* In the special case that **every** step qualifies, if d>=N0, checking the real crossing contexts at the nearest N0 ancestors (j>d-N0) is sufficient. All more distant closures and the root terminal context are automatically safe. No inspection of the sizes or raw prices of those more distant enclosing graphs is needed to prove the price containment. For d<N0 test all actual contexts as before.

This is a finite **ancestor-horizon** theorem for the indicated replacements, not a universal cutoff on ancestor order. If there are long stretches of unbounded or nonadjusting S_i, or any new local price too close to a hole end, the corresponding conclusion does not follow. With the adjacent-pair version use the smaller explicit threshold from (6) and F=(H-1)max(0,H-2). The actual advances with bounded widths and the required comparison at nonplain steps are useful in the capped-child first-departure setting; it is not asserted that all ancestors of a passing departure satisfy a fixed width cap or that every exterior path uses many bounded children. These are the remaining global transfer obligations.

This horizon result is significant for the finite first-departure strategy: a strict candidate no longer needs to have a fully contained raw menu to be a real descent, and under a quantified passage hypothesis its enclosing host need not be examined arbitrarily far to establish the descent. The exact masks from Pass 388 still give the correct local test at each retained closing ancestor.

## 7. Independent controls and current handoff

Mabel's [first-departure screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/68c322e23444777c78dcd398a351d2d37bc1bb2a/Research/Erdos64/work/astra63/first_departure.md) and the [return-core transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bank_return_cut.md) remain her latest commits at this check. Both finite regional round thresholds are unevaluated. The key new restriction here is on the actual allowed *outside* obstruction of a range-contained replacement, not an assertion that every bounded proper passing departure has such a replacement.

The [module and controls](Pass389Control.js) and [receipt](Pass389Control.json) implement the explicit reserve, exact capped signatures, arithmetic conductor bounds, and fringe tests. They independently enumerate ordinary sumsets on synthetic menus:
* 2,543 central interval rows, 26 thin-value rows under the stated width criterion, and 5,086 exact low/high signature comparisons (including 962 type-cap hits and a separate 240 deliberate repeated-type truncations);
* 625 explicit consecutive-pair semigroup intervals, 1,000 directional near-extremum rows and 7,938 directional shifts;
* 1,526 random old-safe fringe-envelope tests and 238 targeted old-safe thin-extreme examples with genuine arithmetic crossing blockers; the random rows did not happen to contain a blocker, and the targeted rows cover that case;
* 901 gcd-one central reserve rows including actual all-step-two reserve fixtures, 127 gcd thin-value checks, and 1,921 exhaustively enumerated normalized gcd-one sets of maximum at most ten for the explicit conductor bound.

These are true finite numerical controls, not a claim that every synthetic menu has a physical realization. The ancestor recurrence is the previously independently checked real-context identity, and the new implication follows from the proven local directional rule; no successful global finite certificate or new Lean proof is claimed.

**Unrestricted first-departure exclusion, logical circumference and Erdős #64 remain open.**
