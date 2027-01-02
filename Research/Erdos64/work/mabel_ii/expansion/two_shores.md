# Both sides of a weak separator on one short adjustable cycle

2 January 2027 UTC. This is a physical assertion for **every** weak separation, with no assumption on the maximum degree, the number of crossing edges, connectivity of the two open sides, or the orders of their largest blocks. It strengthens separate price offers on the two sides. We select the cycle after finding large blocks and long unbranched strings in the actual graphs with their separator contacts retained.

## 1. Statement

Let G be simple, 2-connected and dyadic-free on n vertices, \(n\le2N\), with z sites below degree three. Use the numerical one-defect test strictly below N. Write
\[
             q=1+1/(1-\delta)>2,\quad b=1-1/q,\qquad
                     \Phi(n)=n^{1/q}\ln^b(2+n).
\]
Use [the guarded path coefficient](radial_uniform_all.md#1-statement-and-order-convention), [the sparse generator bound](expander_sparse_prices.md#1-statements) at this coefficient and [bounded physical section packing](../section_packing.md#1-statement), with the [weak path substitute and remaining hypotheses](shared_all_edges.md) for the latter.

Take any vertex partition \(A,S,B\) with no A,B edge. Put \(r=1+|S|+z\). For every fixed integer \(k\ge1\) there exist constants \(K_k,C_k\) such that if
\[
                      \min(|A|,|B|)\ge K_k r,                   \tag{1}
\]
then **one simple cycle** visits k pairwise vertex-disjoint ordinary two-terminal bodies wholly in A and k such bodies wholly in B. Each body has bounded order depending only on k, all its nonports have their full G stars, and all \(2k\) choices between two lengths differing by one are independent on this cycle with its exterior fixed. All resulting cycle lengths are at most
\[
                         \boxed{C_k(r+\Phi(n)).}                \tag{2}
\]
The selected bodies on a given side need not have the same type, although a fixed-type variant is in §6. The first use of the original separator cannot be prescribed at a particular edge.

For a physical minimum with a 2-connected host use \(z\le1\). In particular on any sequence of separations with both sides of linear order and \(|S|=o(\sqrt n)\), the price in (2) is \(o(\sqrt n)\). The constants allow k to grow sufficiently slowly by diagonalization. This supplies genuine switches at the price scale. The position of the resulting interval of width \(2k\) need not force a dyadic.

## 2. Strong blocks and chains on one side

Form the graph X of all edges meeting A, with vertex set their ends together with A. Its vertices outside A are the neighboring sites in S. Mark those sites and all original low vertices there. Every unmarked vertex keeps its entire G star. Each connected component of X has at least two marks, except possibly an isolated vertex, which is marked. In fact an A component must have two different exterior contacts by 2-connectivity of G and the nonempty B side.

Use the incidence tree of blocks (including bridges) and those vertices which are marked or articulation vertices in the component. Every block has at least two such sites. A bridge has both ends counted. A nonbridge with at most one such site would be an unmarked part of G with at most one attachment to the rest of G. Thus every leaf of the forest is marked. The total degree of all nodes of degree at least three and of all marked sites is \(O(r)\), by the degree sums in the trees.

For a nonbridge block K let \(r_K\) count its marked or articulation sites, covering all vertices of K that may be low or missing a G incidence. Call K large if
\[
                             |K|>L_k(1+r_K)
\]
for a sufficiently large fixed \(L_k\) from §3. Every block with node degree at least three is treated separately. A large one is usable, all others are put aside. The total number of edges put aside in this step is \(O_k(r)\), by the degree bound and hereditary linear sparsity. For that sparsity, partition any subgraph into five nearly equal parts. Each pair has strict order below N at sufficiently large n and so is 2-degenerate. Bounded n is absorbed by increasing \(K_k\).

The remaining degree-two block nodes form \(O(r)\) strings, breaking at marked sites and at sites or blocks of degree at least three in the incidence tree. More precisely a string consists of a maximal succession of degree-two block nodes joined through unmarked degree-two site nodes. Its two extreme site neighbors are distinct. An unmarked joint incident with only one of the string's blocks is an extreme site, even when it has degree two in the entire incidence tree. The union of its blocks has all G stars off those two sites and all those open sites are in A. Different strings may share an extreme site but never an edge. If any member is large, call the **whole string** usable. A mixed simple cycle using any edge of this string and an edge of the B side must traverse the string from end to end, hence visit the large member on an actual passage.

In every other string each block has bounded order, hence strictly below N for sufficiently large n. Every nonbridge block has only its two indicated sites possibly low and both must be bivalent, by strict comparison. Two consecutive bridges are impossible by fullness of their joint. If there are at least \(4k+8\) blocks, take the whole string as usable. Keeping off its two extreme blocks and skipping every second remaining nonbridge suffices to select k disjoint full bodies traversed by **any** cycle using the string and an edge of the B side. Both ends of every selected body are in A. Each supplies a unit change by [the physical unit theorem](../../astra63/spare_unit.md). The unused short strings have \(O_k(r)\) edges in total.

Color all usable edges described on this side red. Color the corresponding edges at B blue. All other edges, including those within S, are grey. There are only \(O_k(r)\) grey edges and both colors occur by (1). Here the linear edge bound on S matters, since no degree bound is put on the separator. For every large block used in this construction \(r_K=O(r)\), including within a string.

## 3. Moving a second designation inside a large block

Suppose a real simple cycle C contains an edge of a large block K on one side and an edge e outside K on the other side. We can find a cycle retaining e through a bounded two-terminal body W inside K **disjoint from all its marked and articulation sites**. W has a true through traversal with k disjoint bounded ordinary unit changes, independent on that traversal.
All the resulting prices cost at most
\[
                         |C|+O_k(1+r_K+\Phi(|K|)).              \tag{3}
\]

Start P at the selected K edge of C. In one round add all simple cycles of K through price D that share an edge with P. It stays connected and is 2-connected after the first nonempty round. Any new edge is reached by transferring the second designation and retaining e with [the marker operation](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices), costing at most D beyond the preceding length. All new edges for this purpose are in K. In particular, if e is inside a fixed two-contact region of the opposite side visited by C, each new cycle through e and a K edge still passes through that region. No assumption on simultaneous access to two designated edges of K is needed.

Let b count the sites of P missing a K incidence. Mark them in P together with the \(r_K\) marks of K present. Once P is 2-connected, if no W as above is available then [section packing](../section_packing.md#1-statement) in P yields
\[
                            |P|\ll_k 1+b+r_K .
\]
Indeed use \(J=1,\ r'=\max(k,3)\) and packing number zero, absorbing \(|P|/N\le2\). Its selected bodies are off the marks and have their full nonport G stars by the marking. Thus above \(B_k(1+r_K)\) edges, with \(B_k\) sufficiently large, a failure implies \(b\ge a_k m\) for some fixed \(a_k>0\), m the edge count. Here we used sparsity. The entire K succeeds by taking \(L_k\) sufficiently large.

Write \(\lambda_j\) for the decreasing lengths in a minimum-total-length simple-cycle basis of K, zero beyond its rank. At small stages use \(D=\lambda_1\). The carrier grows strictly until all K edges are present, by the nonzero boundary parity at any missing star in connected K, using 2-connectivity. Use the **last small carrier** as a fresh start. Every edge in it can share a simple cycle with e of length at most \(|C|+B_k(1+r_K)\).
Indeed the union of C and this carrier is 2-connected by the common edge, also if the carrier is just that edge. Any pair of edges in a 2-connected graph lies on a common cycle, by subdivision and two disjoint paths. At most one small step at additional price \(\lambda_1\) remains.

At large unsuccessful stages take \(j=\lfloor a_k m/16\rfloor\ge1,\ D=\lambda_j\). The interface parity rank for connected P is at least \(b/2-1\ge j\), so \(\lambda_j>0\) and \(D\ge3\). The span through D has codimension at most \(j-1\). The [interface rank inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave) in K now gives a fixed multiplicative increase in m. Thus the sum of thresholds used after the restart is
\[
                        O_k\Big(\sum_{i\ge0}\lambda_{2^i}\Big)
                                    \ll_k 1+r_K+\Phi(|K|).
\]
The last step is the sparse price estimate **on K**, with all its own low sites charged. On success choose an edge incident with a nonport of W. The cycle through that edge and e must make a genuine terminal traversal of W, since all its nonport stars are private. Restore the chosen k changes on this passage at a further bounded cost. This proves (3).

## 4. The initial mixed cycle

Take a basis of G through \(\lambda_1(G)\ll z+\Phi(n)\). Its cycles cover all edges, since G is 2-connected. Moreover its cycles are connected under overlap on **edges**. Otherwise partition them into two nonempty classes with disjoint edge sets. Some simple cycle of G contains edges of both classes, by the two-edge fact. Expressing its edge set in the basis would imply that its intersection with either class is even at every site, impossible for a proper nonempty subset of a simple cycle.

Take a shortest sequence of basis cycles from one using red to one using blue, with consecutive cycles sharing an edge. If this is a single cycle, it suffices. Otherwise every cycle strictly between its ends uses **only grey edges**. Thus their whole union, including the end cycles, has at most
\[
                       2\lambda_1(G)+O_k(r)
\]
different edges, regardless of multiplicities of grey edges along the sequence.
The union is itself 2-connected by repeated gluing on an edge. Use the two-edge fact there, not a cycle-space sum, to take a single simple cycle C of length \(O_k(r+\Phi(n))\) containing one red edge and one blue edge.

## 5. Keeping both choices on one cycle

If the blue visit is to a large block, or to a string containing one, take a marker edge of that large block on C. For a long blue string of bounded blocks take any of its visited edges. Retain this blue marker while performing §3 on the red side when that side uses a large block. Otherwise the red visit already traverses the indicated long string. In the large case fix one edge internal to W on the resulting red traversal, with an end off its poles. In the long-string case fix one edge at an interior site of the red string.

Now keep this red edge as marker and perform §3 on the indicated blue block if needed. There is still such a blue visit because of the preceding choice of blue marker. The resulting cycle visits both the red protected region and a blue protected region, each either a bounded W or a long string of bounded blocks. It has to pass through each between its two extreme contacts. Indeed the retained marker meets a private site in the red region, the other visit meets the blue side, and neither region has any other possible attachment. For a string, every block in it is traversed in order.

In a bounded W use its selected through passage. In a string replace only the k reserved nonbridge block traversals, keeping the intervening connectors unchanged. Each change group has total supporting order bounded in terms of k, counting even the alternatives not currently traversed. A and B are disjoint. Any possible shared terminal of the larger strings is fixed, and the reserved blocks avoid their ends. Consequently **all** these choices concatenate simultaneously on that one cycle with no repeated vertex. Applying (3) at most twice and adding bounded costs proves (2).

This argument uses neither a pair of arbitrary marked cycles as a single cycle nor three-edge prescription after a cut. A proof asking to prescribe both original red and blue **edges** throughout would impose an extra condition. The two designated edges instead change successively into protected visits.

## 6. Whole partitions, types and both minima

A strengthened version of (1) gives k sections of a **single type on each side**, with the two sides' types allowed to differ. In a large block use the same section theorem. For a long string made of bounded blocks, fix the large-block threshold first. Only finitely many oriented block types are then possible. Increase just the required number of blocks of such a string by a fixed factor, selecting a repeated type among a disjoint sublist. The extra grey-edge count is still \(O_k(r)\). There is no circular increase of the threshold used inside a large block.

For any partition of \(G-S\) into nonadjacent groups, make a graph on these groups. Join two if there exists a simple cycle of cost bounded as in (2) with the k changes available at both groups as there. A single W is connected and avoids S, so lies inside one group. For the long-string alternative with bounded blocks the string has at least two blocks and its open part is connected. Its two extreme blocks lose just one extreme site each and remain connected, with all internal joints and internal blocks off S. Thus the reserved choices lie in a single group there too. A single degree-two block can have disconnected open interior after removing both contacts. When that block is large the argument uses the connected W inside it, not connectivity after removing its two contacts.

* With weight equal to actual vertex count, whenever \(n-|S|\ge3K_k r\), one connected component of this graph carries **all but fewer than \(K_k r\)** sites of \(G-S\). Indeed no cut between unions of its components can have both sides of order at least \(K_k r\), by the theorem. Group components up to the first time this threshold is reached if all are smaller.
* Alternatively account for \(r'=1+z+|S|+\sum_i|\partial_G I_i|\) at the groups \(I_i\). Apply §2 within each group and its own exterior. Every group with \(|I_i|\ge K_k(1+z_i+|\partial_G I_i|)\) has a usable part, where \(z_i\) counts original low sites in the group. Keep **all** usable parts, now using price \(C_k(r'+\Phi(n))\). The graph on the groups having a usable part is connected, since an arbitrary nontrivial coloring of those groups supplies both colors in §4. No tree of such choices is asserted to give one simultaneous cycle.

At the 2-connected physical minima take a [terminal endpoint partition](terminal_endpoint.md#1-statement) with every unmarked vertex a terminal, into groups of order at most \(\lfloor n/4\rfloor\). The two estimates use \(r,r'=o(n^\beta)\) with \(\beta=1/(2+\eta)<1/2\), and \(1/q<\beta\) since \(\eta=(\delta/4)^2/(8\cdot10^5)<q-2\). Thus the price is \(o(n^\beta)\) and groups can be divided with both unions of linear size. With only the [independent sub-half partition](expander_half.md#1-result) one can also use \(r'=O(n^{1-a})\) at each \(a<1/2\), keeping the path and section inputs to (2) separate.

For a minimum with a cutvertex the statement applies in either of its two 2-connected [one-defect lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) at the true lobe order. When making independent choices keep the common joint among the marks. At the original graph a cut separating the two lobes cannot be crossed by one simple cycle. Thus the deduction produces such cycles and partitions in a genuine large induced region in every branch of the ordinary minimum. No global crossing claim through a cutvertex is used.

## 7. Iteration without repeated payment for hub degree

Given a vertex set D move its vertices to S, keeping the graph itself. Under the same bound with \(\min(|A|,|B|)\ge (K_k+1)(r+|D|)\), both lists of bodies may thus be required to avoid D even on their closed supports. The price is at most \(C_k(r+|D|+\Phi(n))\). In particular for any integer \(1\le t\le c_k\min(|A|,|B|)\), assuming the same size inequality with a sufficiently large constant multiple of r alone, there are t choices of these mixed cycles at price
\[
                          O_k(r+t+\Phi(n))
\]
with **all the supports of the designated bodies disjoint** between all \(2t\) lists. At each step D comprises the boundedly many support vertices per earlier choice.

One must not infer disjointness of the cycles themselves. They can all use the same small separator. At a linear-size split with \(r\lesssim\Phi(n)\) we get \(\Omega_k(\Phi(n))\) different support pairs at price \(O_k(\Phi(n))\) without assuming that any fixed-trace basis respects the cut. This gives an actual concentrated-contact test as well as a source of adjustable cycles.

## 8. Local checks

[Block and substitution tests](two_shores_check.py) and their [receipt](two_shores_check.txt) check 13,283 decompositions and 43,688 simultaneous assignments to two sides, including a shared contact. The test identified the exception in §6 about a single block with its two contacts removed. The [cycle checks](cycle_relation_check.txt) include 4,412 mixed basis chains, 276 of them needing an intermediate grey part. The substitutions use synthetic unit choices for topology. These are finite checks of the joins and bookkeeping. The sparse price and marked section results remain mathematical inputs.
