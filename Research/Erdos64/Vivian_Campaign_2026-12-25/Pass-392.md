# Pass 392 — absolute-gap origins, isometric barriers, and a fixed-unit clock ledger

**28 December 2026. Written argument with independent finite controls.** No unrestricted circumference or physical-order ceiling yet. This pass improves Mabel's gap-free conditional true-price calculation from the power 76 of the largest logical circumference to **58**, with an explicit constant, or to 56 under the earlier absolute charged-margin input. The improvement does not use a relative gap bound or a degree cap. The proof also gives genuine geometric certificates of the remaining large menu gaps identified in [Pass 391](Pass-391.md).

References pinned to Mabel's current handoff: [absolute prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/absolute_prices.md), [exceptional price clock](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/exceptional_price_bound.md), [private physical geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/general_pole_geometry.md). We use the previous width and height proofs as written inputs, not as Lean-certified facts.

## 1. Exact path-exchange bound for the largest *absolute* gap

Let H be a finite simple logical graph, with distinct terminals s,t. Each edge e has a nonempty finite positive integer menu A_e, true minimum d_e and true maximum p_e. For each simple s–t path use the independent sum of its edge menus; let S be the union over all such paths. Assume there is at least one path. Let h>=1 bound every consecutive gap in the edge menus. A finite set is h-connected when every consecutive gap is <=h; singletons are allowed. Finite independent sums of h-connected sets are h-connected: from a nonmaximal representation, one coordinate has a next increase of at most h.

Suppose x<y are consecutive in S with g=y-x>h. Then every individual path menu is entirely low (maximum <=x) or entirely high (minimum >=y), because an h-connected menu cannot cross this gap. Both classes exist. Any two simple terminal paths can be joined by single-ear exchanges: retain the longest common prefix of the current path and the target path, follow the target until its next first hit of the current path, then substitute that segment. The hit is strictly after the retained prefix (the target is simple). The exchanged arcs have the same distinct ends and disjoint open interiors; their union is a simple cycle. The shared prefix strictly increases. There is therefore an adjacent low/high pair.

Write L and K for the old low and new high arcs of that pair, C=L union K for their exchange cycle, and F for the shared pieces (prefix and suffix) of the two routes. For a path or cycle Q write d(Q)=sum d_e, p(Q)=sum p_e over its edges. The genuine route extremes give

  d(F)+d(K) >= y,     p(F)+p(L) <= x,
  g + (p(F)-d(F)) <= d(K)-p(L).                               (1)

This holds for every crossing pair, regardless of high degree, overlap elsewhere, or the choice of low route. In particular its cycle witnesses

  g <= d(C)-sum_{e in L}(d_e+p_e)
    <= d(C)-min_{e in C}(d_e+p_e).                             (2)

If M bounds the circumference of H and V bounds its edge minima, then g <= (M-1)V-1, since the low arc has at least one edge of true maximum at least one, and the high arc has at most M-1 edges. Consequently the route union has all gaps at most

  max(h, max_{cycles C}(d(C)-min_{e in C}(d_e+p_e)))
  <= max(h,(M-1)V-1).                                         (3)

If no cycle exists the only path supplies the h bound directly. All cycles in (2) are actual exchange cycles, not a cycle basis used as if it controlled path reconfiguration. The circumference estimate is sharp for arbitrary menus: a triangle with one direct s–t edge of price one and the other two scalar edges of price V has terminal prices {1,2V}, gap 2V-1. This arithmetic example is not a physical body satisfying the other hypotheses.

### Transfer down the private hierarchy

In the actual least weak-singleton failure of Mabel's setup, every proper body passes the weaker interval test. Its rigid opened atom has circumference <= M (maximum over the entire derivation), and its slots have weak intervals [l,2l+1] with width l+1<=W, W>=1. True slot minima are <=W, bare prices one. Series slots are actual sums of raw child menus plus the ordinary joins; hence their gaps never exceed the worst constituent gap. Individual through paths in an atom are independent actual sums; every terminal path projects to such a path. The physical/identification geometry is the cited input, not an assumption that arbitrary weighted graphs are physical.

Induct from the leaves, applying (3) at every opened atom. All raw body and slot menus have successive gaps at most

  G=max(1,(M-1)W-1) <= MW.                                     (4)

