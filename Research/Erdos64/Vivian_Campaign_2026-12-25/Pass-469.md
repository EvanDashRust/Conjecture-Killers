# Pass 469 — A large signed loss forces two physically separate smaller signed losses

29 December 2026 UTC. Independent extension of Mabel's [signed-gap descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/signed_gap_descent.md), using her new [section pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/section_prices.md). The latter supersedes the price exponent in Pass 468: (R=O(KM\log^C(2K))), without V or W, where M is logical circumference, K the greatest true minimum circuit price and R the greatest true maximum circuit price. The present pass turns the single severe-descendant obstruction into a *binary* fork of actual smaller bad bodies, with a quantitative depth and palette ledger. It does not yet bound K.

## 1. Two real routes through a body with bad interval surplus

For a physical ordinary raw body Y below N write A for its actual terminal menu, d,p for its minimum and maximum, and
```
s(Y)=max_{[l,u] subset A}(u-2l),     delta(Y)=(1-s(Y))_+ .
```
The maximum runs over nonempty consecutive integer intervals, including singletons. In particular delta(Y)≤d+1. Suppose s(Y)≤-D with positive D. Use the actual opened skeleton of Y in its derivation, with the marker omitted. It is 2-connected in the rigid case, and the two alternatives make a circuit in the parallel case. Take two internally disjoint simple logical terminal routes P_1,P_2 forming a logical circuit. Their union has at most M logical edges. Both routes are genuine independent through-price choices; no marker is used.

On route i let k_i be the number of raw terms used, u_i the real unit count and w_i=u_i-k_i≤the number of logical slots on the route≤M. All route prices are
```
                        w_i + sum_{terms a on route i}(1+A_a).
```
This is the charged convention, including possible identifications and actual leads. There is no restriction on k_i besides the actual slot model. Any interval inside this sum has excess at most -D, since it is an interval of prices of Y itself.

Take an integer cutoff T. Pool all terms with true maximum p_a≤T into one charged numerical sum. By the [explicit interval-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) it has an interval with combined excess at least the sum of the full-menu charged excesses minus 3E_T, where E_T=2^38 T(1+ceil(log_2(T+1))). If the trimmed interval is empty, its hull width is below 2E_T and the minimum singleton gives the same weaker bound. This test concerns distinct actual terms on one route. Each full charged excess is p_a-2d_a-1≥0 by the ordinary margin. On every term with p_a>T use an interval attaining its best surplus: its charged contribution is s(A_a)-1≥-delta(A_a). Hence **separately on each route**
```
       -D >= -w_i-3E_T-sum_{a on route i,p_a>T} delta(A_a),
```
or
```
        sum_{a on route i,p_a>T} delta(A_a) >= D-M-3E_T.         (1)
```
This is a terminal deficit argument on Y itself. It differs from charging just the union of the two routes as one circuit: each half must pay the loss even before the other half is used.

Choose any sufficiently small fixed absolute c>0 and T=floor(c D/log_2(2D)). For D above an absolute threshold, take c so that 3E_T≤D/4. When D≥4M, (1) gives at least D/2 units of large-term deficit on *each* route. More generally the combined available deficit on the two routes is at least 2D-2M-6E_T, and can be made arbitrarily close to 2D on the scale D when D/M→infinity by choosing the fixed c small enough. We do not suppose that any of these terms passes V, and a large negative loss is not charged to the bare count twice.

## 2. Count all the large raw terms on this exact circuit

Let K,R denote the global minimum/maximum price parameters of the actual derivation, and L=ceil(log_2(2K)). Mabel's new theorem gives R≤C KM L^C, M≤K, so log(2R)=O(L).

Fix the absolute-order bare-leaf donor as in [the high-ratio donor trim](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/donor_trim.md), with constants v and R_d=v/(a+1). By [unconditional physical detour divergence](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/physical_detour_diverges.md), for all sufficiently large p a raw ordinary term has p≥4R_d(d+1). This uses the existence of the uniform threshold in that theorem, not a guessed numerical value. Increase D by an absolute threshold so every p>T qualifies. No availability of a fresh large donor is assumed. The chosen bare leaf is a genuine bounded physical body; donor copies are licensed by strict order in the cited trim.

Apply the raw-occurrence version of [signed-gap descent §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/signed_gap_descent.md) to the **whole actual circuit** P_1 union P_2. It says that for any subfamily S of these high-ratio raw terms with maxima ≤H_0,
```
                  sum_{S} p_a <= C (M+H_0 log(2H_0)+1).         (2)
```
This follows from retaining every omitted body, applying the explicit endpoint loss to the selected list, and the actual donor inequality there. It counts occurrences, not just distinct slot names. Each selected occurrence is disjoint in open interior and every exterior price is genuine on this circuit.

For a dyadic shell H_0/2<p_a≤H_0 containing some term with p_a>T, (2) gives count O(M/H_0+log(2H_0)). Since D≥4M and H_0≥T≈cD/log D, this is O(L). Every term on these two selected routes has maximum at most p(Y), simply because every choice lifts to its parent; in particular p(Y)≤R when Y is proper. Summing only the nonempty shells above T gives the more localized bound
```
              # terms with p_a>T
                <= C_0 L (1+log_2(2+p(Y)/T))
                 = O(L(1+log(2+p(Y)/D)+log log(2D))).            (3)
```
The crude uniform form is C_1 L². There is no need here to discard a further O(M) tail of small maxima: the large cutoff T is already at least a constant times M/log(2R). Every large term has been counted, so (1)'s deficit mass is preserved.

