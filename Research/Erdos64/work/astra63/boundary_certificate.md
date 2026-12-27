# Finite boundary certificates without a degree bound

This adapts [Vivian 281, sections 1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/0ed783dfc3651b185f9e30b8e7db5a1d419b3b80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-281.md). The finite certificate now concerns **expansion away from a boundary** at arbitrary degrees. The common original degree counts across all cutoffs are essential. No fixed maximum distance to the boundary is required.

This is a **termination proof** conditional on [the boundary theorem](physical_gap_boundary.md), the marked component arguments and their written dependencies. It does not report an evaluated coefficient for the numerical core gap. The [local control](check_boundary_tables.py) tests the bookkeeping only. The [independent review](effective_review.md) also audits the two limits. [Vivian 282, section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/13ebd74b99c8b1d77cf1c02d58c77d87e179ffb9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-282.md) independently gives the bounded-degree no-law step with the expansion test. The shared histogram and interior flags below handle unbounded degrees.

## Result

For positive rational \(\rho\) and integer \(A\ge1\), the following constants \(C,k\) are computable from these parameters. Let X be a nonempty finite simple dyadic-free graph on n sites. Let Z contain all sites of degree below three and suppose
\[
    |\partial_X U|>\rho |U|\qquad
       (\varnothing\ne U,\quad U\cup\partial_X U\subseteq V(X)-Z).       \tag{G}
\]
Assume \(|E(X)|\le An\) and the following sparsity condition. For any Y and any power \(p\ge2\), any family of p-edge paths between distinct Y vertices with pairwise disjoint interiors outside Y has size at most \(A|Y|\). Assume also that no one-defect witness of order at most k embeds as a subgraph of \(X-Z\) after deletion of at most one vertex of **the witness**. Then
\[
                                 n\le C|Z|.                           \tag{1}
\]
This replaces the order-dependent comparison in the boundary theorem by an effectively bounded one.

At an actual order minimum N, m or M with edges minimized second one can take \(A=2\). Removing one edge leaves a 2-degenerate graph. Otherwise its minimum-degree-three subgraph would violate the order minimum or the edge tie-break. Thus the original edge count is at most \(2n\). For any nonempty path family, \(|Y|<n\). The simple pair graph is dyadic-free by exact lifting with multiplier p. Repeated pairs would give a \(2p\)-cycle. A nonempty 3-core in the pair graph is a smaller forbidden graph. This gives the second sparsity assertion. For general graphs one may instead supply a uniform hereditary linear edge bound for all dyadic-free graphs. We do not need its numerical value for the coefficient at a minimum.

## The prohibited law

There is no connected unimodular marked rooted graph L satisfying all the following conditions almost surely.

* It is locally finite with finite expected root degree. Each vertex has degree at least three counting one extra edge for a Boolean mark. There is a mark somewhere in the root component.
* Adding a common new vertex z adjacent to **all** marks gives a dyadic-free graph \(L^+\).
* Every finite one-defect comparison after at most one deletion is excluded in L.
* Every nonempty finite set U of unmarked sites has \(|\partial_L U|>\rho |U|\). Its neighbors may be marked.

