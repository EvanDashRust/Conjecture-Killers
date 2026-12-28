# Pass 316 — Three-edge-safe four-port splitting and a physical weighted return bank

28 December 2026 UTC. **Written structural transfer with independent finite controls.** This pass closes the particular four-port paired-passage obstacle in [Pass 315](Pass-315.md), without assuming that two independent single-terminal path switches can be performed simultaneously in a four-port piece. It proves a polynomial number of independently variable single traversals in an actual simple cycle in the cubic 3-edge-connected branch, including banks with mixed three- and four-edge shores. It also transfers to high-degree hosts with an explicitly charged repetition budget and to small-boundary physical regions. The exact dyadic scale hit and unrestricted order ceiling remain open.

## 1. Three-edge-safe splitting at a degree-four vertex

Work first in a finite connected loopless multigraph Q with at least two vertices and every nontrivial edge cut of size at least three. Edges, including parallel incidences, are distinct. Let v have degree four. Partition its four edge incidences into two pairs, replace v by vertices x,y incident to the respective pairs, and add the single edge xy. Call the partition unsafe if the new graph has an edge cut of size at most two.

**Lemma. At most one of the three pair partitions is unsafe.**

First Q-v is connected: each of its components has at least three edges to v, and v has only four. If a new cut does not separate x,y, its preimage is a nontrivial old cut and has at least three edges. Otherwise let A and B be the vertices of Q-v on the x and y sides respectively. Neither is empty, because a cut with just x or y on one side has size three. The new cut consists of xy, the edges A–B, and the original v incidences assigned to the opposite side from their endpoint. Since Q-v is connected, there is at least one A–B edge. A cut of size at most two therefore requires exactly one A–B edge and no misassigned incidence. Thus that unique edge is a bridge in Q-v, whose removal separates the four original port incidences into two pairs exactly equal to the partition at v.

Any two bridges in Q-v which separate the four incidence tokens two against two give the same unordered partition of the tokens. For two distinct bridges take the component at each bridge on its side away from the other bridge. Those two components are disjoint; each has two tokens, hence their token sets are complementary. This proves the lemma, including repeated external endpoints. Conversely, a bridge inducing that partition does create a 2-edge cut after the split. The characterization is exact.

## 2. Two simultaneous traversals: select a feasible partition before splitting

Suppose K is a connected physical induced shore of a graph G, with four outward edges incident to four distinct internal ports a,b,c,d, and its internal graph is 2-connected. For each unordered pair partition of these ports, let feasibility mean that K contains two vertex-disjoint simple paths joining the two prescribed pairs. No length or variation condition is imposed on these two paths.

**At least two of the three partitions are feasible.** For any bipartition of the four ports into a two-site start set and a two-site end set, vertex Menger gives two vertex-disjoint paths joining the two sets. Indeed deleting one vertex still leaves at least one start and one end in the same connected graph. The two paths use all four different terminals. The resulting pairing crosses that bipartition. If there were only one feasible pairing, use its two pairs as the two sets of the bipartition; it does not cross those sets, contradiction.

Contract K to a single degree-four vertex in the host quotient, retaining the identity of each outward edge. Provided the quotient is 3-edge-connected, at most one of the pair partitions is unsafe by §1. Choose a partition both feasible in K and safe in the current quotient. This is possible because at least two are feasible. Store a single physical two-path system witnessing feasibility. Split using that partition. Repeat this operation for distinct four-port shores sequentially. The ambient quotient at every step is again 3-edge-connected. Splitting an adjacent module changes the other endpoint of an outward edge, not its port identity or feasibility in K.

In the new cubic gadget x–y, a simple cycle has exactly the following possible interactions with the gadget:

* no gadget site;
* two outward edges, with or without xy, corresponding to a **single** physical port-to-port path;
* all four outward edges and not xy, corresponding to the two selected pairs and their stored simultaneous private paths.

In particular, if a cycle contains the distinguished **central edge xy**, it has exactly two outward edges, one from each half. It cannot use all four. This is the reason for distinguishing an **edge**, rather than an arbitrary weighted vertex in a four-port gadget. If it uses exactly two outer edges from the same half, xy is absent, but the visit is still single. A cycle through both x and y without xy may use all four, where independent single-path substitutions would be invalid. We use the stored two-path system instead and make no changes in that module.

