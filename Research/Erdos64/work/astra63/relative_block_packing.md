# Relative coverage of physical paths having two-connected hosts

31 December 2026 UTC. This applies [the localized actual-star cover](local_full_star.md) with the accounting of [uniform path moments](uniform_path_moment.md). The large ambient graph itself may have cutvertices and may exceed the one-defect order. Each tested path must be in **some** two-connected subgraph, which need not be the same subgraph for different paths. In particular this covers arbitrary packings of cycles by opening an edge on each.

## 1. Bound

Let G be finite simple dyadic-free of order n, with z sites of degree below three. Use the least one-defect order N, including infinity, and any \(2\le T\le n\). Put
\[
       Y=\min\{T,N,n/(1+z)\},\qquad
       D=1+\log n/\log(2+Y).
\]
For absolute \(C,A,\eta>0\), any vertex-disjoint collection of simple paths of at least T sites, each in a two-connected subgraph, has covered order
\[
                           P\le C n(D^A/Y)^\eta.                 \tag{1}
\]
Thus a power saving relative to Y applies, for example, whenever \(\log n\le Y^c\) with a sufficiently small fixed absolute \(c>0\). The one-defect order still limits Y. No numerical value of N is inferred. The proof uses the earlier polynomial block-packing estimate only on pieces of order **below** N.

## 2. The forest charge beyond the order comparison

We record a variation of [signed Steiner](signed_steiner.md#1-result) for arbitrary order. On h nonempty real regions satisfying those same hypotheses, with \(h\le n\), use their signed excesses \(E_i\) as there. For \(2\le Z\le\min(n,N)\),
\[
                  \sum_i (E_i)_+
             \ll z+n\big((1+h)/n+1/Z\big)^{1/3}.                \tag{2}
\]
Indeed take only positive excesses. In the complement use the same minimum connecting forest and the same isolation with \(r=10+\lceil\sqrt{n/h}\rceil\) when h is positive. The regions on the long central segments are disjoint real graphs of total order at most n and summed low count \(O(z+h+\sqrt{nh})\). Apply (1) of [the localized metric](relative_metric.md#1-localized-aggregate-metric) with one query in each, in their disjoint union without further deletion. The resulting total positive signed deficit is \(O(z+\sqrt{nh}+n((1+h)/n+1/Z)^{1/3})\). The fixed end and short costs are \(O(h+\sqrt{nh})\). Thus the [uniform even-edge average](signed_steiner.md#4-the-parity-average) gives (2). Its circuit lifts use genuine physical regions. The proof needs no assumption on the order of a whole long segment relative to N.

## 3. Actual pieces

Let \(A_0\) be the exponent of [the actual-star cover](local_full_star.md#1-cover). First take \(D^{A_0}\le Y^{1/2}\) and Y sufficiently large. Use \(R=\lfloor Y/2\rfloor<N\). By the cover we have actual induced pieces of orders at most R with summed marks \(O(n/Y^{1/2000})\) and total order \(O(n)\). Indeed the scale logarithm for R differs by a bounded factor from D. All original lost incidences and all repeated sites are marked in their own pieces.

Remove marked positions from the given paths, keeping the original piece graphs. Count edges adjacent to a removed position as losses, costing \(O(n/Y^{1/2000})\). Each surviving nontrivial interval of a path belongs to one piece, since every unmarked site belongs to only one piece and keeps all its neighbors. The number of these intervals is \(O(n/T+n/Y^{1/2000})\). Mark their ends additionally in their pieces. Write \(b=O(n/Y^{1/2000})\) for the total resulting marks plus number of intervals plus one.

In each piece ignore connected components missing the tests. Use the incidence-tree decomposition of [the block packing proof §2](block_path_packing.md#2-accounting-inside-an-actual-subgraph). The following two qualifications permit different two-connected hosts.

* An entire branch without a mark cannot hang at one site. It would have full stars off that site. Restoring it, pruning it if it has only one incidence, would give a one-defect witness of order at most \(R<N\). Here this comparison replaces any requirement that G itself be two-connected.
* In a chain of at least two successive blocks with a traversal on a test path, call its end sites u,v. They both lie on the tested path and hence in one two-connected host. By the decomposition all open stars of the chain are full relative to G, so a path from u to v using an interior vertex cannot leave again until its other end. Also every path inside the chain passes through a fixed internal joint. Two internally vertex-disjoint u,v paths in their common host therefore give a genuine exterior path for the chain, since at most one can be an inside path.

Thus there are \(O(b)\) regions of at least two blocks used by the tested paths, with edge-disjoint supports and common sites only at their ends. Each carries at most one through visit. The rest are bridges costing \(O(b)\) directly, and visits to actual two-connected blocks of summed order \(O(n)\), each of order at most R, with \(O(b)\) low sites and \(O(b)\) visits in total. This counts single-block chains among the block visits. Visits within a single block are vertex-disjoint.

## 4. Total coverage

For a multi-block region i let \(p_i,c_i\) be its through maximum and circumference. The order is below N, and only the two ends can be low. [Linear omission](linear_omission.md#1-statement) gives
\[
                        \sum p_i\ll \sum(E_i)_+ + b+\sum c_i.
\]
By (2) at \(Z=Y\), the first sum is \(O(n/Y^{1/6000})\). By [the power saving on individual circumferences](physical_circumference_power.md) with a bounded number of low sites, for some fixed \(0<\tau<1\) the last sum is \(O(b^\tau n^{1-\tau})\), using concavity and the summed order charge. Both save fixed powers of Y. These tests on one individual region require no ambient order bound.

For the genuine block visits first discard all visits of fewer than \(Y^{1/4000}\) sites at cost \(O(bY^{1/4000})\). Discard also blocks of order w having more than \(w/Y^{1/4000}\) low sites, with summed orders \(O(bY^{1/4000})\). Remaining visits are in blocks with
\[
       Y^{1/4000}\le w\le Y,\qquad
       z_{\text{block}}\le w^{1-1/4000},\qquad
            |\text{visit}|\ge w^{1/4000}.
\]
Apply [the block packing estimate](block_path_packing.md#1-statement) on each such block with the two fixed exponents \(1/4000\). This saves a fixed positive power in w, hence in Y, upon summing. All losses have now been charged, with passage from edges to vertices costing at most the original number of tested paths. Thus \(P\ll n/Y^\eta\) for some absolute \(\eta>0\) when \(D^{A_0}\le Y^{1/2}\). In the other case (1) with \(A=2A_0\) follows trivially. Bounded Y is harmless.

In the special case of a connected path known only to lie in an arbitrary connected graph, an internal chain need not have a genuine exterior. The two-connected host condition at each path cannot just be deleted from this proof.