Indeed a finite L is impossible using it alone for at most one mark and adjoining z otherwise. The marked argument of [the unique block proof](unique_block.md#proof), [two ends](two_ended_marks.md) and [many ends](many_ends.md) gives a unique one-ended infinite block and finite attached groups. By [exhaustion for all gcds](one_end_marks.md#exhaustion-by-invariant-sets-with-finite-components) there are increasing invariant sets tending to all of L, with finite induced components.

For any such finite component W use the finite subgraph of \(L^+\) on W and its L neighbors, retaining every L edge incident at W and the edges from marks in W to z. Include z even if isolated. Take \(\partial_L W\) and z as the boundary. Every W site has degree at least three with these edges. A set whose closed neighborhood misses this boundary consists of unmarked sites with unchanged L stars, giving (G). Every test of the finite [boundary theorem](physical_gap_boundary.md) is available since the interior is physical in L. Denote **that theorem's unevaluated constant** by \(C_\rho\). It follows that
\[
                     |W|\le C_\rho(1+|\partial_L W|).
\]
Divide by \(|W|\) and average at a selected root, taking zero at unselected roots. The expected edge boundary divided by size equals the expected number of edges from a selected root to unselected neighbors, by distributing this count within each component. This tends to zero by integrability and exhaustion. It dominates the distinct-neighbor term. The reciprocal size term tends to zero because the connected graph is infinite. This contradicts the displayed estimate.

This step does not assume L is approximated by finite graphs. It applies the finite theorem to finite subgraphs of the augmented law. The proof of that theorem is independent of the certificate construction and of the no-law conclusion.

## One rational program

Let \(R\ge3\) be an integer. Use **all** cutoffs \(3\le d\le R\) at once. Masses are divided by n, including the masses of surviving sites. Use shared nonnegative variables \(\sigma,c_3,\ldots,c_R\), and write
\[
 \sigma_d=1-\sum_{j=3}^d c_j,\qquad
 0\le\sigma\le1,\qquad 0\le\sigma_d-\sigma\le \frac{2A}{d+1},
 \qquad\sum_{j=3}^R j c_j\le2A.                                    \tag{2}
\]
Here \(\sigma\) models \(|Z|/n\) and \(c_j\) counts sites of original degree j off Z. At cutoff d the exterior is
\[
 Y_d=Z\cup\{v:d_X(v)>d\}.
\]
We impose no quota on edges ending at those removed sites.

For each d use nonnegative masses on finite rooted induced R-ball types of simple graphs of maximum degree d. Each site carries

* an original degree \(j\in[3,d]\),
* a Boolean mark,
* a Boolean flag for each power \(2\le p\le R+2\).

Types can be enumerated up to permutations using the order bound \(1+d\sum_{i=0}^{R-1}(d-1)^i\). Including types that cannot extend does not harm the argument. For each \(j\le d\) the sum of masses with root of original degree j must equal the **same** \(c_j\) in (2). Total mass in this table is \(1-\sigma_d\). Impose the following restrictions.

1. The whole ball is dyadic-free. At every site of depth strictly less than R the ordinary degree is at most j, the mark records strict inequality, and a loss of two or more requires the flag for \(p=2\).
2. For each \(4\le p\le R+2\) in the power list, every simple path of length \(p-2\) in the ball between distinct marked sites contains a site with flag p. The root mass carrying flag p is at most \(A(p-1)\sigma_d\) for **each** power, including two. No factor exponential in d or R multiplies this budget.
3. No dyadic-free one-defect graph of order at most R embeds as a subgraph of the ball after deletion of at most one of its sites. This can be tested by a finite enumeration of graphs and injections. Include disconnected images.
4. Every nonempty unmarked subset of the sites of depth less than R satisfies the strict outside-neighbor test (G) computed within the ball. Its outside neighbors are all visible. Strict inequality with rational \(\rho\) is just a finite test on the type.
5. For every \(1\le j\le R\) the mass of roots with no mark within distance \(j-1\) is at most
\[
                         (1-\sigma_d)(1+\rho)^{-j}.
\]
6. Include the mass transport equalities of [Vivian 281](https://github.com/EvanDashRust/Conjecture-Killers/blob/0ed783dfc3651b185f9e30b8e7db5a1d419b3b80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-281.md) on the full decorations. For every \(0\le t\le R/2\) and every t-ball type with one additional distinguished site at distance at most t, let h be its indicator on ordered pairs. Impose
\[
            \sum_\alpha x_{d,\alpha}\sum_v
                    (h(\alpha,o,v)-h(\alpha,v,o))=0 .
\]
In the reversed term the ball needed is inside distance \(2t\). Indicators ignoring some flags are sums of indicators of fully specified types.

**Why a finite graph gives a feasible point.** Use the actual balls in \(X-Y_d\). Mark every site seeing \(Y_d\). Separately at each p take a maximal family of paths from the sparsity assertion and flag their interior sites. Price two covers all multiple incidences. For a longer tested path missing its flags, extend by label edges. Equal ends give a physical simple dyadic, different ends extend the packing. Thus the path restriction and the cost are both valid. An unmarked tested set retains all its original neighbors outside \(Y_d\), so (G) applies. Roots in the tail test are exactly the vertices farther than j in X from \(Y_d\). Each tail set has boundary contained in the preceding layer, and (G) is legitimate since \(Z\subseteq Y_d\). This gives row 5. The transports are finite double counts. Row 3 is the only one using the bounded witness test. It is enough that the graph pass this test through R.

## Termination via two different limits

Suppose the programs with \(\sigma=0\) were feasible for arbitrarily large R. Pass to one subsequence on which every fixed \(c_j\) converges. Write \(m_d=\sum_{j=3}^d c_j\) using the limits. By (2), \(m_d\to1\) and \(\sum j c_j\le2A\).

**First hold d fixed.** For every sufficiently large fixed d we have \(m_d>0\). Normalize that table by its total. Take a diagonal subsequence for each fixed ball radius and finite initial list of flags at every such d. This uses compact finite probability simplices at fixed d. Restriction of balls is consistent since each larger table itself induces all smaller-radius marginals at that d. They give a random connected rooted graph \(L_d\) of maximum degree d, with countably many flags. For instance use compatible finite ball types by taking the conditional distributions of successive refinements, and assemble representatives by extending the earlier isomorphisms. The mass transports for every fixed ordered cylinder pass in the limit and then give unimodularity by monotone classes and distance truncation. All fixed local restrictions hold throughout the component. For every fixed p the flag mass at the root is at most \(A(p-1)(1-m_d)/m_d\). We do not assume that the graphs obtained at different d project to each other.

**Then let d grow.** This is where the common histogram matters. For \(m_d\ge1/2\),
\[
 \mathbb E_{L_d}\big[\,j(o)\mathbf1_{\{j(o)>B\}}\,\big]
             \le 2\sum_{j>B}j c_j \ \longrightarrow 0
                  \quad (B\to\infty)
\]
uniformly in d. The same holds for ordinary degrees. Consequently fixed balls have tight orders, and fixed neighborhoods of events with vanishing root probability have vanishing probability too. Here are details. For a set E of rooted types of small probability, the probability the root has a neighbor in E is at most
\[
         \mathbb E[\deg(o)\mathbf1_E]
\]
by mass transport. Uniform integrability makes this uniformly small, and one can iterate for every fixed radius. Apply the same estimate to sites with original degree beyond B. If a ball and its predecessor levels avoid those sites, its order is bounded in terms of the radius and B. This proves both assertions without a second-moment hypothesis.

Pass to a locally finite limit of these decorated laws. The root mean degree is finite. Unimodularity passes by first restricting ordered transports at distance t to pairs where **both** endpoint balls of a sufficiently large fixed radius have order at most L. The corresponding local sums are bounded. Increase L and use the same cylinder argument. A fixed flag p has limiting probability zero in every fixed ball by the neighborhood estimate. Thus every site loses at most one incidence and the Boolean mark restores it. Every marked path of price \(p-2\), \(p\ge4\) dyadic, is forbidden. A cycle through a fresh common z would give just such a path, and a bare dyadic was forbidden directly. All finite comparison tests and all finite unmarked expansion tests transfer, since a violation lies in a ball of finite radius. The normalized tail bound in row 5 implies that marks occur somewhere almost surely. This is precisely the prohibited law.

**Extracting constants.** Enumerate R and stop at the first infeasibility with \(\sigma=0\). The preceding proof guarantees termination. With \(\sigma\) free the program is nonempty by putting all mass in the boundary. It is a compact rational polytope, so its minimum \(\delta\) of \(\sigma\) is positive and rational. Finite vertex enumeration with exact Gaussian elimination suffices. Use \(C=\lceil1/\delta\rceil\) and \(k=R\). The constants need not include any constant from the contradiction argument. Finite feasibility tests and an LP dual can also be used to certify a particular choice. Individual tables with unrelated degree distributions would not justify the second limit.

## Consequences for the proof map

* With \(A=2\) and \(X\) an actual minimum, use the comparison only when the order is above R for N or M, or above \(2R-1\) for m. Below those thresholds the total order itself is bounded. These are conditional uses of the output of a terminating program. We have not evaluated R for small \(\rho\).
* For the [ordinary physical packing](physical_core_packing.md), take \(\rho=2^{-72}\), \(K=2^{2^{64}}\) from the [explicit arithmetic proof](explicit_core_cutoff.md). Set \(B=\max(k,2811)\). Take as Z the sites of degree below three, a hitting set for actual cores through K and a hitting set for supports of witnesses through B. The localized gap gives \(b(X[U])>\rho |U|\) for each nonempty U off Z. The contact calculation implies (G). The program thus gives the packing inequality there with computable \(C,B\), conditional on the stated sparsity parameter. At \(N>2811\) and \(m>5621\) a physical core already exists even below the new comparison cutoff. This permits the same order split using \(\max(2C,2B)\) for the coefficient of a hitting set at these minima.
* For the [matching alternative](matched_shores.md) with a prescribed rational parameter a, use \(\rho=1/(3a)\). When the indicated sparsity tests and the comparison through R hold, (1) applies once the alternative's geometric argument gives (G). If using only this bounded comparison, the small shore comparisons in that argument must be justified as well. At an actual one-defect minimum they are. The embedded-loss value of a itself is **still unevaluated**, with a [separate terminating search](effective_embedded_loss.md) now available. No known bound here eliminates the case of many mutually disjoint pieces.

### What is finite and what remains open

The proof makes the dependence on a prescribed expansion parameter effective at arbitrary degrees. It does not show that a constant is small enough for a separate counting argument, such as the reciprocal fraction of selected ports in a particular packing. Nor does it supply a contradiction when the boundary has positive density. The unresolved comparison is at one finite minimum.

### Finite accounting check

Run `python -B check_boundary_tables.py` and compare [the receipt](check_boundary_tables.txt). At radius six it uses all labeled square-free graphs of orders one through six with every permitted choice of the exceptional sites, and additional trees and graphs with one odd cycle. It checks 84,136 degree tables including all 504,816 distance rows. The transports use vertex names as well, a refinement of the actual isomorphism tests. The order-six comparison filter follows already from the neighbor-pair bound. The 13,484,471 split counts and 96 arithmetic instances concern [the closed-region proof](closed_region_cutoff.md). These are finite consistency checks. They solve no LP and do not enumerate to the calculated outer ceiling.
