# Pass 249 — forced small cyclic shores in large cubic minimal cores

27 December 2026 UTC. Unrestricted Erdős–Gyárfás remains open. This is a written adaptation of the reservoir and residual-flow machinery in RA fangtang's [24 December preprint](https://hexagonmath.org/2612.07229v1), not an independently replayed Lean result. It replaces the depth-20 acyclic-ball hypothesis from Pass 248 with a physical small-cut obstruction. The new proof below is conditional on the cited reservoir/expansion/assembly lemmas; all new combinatorial steps are spelled out. It is asymptotic in the order of a minimal core, not an order bound on arbitrary finite counterexamples.

## 1. Result

Let H be a finite simple cubic graph, and J=H[W] a minimum-cardinality nonempty truncated-degree core in the sense of Fangtang §3:
$$
 b(W) = \sum_{v\in W}(3-d_J(v))\le f(n),\quad f(s)=s/(100\log_2(2s)),\quad n=|W|.
$$
Every nonempty proper S⊊W has b(S)>f(|S|). All vertex degrees in J are at least two. A vertex is *full* when d_J(v)=3; it has no neighbors in H outside W.

**Theorem (asymptotic small-shore supply).** In any dyadic-free such J with sufficiently large n, all but o(n) vertices belong to a connected induced subgraph of H which is contained in W, consists entirely of full vertices, contains a cycle, has at most **5,354 vertices**, and has actual H edge boundary at most **four**. The estimate is uniform over the class. It is important that these are physical induced shores, not abstract paths in an arithmetic menu.

Consequently:
* In a connected cyclically five-edge-connected cubic host, any sufficiently large minimal core contains a dyadic cycle. A cubic connected host with such edge connectivity has no small cyclic shore of cut ≤4 when its complement is large: a forest on k vertices and c components has boundary k+2c, so cannot be large with boundary ≤4.
* If H is cyclically four-edge-connected and n is sufficiently large, all but o(n) of the minimal core is partitioned into pairwise disjoint maximal physical cyclic four-poles, each with at most 5,354 vertices. Each has minimum internal degree two and **exactly four distinct degree-two ports**. No claim that their arbitrary interconnection is already excluded.
* More generally, in a 3-edge-connected cubic H, the maximal cyclic three-shores of full vertices are disjoint and individually have at most 3,876 vertices. Either their union has positive density along a subsequence or, when their union is o(n), almost every core vertex is partitioned into disjoint four-shores disjoint from those three-shores.
* A positive constant density of bounded connected shores implies a linear packing of them by bounded degree, but the cyclic-four-connected case gives directly a near-spanning disjoint partition, rather than only a packing.

For the first bullet, a useful sufficient host-level hypothesis is that every nonempty S of size at most |H|/2 has edge boundary > f(|S|). Then each minimal core has more than half the host vertices, so cyclically five-edge-connected cubic graphs with this expansion property satisfy the conjecture for all sufficiently large orders. Uniform edge expansion ≥1/100 meets the strict comparison for s>1, and cubic degree handles s=1. Without a hypothesis controlling the core size, a large host may have a much smaller qualifying core. Neither large host order alone nor cyclic connectivity alone has been proved sufficient here.

## 2. A cheaper small-set pruning: vertex cut four

Use Fangtang's notation L=ceil(log2 n), M=L^3, D=L^5, α, ν, H_0 (called H in the source), B,t and the reservoir/preprocessing lemmas of §§4,7. Let Q be an arbitrary exclusion of size ≤L^130. Start at J-Q. For any S with s0=16,384 ≤ |S| ≤ M and external vertex neighborhood A of size ≤4 in the current graph, enlarge S by all x∈A having at least two neighbors in S. Call the enlarged set S'. Every unadded x contributes exactly one departing edge from S, and every added x has at most one edge not returning to S. Hence the edge boundary of S' is at most four. Delete S' and repeat. The removed sets S_i are disjoint, with s0≤|S_i|≤M+4; all are proper subsets of W for sufficiently large n. The final surviving graph R is induced, and any set in it with size in [s0,M] has external vertex neighborhood >4 (otherwise the iteration could continue).

For q=|Q|, m deleted sets and b=b(W), sum their original core deficits:
$$
 \sum_i b(S_i)\le b+3q+8m.
