# Pass 337 — Singleton replacement grammar, an exact matching gate and cut-packing pressure

28 December 2026 UTC. **Written proof-or-counterexample certificate and independent finite controls.** This combines the J=1 first-failure restriction in [Pass 336](Pass-336.md) with Mabel's [physically realized grammar](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbc18fb4da5c9ccbe407be6566281bd4144f1a61/Research/Erdos64/work/astra63/realized_grammar.md). The separate all-word coverage test can be removed in this particular fixed-data regime, even with **connected serial-chain replacements** for a bad individual body. The signed-circuit obstruction also has an exact polynomial matching gate with a cut-packing dual, so it need not be checked by enumerating every logical cycle. The dual pays for all nonbare prices outside a maximizing terminal route as well as those on it. The necessary regional empty round and the full realized coverage test have not passed; no unrestricted solution or computed hard ceiling is claimed.

## 1. The exact signed-cycle gate is a minimum T-join test

Use the same signed logical skeleton as Pass 336. With J=1 and fixed rational δ>0, a passing nonbare slot has an actual interval of positive integer excess. Choose its largest attainable interval excess a_e>0, and put signed charge a_e=−1 on the bare unit edges. Let F be the nonbare edge set. Every real logical simple circuit has

    sum_(e in C) a_e < 0.                            (1)

Indeed the independent real interval choices are an actual interval of cycle lengths, and nonnegative excess would contain a power >=4. For edges in F write metric weight c_e=a_e, and on bare edges c_e=1. Let T be the set of vertices of odd degree in F; an edge set with odd-degree boundary T is a T-join.

**Exact gate.** Condition (1) holds if and only if F is the unique minimum-c_e T-join. For any other T-join Q the difference F triangle Q is a nonempty even subgraph, hence an edge-disjoint union of simple circuits. Its metric cost change satisfies

    c(Q)−c(F)= |Q\F| − sum_(e in F\Q) a_e
             = −sum_(e in F triangle Q) a_e.

If (1) holds this is strictly positive. Conversely if some circuit has signed charge >=0, toggle that circuit in F. The resulting T-join is different and has cost <=c(F). In particular a heavy cycle or an ambiguous tie must be rejected, not counted as a passing certificate. If F is empty all real circuits are strictly negative.

A minimum T-join with nonnegative weights is polynomially computable: pair T by minimum-weight perfect matching in its metric closure, and take the edgewise symmetric difference of chosen shortest paths. For completeness, any T-join decomposes into paths pairing the odd vertices and possibly cycles; their total weight bounds the cost of a pairing in the metric closure from above. Conversely the symmetric difference construction has no greater weight than that pairing. Thus their optima agree, also componentwise if a graph is disconnected, with infeasibility if a component has an odd number of T sites. The metric matching algorithm and the polyhedral result used below are due to [Edmonds and Johnson, *Matching, Euler tours and the Chinese postman*, Mathematical Programming 5 (1973), 88–124](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf). Here the combinatorial reduction above is independent of the polyhedral theorem.

To test uniqueness, first compute the optimum. If its cost is smaller than c(F) or an equal-cost different edge set is returned, reject. Otherwise, for each f in F, resolve with f forbidden. If any optimum is <=c(F), reject. A distinct equal-cost set must omit at least one edge of F, since all metric weights are positive. This costs at most |F|+1 matching problems. There is an even simpler exact **one matching** variant. Write f=|F| and K=f+1; replace metric weights by c'_e=K c_e+1 for e in F and c'_e=K c_e otherwise. For a different T-join Q, the cost difference is K(c(Q)−c(F))−|F\\Q|. An originally strictly larger integral cost stays larger, and an original equal-cost alternative omits at least one heavy edge and becomes strictly cheaper. An original lower cost stays lower. No distinct alternative can tie F at the new cost, since |F\\Q|<=f<K (a tie would require equal original weight and no omitted edges, which is impossible for a different set of positive metric weights). Thus one minimum T-join solve with these perturbed positive integer weights suffices. In any rejection, use the competing T-join's symmetric difference with F under the **original** charges to extract a circuit of nonnegative original charge. The controls verify both versions against exact literal cycles. In a rejection, decompose F triangle Q from the competing T-join: at least one actual simple logical circuit in it has nonnegative signed excess, giving a certificate for rejection by the physical interval argument. No weighted closed walk is assumed to be simple. The small replay below uses exact subset DP for the matching, not an implementation of the large polynomial blossom algorithm.

