# Distinct high sites or branching at a finite one-defect minimum

**Written result, conditional on the cited proof chain.** Suppose H realizes the unrestricted one-defect minimum N. Thus it is nonempty, simple, dyadic-free, has minimum degree two or more with at most one bivalent, and is of least order in this class. Break ties by edge count then prefer a bivalent. Count **vertices**
\[
                        k=|\{v:\deg_H(v)\ge4\}|.
\]
Fix a nonnegative integer r. Use [the rank recursion](effective_strings.md#4-application-to-the-one-defect-minimum-at-bounded-strahler-rank) and let \(u_r\) be the maximum size of a vertex-disjoint family of physical 2-connected subgraphs satisfying all three requirements.

* They are cubic except for two bivalent ports, and **every** site is cubic in H.
* Their port-edge completions, with the added marker as root, have [Strahler rank](cut_branching.md#decomposition-and-connectivity) exactly r.
* Their orders are at most \(P_r\) of the recursion.

There is a computable \(F_r\), with unevaluated finite searches, such that
\[
                        N\le F_r(1+k+u_r).                        \tag{1}
\]
This removes the entire string term of [the scale alternative](rank_or_exterior.md) for this purpose. Arbitrarily long series of bounded blocks do not create a third way around (1). The theorem gives no absolute contradiction at a single finite N. The constants depend on r, and the argument does not bound k or the unweighted branching rank. In particular increasing r until a packing is empty does not give a universal bound.

The [unrestricted transfer](unrestricted_anchor.md) gives the same form of bound at the actual least minimum-degree-three counterexample, with k and the packing measured there. Its order comparison is separate. The proof below itself needs only order minimality and 2-connectivity, so it also applies at N without the final tie-breaks.

## The finite reduction

Use [effective strings, sections 5–6](effective_strings.md#5-arbitrary-high-degrees-with-a-charged-incidence-term). Write \(b=\max(4,P_r)\), \(Q=64(b+1)^3\), \(W=2(bQ+1)+Q\). Let \(D=D_b\) be the returned skeleton coefficient there. Assume N strictly exceeds all comparison thresholds through rank r including \(H_b\) in that note, \(3Q\), and four. They will be absorbed in the final bound. Let Z include the high sites, the possible bivalent, the sites of a maximal packing as above and padding to at least three sites. Write
\[
                 z=|Z|\le k+4+b u_r .
\]

Take the maximal nonempty sets outside Z with at most two distinct exterior neighbors in H. Use the multigraph R of the cited reduction, now calling only the sites off Z and **outside** all the maximal sets anchors A. We recall the details needed here.

* The maximal sets are disjoint and nonadjacent, each with two distinct exterior labels. A component of a maximal set sees both. Keep one logical link for each component with those labels as ends, as well as every ordinary edge between sites in \(A\cup Z\). The link represents actual passages. At either label there are at most two edges into the whole maximal set by the strictly smaller one-defect comparison on the two labels and that set, pruning a possible leaf label. The omitted padding guarantees strict decrease.
* Every nonempty subset of A has at least three distinct exterior neighbors in R. Otherwise enlarge by the interiors of all incident links, contradicting maximality. Thus an anchor has three distinct logical neighbors and exactly one physical incidence per link at it. Parallel links can occur only within Z. Every logical link lies on a circuit, using [2-connectivity and the padding](effective_strings.md#5-arbitrary-high-degrees-with-a-charged-incidence-term).
* Trim a label with only one contact to the component by moving its end to its neighbor. The resulting two-bivalent graph is a series of disjoint 2-connected cubic-except-two-port blocks with single joining edges. Its ports are distinct, and the block assertion follows from 2-connectivity of the port completion and the degree bound. No block has rank above r. A lowest descendant of rank at least r inside such a block would have rank r, be proper, and avoid the two root terminals. By the recursion it would have order at most \(P_r\). It would therefore avoid Z and enlarge the packing, as proved in [section 6](effective_strings.md#6-effective-packing-with-the-rank-fixed-by-the-caller). So all blocks here have order at most b. They satisfy the constituent tests of [unbounded strings](unbounded_strings.md#statement) through the stated comparison thresholds.

On \(G=H-Z\) use a mark at every site with at least one neighbor in Z. Thus G is subcubic. Its off-anchor components adjacent to anchors have the [required string forms](anchored_geometry.md#geometry). For both ends in A the labels are trimmed, with the whole string intact. For one such end and a Z label the other terminal edge may have been trimmed, leaving its inward tip marked, or the Z site was itself a port of the last block. In the latter case just the last block loses one vertex, leaving a connected terminal fragment of order at most b. All marks of the string are at the far end as stipulated. Direct edges to Z just mark the incident anchor. We do not prescribe any form for components seeing no anchor.

### Positive anchor fraction when Z is small

With \(p_e\) the number of constituent blocks on a link, zero for a direct edge, the circuit cost calculation in section 5 gives
\[
     \sum_e p_e\le W|E(R)|,\qquad
                 N\le |A|+z+bW|E(R)|.
\]
Here each circuit in R lifts by disjoint physical passages. The constant W uses joining cost at most \(p_e+1\), even on a link having untrimmed ends. The first inequality averages over uniform even edge sets, where every link occurs with probability one half.

At least half the links have \(p_e\le2W\). Each such link has a passage of power length at most \(l=2bW+1\). Use one on a direct edge, or two at a common interior neighbor of the labels. Otherwise identify its two exterior labels on the graph consisting of just this component and its incident edges. There is no edge between the labels in this graph, and no common interior neighbor. It stays simple. The merged vertex has degree at least two, all others have degree three, and at least one vertex has been saved relative to H. A forced dyadic cannot be wholly internal and must open at the merged site to **different** physical labels, since using just one label would already give a dyadic in H. This proves the passage assertion.

For each fixed chosen power p, these links give a simple dyadic-free graph on \(A\cup Z\). A repeated pair at \(p\ge2\) gives a physical cycle of length \(2p\), and a circuit in the simple graph lifts with multiplier p. At price one simplicity is literal. If \(|A|+z<N\), each of these graphs is 2-degenerate by N. If equality holds the required volume bound is immediate without using that argument. Thus in all cases, setting \(J_0=1+4bWl\), we have
\[
                       N\le J_0(|A|+z).                            \tag{2}
\]
Indeed in the strict case the link count is at most \(4l(|A|+z)\). This charges each **distinct** high site only once in the base count. No bound on the original sum of degrees at high sites is needed.

### Expansion of anchors

For any finite set U of unmarked sites of G,
\[
                 |U\cap A|\le 9D|\partial_G U| .                  \tag{3}
\]
Keep \(U\cap A\) and just the logical links between these sites whose entire expansion lies in U. Let q count the missing incidences of this retained skeleton. Then \(q\le3|\partial_G U|\), charging each loss to a first exterior site on a passage. No first exit is in Z since U is unmarked. An exterior anchor pays at most three by physical degree. An exterior nonanchor belongs to a single link with at most two directions.

For any connected component P of this skeleton let \(q_P\) be its missing incidence count. It is at least three by the distinct-neighbor property of R. Complete P by a \(q_P\)-cycle with one private spoke per missing incidence. This is simple cubic and 3-connected. In fact after deleting j old sites, \(0\le j\le2\), any surviving old component has at least \(3-j\) distinct R neighbors outside it other than those deletions. Each supplies a different omitted incidence in P assigned a distinct cycle site. With at most one cycle deletion the remaining cycle is connected, and with two, P is intact and every surviving cycle fragment sees P. Delete all \(2q_P\) added edges. The surviving old links between anchors expand to the actual strings of whole bounded blocks, and satisfy the effective skeleton theorem since \(N>H_b\). Its bound gives
\[
                |P|\le D(1+2q_P)\le 3Dq_P .
\]
Summing proves (3).

## A finite test on balls

Here is one algorithm to turn the law exclusion into a finite implication. In particular the argument is **not** taking a sequence of actual global minima. Write \(C=9D\), \(\gamma=1/(2J_0)\). For \(t=3,4,\ldots\) form the following rational feasibility program. Its parameter \(\sigma\in[0,1]\) models \(z/N\). Use nonnegative masses on rooted finite induced balls of radius t of maximum degree three, with total mass \(1-\sigma\). Use a separate Boolean decoration for A in addition to the marks M for Z incidences, allowing overlap. Also use one flag per power of two \(2\le p\le t+2\) at each site. These tables are finite, with ball order at most \(1+3(2^t-1)\).

1. Require root anchor mass at least \(\gamma\). For \(1\le j\le t\) require mass of root anchors with no M site within distance \(j-1\) at most \(C/j\).
2. Use rows 1–3 and 6 of [the ball certificate](boundary_certificate.md#one-rational-program) at original degree three, with flag bounds \(2(p-1)\sigma\) for each p separately. Thus every ball is dyadic-free. At full stars, M records loss from degree three and loss at least two requires flag two. For \(p\ge4\) a length-\((p-2)\) simple path between different M sites must meet flag p. No one-defect dyadic-free graph of order at most t embeds after zero or one vertex deletion in the ball. Use every mass transport equality for decorated cylinders on ordered pairs in balls of radius at most \(\lfloor t/2\rfloor\).
3. Test (3) for every unmarked set of sites at depth strictly below t. Also require each fully visible component off A with adjacent anchors to have the string form in [the geometry](anchored_geometry.md#geometry). Here fully visible means that all sites of the candidate component have their entire stars in the ball, as certified at depths less than t, and all nonanchor neighbors belong to the component. This is a finite type test including the constituent menus. Test every connected set of nonanchors in the ball for at most two distinct adjacent anchors, even if the set itself is incomplete.

Suppose \(N>t,\ \sigma=z/N\le\gamma\). The actual balls in G with masses divided by N satisfy the program. Equation (2) gives the anchor mass. For the tail test sum (3) on the j sets at distance at least \(i=1,\ldots,j\) from M. Their outside layers are disjoint, even if some components have no marks. For flag p take a maximal packing of p-edge paths between distinct Z sites with pairwise disjoint interiors in G, and flag the interiors. Repeated pairs would give a dyadic. The simple graph on Z with one edge per such passage is dyadic-free by lifting with multiplier p, hence has at most \(2z\) edges by N. All multiple incidences are covered at two. An uncovered marked path of the tested length extends either to a physical dyadic or to an additional member of the packing. The one-defect tests are legal because \(t<N\), regardless of the positions or connectivity of the images. The mass transports are direct double counts. The preceding reduction gives the remaining restrictions.

Stop at the first t for which \(\sigma=0\) is infeasible. Indeed if feasible at unbounded t, pass to a diagonal limit on every fixed radius and initial flag set, [as for a single degree cutoff](boundary_certificate.md#termination-via-two-different-limits). Its degree bound is three, so the limiting rooted component is unimodular by the transported cylinder equalities. Each fixed flag has zero root mass and hence occurs nowhere almost surely. Every vertex has degree three counting one extra incidence for a mark. Adding one common apex at all marks preserves dyadic exclusion, by the path tests at each power. All finite comparisons (T) pass, and every finite set of unmarked sites satisfies (3). Anchors have positive probability and see a mark almost surely by the tail bounds. On the event of an anchor, the off-anchor components are finite. Otherwise infinitely many sites of one of them can each send a unit shared by at most two adjacent anchors, impossible by mass transport and visibility. All these finite components obey the string tests. This contradicts [the anchored marked-law exclusion](anchored_geometry.md#no-anchored-marked-law), proving termination.

If the returned program is infeasible even with \(\sigma\) free use \(\delta=\gamma\). Otherwise let \(\delta\) be the smaller of \(\gamma\) and the positive minimum of \(\sigma\) in this program. Compactness and rational linear programming give a positive computable rational. For any H above all the stated integer cutoffs including the returned t, we now have
\[
                   N\le z/\delta\le (k+4+b u_r)/\delta .
\]
Taking \(F_r\) at least all the cutoffs and \(\lceil (4+b)/\delta\rceil\) proves (1) even below the comparison thresholds.

## What this leaves

At each **fixed** r a large finite witness must pay for its order with distinct high sites or disjoint bounded bodies of that exact rank. In particular one cannot evade the rank conclusion solely by routing many incidences through very few high sites, even using unbounded strings of bounded pieces. The argument uses private price intervals, marked path localization and positive density of anchors. It is a written proof relative to those inputs, with no execution of the rational searches, no standalone numerical ceiling for N, and no formal certificate. Neither (1) nor a bound on a qualifying core is an exhaustion of the remaining finite cases.
