# Pass 340 — Uniform power compression of a four-port bank by parity repair

28 December 2026 UTC. **Written global comparison for a new class of actual multipole banks, with independent complete small-profile census and replay.** The previous equal-turn compression required the same price at every port pair. We remove that requirement for a substantial class: at one dyadic scale, an interval of four nearby turn prices suffices even when the central turn is missing on selected pairs. A connector parity repair supplies coherent half-integer port offsets, including the one genuine bivalent. In particular this closes the branch of an unrestricted minimum partitioned into eligible ten-site cubic four-poles, and excludes a 3-core of such pieces inside a larger bank. The unrestricted vertex ceiling remains open.

## 1. A matching-deficit band of actual turn prices

Fix a power p≥4. A module is a genuine connected physical graph with distinct ports; throughout modules are vertex-disjoint. For each pair of ports used by the quotient require that an actual simple internal path exists at each of

    p−3, p−2, p, p+1.

The missing central price p−1 is allowed **only on a matching of port pairs**. Thus no port belongs to two pairs on which the middle price is missing. The hypothesis makes no claim of simultaneous realizability of two turns in one module. Only one turn per module is needed for each simple quotient cycle.

Join the selected ports by ordinary physical edges between distinct modules, using each port at most once. Optionally one joining edge is replaced by a two-edge path through a fresh or genuine bivalent q, whose internal vertex lies outside every module. Initially allow parallel quotient edges; the special connector may be a loop if q touches two ports of the same induced module. Ordinary loops are excluded (in an induced physical shore there are no unrecorded internal connector edges). Unselected ports and extra original edges are not traversed in the comparisons.

Set three possible offsets at each port:

    r_0=(p−3)/2,    r_1=(p−1)/2,    r_2=(p+1)/2.

Use state i∈{0,1,2} to mean offset r_i. A pair of states i,j requires actual turn length p−3+i+j, available for all five sums except possibly i+j=2 at a missing pair. An ordinary edge needs i+j=2 at its connector endpoints, since 1+r_i+r_j=p. The optional two-edge connector needs i+j=1, since 2+r_i+r_j=p.

## 2. Existence of a consistent assignment, including the defect

Form the auxiliary graph on the port tokens, with a connector edge for each real join and a matching edge for each port pair missing the middle price. Each token has precisely one connector and at most one missing-pair edge, so the components alternate between these two kinds and are paths or cycles. Such a cycle can have just two edges only if the connector joins two ports in the same module; by the induced-shore convention this can happen solely for the special connector through q.

Ordinary connector edges swap the two extremes 0 and 2, while a missing-pair edge accepts equal extremes. On an alternating path, assign using these two rules. On an alternating cycle with an even number of connectors, these same rules return consistently to the initial state.

For an alternating cycle with an odd number of ordinary connectors, put state 1 at both ends of just one connector. This still satisfies its sum-two requirement. Along the remaining chain use extremes as before. At the two adjacent missing-pair edges an extreme together with state 1 is allowed (sum one or three), regardless of the parity of the chain. There are at least three connectors in such a cycle, by the ordinary-loop exclusion. No forbidden pair gets two middle states.

If the component contains the special connector, put state 1 at one end and state 0 at the other, achieving sum one. In a cycle use alternating extremes from the state-zero end along the remaining ordinary connectors and matching edges to the missing-pair edge next to the state-one end. This last pair accepts either extreme. It works even for the two-edge alternating cycle involving the special connector, where the missing pair directly sees states zero and one. In a path propagate from the special connector outwards; if the middle end has an adjacent missing pair, choose either extreme at its other endpoint. No other special connector is present. This proves a consistent assignment on all tokens. It is a direct parity repair, not a hypothesis that the quotient is bipartite.