The signed gate should be used before expensive literal cycle-sum checks in a realized grammar. It is exactly the necessary signed condition, not sufficient for actual dyadic avoidance: a circuit of negative interval excess can still have a dyadic at an isolated menu value. There is a useful monotone version for incomplete assignments. Temporarily give every unassigned logical edge signed weight −1 (one may treat it as bare for this **numerical** rejection only). Every passing real slot has signed charge at least −1. If this partial assignment already fails the signed gate, no extension can pass the exact circuit tests. Thus a signed witness prunes the whole remaining branch. Forest, geodesic and local-color predicates of Pass 336 are also valid earlier inexpensive rejection filters.

## 2. A cut-packing bound for the first failing body, including its omitted marker

In the first-failure setup let R be the opened simple rigid skeleton, a anchors, and let s,t be the marker endpoints. All immediate slots pass at J=1,δ, but the body's own singleton Y=2+L fails. Write p=max Y. Define

    A=sum_(e in F) a_e,     b=number of bare edges,
    D_st=max over simple logical s,t paths P of sum_(e in P) a_e.

Here a_e is the strongest actual chosen interval excess (negative one for a bare). Each fixed logical terminal path, with its actual disjoint slot intervals, supplies an integer interval in the singleton Y of excess sum a_e−2. Therefore failure implies D_st<δ p+2. Restore the omitted marker **only in the metric test**, giving that single edge metric cost

    M=max(0,D_st+1) <= ceil(δ p+2).                  (2)

Give it signed charge −M. Every new graph-theoretic circuit uses the marker and an old simple terminal route, hence is strictly negative by choice of M. Old circuits remain negative. The heavy forest is again a minimum T-join in this restored 3-connected logical graph, even when M=0; uniqueness in that case follows directly from strict circuit negativity, not from the positive-cost omission test. The marker is not expanded physically, has no assigned physical passage, and no dyadic is inferred from a circuit using it.

The Edmonds–Johnson T-join dominant consists of the nonnegative edge vectors satisfying x(∂S)>=1 for every T-odd cut, where T is the odd boundary of F. (This is the cut formulation of the optimization theorem in the cited original paper.) The restored simple skeleton has every cut of size at least three. Thus the constant vector x_e=1/3 is feasible. Its total metric cost is (A+b+M)/3, whereas F has minimum cost A. Consequently

    2 A <= b+M.                                     (3)

This is stronger than merely averaging the individual opened physical-circuit inequalities once the terminal signed score is controlled. More locally let λ_e be the minimum edge-cut size separating the endpoints of e, in the restored skeleton. For any cut, every crossing edge has λ_e at most the cut size, hence x_e=1/λ_e is also feasible. We get the exact local-connectivity strengthening

    sum_(e in F)(1−1/λ_e) a_e
          <= sum_(bare e) 1/λ_e + M/λ_marker.        (4)

Edges in high-connectivity portions consume relatively more of their excess budget; in a uniformly higher-connectivity skeleton, replace the factor two in (3) by λ−1. No maximum vertex degree is required.

To express (3) directly in route prices, let P be a maximizing terminal route in the actual opened skeleton. Put W_on=sum of nonbare slot maxima on P, W_off the sum off P, and b_P the number of bare edges of P. Then p=2+b_P+W_on. Each a_e is at least δ p_e. Combining with (2)–(3) gives

    δ(W_on+2 W_off) <= b+δ(b_P+2)+3.                 (5)

One can retain additional charges on the left: if a slot has k_e children and z_e identifications, the chosen combined interval satisfies

    a_e >= δ p_e+(1+δ)(k_e−1+z_e),

by the singleton proof. Thus twice the sum of those nonnegative extra charges can be added to the left of (5). This charges physical prices outside the maximizing route twice as strongly. The inequality is necessary for any first failing atom and involves no small-menu alphabet and no assumed bound on ambient degree. It does not by itself bound n independently of δ.

