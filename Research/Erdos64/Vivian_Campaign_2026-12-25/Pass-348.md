# Pass 348 — Low-path core, exact separated exits, and elimination of a two-contact-only gap

28 December 2026 UTC. **Written geometric transfer, with independent controls.** The large hidden gap from Pass 346 cannot just be a collection of ordinary remote two-contact slots offering weak intervals. In a true full body, the union of all low terminal paths forms an induced core. Every outside component must have mutually distant contacts, at distances at least the FULL gap, not a reduced gap divided by the number of atoms. For a wide enough gap every terminal route within the core remains low. If all outside components have two contacts and the corresponding physical slots offer weak intervals, Mabel's connected exterior theorem then gives an explicit contradiction, with no bound on logical order or positive proportional slope. The remaining alternatives are a large genuinely multi-contact physical region or an ordinary private slot failing the weak interval test. The unrestricted ceiling is still open.

## 1. A low-path union has a short simultaneous pair of flanks

Let X be any finite simple graph with distinct terminals s,t and a gap certificate

    some terminal length <= L, some >= H,
    no terminal length in (L,H), H>=L+2, G=H-L.

Here "length" always counts real edges of a simple path, with no virtual marker. Let S be the **union of the vertices and edges of all simple s-to-t paths of length <=L**. Initially S is a subgraph, not assumed induced. In particular S is connected and covers s,t.

For any distinct x,y in S, there are two vertex-disjoint paths wholly within S joining s,t to x,y in some order, with total length <=L. A trivial path is permitted at a coincident source and target. This strengthens the naive bound 2L.

To prove it choose low paths P,Q through x,y respectively. If one contains both, take its two outside flanks, of combined length <=L. If a target equals a source, take that trivial flank and use the appropriate end portion of a low path to the other target. Otherwise x is not on Q and y is not on P. Use the vertex-capacitated min-cost flow on P union Q: both s,t supply one unit, both x,y demand one, each vertex has capacity one, and each traversed edge has cost one. A fractional flow sends half a unit along each of the two flanks of P into x and each of the two flanks of Q into y. Every intermediate vertex is traversed at most once on each path, so its total fractional load is at most one. The sources and destinations have unit load; in particular neither target is internal to the other path by the case assumption. Model vertex capacities by splitting every vertex, with integral capacity one and zero-cost split arcs; use both edge directions at unit cost, a common source and sink, and integral capacity-one supply and demand arcs. The integral min-cost flow theorem gives a two-unit integer flow of cost at most

    (|P|+|Q|)/2 <= L.

Discard cycles, if any. Its two paths are vertex-disjoint by the split capacities and use each source and target once. This proves the claim without any assumption about orientability of the two low paths. No new graph edge from this flow is used in a cycle length test.

Consequently any real simple x-y ear E with open interior outside S extends to an actual simple s-t path, by those two flanks, at cost no greater than L+|E|. The flanks can share no interior of E by construction.

## 2. Exact separation: each remote port costs the full gap

Suppose an edge xy of X has both vertices in S but is not in the union defining S. The preceding flank pair plus that edge gives a simple terminal path of length <=L+1<H. It must be low and would include xy, contradiction. Thus S is **the induced graph X[V(S)]**.

Let Y be any connected component of X−V(S), with contact set T_Y=N_X(Y)∩V(S). If an ear between two distinct contacts x,y with nonempty open interior in Y has length <G, it extends to a real terminal path of length <H. That path must be low, contradicting the presence of an outside vertex. Therefore every such ear has length at least G. Equivalently, in the graph K_Y on Y and its contacts keeping all edges involving Y, but omitting all edges between contacts,

    dist_(K_Y)(x,y) >= G       (distinct x,y in T_Y).       (1)

Indeed break any contact-to-contact route at successive distinct contact visits. Each first such segment is an ear. Every pair of distinct contacts can be joined through Y, since Y is connected and both have a neighbor there.

If X is 2-connected, every nonempty outside component has at least two distinct contacts (otherwise its unique contact is a cutvertex; zero contacts is impossible). Put rho=floor((G−1)/2). In K_Y the closed balls of radius rho about all its contacts are pairwise disjoint by (1). Each ball contains at least rho sites of Y, by taking the beginning of a shortest route to a different contact. That beginning contains no other contact. Hence

    |Y| >= rho |T_Y|,     sum_Y |Y| >= rho sum_Y |T_Y|.     (2)

The latter sum counts outside **component-contact incidences** even when the same physical contact belongs to more than one component; all charged interior sites remain distinct. At G huge this is a physical packing bound across all exits, not merely a diameter bound for one giant slot. It provides no upper bound on |Y|.

