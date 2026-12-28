# Pass 403 — dyadic capture on dense two-track bands and price trimming independent of a gap ratio

28 December 2026. Written length-closure results for the real nested-ladder/two-track constructions of [Pass 402](Pass-402.md). They remove the need for a doubling interval on any fixed complete route in a dense serial bank. The first part also strips price blowup from a polynomially numerous family of actual closing rungs: after boundedly many cuts in a nested bank, a positive fraction of the rungs remain in one subband whose chosen physical lower rail price is linear in the original **logical** rail length. The remaining issue is obtaining sufficiently dense, compatible adjustable modules with cheap unused closing rungs. The unrestricted ceiling is open.

Use real slot intervals and the previously written absolute price cap [Pass 394](Pass-394.md), and the actual two-track construction, not pairwise unrelated routes, in Pass 402. The four-power comparison is a new application of the earlier offset argument [Pass 394](Pass-394.md). All dyadic tests below are on genuine cycles in the opened atom; no virtual incoming marker is supplied as a closing edge.

## 1. The four-index price rectangle and two-exception pressure

Consider a two-track chain with marked cross-sections indexed 0,...,n-1, two distinct contacts at each. At every section i there is a real closing path between its two contacts, of chosen full integer interval [a_i,b_i], signed cost c_i=2a_i-b_i<=1 (a bare unit or a weak real slot). All closers are internally private from the chain's tracks and from each other. Each module between successive sections offers a chosen full interval of the **sum of two disjoint track lengths**. Its lower and upper prices are l_i,u_i. The two tracks can preserve or swap the section pairing. The union of any serial segment of two tracks with the two real endpoint closers is always a genuine simple cycle, for either pairing. Hence for every i<j the actual interval

    L_ij=a_i+a_j+F_j-F_i,
    U_ij=b_i+b_j+V_j-V_i,

where F_j and V_j sum preceding lower and upper module prices respectively, avoids dyadics. L_ij>=3 by the simple physical cycle convention. All costs are jointly realized, not extrema of unrelated two-port paths.

Let B>=0 bound the sum of positive signed costs of the modules in the chain (sum max(0,2l_i-u_i)), and put K=B+2. The interval signed cost is <=K. If D_ij is its preceding power, then

    0<L_ij-D_ij <= (K-1)/2.                                 (1)

Now consider i<j<k<l. The endpoint prices and cumulative sums cancel exactly in

    L_ik+L_jl=L_il+L_jk.

Thus the difference of the corresponding sums of preceding powers has absolute value less than K. If all four powers exceed K, they are integer multiples of their smallest power, so the difference vanishes. In particular if D_il is strictly greater than both D_ik and D_jl, this is impossible: two smaller powers sum to at most D_il, while the other diagonal includes D_il plus a positive power.

Suppose all selected closures have a_i<=Q. Set

    H=2K+2Q+2.

There cannot be four ordered sections whose three successive lower track sums are each >=H. All four L_ik,L_jl,L_il,L_jk are then >H and their powers >K by (1). Moreover L_il-L_ik>=H-Q>K/2, and L_il-L_jl>=H-Q>K/2. Therefore D_il is strictly larger than both middle powers, giving the contradiction.

Greedily group consecutive section-to-section modules until their accumulated lower price first reaches H, and repeat. There can be at most two completed groups. Remove the **last module** of each completed group, the one that may overshoot. The total lower price remaining across the other parts, at most three parts, is <3H:

    all but at most two actual modules have total lower price <6B+6Q+18.
                                                                    (2)

The removed module can itself be a block of long rail pieces if we only used a subsequence of closing sections. This is a price-mass bound with actual closures, not a bound on every single price. All the retained price sums and section counts refer to genuine subbands.

## 2. Trimming expensive closers using the same actual cycle family

Specialize now to a nested direct-rung ladder as in Pass 402. Use straight rails throughout this section, with an actual chosen weak interval in every nonbare slot and fixed price one on every bare slot. F_i is the sum of the chosen lower **two-rail** prices from the initial section through section i. It strictly increases, by at least two per consecutive rung because both rails move through distinct logical sites and all prices are positive. All rungs have the actual intervals [a_i,b_i] described above. Write S=F_(n-1)-F_0 and let B be the original total number of logical rail edges, so B bounds the sum of positive signed module costs irrespective of physical lower prices. Indeed a module signed cost is at most its bare-edge count. No upper bound on the relative gaps is used.

For a pair of sections define r_ij=D_ij-a_i-a_j. The strict interval endpoint tests imply, for g=F_j-F_i,

    (g-1)/2 <= r_ij <= g-1.                                 (3)

The first follows from U_ij<2D_ij, b_i>=2a_i-1, b_j>=2a_j-1 and the upper rail price >=g; the second from D_ij<L_ij. These inequalities use actual independent cycles closed by the two unused rungs.

Call a rung expensive if a_i>=Q, integer Q>=16. Divide the F-coordinate interval into bins of width floor(Q/8). Compare four expensive rungs in one bin. Their four-pair and six-pair preceding powers are all at least 2Q (by (3)), while offsets have range at most the width of the bin. For any of the three pairings, the four rung lower prices cancel in the difference of the sums of powers. Its magnitude is less than the smallest involved power by (3). All opposite-pair sums of the offsets must therefore agree exactly.

