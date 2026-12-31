# A physical path moment independent of the price scale

31 December 2026 UTC. This combines [full-star fragmentation](full_star_fragments.md), [power loss for packings in a block](block_path_packing.md), [physical circumference](physical_circumference_power.md) and the local logarithm in [the common Steiner forest](signed_steiner.md#3-independent-menus-on-the-forest-edges). It upgrades a saving for paths of length at least a fixed positive power of the ambient order to a **polynomial tail at every threshold**.

## 1. Theorem

Let G be a 2-connected simple dyadic-free graph on \(n\le2N\) sites, N the least one-defect order allowing infinity. Let at most \(C_0 n^{1-\epsilon}\) sites have degree below three for some fixed positive \(\epsilon\) and finite \(C_0\). For some \(\tau>0\) and \(C<\infty\) depending only on these fixed parameters, every family \(\mathcal P\) of vertex-disjoint simple paths in G satisfies
\[
                         \sum_{P\in\mathcal P}|V(P)|^{1+\tau}
                                  \le C n .                       \tag{1}
\]
For example, no restriction that the individual path lengths lie near one common scale is needed. One can include cycles by removing one edge from each. The estimate uses the original graph and thus applies after any further deletions. There is no degree cap, and the dependence on the original low count cannot be dropped just by counting the losses along each individual path.

## 2. A decomposition per threshold

Fix \(2\le T\le n\) and test a disjoint family with every path on at least T sites. We will prove that its coverage is \(O(n T^{-\eta})\) with some fixed \(\eta>0\).

Set \(\kappa=\min(\epsilon/2,1/2000)\), \(B=4/\kappa\). For \(n\le T^B\) use the [block packing estimate](block_path_packing.md#1-statement) at exponent \(1/B\). Its power saving relative to n suffices.


Otherwise apply [the star cover](full_star_fragments.md#1-statement) at \(R=\lfloor T^B\rfloor<n\), taking just the original low sites as initial marks. The resulting graphs have total order \(O(n)\) and total marks \(O(n/T^4)\). Drop the marked sites from the test paths. This costs \(O(n/T^4)\) sites and leaves \(O(n/T)\) segments. Each belongs to one piece since every remaining site occurs just once and its star is intact there. Use the induced graph of its entire piece with the full marks, even though none of the retained segments uses a mark. Singletons cost \(O(n/T)\). Mark the two ends of each other segment, bringing the total mark charge to \(O(n/T)\).

Apply [the incidence-tree accounting](block_path_packing.md#2-accounting-inside-an-actual-subgraph) in each of the pieces. We recall the exact conclusions used.

* We have \(O(n/T)\) chain regions with complete interior stars, each met by the segments in at most one passage between its ends. Their interiors are disjoint and they meet only at common ends, including across pieces. Each admits an exterior path in G since each piece has order less than n and G is 2-connected.
* The remaining contributions are visits to branching blocks. These blocks have total order \(O(n)\), individual order at most \(T^B\), and summed low counts \(O(n/T)\) within the blocks. The total number of visits to these blocks is \(O(n/T)\), by the branching degree sum, since the tree projections of the disjoint segments use distinct incidence edges. Within a block the actual visits are vertex-disjoint.


Transfer any one-block chain to the block list at the expense of at most two additional low sites and one visit each. If the chain is just a bridge count its unit contribution directly. No two remaining chain regions can share an edge, since it would have to be an edge between the two ends of one of those regions, impossible across two or more successive blocks.

## 3. Chain payment

For the h remaining regions let \(p_i\) be their terminal maxima and \(c_i\) their circumferences. Set aside any region of order at least N. Their number is bounded by the total volume \(O(n)\) and \(n\le2N\). Any visit in those regions costs \(O(n^{1-\xi})\) by the [single path bound in G](block_path_power.md), for some fixed \(\xi>0\). This suffices. In the rest we have the strict order comparison needed in [linear omission](linear_omission.md#1-statement).

Apply [the common forest bound](signed_steiner.md#5-use-for-long-block-strings) to this collection in G. With h now the remaining count, for some \(\alpha>0\),
\[
 \begin{split}
         \sum_i p_i
           &\ll C_0 n^{1-\epsilon}
               +\sqrt{nh\log(2+n/h)} + h+\sum_i c_i\\
           &\ll C_0 n^{1-\epsilon}
               + n\sqrt{\log(2+T)/T}+ n T^{-\alpha}.
 \end{split}
\]
The empty case is immediate. The local logarithm and monotonicity of \(h\log(2+n/h)\) give the middle term since \(h=O(n/T)\). For the last use physical circumference in each separate region with at most two low sites and total order \(O(n)\), giving \(\sum_i c_i\ll h^\alpha n^{1-\alpha}\) by concavity. No matching of the sites on these circumferences is assumed.


## 4. Visits inside blocks

In the enlarged list of nonbridge blocks drop all visits on fewer than \(\sqrt T\) sites, costing \(O(n/\sqrt T)\). Drop also the blocks of order w with more than \(w/\sqrt T\) low sites in that block. Their summed order is \(O(n/\sqrt T)\) by the total low count. In the remaining blocks with visits,
\[
          \sqrt T\le w\le T^B,\qquad
          z_{\rm block}\le w^{1-1/(2B)},\qquad
          |V(\text{visit})|\ge w^{1/(2B)} .
\]
The block packing estimate at these **fixed** parameters bounds coverage in each such block by \(O(w^{1-\rho})\), for some fixed \(\rho>0\), uniformly over T. Summing gives \(O(nT^{-\rho/2})\).

Every original path edge outside the discarded margins has now been paid. Passing from edges to sites costs at most one per segment. This proves the claimed \(O(n T^{-\eta})\) bound at every scale. Apply it at dyadic T, using the paths on \(T\) to \(2T-1\) vertices at that scale. Their contribution in (1) is \(O(n T^{\tau-\eta})\), which sums to \(O(n)\) for any fixed \(0<\tau<\eta\). Singletons cost at most n. This proves the theorem.

This is a comparison with unevaluated constants, and has no implication of an absolute upper order for a first example. Its benefit is the uniformity over all price scales and placements, including subpolynomial thresholds.


The [finite controls](check_uniform_path_moment.py) and [receipt](check_uniform_path_moment.txt) test path splitting and both concavity calculations independently. They do not verify the asymptotic inputs.
