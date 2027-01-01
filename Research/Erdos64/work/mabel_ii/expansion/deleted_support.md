# Cycle rank after deleting shared vertices

1 January 2027 UTC. The [support estimate](minimum_support.md) has a version with arbitrary deleted labels. The loss is charged for the labels themselves only once across every simultaneous connection. We also give a bound on a price gap of a genuine terminal menu, with no assumption about the chords remaining in the original metric.

## 1. Surjectivity on the remaining graph

Take a finite simple dyadic-free G of order \(n\le2N\), \(Y\subseteq V(G)\) of size h, and write z for the number of sites of \(G-Y\) that had degree below three **before** deletion. Neither graph need be connected. Use a binary quotient of the remaining cycle space of dimension \(1\le k\le n\). For any \(0<\epsilon<1/2\) put \(\beta=1/2-\epsilon\). There is a subgraph of \(G-Y\) surjecting onto the quotient with just k independent directions and **no bridges**, having at most
\[
                       C_\epsilon\{z+n^{1-\beta}(k+h)^\beta\}     \tag{1}
\]
edges. It is permitted to have more than one component.

Choose a minimum total edge support for the quotient subject to being connected within each component of \(G-Y\) it uses. It has minimum degree at least two. Each component separately is minimal against changes within its ambient component that preserve the common image. The proofs of [the exchange and subdivision rules](minimum_support.md#2-short-connections-in-the-minimizing-graph) apply unchanged. There are at most \(3k\) original segments, selecting a node on each separate cycle. The exchange proof uses the full quotient even if two different ambient components share some coordinates.

Form the same central graphs K at \(r=10+\lceil\sqrt{n/k}\rceil\) in \(G-Y\), using the original n. Make an auxiliary physical graph from their disjoint union and the original Y with **all actual edges joining those K vertices to Y**. No other edges are needed. The low count at K sites before this auxiliary deletion of Y is at most \(z+O_B(kr+n/r)\) by the retained stars away from the counted margins. The K are now separate components after deleting Y. The [aggregate near-square signed estimate](../../astra63/near_square_signed.md#1-result) applies to these components, with one indicated pair of ends per component. It pays Y once. In particular the total positive shortfall of their excesses from c times their central distances is at most
\[
                     O_{\epsilon,B}\left(z+kr+n/r+
                               n^{1-\beta}(k+h)^\beta\right).
\]
The last power dominates the two middle terms. The constant B in the window count may be fixed after the slope c is given. No bought traversal ever uses a deleted label. Apply [the physical averaging step](minimum_support.md#4-independent-physical-choices-and-one-averaging-step) and then delete the bridges. This proves (1).

## 2. A uniform rank test with the labels paid once

Suppose now that n is at most the ordinary minimum. Write \(w_L=\ln(2L)/L\). For \(L\ge3\), (1) gives
\[
           \boxed{\displaystyle
           \tau_L(G-Y)\ll_\epsilon
                n w_L^{1/(1-\beta)}+
                \{z+n^{1-\beta}h^\beta\} w_L
                + z_0(n/L^9)^{1/6}{\bf1}_{n>L^9},}             \tag{2}
\]
where \(z_0\) counts all original low sites in G. The power \(1/(1-\beta)\) is \(2/(1+2\epsilon)\). At the actual minima the last term is absorbed in the first. One can instead use \(\ln(2n)/L\) and omit the final term. In particular a hub can be deleted without multiplying h by a maximum degree.

To prove this, use the quotient by the span of cycles of length at most L in \(G-Y\), cutting the output dimension down to n if necessary as in [the quadratic tail](quadratic_tail.md#1-the-rank-bound). Denote this dimension by k, assumed positive. The support in (1) has no cycle of length at most L by injectivity. Apply [the localized girth argument](basis_moment.md#3-localizing-the-girth-estimate) to its edges within **G**, using \(s=L^9\). Restricting the partition to a subgraph can only reduce the number of copies of its incident sites. The partition pays \(z_0\), regardless of the degrees after the deletion. This gives
\[
            k\ll_\epsilon
                (z+n^{1-\beta} k^\beta+n^{1-\beta}h^\beta)w_L
                  +n L^{-3}\ln(2L)+z_0(n/L^9)^{1/6}{\bf1}_{n>L^9}.
\]
If the term with \(k^\beta\) pays half the left side then \(k\ll_\epsilon n w_L^{1/(1-\beta)}\). All the other terms are allowed in (2). Using the direct girth estimate without partition gives the alternative.

## 3. Isometric cycles and actual terminal gaps

In \(G-Y\) take at most one isometric cycle in each of any m distinct components. Their total length is
\[
                       O_\epsilon(z+n^{1-\beta}(h+m)^\beta).
                                                                    \tag{3}
\]
This variant does not require that any of the cycles survive a particular basis selection. Take each cycle itself as a single loop segment with an arbitrary node. Every off-cycle path from a deep position of length at most r returns within that displacement by isometry. The same holds for the central distances within the indicated windows. Distinct component choices never meet after deletion. The proof of (1) therefore works with \(m\) instead of k. At \(h=0\), summing the individual signed charges as in [the support proof](minimum_support.md#3-disjoint-neighborhoods-of-long-segments) gives \(O(z+\sqrt{nm\ln(2+n/m)})\) instead.

For any two connected distinct terminals in G and two successive attainable simple path lengths \(a<b\),
\[
             b-a+2\ll_\epsilon z_0+n^{1-\beta}(1+a)^\beta .     \tag{4}
\]
Indeed take a shortest exchange cycle for a flip through this gap as in [the restricted-metric argument](../../astra63/metric_gap.md#what-survives-for-an-induced-cycle-or-a-restricted-metric). Delete just the sites of the unchanged prefix and suffix other than the exchange endpoints. At most a vertices are deleted since the shorter path costs at most a. The cycle has length at least \(b-a+2\) and is isometric in the remaining graph. Apply (3). If the number d of sites low **after** that deletion is known to be small, the alternative \(O(d+\sqrt{n\ln(2+n)})\) follows directly in the remaining component. For a graph of maximum degree \(\Delta\) one can use \(d\le z_0+\Delta a\). Neither inequality proves a small relative gap when all the relevant lengths are short compared with the order.

The proofs use [the aggregate signed estimate](../../astra63/aggregated_signed_distances.md) in its improved form. The earlier exponent \(\beta=1/3\) is an independent fallback by that reference.
