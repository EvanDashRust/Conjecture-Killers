# Independent cycle directions beyond any fixed length

1 January 2027 UTC. Use binary cycle spaces. We count many **independent** missing directions when only short cycles are allowed. This applies at both hypothetical minima without any bound on degrees. It is a further consequence of [packing physical sections](../section_packing.md), the [radius test](../../astra63/radius_N.md) and the other written dependencies below. The switching argument is a finite pinned version of [the infinite-block gap test](../../astra63/infinite_block_gaps.md#a-sufficient-condition-and-the-geometry-of-large-gaps).

## 1. Statements

For a finite simple graph G and a fixed integer \(L\ge3\), partition its edges by chains of simple cycles of length at most L, consecutive ones having a common **edge**. Include singleton classes for edges in no such cycle. For each class C let \(b_C\) be its number of actual vertices. Let
\[
 g_L(G)=\sum_C(b_C-1)-|V(G)|+c(G),\qquad
 \tau_L(G)=\dim\mathcal C(G)-
          \dim\langle C:\ C\text{ a simple cycle of length at most }L\rangle ,
\]
where \(\mathcal C(G)\) is the binary cycle space and \(c(G)\) counts connected components. Then \(0\le g_L\le\tau_L\).

Let G be dyadic-free and 2-connected, of order n with z sites below degree three. Use [the one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N with \(1/N=0\) at infinity. For each fixed L there is \(C_L<\infty\) with
\[
                  \boxed{n\le C_L(1+z+g_L(G)+n/N).}             \tag{1}
\]
The constants are unevaluated. For the edge-minimized classes see [an effective fixed-scale coefficient](radial_rank_cutoff.md) and [a competing upper bound](radial_rank_cutoff.md#7-an-opposing-bound-with-the-same-parameter). For either hypothetical least ordinary counterexample or a one-defect minimum of order n, increasing \(C_L\) gives
\[
                     n\le C_L(1+g_L(G))\le C_L(1+\tau_L(G)).     \tag{2}
\]
The separate cutvertex case is included in §5. There is **no summation in L**. In particular for any fixed L, every simple-cycle basis at a sufficiently large minimum has linearly many cycles longer than L.

For an arbitrary root and an arbitrary shortest-path spanning tree, a non-tree inward edge at a merger of jump j has fundamental cycle of length at most \(2j\). Indeed the two directed routes from the merger through the two different first neighbors both reach its closest mandatory ancestor. Their first common vertex is at least as deep. A horizontal edge of mandatory LCA height h has fundamental cycle of length at most \(2h+1\) by the same argument. These statements use actual tree edges. Thus for every fixed integer \(K\ge2\), in either minimum,
\[
             n\le C_{2K+1}
              \left(1+\#\{\text{horizontal edges with }h>K\}
                       +\sum_{v:j(v)>K}(p_v-1)\right),           \tag{3}
\]
where \(p_v\) counts actual inward neighbors and the sum is over nonroot vertices. This counts extra inward incidences, with no replacement by the number of sites at arbitrary degree. The coefficients in (2) and (3) may be taken the same. Plain linear algebra proves the comparison with any basis. The graph argument below always uses simple physical cycles.

## 2. Moving a return without disturbing the reserved choices

Suppose a whole 2-connected graph B is one nontrivial edge class at L. Suppose W is a connected two-terminal subgraph with poles x,y, private off the two poles in B. Assume its through prices contain
\[
                                [a,a+L]_{\mathbb Z}.
\]
Assume at least one edge of B lies outside W. A simple cycle with edges of both parts uses W from x to y and uses an exterior y-to-x path meeting W only at those poles. Indeed a crossing requires two different contacts, and a simple cycle has no further visit at either. This also covers direct pole edges belonging to just one part.

In the exterior graph add a **single marker** xy, distinct from any old edge. A short cycle using both parts becomes a circuit through the marker, possibly a digon. Such a short cycle exists, since a chain of short cycles from an edge of W to an outside edge has to make a first transition. Let \(d\le L-1\) be the length of its actual exterior return, and let Q be the first power of two at least \(a+d\). Here \(a+d\ge3\) by physical simplicity. Thus \(Q<2(a+d)\).

Every exterior edge h can be reached from the marker by a chain of projected short cycles of length at most L. In fact take a chain in B from an edge of W to h. Start with its **last** member meeting W. It is mixed, since its next overlap is outside W or it already contains h. Project this member and keep the remaining cycles. The new first member shares the marker with our initial test. No projection of a wholly interior cycle is used.

Carry one circuit through the marker along the chain. Its current designated edge is on the next short cycle. To take a specified next edge on that cycle, do nothing if already present. Otherwise use the arc of the short cycle containing the desired edge between consecutive hits on the current circuit. It has distinct ends because the two circuits share an edge. Its interior misses the current circuit, and the arc cannot use the marker or the shared edge. Replace the arc of the current circuit between those ends **omitting the marker**. This leaves one simple circuit through the marker, increasing its length by at most \(L-2\), since the new arc uses at most \(L-1\) edges. A decrease is allowed. Continue with the edge needed at the next overlap, or h at the end.

On every resulting circuit replace the marker by one actual W traversal. For an exterior return of length b, all lengths in \([a+b,a+b+L]\) are genuine simple cycles. Starting at \(b=d\), the upper endpoint must stay strictly below Q. Otherwise its first crossing of Q would include Q because the increases are at most \(L-2\). Thus every h belongs to a return of length below Q. In particular **all of B lies within distance \(\max(|W|,2(a+L))\) of x**. The more general width \(L-3\) would suffice by adjacency of integer intervals.

An important limitation is the exterior condition. W may already be the entire class. In that case only its own order bound can be used.

## 3. Order of a class

Each nonsingleton class B is itself 2-connected, using its actual edges and incident vertices. This follows by adjoining its short cycles along shared edges, preserving connectivity after deleting any one vertex. Write \(b=|V(B)|\), \(z_B\) for its low sites **in B**. We claim
\[
                          b\le A_L(1+z_B+b/N).                   \tag{4}
\]
A singleton edge satisfies this with \(A_L\ge2\). For a nonsingleton apply [the physical section theorem](../section_packing.md#1-statement) to B at \(J=1,r=L\), marking every low site. Write \(C,D\) for its constants. If there is no eligible W, that theorem gives (4) at \(A_L=C\). Otherwise one W has order at most D and all its interior vertices private from B outside W. Its L independent copies on a terminal traversal each admit a [unit change](../../astra63/spare_unit.md), supplying an interval of width L at a common fixed exterior **within W**.

If B has no edge outside W, then \(b\le D\). Otherwise §2 puts B within \(R=2(D+L)\) of one of its sites. Mark x and every low site of B. When \(N>k_R\), the [radius theorem](../../astra63/radius_N.md) gives \(b\le(1+C_R)(1+z_B)\), since the required one-defect tests all hold. At \(N\le k_R\) use \(b\le k_R b/N\). Thus one may use
\[
                        A_L=\max\{2,C,D,1+C_R,k_R\}.
\]
Importantly, (4) allows B to be larger than N. Neither this step nor §2 assumes that the different classes are disjoint on their vertices.

## 4. The incidence graph and the open chains

Make a bipartite incidence graph with a center for each class and a node for each actual vertex, joining each center to its vertices. Its rank (number of edges minus order plus component count) is precisely \(g_L(G)\). The short cycles of G lie in the individual classes, whose cycle spaces have disjoint edge supports. Subtracting their total dimension \(\sum_C(|E(C)|-b_C+1)\) from \(\dim\mathcal C(G)\) gives \(g_L(G)\). This proves \(0\le g_L\le\tau_L\). A single class can itself have further cycle directions, so equality need not be assumed.

Write \(g=g_L(G), A=A_L\). We may assume \(N>12A\) in (1), as otherwise \(n\le12A n/N\). Thus \(b_C\le2A(1+z_C)\). The one-class case is done by (4). For a 2-connected G with several classes, call a vertex shared when it lies in more than one class. Remove the unshared site nodes only from the incidence graph. Its remainder I is connected of the same rank g and minimum degree at least two. Indeed a class touching the others at just one site would leave a cutvertex in G. Every center has a degree \(d_C\) in I equal to its number of shared sites. Hence I has at most \(2g-2\) nodes of degree greater than two, of total degree at most \(6g-6\).

Call a class special if \(d_C>2\) or it contains any site low in G. There are at most \(2g+2z\) special classes, since each low site belongs to at most two classes. Their summed degrees in I are at most \(6g+4z\). A vertex low in C is shared or was already low in G, so
\[
              B_*:=\sum_{C\ {\rm special}} b_C
                   \le 2A(8g+7z),\qquad
              b_C\le D_*:=\lceil6A\rceil\ \text{otherwise}.     \tag{5}
\]

Use as anchors all vertices of special classes and the actual sites of degree greater than two in I. Add up to two shared sites to have at least two such shared anchors. There are at least two shared sites by the center-degree condition. Every remaining center has degree two and every remaining shared site has degree two in I. Thus the nonspecial centers fall into ordinary serial chains between shared anchors, following the degree-two vertices until the next anchor. The chain count k is at most
\[
             k\le\big(6g+2(6g+4z+2)\big)/2=9g+4z+2.            \tag{6}
\]
Indeed the first term pays all high-degree shared sites and the second all other possible anchor incidences. A closed chain without reaching any anchor would contradict connectedness of I. A return to the **same** shared anchor would make it a cutvertex in G, since another shared anchor exists and the incidence graph is simple. Thus both ends are different.

Each chain lifts to a genuine sequence of classes. A nonspecial class has exactly two contacts with any other classes. Interiors of chains are private and all their sites have full degree in G, even at intermediate contact sites. In particular no two consecutive singleton classes occur in one chain, since their common site would have degree two. For a chain with t centers take a path through each class between its two contacts. Their concatenation is simple, with \(t-1\) different intermediate shared sites. Omit the two anchor ends. The resulting open paths are mutually vertex-disjoint in G.

### Any order

Let \(q_*\) be the number of nonspecial centers. The open paths collectively cover at least \(q_*-k\) sites, counting singleton paths. Each path is in the 2-connected G, so by [the all-order path estimate](../../astra63/all_scale_paths.md#1-the-result), with its absolute \(C_0,\delta>0\),
\[
 q_*\le2k+C_0 n\left((1+z+k)/n+1/N\right)^\delta .
\]
The extra k permits paying singletons separately. Since \(n\le B_*+D_*q_*\), (5) and (6) give (1). For example put \(w=(1+z+g)/n+1/N\). For \(w\le1\) the displayed inequalities give \(1\le (16A+18D_*+10^\delta C_0 D_*) w^{\min(1,\delta)}\). For \(w>1\) there is nothing to prove.

## 5. A direct return budget at the two minima

There is a more explicit alternative at an order-then-edge minimum in either class, or anywhere every proper subgraph is 2-degenerate. In (5) each special class then has at most \(2b_C\) edges. Use one logical edge per nonspecial chain and retain all physical edges of special classes. The resulting multigraph has at most \(2B_*+2g+2\) vertices and \(2B_*+k\) edges. Every edge lies on a simple circuit, allowing a parallel pair. For an edge in a special class just project a physical cycle through it. For a chain with distinct ends x,y and some third anchor w, join w to x avoiding y, and to y avoiding x, stopping at first hit. Neither approach can enter this chain, so their union contains an exterior return. If there are just two anchors there are at least two connecting logical edges by the degree-two incidence structure and multiple classes, giving a digon. An artificial loop or a physical double unit edge never arises.

A nonspecial nonsingleton class is an ordinary raw block with its two contacts as bivalent poles. Indeed all other sites are full and its order is at most \(D_*<N\); if one pole were full the block alone would violate the one-defect comparison. For a simple projected circuit with h logical steps count t such blocks and u actual unit edges. We have \(u\le t+h\), by the prohibition of consecutive singletons within each chain. For \(t\ge D_*\), vary a unit pair in each of \(D_*\) blocks and fill out the remaining extrema by overlapping translates. Each block's maximum exceeds twice its minimum by at least two by [the strict two-edge margin](../../astra63/detour_margin.md). Thus the summed interval of real cycle lengths has upper endpoint minus twice its lower endpoint at least
\[
                            t-h-3D_*^2 .
\]
Every choice lifts independently on this one circuit. Consequently \(t\le(1+3D_*^2)h\), also for smaller t. Use the uniform even subset of the multigraph and first decompose it into edge-disjoint simple circuits. Every nonbridge occurs with probability one half by toggling one circuit through it. Averaging pays all the ordinary blocks at once. Every open chain vertex is in one of them. This gives the explicit transfer
\[
             n\le 2B_*+2g+2 + D_*(1+3D_*^2)(2B_*+k).           \tag{7}
\]
This dependence is polynomial in the local class bound A. It does not evaluate A itself.

At a hypothetical least one-defect graph there is at most one low site and 2-connectivity holds by [minimality](../../astra63/terminal_comparison.md#exact-reduction). At an ordinary minimum 2-connectivity suffices for (1), and \(n/N\le2\) by the same comparison. If there is a cutvertex, [the two-side equality](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) gives two 2-connected one-defect minima meeting at that site. Apply (1) separately. Both g and \(\tau_L\) add, since every physical cycle belongs to one side and orders add with just one site identified. This proves (2) in all cases. One can also use (7) with the stated secondary minimization, since proper subgraphs have no minimum-degree-three core.

## 6. Crossing a higher cost by paying with other sections

Here is a variable-price strengthening of §2. Work on a logical graph with actual private slot interiors, assuming **every** choice of one genuine through price per edge on a simple circuit lifts to a simple physical cycle. This includes parallel pairs if they have that property. Let the distinguished slot g carry a true interval \([a_g,b_g]\) of width \(w=b_g-a_g\). On every other edge e let \(a_e\) be its true minimum. For nonnegative integer t write \(b_e(t)\) for the highest price reached from \(a_e\) by successive jumps in that edge's sorted menu of at most \(t+1\). Denote minimum sums by \(a(P)=\sum_{e\in P} a_e\) on tested subgraphs, using the selected lower endpoint for g.

For a circuit C through g take the following safe schedule. Initialize H with w supplied by g alone. Visit the other edges once each in an arbitrary order. At e add \(b_e(H)-a_e\) to H. At every step there is a genuine total interval of prices beginning at \(a(C)\) with the current width, because translates of the old interval by every successive price of the new term overlap or abut. Denote the best final H over the first-visit schedules by \(H(C)\). The lower bounds \(H(C)\ge w+\sum_{e\in C-\{g\}}(b_e(w)-a_e)\) and \(H(C)\ge w\) hold in particular.

There is a real arithmetic obstruction to allowing revisits for free. In zero-based coordinates, a seed \(\{0,1\}\), a second menu \(\{0,2,6\}\) and a third \(\{0,4\}\) can reach width seven by taking just 0 and 2 in the second term before using the third. The other two terms have total span five without that term. Yet revisiting it and adding 6 cannot increase the full width to eleven, because 8 and 9 are missing. The earlier reach of 4 relied on that second term's freedom. A larger independently verified interval for any circuit may always be used in place of the schedule.

Take one actual starting circuit \(C_0\) through g and the first dyadic \(Q\ge a(C_0)\). For every circuit reached using the following operations we must have
\[
                                a(C)+H(C)<Q.                      \tag{8}
\]
At a step replace one nonempty arc A missing g by a genuine path P between its two ends, with open part off C and missing all C edges. Permit this operation if
\[
                             a(P)-a(A)\le 1+H(C).                \tag{9}
\]
Indeed the new lower end is at most \(a(C)+H(C)+1\le Q\). Were the upper end at least Q the true interval on the new circuit would give Q. This is an induction over individually realizable circuits. Paying for (9) uses the *previous* circuit, so even sections that are lost on replacing A can pay for that step.

For an edge-by-edge sufficient test, if the current edge h lies on C, a simple circuit D through h allows the next designation to move to **any edge of D** whenever
\[
                    a(D-h)\le w+2+
                          {\bf1}_{h\ne g}\big(b_h(w)-a_h\big),   \tag{10}
\]
where the last term is defined as zero at g. The arc from the construction in §2 costs at most \(a(D-h)\), and the discarded nonempty arc costs at least one. This proves (9) regardless of the order of visits to C along D. In particular the directed reachability relation given by (10) propagates (8) beyond the initial scale. Every reachable \(h\ne g\) must satisfy \(a_g+w+b_h(w)<Q\). More generally use (9) directly when several independently adjustable sections are on the same old circuit. This lets a small third section pay a shortfall by the full number of affordable increments. It does not assert that every edge is reachable or that a long bypass remains usable after losing a necessary section.

### Sharpness of the constant-width rule

The simple unit bound \(L-3\) in §2 cannot in general be decreased even by one. For any power \(b\ge4\) set \(L=b+2\). Make a chain of arbitrarily many L-gons, gluing the next along one edge and keeping its opposite edge free for the next gluing. Call the initial free end edge xy. The polygon union is simple and 2-connected. Removing a last polygon from any cycle that enters it either peels off the whole polygon as that cycle or reduces the cycle length by b, replacing the private segment by the shared edge. Thus all cycle lengths are \(2+kb\) for \(k\ge1\). Every xy return off xy has length \(1+kb\).

Add a fresh b-edge x,y path with a triangle detour on each of \(b-2\) different edges. Take W to be this addition together with xy. Its price set is
\[
                          \{1\}\cup[b,2b-2].
\]
The maximum consecutive width is \(b-2=L-4\). Its internal cycles are triangles or have length in \([b+1,2b-1]\). Using an exterior return, sums with the direct edge are \(2+kb\), and all others lie strictly between two successive multiples of b above b. Thus the whole graph avoids every dyadic. Nevertheless all edges are in one short class at L, since the added path with xy is itself a cycle of length \(b+1\), and the detour triangles overlap it. Its diameter is unbounded in the number of polygons, because the disjoint intervening pairs of endpoints separate the first and last polygons. This example has deficient vertices and makes no claim about ordinary bodies or minimum counterexamples.

[Finite checks](radial_cycle_check.py) and [receipt](radial_cycle_check.txt) compare the two ranks, reconstruct each actual marker-preserving ear change, and check the incidence chains and their projection on 2-connected atlas graphs, which need not be dyadic-free. They also enumerate all simple physical cycles on the sharp examples at \(L=6,10\), test the independent interval schedules, and confirm the failure of the unsafe revisit. The analytic comparison bounds in §§3–5 remain written dependencies.