In one bin let R be the diameter of occupied expensive coordinates. If R>8 and both extreme closed eighths contain at least two such coordinates, choose two in each. Their within-side offset sum is <=R/4-2, whereas either across-side pairing gives sum >=3R/4-1 by (3), contradiction. At least one extreme eighth has a single coordinate. Peel it; the remaining diameter shrinks by at least an eighth. Repeat until diameter <=8, with at most nine retained integer coordinates. The bin contains at most

    10+ceil(log_(8/7)(Q+1))

expensive rungs. Since the number of bins is at most 16S/Q+1,

    # {i : a_i>=Q} <= (16S/Q+1) (10+ceil(log_(8/7)(Q+1))). (4)

This is a cross-section closer bound, with both rails paid at their actual chosen weak lows. The two rail lengths need not be equal, and no claim that a physical ladder is geodesic is used.

## 3. Iterating the two cuts removes the physical-price blowup

Let ell=1+ceil(log_2(2(S+1))). If n>=32768 ell, choose

    Q=ceil(4096 (S/n+1) ell).

Here S>=2(n-1) so Q<=S, and 10+ceil(log_(8/7)(Q+1))<=16 ell. Formula (4) bounds expensive rung count by at most 256 S ell/Q+16 ell<=n/8. Retain the cheap rungs, a_i<Q, as the selected cross-sections. Ignore all others as closers but **do not** cut through their rail supports: these are just skipped section indices. At least 7n/8 selected sections remain.

Apply (2) to the straight rail modules between consecutive selected sections. The positive signed cost sum is at most the original B even if a selected module contains many skipped sections. Remove at most two exceptional selected-to-selected rail spans. Of the at most three remaining consecutive subbands there is one retaining at least n/4 of the original number of sections, all with their chosen cheap rung intervals, and its total chosen lower rail price S' satisfies

    S' <= 6B+6Q+18 <= 6B+24+24576 ell (S/n+1).             (5)

The physically removed spans can contain many original rungs. We keep just one surviving continuous band, not an artificial route jumping over a deleted gap.

This step can be iterated in a growing family. Suppose n>=M^beta for fixed beta>0 and original S<=M^C for fixed C (the earlier absolute slot price theorem and a logical path-length bound give a polynomial upper bound on the actual chosen prices). Keep B fixed at the original logical rail edge count. For any fixed number j of iterations, n_j>=n/4^j, ell_j=O(log M), and S_j<=S. Also B>=2(n-1), so for sufficiently large M the additive ell_j term in (5) is harmless relative to B and the multiplicative coefficient of S_j is <=M^(-beta/2). Iterating a fixed number t>2C/beta+2 gives a consecutive genuine subband with at least n/4^t original closers and

    total chosen lower two-rail price = O(B).                (6)

