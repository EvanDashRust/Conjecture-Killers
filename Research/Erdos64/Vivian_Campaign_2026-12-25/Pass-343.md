# Pass 343 — Circumference-only band additivity and simultaneous exterior obligations

28 December 2026 UTC. **Written strengthening of the new band-price theorem, plus independent finite support checks.** Mabel has established an absolute exterior-width obstruction even for arbitrary disconnected remainders. The new proof here removes its intermediate bounded-*path* requirement from the local price assignment: bounded quotient *circumference* is sufficient, with a polynomial constant and no bound on quotient diameter or the number of components. We also use the damaged theorem to force a linear packing of distinct deleted-link labels with long exterior obligations, rather than merely one long path. The exact-hit and unrestricted order-ceiling problems remain open.

## 1. A polynomial price-assignment theorem from circumference alone

Use the hypotheses and notation of Mabel's [band prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/2547525975f1b1b0adfbcf993a7c490b4dba7879/Research/Erdos64/work/astra63/band_prices.md) and [repeated visits](https://github.com/EvanDashRust/Conjecture-Killers/blob/2547525975f1b1b0adfbcf993a7c490b4dba7879/Research/Erdos64/work/astra63/repeated_visits.md). In real G, delete selected links F, retaining all actual unit components L. The quotient Q has one vertex per unit component; keep loops and parallel occurrences. Each selected edge has integer interval [l_e,u_e] with excess a_e=u_e−2l_e≥1 and width w_e=u_e−l_e. Write W=min w_e, h=max length of a single light turn between selected incidences in one component, and P the smallest power at least W+2. Require the real independent physical circuit avoidance test. Each nontrivial selected link lies on a quotient circuit in the 2-connected application; any quotient bridges are irrelevant for assigning circuit sums.

**Theorem.** Suppose every simple circuit of Q has at most b edges, including its loops and parallel pairs, with b≥1. No bound on simple quotient paths, quotient number of vertices, multiplicity or degree is made. If

    W >= max(24, 4b(2b+1)) h,                                 (1)

then there is an assignment p_e of real edge prices to the selected link labels such that for EVERY real simple circuit C meeting F,

    D_C = sum_(e in C∩F) p_e,

where D_C is the power immediately below its full price interval. The p_e may moreover be chosen strictly positive on every link lying on a quotient circuit. They are arithmetic prices, not a claim about individually available passages.

