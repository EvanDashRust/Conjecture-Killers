# Path and cycle coverage relative to the damage, at every length scale

31 December 2026 UTC. A written combination of the [folded tests](folded_star_cover.md), [local connecting forest](local_steiner.md), [block path estimate](block_path_packing.md), and [simultaneous terminal intervals](terminal_forest_boxes.md). Below, “in a block” means the path is contained in some 2-connected subgraph. Different paths can use different blocks.

## 1. The result

Let G be **any** finite nonempty simple dyadic-free graph, n its order and z the number of sites of degree below three. Let N be the least order of a dyadic-free graph of minimum degree at least two with at most one bivalent, with \(1/N=0\) when there is no such graph. Define
\[
                   \omega(k)=\frac{1+z+k}{n}+\frac1N .
\]
There are absolute constants \(C,\delta>0\) such that every family of k pairwise vertex-disjoint paths, each in a block, satisfies
\[
                 \boxed{\displaystyle
                    \sum_{P}|V(P)|\le C n\,\omega(k)^\delta .}   \tag{1}
\]
A cycle in the family may be opened at any one edge. Consequently, at any threshold \(L\ge2\), all the members of size at least L cover
\[
                  O\!\left(n(1/L+\omega(0))^\delta\right)
\]
vertices. In particular for any \(0<\tau<\delta\) the sum of the \(1+\tau\) moments of the path orders **clipped at** \(1/\omega(0)\) is \(O_\tau(n)\), by dyadic summation. No degree moment, maximum degree, minimum path exponent, or restriction on \(n/N\) is imposed. The term \(1/N\) is material. As in the physical circumference theorem these constants have not been evaluated. A first finite counterexample is not excluded.