Any dipole encountered under the same private-series license has two parallel alternatives; their high minimum is <=W and the old maximum >=1, so it obeys the asserted bound as well. Mabel's least weak failure uses the rigid case. Charged translations do not affect gaps. This improves the earlier absolute gap allowance M²W without requiring a relative gap. It does not bound the longest path by M, nor bound W by an absolute constant.

For a sharper numerical certificate, one can take the maximum of (2) over the actual opened circuits, together with at least one, rather than MW. At a series sum, any representation of a lower endpoint x below its global maximum has a nonmaximal coordinate; its next step cannot be smaller than the total gap. A gap larger than h thus follows into a child unless it originates in a union over routes. At the deepest genuine origin all edge menus are h-connected and the preceding low/high split is forced. This traces escaped tails from Pass 391 into real geometry.

## 2. A minimal crossing cycle is geodesic outside the shared flanks

The statement below uses only a partition of the simple s–t routes into two nonempty classes. It applies to the low/high classification at a genuine gap. Assign any strictly positive edge weights, including unit logical weights or true minima. Among all adjacent routes of different classes choose one whose exchange cycle C has minimum total weight. Let its arcs between a and b be L,K and shared flanks S (s to a), T (b to t).

If E is a path between distinct cycle sites with interior disjoint from the two whole routes, then its weight cannot be less than the weights of **both** arcs of C between its ends. Indeed:

* If both ends lie on one exchange arc, substitute E for that subarc. The intermediate terminal route differs from the original same-arc route on the short cycle E plus the replaced subarc, and from the other route on the cycle obtained by replacing that subarc in C with E. Both have weight strictly below C.
* If the ends lie on opposite exchange arcs, the intermediate route takes the first arc up to one end, uses E, and takes the remaining portion of the other arc toward b. The two exchange cycles are E plus the respective arcs of C. Both are strictly shorter in weight than C.
* An endpoint a or b belongs to both arcs and is handled by the first rule. A chord is the case of a one-edge E.

The intermediate route is simple because the ear has no internal vertex in either whole route. It has one of the two classes, so one of the smaller exchanges changes class, impossible. Thus C has no free shortcut of the stated kind. In particular C is **isometric** in the graph with the interiors of the shared prefix and suffix deleted: any path between its vertices can be broken at successive C-hits, with each external segment at least the shorter cycle distance. The triangle inequality on the cycle proves the full metric assertion. No claim that C is isometric in the entire unmodified host is made.

There is also a flank constraint. Suppose w is a vertex of the shared prefix other than a, v lies on C, and E joins w to v with interior disjoint from both full routes. If r is the weight of the shared prefix segment from w to a, then

  r + weight(E) >= dist_C(a,v).                               (5)

Otherwise the intermediate route follows the common prefix to w, E to v, the suffix of the arc containing v to b and the common suffix. Its two exchanges have weight r+weight(E) plus the respective C-arc lengths between a and v, each strictly smaller than C. The same argument works for a contact on the shared suffix relative to b. If v=a or b, simultaneous endpoint conventions cause no repeated vertex; the distance-zero case is trivial. Distant common flanks may still permit shortcuts, so deleting arbitrary other vertices or assuming global path coverage would be invalid.

For a gap g>h at its origin, (1) shows the high exchange arc requires at least ceil((g+p(L)+p(F)-d(F))/V_local) logical edges. In particular an origin above a global threshold h cannot be purely bare if h>=M, and the local minimum-price cap must be at least (h+1)/M. With h=W_global+1 the high crossing arc is not a single edge. Equation (5) localizes the genuine interfaces that can still connect far portions of the exchange cycle. This gives a geometric target for the return-core linkage machinery, not a proof that the exchange cycle cannot occur.

As a small separate useful observation, every prescribed edge g of a 2-connected simple graph with circumference M lies on an s–t path of length at most floor(M/2)+M-2. Take a shortest s–t path (length <=floor(M/2) because s,t lie on a common cycle). If it lacks g, subdivide g and use a two-fan from the subdivision vertex to the path. The resulting ear in the original graph plus the replaced nonempty old segment is a simple cycle of length <=M. Splicing gives the claimed bound. This handles a single specified edge only; it does not supply uniformly short paths through two prescribed edges or the full two-cap clock by itself.

## 3. Separate the gap threshold G from the clock baseline T