$$
Indeed the deficit contribution at original vertices is ≤b, edges to Q cost ≤3q, and each edge counted in any successive cut costs at most twice across all original deficits. Each successive cut costs ≤4. By minimality, T=∑ f(|S_i|)≤b+3q+8m, while m≤T/f(s0). As f(s0)=16384/1500>8 and f(s0)/(f(s0)-8)<4,
$$
 |W\setminus R|\le q+400\log_2(2(M+4))(b+3q)=o(n).
$$
This holds uniformly for q≤L^130, since b≤n/(100 log2(2n)). Unlike pruning all small cuts, this only deletes sets above a fixed size. It does not presuppose the desired small-shore conclusion.

## 3. Five exits from a physical induced two-edge path: new residual bound

Fix the source reservoir setup (Fang §§7–8), with used thin vertices X, five unused distinct target reservoirs, P0=X∪all reservoirs, E0=E(P0), Q=W\V(E0). As in the source, |Q|≤L^130. Apply §2 to get R⊆E0. Let a,b,c be an induced path in R, with all three centers full, and all their neighbors in R. Its five external edge incidences are two at a, one at b, two at c. Distinct incidences can end at the same ordinary vertex, which is deliberately permitted.

Change the five source seed gates in Fang §8 to one gate per external edge of the center path. Its capacity-one incoming edge starts at the supersource s, and its outgoing edge to the in-node of the recorded neighbor represents just that center edge. The ordinary vertices are as in the source but remove only the three centers, not auxiliary seeds. Ordinary vertex split capacities, five distinct reservoir gates, sink, and all high-capacity graph/gate edges are as in the source. Ordinary directed edge arcs have capacity six, so a flow of value j<5 leaves every such forward arc available; it can be decomposed into j vertex-disjoint ordinary paths with distinct source and target gates. The residual graph charges one for a forward edge, zero for a reverse edge.

Unlike the source, forward search starts at s and can visit all source gates, including reversing into used gates. Disallow target gates and the sink while growing forward. Denote F(c0) the ordinary vertices whose out-nodes are reachable at forward cost ≤c0. Every unused source gate is reachable at cost one.

**Super-source boundary lemma.** Let A consist of the three centers and a set of ordinary vertices in F(c0), c0≥1. Work in any induced auxiliary R' containing A and avoiding X and the reservoirs. At most j of the vertices in N_{R'}(A) fail to belong to F(c0+2).

To see this, every neighbor of an ordinary vertex in A has a reachable in-node at cost ≤c0+1. The same holds if it is the endpoint of an unused center exit. Call such neighbors accessible. An inaccessible neighbor must be an endpoint of a used center exit, and is the **first ordinary vertex** of its associated flow path. An accessible unused ordinary vertex reaches its out-node in another unit. On each used flow path, if there are accessible neighbors, take the last of them in path order. Reversing the flow from that in-node reaches the out-nodes of every earlier ordinary vertex on the path at zero extra cost. All inaccessible neighbors on that path, if any, are its first ordinary vertex, so are covered too except possibly when it is the last accessible vertex itself. If the flow path has no accessible neighbor, its first ordinary vertex is the only possible inaccessible neighbor. Thus only one exception per used path. Reversals need not stay in R'; every residual step used here is in the full ordinary/gate network. If multiple center incidences end at the same vertex, each used gate still starts a unique used path, by ordinary vertex capacity. The conclusion counts vertices, not incidences.

This is the point that eliminates the five large disjoint binary seed trees: a failed augmentation will force a genuine small cyclic shore instead.

## 4. A failed local growth round produces a physical small cyclic shore

A middle vertex b is clean if its J-distance to (W\R)∪{v:d_J(v)<3} is >s0+1. The number of unclean choices is at most
$$
 C(s_0+1)(|W\setminus R|+b(W)),\qquad C(r)=3\cdot2^r-2.
$$
This uses only the cubic ball bound, and is o(n) uniformly, albeit with an enormous fixed factor. In a dyadic-free graph not all three neighbors of b can be mutually adjacent (the resulting K4 has a 4-cycle). Choose nonadjacent neighbors a,c; all three centers and their exits are in R and full.

Suppose j<5 paths have been constructed. Begin A0={a,b,c}. For r≥0 let
$$
 A_{r+1}=A_r\cup\big(N_R(A_r)\cap F(2r+3)\big)