There is a second useful form. The dual to the nonnegative cut formulation is a fractional packing of T-odd cuts with edge capacities c_e; its optimum equals A. For any optimal dual y, each cut with positive weight meets F exactly once (complementary slackness against the optimal integral F), and each heavy edge's capacity is saturated. Write Y for the total dual weight on cuts separating s and t, S_b for unspent bare capacity, and S_m=M−Y. Then the exact slack identity is

    b+M−2A = S_b+S_m + sum_S y_S ( |∂_restored(S)|−3 ).      (6)

All terms on the right are nonnegative. To see this, a positive-weight cut has one heavy edge, its other edges are bare or the marker, and total cut weight is A. If the new budget is nearly saturated, the dual packing must spend most of its weight on logical 3-edge cuts and almost saturate the bare capacities. The argument requires no choice of laminar dual. This is a possible bridge to a small-separator structure; it does not assert that a logical three-edge cut has three physical edges in the fully expanded graph. If both ports are in one heavy tree, any dual cut separating them must meet their unique heavy path exactly once, so Y is at most that path's weight. More generally Y is bounded by the metric cost of every real logical s,t path in the opened skeleton. These bounds may be used instead of the chosen M. This is a new exact charge on the first-failure geometry and is distinct from the cycle mean bound.

## 3. A singleton replacement certificate with connected chains

Mabel's realized grammar retains physical derivations and permits a failed real slot to be replaced by a passing submenu of no larger open order. At the special threshold J=1, one can avoid **any all-word coverage requirement**. There is also a useful enlargement of the single passing-body replacement rule.

A **passing body** in this test is a constructed actual full two-terminal 2-connected graph, internally dyadic-free, whose singleton 2+L passes, not merely a spectrum satisfying the test. It need not be known below N. The construction records its full graph and order. A **chain substitute** consists of a nonempty serial word of passing bodies, with each internal join either direct ordinary edge (cost 1) or terminal identification (cost 0). Its two exposed ports remain distinct and bivalent; all other degrees are at least three. It may be non-2-connected. Every internal cycle is within one body. Its true terminal menu and order are

    L_chain = sum L_i + number of internal ordinary joins,
    n_chain = sum n_i − number of internal identifications.

It can substitute for a whole bad body P if L_chain is a literal subset of L(P) and n_chain<=|P|. Replacing that body inside an actual slot simply flattens the substitute chain into the slot's serial list, leaving the original two join choices at its exterior boundaries unchanged. The degree of either exposed terminal is still two. Price inclusion for the full slot is exact, physical cycle lifting back to the original uses one actual path per replaced body, and there is no physical reconnection at an unrecorded socket. In a 2-connected parent skeleton, a slot of serial bodies can still be bypassed; on deleting one internal vertex, every remaining part of its chain reaches at least one surviving anchor. Thus the assembled parent's usual 2-connectivity is preserved. In particular a connected substitute need not be itself a 2-connected body in the grammar.

### The finite search at one fixed regional round

Fix δ>0 and use one **verified** regional B for J=1,δ, with both bounds on admissible opened rigid skeletons and the no-defect minimum as in Pass 336. Set

    P_* = max(1, floor((B−2)/δ)),
    H_* = ceil(B+(2B−5)/δ).

For an admissible presented parent all of whose immediate slots pass, each nonbare slot lies on an actual logical circuit of length <=B. Its interval excess is <=B−2 by (1), so its price <=P_*. The charged parent maximum m is bounded by H_* from the even-set charge of Pass 336. Parallel parents with passing slots at J=1 are impossible (two alternatives would close an actual dyadic or duplicate a unit edge). All-bare rigid templates of order <=B also meet the price bounds.

