# Pass 468 — Span-adaptive reflections lower the unrestricted polynomial price exponent from 13 to 5 (up to logarithms)

29 December 2026 UTC. Independent written improvement of Mabel's new [polynomial control from circuit minima](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/polynomial_minimum_prices.md). The new step is a span-adaptive version of her three-reflection count using the **actual length of the selected chain**, not the potentially much larger maximum cap price. No (V), (W), or relative-gap hypothesis enters. This substantially reduces the physical price scale once the true minimum parameter is bounded. It does not yet bound that parameter solely in terms of the opened logical circumference.

## Statement

Use any actual ordinary derivation strictly below the [one-defect order minimum N](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/terminal_comparison.md), allowing arbitrary parallel strings and no raw interval assumption. Define
```
  K = max(3, maximum over actual logical circuits of sum of true slot minima)
  R = maximum over the same circuits of sum of true slot maxima.
```
Their definition includes both branches of a parallel node and uses actual units and identifications. There are absolute, unevaluated constants A,B such that
```
                         R <= A K^5 (log_2(2K))^B.                (1)
```
In particular, for every fixed eta>0 this gives a bound O_eta(K^(5+eta)). The previous written exponent in this same comparison class was 13. We retain earlier dependencies, including Mabel's [unrestricted partial reserve](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/unrestricted_reserve.md), her [half-density estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/half_density_minima.md), and the fixed-price cap clock. We do **not** use the old K^13 conclusion as an input to (1).

## 1. A reflection bound with two independent scales

Consider distinct integer positions x_i of total span at most Tn, with T an absolute fixed constant, with available finite positive integer menus A_i. Assume every pair with x_i<x_j has
```
                  A_i + A_j + x_j-x_i
```
avoiding every dyadic length at least four. All tests below are on these actual pair prices when applied to a physical nested chain. Suppose
```
             r_i=max A_i<=R,       |A_i|>=r_i/2-E.
```
Take an absolute integer loss budget Lambda>=max(8,E). We will count indices with r_i>=H, where H is a sufficiently large multiple of Lambda and n>=H. For any fixed cutoff multiplier the result proved below is
```
 # high positions <= C_T [ n log²(2R)/Lambda + log²(2R)
                           + n (Lambda/H)^(1/4)
                           + n (Lambda/n)^(1/4) log_2(2+R/n) ] .    (2)
```
The constant is absolute for fixed T. The key change from the earlier argument is that the reflection margin at a price scale t is chosen from min(t,n), rather than t alone. A cap may be much larger than the physical chain span; that cannot force us to count in fictitiously large position windows.

### Strict-suffix discard (once across all scales)