There is a further conclusion for paths **without** the block hypothesis. With h prescribed terminal names, and layouts as in [the two-weight forest theorem](terminal_forest_boxes.md#1-results), the same two weights and independent interval conclusions (1)–(2) there hold at aggregate error
\[
                              O(n\,\omega(h)^\delta).           \tag{2}
\]
Decrease \(\delta\) by a fixed factor as needed. In particular the box is valid with the prescribed visits and incidence choices at named sites. It is an approximation to actual feasible disjoint layouts. It gives no joint feasibility assertion from a list of individually feasible pairs.

## 2. Cutting the paths and using the tests

It suffices to prove (1) for large \(V=1/\omega(k)\). Apply [the cover](folded_star_cover.md#1-statement) with the original low sites as initial marks. Thus \(V\le \min(n/(1+z),N)\), the tests have order at most \(\sqrt V\) and strictly below N, and global discarded sites Y and total test marks cost \(O(n/V^\rho)\), say \(0<\rho<1/2\). Use the tests as constructed. Even the marked outside sites stay available **inside their respective auxiliary graphs**.

Remove Y from the test paths. The remaining segments number \(O(k+|Y|)\), and singletons can be paid immediately. Every segment is a literal unmarked path of a single test. Mark both ends of each remaining segment in that test. Call the original marks old marks to distinguish them from these new ones. Every actual path edge to be paid at this stage has both ends off the old marks.

Consider only tests with a remaining nontrivial segment. For a test of order w let e be its new total mark count. Then \(\sum e=O(n/V^\rho)\). Tests with \(e>w/V^{\rho/2}\) have total order \(O(n/V^{\rho/2})\). In every other used test
\[
                 V^{\rho/2}\le w\le\sqrt V,\qquad
                           e\le w^{1-\rho/2}.
\]

Apply [the actual construction of the terminal forest](terminal_forest_boxes.md#2-blocks-at-the-terminals) in this auxiliary graph with all e marks as terminals. It uses just its own dyadic avoidance, terminal count and order, including the [aggregate charge in special blocks](terminal_forest_boxes.md#3-uniform-price-of-every-visit-inside-the-special-blocks). For some absolute \(\xi>0\), the segments have total length at most
\[
                      O(w^{1-\xi})+\sum_R p_R ,
\]
summing over the used clean chains R between special blocks or branching articulations. There are \(O(e)\) such chains, every one used at most once. Here \(p_R\) is its own terminal maximum. For its own best interval excess \(E_R\), the [chain interpolation](terminal_forest_boxes.md#4-intervals-on-the-clean-chains) gives \(\sum_R(c p_R-E_R)_+=O(w^{1-\xi})\). Moreover one-block chains can be paid outright in that error. Indeed bridges cost one each and on nonbridges the price is charged in the sum of largest single-block contributions there. The total of the errors over all tests is \(O(n/V^{\rho\xi/2})\).

## 3. Only literal regions go back to G

A clean chain has no marks in its blocks, **even at its two ends**. An articulation carrying a mark makes its incident blocks special. In particular every open vertex of this chain keeps all of its original G edges. Indeed its test edges all stay in the chain, since internal joints belong only to their two successive blocks. All its neighbors there are unmarked in the original test, so the retained star is entirely literal. Every chain edge is actual and chains from different tests are disjoint. Inside one test different chains meet only at common ends.

For each used multi-block chain with ends u,v the tested path traverses it from u to v. Hence both ends lie in one 2-connected subgraph of G. Any simple u,v path that enters the open chain stays in it, since its only exits are the two ends. Every such path passes through the same internal joint. Consequently of two internally disjoint u,v paths in the host at least one is an actual exterior bypass. No folded vertex or virtual connector has been used to supply this bypass.

Apply [local Steiner](local_steiner.md#1-estimate) in G just to those multi-block chains. The count including \(n/N\) is \(O(n/V^\rho)\), so
\[
                      \sum_R(E_R)_+
                       \ll z+n V^{-\rho/2}\sqrt{\log(2+V)} .
\]
Together with the preceding charges, and adding back the losses beside Y and k for passage from edges to sites, this proves (1).

## 4. True layouts on an arbitrary host

Now use the block forest of G itself. Assume \(\omega(h)\) sufficiently small, since otherwise singleton choices at the given true costs and zero weights suffice. In each component containing at least two terminal names, additionally mark the original low sites. In every block of order at least N mark a site. This costs \(O(n/N)\) by the block sum formula, also when several blocks meet at one vertex. If a leaf block has no mark away from its attachment, put a mark there. A leaf bridge already had a low end. Every other such leaf before adding this last mark would have all degrees at least three off the attachment and degree at least two at it. Its order is at least N, so this costs only \(O(n/N)\) further marks. A component consisting of one block has two terminals already. Terminal names elsewhere may be represented by isolated nodes.

Use the [same forest construction](terminal_forest_boxes.md#2-blocks-at-the-terminals) with these enlarged marks, appending leaves to the mark locations. With
\(b=1+h+z+n/N\),
the number of special blocks, the sum of their incident articulation counts, and the number of chains are each \(O(b)\). Indeed the leaf and branching degrees in the augmented block trees give this charge. A marked articulation of high degree is itself a branching node. The construction needed no order test on a special block. Each nonbridge block internal to a clean chain has order below N by the additional marks. Its contacts are bivalent there by the one-defect comparison, with all other degrees full.

Two charges suffice to repeat [the interval proof](terminal_forest_boxes.md#4-intervals-on-the-clean-chains).

1. For a single layout the visits to special blocks number \(O(b)\), since their respective entry and exit sites are marks or articulation sites, and visits in a block are disjoint. All these visits have total length \(O(n(b/n)^{\delta_1})\) by (1) with some \(\delta_1>0\). Pay the bridges directly. At any shared ends of consecutive visits one may simply drop the two endpoints of each visit first, at cost \(O(b)\), to get a disjoint packing of paths in blocks.
2. Take one maximum-price block on each clean chain, using price one for chains with just bridges. The sum of these prices has the same bound by (1), again dropping ends where necessary. This pays the interpolation loss on all chains at once. Each chain might be long, but the comparisons for the unit step, cardinality and margin are only on its individual blocks below N.

The segment minima and maxima on the chain edges give the two weights. All nonchain contributions stay frozen for the given layout. Independent through-interval changes in the private chains preserve all visits and incidences at the named terminals. Thus the two charges prove (2).

For example after deleting y sites one may request one pair in **every** remaining component having at least two sites, preserving a bound of form (2) with h replaced by y and a possibly smaller absolute exponent. Indeed for \(y>0\), set aside components of order above \(n/y\), at most y of them. The [one-name comparison](terminal_forest_boxes.md#5-counting-connected-components-after-deletion) on the rest gives
\[
                  O\big(1+z+n/N+y\log(2+n/y)\big)
\]
components in all. Use the absolute linear edge bound on each projection, since y can exceed N. At \(y=0\) each original component contains a low site or has order at least N. Include all requested endpoints and deleted sites as names and require avoidance of the deleted names. The logarithm is absorbed by decreasing the exponent.

[Local controls](check_all_scale_paths.py) and [receipt](check_all_scale_paths.txt) test the chain and bypass interface when distinct deleted labels are identified in the tests. These small cases verify no asymptotic estimate.
