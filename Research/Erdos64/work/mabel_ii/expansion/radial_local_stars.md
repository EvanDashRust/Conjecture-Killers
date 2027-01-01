# Ambient short-cycle classes must split stars inside every weak side

1 January 2027 UTC. The [global rank calculation](radial_rank.md) charges how many cycle directions are missing at a length cutoff. This is a local result, charging **different physical sites in any region**, even a region with many components or missing a return through a long chain of blocks. The short cycles used to define a split are allowed to leave the region. The coefficient is computable under [the fixed-scale algorithms](radial_rank_cutoff.md), but has not been evaluated.

## 1. Statement

Let G be connected, simple, dyadic-free and of order at most the ordinary minimum n. Allow \(n=\infty\). Fix an integer \(L\ge3\). Two edges of G are in the same class if joined by a chain of simple cycles of length at most L with consecutive members sharing an **edge**. Include singleton edges. Call a site split at L when its incident edges belong to more than one of these classes, and put
\[
             S_L(G)=\{v:\text{the star at v is split at L}\}.
\]
This event implies at least two classes even under the finer [local turn test](shared_turns.md#1-local-classes-and-length-bills). The converse is not needed.

For every nonempty U write \(B=\partial_G U\) for its true exterior, and z for the number of sites in U of G-degree below three. Then
\[
 \boxed{|U|\le D_L^*\bigl(|B|+z+|U\cap S_L(G)|
                                      +{\bf1}_{U=V(G)}\bigr).}     \tag{1}
\]
There is no maximum degree or secondary minimality premise. In particular every weak side at either actual minimum needs a linear number of sites in the side where the entire ambient collection of short cycles has failed to join the incident edges. This applies even if the same high site sees many different components of the side.

The split is stronger than an edge not being present in a particular choice of short cycles. At each such site take two edges in different classes. In a 2-connected graph the two occur on one simple physical cycle by joining their other ends off the site. At an ordinary cutvertex this last assertion is used only within a single true lobe. We do not require that the cycle stay inside U, that all its edges be in different classes or that the cycles for different sites be disjoint.

## 2. A shared exterior can pay for many classes at once

Use the constants \(M(J),B_k,R_i,k_i\) from [the fixed-scale proof, §§2–3](radial_rank_cutoff.md#2-computing-the-radius-input-by-induction-on-the-radius). Let N denote the least one-defect order. Set
\[
     P=B_{L-1},\quad J=LP+1,\quad H=3M(J),\quad
     D=H+H^2LP,\quad r=2(D+L),\quad t=2r+1.
\]
Mark a set A consisting of B, all low and split sites in U, and one site of G if \(U=V(G)\). We may assume \(A\ne\varnothing\), since B is nonempty for a proper U. The sites in \(U-A\) have full degree in G, all their incident edges are in one class, and each component of \(G[U-A]\) has no exit except through A. Its incident edges belong to one and the same ambient class, by connectedness. Different components need not use different classes.

Remove for now every component K of \(G[U-A]\) contained in the closed radius-r ball in G of **some** site, allowing a different center per component. All sites so removed have distance at most t to A in the graph induced by A and those removed components. Indeed each component has a neighbor in A, and the path via its chosen center to the corresponding contact costs at most \(2r\) in G. Follow a route to A up to its first hit. It cannot leave that component before hitting A. Hence
\[
                    \sum_{\rm removed}|K|\le R_t|A|
                        \qquad (N>k_t) .                          \tag{2}
\]
This is a single use of the radius theorem. Every non-A site in this test retains its full G star. In particular no sum over copies of A or over choices of centers enters the bound. For \(N\le k_t\) the order of G is already at most \(2k_t-1\).

Write V for the sites of the remaining components. We will use induced tests on subsets of \(V\cup A\), marking sites including those of A present. Each unmarked site in a test is required to retain its full G star there.

## 3. A serial slot cannot hide its advances

Consider any private two-terminal physical slot whose open sites lie in V and retain their full G stars in the slot. Use only the actual [block chains and joins](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Such slots in the proof below are either bare or have a chain of nonbridge blocks, with unit joins or identifications. The chain may have bridges including its leads. If there are two or more nonbridge blocks, the slot has a true through price at most L.

Indeed consider the joint between any consecutive blocks of the full chain, including a possible bridge as a block. This site is internal and unsplit in G. Take incident edges there from the two different blocks. They are in one ambient class, but no chain of simple cycles within the slot can connect them by edge overlaps, since each such cycle stays in a block. Consequently a chain of short cycles in G from one to the other contains a mixed cycle with edges in and outside the slot. A first step leaving the slot suffices. It crosses the slot between the two actual contacts and cannot repeat them. Its interior traversal is the desired short option. This proves in particular that every such slot has at most L nonbridge blocks. For just one block no mixed cycle is needed.

Now there is no ordinary two-terminal raw W of order greater than P and strictly below N that is private in G and has all open sites in V with full stars. Otherwise descend in its real derivation to a lowest occurrence X of order greater than P. Its immediate raw children have order at most P, and their open stars and all open stars of X are still private. Each of its slots has at most L children by the preceding argument. Thus each true maximum price is at most J, including all unit joins. By the fixed-price marked bound with the two ports and possible padding, the opened skeleton has order at most H, or is a dipole. Restoring the slots gives \(|X|\le D\) just as in [the class calculation](radial_rank_cutoff.md#4-computing-the-class-coefficient-at-the-ordinary-order-guard). By the definition of P the through prices of X contain an integer interval of width at least L.

Take an interior site of X. Every incident edge is inside X and belongs to the same ambient class C as all incident edges of the component K of V containing that site. The [one-edge marker argument](crossing_packing.md#2-one-usable-edge-of-a-short-class-suffices) puts every endpoint of a C edge outside X within distance r of the first pole of X in G. Every site of X itself is within that bound. Hence all of K is within this one ball, contrary to the choice of V. This reasoning allows X to have both poles in A and allows X minus its poles to be disconnected.

## 4. Effective summation

For any nonempty test T of §2 of order strictly below N with a nonempty mark set Z, the [same local compression](../section_packing.md#2-local-compression-after-a-packing) gives
\[
                  |T|\le C_1|Z|,\qquad C_1=3M(J)(1+2LP).
\]
Indeed pad to at least three marks if possible, and group each maximal unmarked two-neighbor side with all other sides at that pair and a possible direct edge. Because each unmarked star is full in G, the slots remain private in G. Each of their nonbridge blocks is an ordinary raw by the strict comparison in T. It has order at most P by §3, and each slot contains at most L such blocks by the same section. This gives the cap J and the bound LP on the number of open sites in a slot. The logical marked estimate and the logical 2-degeneracy comparison now give the displayed result. A test of at most three vertices is immediate.

Put \(w=|V\cup A|\). For orders possibly reaching N, partition the graph induced on \(V\cup A\) at \(s=\lfloor w/4\rfloor\) with marks A, as in [the strict transfer](radial_rank_cutoff.md#4-computing-the-class-coefficient-at-the-ordinary-order-guard). This graph has order at most \(n\le2N-1\) when finite. Every closed group has order below N. Every nonempty private group has exterior labels, or it would already be a smaller full witness. With \(C_*=2^{340000}\),
\[
         w\le C_1 C_*\bigl(w s^{-1/3}\ln(2s)
                            +|A|(w/s)^{1/6}\bigr)
\]
when s is large. The repeated exterior labels are counted on the right by that partition. At \(s\ge s_0=\max(2^{1000000},(2 C_1 C_*)^6)\) the first term is absorbed, giving \(w\le4C_1 C_*|A|\). Otherwise \(w\le4s_0\). In combination with (2), one valid choice in (1) is
\[
                D_L^*=2k_t+R_t+\max(4C_1 C_*,4s_0).
\]
The dependence on L is essential in this argument. No order-independent numerical value of a terminating search has been assumed.

## 5. Widely separated witnesses and full-star cycles

Take any fixed integer \(d\ge0\). For a nonempty U use a mandatory set Z containing B, all low sites in U, and at least one site in total. Let \(\mathcal P\) be any maximal list of split sites in U, all at G-distance greater than d from Z and from one another. There is a computable coefficient \(A_{L,d}\) such that
\[
                          |U|\le A_{L,d}(|Z|+|\mathcal P|).        \tag{3}
\]
Indeed all split sites of U are within d of \(Z\cup\mathcal P\). Use \(G[U\cup B]\) and mark its sites in that set. Any approach to a mark not retained in the graph first meets B. The radius induction in [the distance test for exceptions](radial_reserved.md#1-an-inductive-distance-test-for-exceptions) applies with exceptional set \(S_L(G)\) and \(c=D_L^*\). In its initial test off the closed marks, the true exterior is available and the tested set is proper because there is a mark. At each successive test every unmarked vertex retains its ambient star. The same proof works at any ambient order up to n by [the sparsity check](radial_rank_cutoff.md#2-computing-the-radius-input-by-induction-on-the-radius). Add twice the largest final comparison cutoff to the returned coefficient to pay for all small orders. This proves (3). In particular the marks may include additional sites forbidden by the application.

There are two literal alternatives at a split site v of full degree.

* Some edge there lies in no cycle of length at most L.
* All those edges do lie on such cycles and \(d_G(v)\ge4\). There are two simple cycles at v of length at most L intersecting **only** at v, from different classes.

For the second assertion take any two incident classes and a short cycle in each using a corresponding incident edge. If there is another common site, follow the first cycle from v to a first other common site, in a direction costing at most \(L/2\). Return by the shorter arc of the other cycle, also costing at most \(L/2\). The resulting simple short cycle joins the two classes. This is impossible, and proves even pairwise disjointness off v for one such cycle per incident class. At a local split of the finer turn relation, the same proof works using the two **turn classes** at v. Taking \(d\ge L\) in (3) makes these short-cycle supports at the different centers disjoint and inside U. With \(d\ge2\) the first alternative gives a matching inside U. Neither argument counts the pair of cycles at one site as one return.

### The first connection between two classes is isometric

Let W be any 2-connected subgraph in which v has incident edges of at least two of the ambient L classes. Among pairs x,y of neighbors of v in W from different classes, choose one minimizing the distance \(m=d_{W-v}(x,y)\). Take a shortest path \(P=x_0,\ldots,x_m\) off v, with ends x,y. Then \(vxPyv\), meaning the cycle with that path and the two incident edges, has length \(m+2>L\) and is **isometric in W**.

Indeed
\[
                     d_W(v,x_i)=1+\min(i,m-i).
\]
For the lower bound let z be the first neighbor on any shortest route from v. If the class of \(vz\) differs from that of \(vy\), continue from \(x_i\) to y on P to see that the route after z has length at least i by minimality of m. Otherwise use x to get at least \(m-i\). The upper bound follows on the cycle. For any two sites of P, a shortcut avoiding v would shorten P itself, and one through v cannot improve the cycle distance by the displayed identity. This proves isometry. Taking W equal to a true 2-connected minimum, or a lobe for sites away from the cutvertex, gives an ambient isometric witness. Taking W to be a block in a closed region requires both incidences in that block and gives only its intrinsic isometry.

In particular for two nontrivial classes with short cycles as above, one can exhibit a third, longer cycle making an actual turn across distinct classes at v. This does not place both short cycles intact on a single simple traversal.

## 6. A packing measured just in the qualifying block

Suppose W is a 2-connected actual subgraph of G, with z marked sites including every site missing a G incidence and every site of G-degree below three in W. For fixed \(L,d\), one may find k disjoint induced supports inside W, each of bounded order and avoiding all z marks, with
\[
                             |W|\le C_{L,d}(1+z+k).
\]
Each support contains a center v split in **G**, at distance greater than d from every exterior site of the support, and a simple cycle through v crossing the ambient classes that is isometric inside the support. Constants in this additional assertion are unevaluated.

Apply [the physical section theorem](../section_packing.md#1-statement) to W at parameters \(1,b\), with b an integer larger than \(2A_{L,d}+2\) and at least three. We have \(|W|/N\le2\). Each supplied ordinary support P has order at least b by its disjoint copies. Its open sites have their entire G stars there. Take \(U=V(P)\) minus its poles and Z the two poles in (3). Thus a split site v exists at distance greater than d from the poles. No shorter route to the exterior is possible. All its incident edges lie in P. The subgraph induced on these same sites stays 2-connected, and the preceding shortest-pair argument gives the required cycle inside it. Disjointness of the original supports is unchanged. If W is only a subgraph of G the support can be induced in W or in G, taking isometry in the indicated graph. This result does not assume that the same cycle is isometric after restoring the exterior. Its extra coexistent adjustments can instead be requested by [the reserved crossing test](radial_reserved.md), with the different fixed-edge guarantee there.