Flag a menu if max_{0<=u<=r_i}(2|A_i intersect [1,u]|-u)>=Lambda. Truncate a flagged menu at the first maximizing u. Then u is occupied, u>=Lambda, and each of its nonempty suffixes is strictly more than half full: any strictly earlier prefix attained smaller excess. This is the [strict-suffix pair count](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/rail_tail.md#how-many-at-one-scale) with threshold one, applied directly to the integer-price arithmetic. In a position interval of length t at a dyadic floor t of u, it bounds these indices by O(log(2t)). Tested powers there are >=4 since u is large (we use Lambda>=8 in the application). For the whole span Tn and all truncated floors between Lambda/2 and R, the sum is O_T((n/Lambda+1)log²(2R)). In particular discard is charged *once*, at the truncated menu's scale, even if it came from a very different original price scale.

Every unflagged menu has, in every suffix of cardinal length v ending at r_i, at least v/2-2Lambda members. Indeed the total prefix excess at r_i is >=-2E and all earlier prefix excesses are <Lambda. Subtraction gives the bound.

### Actual overlap geometry at scale t

At each dyadic floor t of r_i>=H, define
```
                   L_t=min(t,n),   h_t=ceil(sqrt(Lambda L_t)).
```
Take H>=1024Lambda. In the regimes we use n>=H, so h_t is small compared with L_t and at least Lambda. To avoid confusing h_t with a hit position, write h=h_t for this subsection.

In class I keep those maxima r_i<=2t-h and partition the positions into windows of length floor(h/4), testing against the power 2t. Use P=t and guard g=1. In class II keep maxima r_i>2t-h and partition positions into windows of length floor(t/4), testing against 4t. Use P=2t and guard g=h+1. These powers are real dyadic targets in the pair arithmetic. All quantities are integers except for harmless rounded window endpoints.

For two positions x_i<x_k in the same window put B_i=A_i-x_i and C_k=2P-A_k-x_k. They are disjoint by the forbidden pair sum. Their ambient overlap, when nonempty, is precisely
```
                    [2P-r_k-x_k, r_i-x_i].
```
To check the endpoints, in class I the separation is <=h/4 while r_i,r_k<=2P-h; in class II the separation is <=t/4 while r_i,r_k<2t=P. These inequalities put the lower endpoint of C_k above that of B_i and the upper endpoint of B_i below that of C_k. The overlap is a suffix of each price domain, reversed for C_k. Thus at most 4Lambda of its integers are uncovered by the two disjoint sets. Moreover P-w is in the ambient overlap whenever
```
                         x_i+g <= w <= x_k-g .
```
For class I this follows from r_i,r_k>=P; for class II both are larger than P-h.

### Local three-reflection count uses the actual window span

Fix the first and last positions x_i,x_k of a window containing m occupied centers. On the integer interval [x_i+g,x_k-g] color w by membership of P-w in B_i. For any inner center x_j=r and integers r-d,r+d in this coloring interval, their colors are different except for O(g+Lambda) positive distances d. Here is the actual reflection reasoning. Ignore d<g. The overlap of B_i with C_j at P-(r-d) forces the complement of the B_i color unless that point is one of the at most 4Lambda uncovered points. Membership in C_j there is exactly membership in B_j at P-(r+d). At this latter point the overlaps of B_j with C_k and B_i with C_k force the two B colors to agree, aside from at most 8Lambda further holes. The distinct values of d are charged at most once per hole in each of the three comparisons. Thus the exceptional distance count is at most g+12Lambda (up to endpoints). No assumption that whole price domains have small absolute gaps is used here.

Write W for the actual span of the window, or any upper bound on it. We claim
```
                    m <= C ( sqrt((W+1)(g+Lambda+1)) + g+1 ).   (3)
```
If m<=20g+20 this is immediate. Otherwise take the middle half of its ordered positions. They have integer-distance margin at least m/4-O(1) from the extreme positions. Some interval of length floor(m/10) contains m' >= c m²/(W+1) of them, by partitioning their actual span into intervals of that length (W>=m-1 since positions are distinct). For any three distinct centers r,s,t there, their three points r+s-t, s+t-r, t+r-s lie in the coloring interval, by the guard and the chosen margins. At the three centers the respective pairs of these points are reflections of each other. They cannot all have opposite colors because only two colors exist. Each triple therefore charges an exceptional reflection distance at one center. For any center and distance there are at most 2m' ordered pairs of other centers with that distance. Counting triples gives m'=O(g+Lambda+1), including m'<3. This proves (3). Importantly the partition in this proof is on the actual W, not on the integer cap's upper price. Replacing W by t regardless of the positions would discard the principal gain when t>n, and even loses a factor for the smaller class-I windows.

### Sum the actual windows

In class I there are O_T(n/h+1) windows of width at most h/4. By (3) with g=1, their total positions are O_T(n sqrt(Lambda/h)), because h<=n. In class II there are O_T(n/t+1) windows. Their actual spans are at most O_T(min(t,n)); g=h+1. Now h>=Lambda and h<=min(t,n) up to rounding. If t<=n, (3) gives total O_T(n sqrt(h/t)); if t>n it gives O_T(sqrt(n h)). Consequently both classes have combined bound
```
                   O_T( n (Lambda/min(t,n))^(1/4) ).             (4)
```
All constants absorb the integer rounding (H>=1024Lambda keeps all denominators positive).

Sum (4) on dyadic t>=H/2 up to n. The decreasing geometric sum is O_T(n (Lambda/H)^(1/4)). Above n there are O(log_2(2+R/n)) relevant scales, each costs O_T(n (Lambda/n)^(1/4)). Together with the single strict-suffix discard this proves (2). This is a finite arithmetic statement with arbitrary E and Lambda; it does not require that R be polynomial in n.

## 2. Apply it to the real maximizing chain

We reproduce only the structural inputs of Mabel's polynomial proof, not an additional assumption on activated raw intervals.

* By her [unrestricted reserve/frontier theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/unrestricted_reserve.md#3-the-partial-expansion), when R/K² grows, a partial maximizing forest starting on a circuit attaining R contains Omega(R) expanded plain nodes. A plain node is parallel and its chosen branch has just one raw child. Before the stopping test the number of expanded branching, leaf and variable unary nodes, and the number of their children that can still be expanded, is O(K). Deleting these nodes leaves O(K) chains of consecutive plain or thin unary moves. One has length n>=c_0 R/K for an absolute c_0>0, and n<=R by strict maximum descent.
* At each plain step the through advance is two and its opposing menu A_i is unit or offers a power price at least four and a consecutive pair (separate witnesses allowed). Its maximum is at most R. Each thin rigid step has bounded advance and bounded two-track cap, uniformly independent of K, by the embedded-loss and two-mark comparisons. Use the lower of its two genuine advance options separated by one or two. At plain steps take the exact two units. Every step's advance and the indicated thin caps are bounded by one absolute T. The positions of plain steps therefore lie at distinct integers in a span of at most Tn, starting from the cumulative advances. All their pair costs A_i+A_j+x_j-x_i are genuine nested cycles by the cap construction cited in [Mabel's theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/polynomial_minimum_prices.md).
* The number of thin steps is o(n). This is already in her proof: the [metric estimate for small-edited cap positions](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/no_raw_prices.md#the-clock-for-selected-positions), applied with total advance bound Tn and fixed cap/advance bounds, would bound log(2Tn) if a positive fraction were thin. No large plain cap participates in that argument.
* By the [half-density result](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/half_density_minima.md), including its real-slot clause, every nonbare plain opposing menu satisfies |A_i|>=r_i/2-E, with E=C K³(log_2(2K))^C for an absolute C.

Set
```
            L=ceil(log_2(2R)),
            Lambda=ceil(E)+L^4+8,
            H=ceil(A0 Lambda)
```
for a sufficiently large fixed cutoff multiplier A0, chosen below. Suppose R/(K²Lambda) is unbounded. Passing to a contrary sequence, n>=c_0 R/K implies n/(K Lambda)→∞, hence H=o(n), K H=o(n), R→∞ and n>=H eventually.

Apply (2) to the plain positions (unit rungs are not high). The prefix-discard proportion tends to zero since Lambda>=L^4 and n/L²→∞. The scales t>n contribute
```
           O( (Lambda/n)^(1/4) log(2+R/n) )
              <= O( (K Lambda/n)^(1/4) · log(2K)/K^(1/4) )
              = o(1).
```
Here the final elementary factor is bounded even if K stays bounded. The scales up to n cost at most C_T A0^(-1/4) as a proportion of n. Hence, for any desired fixed positive rho, one can choose A0 before taking the limit so that the high-price count is at most rho n eventually. We only need a sufficiently small fixed fraction. Unlike the previous proof, there is no term R^(8/9) to compare against R/K, nor any need to force H>=K^11 to make such a term small.

## 3. The same physical low cap ends the chain at the new threshold

Fix tau>0 sufficiently small that tau<1/8 and T tau<gamma/8, with the absolute charged margin gamma. Choose rho<min(1/32,tau/100), then choose A0 as above. In the first floor(n/4) steps there is a plain position i whose opposing menu is nonbare with maximum <H. Otherwise apart from at most rho n high positions and o(n) thin positions all those positions would have a unit opposing edge. Two consecutive unit opposing rungs give a square, since the intervening plain advance is two. A quarter-length segment cannot be almost entirely unit rungs without adjacent units. Fix a consecutive pair in the chosen low nonbare menu, at price <=H.

Exactly as in Mabel's physical reserve argument, among the next floor(tau n) steps there are fewer than K thin steps. If there were K, make the cycle closing at i with its fixed consecutive pair, use the genuine independent thin moves (of one or two units) at K of those positions and finish with the whole next child's price menu. The reserve width is at least K: it starts with an adjacent pair, and shifts by one or two preserve the interval at every step. Its lower endpoint is at most H+2+T tau n, including the two leads at i. The child's true maximum is at least n/2 by the further steps of strict maximum descent; the child's entire price span is absorbed using its absolute gap bound K. The true raw margin gives an actual cycle interval of excess at least
```
                    gamma n/2 - H - 2 - T tau n > 0 ,
```
since H=o(n). This contradicts dyadic exclusion. The cap and inner path choices use private occurrences, not a copied realization of the chain. Therefore the selected interval contains at most K-1 thin steps and splits into at most K consecutive plain runs.

Within each plain run the position spacing is exactly two. Discard the high opposing menus, charged at most rho n in total **over all runs**. Every remaining opposing menu offers one or a power at least four below H. Thus the [aligned count with no type B columns](https://github.com/EvanDashRust/Conjecture-Killers/blob/ab6f77726489fe37818c4451f5aba8fb03ec0e2c/Research/Erdos64/work/astra63/mixed_aligned.md#counting-lemma) bounds each run by 14 times its discarded count plus 8S+6 at the first power S>=H (strictly above the retained powers). In total the selected interval length is at most
```
                   14 rho n + O(KH+K) ,
```
counting its thin steps as well. Since KH=o(n) and 14rho<tau/2, this is strictly less than floor(tau n), the final contradiction. This completes the proof that R=O(K²Lambda).

## 4. Extract the polynomial exponent without a bootstrap assumption

From the previous conclusion,
```
            R <= C K² ( C' K³ log^{C'}(2K) + log^4(2R)+O(1)).
```
If the first term dominates, (1) follows immediately. Otherwise R<=C''K² log^4(2R). Taking a binary logarithm, y=log_2(2R) satisfies y<=2log_2 K+4log_2 y+O(1); for large y the second term is <=y/2. Thus y=O(log(2K)), and the second term is itself O(K² log^4(2K)). This proves (1) after increasing the absolute logarithmic exponent and constants. It works when K remains bounded as well: the contrary sequence would have R→infinity, whereas the logarithmic alternative cannot persist. No prior polynomial upper bound for R was used in the inversion.

## 5. Consequences for the vertex-vise search

Every proper raw maximum and every slot maximum lies on an actual logical circuit, so it obeys (1). Every physical cycle in the ordinary body projects to a simple logical circuit in some opening, or descends inside a single constituent until this occurs, by the physical-slot argument of [Pass 467 §2](Pass-467.md#2-quadratic-physical-circumference-gives-a-smaller-conditional-vertex-ceiling). Thus the **physical circumference** is at most R even without V on any proper raw. Applying the component-count and elimination-depth estimate of Pass 467 §1 (two marked poles) gives
```
                      |Y| <= 2 · 3^(A K^5 log^B(2K)).           (5)
```
This remains a conditional vertex bound in terms of the true-minimum circuit parameter K, not a bound on K from the logical circumference M.

A true root path maximum is at most K R: compare its logical route with a minimum-weight terminal route, whose number of slots is at most its cost <=K. Split this shorter route at visits to the former. Each proper excursion closes with a span of the former to a logical circuit, so the true max price on that span is at most R. The common-edge case also lies in a circuit. Summing the spans covers every part of the former even if visits are out of order. Thus the root price is O(K^6 log^B K), replacing the earlier direct K^15 price bound. The physical circumference estimate (5), not a longest-path surrogate, is the useful order conversion.

The primary obstacle is now concentrated in K itself. In [Mabel's signed-deficit descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/signed_gap_descent.md#4-what-a-superlinear-minimum-would-require), for K/M→infinity choose a power P in [K/3,2K/3], and the deepest violating circuit of true minimum >1.02P. Its exceptional raw sublist has collective minimum Omega(K) and each term has p_i≳K/log K and negative surplus at least a constant times its own d_i. The donor trim count of exceptional occurrences is O(log²(2P_*)), where P_* bounds actual proper raw maxima. With (1), log(2P_*)=O(log(2K)); thus at least one genuine proper raw term has
```
                       d_i ≳ K/log²(2K),
                       p_i ≳ K/log(2K),
                       E(A_i) <= -c d_i .
```
Its own maximum circuit minimum K_i is at most 1.02P<0.69 K by the deepest choice, and at least twice d_i by the circuit through two disjoint terminal routes. This quantifies the descent into a genuine smaller raw problem whose minimum scale is large and whose signed deficit is negative. One can iterate if K_i remains sufficiently larger than that subtree's logical circumference, but neither this logarithmic payment nor the polynomial true-price bound alone proves K=O(M). Please keep this distinction in any claimed counterexample ceiling.

## Independent controls and limits

[Control](Pass-468-controls.js) and [receipt](Pass-468-controls.txt) check first-maximal prefix truncation and strict suffix density, the absolute suffix loss for unflagged menus, actual overlap endpoints in both price classes, the binary three-reflection conflict over all small colorings, and the span-adaptive rate formula over widely unequal simulated scales. These are elementary finite controls, not a proof of the earlier graph comparison lemmas, the half-density theorem, or a Lean replay. The chain proof retains exactly the physical unary/rim and aligned-count inputs of Mabel's polynomial result.

**Status:** The raw-predicate-free polynomial price exponent has dropped from 13 to 5 up to logarithms, with the vertex-order exponent correspondingly reduced. No uniform upper bound on K or unrestricted minimum vertex order, and no verified solution of the conjecture, is claimed.
