# Long disjoint approaches can be made genuinely distant by a bounded vertex cut

31 December 2026 UTC. Purely logical geometry. This lemma distinguishes the cost of simultaneous approaches from the distance of a single endpoint. It does not assume a bound on degree or volume.

## Statement

Let G be a finite simple graph whose simple paths all have at most L edges. Let P be one simple path, and let \(S_1,\ldots,S_m\) be pairwise vertex-disjoint paths from distinct sites of P to assigned targets \(u_i\), meeting P only at their starts. Trivial paths are allowed. Require that no individual \(S_i\) admits a shorter path **from the same start to the same target**, still meeting P only at its start and still avoiding all the other \(S_j\). This holds, for example, under minimization of the sum of lengths subject to the indicated conditions. One can also minimize allowing the chosen endpoint of an assigned edge to be either one, retaining disjointness.

For any positive integer d there is a vertex set Z and an exceptional list of indices, both of size bounded just in terms of \(1+L/d\), such that every other \(S_i\) misses Z and
\[
                 \operatorname{dist}_{G-Z}(u_i,P-Z)
                                      \ge |E(S_i)|-d .           \tag{1}
\]
In particular with \(L=O(M)\) and \(d=\lceil\epsilon M\rceil\) for fixed \(\epsilon>0\), all but boundedly many stems longer than \(3d\) have their targets at distance above \(2d\) from the surviving base after a bounded number of site deletions. No long exceptional stem needs to be removed in full from G.

## 1. Two packing facts

The number of vertex-disjoint P-ears of length at least d is bounded in terms of \(1+L/d\). Indeed in a family with disjoint closed P spans, installing them all on P gives at most \(L/d\) uses. Stab all spans at a minimum number of sites, at most this many by interval greed. Among the spans crossing one stabbing point, at most one can have a tip right there. The other ears join disjoint left and right subpaths. For two disjoint paths, a family of disjoint connecting paths of length at least d, internally off the two, has size at most \((L/d)^2\). In fact a monotone sublist from the two orders gives a single simple zigzag path through at least the square root of the number of records. The two facts will also be used for subfamilies in which a tip on a specified path must be in a prescribed subset of its sites.

## 2. Controlling contact with a different stem

Put \(Q=P\cup\bigcup S_i\). Call the sites of \(S_i\) at depth at least d from its starting site along \(S_i\) deep; its other sites, including its root on P, are shallow. In this section a connector between sites of Q means an edge or a simple path with open interior off Q.

First consider the graph consisting of \(G-V(Q)\) and one separate terminal \(v_i\) for each stem having deep sites. Join a terminal to every outside vertex with an edge to a deep site of its stem, and join two distinct terminals if their stems have adjacent deep sites. A collection of vertex-disjoint paths joining different terminals and with no internal terminal gives as many disjoint P-ears of length at least d. For each choose actual deep contacts and prepend the two stem prefixes. By §1 its size is bounded. [Gallai's A-path theorem](https://arxiv.org/pdf/2009.12230v2#page=1) therefore gives a bounded vertex cut for all such terminal-to-terminal paths. Drop from consideration the boundedly many indices whose terminals are in the cut, and put in Z the actual vertices of this cut outside Q. No surviving distinct deep terminals are adjacent, and each surviving component outside Q touches the deep sites of at most one surviving stem.

On the remaining indices make a simple graph: join i,j if a connector in \(G-Z\) runs from a deep site of one to a shallow site of the other. A matching gives disjoint P-ears of length at least d. Indeed each open connector is in a component belonging to only its own **deep** stem, or is a direct edge, and each stem prefix is used at most once. The shallow site can itself be the other root. Thus by §1 the endpoints of a maximal matching form a bounded cover. Add these indices to the dropped list. There is now no connector in \(G-Z\) from a deep site of one remaining stem to any site of another remaining stem.

## 3. The exceptional stems as additional target paths

It is necessary to handle returns to a dropped stem as well. Keep the graph outside Q after the actual cut. Use one source vertex \(v_i\) per remaining stem with deep sites, representing all its deep contacts as in §2. As sinks use all sites of P **except roots of the remaining stems**, together with all sites of the dropped stems outside P. Keep the connector incidences at the sources and sinks, including direct source-to-sink edges. Only disjoint paths internally outside Q are needed, so sources and sinks may be forbidden internally.

By vertex Menger the size of a minimum cut is bounded. Indeed disjoint source-to-sink paths ending on P give disjoint long P-ears after adjoining their source prefixes. Their ends cannot be any used root. Those ending on any one dropped stem outside P give disjoint long connections between P and that fixed stem minus its root. The two paths are disjoint, and §1 applies. There are only boundedly many dropped stems. This proves the claimed bound on the rank and hence on the cut. The cut can include source or sink vertices; drop indices corresponding to cut sources and place the other cut sites in Z. This does not require another iteration: prior to this last cut no remaining deep site could connect directly or by an open connector to a **different** then-remaining stem, including any subsequently dropped source. The newly removed sink sites lie outside all surviving stems.

## 4. Distance

Take any remaining \(S_i\) of at least d edges, and a simple path in \(G-Z\) from its terminal \(u_i\) to \(P-Z\), stopped on first reaching P. As long as its contacts with Q are deep sites of \(S_i\), the next such contact must again lie on \(S_i\), by §§2–3. Thus it reaches a first shallow site of \(S_i\), at depth \(j<d\). The path up to this site misses all other stems and the prefix of \(S_i\) strictly before that site, and contains no other P site. Reversing it and prepending that prefix gives an admissible replacement of \(S_i\). Hence it has length at least \(|E(S_i)|-j\), proving (1). Index deletions in the proof have only exempted those indices from the conclusion. The actual graph in (1) has lost just the indicated bounded set of vertices.