$$
until |A_r|≥s0. All A_r are connected and consist of the centers and reachable ordinary vertices. If a round stalls at size <s0, the lemma gives |N_R(A_r)|≤j≤4. The radius bound for a connected set containing b, together with cleanliness, makes A_r and its entire external neighborhood in H full and in R. In particular N_R(A_r)=N_H(A_r), with no missing ambient edge. Enlarge A_r by each external vertex with at least two neighbors in it as in §2. The resulting connected induced shore S is full and has physical edge boundary ≤4. Since |S|≥3, S cannot be a forest: a connected cubic-host tree on |S| vertices has |S|+2≥5 outgoing edges. Also |S|≤s0+4<n. As S is full, b(S)=|δ_H(S)|≤4. Minimality implies f(|S|)<4. The monotone f satisfies f(5354)<4<f(5355), proving |S|≤5354.

Thus if b belongs to no such shore the first phase cannot stall. In at most s0 rounds we reach size ≥s0 with bounded residual cost. The same recurrence in R until size >M then increases by ≥1 each round by §2 and the boundary lemma. At most M additional rounds suffice. In E0, the source expansion lemma (§4) gives size >n/2 after another H_0+1 rounds, since |N(Y)|≥ν|Y| for the relevant Y, νM/2>87 in the source scales and we lose at most four ordinary boundary vertices; centers already in the accumulated set are not counted as losses. For a subset Y of the current reached set, N(Y) outside that set is in its external boundary. The large forward set includes only three centers which are not ordinary.

Backward growth from any unused target gate is exactly Fang §8.1(ii), §8.2, with the exclusions reduced from X plus 83 center/seed vertices to X plus three centers. That growth also exceeds n/2 in H_0+1 rounds. The forward set is in E0 and disjoint from all reservoirs; the backward set excludes centers and source gates in its ordinary part. Thus the intersection contains an ordinary vertex, and the source's in/out concatenation yields a residual s-to-sink walk and hence path. No restriction on which unused source gate begins the augmentation is needed. Five augmentations give five disjoint physical stems from the selected center incidences to the five distinct reservoirs, with total length bounded by O(s0+M+H_0)=O(L^3). To verify resource accounting, each augmentation costs at most
$$
 1+2(s_0+M+H_0+2)+2(H_0+1)+2
$$
forward arcs; remove circulations after augmenting. The capacity-one source, ordinary and target gates ensure the paths are unit integral disjoint ordinary paths after decomposition. The recorded gate edge reinstates its center. Thus the two a-stems and two c-stems share only their centers, and the b-stem is disjoint from the other stem interiors.

Join one a-stem and one c-stem via their reservoirs exactly as in Fang §9.1, closing a cycle through consecutive a,b,c, and leaving the other three stems free. The cycle and three free stems have total length ≤D for all sufficiently large L as in the source (O(L^3) versus L^5); the occupied thin set is ≤3D+100. The cycle is simple and length ≥3; no girth lower bound is needed for the following step.

## 5. Global counting and exact length

Let U be the set of core vertices not in any full, connected, cyclic shore with boundary ≤4 and order ≤5354. Suppose
$$
 |U|> C(s_0+1)\big[b+L^{130}+400\log_2(2(M+4))(b+3L^{130})\big].
$$
At every one of the L^20 piece construction stages of Fang §9, the protected set Q has size ≤L^130. The bound from §2 implies that U contains a clean b for that stage, regardless of which thin vertices and reservoirs are excluded. §4 supplies the next piece. Thus we obtain L^20 disjoint pieces of cycle length in [3,D] instead of [487,D]. The source §9.2 equal-length pair uses arc lengths ℓ−2 versus 2 and 1 versus ℓ−1, giving a +2 switch for any ℓ≥3. Because each piece has three distinct consecutive centers and disjoint free stems, all of the actual physical paths and contacts remain valid. Pigeonhole gives at least 600D equal-length pieces; §9 uses them in three disjoint routes of 100D pairs, auxiliary reservoirs to pad base lengths, and the three-route parity argument. The remainder of the source proof is therefore unchanged, giving every even length in [2D^3,4D^3], in particular a power of two.

In a dyadic-free J the displayed strict inequality for |U| is impossible. Divide its right side by n and use b≤n/(100 log2(2n)), log(M+4)=O(log L), and L^130=o(n). The result tends to zero since C(s0+1) is a fixed constant. This proves the uniform assertion. The enormous clean-radius constant is not a practical order cutoff.

