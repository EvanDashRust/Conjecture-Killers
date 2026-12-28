# Pass 341 — Joint deletion with disconnected exterior: a component deficit law and an effective bounded-boundary ceiling

28 December 2026 UTC. **Written structural ceilings for new branches, with independent finite checks.** Mabel's latest connected-exterior argument explicitly leaves the disconnected remainder untreated. Instead of giving each deleted link a separate return in the remainder, we use the genuine turn spectra of the components on a simple quotient circuit. The heavy interval widths pay for the gaps of those spectra. This yields a deficit law even when there is no light path between the ends of any individual deleted link. Combined with the prior effective embedded-loss bound, it gives an upper order formula on all opened rigid bodies whose bare components have at most three outgoing incidences, and a new true genuine-defect ceiling when there are at most four and the selected excesses are at least three. These are restricted ceilings; the unrestricted one is still open.

## 1. Component turn spectra and total width, not just an individual return

Use a physical comparison situation as in Mabel's [connected exterior theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/connected_exterior.md). The graph G is formed by retaining real physical unit edges and representing each selected private slot by a single edge e with an actual interval [l_e,u_e], of excess a_e=u_e−2l_e≥1 and width w_e=u_e−l_e≥2. G is simple, 2-connected, with all degrees at least three except possibly the two marker ends. Its order is strictly below the one-defect minimum N, and every independent circuit interval lifts to actual simple cycles and avoids all dyadics. The marker is not an actual slot. Delete all the selected edges F, retaining all sites in the actual physical graph L=G−F. Allow L to be disconnected.

Contract each component of L to one vertex of an auxiliary multigraph Q; retain every selected slot edge, allowing loops and parallel edges. Let p_v be the number of deleted edge incidences on component v (a loop counts twice), and g_v the number of original marker-end labels in it. Thus sum g_v≤2. Every simple quotient circuit, including loops or pairs of parallel edges, lifts to a simple physical circuit: inside each visited component use one actual path between the two required sockets, and expand the slots independently. When the sockets are the same physical site the turn length is zero, with that site used exactly once. Different components and slot interiors are genuinely private. In a loop the slot has distinct actual ends; two parallel links cannot both have the same two actual ends because G is simple. Thus the circuits considered have physical lower length at least three. No repeated-component closed walk is used.

For a simple quotient circuit C, let S_v be the full set of actual turn lengths between its selected sockets, with d_v=min S_v and b_v=max S_v. For repeated sockets use S_v={0}. Write

    W(C)=sum_(e on C) w_e,
    A(C)=sum_(e on C) a_e,
    g(C)=max over its turn menus of the largest gap between consecutive elements
         (zero for a singleton).

The sum of the heavy intervals is an integer interval of width W(C). If W(C)≥g(C)−1, translating that interval along the ordered elements of any one S_v leaves no integer hole. Its width only increases, so successively adding every actual menu gives the ENTIRE interval

    L_C=sum l_e + sum d_v,     U_C=sum u_e + sum b_v.          (1)

In particular its signed excess is A(C)+sum_v(b_v−2d_v). The three-unit integer gap requires U_C−2L_C≤−3. Hence for every quotient circuit either

    A(C)+3 <= sum_(v on C) (2d_v−b_v),                       (2)

or some visited component has a turn gap at least W(C)+2. By the induced-cycle flip lemma of the cited connected-exterior paper, that turn gap forces an actual induced cycle in that component of length at least

    W(C)+4.                                                  (3)

The latter is the **sum** of all widths on the circuit plus four, not just the width of one selected slot. The small finite controls below independently test the flip length bound over all connected labelled graphs through six vertices. No bound on the number of removed slots or their relative widths was used.

## 2. Pay each turn by actual boundary incidence

Use Mabel's [site-deficit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/site_deficit.md), a written computer-assisted dependency at actual physical order <N. At distinct sockets the charge k of that theorem is at most p_v+g_v−2, because every missing incidence is a deleted slot incidence or one of the original near-full degree charges, and the two terminals each forgive one charge at their respective sockets. If a chosen socket still has degree at least three after deletion, its charge is zero anyway; the same upper count holds because its used external incidence is not needed in the positive deficit. Repeated sockets have d_v=b_v=0 and are harmless. Thus for any selected turn put the conservative bound

    Gamma(p,g)=max(0, floor(3 max(0,p+g−2)/2)−1),
    2d_v−b_v <= Gamma(p_v,g_v).                              (4)

For a 2-connected physical component with distinct sockets, the [two-spare detour theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/two_spare_detour.md) can improve (4): use 0 for at most one extra bivalent, and 1+floor(3j/4) for j≥2 extra bivalents (j≤p+g−2). All those inputs count actual physical missing stars, not degrees on a shortened quotient.

Consequently every simple quotient circuit satisfies either

    sum_(e on C) a_e + 3 <= sum_(v on C) Gamma(p_v,g_v),      (5)

or (3) holds in one of its physically connected light components. This is a **boundary-arity versus signed-excess alternative for disconnected exteriors**, independent of any common dyadic band. In a component with at most three outgoing incidences and no defect, Gamma=0. With at most four, Gamma≤2. In particular:

* If all p_v≤3, every quotient circuit forces (3). For a loop, its vertex has Gamma≤3 even with both original marks, whereas A(C)+3≥4. For at least two vertices, the total of the exceptional Gamma contributions is at most four (split marks give at most two each; coincident component gives at most three), whereas A(C)+3≥5.
* If all p_v≤4 and every selected a_e≥3, every quotient circuit again forces (3). On k visited components the right side of (5) is at most 2k+3: one mark adds at most one, two in one component at most three. The left side is at least 3k+3. With a_e≥2 the same conclusion holds if the two marks lie in different components (exceptional contribution at most two).

If all light components have induced circumference ≤B (in particular if their physical orders are ≤B), these cases give

    W(C) <= B−4 for every simple quotient circuit.            (6)

Because the original G is 2-connected, Q has no intercomponent bridge: any such bridge would disconnect G on deleting the corresponding slot edge. Loops are themselves circuits. Every selected slot therefore lies on a quotient circuit, so **each individual width is ≤B−4**, and Q has circumference at most floor((B−4)/2), improved to floor((B−4)/4) when all a_e≥3. The physical upper endpoint of each chosen interval is ≤2w_e−1≤2B−9. At a passing slope δ of Pass 336, a_e≥δ p_e for actual maximum through price p_e, so also p_e≤(B−4)/δ. This pays for the full slot price even if larger lengths lie outside the chosen interval.

The law also gives a degree-moment restriction whenever every quotient circuit is smoothed (e.g. each width exceeds the largest induced circumference of any light component minus three). Decompose any even edge set into edge-disjoint simple quotient circuits and sum (5). A visited component is charged Gamma once per two used incidences, loops included. The uniform cycle space selects each edge with probability 1/2 (including any loop); let beta be the cycle rank. Thus

    2 sum a_e + 12(1−2^(−beta)) <= sum_v p_v Gamma(p_v,g_v).

This last inequality uses the smoothing hypothesis on ALL circuits; otherwise the induced-cycle alternative must be retained. It describes the large-arity obstruction rather than assuming a degree cap.

## 3. An effective anchor ceiling on three-boundary bare components

Now use a real opened rigid logical body X=R−st, with R simple 3-connected, under the singleton first-failure setup of Pass 336. Delete **every** nonbare slot from X, so its components are actual graphs of bare unit edges on original anchors, not partially restored slots. Assume every bare component has at most three deleted heavy incidences p_v (internal heavy loops are counted too).

Use the previously written, computable but unevaluated [effective embedded-loss bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/47787510388061368a5cf223149f6b0f0ae6cb54/Research/Erdos64/work/astra63/effective_embedded_loss.md), denoting its constant by A_*≥1. In a bare component mark all deleted endpoints in it and the original s,t labels in it. There are at most p_v+g_v marks. A nonempty set avoiding marks has exactly its R exterior neighbors in the component because all its actual incidences are retained. If three other sites exist in the component, three-connectivity of R gives at least three distinct exterior neighbors. The component itself is an actual bare physical subgraph of order <N. The cited theorem bounds its order by A_*(1+p_v+g_v). Take the fixed integer B_3=6A_* (or any larger verified bound).

By Sections 1–2 every quotient cycle has length at most c_3=max(2,floor((B_3−4)/2)). If there is more than one quotient vertex, Q has no loops: a loop consumes two of its maximum three incidences, leaving at most one intercomponent edge which would be a bridge. Q has no cutvertex either, because each separated side at a cutvertex must have at least two incident edges by the absence of bridges, requiring degree at least four. Thus it is 2-connected as a multigraph (two vertices with parallel links are allowed in this distance argument). Every two distinct vertices occur on a common simple circuit, giving diameter at most floor(c_3/2). The elementary breadth-first count of a degree-three graph bounds the number of quotient vertices by 1+3(2^floor(c_3/2)−1). For a single quotient vertex, including any loops, the bound is immediate.

Therefore the actual anchor order n of ANY body in this branch satisfies

    n <= B_3 [1+3(2^floor(c_3/2)−1)].                         (7)

This is independent of the number of nonbare slots, their price ratios and the regional empty round. If all slots are bare the component argument directly bounds n by 3A_*. In a fixed passing-slope first-failure body take an integer J≥max(1,(B_3−4)/δ), and use the previous physical price-to-order function U(J) of [Pass 325](Pass-325.md) and [Pass 329](Pass-329.md). Each full private slot with actual maximum ≤J has at most J children of maximum price ≤J and physical order bounded by K=J[U(J)+2]+2. The original logical graph is 2-degenerate, with ≤2n−3 edges. Hence its actual expanded order is at most n+2nK with n bounded by (7). All constants in that restricted ceiling are effective subject to the cited embedded-loss and price-to-order inputs; their numerical evaluation is not claimed.

## 4. Four-boundary components, including a genuine terminal closure