Continue in the exact least-failed-body setting. Use any T>=G, T>=1 that bounds baseline prices on **all** logical routes and circuits of the hierarchy. The previous clock proof allows T=M²W, since every simple path of a 2-connected graph of circumference at most M has length <=M² and baseline per slot <=W. It gives fewer than H=128T² nested steps. The baselines are the choices from the weak intervals on each actual slot; the two-cap geometry, spare steps and parity clock are the prior written inputs cited above. This passage does not independently prove those dependencies. An ordinary raw child has an interval of excess >=3, where excess means upper minus twice lower. The root raw menu misses every such interval.

Choose an actual maximizing terminal route recursively in each retained child. At any complete level expansion, the root menu contains the independent sum of all frontier raw child menus plus a fixed number F of ordinary unit edges. Its true maximum p is the sum of the frontier true maxima and F. Let D be the corresponding sum of frontier true minima and F. This is the same tree construction as in Mabel's absolute-price calculation.

Stop at the first level with an empty frontier or at least 2G members. All earlier levels have fewer than 2G nodes. If the frontier is empty, p=D. Otherwise choose two disjoint banks A,B of G proper frontier bodies each. For each reserve use the G raw qualifying intervals, whose total width is at least G and excess >=3G. Add every other nonbare menu in full; its maximum gap <=G, so interval addition preserves a full interval. The root fails the raw excess >=3 condition. For A this implies

  -F+3G+sum_{i notin A}(p_i-2d_i) <=2.

Therefore sum of true maxima outside A is <=2D+2. Repeat with B. Each maximum is covered at least once, giving p<=5D+4. This is the earlier two-reserve argument with the new smaller absolute gap threshold, kept separate from T.

## 4. New fixed-unit ledger: do not charge every early expansion its full baseline

It is unnecessary to charge T at each of the previous O(GH) expansions when estimating D at the stop. The earlier ledger did so, and obtained D=O(GT³). The crucial distinction is that costs of unexpanded children are frontier prices, not fixed unit edges. Once a child is expanded, its previous minimum is replaced; it is not paid again.

Let j be the final stage of the stop (the first empty or large frontier). Before the **last expansion** of level j-1, every produced child lay in a level of size <2G. Each expanded node at this time contributes:

1. at most M² ordinary bare edges on the chosen logical route;
2. in a traversed slot with k children, at most k+1 ordinary interface edges, since each of the k+1 interfaces is an edge or an identification. Hence all such interfaces at the node are paid by twice its produced child count (every nonbare slot contains at least one child).

The total number of earlier expanded nodes and the total number of earlier produced children are each <=2G(H+1). All physical joins are counted as their actual integer cost, zero if identified. Thus the number F_before of fixed ordinary units before that last expansion is at most

  F_before <= 2G(H+1)(M²+2).                                  (6)

This is also valid if the last expansion is the root: the earlier costs are zero. The entire previously fixed budget remains exact in the new root expression. The last expansion consists of fewer than 2G nodes, each with its chosen route evaluated at true child minima at price <=T, since the baseline choices bound these minima from above. The final level could have much more than 2G children; we do not bound its size by 2G or retrospectively charge them individually. Their minima and all final ordinary units are paid together by that last chosen-route bound. Hence

  D <= F_before+2G T
    <= 2G[(H+1)(M²+2)+T].                                     (7)

For M>=3 and integer T>=1, M²+2<=(11/9)M², H+1<=129T², T<=T²M²/9. In particular D<=316 G T² M². Combining with the two-reserve bound p<=5D+4 gives the safe explicit inequality

  **p <= 2^11 G T² M².**                                      (8)

All costs here are actual physical path lengths of the maximizing tree. No unit edges are deleted when a bound is improved, and no artificial child is inserted. This argument relies only on slot interface counts, the known path-length cap, earlier clock, actual frontier identity, and the h-connected menu bound. It does not presuppose a finite maximum M for all potential bodies.

Using W<=32·10^8 M^17<2^32 M^17 from the earlier width result, G<=MW and the unconditional-in-relative-ratio choice T=M²W, (8) yields

  **p <= 2^11 M^7 W^3 <= 2^107 M^58.**                        (9)

The prior absolute-price calculation gave 2^139 M^76. The exponent improvement 76 -> 58 comes from both the local exchange gap bound and charging only actual fixed units during the earlier expansions, rather than paying every provisional price as if fixed. All other true body and slot maxima are bounded by the root maximum as before, by real monotone lifting along a route containing the specified slot.