The core itself has diameter at most L: for each v in S, distances in S satisfy d(s,v)+d(v,t)<=L by a low witness. For any two vertices, the cheaper of the paths through s and through t is of length at most L.

## 3. When the gap is wide, EVERY terminal path inside the core is low

We give an explicit version of the [first-passage argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/metric_exterior.md#a-bounded-first-passage) using the low witnesses rather than the full diameter.

In any ambient graph containing a high simple terminal path, choose a shortest one of length n>=H (and thus shortest of length >L). Write it as v_0,...,v_n. On its indices put

    phi(i)=max(0,min(i,n−i)−(L−1)).

For any simple excursion of length c between v_i and v_j, i<j, internally avoiding this path, the difference of the endpoint potentials is at most c. If c>=j−i this is immediate. If c<j−i, replacing the old arc shortens the qualifying path and gives a simple terminal path of length <=L. Thus i+n−j+c<=L, both endpoints have potential zero (c>=1), and the same inequality holds.

For any low witness through v_i, split it at successive visits to the high path. The potential changes from zero at s to phi(i) and back to zero at t, and each change is bounded by the length of the corresponding excursion (or path edge). Therefore 2phi(i)<=L, and

    v_i in S => min(i,n−i) <= L−1+floor(L/2).              (3)

This exhibits a long open middle of the shortest high path completely outside S whenever n>3L−1. To apply the same proof **inside S**, assume there is any high path in S and pick its shortest qualifying one there. Every low witness for every site of S lies wholly in S by definition; hence (3) holds for its midpoint, yielding

    n <= 2(L−1+floor(L/2))+1 <= 3L−1.

Thus if H>3L−1, every simple s-t path entirely in S has length <=L.

Also in this regime every simple cycle of S has length at most 2L. To see this, add the edge st for connectivity if not already present. When |S|>=3 this completion is 2-connected: deleting an internal vertex leaves every surviving vertex linked to s or t by a surviving portion of its low witness, and the edge st connects those two; deleting s or t leaves all sites linked to the other by low witnesses. A cycle using the added edge has length <=L+1. For a cycle not using that artificial edge, use two vertex-disjoint flanks from s,t to different cycle sites, trimmed at their first hits. These follow from 2-connectivity via the two-fan or set Menger argument, with trivial flanks if a terminal lies on the cycle. Neither flank can use the added st since the two paths have distinct sources and are disjoint. The longer of the two intervening cycle arcs produces a real s-t path in S of length at least half its cycle length. The cycle bound follows. If |S|=2 there is no simple cycle, so the assertion is vacuous.

The standard induced-cycle flip argument now implies that between any fixed distinct sites of S the consecutive gaps in the simple path-length menu are at most 2L−2 (when there is only one path length no gap is present). Each arc switch on an induced cycle changes the integer length by at most its cycle length minus two. This use of the artificial st was only for connectivity in the cycle bound; it never appears in a tested path or cycle sum.

## 4. A two-contact-only remote exterior cannot accommodate a wide gap with weak intervals

Now specialize X to an actual 2-connected ordinary full body of order strictly below the one-defect minimum N, dyadic-free, with min degree three except possibly the two bivalent terminals. Keep the same real low-path core S. Assume every outside component Y has exactly two contacts x,y and its complete true through menu from x to y offers a positive integral interval [l_Y,u_Y] with u_Y>=2l_Y+1. By (1) l_Y>=G, hence its chosen width is at least G+1.

These are legitimate ordinary private two-contact slots. The graph of each Y with its two poles (and no core edge) has 2-connected completion by xy: deleting any internal site leaves each resulting portion connected to at least one pole by 2-connectivity of X, and both poles are joined by the added edge. Deleting a pole leaves the connected Y attached to the other. The degrees of its poles in the piece are at most two; if one were >=3, the piece would already be a smaller one-defect witness when the other has degree>=2, or after pruning that single leaf when its degree is one. The nonbridge blocks are all on the chain between the real poles, by the completion property. For each nonbridge block all internal non-pole degrees remain full, and both block ends have degree two by the same one-defect comparison. Thus the pieces are genuine series of ordinary full blocks and real joins/leads, exactly the physical kind required for the private-slot interpretation. The asserted interval availability is a separate hypothesis, not proved merely by these comparisons.

Compress each whole exterior component to a single selected link between its two contacts, retaining S unit and unchanged. The result G_0 is simple under the interval hypotheses. Two different components with the same two contact sites would give a simple physical cycle whose independent interval sum has upper endpoint >= twice its lower endpoint, forcing a dyadic. A component between sites adjacent in S would give the same obstruction upon adding that one real edge (upper endpoint >=2(l_Y+1)). Each such independent cycle has lower length at least three. Therefore no duplicate link and no link coincides with a unit core edge.

G_0 is 2-connected: deleting an anchor in X leaves every pair of surviving anchors connected, and compressing the outside portions of such paths supplies a connection in G_0 avoiding the anchor. If S has only two sites, its direct unit edge and any exterior component would already give the preceding interval contradiction. Otherwise |G_0|>=3. Every nonterminal anchor in S has at least two unit incidences along a low path, and a full original star if it has no outside incident edge. If there is an outside incidence, at least one selected link is added there. Both terminals can be bivalent, and all other vertices have degree at least three. Simple circuits in G_0 lift to actual simple physical circuits with the independently chosen slot prices, since exterior interiors are mutually disjoint. The connected unit subgraph S is dyadic-free and strictly below N. Thus all hypotheses of [Mabel's connected exterior theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/connected_exterior.md) hold, without an extra three-edge-cut hypothesis or any numerical constant from the general disconnected theorem.

Suppose G>=3L−1. Then H=L+G>3L−1, so all the conclusions of Section 3 apply. The exterior is nonempty, because otherwise the high path would lie in S. The minimum link width W satisfies W>=G+1>=3L. The shortest return distances between the ends of the links within S are all <=L by Section 2. Mabel's two alternatives say either W<3 times their maximum shortest distance, contradicted by W>=3L; or at least one link has consecutive return lengths differing by at least its width plus two, contradicted by the bound 2L−2 from Section 3. Hence

    **if all remote components have two contacts and weak intervals,
       G <= 3L−2.**                                      (4)

In the special case of just one exterior component, we can improve this to G<=2L−1. If instead H>3L−1, the return gaps are at most 2L−2<W+2. For a single link the occupied dyadic band cannot change along the whole sorted return spectrum. The singleton calculation of the same cited theorem then gives b<=2d−a−3<=2d−4, contrary to its site-deficit estimate b>=2d−2. That singleton step needs no extra inequality W>=3d. Therefore H<=3L−1, giving the strengthened bound. Both constants are finite and neither bounds the physical sizes of the remote pieces.

## 5. Consequence for Pass 346 and the unrestricted target

With the notation of [Pass 346](Pass-346.md) and [Pass 347](Pass-347.md), a hidden second full slot f has L_f=2r−a−1−c_f<=2K−4, H_f=P+r+1−c_f, and gap G=W+2. Select one actual body from its flattened series using the gap transfer of Pass 347. The resulting gap at this first body has the same G, low cutoff L<=L_f, and retains strict order below N. There is no need to travel farther down the skeleton decomposition to state the new restriction.

If G>=3L_f−1 (in particular when W+2>=3(2K−4)−1), Section 4 rules out a low core with only ordinary weak-interval two-contact exterior pieces. In a surviving body there must be at least one of the following:

* a connected remote component with at least THREE distinct core contacts, mutually separated by at least G in its exterior metric and with at least floor((G−1)/2) actual private sites per contact by (2);
* a genuine ordinary two-contact private series slot, with EVERY actual through price at least G, having no available weak interval u>=2l+1.

This is independent of all logical order caps, the slope of a weak interval, and the number of hidden large maxima. It is a more physical alternative than Pass 347, whose bound pins a high-minimum cycle switch to a shallow descendant. The multi-contact case is not a disguised two-contact descendant, and neither the existence of a weak interval in every ordinary slot nor a general treatment of separated three-contact regions follows from the current proof. These are the targeted outstanding cases. No ceiling on N or solution to #64 is claimed.

## 6. Finite checks

[Control](Pass348Control.js), [receipt](Pass348Control.json). The independent abstraction enumerates all simple terminal paths through the labelled small graphs and deterministic larger/synthetic long tripod examples. It checks the stronger linkages by explicitly searching two disjoint flank paths, not by trusting the flow proof. Across 1,521 connected-terminal graphs, 3,936 low thresholds and 48,943 contact pairs passed. For 249 actual gaps it checked 1,324 induced-core edge incidences, 345 remote contact-pair distances, 248 component ball packings, 704 central-strip tests and 166 closed-core tests; 163 large-gap cases were included. These are arbitrary graphs for the geometric statements and not asserted to satisfy ordinary full-degree/dyadic-free minimality or weak interval hypotheses. Section 4 uses the separate written and computer-assisted comparison dependencies and is not newly Lean-certified.

Collaborator heads at the start of this pass: Mabel [c488729](https://github.com/EvanDashRust/Conjecture-Killers/commit/c488729e14e5ebc3e5144483946b4e514b298878), Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No external scripts executed.

**Unrestricted ceiling open.**