Under the analogous pure-bare component hypothesis p_v≤4, suppose every selected nonbare interval has a_e≥3. (A slightly weaker a_e≥2 suffices if the original marks belong to distinct components for the circuit part only.) Use B_4=7A_* from the same marked-neighbor property. Every quotient circuit now has length ≤c_4=max(2,floor((B_4−4)/4)), and every width ≤B_4−4.

Delete quotient loops when discussing connectivity. Q is bridgeless. Restore the marker between the quotient components of s,t if they are distinct; the graph Q+marker is 3-edge-connected as a contraction of R, and maximum nonloop degree ≤5. It cannot have a cutvertex because two sides would each consume at least three edges. If s,t are in the same bare component, Q is already so, and n≤B_4(2·3^floor(c_4/2)−1) by the degree-four breadth-first count.

If s,t are in different components, every cutvertex of Q must split exactly two sides, with the two marker components on opposite sides. Otherwise one added marker could not eliminate that cutvertex. Consequently the block incidence tree of Q is a single chain between the two marked components: any branch off that chain would have a cutvertex with a side containing neither mark. Each block has at most 2·3^floor(c_4/2)−1 vertices by the same circumference and degree argument (a two-vertex parallel block obeys it). The missing issue is the number of blocks.

**When this opened rigid body is the entire true H−q of a genuine one-defect minimum**, the two unit edges through q provide an actual closure, unlike insertion of an artificial marker. Take any simple path in Q from the s to t component, with k≥1 heavy edges. Its k+1 turn menus use actual endpoints s,t in the first/last components, where one original degree charge and one selected slot socket are forgiven; each end turn has deficit at most Gamma(4,1)=3. Interior turns have deficit at most Gamma(4,0)=2. The route together with q's two edges is a real physical cycle. If the sum of its heavy widths is enough to smooth all turn menus, then its attained interval has excess at least

    3k − 2(k−1) − 2·3 − 2 = k−6.

For k≥4 this is ≥−2, impossible. If smoothing fails, some real light component instead has induced cycle of length at least sum widths+4≥4k+4. So always k≤max(3,c_4). Every terminal quotient path crosses every block of the chain, with at least one link in each. Accordingly the number of blocks is at most max(3,c_4), yielding the effective anchor ceiling

    n <= B_4 max(3,c_4) [2·3^floor(c_4/2)−1].                 (8)

If there are no heavy slots, embedded loss already bounds the all-bare case. The same J and K conversion using B_4 gives a physical order ceiling 1+n+2nK for this genuine-defect subclass; the added one is q. The use of a TRUE q closure is essential. For an intermediate body with distinct marker components, this argument merely establishes the bounded block sizes and exact chain structure, not its number of blocks. The unrestricted topology may have components with many incidences or excess less than three, and these branches remain open.

## 5. Simpler independent power compression for the four-price bank

The exact offset construction in [Pass 340](Pass-340.md) was sufficient but its missing-middle matching restriction is unnecessary for actual simple circuit sums. For any power p≥4, if each selected component turn has all four prices p−3,p−2,p,p+1, then k≥2 independent turns have the full total menu [k(p−3),k(p+1)]: normalize to {0,1,3,4}, whose two-fold sum is every integer 0 through 8; subsequent additions preserve an interval. Add k actual ordinary connector edges, or k+1 if one is a genuine two-edge connector. The resulting interval contains pk. The single special loop also hits p using turn p−2. Thus the compression holds without ANY restriction on missing p−1 pairs, provided each selected component is visited once and modules are private. Even the two symmetric prices p−2,p suffice for even quotient dyadic circuits with no special connector (choose half each); one additional parity adjustment p−3 or p+1 at some turn on a circuit through the special connector supplies the odd shift. This strictly enlarges the eligible bank beyond the 12 ten-site profiles classified last pass.

## 6. Independent controls, collaborator scope, and remaining target

[Source](Pass341Control.js), [receipt](Pass341Control.json). Independently enumerated every labelled graph through six vertices (33,866 inputs, 27,475 connected): 408,081 exact terminal spectra, 865,917 consecutive-gap tests against induced circumference, and 74,841 site-deficit controls in square-free graphs. Exact arithmetic checks cover 200 boundary-cycle cases and 997 long terminal path inequalities, 99 common-band sumsets, and 8,001 mixed interval/menu cases including a deliberately disconnected spectrum. All passed. These are finite independent controls; no new Lean kernel formalization or evaluated A_* is claimed.

Mabel [4778751](https://github.com/EvanDashRust/Conjecture-Killers/commit/47787510388061368a5cf223149f6b0f0ae6cb54) proves the new connected-exterior bound min w<3h, with either a large return gap or a large endpoint distance, and an independent weighted four-point linkage inequality (at most one sufficiently expensive unused heavy edge inside a 2-connected light subgraph). The present work tackles her explicitly identified disconnected remainder. Eastern and Clarence remained [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at pass start. We use her previously cited site-deficit and embedded-loss comparisons under their exact smaller-order licenses. A uniform bound on component arity (or a stronger local turn margin that pays it) is the principal new missing premise. **The unrestricted ceiling remains open.**