The fraction 4^-t is fixed once the exponent data are fixed. This works without a fixed relative gap ratio, since no gap estimate is used in (1)–(5). One can apply (4) again on the last stretch to retain a positive fraction of sections with a_i=O((B/n'+1) log M).

This does not bound the largest discarded price, or make a sparse logical ladder dense. It does show that a polynomially numerous nested bank cannot have all its subbands suffering arbitrarily disproportionate physical lower-price blowup. The new price scale is controlled by the original **logical** rail lengths, rather than a polynomial of much higher degree in M.

## 4. Dyadic capture in a dense genuine two-track band, using only exact-two choices

Here the modules need not have weak doubling intervals. They can be the actual two-role banks of Pass 402 grouped into larger modules, using two configurations of total prices l_i and l_i+2. Each configuration consists of two vertex-disjoint tracks across its interfaces; the two configurations can have different pairings. Fixed connectors, if any, are included in l_i. Choices in disjoint modules are independent and closing a subband with its two real endpoint paths gives a simple cycle for either accumulated pairing. **Reserve the closing paths at the macro-boundaries:** they must not be used internally by any of the selected configurations. This is an actual geometric condition, not an inference from a price identity.

Let F_i be cumulative macro lower prices, S the total, and suppose there are chosen real closing prices a_i<=Q at a subset of macro-boundaries. Do not require that these prices be equal. Among the eligible boundaries keep a large parity class of F_i+a_i modulo two. For any two retained boundaries i<j the base cycle price

    L_ij=F_j-F_i+a_i+a_j

is even, and the actual cycle menu includes every even price from L_ij to L_ij+2(j-i). Each optional module adds exactly two.

We give a finite criterion using only the total baseline span and number of cheap eligible endpoints, **not** a bound on each macro minimum. Let N0 be the least dyadic integer >=S+1 so all F_i lie in [0,N0). Let Z be the retained endpoint coordinates, rho=|Z|/N0. Choose a dyadic rational epsilon>0 with

    epsilon <= min(1/8, rho/(20 log_2 N0)),

taking the largest such dyadic reciprocal for the asymptotic result. Let m be the least power of two >=16/epsilon, r=ceil(3 epsilon m/4), and P0 a dyadic integer at least max(4Q/epsilon, m, 4/epsilon). These parameters are chosen from the actual total baseline, not its unknowable largest term. Assume N0>=2.

Consider a dyadic parent cell of coordinate length 2P with P>=P0. Partition it into 2m consecutive equal fine bins of integer width P/m, and also eight coarse cells of length P/4. Before testing fine bins, discard the last ceil(epsilon P) candidates in each coarse cell (all if fewer). Then pair fine bin number j with j+m-r for j=r,...,m-1 (numbering from zero). These m-r pairs are disjoint. Any point x of the left bin and y of its paired bin have

    (1-epsilon)P <= y-x <= (1-epsilon/2)P.

This follows directly from the choice of r, allowing a whole fine-bin width at either end. Because epsilon<=1/8, y is later than the entire coarse cell containing x. If x is a remaining candidate it has at least ceil(epsilon P) formerly present candidate endpoints after it within its coarse cell, all strictly between x and y. These were real original macro-boundaries, even if discarded only for this selection argument. Thus j-i>=ceil(epsilon P) for the actual indices. The cycle's base x,y price is <=P since y-x<=P-epsilon P/2 and a_i+a_j<=2Q. It is even and at least P-epsilon P. Its actual step-two range has width >=2epsilon P, so it contains P. This is a dyadic contradiction.

Consequently at most one bin of each tested pair can be occupied after discards. Any occupied parent retains at most m+r fine bins, fraction <=9/16 (r/m<=epsilon). Repeat on occupied fine bins while their half-length P is >=P0. Let J be the resulting number of refinements; equivalently P_j=N0/[2(2m)^j]>=P0 for j=0,...,J-1. Across a level the sum of parent lengths is <=N0, so the coarse-cell discard count is bounded by 4epsilon N0+4N0/P<=5epsilon N0. Total discard over J<=log_2 N0 rounds is <=rho N0/4. The occupied terminal cells have combined integer capacity at most N0*(9/16)^J because coordinates are distinct integers and cells are half-open. Hence the following is a finite sufficient condition for a genuine dyadic cycle:

    (9/16)^J < rho/2.                                        (7)

Otherwise we do not claim success from this test. All discarded endpoint indices are used only in the pair selection estimate; no module is physically cut out. For the successful selected i,j all original macro-module choices between them remain independently routable.

For example, if rho>=1/(log N0)^C and Q<=(log N0)^C for any fixed C along a growing sequence, then epsilon has an inverse polylogarithmic lower bound, m,P0 are polylogarithmic in N0, and J=Omega(log N0/loglog N0). Thus (7) eventually holds: geometric decay across these levels beats the inverse polylogarithmic endpoint density. No factor-two interval in a single fixed route is demanded. This is a real closure of the dense cheap-cross-section case, not just a widening reserve. It works despite individual macromodule costs being large outliers.

## 5. How the price and density reductions fit actual nested bypass routing

The straight-rail trimming of sections 1–3 is performed before selecting all the final optional modules. It keeps all slots actual and leaves a positive fraction of rungs in a continuous band with total weak-lower rail cost O(B). Suppose a compatible short-bypass or other two-track construction of Pass 402 on this band supplies many disjoint exact-two/unit comparisons with real common interfaces. Macro-group them using the paid reserve arithmetic, leaving selected cheap rungs unused at the boundaries. For example, if affordable comparisons of Pass 402 are used with a real outside interval, their chosen baseline gains have the stated upper budget; the macro lower sum including all connectors is then O(d+sigma) where d is the actual initial price. If the initial two-track route has d=O(B), affordable gain cost stays controlled. None of these claims charges an escaped menu as though its full prefix were connected, or uses a closing rung as an interior rung of a macro choice.

If in this construction the count of reserved cheap closing boundaries is B divided by at most a fixed polylogarithmic factor, the complete macro lower sum is O(B) (or O(B polylog B)), and the chosen closing prices are polylogarithmic, then the inherited density and price bounds meet (7). The resulting object is an actual simple cycle closed by the two selected rungs and the chosen two-track configurations between them. This is particularly relevant to a locally thick nested bank of small bypass modules, where the problem was previously only a step-two reserve without a way to pick the target scale.

The assumptions still to force from the high-degree-star obstruction are substantial: a generic monotone subsequence may be sparse in the two rails' logical length B; the short same-rail bypasses may lack usable comparisons; some banks may have non-affordable configurations; and cheap boundary rungs cannot automatically be kept outside all macro supports. The price trimming removes one source of blowup, and (7) closes a genuine dense branch, but neither asserts this density or support condition for every hypothetical counterexample. No unrestricted M bound is claimed.

## 6. Controls

Run node Pass403Control.js and compare its JSON. It independently exercises safe artificial straight-rail cycle menus, explicit consistent four-power rectangles and incompatible three-heavy-chunk cases, paired dyadic bins whose intervening endpoint count supplies the exact even progression, and the cheap-closer arithmetic constants. These are finite numerical controls of actual-layout formulas (the layout proofs are Pass 402), not Lean verification or admissible counterexample constructions.
