# Pass 248 — Actual short-cycle supply in every large minimal core

**New structural supply result (as a written extension of Fangtang's assembly proof).** A sufficiently large dyadic-free bounded-degree minimal truncated-degree core is locally saturated with short cycles. In the cubic case, all but o(n) vertices have a cycle **inside their radius-20 ball**, of length at most 41. Consequently the core contains Ω(n) pairwise vertex-disjoint cycles of length at most 41, not merely the earlier Ω(n/log n) packing of cycles up to the unspecified large-girth threshold. Moreover, all but o(n) of its vertices can be partitioned into connected cyclic cells of order at most (41(3\cdot 2^{20}-2)). These are actual pieces, though not yet the seven triangle/pentagon types or the already eliminated turn catalogue.

The result concerns every sufficiently large **minimal core** of a candidate graph, not necessarily its full vertex set. There is a sparse-cut-or-linear-packing consequence for cubic hosts below. It attacks the structural supply question rather than adding one more arbitrary modular class. No assertion that short cycles alone force a dyadic, or that a general least counterexample is cubic or has such a large core, is made.

The mathematical external input is RA Fangtang's [Power-of-Two Cycles and Even-Cycle Intervals in Graphs of Minimum Degree Three and Large Girth](https://hexagonmath.org/pdf/2612.07229v1), §§3–9. The author reports a complete Lean verification of the original Theorems 1.1–1.2; our previous audit inspected the published theorem declarations. The extension below replaces the stated small-set/induced-tree supplier and checks the subsequent use of its outputs; it is a written derivation from the indicated lemmas and proof, not a claim to have Lean-verified the modified theorem or independently rebuilt the original Lean project.

## 1. Minimal cores and the replacement local supplier

For an induced subgraph on a nonempty vertex set U define the truncated defect
$$
 b(U)=\sum_{u\in U}(3-\min(3,d_{G[U]}(u))).
$$
All logarithms here are base two. A minimal core J=G[W] is a minimum-cardinality nonempty set satisfying (b(W)\le |W|/(100log(2|W|))), exactly the published definition. Such a core exists in every finite min-degree-three graph because the full vertex set qualifies. Put n=|W|, L=ceil(log n), (M=L^3), (D=L^5), and (b=b(W)). The original Lemma 3.1 gives minimum internal degree at least two and the strict defect inequality
$$
 b(S)> |S|/(100\log(2|S|)) \quad (\varnothing\ne S\subsetneq W).
$$
Its expansion lemma and deterministic expansion-preserving pruning (Lemmas 3.1(iv), 4.1–4.2) use minimality, not girth.

We first replace Lemma 5.1 for bounded degree. Suppose \(\Delta(J)\le d\), for fixed (d\ge3). Choose fixed integers K and (s_0\ge2) so that
$$
 f(s_0)=s_0/(100\log(2s_0))>2dK,
 \qquad C_0=\frac{f(s_0)}{f(s_0)-2dK}.
$$
For any exclusion Q of cardinality q at most (L^{130}), apply exactly the following pocket pruning to J−Q: whenever a set (S_i) of current size between (s_0) and M has at most K neighbors outside it in the remaining graph, delete that set. Stop when no such set exists; write R for the remaining vertex set. The size threshold and the boundary constant are fixed independent of n. The resulting local expansion property is that every S in R of size between (s_0) and M has more than K neighbors in J[R].

Let there be m deletion events. In the graph J, the degree defect of each pocket is bounded above by the sum of its original degree deficits and the number of edges leaving it. Every event has at most dK edges to the future (later pockets and R), and there are at most dq edges from the deleted pockets to Q. Disjointness of the pockets gives
$$
 \sum_i b_J(S_i)\le b+dq+2dKm.
$$
This upper bound holds because truncating the degree at three is 1-Lipschitz per discarded adjacency; in the subcubic case the corresponding cut-plus-deficit identity is exact. Each pocket is nonempty proper for sufficiently large n, so minimality gives (b_J(S_i)> f(|S_i|)) and f is increasing on these sizes. Set (T=\sum_i f(|S_i|)\). Then (m\le T/f(s_0)\), yielding
$$
 T\le C_0(b+dq),\qquad
 |W\setminus R|\le q+100\log(2M)C_0(b+dq).                 \tag{A}
$$
In particular the deleted volume is (O(nlog L/L)+o(n)=o(n)), uniformly in Q and the deletion order, for fixed d, K, (s_0). This bounded-degree proof replaces the longer arbitrary-degree argument in the source's Lemma 5.1 without assuming either girth or an exceptional-index counting bound.

### Acyclic balls supply the induced full tree

For fixed radius r and bounded degree d let
$$
 C_d(r)=1+d((d-1)^r-1)/(d-2).
$$
This is the usual upper bound for the number of vertices of a ball of radius r. Call a center tree-like if its **induced** J-ball of radius r is acyclic. Let A be the set of these centers. Defective vertices of J (internal degree below three) number at most b. If
$$
 |A|>C_d(r)\bigl(b+q+100\log(2M)C_0(b+dq)\bigr),          \tag{B}
$$
then some tree-like center has its entire ball disjoint from the excluded set (W\setminus R) and the defective vertices. Indeed each forbidden vertex rules out at most (C_d(r)) prospective centers. A ball about that surviving center has no cycle and every vertex through depth r-1 has at least three actual neighbors inside the ball. Choose three children at the root, and at least two new children at each subsequent internal vertex. This supplies an induced full ternary-root, binary-branch tree of depth r lying in J[R]. No girth condition on all of J is imposed. We only require sufficiently many tree-like centers.

## 2. Cubic constants: radius 20 rather than 60

In a subcubic core choose five disjoint seed trees of size seven in the induced tree above. Choose two children a,c of the root b, and take the two branches at a not toward b, the remaining branch at b, and the two branches at c not toward b. In each take the first three levels (1+2+4=7 vertices). All seeds are connected, pairwise disjoint, their depth from b is at most four, and their stems from their assigned centers have length at most three. The seed roots and centers have the same five-branch arrangement as the source's Proposition 6.4. Take
$$
 K=21,quad s_0=2^{18}=262144,quad r=20.
$$
Here (f(s_0)=262144/1900>126=6K), and (C_0\le12) (multiply by the positive denominator to check). The pocket bound (A) becomes
$$
 |W\setminus R|\le q+1200\log(2M)(b+3q).                 \tag{C}
$$

We justify that r=20 and the smaller seeds suffice for the entire subsequent assembly, rather than assuming that simply finding a tree proves the cycle theorem.

In the forward first stage of the source's Proposition 8.2, use its residual reachability sets and the same unit forward-cost and zero backward-cost convention. Lemma 8.1(i), an existing-flow reversal fact, loses at most four neighbors. For a reached set of x vertices inside a branch, all of whose tree degrees are three, the forest edge count gives at least x+2 tree neighbors. Only the one assigned center can remove an additional tree neighbor; the other four seeds and the other two centers are in other branches. It follows that the growth recurrence is
$$
 x_{i+1} \ge 2x_i-3,qquad x_0=7.
$$
Thus (x_{16}\ge3+4\cdot2^{16}=262147>s_0). Through the last expansion the deepest reached vertices before the step have depth at most 19, and all newly reached neighbors exist by depth 20. Cost no greater than the source's original 48-round budget has been used. The unused-seed gate convention and the absence of a repeated vertex are unchanged.

In the second stage, the reached set in R contains its own full seed and avoids all other seed vertices and centers. A source of excluded neighbors not counted by the residual reversal lemma is the set of other seeds and centers (the other reserved sets are outside R already). We can improve the crude count because J is subcubic. At each other seed, only its four leaves can have a neighbor in this reached set: its root and nonleaf children already have all three neighbors in their own subtree or its assigned center. The three centers have all cubic incidences within the central path and the seed roots, so among centers only the one meeting the current seed can be a neighbor. Hence at most (4\cdot4+1=17\) neighbors are lost here. With at most four further ordinary-vertex exceptions from Lemma 8.1(i), the local pocket boundary >K=21 implies at least one new vertex per round until size exceeds M, in at most M rounds. This is the required counterpart of the second-stage argument. It does not depend on the girth of R.

The third forward stage in the pruned expander, and the backward stage at the target reservoir, can retain the source's original exclusion budget 83 for all centers and seed sites, since there are fewer of them now. All forward distances, later reservoir costs and length bounds have decreased or are unchanged. Thus the flow proof supplies the same five disjoint linkage paths with the same length upper bound from Proposition 8.2.

## 3. Audit of the transfer to the exact cyclic assembly

This step is essential: possessing a local tree is not in itself a solution. We audit the retained source argument at its interface. Fangtang's [paper, §§7–9](https://hexagonmath.org/pdf/2612.07229v1) has these dependencies:

1. Reservoir selection and connection rules (Lemmas 7.1–7.2) need the minimal-core expansion and deterministic pruning, not global girth. We retain those lemmas and their original parameters. The entire forbidden-budget Q at any five-linkage call is bounded by (L^{130}) by that same pruning estimate.
2. At the start of §8 the small-set lemma is used only to supply R with a uniform small-pocket boundary, and the local tree proposition supplies the three centers and five disjoint seed trees. Equations (A)–(C) and the new local supplier provide these premises for every required Q. The first two forward stages were checked above; the residual reversal lemma is purely a graph/flow fact using the ordered flow paths. Nothing in the third or backward stage uses girth or the original synchronous threshold peeling. The unchanged large-reservoir exclusion and growth bounds already use the larger 83-site loss.
3. The adjustable-piece construction (Lemma 9.1) attaches stems through the five linkage paths and closes two of them via independent reservoirs. Our stems have length at most three rather than five, and the construction produces an actual simple cycle with the three consecutive centers a,b,c. The one explicit later use of global girth is the lower bound 487 on this local cycle length ell. **Replace that range by [3,D]** (indeed the construction is larger). Every other condition and the order/length upper bounds of the adjustable piece are unchanged.
4. Pair two physical pieces with the same local cycle length ell. One uses the two-edge a–b–c arc or its complementary arc; the other uses the edge b–c or its complementary arc. Their two combined arc prices are ell−1 and ell+1, a difference of exactly two. This arithmetic is valid for every local simple cycle length ell>=3; the lower bound 487 is irrelevant. The source's pigeonhole requirement also only needs at most D possible lengths, which remains true. The reservoir pools, disjoint-route construction, parity closure and number of independent switches all depend on upper bounds, not on the discarded lower bound.
5. The final assembly in §9 therefore gives the same actual even-cycle interval ([2D^3,4D^3]). It uses disjoint routes and real spanning-tree paths inside the two terminal reservoirs, and a parity choice among three routes. Hence one of these *simple cycles* is a power of two. No assertion is made that a parity sum of disconnected cycles suffices.

This is a replacement of the local supplier in the written assembly. The original external theorem's assumption of large girth has two roles, explicitly identified in its §11: finding the local tree and ensuring a sufficiently large n. We have replaced the former and separately require n large; the lower local-cycle price was audited above. It would be incorrect to simply invoke Theorem 1.2 with its girth hypothesis dropped. Instead the proof invokes the unchanged expansion/reservoir/linkage mechanisms and explicitly supplies replacements where girth was used.

For sufficiently large n the original asymptotic parameter inequalities for the retained stages hold. Thus for a dyadic-free subcubic minimal core, condition (B) for r=20 cannot hold even for q bounded by (L^{130}). We obtain the necessary bound
$$
 |A|
 \le C_3(20)\{b+L^{130}+1200\log(2L^3)(b+3L^{130})\}
 =o(n).                                                       \tag{D}
$$
Here (C_3(20)=3\cdot2^{20}-2=3145726). Every center outside A has a cycle inside its induced 20-ball.

### Optional explicit scale calibration in the cubic case

The new bounded-degree pocket argument removes the original (log L\ge4\cdot10^8) bottleneck (which belonged to the arbitrary-degree small-set proof) and the synchronous peeling budget. A deliberately conservative explicit scale for the modified cubic assembly is (L\ge 2^{40}), i.e. (n\ge2^{2^{40}}). To make the dependence transparent, check the remaining inequalities of the source's Lemma 2.1 as follows.

Use (alpha=1/[1000(L+2)^2]), (
u=alpha/4), (H=\lceil20(L+1)/\nu\rceil); (M=L^3,D=L^5,B=L^{100},t=L^{21},m_0=L^{50}). For (L\ge2^{40}), (\alpha\ge1/(4000L^2)\ge L^{-3}), (\nu\ge1/(16000L^2)\ge L^{-3}), (2/\alpha\le L^3), (H+1\le2^{20}L^3). Also (n>2^{L-1}>4L^{158}), since (L-3>158\log L). These inequalities monotonically improve for larger L.

* Remaining basic scales (s_0<M<D<B<n/4) and (2H\le D) follow immediately. A and the original lower bound on (lambda=\log L) are no longer needed.
* The pruning budget (d_0=L^{150}+2L^{150}/\alpha\le L^{154}), and the larger budget (d_0+2d_0/\alpha<L^{158}<n/4). If (r_0\ge n-d_0), then ((1+\nu/2)\lfloor r_0/2\rfloor> n/2), since (\nu(n-d_0-1)/2>d_0+1) from (n>4L^{158}), (
u\ge L^{-3}). Also (B\le\lfloor r_0/2\rfloor).
* The reservoir inequalities are (4t(t-1) < \alpha(m_0-t+1)), (L^{40}+87<\nu B/4), ((1+2/\alpha)(tB+L^{40})\le L^{130}), and (
u M/2>87). Using the preceding bounds their sides are dominated respectively by (L^{43}<L^{46}), (L^{41}<L^{96}), (2L^{125}<L^{130}), and (L/32000>87).
* For linkage and assembly, retain the longer original cost constant in the upper bound (5[2(48+M+H+1)+2(H+1)+2]+6H+35\le D) (the left is below (2^{25}L^3\)). The remaining numerical inequalities (L^{20}\ge600D^2), (5L^{20}+2+20D^3\le t), (L^{20}(3D+100)+10D^3(2(H+1)+2)\le L^{40}), and (800D^2+2D<D^3-30D) follow by comparing the given powers and constants.
* Finally in (D) (b\le n/(100L)). The b-term divided by n is at most (C_3(20)[0.01+12(1+3\log L)]/L<0.006) (bound (C_3(20)<2^{22}) and check (L=2^{40}), then use monotonicity). The q-term divided by n is bounded by (L^{132}/n<0.001). Thus the right hand side of (D) is less than n/100 on this scale.

This explicit recalibration is still astronomically large, but it does not rely on the original arbitrary-degree logarithm threshold. It is an arithmetic verification of the retained proof's hypotheses, not an independently compiled formal proof or an implementation of the astronomical construction.

As a quantitative specialization, a simple cubic graph of girth at least (4\cdot2^{40}+3) has a dyadic under this modified written proof. Its minimal core J has average degree at least 2.99 and minimum degree at least two. The [irregular Moore bound of Alon–Hoory–Linial](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf) implies (n\ge1.99^{\lfloor(g-1)/2\rfloor}\ge2^{2^{40}}) because (\log_2 1.99>1/2). Its induced 20-balls are all acyclic (girth >41), so (D) would be contradicted in a dyadic-free graph. This is a bounded-degree improvement by adapting the published proof; it is not the source's unbounded-degree girth theorem, and the global conjecture remains open.

## 4. Bounded higher degree and a high-hub alternative

For fixed degree bound (d\) the same argument with K=35 and seven-vertex seeds works. For subsequent growth in R there may be high ambient degrees at the seed interior, so use the coarser loss (4\cdot7+3+4=35) (four other seeds, three centers, four residual exceptions). Take (s_0=2^a), where (2^a/(100(a+1))>70d). With (a-2) forward rounds, the recurrence (3+4\cdot2^{a-2}>s_0) needs a selected induced tree of depth (a+2). The inequality (A) and tree supplier (B) apply unchanged. For fixed d this is a constant number of stages; all later polylogarithmic bounds dominate it for sufficiently large n. The cubic sharper K=21 is special to exact ambient degree three at seed interiors.

An alternate uniform radius 30 works for any fixed degree cap and in fact for a low-degree region of an unbounded-degree core. Retain the published Lemma 5.1 (uniform o(n) deletions), use 15-vertex complete binary seeds to depth at most five, and in Stage 1 use the original exception bound five but the exact recurrence (x_{i+1}\ge2x_i-5) from its forest inequality. With x0=15, after 25 rounds (5+10\cdot2^{25}>2^{28}), matching the original s0 before Stage 2. All grown tree vertices before the last expansion have depth at most 29. The original later exclusions and costs are unchanged or smaller. This gives radius (min(a+2,30)) with the appropriate choice of pruning/seed proof.

In particular, fix (d\ge3) and let (Z_d) denote vertices of J of degree larger than d, now allowing the ambient maximum degree to be unbounded. Consider only centers whose entire radius-30 ball is acyclic and avoids (Z_d). A root in this set at distance >30 from the pruned vertices and defects supplies the indicated induced tree. Even when forbidden vertices have enormous degree, the number of such low-degree roots within distance at most 30 of a forbidden vertex is at most (C_d(30)) per forbidden vertex: any path from a qualifying root of length at most 30 lies entirely in the low-degree subgraph. Forbidden high-degree sites cannot lie on such paths. Since Lemma 5.1 deletes o(n) sites uniformly, these qualifying centers number only o(n) in a dyadic-free large core.

It follows that for every fixed d, all but o(n) vertices of an arbitrary-degree dyadic-free large core either lie within distance 30 of a high-degree vertex or have a short cycle entirely in their low-degree radius-30 ball. In particular the minimal-core obstruction has a true local **high-degree-hub or bounded-length-cycle** form. There is no inference that the high-degree case by itself contradicts the conjecture, nor that the resulting cycles must be among already classified pentagons.

## 5. Actual structural supply, and exactly what it does not prove

For a bounded-degree J satisfying the necessary coverage conclusion let (r) be the chosen constant radius and take a maximal vertex-disjoint packing of actual cycles of lengths at most (2r+1). Let U be the union of their vertices. Each center whose induced r-ball contains a cycle contains a simple cycle of length at most (2r+1) inside that ball: take a breadth-first-search tree and an extra edge between two of its vertices. Since the packing is maximal, the short cycle in the ball intersects U. Hence the center is at distance at most r from U (not 2r). The ball union bound yields
$$
 |U|\ge (n-o(n))/C_d(r),\qquad
 \#\text{packed cycles}\ge (n-o(n))/[(2r+1)C_d(r)].
$$
For subcubic J the last denominator is (41(3\cdot2^{20}-2)=128974766). In particular the linear bound (n/257949532) holds for all sufficiently large such cores (using merely half coverage). The earlier packing deduction of [Volume II §§326–327](Volume-II-02.md#L46-L47) was sublinear by a logarithm and hit up to the large-girth threshold. The present bound trades a small absolute constant for truly linear supply of cycles of bounded length and almost-full bounded-distance coverage.

Moreover assign every vertex in the radius-r neighborhood of U to a closest packed cycle using multi-source BFS, starting with all vertices of each packed cycle assigned to their own cell and inheriting the predecessor's assignment. Each cell is connected and contains its entire actual seed cycle. The cells partition at least n-o(n) vertices and each has at most ((2r+1)C_d(r)) vertices. In cubic J these are actual connected cyclic cells of order at most 128974766. This is an absolute bound, too huge for a current complete catalogue; it is not a decomposition into seven small triangle/pentagon pieces. Additional internal chords and arbitrary seams may occur, and the exceptional o(n) unassigned vertices can still matter to exact cycle lengths.

For any **connected cubic** candidate H of order N (or one-defect subcubic candidate) there is a useful real dichotomy. Choose a minimal qualifying core W. For any fixed (0<\epsilon\le1/2):
* Either a core of size at most (epsilon N) exists, giving an actual cut shore with (|\delta_H(W)|\le |W|/(100\log(2|W|))). In cubic H, b(W) is exactly the number of exterior edges. A one-defect host has the same cut bound with possibly one additional internal deficit. If the chosen shore is smaller than the absolute large-core threshold it is a bounded-size near-cubic induced subgraph.
* Or every core exceeds (epsilon N), and for large N the chosen core supplies at least ((epsilon-o(1))N/[41C_3(20)]) vertex-disjoint actual cycles of length at most 41 in H and a near-full cell partition of that core. In particular if the original graph has edge expansion strictly above 1/100 on every nonempty set of at most half its vertices, the second alternative holds for (epsilon=1/2).

This does not say that the whole graph is split into those bounded cells when there is a small low-boundary qualifying core. It makes that precise alternative explicit; earlier small-shore work may exploit the first branch, and strengthened local module catalogues may exploit the second. It answers part of the supply question: a large minimal bounded-degree core cannot channel all its nontrivial structure into a vanishing-density set of short cycles. The main obstruction now is linking/using the many local short cycles (including lengths 6,7,9,...,41) or the cut shore, rather than pretending they are all pentagon/triangle modules.

## 6. Verification boundary

[Source](LocalTreeSupply248.js) and [receipt](LocalTreeSupply248Results.json) independently check the exact cutoff arithmetic, ball volumes, growth recurrences, and the bounded-degree pocket-sum identity. The retained parameter inequalities at L=2^40 are also independently checked with exact integer arithmetic. Two hundred small subcubic graphs provide 18,776 ball checks, 13,426 cyclic BFS-ball witnesses (explicit short cycle inside each ball and actual intersection with a maximal disjoint packing), 5,350 acyclic balls including 3,871 full-cubic local trees, and 200 pocket-accounting checks. These test the elementary new interfaces; no enormous graph is simulated and no finite fixture is a proof of the asymptotic assembly. The proof of that assembly interface is the replacement argument above, based on the cited paper's written lemmas. No new Lean certification or independent recompilation of the original Lean proof is claimed. The published large-girth work is credited to RA Fangtang; this pass modifies its local supply argument and derives the new necessary structure.

The unrestricted Erdős #64 remains open. 