For an eligible physical three- or four-shore of the linked-module framework, the actual internal ports are distinct and the apex augmentation is 3-connected (see [Pass 254](Pass-254.md), [Pass 256](Pass-256.md) and [the principal audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/e587c631b8da46adb2ddaacd0128e0b2c3da3682/Research/Erdos64/work/astra63/pass250_review.md)). Deleting the apex and any other one vertex shows that its internal graph is 2-connected. In a simple cubic 3-edge-connected host all eligible cyclic shores of cut 2 are absent. A nontrivial three-edge connected shore is 2-connected with distinct ports as shown in [Pass 315, §3](Pass-315.md). Our transfer applies to any bank with the explicit internal connectivity and distinct-port hypotheses; it does not assert that every arbitrary four-edge shore has them.

## 3. Mark the central edges, then use the edge-weighted long-cycle theorem

Use Tomás Feder, Rajeev Motwani and Carlos Subi, *Approximating the Longest Cycle Problem in Sparse Graphs*, SIAM J. Comput. 31 (2002), [doi:10.1137/S0097539701395486](https://doi.org/10.1137/S0097539701395486). Their edge-weighted 3-connected cubic circumference theorem, for nonnegative edge weights w_e, guarantees a simple cycle of weight at least

    (sum_e w_e^a)^(1/a),    a=log_2 3,   alpha=1/a=log_3 2.

This is not the vertex-weighted theorem used in Pass 315.

Let G be a finite simple cubic 3-edge-connected graph, and let K_1,...,K_m be pairwise vertex-disjoint nontrivial cyclic induced shores, each with three or four outward edges, distinct ports, and 2-connected internal graph. Assume G is square-free. Contract all K_i to vertices, retaining every crossing edge individually and deleting only loops corresponding to internal edges. Any cut in the resulting graph lifts to an actual cut in G of the same size; the quotient is 3-edge-connected. Cubic vertices outside the shores are unchanged. Split each four-port vertex as in §2 to obtain a cubic 3-edge-connected graph J.

Except for the two-vertex triple-edge multigraph, a loopless cubic 3-edge-connected graph is simple: a double edge would give a cut of size two at its two ends. It is also 3-vertex-connected. A cut vertex is impossible because each component needs at least three incidences to it. If two vertices u,v disconnect the graph, there must be exactly two components each having three incidences to them. Also u,v are not adjacent. Each component has at least two incidences to one of u,v; adding that vertex to the component gives a cut of size at most two, contradiction. The two-vertex triple-edge case can be handled directly with any two of the three edges; only two quotient sites exist, each of degree three and each assigned at most one mark. There is a two-edge cycle in the quotient containing all marked choices (if two marks are on the same edge, choose that edge and any other). We expand it to a real physical cycle.

Give every four-port module one unit of weight on its central edge, and give each three-port module one unit of weight on any one of its three original boundary edges, now incident to its quotient vertex. Add weights when the same edge is selected by both ends. Consequently sum w_e=m, and because a>1 and weights are nonnegative integers, sum w_e^a≥m.

The theorem yields a simple cycle C in J whose assigned weight is at least ceil(m^alpha). Weight counts **distinct** marked shores, each once. Every counted four-port shore is traversed singly by the central-edge property. Every counted three-port shore is traversed singly because the cut is odd and a nonlocal simple cycle can cross it only twice. There may be further singly visited unweighted modules. For any unweighted double visit to a four-port module, use its stored two disjoint paths from §2. For every single visit choose a simple path between the corresponding two real ports. All paths used in different shores have disjoint interiors, and no exterior edge is counted twice. Replacing the quotient-gadget segments by those physical paths produces a single real simple cycle in G, not a closed walk or cycle collection. If there are multiple edges in the earlier quotient, each represents a different actual edge in G.

Each single visit is independently variable by **one or two actual edges**. Apply [the principal fixed-two-spare theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/fixed_two_spare_step.md): its graph is finite, simple, 2-connected and square-free, the two prescribed ports are roots, and there are at most two other bivalent vertices. All remaining internal vertices have degree at least three in the shore, since the host has degree at least three and the listed ports contain all crossing incidences one per site. For a three-port shore there is at most one spare bivalent; for a four-port shore there are at most two. We require only existence of a pair of distinct lengths differing by one or two. No assertion about simultaneous changes for a double visit is necessary.

We have proved:

> In any square-free simple cubic 3-edge-connected G with an eligible disjoint bank of m physical three- and four-edge shores as above, there is a simple cycle with at least ceil(m^alpha) mutually independent single-shore switches of size one or two. All other transits, including both paths in double-crossed four-shores, are held fixed.

This is an unconditional physical packing-to-cycle transfer under the listed graph and module hypotheses. For banks consisting entirely of three-edge shores Pass 315 has the stronger exponent 4/5; the new claim includes four-edge shores and arbitrary mixed banks.

## 4. Exact interval and odd-core consequences (no modular shortcut to dyadic)

Let r be the number of selected single switches in the lifted cycle, and L the length after choosing the shorter path from each comparison. Every visited marked shore contributes at least one internal path edge. The selected r shores also have 2r boundary edge incidences in the cycle, each real boundary edge counted at most twice. Thus L≥2r. Write u for the number of switches of size one and v for those of size two, so u+v=r. The graph contains actual physical cycles of all lengths

    L+i+2j,   0≤i≤u, 0≤j≤v.

For u≥1 this is every integer in [L,L+u+2v]. For u=0 it is precisely the even-step progression from L through L+2v produced by these comparisons. Switching one at a time yields r+1 distinct lengths in [L,2L]; at most the two endpoints of that closed interval can have the same odd core. Therefore the number s(G) of distinct odd cores of actual simple-cycle lengths satisfies

    s(G) ≥ r ≥ ceil(m^alpha).

In particular an independently established bound s(G)≤s would imply m≤floor(s^(log_2 3)). This is a necessary spectral-growth conclusion, not a restriction on s(G) itself. The exact length test above is more directly relevant to closure: a dyadic in the full interval if u≥1, or in the progression with L even if u=0, gives an actual simple dyadic cycle. No density claim alone guarantees that a power is in that interval.

## 5. Arbitrary-degree 3-edge-connected hosts: pay only for real repeated outside hubs

The preceding split can also be used in a simple 3-edge-connected graph whose vertices outside the marked shores need not be cubic. Contract the marked shores and safely split the four-port vertices first. For any **unmarked** quotient vertex z of degree d≥4, use a circular truncation: replace z by a cycle on d new ports with one old incidence at each port. Choose the cyclic order as follows. The components of Q-z each have at least three incident edges to z, by the 3-edge cut condition. Write one incidence from each component in order, then a second incidence from each in the same order, then every remaining incidence in any order. If Q-z is connected use any order.

The circular truncation preserves 3-edge connectivity. A cut that does not split the new ring corresponds to an old cut. A cut splitting it has at least two ring edges; if the new cut had size at most two, exactly two ring edges and no old edges would cross. Every old component of Q-z would therefore lie wholly on one side, together with all its port incidences. But any nonempty proper subset of the components has at least four transitions in the circular port ordering: its nonconstant binary indicator pattern is repeated in the first two rounds; any suffix must finish at the initial indicator. Thus at least four ring edges would cross. If there is just one component, all ports are on the same side in the absence of old-edge crossings, contradiction. Repeating this construction makes a 3-edge-connected cubic graph, to which the same weighted-edge theorem applies. Its marks still select single visits to all counted physical modules.

Project circular truncations back to the original unmarked vertices, and substitute actual module passages as before. A cycle in the cubic graph of positive weight is not confined to one unmarked ring. The result is a nonempty closed physical trail with no repeated edge. All repeated vertices are unmarked high-degree sites. At a site of degree d, the trail visits it at most floor(d/2) times, using distinct old edges. Put

    R = sum_{unmarked original vertices z of degree ≥4} (floor(d(z)/2)−1).

Split the trail at repeated sites into edge-disjoint simple cycles. At most 1+R cycles result, by the same excess-occurrence accounting as in Pass 315. A counted single module is wholly on one of these cycles; splitting sites are outside modules, so none of its internal passage is severed. Each output cycle remains independently adjustable at all of its counted selected modules. One actual simple cycle therefore has at least

    r ≥ ceil( m^alpha / (1+R) )

of those independent single-shore switches. As in §4 this gives at least r different actual odd cores and an exact interval/progression on that cycle. This result allows genuine arbitrary degree outside the modules and charges the repetition cost rather than silently treating a projected high-degree vertex as a simple passage. It is useful only when R is controlled; it is not a global high-degree elimination.

### Small physical boundary variant

In a simple cubic 3-edge-connected host take a connected proper physical region W, with b≥3 outward edges, containing m marked three- and four-port modules entirely inside W. Contract the entire exterior of W to one vertex z, keeping the b boundary incidences distinct. This abstract contraction preserves 3-edge connectivity even if the exterior has multiple components, since each quotient cut still lifts to an actual host cut. All interior unmarked sites remain cubic. Apply the preceding construction with only z a possible high-degree unmarked vertex. Split the lifted trail at z if necessary; at most floor(b/2) simple pieces result. One piece contains at least

    ceil( m^alpha / floor(b/2) )

single-shore switches. If that piece avoids z, it is a genuine cycle inside W. If it uses z, erase its two actual cut edges and the artificial z. What remains is a simple physical path inside W with its two true boundary tips, including all selected module switches. A positive selected count excludes the zero-length path at coincident tips. The outside part is not presumed to be a physical path; re-entry through the exterior is a separate obligation. Unlike a vertex-weighted argument that allows arbitrary repeated region visits, this provides an explicit boundary charge and a simultaneous physical interval of choices on one single interior route or cycle. It is a possible input to the small-core/large-host linkage strategy when b is bounded or polylogarithmic and the number of disjoint modules grows faster than b^(log_2 3).

## 6. Controls, scope, and next exact obstacle

[Pass316Control.js](Pass316Control.js) and [receipt](Pass316Control.json) run without external dependencies. Exhaustively inspect 847 simple degree-three/four 3-edge-connected graphs through six sites and 100 additional quotients of cubic prisms and Möbius ladders (retaining independent parallel incidences). Across 7,521 degree-four split checks, 11 unsafe cases occur; no vertex has two unsafe partitions. Test 50 explicit physical module constructions, all cycles of their expanded cubic graphs (1,357 cycles), 5,587 single passages, 428 double passages, and 2,072 central-edge passages. The lifted physical edge systems are independently checked for degree two at every vertex and connectedness, and each interval is checked for distinct odd-core count. The fixtures illustrate routing, including graphs that are not dyadic-free; their cycles are not being used as counterexamples. Test another 2,193 high-degree circular truncations, including two deliberately multi-component bouquet examples. Every physical cut check passes. These are deterministic finite controls, not a Lean replay of the general graph argument or of Feder–Motwani–Subi.

As a diagnostic, a separate [seeded search](Pass316PairDiagnostic.js) ([receipt](Pass316PairDiagnostic.json)) of 23,563 square-free four-port fixtures through order 22 with a 3-connected apex augmentation found no example with two different feasible length-rigid pairings. The proof above does **not** rely on this stronger observed pattern, nor on any assumption that a double-crossed shore provides an adjustable paired system. Rather, choosing a safe feasible split followed by central-edge weighting bypasses that unresolved question altogether.

The remaining step is no longer an ambiguity about the four-port crossing itself: it is an **absolute-length scale and coverage theorem** for these marked cycles/returns or a different actual-minimum transfer. In particular neither a uniform cap on the odd cores nor a guaranteed position of a dyadic in the independently adjustable physical interval has been established. The arbitrary-degree repetition cost, unrestricted minimum with a genuine defect, and large-host coverage remain open. Prior large minimum-cardinality cubic qualifying-core theorem (Pass 259) remains separate.

Collaborator heads at start: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/commit/69297e84f5cc786c83a8a959975ac6d35f89bef2), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No new collaborator claim inferred. No unrestricted proof or counterexample.