## 6. Uncrossing: actual disjoint four-pole modules

Now suppose H connected and cyclically 4-edge-connected. It is 3-edge-connected: a bridge or a two-cut cannot have an acyclic nonempty cubic shore, by the forest boundary identity. Assume n>10,708. Every eligible small shore of §1 has boundary exactly four. If two maximal such shores A,B overlap but neither contains the other, write X=A∩B, Y=A\B, Z=B\A and T=V(H)\(A∪B). All parts are nonempty since both shores have ≤5354 vertices and n>10708. Write d(S)=|δ_H(S)|. The standard identity
$$
 d(A)+d(B)=d(X)+d(T)+2e(Y,Z)=d(Y)+d(Z)+2e(X,T)
$$
is a direct count of crossing edges. If d(T)≤4, A∪B is connected, cyclic, full, and proper in W; then minimality implies its size ≤5354, so it contradicts maximality. If d(T)>4, since d(X)≥3 the identity forces d(T)=5,d(X)=3,e(Y,Z)=0. In a cyclically 4-edge-connected cubic host, a three-cut with a small shore has that shore a single vertex: if it were cyclic, cyclic connectivity would fail because its large complement could not be a forest, while a forest with boundary three must be one vertex. Hence X={v}. Both A and B are connected, so e(X,Y),e(X,Z)≥1; at least one equals1. If, say, e(X,Y)=1, then d(Y)=d(A)−d(X)+2e(X,Y)=3, and Y too must be a singleton. But then A has two vertices and contains no cycle. Contradiction. Therefore distinct maximal shores are disjoint. Every small shore is contained in one of these maximal shores, so §5 proves that their union covers n−o(n) vertices. In any such cyclic four-shore an internal leaf could be deleted without destroying connectedness or its cycle and would reduce the edge boundary to three, impossible by cyclic connectivity. Its internal degree is therefore ≥2 and the four missing edges correspond to four distinct degree-two vertices.

For a merely 3-edge-connected host, the same uncrossing identity makes any two overlapping incomparable *three*-shores impossible: all four part cuts would equal3 and both diagonal edge sets be empty. Opposite corner-edge counts in the resulting four-part cyclic pattern are equal; d(A) would be even. Thus maximal cyclic full three-shores are disjoint. Minimality gives f(s)<3, or s≤3,876. Let V3 be their union. If two maximal four-shores disjoint from V3 overlap, the previous calculation either merges them (their union is disjoint from V3) or produces a cut-three X and a cut-three wing Y or Z. These are full and small, and connected because two components would require ≥6 boundary edges. If they are cyclic they are part of V3; otherwise each is a singleton. That again implies one alleged cyclic shore has just two vertices. Consequently the maximal four-shores disjoint from V3 are disjoint. All other four-shores touch V3 and therefore lie within distance 5,353 of V3. If |V3|=o(n), their union is o(n) by bounded degree, giving the claimed near-spanning disjoint four-shore cover. If instead |V3|≥εn along a subsequence, the disjoint maximal three-shores already supply ≥εn/3876 of them.

## 7. Verification and the remaining frontier

The companion deterministic script `SmallShoreResidual249.js` generates 600 connected simple cubic fixtures; tests the residual boundary lemma over 2,993 partial flows, 53,874 reachable sets and 403,848 external-neighbor occurrences; 75 fixtures have repeated center-exit endpoints. It separately checks the physical boundary conversion on 18,000 sets. It enumerates the integer four-part crossing edge counts allowed by ≤4 cut capacities with the connectivity lower bound; fourteen patterns survive, none with two crossing three-cuts, and every four-cut nonmerge has the claimed smaller three-cut. These are diagnostics for the new identities, not a complete graph search or formal proof of the source.

The principal branch latest handoff f649849d0d6cad9fce92922d10e0db1ed316fd18 correctly records that finite pentagon/factor assumptions have not been supplied in arbitrary minima. This pass supplies a different actual finite material in sufficiently large cubic minimal cores: bounded cyclic 3/4-poles, nearly spanning and disjoint in the stated cases. The next step is to combine the shore packing with exact port-path replacement or local residual arithmetic, and/or prove that these bounded parts can themselves supply +2 switches. The proof has not supplied the same structure at an arbitrary finite minimum, or at high-degree vertices of a general graph. No unrestricted proof, certified counterexample, or Lean replay is claimed.