For every simple quotient cycle choose an actual path in each visited module of price equal to the sum of the two offsets used there. All modules are disjoint and each is visited once; connectors are actual ordinary edges (or the single two-edge path), so all choices lift together to a real simple cycle. No port identification or unused-port collision is allowed. The resulting price is **exactly p times the number of quotient edges**, by summing connector prices and port offsets. Although individual offsets are half-integers, all actual turn prices and actual lifted cycle lengths are integers. Half-offsets are accounting coordinates, not physical half edges.

## 3. A structural obstruction on the actual minimum

Apply this theorem to a bank of full induced modules in the actual least one-defect counterexample of order N, with at least two physical vertices in each module. Use any subgraph of its connector quotient, retaining only the corresponding ports, which preserves the matching-deficit condition.

A special quotient loop gives a genuine simple cycle of price p directly. Any two parallel quotient edges give a simple physical cycle of price 2p using one turn in each of the two distinct modules. These are powers of two. Thus any surviving selected quotient is simple. If it contains a nonempty subgraph of minimum degree at least three, or of minimum degree at least two with at most one bivalent, that subgraph has order strictly below N. The actual one-defect comparison forces a dyadic cycle there. Its p-multiple is a physical dyadic cycle in the host, contradiction.

**Bank exclusion.** The quotient of any bank with the band and missing-pair matching property cannot contain such a core. This is hereditary under actual selections of the ports and connectors. In particular the quotient is 2-degenerate, even if the original graph is arbitrarily large. If all the host vertices other than possibly q are partitioned into these induced modules, every port is attached to a different port or to q and each module has at least three ports, the quotient after compressing q has minimum degree at least three: that entire branch of the minimum is impossible. This is a true order descent, not just a comparison of synthetic interval menus.

There is a useful boundary corollary for a bank of m≥4 full four-poles without the special connector internal to the bank. The simple quotient is square-free, since any quotient square lifts at 4p. Being 2-degenerate and square-free, it has at most 2m−4 edges: the last four surviving vertices in a degree-at-most-two deletion order have at most four edges (five edges on four vertices contain a square); each earlier deletion pays at most two. Hence at least eight of the 4m actual port incidences leave the chosen bank. This includes every subset with at least four modules, with the same no-double-count convention for physical cut edges. It bounds closure of eligible banks, not their total possible number with exposed boundary.

## 4. A complete physical class: the ten-site cubic four-pole