Choose Q=ceil(C_2 L²) large enough using these absolute constants, and impose D≥D_*=C_3(M+L²+1)+D_0, where D_0 is the absolute threshold just noted. Then each of the two routes contains a raw term Z_i with delta(Z_i)≥D/(2C_1L²). Increasing C_2,C_3 to pay the additive one in s=1-delta gives the principal result:
```
            s(Z_1) <= -D/Q,       s(Z_2) <= -D/Q .             (4)
```
Each term is a strictly smaller actual raw child. Their open interiors are disjoint (they are on distinct logical routes). Both true minima are at least D/Q because the singleton minimum itself has excess minus that minimum. More precisely the individual deficit payment is at least D divided by O(L(1+log(2+p(Y)/T))), from (3). This reduces that denominator when the ratio of maximum price to the severe interval loss is small.

## 3. Actual binary lifts, pair closure, and variable advances

The two children in (4) are not simply two unrelated negative examples. Fix all other raw terms in their respective routes at their actual minima, and count all the genuine units. Let b_1,b_2 denote these exterior costs, omitting the selected child in each route. Then
```
       A(Y) contains (A(Z_1)+b_1) union (A(Z_2)+b_2),
       A(Z_1)+A(Z_2)+b_1+b_2 avoids the dyadic lengths.           (5)
```
The outside costs are actual flanks, not free variables obtained by reusing one child. The second assertion is a simple circuit through both selected occurrences on the disjoint logical routes. The sum of these costs and both actual child minima is at most K, by the true minimum price of that whole circuit. Their minimum advances are positive by the physical decomposition (in the rigid case a route through the child includes another logical slot; in a plain parallel step both outer leads are edges). Identifications cost zero exactly where prescribed. These are real binary lifts and the closure cost is bounded by the sum of the two possible maximal movements.

There is also actual variability at every nonplain fork. The two selected slots are distinct. At a parallel opening, if there is a sibling raw body in either chosen slot its unit change varies the corresponding move while preserving the selected child's entire menu. Otherwise it is the two-branch plain split with singleton movements of two edges and closure four. At a rigid opening, if the two selected slots can be traversed together on a terminal route, one child's move can vary the other raw body, and conversely. If they cannot be traversed together, by the [three-edge criterion and nonplain-step comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) the two slots and marker form a genuine three-edge cut. On a nonsingleton shore, which must exist, the marked terminal to crossing-contact passage has a unit change by the one-spare theorem. It combines with the appropriate opposite shore and fixed slot flanks, while leaving the continuing child's menu intact. Thus an actual movement with two consecutive added prices is available at every nonplain fork. These new movements need not be the movements used to define the closure b_1+b_2; there the two fixed paths are still used. No disjointness of two different approaches on a single shore is inferred.

One important limitation: unlike a genuine full binary split in [the binary-frontier argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/binary_frontier.md), equation (5) gives **inclusion** in the parent's menu, not equality in general. An available power passage at the parent may use a different route or child; one cannot simply propagate its power color downward through this selected forest. The plain case does have equality. A quantitative palette argument for this new branching obstruction must deal with this distinction rather than assume the earlier full-split theorem applies.

## 4. A full physical tree of severe descendants unless the initial loss is small

Fix global L and Q as above. Apply (4) recursively, always taking one child on each of the two routes. Actual orders strictly decrease down each branch. For any h≥1 satisfying D/Q^(h-1)≥D_*, this yields a full binary tree of actual negative-surplus occurrences through depth h. At depth t their losses and minima are at least D/Q^t. Each pair at a fork has the real closure (5) and the movement alternatives just discussed. Interiors below different branches stay private by nesting the physical slots. Thus all branches of this tree use actual geometry, not abstract replicated price sets.

On the sequence K/M→∞ considered in [Mabel's latest signed-loss consequence](https://github.com/EvanDashRust/Conjecture-Killers/blob/30dc42237e08bb359e5794b763f9f443b67d74ad/Research/Erdos64/work/astra63/section_prices.md#what-an-unbounded-ratio-km-would-still-need), a proper starting term has d≥c K/L² and s≤-c'd. Thus we can take D≥c''K/L². In particular whenever K is larger than M by a sufficiently high power of L, the exceptional raw obstruction cannot terminate in just one descending chain. It must generate a genuine binary bank of the above depth, quantitatively at least the integer part of
```
                    log(D/D_*) / log(Q)
```
when that ratio is positive. At depth t, the ratio p_i/d_i is at most R Q^t/D=O(M L^C Q^t), by the latest R bound. The number of binary powers in the range of these actual price scales therefore grows at most O(log(2M)+(t+1)log(2L)). This is a concrete small-palette and fork formulation of a remaining obstruction. It is not itself a contradiction, and a slowly growing K/M need not produce a large tree. The separate question of forcing a relevant power to lift through the selected binary children remains explicit.

The near-power four-port approach is not used in this pass. The improvement is that any sufficiently large negative signed loss, including the one isolated by Mabel's newest global estimate, must pay independently on **both** sides of a real circuit and hence creates two new smaller failures.

## Verification and status

The independent [control](Pass-469-controls.js) checks the signed route packet calculation on 32,000 synthetic raw lists with actual finite integer menus, including the two-route union bound and the localized dyadic shell count. See [receipt](Pass-469-controls.txt). This tests the arithmetic and does not claim the synthetic lists are physical bodies. The raw margin, negative-deficit theorem, donor comparison, and physical three-edge and one-spare lemmas remain the cited written inputs. No unrestricted lower or upper vertex bound, completed palette contradiction or Lean proof is asserted.