Work in increasing charged body maximum m=1+max L through H_*. Retain physical passing-body representatives from earlier stages and construct every rigid logical template of order <=B with marker omitted. For each real link use a bare edge or an actual word of the earlier passing bodies with allowed joins, both outside flags, and price <=P_*. All these words pass automatically by the J=1 singleton sum proof. Generate exactly the numerical contact flags and actual through-price sums, and require exact parent terminal degree two, internal degree at least three and the true simple logical circuit avoidance. Retain the actual least-order reconstruction at each recorded menu if convenient. The signed T-join gate is a sound earlier filter. In any rigid opened skeleton each edge lies on a terminal route of at least two edges, hence every ordinary child has strictly smaller charged maximum than the parent. Each slot word has at most P_* children because every uncharged maximum is positive and physical join costs are nonnegative. The stage enumeration is finite.

At **every generated actual body**, before deciding whether to retain it as passing, make both direct closing comparisons of Mabel's realized grammar:
1. If the terminals are nonadjacent and 1+L misses all dyadics, add their edge and output the resulting actual minimum-degree-three counterexample.
2. If 2+L misses all dyadics, add a new bivalent adjacent to both terminals. This is a one-defect counterexample and its two-copy wedge yields the unrestricted witness.

These conclusions do not require the generated body's order to be below N. If a body passes the singleton test, keep it as a possible child. For every *bad* singleton generated in an entire stage, verify a chain substitute using passing bodies with charged maxima no larger than this stage's m, including other passing records in the **same** stage. Its exact uncharged maximum cannot exceed the target's; each chain constituent has positive maximum. Consequently this is a finite computation, using at most max L(P) constituents, with a physical order cap. If any bad body lacks a verified substitute, the trial is inconclusive unless a direct witness has been obtained. No later higher-price body could be part of a smaller-menu chain for it. Optional other comparison templates applied to constructed physical derivations may emit genuine counterexamples just as in Mabel's procedure.

There is **no requirement to prove all words pass or replace every bad word**. Using just passing children makes every future series slot pass automatically. No numerical global γ test is needed, and no filter requiring an unproved asymptotic interval theorem is applied to the constructed bodies. The original closure test permitting arbitrary slot replacements is more flexible in other respects: our rule insists on a two-bivalent connected substitute for each bad *body* (not a replacement that depends on the two outside join flags). This is a different sufficient finite test, not an equivalence with the broader arbitrary-slot test.

### Why success actually proves the conjecture

Suppose a hypothetical least one-defect H exists. Its no-defect branch is cubic and 3-connected; the regional base applied after deleting a vertex gives |H|<=B. Deleting one real edge of H leaves a full 2-port body on the all-bare opened skeleton. Its maximum satisfies the price caps and it must be generated. Direct closing test 1 would detect H. If no such output occurred this branch is impossible.

In the genuine-defect branch use the finite block and private-slot decomposition of H-q. Induct on the height of each actual ordinary body in that decomposition. The inductive conclusion is: it admits a chain of passing constructed bodies, with actual terminal menu a subset of its own and with no greater order. For a parent, put these verified chains in place of each proper child and flatten the serial lists. All outer join flags and full endpoint degrees are preserved. Every new real slot passes at J=1,δ, and its prices are subsets of the old. Each actual crossing cycle lifts into the old parent by independent matching-price choices along exactly its logical simple circuit. Its internal cycles were already excluded. It has not increased in order, so is strictly below N. Its terminal degrees remain exactly two and its other degrees full. It is 2-connected by the slot-bypass argument. The resulting parent cannot have a parallel immediate atom by the signed-circuit inequality. The regional theorem gives its logical bound B and the price caps. Thus the physically realized transition was enumerated at its actual (possibly smaller) m. If it passes keep its one-body chain; otherwise the verified chain substitute gives the claimed representation. The induction is on the original finite hierarchy, not on a hypothetical infinite closure; every needed child in every numerical transition has strictly lower maximum.

At the top concatenate the obtained chains at the original block interfaces and add back q by its two ordinary edges. The complete through-q cycle spectrum is contained in the old cycle spectrum of H. But it is a word of passing bodies with actual joins. At J=1 every nonempty such word offers an interval of positive excess, even including both q edges. It has minimum physical cycle length >=3, and must hit a dyadic. Contradiction. Thus an actual verified regional B and a successful finite grammar with all bad individual bodies covered would constitute a **full proof**, with no separate enumeration of graphs to an upper bound on N. The test has not been run at a valid B. If merely the simpler singleton test of Pass 336 passes, this is its special case with no bad records.

