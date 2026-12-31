# A linear packing by vertices of bounded chorded cycles at arbitrary degree

31 December 2026 UTC. Written proof. The argument is independent of all minimum orders. Its inputs include the stationary turn arguments and bounded-degree cycle deletion, with their uses specified below. For the shorter finite proof in maximum degree three see [the subcubic version](bounded_chord_quota.md).

## 1. The result

There exist absolute constants A and C with the following property. Let G be finite, simple, and free of simple cycles of lengths \(4,8,16,\ldots\). Write n for its order, and d for the number of vertices of degree below three. If Z meets every cycle of length at most A that has a chord, then
\[
                               n\le C(d+|Z|).
\]
A chord is a genuine edge joining nonconsecutive sites of the cycle. The length here counts the cycle edges. Consequently any inclusion-maximal family of vertex-disjoint such cycles covers at least \(n/C-d\) vertices. Taking one opposite-arc pair on each gives that many sites of coverage by disjoint bounded modules with [four real prices of signed difference two](short_chorded.md#5-short-local-choices-for-erdős-gyárfás). The constants are not evaluated. There is no assertion that these chosen pairs all lie on a common route.

The absence of a degree bound matters twice. The chorded cycles may share one vertex of very high degree, and the ordinary short cycles used to find a chord can belong to blocks of unbounded size. We first eliminate the marked components produced by deleting a small set of high vertices. Then we make many small switches survive in a high-girth quotient by retaining one actual spanning tree in each short-cycle class. The latter step uses the [priority theorem](priority_quotient.md).

## 2. Setup of the contradiction

If the result fails, take a sequence with \(d+|Z|=o(n)\), avoiding chorded cycles outside Z up to lengths tending to infinity. We may suppose \(n\to\infty\). Otherwise a fixed graph of minimum degree three without a chorded cycle would occur. At an endpoint of a longest path all neighbors are on the path and the furthest neighbor gives a cycle with another edge from the endpoint as chord.

We detail the order-free part of [the marked limit construction](apex_limit.md#choosing-the-thresholds). By [Liu and Montgomery](https://arxiv.org/abs/2010.15802), every graph considered and every subgraph has at most c times its order in edges for some absolute c. Enlarge Z to Y, including the low sites and all vertices above a sufficiently slowly growing degree threshold. Along a subsequence \(|Y|=o(n)\), and the original degrees at the vertices of \(F_i=G-Y\) are uniformly integrable at a uniform vertex. Indeed take convergent degree proportions and let the threshold grow so slowly that the degree-weighted sum of errors up to the threshold tends to zero. The original degrees of any negligible set of surviving vertices sum to \(o(n)\), and fixed-radius neighborhoods of negligible sets in \(F_i\) are negligible by iteration.

Mark a vertex if it has an edge to Y. For each fixed power of two \(D\ge2\) take a maximal collection of paths of length D between different Y sites, with disjoint interiors outside Y. The projection on Y is simple by the \(2D\) test, and dyadic-free by the common multiplier. Thus these paths have \(O_D(|Y|)\) interior sites in total. This for \(D=2\) accounts for all sites with two or more Y neighbors. For each \(D\ge4\), off these interiors no simple path of length \(D-2\) joins two distinct marks. Extend it by the two real incidences. It either closes at one Y label or contradicts maximality.

Pass to the local limit at a uniform vertex in \(F_i\), as in [uniform rooting](apex_limit.md#uniform-rooting). Its root component F is a locally finite unimodular marked graph of finite expected degree. Throughout this argument the added apex is **not** in the rooted graph. Almost surely:

* F has minimum degree at least two. Every bivalent is marked.
* F has no chorded cycle of any finite length. Joining all marks to one fresh vertex creates no dyadic cycle, by the preceding tests.
* No two marks have a common neighbor. In particular each site sees at most one marked neighbor.

These statements hold throughout the root component by local transfer and mass transport. We make no assumption that a finite graph augmented by any other comparison edges must have a dyadic.

## 3. No terminal finite block

Use the incidence tree with block centers for the maximal 2-connected subgraphs on at least three vertices, keeping bridges as ordinary edges. The block facts and measurability conventions are as in [stationary turns through infinite blocks](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction). A connected piece of a block consisting of vertices of degree at least three **in that block** cannot contain a cycle. At every vertex on such a cycle C a third edge begins a proper finite C-ear by 2-connectivity. The minimum-span two-ear argument of [short chorded cycles §3](short_chorded.md#3-a-short-cycle-of-full-copies-gives-a-chord), with no length cutoff, gives a chord. This also works in infinite blocks.

In any finite block P let W be the set of its bivalents marked in F. We claim there are at least **two** bivalents of P outside W. Suppose there is at most one, denoted z if present. Let H be the induced graph on the vertices of degree at least three in P. If H is empty P is a cycle all but at most one of whose sites are marked, impossible by the common-neighbor restriction. Otherwise H is a nonempty forest, and each of its vertices has degree at least two in H together with z, since it sees at most one W neighbor. Thus z is present and uses both its edges in H. Counting these two incidences and the forest edges forces H to be one path \(v_1,\ldots,v_h\), \(h\ge2\), with z joining its ends. Each \(v_i\) has exactly one W neighbor \(w_i\). Every W site occurs on this list, since it cannot have two W neighbors.

Positions four apart have the same W neighbor, since otherwise they give a six-edge path between distinct marks. Thus \(h\le8\). Here are all the remaining cases, requiring no comparison even on a small graph.

* For \(h=2\), equal W neighbors give a square through z. Distinct ones must be adjacent to each other, also giving a square.
* For \(h=3,7\), the path with z is itself forbidden. For \(h=5\), \(w_1=w_5\) gives a square with z.
* For \(h=4\) the path with z is a pentagon. Any shared W neighbor gives a square at distance two around it or a chorded cycle at distance one. So the four W sites are distinct and form a matching among themselves. Consecutive indices cannot be paired by square exclusion. The remaining pairing \(13,24\) yields the octagon through \(v_1,w_1,w_3,v_3,v_4,w_4,w_2,v_2\).
* For \(h=6\), the two pairs \(15,26\) already use their respective W sites twice, leaving \(w_3,w_4\) either equal or adjacent. The former gives a chorded cycle using the long arc between \(v_3,v_4\), the latter a square. For \(h=8\), take \(v_1,w_1,v_5,v_6,v_7,w_3,v_3,v_2\) for an octagon.

This proves the claim. Each of the two indicated bivalents has an incidence outside its block by the degree condition. There can be no finite component F, nor a finite branch off a single vertex in F. Otherwise a finite leaf block has at most one vertex with further incidences. A branch made solely of bridges would give a leaf. The same argument excludes any nonempty finite side of a block at a corner other than that corner alone. Thus in a block a site is **live** precisely when it has some further incidence outside that block. Nonlive bivalents are all marked directly. No nontrivial hanging groups are needed.


## 4. A block with live sites rules out marks

Suppose on a positive-probability event that a block with a live site exists. Condition on this invariant event, which preserves unimodularity and finite mean degree. In any infinite block with a live site, the [nearest-live transport](infinite_recurrence.md#live-corners-and-the-scope-of-the-reduction) gives infinitely many live sites and no infinite component without live sites after deleting finitely many vertices of the block. Indeed each physical vertex sends one unit for each incident block with a live site to its nearest live sites within that block, splitting ties. An infinite component as above could send to only finitely many recipients. For a unique infinite block instead send one unit from every exterior site to its nearest block site. Each exterior component reaches it through its unique attachment, so no such component can be infinite by mass transport. By §3 these would be trivial. Thus on the present event there are either no infinite blocks or at least two of them.

A turn in a block goes between two distinct live sites by any finite simple path in it. A bridge is an ordinary unit turn. The following two facts use only direct marks.

### Variation modulo four

In each block with live sites, some pair of them has turn lengths **not** all equal modulo four. Here are details of the direct-mark case of [variable turns](variable_core.md#small-costs) and [infinite turns](infinite_turn.md#the-finite-cycle-used-for-charging).

Suppose instead we have congruence for every pair. Suppress only nonlive bivalents. The resulting strands have length at most three and the nonunits form a matching, by the restriction on two marked vertices having a common neighbor. All strands are finite, and each lies on a turn. This follows by 2-connectivity, also in an infinite block by putting a prescribed edge and two live sites in a finite 2-connected subgraph. The latter is obtained by successively adding two-fans to an initial cycle. There are no parallel strands, since exchanging them on a turn would force exact equality of lengths, contrary to the matching condition or simplicity. The remaining weighted graph is simple, 2-connected and all nonlive vertices have degree at least three. If only two vertices would remain after suppression, the original cycle between them already gives a forbidden parallel pair.

Choose a live vertex a, and augment by one formal vertex p joined to all live vertices. For each \(y\ne a\) give \(yp\) the weight cancelling the common \(a,y\) turn residue modulo four. Then all \(a,p\) paths avoiding \(ap\) agree modulo four. If this graph is 3-connected use roots \(u=a,v=p\). Otherwise any separating pair avoids p and cuts off a component missing p. This component misses all live sites and is finite by the nearest-live property. The property persists under suppression by expanding the strands. Choose a smallest such component over all separating pairs. Take it together with its two boundary vertices \(u,v\), attaching a formal edge \(uv\). This is a simple 3-connected graph. Its interior has minimum degree at least three, it is 2-connected by the added edge, and a further separation would give a smaller component avoiding both poles. All its \(u,v\) paths avoiding \(uv\) agree modulo four. They substitute in a fixed simple \(a,p\) path using the component, which exists by 2-connectivity. Only a congruence is used here.

In either case use [the peripheral cycle argument](rigid_routes.md#a-cycle-in-the-completion) with \(u,v\). Take a cycle through u avoiding v for which the component of v outside the cycle has minimum complement. In the infinite case \(v=p\) and this complement is finite by the nearest-live property and local finiteness in the block. The gap argument cited there applies, since bypassing a gap strictly enlarges that component. Each cycle vertex therefore sees this component. Compare the two arcs from u to each other vertex with the same continuation to v. Subtracting the congruences at successive vertices shows that every edge off u has even weight. The nonunits are a matching and there are no formal edges on the cycle. Hence it is a triangle of weights \(1,2,1\), a physical square. This proves variation modulo four.

### Turn recurrence

Each mark is on a turn. For a nonlive site in a block, use a two-fan to two live sites there. At a live site or a bridge use a turn through the site. Let g be the gcd of all length differences on the same turn, over the component. The preceding argument gives \(g>0\) with \(4\nmid g\).

Apply [residues of repeated turns](apex_recurrence.md) in the all-finite-block case and [the stationary turn version](infinite_recurrence.md) with at least two infinite blocks. For clarity, only the residue conclusion is needed, **before** invoking any comparison to find a power arm. Its structural hypotheses hold here. The incidence core consists of the live corners, their centers and bridges, with at least two possible connections at each physical core vertex and at least two live sites at every center. Indeed every nontrivial exterior direction is infinite by §3. The physical law has finite mean degree. The common apex tests hold by §2. All finite groups reduce to their bases. At an actual mark use its unit arm twice in the residue conclusion, on two different occurrences. The result forbids \(2\bmod g\) from being represented by arbitrarily large dyadics. Since \(4\nmid g\), powers with exponent one modulo the multiplicative order of two modulo the odd part of g represent precisely this residue, with the odd-part-one case immediate. This proves that marks cannot occur on the event in question.

To recall why the indicated version suffices, the stationary walk on the incidence core has positive transition probabilities for every turn and finite mean shortest duration. Its walk gcd equals the component gcd by recurrence and reversal. Each observed increment is available with positive asymptotic frequency. A finite list with this gcd therefore supplies all sufficiently large multiples of g up to a positive linear threshold along long sections. Repeated occurrences of the marked turn at the same accumulated residue have positive limiting frequency as well. Two such occurrences together with the unit arm at both ends realize prices of residue two in that interval of adjustments. The detailed recurrence and the finite-mean construction for an infinite live set are the ones in the cited proofs. They do not use a finite witness test for these directly specified arms.


## 5. A marked tree or a single block is impossible

The remaining possibilities are a tree and a graph consisting of just one infinite block. In either case the induced graph H on the vertices of F of degree at least three is a forest, by §3. Let W be the bivalents of F, and let R consist of vertices of H seeing W. Every vertex of H has degree at least two there, and any having degree two lies in R. Each site of R has a **unique** neighbor in W, since all W sites are marked. Each site of W has a neighbor in H, since two W neighbors would have a common neighbor.

For \(j\ge3\) write \(h_j=2^{j-1}-2\). Two sites of R at distance \(2h_j\) in H must have the **same** neighbor in W. Otherwise the path, the two incidences to W and the two apex edges give a dyadic. A site in R has at most one such partner and hence at most one such j over all scales, since H is a forest.

Here are the probability details. Condition first on the invariant event under consideration. If R occurs with positive probability anywhere then its root probability is positive by the nearest-member transport. Bias by the H degree, using zero weight off H, and run the stationary reversible nonbacktracking walk on H. This is the usual directed-edge law from mass transport. Conditional on the fixed rooted environment and the incoming edge, each next edge is uniform over all other choices. Let \(\rho>0\) be the probability of R at time zero. All walk segments are simple since H is a forest.

Use J indices \(j=3,\ldots,J+2\), with walk times extending from before \(-h_{J+2}\) through \(h_{J+2}\). Target the event E that time zero lies in R. At time \(-h_j\) a prefix on E determines the next step uniquely among continuations reaching E, with at most **one** exceptional index per successful trajectory. Indeed two continuations starting differently would place their two endpoints at distance \(2h_j\) in H. They share their W neighbor, and for the endpoint of the actual trajectory this can happen at just one scale.

Write X for the number of indicated times at which the site is of H degree at least three. The unique-next-step test gives
\[
                         \mathbb E[{\bf1}_E 2^X]\le2 .
\]
For example at every successful prefix choose uniformly only among next steps allowing success. Each forced choice of at least two original steps multiplies the path probability by at least two, and all other choices never decrease it. Every successful trajectory gains a factor at least \(2^{X-1}\). This applies conditionally on the initial data and hence also after averaging.

By reversal and the union bound with the intersection retained,
\[
  2\Pr(E,\ V_{-h_j}\in R)
     \le \rho+\Pr(V_{-h_j}\in R,\ V_{h_j}\in R).
\]
The sum over the J indices of the last probabilities is at most \(\rho\). By stationarity shift the first position to zero in each term and use that its partner can occur at only one scale. Since degree two in H implies membership in R, we obtain
\[
                     \mathbb E[{\bf1}_E X]\ge (J-1)\rho/2 .
\]
Jensen gives \(\rho\,2^{(J-1)/2}\le2\) for arbitrary J. Thus R, and therefore W, are absent.

Now F itself is a forest with minimum degree three. A remaining mark would again have positive stationary probability. At times \(2^{j-1}-1\) steps before a marked target there is exactly one permissible next step, since two different continuations would give a path of length \(2^j-2\) between two distinct marks. Every such step branches, so J tests give probability at most \(2^{-J}\). This eliminates all marks also in this case.

Combining §§4–5, the original local limit F has no marks. In particular \(F_i\) has only \(o(n)\) sites with degree below three. The only lower bound on original order used in the proof is that n tends to infinity in a sequence negating the asserted constants.


## 6. Finding three live sites and a finite switch

There is positive probability of a cycle in F. Suppose otherwise. Delete in \(F_i\) all vertices above a fixed degree threshold D chosen by uniform integrability so these deletions cost at most \(0.001n\) incidences. The number of low vertices before this deletion is \(o(n)\). For each fixed integer b, only \(o(n)\) remaining vertices lie on cycles of length at most b by local convergence. Delete all of them, at cost \(o(n)\) incidences for fixed D. The remaining nonempty graph has total positive deficit below 0.05 times its order, maximum degree D and girth greater than b. This contradicts [the cycle deletion argument at bounded degree](explicit_girth.md#deleting-cycles-by-scale). For precision, start there directly with \(\Phi-0.06|V|<-0.005|V|\). No high-vertex or order test is needed. For an arbitrarily large fixed D increase the starting dyadic scale b so
\[
              \sum_{t=b,2b,4b,\ldots}6(2Dt+1)2^{-t/256}<0.001 .
\]
This is the only upper-degree restriction in those deletion and tree estimates.

Consider a block P of F. Every bivalent of P is live by the unmarked minimum degree condition. In a finite block there are at least three bivalents. Indeed if \(b'\le2\) is their count, deleting one edge at each leaves a forest by §3. The cycle rank at order w satisfies \(1+(w-b')/2\le b'\), giving \(w\le4\). The two possible graphs on at most four sites both have a chorded square. In an infinite block there is a bivalent since every cycle has one by §3. Thus the nearest-live argument of §4 supplies infinitely many live sites there.

Choose a cycle C in P with the least number of bivalents of P. Choose one such bivalent x on it and let y be either site at circular distance \(\lfloor(|C|-1)/2\rfloor\) from x. The two arcs differ by one or two. We claim these arcs can be extended to give a switch from x to another live site t of P. If y is live use it. If not, it has a third edge in P. Follow this off C. A component of \(P-C\) reached this way either contains a live site, in which case take a path to it, or is finite by the nearest-live property. In the latter case a path goes back to a different site of C by 2-connectivity. A direct chord would also give such a path. The resulting ear has no bivalents in its interior since none are live there, and both endpoints on C have degree at least three in P. Thus its two cycles with the two C arcs partition the bivalents of C. Both contain at least one, contradicting the minimum choice. This proves the claim.

Retain a finite 2-connected subgraph S of P containing the two paths, and also a third distinct live site w of P. As in §4 this is possible by successive finite two-fans. At each of \(x,t,w\) choose one exterior incidence outside P. This produces a finite configuration of bounded order B with positive probability for some fixed B, since the event of a cycle has positive probability and one can take a countable union over B. More precisely we may ask for the root to belong to S, by the mass transport visibility of any equivariantly defined nonempty vertex set.

## 7. Finite transfer and a forest for each split component

Fix an integer L greater than \(2B\), to be increased after the other constants are fixed. In \(F_i\) call a cycle of length at most L short. Discard provisionally the edges on no short cycle and call those edges **free**. Split the other incidences at each physical vertex into equivalence classes generated by pairs together on short cycles. Make one copy of the vertex for each class, carrying those incidences. Write X for the split graph. These are the [short-cycle splitting rules](short_chorded.md#2-short-cycles-and-splitting), with no rank estimate assumed. All short cycles lift to X with their actual incidence classes. Each copy has degree at least two and
\[
                        |V(X)|\le |E(F_i)|\le cn .
\]

In F every exterior incidence chosen in §6 lies in a different class from the S incidences there, whatever fixed L we use. Indeed every cycle meeting P in an edge lies inside the same block. All incidences in S at one of its sites are equivalent by cycles of S itself. The event that the root belongs to such an S of order at most B, with each of its three chosen exterior incidences free or in a different class at that site, is a finite-radius test for fixed L. It only inspects cycles through sites of S. Thus for every fixed L, a proportion bounded below **independently of L** of the \(F_i\) vertices have this property eventually.

We may take at least \(\gamma n\) pairwise physically vertex-disjoint such subgraphs for some \(\gamma>0\) independent of L. Indeed a maximal disjoint selection has all the qualifying roots within distance \(2B\) of its union. By uniform integrability a fixed positive fraction of the vertices cannot be in that neighborhood of an arbitrarily small fraction. Here it is only the S vertex sets that must be disjoint. The outer ends of the witnessing incidences are unrestricted.

Call the selected S subgraphs seeds. Each lifts to a connected subgraph of X using exactly one copy of each of its vertices. This follows from its own 2-connectivity and \(L>B\). For each original vertex v count one role per copy in X and one per incident free edge. Call a copy a terminal if its physical vertex has at least two roles. The three selected sites of each seed are terminals. The following operation takes place on X, **before identifying copies**.

* Contract each lifted seed to one vertex within its own component. A contracted seed counts as a terminal.
* In each resulting component with at least two terminals, keep a tree spanning the terminals and having no nonterminal leaves. Use any spanning tree and trim leaves. A component with fewer terminals may be omitted.

We specify the exception count in the second rule. In a component of X of order at most L there are at least three bivalent copies. A simple cycle in that component projects simply. Otherwise split its projected closed trail into shorter simple cycles which lift on their own edge labels, impossible for a simple cycle of X. In a cycle using only copies of degree at least three, at each vertex a short cycle uses an edge of the projected cycle and another incidence at that copy. This follows by the first generating relation leaving the pair of incidences. As in [the short-ear argument](short_chorded.md#3-a-short-cycle-of-full-copies-gives-a-chord), this gives a physical chorded cycle of length at most \(3L\), impossible eventually. The degree-three-or-higher subgraph in this component is therefore a forest, and the same rank calculation as in §6 gives at least three bivalents. The possible square with a chord at order four projects with its chord, since its vertices project distinctly.

A bivalent copy failing to be a terminal corresponds to a physical bivalent and costs one of \(o(n)\) such sites. Hence components with at most one terminal **before** contracting seeds account for at most \(cn/L+o(n)\) omitted terminal roles in total. For the large components use the order sum bound and at most one role each. If contraction collapses all the terminals of a component into one seed, keep the seed itself even though no tree edges are needed. This loses no terminal role outside that seed and the external roles of its three contacts are unaffected. In particular no count is charged for an interior tree that becomes unnecessary in this way.


## 8. Return to the physical graph

Use the retained tree edges and **all free edges** at their true physical endpoints in \(F_i\). Take each physical seed as a cell with its internal graph S available, and each remaining used physical vertex as a singleton cell. Shared copies of the same physical vertex are now identified, including any further copies at sites inside a seed. Only one cell contains that vertex. Keep all retained edges as seams, provisionally allowing loops and parallel edges. Call this quotient Q.

There is no quotient cycle with k seams and \(Bk\le L\), including a loop or a parallel pair. It would lift to a simple physical cycle by any fixed turn within each visited seed. For a loop the two sites are distinct by physical simplicity, and the seam is different from all internal edges of S. With two parallel edges at least one of the turns uses distinct sites. Trivial turns at equal contacts are otherwise allowed. Thus the cycle is real, has length at most \(Bk\), and contains a seam. Being short, it uses no free edge and lifts to X. Within X contract the selected lifted seeds. Its surviving edges form a nonempty closed trail in the retained trees, which is impossible. In detail, any positive-length turn within S lifts using that seed's copies, so its edges all disappear under contraction. A trivial turn forces the two incident seam edges to have the **same copy** by shortness. Even if this was a different copy from the seed's at that physical vertex, no identification between different copies is needed in the lifted trail. Each seam edge has its own unchanged label, so the trail cannot cancel by going twice over a tree edge.

Thus Q is simple and has girth greater than \(L/B\). It is represented by physically disjoint connected pieces of order at most B and true seams. Any terminal role outside a contracted seed that was retained supplies an actual incidence at its physical vertex. It need not be the originally indicated incidence. Every free-edge role was retained exactly. Consequently, writing \(e_0=cn/L+o(n)\),

* At least \(\gamma n-e_0\) seeds retain their three exterior roles at \(x,t,w\), hence have degree at least three and the specified switch at \(x,t\). A chosen exterior role distinct from the seed's role cannot be contracted in some other seed because the seed vertex sets are disjoint. The role may be on another copy in the very same component of X, which still counts as an outside terminal in the contracted graph.
* At most \(e_0+o(n)\) cells have degree below two. For a singleton with at least two roles, a loss requires an omitted terminal. A singleton with just one role, if present and not an original low site, has a nonterminal copy in a retained tree, hence at least two retained incidences. For a seed with a loss the same omitted-role charge applies. Each omitted role is at only one physical vertex.

Take \(\alpha=\gamma/2\). First choose L so large that \(L>B F(B/\alpha)\) for [the priority bound](priority_quotient.md) and \(c/L<\alpha^3/30000\). Then take i sufficiently large for all the preceding fixed-L statements. The quotient has order \(n'\) between \(\alpha n\) and n, has at least \(\alpha n'\) good sites of degree at least three, and has at most \(\alpha^2 n'/10000\) sites of degree below two. The priority theorem gives a true dyadic cycle in \(F_i\), a contradiction.

This proves §1. In particular, the small-apex argument used no forced cycle in an augmented graph below a minimum order. Its only augmented witnesses were the forbidden simple paths between distinct real marks certified by physical same-length projection. This distinction allows both arbitrary degrees and arbitrary order. The conclusion remains a packing guarantee, with no proof here of the unrestricted conjecture.


The [independent audit](chord_quota_audit.md) records the transport and counting checks and an effective argument at any fixed maximum degree. The [finite controls](check_absolute_chord_quota.py) and [receipt](check_absolute_chord_quota.txt) check the terminal blocks through h=8, local tree partner tests, the split projection including repeated copies in one component, and the priority construction on small examples. They do not prove local convergence, the stationary recurrence, or the full theorem.