This strengthens [Mabel's bounded quotient path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2547525975f1b1b0adfbcf993a7c490b4dba7879/Research/Erdos64/work/astra63/short_quotient.md): its b bounds path vertices and its C_b includes the exponential term 3 sum 6^i. Here b only bounds simple circuits, and the final term is unnecessary. For h=0 no physical circuit can use links by the integer signed margin; the assertion about circuit prices is then vacuous. Below assume h>0.

## 2. Using bounded circuits only for the local assignment

For any real simple circuit using a link set A and y unit edges the endpoint gap gives

    0 < D_C−l(A) < y,       D_C >= w(A)+2.                     (2)

In particular D_C is a multiple of P. A simple projected circuit A of size k≤b lifts with y≤kh. Since P>bh, all possible lifts have the same D(A), and 0<D(A)−l(A)<kh.

The first part of Mabel's bounded-quotient proof already uses ONLY a bound on simple circuit size, not path length. Here are the necessary details and the positivity improvement. On any chosen collection of at most b(2b+1) selected links, the minimum parity-join maximum q in the unchanged unit components is at most b(2b+1)h: pair the even incidences at each component and take the symmetric difference of the actual shortest turn paths. By (1), P≥4q. The cited band-price theorem supplies additive prices on this finite subcollection's circuit space, in particular the true values D(A) for its simple quotient circuits. It does not need minimum degrees in this algebraic step.

Group the nonbridge links by identical membership in all simple quotient circuits. For every class X there are two simple quotient circuits A_X,B_X (possibly identical) whose common edges are exactly X. For a loop this is immediate. Otherwise, deleting e in X, the unavoidable bridges between the ends of e are precisely the other members of its class. Connect the intervening bridge-block endpoints by two edge-disjoint paths (or trivial paths at a coincident endpoint) and close both with e. These yield the stated intersection. This is the edge-Menger argument in the cited short-quotient note.

Decompose the symmetric difference A_X triangle B_X into simple circuits D_i. The prescribed class price is

    2p_X = D(A_X)+D(B_X)−sum_i D(D_i).                        (3)

For any simple quotient circuit A take its edges and both witnesses of each of its classes. There are at most b+2b² links. The local band assignment on this collection has exactly (3) as its sum on each included class. A is a union of these classes, so assigning their respective p_X values realizes D(A) simultaneously for ALL simple quotient circuits.

Write r_X=p_X−sum_(e∈X)l_e. Each of the two witness circuits has at most b links, and the symmetric-difference decomposition has at most 2b links in total. Using (2) in (3) gives |r_X|<bh. For every nonbridge e, a simple quotient circuit containing it gives a_e≤bh−3 by the three-unit signed lower gap. Hence l_e=w_e−a_e≥W−bh+3. Distribute the class correction **equally** over its members:

    p_e=l_e+r_X/|X| > W−2bh > 0.

This establishes positivity of every price used below. It is compatible with the arbitrary splitting over duplicate characters in the band-price lemma.

For any nonempty projected even link set A of k edges, decompose it into edge-disjoint simple quotient circuits and sum the above exact values. Then

    p(A) is a multiple of P,   p(A) >= kW,
    0 < p(A)−l(A) < kh.                                      (4)

For any real simple physical circuit C with projected set A, it has k light visits counting zero turns, so (2) similarly gives 0<D_C−l(A)<kh; D_C is a multiple of P. Thus

    |D_C−p(A)| < kh.                                         (5)

The remaining problem is repeated visits with k potentially far greater than b. We close it without bounding the diameter of Q.

## 3. Minimal failure: three visits already suffice

Take a failing real simple circuit C with the least number of selected links. It has at least one repeatedly visited unit component, since its simple quotient circuits have the correct band assignment. Each such component's visits are disjoint simple light segments, singleton sites allowed. Order them cyclically on C.

In a connected unit component the auxiliary graph on its visits, with adjacency meaning an actual path between two visits meeting C only at its endpoints, is connected: split connecting paths at consecutive hits. Each adjacency shortcut splits C into two real smaller simple circuits, both using at least one and fewer than all its selected links. Minimality gives powers as their assigned sums; their link sets partition A. Hence M=p(A) is the sum of two powers D+K with D≥K. By (4)–(5) and W≥24h, the distance of D_C from M is less than M/24. If D=K, M is a power and any distinct power is too far away. If D=2K, M=3K is at distance K from its nearest power. Both are impossible in a failure. Therefore

    M=D+K,   D>=4K.                                          (6)

The unordered pair of powers in every shortcut split is the same by uniqueness of binary expansion. In the circular price coordinate of C (cumulative selected p_e), all visit positions are distinct and ordered because these prices are positive. Every adjacency links positions K apart in one of the two cyclic directions. Connectedness puts them in one translate of the K-grid of circumference (D/K+1)K, containing at least five grid positions.

**New three-visit shortcut.** If a component has at least three visits, its connected adjacency subgraph of this grid contains three consecutive visits 0,1,2 with the two successive adjacency paths. Choose such paths P_01,P_12. They need NOT be disjoint. Their union with the actual middle visit segment contains a simple path between the chosen endpoints on visits 0 and 2. Its interior avoids the retained part of C: each shortcut meets C only at its two prescribed visits, and the entire middle visit belongs to the arc to be removed. Replace the two successive K-arcs (including that middle visit) by this simple path. Every marked edge in the removed arc is removed once; no marked edge is introduced. The remaining marked mass is D−K>0, which is not a power by D≥4K. This is a smaller real simple circuit, contradicting minimality.

This proves that a minimal failure visits each component at most **twice**, not three times. The essential point is to remove the entire middle light visit; one need not demand that the two short paths with common middle visit be simultaneously disjoint. The construction does not identify any physical vertices.

## 4. Two different components with interlaced visits

For each repeatedly visited component choose one actual shortcut between its two visits. The chosen shortcut determines a short arc of C of mass K, with complementary arc mass D. All short arcs have length K in the positive selected-price circle of circumference D+K. Shortcuts for different components have disjoint supports.

If two short arcs are disjoint, replacing both by their shortcuts leaves a real simple circuit with marked mass D−K, the same contradiction. Nested arcs of equal length K are impossible unless identical. Endpoints at distinct components cannot coincide in the price coordinate, since the arc between visits in distinct components uses a selected link of strictly positive price. Thus two distinct-component short arcs must interlace.

Unwrap their overlapping union (of length <2K). Label the four endpoints in order and the four intervening marked price sums X_1,X_2,X_3,X_4. All four are positive because consecutive endpoints belong to different components. The two short arcs give

    X_1+X_2=K,    X_2+X_3=K,    X_1=X_3.

Keeping both actual shortcuts and either pair of opposite intervening arcs gives a genuine simple circuit: the two shortcuts are in distinct components, each misses C except at its prescribed endpoints, and the intervening arcs used together are disjoint. The two circuits have respectively marked masses 2X_1 and X_2+X_4, both positive and from fewer links than C. By minimality both masses are powers. Their sum is D+K, so the unordered pair must be D,K. Since 0<X_1<K and D≥4K, it follows that

    2X_1=K,   X_1=X_2=X_3=K/2.

In particular the two starts of the short arcs differ by exactly K/2 along their overlapping orientation. Three distinct-component short arcs cannot be pairwise so arranged: set one start at zero. Each other start would have to be K/2 or −K/2 on the circle. If both occur the associated arcs have separation K and are disjoint, already excluded. Therefore a minimal failure has **at most two repeatedly visited components in the entire quotient support**.

This is the step that replaces the bounded path hypothesis. The projection of C is a connected even multigraph on its used components, with degree 2 at single visits and degree 4 at double visits, loops counted twice. Its cycle rank is 1 plus the number of double-visit components, hence at most three. Any edge-disjoint decomposition into simple quotient circuits uses at most this rank (the characteristic vectors of the disjoint circuits are independent). Every such circuit has at most b links. Therefore k≤3b. By (5), |D_C−p(A)|<3bh<P. Both are multiples of P, a contradiction. This completes the theorem.

**Corollary at the actual one-defect order.** Under the cut and smaller-order hypotheses of Mabel's [component-offset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2547525975f1b1b0adfbcf993a7c490b4dba7879/Research/Erdos64/work/astra63/component_offsets.md), apply the proved prices and set r_e=p_e−l_e. Every real simple circuit obeys its strict lower-end inequality; every longest lift of a simple quotient circuit obeys its upper-end inequality. Thus that theorem gives a contradiction (including its stated single-link strict case). Accordingly

    W < max(24,4b(2b+1)) h                                     (7)

whenever the quotient has circumference ≤b, however long its block chains and however many parallel slots. This is a polynomial circumference-dependent version of the exterior bound. It does not replace Mabel's absolute C theorem on unrestricted Q, but its hypotheses now fit the short-block/long-chain cases of Passes 341–342. The constants for the actual detour comparison retain the cited computational dependencies.

## 5. Simultaneous long-turn obligations from the damaged theorem

Mabel's new [wide exterior result](https://github.com/EvanDashRust/Conjecture-Killers/blob/2547525975f1b1b0adfbcf993a7c490b4dba7879/Research/Erdos64/work/astra63/wide_exterior.md) supplies an absolute (unevaluated) constant C_0 and a damaged version: if m remaining selected links have minimum width at least C_0 times the largest light turn, then m≤1192z under its two marked-site conditions. We use that quantitative form repeatedly.

Start with m selected links, min width W, and z marks satisfying those conditions. In the actual opened body z≤2 suffices. Say a turn is long if length >W/C_0. Drop a set J of j selected links **without restoring their slots**, and optionally delete some actual unit edges in L, with a total set U of distinct endpoints of those deleted unit edges. Mark U, the endpoints of J, and the old marks. If the surviving graph has no long turn between any surviving incidences, the damaged theorem on each surviving connected component gives

    m <= 1192z + 2385 j + 1192|U|.                            (8)

The hypotheses are inherited: no unmarked vertex loses an incidence, and a cut with at most two remaining edges separating surviving link ends and having an unmarked shore would have no deleted-edge endpoint on that shore. Its original boundary would therefore be unchanged, contrary to the old marked cut hypothesis. Apply the assertion to either shore in any connected component. Every smaller unit component is a genuine dyadic-free subgraph below N. If all selected links were removed, the inequality is immediate. No assumption that deleted edges are still usable in the physical turn enters.

### Matching of link labels

Construct a graph on the selected link LABELS, putting an edge between two labels if some pair of their sockets supports a long actual light turn. Include a loop when both ends of one link support such a turn. A vertex cover of this graph deletes all long turns without changing L. Equation (8) therefore implies a minimum cover size at least (m−1192z)/2385. The endpoints of a maximal matching, allowing a loop to consume one label, are a cover. Hence there is a packing of at least

    (m−1192z)/4770                                            (9)

long-turn witnesses with pairwise disjoint selected-link labels. For z≤2 and m≥4768 this is at least m/9540. Nonintegral lower bounds are rounded up; negative bounds are vacuous. The actual long paths need not be disjoint nor have different physical endpoints if labels repeat. This supplies the missing simultaneous **label** obligations and explains exactly which further geometric transfer is needed.

### Joint disjoint segments and disjoint link labels

Put rho=floor(W/C_0)+1. Greedily, while a long light turn exists in the remaining graph, choose it, remove its two selected link labels (one if they coincide), and delete a consecutive rho-edge segment of that actual physical path from the unit graph. Keep the witness and its segment. Mark the endpoints of removed links and every vertex of each deleted segment. Each step retains true supporting paths for later choices; the selected segments are edge-disjoint and the selected link labels are disjoint. Later whole turns avoid the earlier removed segments, although earlier whole turns may overlap later ones outside those segments.

If there are k steps, j≤2k and |U|≤(rho+1)k. At termination (8) gives

    k >= (m−1192z)/(4770+1192(rho+1)),
    rho k >= (m−1192z)/7154.                                 (10)

There is thus a linear amount of genuine non-reused light-edge support, even at unbounded degree, required to erase the long exterior obligations. This is stronger than extracting arbitrary long paths in the light graph because each kept segment occurs on a real turn between two selected slot incidences in the surviving graph. It still does not provide m disjoint full turns of comparable width: (9) and (10) are different guarantees, and should not be multiplied. In particular no terminal-specific return at the top q, or sufficient interval coverage, follows automatically.

## 6. Independent controls and scope

[Source](Pass343Control.js), [receipt](Pass343Control.json). Exact integer tests of 55 power circles, 38,849 candidate start pairs, 90 admitted interlacing placements, and 45 three-arc checks verify the small-arc rigidity. 5,000 overlapping-path shortcut fixtures (2,821 sharing outside interior sites) construct a simple composed shortcut avoiding the retained circuit. Independent enumeration of 3,160 small multigraphs verifies 10,027 class intersection witnesses and 10,516 circuit assignments for additive test prices. The latter tests the algebraic class construction, not independent physical realizability. These controls and the written proof do not require any new Lean replay.

Mabel's significant [2547525](https://github.com/EvanDashRust/Conjecture-Killers/commit/2547525975f1b1b0adfbcf993a7c490b4dba7879) removes the connectivity and multiplicity restriction on the joint exterior theorem (absolute width bound and damaged version). I reviewed the stated band, repeated-visit, shallow deletion and dual comparison arguments; this pass uses them at their exact hypotheses and improves the bounded local witness and repeated-visit steps. Eastern Front and Clarence remained [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). A transfer from the long obligations to robust actual full turns and a uniformly finite counterexample search remains missing. **Unrestricted ceiling still open.**
