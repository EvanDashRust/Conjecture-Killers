# A matching concentration bound for mixed physical pieces

30 December 2026 UTC. This extends [the variable-price concentration test](weighted_path_concentration.md) to arbitrary bare sites interspersed with small three-port pieces. Physical repeated contacts are allowed.

Take a finite simple subcubic quotient Q of order n with the physical pieces, seams and passage hypotheses of [the mixed quota](mixed_turn_quota.md#1-physical-result), of piece order at most B. Assume \(n\ge1\), \(B\ge2\), and no physical dyadic cycle. For integer \(b\ge2\) let
\[
              s=\lceil\log_2 b\rceil,\qquad
              D=10^{90}B^{14}(s+1)^2 .
\]
Cover Q by at most \(1.1n/b\) disjoint paths, each with at most \(2b\) sites. Take any matching on edges outside those paths. Count matching edges by the **unordered pair of their paths**, allowing a path paired with itself.

If the matching misses at most \(n/1000\) sites, some pair has more than \(b/D\) matching edges. Equivalently, for an arbitrary such system of paths and matching, more than \(n/1000\) sites are either unmatched or matched in pairs whose multiplicity exceeds \(b/D\). This follows by dropping the edges of all those high multiplicities.

Thus for any quotient 2-factor and complementary perfect matching there must be repeated concentrations at every common scale b up to the least factor order. Cut each factor member into path intervals of orders between b and \(2b\) by adjoining a remainder to one final interval. The conclusion applies to every such partition. In particular this works after contracting any collection of disjoint triangles in a cubic graph when the resulting quotient is simple and has the stated 2-factor. The vertices outside the contracted triangles can be left as singletons.

## Proof

Suppose the claimed pair does not exist with at most \(n/1000\) missed sites. Let m be the maximum multiplicity. Thus \(b\ge D\), since \(m\ge1\). Apply the [logical extraction](weighted_path_concentration.md#extraction) with these hypotheses, giving selected polygons of total order \(S>n/25\), and \(E>0.47 S\) links, some direct and the others via labels of order at most \(2b\). All links use distinct contacts, including those with a common label. The extraction uses no assumptions about turn prices. Each link receives its smaller polygon's dyadic scale \(t=2^j\ge b/2\).

Apply [the mixed price argument](mixed_turn_quota.md#2-baselines-tree-labels-and-scales) with
\[
        \lambda=10^{-6}/B^2,\qquad H=10^{22}B^4(j+1).
\]
Discard the links at marked contacts of sparse polygons as there, at cost at most \(\lambda S\). The assertion about deleting failing blocks and windows uses only the two bounds M on links per site pair and on occurrences of each label at one site, as in [the variable case](weighted_path_concentration.md#scale-tests). Specifically it suffices to have
\[
                   (4H+20)M\le 0.015\lambda t/32
\]
and every used label interior of order at most \(t/(10^6B)\). Indeed the smallest active block has at least \(\lambda t/32\) positions, and a label first hit can use at most its whole order. The pressure argument, physical baseline and sparse and dense options are unchanged. Hence all remaining weight can be charged either at \(3/8\) times the active orders or at \((4H+20)M\) per passive window.

For \(j\le2s\) take just the first actual edge from an active end of every assigned labeled link, as in the [original extraction proof](uniform_path_edges.md#5-applying-two-different-scales-of-the-test). Assign private labels, and split the final segments into additional passive windows. With windows of order at most \(\lfloor t/(128B)\rfloor\), there are at most \(540Bn/b\) passive windows, and \(M=10^{10}m\) suffices by the same short-block partition bounds. Thus
\[
       (4H+20)M\le10^{34}B^4(s+1)m
                \le\frac{10^{-56} b}{B^{10}(s+1)} .
\]
This is sufficient for extension, and the passive charge over at most \(3s\) such scales is below \(10^{-6}n\).

For \(j>2s\) the assigned labeled links are themselves usable since \(2b\le t/(10^6B)\). Use \(M=10^{10}b\) by the distinct-label bound of the extraction. Then
\[
       (4H+20)M\le5\cdot10^{32}B^4(j+1)b,\qquad
       \sum_{j>2s}\frac{j+1}{2^j}=\frac{2s+3}{2^{2s}}.
\]
Since \(b\ge D\), this gives the extension inequality at every such scale and passive charge below \(10^{-6}n\) in total, using at most \(260Bn/t\) windows at each scale.

Consequently \(E\le(3/8+\lambda)S+2\cdot10^{-6}n<0.47S\), impossible. This is a written consequence independent of graph order comparisons. It detects cells joined by many repeated seams at each scale without requiring actual high girth in any of the cells.
