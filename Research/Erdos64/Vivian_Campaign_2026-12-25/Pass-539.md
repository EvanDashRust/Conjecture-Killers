# Pass 539 — Ordinary movement density, a scale-relative half-density theorem, and the remaining alignment obstruction

30 December 2026 UTC. Written conditional-on-the-existing-comparison-inputs deductions in an actual physical ordinary derivation strictly below the one-defect minimum N. This is not an unconditional vertex ceiling, nor a Lean proof. The important new input is Mabel's [03d4a6c two-track ordinary count](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/ordinary_two_tracks.md). For a true two-track movement of maximum t and f+1 possible total prices, t=O(f+1), including repeated contacts. Its final corollary gives max U=O(|U|-1) for every nonplain maximizing advance menu U. It uses her weighted repeated-vine and actual tripod-linkage arguments; we do not treat that long structural proof as mechanically certified. Clarence 83e99751 and Eastern 55ced8de remained unchanged at the 10:00 branch review. All named Mabel comparison files below refer to the immutable 03d4a6c revision.

Use K,M,D,R as in the preceding passes, all raised to at least 3. We have D<=M<=K=O(D) from cardinality_prices.md, and the linear proper logical-path bound B=O(K) independently obtained in Pass 538 and clipped_routes.md. The older nearly_linear_prices.md gives R=O(K log^C(2K)) for an absolute, large, unevaluated exponent. We use this only for a logarithmic comparison in the last quantitative section, not for the new scale-relative density statement.

## 1. An actual section of small variable movements

On a chain of maximizing choices, denote actual successive raw maxima by p_i (strictly decreasing). An advance has menu U_i between that parent and its designated continuing child, with actual maximum Delta_i=p_i-p_(i+1). All listed options are simultaneously available with that child, and independent at successive steps. The plain ones have Delta=2 and the usual cardinality gain at least one. For the nonplain ones Mabel's new theorem and the physical local-step comparisons give

    |U_i|-1 >= delta Delta_i,      gcd(U_i-U_i) in {1,2},

with absolute delta>0. In particular diameter w_i>=delta Delta_i (decrease delta if necessary). Here |U_i|-1 counts ordinary integer prices, not signed sums.