The earlier [Pass 335](Pass-335.md#5-complete-small-physical-census-and-a-new-scale-restriction) found common turn prices {5,6,8,9} on the ten-site full cubic 2-connected four-poles. I independently re-enumerated their labelled degree sequences and every simple single-turn menu. All 8,640 labelled 2-connected examples, with the four port labels fixed first, give just 12 distinct labelled single-turn profiles. In **every** profile:

* Every pair admits all four lengths 5,6,8,9.
* Exactly two pairs lack 7, and these pairs are disjoint (a perfect matching of the four ports).
* Every other pair admits 7.

Thus use p=8 in Sections 1–3. Arbitrary assemblies of such actual ten-site four-poles obey the matching-deficit band, even if they have different labelled shapes and arbitrary connector permutations. The odd alternating circuits require the middle offset 3.5, whose use would have been missed by a two-offset or common-turn-only test. The outer orientations permit arbitrary even or odd connector parity. In particular the full partition branch involving solely these modules and optionally one genuine defect is now excluded. In a larger mixed host the quotient of just the eligible four-poles cannot contain a smaller one-defect core.

The census did not assume every connected ten-site four-pole is 2-connected. Of 25,920 labelled dyadic-free degree-sequence completions only 8,640 were 2-connected. The non-2-connected cases, mixed sizes and asymmetric port degrees are not automatically in this class. Nor is there a claim that every minimum admits such a partition. This new elimination concerns actual shores satisfying a verifiable five-price property.

## 5. Two complementary transfers for the existing small-pole bank

### Triangle/seven-pole runs

For the cubic partition from Pass 335 consisting of triangle poles and seven-site poles, write t,s for their counts on a dyadic quotient cycle of length D, and ε=1 if the cycle visits q. The earlier test gave 1≤s≤floor((D+2ε−1)/4). If ε=0 this forces t−3s=D−4s≥4. Consequently every such dyadic quotient cycle contains a run of at least four consecutive triangle poles, and the sum of (run length−3) over its s cyclic gaps is at least four. A mixed full partition with no four-vertex simple path inside the triangle-induced quotient subgraph is impossible in the no-defect branch. If q is present and adjacent only to seven-poles, the same condition excludes the genuine-defect branch too: a cycle through q has at most s−1 nonempty triangle runs, hence t≤3(s−1), contradicting D=s+t+1≥4s. This is stronger than the old homogeneous-cover exclusion; the argument does not forbid longer triangle runs.

### Fractional tripod transfer of Mabel’s seven-interval law

Mabel's new [seven-interval theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7464f216d86434f49f10d0f2e75e947bebd5a309/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals) forbids a K4 subdivision when each of the six abstract branches has lower length ≥2B and signed cost ≤B, B≥1, and the seven real circuit intervals avoid dyadics. The proof uses the arithmetic of the binary cycle space and additive prices, not the simultaneous physical realization of all six branches.

For actual disjoint port modules at the vertices of a quotient K4 subdivision with edge joins only, one may use the following more flexible rule. At a degree-three branch module choose any actual integer interval [l_ij,u_ij] of through prices independently for each pair of its three ports. Define its three formal arm lower lengths by (l_ij+l_ik−l_jk)/2 and upper lengths by the same formula using u. They can even be negative; they are only additive coordinates. Sum these at the two end ports of each quotient branch with the real connector costs and the independent intervals through its degree-two modules. For each of the seven simple quotient circuits, the resulting total endpoints are precisely the attained actual physical interval endpoints, by cancellation and addition of the formal arms. No module is visited twice in one circuit. Thus if the **combined** six branch lower lengths and signed costs meet Mabel’s inequalities, there is a physical dyadic cycle. The seven-circuit proof applies to half-integral branch coordinates since only actual circuit endpoints must be integral. Even if no single real tripod simultaneously attains the pair endpoints, this inference is sound. It permits genuine pair-specific multipole turn menus in the balanced-subdivision obstruction; it does not treat arbitrary overlaps between modules or identified ports as independent.

## 6. Reproduction and collaborator advances

[Source](Pass340Control.js) and [receipt](Pass340Control.json) independently replay the degree sequence search for the stated small orders; their 10-site results match Pass 335's physical counts. The 12 distinct *single-turn* profiles are the sufficient data here (not the more refined double path/mask profiles). The connector parity repair was tested on 10,000 deterministic proposed token assemblies, retaining 5,277 meeting the no-ordinary-loop convention, with 13,072 alternating components, 3,972 repaired odd ordinary cycles and 4,254 special-connector components. All 684,366 pair-turn checks and 21,108 arithmetic closed-walk price checks passed. The closed walks test the sum identity only; the written simple quotient cycle argument licenses actual physical cycles. No physical witness or new Lean kernel replay is claimed.

[Mabel 7464f21](https://github.com/EvanDashRust/Conjecture-Killers/commit/7464f216d86434f49f10d0f2e75e947bebd5a309) also advances two separate ceiling premises: a degree-free linear lower bound on bare-only sites using the balanced subdivision theorem, and independent terminal-path projection replays excluding the residual nine-price mask {8,9,12,13,18,19,22,30,31} of Pass 334 and every nonempty subset. The latter uses square exclusion, full internal degrees and terminal-edge 2-connectivity, not the ambient order cap. I reviewed the written scope, including the finite record pruning, and do not claim to have independently rerun those scripts. The linear count is uniform in actual interval excess but does not bound the number of bare sites from above. Eastern Front and Clarence unchanged at [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). **Unrestricted ceiling still open.**
