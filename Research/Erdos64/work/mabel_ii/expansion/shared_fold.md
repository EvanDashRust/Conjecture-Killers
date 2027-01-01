# One global fold with degree damage paid at the deleted sites

1 January 2027 UTC. The [quantitative physical partition](expander_partition.md#1-partition-statement) permits a single fold of a sparse label set across an entire graph. This uses all powers at once. The actual vertices having to be set aside admit a power saving with exponent \(1/4\) up to a logarithm. A second threshold argument pays for their incident edges, even when a few of them initially have very high degree. The result reduces concentration of edges at a sparse boundary to a **finite, single-apex, low-defect** problem.

## 1. Uniform folding over all the remaining components

Let n and N be the unrestricted and one-defect minimum orders as in [the exact reduction](../../astra63/terminal_comparison.md#exact-reduction), with both infinite when appropriate. Take a finite nonempty simple dyadic-free graph G of order \(g\le n\), with d vertices below degree three. If both orders are finite then \(g\le2N-1\), so the physical partition applies. Let \(H\subseteq V(G)\) be any set of h actual labels. For \(2\le s<g\) integer, there is a set \(T\subseteq V(G)-H\) such that
\[
 |T|\le C\left(g\,s^{-1/3}\ln(2s)+d(g/s)^{1/6}\right)+4(s+1)h,
 \qquad C=2^{340000}.                                           \tag{1}
\]
Write \(U=V(G)-(H\cup T)\). Its components have at most s vertices each. Keep G[U], replace **all** the H ends of the edges from U to H by one new site y, and keep no edge between labels. The graph thus formed is simple and dyadic-free. Every surviving ordinary site has its full number of original incidences, except for edges into T. There is no license to use two incident edges at y to join different original labels on a real path.

Indeed choose the cut Y from [the partition](expander_partition.md#1-partition-statement) with just the d low sites marked. On \(G-(H\cup Y)\) take a maximal family of paths between different sites of H, meeting H only at their ends, with every interior vertex in this remaining graph. Require disjoint open interiors, and power lengths \(P=2,4,8,\ldots\). Each \(P\le s+1\). The fixed-price projection gives at most \(2h\) members at each P. Indeed a duplicate gives a simple physical \(2P\)-cycle, and a dyadic circuit at that price lifts simply. The nonempty projection is strictly below n because some interior vertex was omitted, hence 2-degenerate. Add the union of the interiors to \(Y-H\), obtaining T. Since the sum of all powers through \(s+1\) is at most \(2(s+1)\), (1) follows.

A duplicate after folding gives a new price-two path disjoint from all chosen interiors. A new dyadic using y opens to an additional path between distinct labels, since a return to one real label would have been forbidden originally. Neither is possible by maximality. Components were only further cut down. This proves the assertion.

When \(d\le1,\ 1\le h\le g\), choosing \(s=\lceil(g/h)^{3/4}\rceil\) or taking T to be the whole complement in the bounded-ratio or tiny-order cases gives
\[
                  |T|=O\big(Cg(h/g)^{1/4}\ln(2g/h)\big).
\]
In particular the incidence count of the initial labels need not be small to make \(|T|=o(g)\). Using instead [the strict exponent](expander_power_partition.md#1-result) with \(a>1/3\) there and \(s=\lceil(g/h)^{1/(1+a)}\rceil\) gives \(|T|=O(g(h/g)^{a/(1+a)})\), with unevaluated coefficient. Indeed the second partition term for \(d\le1\) is at most \(g s^{-a}\). The [per-component name bound](../../astra63/all_boundary_names.md) is complementary, as it preserves the distinct labels.

## 2. Empty-in-mass degree bands

For the rest take \(d\le1\). We use \(\sum_v d_G(v)\le4g\). For \(g<n\) the graph is 2-degenerate. At equality a vertex of degree at most three exists, since otherwise deleting one vertex would give a smaller nonempty minimum-degree-three graph. Deleting it leaves a 2-degenerate graph strictly below n. The one-defect minimum with a bivalent also has the degree bound.

Fix rational \(0<\alpha\le1\) and \(0<\gamma\le\alpha/8\). Set
\[
 \tau=\alpha\gamma/16,\qquad k=\lceil4/\tau\rceil,\qquad
 D_0=\left\lceil\max\{2^{400000},1/\tau\}\right\rceil,\qquad
 D_{j+1}=D_j^{16}\quad (0\le j<k).
\]
Assume there is a set H with
\[
           h\le g/D_k,\qquad \sum_{v\in H}d_G(v)\ge\alpha g.    \tag{2}
\]
Thus \(h\ge1\) and \(g\ge D_k\). The k bands \((D_j,D_{j+1}]\) are disjoint. For some \(D=D_j\), \(j<k\), the sum of degrees of sites in that band is at most \(\tau g\).

Enlarge H to \(H'\) by including every site of degree greater than \(D^{16}\), so \(h'=|H'|\le5g/D^{16}\). Apply §1 with \(H'\) and \(s=D^{12}<g\). Then
\[
             |T|\le g/D^2,\qquad
             \sum_{v\in T}d_G(v)\le g/D+\tau g\le 2\tau g.      \tag{3}
\]
For the first estimate divide by g and use \((g/s)^{1/6}/g\le D^{-4}\), \(4(s+1)h'/g\le40D^{-4}\) and
\(C(\ln(2D^{12})+1)+40\le D^2\) for \(D\ge2^{400000}\). The second estimate splits at D, since no vertex of T can exceed \(D^{16}\). This is the reason for choosing the upper band endpoint **before** computing the separator. Treating all sites of T as if they had degree at most D would not be valid.

## 3. Finite reduction of the shared incidence burden

After the fold let \(W_i\) be the components on the ordinary sites U. Put \(m_i=|W_i|\), \(q_i=|N(y)\cap W_i|\), and use \(X_i\) for \(W_i\) with y and its \(q_i\) actual incidences if \(q_i>0\). Let \(f_i\) count the sites of \(W_i\) of degree below three in \(X_i\). We have
\[
          \sum_i f_i\le1+2\tau g\le3\tau g,\qquad
          \sum_i q_i\ge\alpha g-4h'-2\tau g\ge\alpha g-3\tau g .
\]
For the second inequality at most \(4h'\) of the counted incidences in (2) have both ends in \(H'\), by degeneracy at the smaller order \(h'\). The loss on T is bounded by (3). There are no duplicates at y. When every site in \(H'\) is high and high sites are independent there is no internal loss at all.

Discard the components with \(f_i>\gamma m_i\). They cost at most \(3\tau g/\gamma\) in total ordinary order. Those with \(q_i<\alpha m_i/2\) cost at most \(\alpha g/2\) in total q. Consequently a family with summed q at least \(\alpha g/4\) survives. Each member has
\[
 \boxed{
      2/\gamma\le m_i\le D^{12},\qquad
        q_i\ge\alpha m_i/2,\qquad 2\le f_i\le\gamma m_i .
      }                                                         \tag{4}
\]
Indeed \(m_i+1<N\) since \(g\ge D^{16}\) and \(g\le2N-1\). There must be at least one low ordinary vertex. If all ordinary sites were full, an apex of degree one could be pruned at a cost of just one loss. An apex of degree at least two would already leave a one-defect example. Hence \(m_i\ge1/\gamma\), so \(q_i\ge4\). A single low ordinary vertex, if a leaf, can be pruned at the same price of one loss, since \(X_i\) is connected and has at least five sites. A bivalent would already violate N. This proves (4).

The ordinary vertices of \(X_i\) have degree at most \(D^{16}\). In a minimum, minimizing edges second, every ordinary neighbor of y has degree at most three if H consists of high sites. No two high ordinary vertices are adjacent. In this case (4) is a reduction with high-vertex independence in the **whole** folded graph. For a general H one may instead retain just its high sites in (2) at loss \(3h\) in the incidence lower bound, with a corresponding change of \(\alpha\).

These finite tests are additional necessary conditions for concentration. For any fixed parameters, excluding the indicated \(X_i\) at every one of the finitely many thresholds in (4) would rule out (2) at **all** orders under the guard. No such exclusion is presumed. In particular it is unreasonable to use the very large displayed cutoffs for a direct census without structural compression.

## 4. A sequence version with uniform integrability

In a proposed sequence of growing minima with sets of \(o(g)\) labels carrying at least \(\alpha g\) total incidences, one may pass to a subsequence and absorb additional high labels into a single apex so that

* just \(o(g)\) vertices and \(o(g)\) ordinary incidences are lost besides the fold itself,
* all components of the ordinary part have order \(o(g)\),
* the apex has at least \((\alpha-o(1))g\) different ordinary neighbors,
* the ordinary degrees are uniformly integrable in the folded graphs.

For precision, take subsequential limits of the original normalized degree sums **at each individual degree**. Their total is finite by the global degree bound. On a diagonal choose \(D\to\infty\) so slowly that \(hD^{16}\le g\), \(D^{16}=o(g)\) and the actual normalized histogram through \(D^{16}\) differs from the limit histogram there in summed absolute error \(o(1)\). Then the band \((D,D^{16}]\) costs \(o(g)\) incidences. Section 2 applies with \(\tau=o(1)\) increasing it as necessary to cover \(1/D\). The full tail above any fixed degree A off the apex is bounded, in the upper limit, by the limiting histogram sum above A, which tends to zero. The first loss count excludes incidences preserved by renaming their other ends. This version produces actual finite graphs with a common apex **simultaneously at every price**.

This reduction tests the concentration escape. It leaves open the case of a large component with one repeated apex and a small, nonzero supply of damaged ordinary sites, as well as the separate case with no concentration.

[Structural controls](shared_fold_check.py) and [receipt](shared_fold_check.txt) test the simultaneous projection on 36,292 graph and cut combinations, two orders of selection on a tree, and a failed direct identification with a duplicate and two dyadic cycles. They also check the threshold arithmetic in §2 and retention at 9,300 rational parameter pairs. Run `python -B shared_fold_check.py` here. The partition theorem is a written input.