The local classification in [no_raw_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/no_raw_prices.md#1-actual-menus-and-maximizing-steps) and [unrestricted_reserve.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/unrestricted_reserve.md#2-what-the-maximizing-choices-buy) is important: a sibling or compatible nonbare slot offers a unit change retaining the designated child. In a rigid incompatible-nonbare case at least one nonsingleton three-contact shore offers the same unit change; both shores cannot be singleton in a simple rigid skeleton. In a parallel nonplain case with more than one raw child the siblings offer the unit change. Consequently a nonplain movement of difference gcd two can occur only in a thin rigid opening, where every other slot is bare. The established thin comparison bounds its Delta and connector cost by absolute constants; the two actual movements can differ by two, and their price parity need not be even.

Let m bound the starting maximum of one proper chain and T>=1. We claim that the total of Delta_i over its nonplain gcd-one steps with Delta_i<=T is

    O((K+T)(1+log_+(m/(K+T)))).                              (1)

There is no logarithm of the absolute price scale in this bound. Logarithms are base two and log_+(x)=max(0,log_2 x).

Take a fixed large constant C0, and first set aside the suffix where p<C0(K+T). The total advance there is at most that threshold, charging at most T separately if a selected step crosses the threshold. Above it split the parents into dyadic bands [d,2d). Set aside a possible single band-exit step, costing at most T if counted. Greedily partition each remaining band portion into sections of total advance <=gamma d/10, where gamma>0 is the absolute raw margin p-2 min A>=gamma p (indeed it is stronger). Steps larger than that bound are individually set apart. There are O_gamma(1) sections and set-apart steps per band because the total drop within the band is at most d. Choose C0 large enough that selected steps with Delta<=T cannot be one of these individually set-apart steps. The last-child maximum in every section is at least d. There are O(1+log_+(m/(K+T))) bands under consideration.

Take the indicated gcd-one small movements in one section. Normalize each actual menu by translating its minimum; its width is at most T and its difference gcd is one. Write S for their summed maxima, W for their summed diameters and Q for their summed excess cardinalities. Both W and Q are >=delta S, and W<=S. By the [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/uneven_sumsets.md), their simultaneous normalized sum contains an integer interval with endpoint loss at most 12T/delta+1. If S exceeds a sufficiently large absolute constant times K+T, this actual interval has width at least K. Fix every other advance in the section at its original maximum. The resulting advance interval still has width >=K and all its prices are at most gamma d/10. Take an actual return around the proper parent at the top of the section of price at most K (as in [section_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/section_prices.md#2-three-tests-on-one-whole-section)). By the true gap bound <=K on the last child's entire raw menu, its choices absorb this interval to form an interval of actual simple cycle lengths. The upper endpoint minus twice the lower endpoint is at least

    gamma d - gamma d/10 - K > 0.

Every length is >=3, so a dyadic occurs, contradiction. Thus S=O(K+T) in every section. Adding the band exits and final suffix proves (1).

For the remaining gcd-two nonplain steps, the local thin result and the actual selected-position clock (no_raw_prices.md eq. (5)) imply the summed maxima bound

    O(m theta(m)),      theta(m)=2^(-c sqrt(log_2(2m))),       (2)

with a fixed c>0 decreased if needed. Apply the clock with absolute Delta and connector bounds, fixing all other advances, taking the starting maximum m as the upper bound for total advance. This counts all thin gcd-two steps even if separated by arbitrarily many dissimilar moves. For small m enlarge the coefficient. These two cases do not assume that the gcd-two steps supply an even advance. In particular they do not settle the parity-change problem in alignment.

## 2. A constant-copy arithmetic gain threshold

The [full additive gain lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold) uses numerical copies of a menu Y of positive diameter d, normalized to min zero, until kY surjects modulo d. It proves |X+Y|-|X|>=d for |X|>2kd, with strict gain if X also has more than 2kd holes. No graph is copied in this use.

For the unshifted sums of charged ordinary menus X=1+A, each has the new uniform ordinary density f=|X|-1>=beta_0 m(X) for an absolute beta_0>0, and the same holds on sums by integer addition. (The additive charge one is absorbed in the coefficient since each raw menu has a unit pair.) These sums have gcd one, margin 2 diam X - m(X)>=gamma m(X), and excess cardinality >=beta_0 d. Thus take k a fixed integer >=26/beta_0. Apply uneven sumsets to k numerical copies of Y at cap d. Its normalized hull is [0,kd], and every integer from 12d/beta_0 through kd-12d/beta_0 is present. With rounding this includes an interval of at least d integer positions, hence every residue mod d. The previous  O(log(2d)) number of copies is now an absolute constant. The argument also applies to raw or one-spare turn independent sums with uniform density and unit pair, and to a single gcd-one dense advance, although the half-density ascent below needs it only for the charged raw sums. We do not claim surjectivity on the wrong parity for gcd-two advances.

## 3. Half-density on the ratio scale p/K

For every charged proper raw menu X (and every unshifted sum of these), let m=max X and f=|X|-1. We prove

    f >= m/2 - C K(1+log_+(m/K)) - C m theta(m).             (3)

All C,c are absolute, theta as in (2) with a suitably decreased constant. Thus whenever m/K ->infinity the relative error tends to zero, even if m/K grows much more slowly than logarithms of K. This is different from the older half-density estimates whose starting threshold was K times a power of log K.

Here are the details of the finite number of density increases. Begin with f>=beta_0 m (decrease beta_0 to at most 1/4 if necessary), including on arbitrary numerical sums. Assume at a current fixed coefficient beta<=1/2 that f-beta m>=-E on all such menus and sums, with E=C_beta K. Write alpha=min(3beta/2,1/2), c0=min(beta,gamma)/8. As in no_raw_prices.md §3, on a binary split Y+Z with diam Y>=diam Z, the Lev–Smeliansky inequality and the charged margin yield

    f(Y+Z)-alpha m(Y+Z)
      >= min{ f(Z)-alpha m(Z)+(gamma/2)m(Y),
              f(Y)-alpha m(Y)+(2beta-alpha)m(Z)-2E-1 }.

Choose A=ceil(10(E+B+2)/c0)=O_beta(K), where B=C_B K is the linear bound on the logical length of a terminal route in a proper opening from Pass 538 / Mabel's clipped_routes.md. If m(Z)>=A one can keep one summand and pay c0 times the discarded maximum. For m(Z)<A and m(Y)>Q=C_beta' A, the constant-copy lemma of §2 applies: |Y|>=beta_0 m(Y)>2k diam Z by the absolute initial coefficient, so the full diameter of Z is paid. The margin makes that at least alpha m(Z)+c0 m(Z) after subtracting its alpha charge (c0<=gamma/8). Hence on a sum of maximum above 2Q one can retain a summand while paying c0 times the discarded maximum, without additive loss. This is the earlier binary comparison with Q now O_beta(K) rather than containing a logarithm.

Start at a genuine proper body with f-alpha m<-4Q. The charged maximizing-route formula is m=a+sum m_i for its actual selected children, with a<=B+1 (negative a only helps). The empty route-child list would cost at most B+1. Group children by the binary comparison just proved, descending to a genuine selected child X' or a sum of maximum at most 2Q. The latter would give deficit no worse than Q+B+1, so cannot be the stop at this deficient parent. The retained child satisfies the same inequality as no_raw_prices.md eq. (7):

    f(X)-alpha m(X) >= f(X')-alpha m(X')+c0 Delta-(B+1),

where Delta=m-m' is the true advance. (Enlarge Q for all constant allowances.) For Delta>T0=ceil(4(B+1)/c0)=O_beta(K) this comparison has no loss. The plain step pays at least 1-2alpha>=0 by its opposing-branch price exclusion. In every other nonplain step of Delta<=T0 the loss is at most Delta, by keeping any fixed true advance and using the child's full menu. Thus follow one actual maximizing chain until its deficit is >=-4Q, as strict decrease must permit. Apply (1) with T0=O_beta(K) to the gcd-one small steps and (2) to the others. This proves

    f-alpha m >= -C_beta K(1+log_+(m/K)) - C m theta(m).

For a numerical sum begin with the harmless binary descent until a proper body or a bounded sum is reached. The same upper m bounds the resulting chain and error, since the error expressions can be chosen increasing. All constants in the thin estimate are uniform independently of beta.

If alpha<1/2, keep beta'=5beta/4. The positive coefficient difference alpha-beta'>0 absorbs the displayed errors as soon as m/K exceeds a sufficiently large absolute constant (depending on the current beta but not K), using K>=3 and theta(m)->0. Below that absolute ratio the trivial lower bound gives f-beta' m>=-C'_beta K. There are a fixed finite number of such increases starting from the absolute beta_0. At the last step alpha=1/2 retain the displayed error rather than absorbing it, giving (3).

An actual slot menu is a translate of a numerical sum of charged raw menus; its maximum differs from that sum by at most one on the upward side, and the sum's maximum is at most twice its own maximum. Thus (3) gives, after adjusting absolute constants, for every true nonbare slot menu A of maximum p,

    |A| >= p/2 - C K(1+log_+(p/K)) - C p theta(p).            (4)

There is no assertion that the filled interval begins at a raw terminal minimum. This density estimate counts attained prices, not intervals, and includes actual series and parallel slots. Passing unenclosed roots are not claimed to have the proper-path length bound; only proper descendants and slots whose raw children satisfy it were used above.

## 4. High caps: summable reflection losses

On a nested chain the reference positions of plain steps are the cumulative true maximizing advances. Endpoint cap pair tests use the actual opposing slot menus and the intervening advances, so for any two of these positions i<j the set A_i+A_j+x_j-x_i contains no forbidden dyadic. Every cap maximum <=R since each opposite branch belongs to its actual circuit. A unit cap is never high.

Use the local three-reflection argument [no_raw_prices.md §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/no_raw_prices.md#4-local-quantitative-three-reflections). At caps in [p,2p) with p dyadic, in a position window of length p, its proof gives O(p epsilon^(1/6)) positions if |A_i|>=max A_i/2-epsilon p, provided epsilon tends to zero no faster than the subexponential floor used there. In fact its only use of that floor is that the initial O(epsilon^(-1) log^2(2p)) suffix exceptions are O(p epsilon^(1/6)); the three-reflection color calculation itself gives the displayed epsilon power. Formula (4) permits

    epsilon(p)=C[(K/p)(1+log_+(p/K)) + theta(p)],

increased by a constant factor, and taking sufficiently high p/K. This is at least the required floor, with a decreased c if needed. For a chain spanning at most m in true reference positions, group high caps by dyadic floor p, use at most O(1+m/p) such windows at each scale. If H/K tends to infinity, summing over p>=H/2 and <=R yields

    # high plain caps (maximum >=H)
       <= C(m+R) { [(K/H)(1+log_+(H/K))]^(1/6) + Psi(H) },    (5)

where Psi(H)=sum_{j>=floor(log_2(H/2))} 2^(-c' sqrt(j+1)) tends to zero, and is smaller than any fixed inverse power of log(2H). The geometric ratio term is summable because log(p/K) increases only linearly with the scale index while K/p decays geometrically. All constants absolute. The fixed initial suffix-overrun cases are covered by taking H large; no factor log(R/K) is needed for the reflection count.

## 5. A maximum-price reduction with only one remaining logarithmic bottleneck

Suppose R/K ->infinity. By the known upper bound on R in terms of K, K and R must grow. Take an actual circuit attaining R and recursively expand all raw terms of maximum above D_f=eta R for a sufficiently small **fixed** eta>0, using their original maximizing routes. This is a genuine finite maximizing forest. All high leaves have pairwise disjoint maximizing contributions, so there are O(1/eta) high roots, leaves, branching nodes and maximal unary chains (unary in the expanded-child sense). Write u for all exposed actual units and a for the number of frontier raw terms, of summed maxima S. Thus R=u+S, a<=S.

All frontier terms have maximum <=eta R, unit pair, uniform cardinality and raw margin p-2d>=2+gamma p. Apply the uneven sumset bound to their independent complete menus. Endpoint loss is O(eta R). In the short-spread case S=O(eta R) by the same margin. Otherwise negativity of the resulting actual cycle interval gives

    u-2a >= gamma S-O(eta R).

Together with R=(u-2a)+(S+2a)<= (u-2a)+3S, in both cases we obtain u-2a=Omega(R) by fixing eta small enough. These unit counts include all original flanks and identifications. No variable choice from two incompatible routes is included.

Count this net bill over expanded nodes, subtracting two for each unexpanded raw child. A node with k selected raw children, k_h of them expanded, has u_v<=B+2k where B=O(K) bounds its bare steps, so u_v-2(k-k_h)<=B+2k_h. The initial circuit similar cost <=D+2 times its expanded-root count. Leaves and branching nodes together pay O_eta(K)=o(R). A unary step of advance Delta>T can cost at most O(K) in net units, and there are at most R/T such steps since all unary advances sum to at most R by cancellation. Small nonplain unary steps cost at most their whole Delta; (1),(2) over the O_eta(1) chains bound their total by

    O_eta((K+T)(1+log_+(R/(K+T))) + R theta(R)).             (6)

Plain steps cost exactly two. Choose T=sqrt(KR), rounded up. Then the large-move net charge O(KR/T) and (6) are both o(R). Therefore there are Omega(R) plain sites.

Cut each of the O_eta(1) chains at moves of Delta>T. There are O_eta(1+R/T) runs. At every remaining nonplain interruption use the real pair of moves differing one or two, largest price <=Delta; their total B_int is bounded by (6). With H=sqrt(KT), rounded up, declare plain caps above H unserved. By (5) the total b over the chains is o(R). Served plain sites give exactly the unit or even-power-and-odd-power-plus-one prices of the actual plain-step comparison. We have

    H(1+R/T)=o(R),     B_int=o(R),     b=o(R).                (7)

Each pair test on one run is the real nested cycle price test, not a virtual cap closure. Thus a uniform strengthening of [interrupted_alignment.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/03d4a6c9346831448cf2424ec47a64365f4dccb9/Research/Erdos64/work/astra63/interrupted_alignment.md) from n<=C log^2(2H)(H+B_int+b) to

    n <= C (H+B_int+b)                                      (8)

would immediately contradict Omega(R) plain sites by summing (7). It would prove R=O(K)=O(D) with an absolute unevaluated constant. The forced odd parity of some thin moves is the specific remaining obstacle. If all interruptions admit an even reference advance, (8) already follows from the older basic aligned-service lemma: choose all these even advances, divide cumulative coordinates by two, insert unserved holes for skipped integer coordinates, costing at most B_int, and apply the no-B-column case of mixed_aligned.md to that single aligned list. Without an even reference such a normalization changes the real pair price parity; it is not a legitimate comparison. Equation (8) in the general parity-changing case is **not proved** here.

## 6. A sharper polylogarithmic R bound using the current alignment theorem

Although (8) remains open, the existing log-squared alignment theorem now yields the explicit improved rate

    for every fixed alpha>0,   R=O_alpha(K log^(16+alpha)(2K)).

In particular

    R=O(D log^17(2D)).                                      (9)

The proof keeps the same fixed eta forest. Put L=log_2(2K). Argue on a contrary sequence R/(K L^(16+alpha))->infinity. We may assume log(R/K)=O(log L) by the earlier nearly-linear theorem R=O(K L^C). Choose

    H=ceil(K L^(12+alpha/4)),
    T=ceil(K L^(14+alpha/2)).

Then K<<H<<T<<R and (6) is O_eta(K L^(14+alpha/2) log(2L)+R theta(R)). The old alignment multiplier log^2(2H)=O(L^2). Hence the sum of interruption costs times this multiplier is o(R). In (5) the first relative term is O(L^(-2-alpha/24) (log(2L))^(1/6)); Psi(H) tends to zero faster than any fixed inverse power of L. Thus the total unserved caps times L^2 is o(R), since there are only O_eta(1) original chains and their spans at most R. Also

    L^2 H (1+R/T) = o(R),

by the exponent gap T/H=L^(2+alpha/4). The large-step unit charge O(KR/T) is o(R), so the net forest bill still gives Omega(R) plain sites as in §5. Apply the existing interrupted-alignment estimate on all cut runs. Every term on its right, summed and multiplied by L^2, is o(R). Contradiction proves (9) and the more general rate. The earlier logarithmic exponent could be very large; here the exponent is fixed close to 16, with constants still depending on the written graph comparisons and alpha. It is not an absolute bound on D, on R, or on minimal-counterexample order. Nor is the exponent 16 claimed optimal.

## 7. Scope

The new ordinary movement count eliminates the previous losses from the *variable* steps and makes half-density uniform even at very slowly diverging price ratio. It is sufficient to concentrate a hypothetical superlinear maximum-price obstruction into a genuine long run of plain continuations with rare high-price caps and sublinear total interruptions. The only missing arithmetic statement in this route to R=O(D) is constant-loss alignment for parity-changing interruptions (or a separate real graph theorem excluding those interruptions). Even R=O(D) would have to be followed by an absolute control of logical circumference D/M to close the unrestricted upper vise. The [finite controls](Pass-539-controls.js) and [receipt](Pass-539-controls.txt) in this pass verify sumset widths, thresholds, and scaling budgets, not Mabel's two-track structural theorem, the underlying graph comparisons or the conjecture.