## 4. Exact finite pruning of the realized catalogue

The following improvements do not change the comparison licenses.

* Among passing bodies A,B, if L(A) is contained in L(B) and n_A<=n_B, A can replace B as a child in any word with the same joins. Its two terminal degrees are identical. Keep a dominance list among passing bodies, with physical derivations retained for all used witnesses; do not discard a passing body in favor of a nonpassing one just because the latter has a smaller menu. At each charged maximum finish the whole stage before checking bad records: a passing substitute of equal maximum might arise later in that stage. A strictly higher maximum can never supply a contained menu.
* In searching connected substitutes for a fixed bad target L and its order budget, a serial chain state is its exact uncharged price set A plus order n. Appending another passing body X with actual internal join c∈{0,1} gives A+L(X)+c and n+n_X−1+c. The maximum and order strictly increase. If another state has A' contained in A and n'<=n, it dominates it for every common extension. Thus we can retain an antichain of states rather than every ordered list of children. Every physical witness is recovered from stored predecessor body derivations and join flags.
* There is an additional exact bounded-target pruning test. If current A is not already a subset of the target L, and **no positive integer t<=max L−max A** places A+t inside L, then no extension can succeed. Indeed every extension adds a nonempty menu of strictly positive total shift, and for any one of its choices a translate of A must be contained in the final menu. This is only a necessary rejection condition, not an assertion that any allowed translate is physically attainable.
* For outgoing slot generation one can similarly dominate by (exact menu inclusion, no greater open order) with **the same exterior flags**. A replacement slot cannot introduce a new direct unit edge unless its old menu already contained that value, so simplicity and anchor incidence remain correct. With any such dominance pruning, the induction above obtains a parent at an equal or lower charged maximum. Strict child-price descent ensures that the chosen substitute constituents were available by that smaller stage. Every dominated constructed record may still be retained as an audit derivation; no numerical menu imported from an unexpanded abstraction is used as a physical body.

These tests preserve the realized nature of the grammar. They do not rely on a parameter cutoff for the *old* physical order when deciding whether a constructed comparison would be a genuine counterexample.

## 5. Controls

The [independent source](Pass337Control.js) and [receipt](Pass337Control.json) find the exact signed T-join gate on 3,200 random small signed graphs: 1,727 pass, 1,473 fail, both the separate uniqueness checks and the one-matching perturbation agreeing with literal enumeration of simple circuits. The rejecting certificates include 140 zero-charge ties and 1,333 positive-charge circuits. Each rejected partial assignment remains rejected after a random monotone completion. The matching implementation is an exact shortest-path / subset-matching oracle for these small controls. The general reduction to minimum-weight perfect matching provides the polynomial formulation separately.

In 97 random opening/marker examples with verified 3-connected completed skeletons, the fractional cut inequality (3) holds; local minimum cut sizes give the tighter weighted test (4) in 93. These arithmetic controls are not an LP certification; the proof uses the cited T-join polyhedron theorem. The zero-cost marker case is included in 65 of the examples.

The chain-antichain search matches the exact minimum reconstructed-order score of literal ordered-chain enumeration on 450 synthetic target/catalogue fixtures (86 have substitutes), visiting 777 antichain states versus 2,424 brute recursive states, with 310 dominance and 401 translate rejections. These artificial menus/orders are numerical controls, not full-body realizations. A small illustrative synthetic case is a passing menu A=[2,8] with assigned order 12, δ=1/8, and a bad target L=[5,17] union {100}, order budget 30. A is not contained in L, so replacing by the single passing body fails. Two A copies joined by one ordinary edge have spectrum [5,17], order 24, and meet the chain subset test. This proves strictly more freedom for the numerical replacement predicate, not existence of those bodies. Real uses require actual derivations.

The genuinely unresolved bottleneck remains obtaining a verified regional round and covering the resulting finite grammar at the same fixed δ, or proving directly that the weighted first-failure constraints are impossible. No enormous regional search has been evaluated; no Lean certification. Start heads: main 4c4afaa, Mabel dbc18fb, Eastern 55ced8d, Clarence 83e9975.