Consequently if an independent integer m0 bounding this derivation's maximum opened circumference is established, the earlier price-to-order formula gives physical order at most

  2 · 3^[4(2^107 m0^58)^2+1].

This is a sharper **conditional** order bound, not an unrestricted ceiling or an independently evaluated search.

## 5. Optional stronger baseline when the earlier absolute charged margin is licensed

The following extra improvement uses the earlier [ordinary margin theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/ordinary_margin.md) and its dependencies, with some fixed absolute gamma in (0,1]. In particular there is no numerical uniform gamma independently established in this pass. The primary bound (9) does not require this additional margin.

In a sum of j terms (including ordinary bare units) with complete menus of gaps <=G, let all nonbare terms offer designated nonnegative-excess weak intervals of widths <=W+2, and let true extrema d_i,p_i satisfy p_i-2d_i>=gamma p_i-(1+gamma). For raw proper sibling bodies this follows from the licensed charged margin with additional room; for real slots use the earlier charged slot formula. Bare one satisfies the inequality exactly. If the total weak width is <G, the overall baseline price is <=G+j because each designated lower is at most its own width. Otherwise reserve enough intervals to reach width G, stopping upon the first crossing. Their total widths are <=G+W+2 and their total chosen lower prices are <=G+W+2. Add all other full menus (gap <=G). A dyadic-free cycle then has interval excess <=-3; a root raw menu failing (W) has excess <=2. In either case reserve excess is nonnegative and

  gamma sum_{other terms} p_i <= (1+gamma)j+2.

The total baseline price is at most G+W+2+ceil(((1+gamma)j+2)/gamma). This uses genuine independent interval sums and real extrema without any relative gap bound.

For the root route, apply directly to the raw failed menu. For an ordinary proper child's arbitrary chosen route, insert it into a simple circuit of its parent through the containing slot, holding sibling raw menus and ordinary interfaces separately. All other parent slots remain intact. The physical circuit is real; the term count is bounded by the same j0=M²+M+2W+3 as in the earlier baseline proof. For a raw sibling with qualifying interval in 2+L beginning at ell, its raw lower is ell-2, its width ell+1, and the baseline lambda of its containing slot is at least ell-2. The slot offers [lambda,2lambda+1] by the earlier choice of qualifying intervals and actual joins. Hence lambda+1<=W, and the raw sibling width is at most W+2. This accounts for the two units of raw normalization even when both outside joins are identifications. For any circuit use the same bound directly. Thus the clock can instead use

  T'=min(M²W, G+W+2+ceil(((1+gamma)j0+2)/gamma)).

This is >=G, bounds every relevant baseline route/circuit, and is O_gamma(MW+M²). For M>=3, gamma<=1, it is at most (3MW+6M²)/gamma <= 2^34 gamma^(-1) M^18. The last estimate uses the earlier polynomial W bound. Put T=T' in (8); it gives the optional stronger

  **p <= 2^111 gamma^(-2) M^56.**                             (10)

This charged-margin refinement retains all its earlier written and computer-assisted dependencies, and no fixed-ratio or degree premise is used. Do not insert an unknown minimum-dependent numeric gamma into an independently fixed regional search.

## 6. Reproduction and next research target

Run `node Pass392Control.js` and compare `Pass392Control.json`. The tests enumerate all relevant small simple labeled graphs through five vertices for the route transformation and both metric variants, plus random actual finite independent menu sums through seven vertices. They check the weighted gap bound, precise exchange ledger, cycle/flank metric inequality, one specified edge path bound, absolute absorption and the revised two-frontier/physical-unit ledger with both empty and large stops. The synthetic price menus and expansion trees are arithmetic controls only, not claimed physical counterexamples or a Lean proof.

The remaining task is to rule out growing logical circumference in the actual derivation, with no fixed ratio. A source of a large absolute escape now has a genuine crossing cycle, geodesic outside its common flanks; any short shortcut through a nearby flank would split the crossing. This should be used with the distinct-linkage/return-core cuts to force new independent physical adjustment regions, or an effective structural cutoff. The new price coefficient substantially improves the consequence of a circumference cap once one exists. Neither a finite unrestricted vertex bound nor a counterexample has been established.
