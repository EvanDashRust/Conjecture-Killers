# Pairwise moderate owners reduce to actual leaf trees

2 January 2027 UTC. This gives a quantitative version of the high-arity escape in [Vivian 856](https://github.com/EvanDashRust/Conjecture-Killers/blob/81942ede/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-856.md). We retain the actual excursions of one path, including many excursions in the **same owner**, by extending those paths to a physical tree. Different paths required only on separate occasions need not have a joint extension.

## 1. A tree through the whole list of private excursions

Let Z be a nonempty connected open graph with incidences to \(k\ge2\) true external labels L. Keep just edges meeting Z. Proper paths between two different labels have nonempty open part entirely in Z. Write \(d(x,y),p(x,y)\) for their minimum and their maximum respectively. Assume
\[
                       p(x,y)\le R d(x,y)
                         \quad\text{for every }x\ne y\in L.       \tag{1}
\]
Use \(M\) for the weight of a minimum spanning tree on L with weights d. This is a numerical definition without any triangle inequality for d.

Consider any tree T with open vertices in Z, one **actual** incidence edge at each label, and all its leaves precisely L. Such a tree can be obtained by attaching prescribed leaf edges to a spanning tree of Z and pruning. Put \(w=|E(T)|\). Then
\[
                              M/2\le w\le R M.                   \tag{2}
\]
Indeed the tree path between every two labels is a proper path, so its price is between d and \(Rd\). Visiting all leaves by a double traversal of T gives an order with successive d-sum at most \(2w\). In the opposite direction take every edge of the numerical minimum tree, using the actual T path for that pair. Their **union** spans L and must include T entirely since all leaves are needed. Counting their prices with repetitions gives the upper bound. Neither the numerical tour nor the union is a legal simple path by itself.

Let \(\mathcal P\) consist of genuine proper passages with vertex-disjoint open parts, with each label used at most twice as an endpoint. Then
\[
                          \boxed{\sum_{P\in\mathcal P}|E(P)|
                                                   \le3R M .}   \tag{3}
\]
At distinct ends across the entire list the constant 3 can be dropped. Their open portions form disjoint paths, allowing singleton vertices. Include them in a spanning tree of Z, since their union is acyclic. Attach the prescribed first and last edges at all their distinct labels and any leaf incidence at every unused label. Prune all leaves not in L. Every prescribed passage remains, since it is the tree path between its assigned leaves. Use (2). In general a multigraph on the true endpoints has maximum degree two and no loops. Split its edges into three matchings by coloring paths and even cycles alternately and using the third color for the last edge of any odd cycle. Parallel pairs require two colors. Apply the distinct-end argument separately to each.

In particular (3) controls all proper excursions of a genuine simple path or a family of vertex-disjoint simple paths on the labels and open set. It controls also the **whole maximum** between different labels in the graph with all labels available for ordinary visits. Write \(\bar d\) for distances in this latter graph, before adding exterior edges. We have
\[
                   \bar d(x,y)\le d(x,y)\le R\bar d(x,y).         \tag{4}
\]
Split a shortest route for \(\bar d\) at label visits. Along a tree T as above the distance from x to y is at most the sum of the T distances at these successive pairs, each at most R times the corresponding proper cost. The T route from x to y itself is proper, proving (4).

## 2. The largest distance and the total tree cost

For a simple passage in this graph between two different labels, let W be the sum of the proper minima at its successive label visits. By (1) its ordinary price is at most \(R W\). If F is any connected true exterior containing L and otherwise disjoint from Z, then the maximum cost spent by a path using proper excursions in a family of disjoint owners obeying (1) is at most \(3R\sum M\), regardless of attachment multiplicities in F. This follows owner by owner from (3). In particular in a receiver with geodesic exterior spine of length d, an escape with total price much larger than d in these owners must have total M much larger than d.

Here is a more precise consequence using the [connected signed bound with frozen sites](radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites). Use the same strict comparison and order hypotheses on each tested owner including its labels, retaining the actual dyadic-free host, and suppose the open sets do not meet each other or F. Let \(s_F\) count edges of a connected subgraph of F spanning all the labels. At owner i let \(k_i,M_i,z_i\) denote the arity, numerical tree cost and open low count, respectively. Write \(D_i=\max_{x,y}d_i(x,y)\). Then for every fixed \(\epsilon>0\),
\[
        \boxed{\displaystyle
          \sum_i D_i\ll_R s_F+\epsilon\sum_i M_i+
                                   C_{R,\epsilon}\sum_i(k_i+z_i).}        \tag{5}
\]
The multiplicative coefficient outside the braces does not depend on \(\epsilon\). Indeed at each owner restore its true label sites, keep only edges meeting its open graph, and request one pair attaining \(D_i\). Freeze visits to all labels. By (4) its true minimum is at least \(D_i/R\), and by (3) the maximum in this restored graph is at most \(3R M_i\). The connected estimate gives a route of value at least
\[
                 \gamma D_i/R-3R\nu M_i-C_\nu(1+2k_i+z_i)
\]
at any fixed tolerance \(\nu>0\), counting variable-section interval excesses and subtracting the fixed cost. The only ordinary losses before freezing are among the \(z_i\) sites and the labels. The fixed-visit form follows by freezing the blocks meeting the marks, using the connected and arbitrary-terminal estimates exactly as in the cited proof.

Represent each route by one edge between its actual selected labels, with that value. Give the exterior spanning edges cost minus one. Each selected edge lies on a circuit because its labels were already connected. Every simple circuit has negative value. Otherwise compress just the private variable sections of its route choices and retain repeated fixed edges and visits. The resulting even multigraph has a simple circuit of nonnegative value. Such a circuit cannot consist of repeated fixed edges alone. Its genuine variable choices have private interiors and do not meet other fixed visits, by freezing the blocks containing any label. It therefore yields one actual simple cycle with an interval of lengths reaching twice its bottom, impossible. This is [the physical fixed-visit argument](radial_exterior.md#4-price-on-every-single-circuit-of-the-expanded-graph). Uniform even-set averaging on the original selection bounds the summed chosen values by \(s_F\). Choosing \(\nu\) small enough relative to the desired \(\epsilon\) gives (5).

Consequently fix any A. All owners satisfying
\[
                  M_i\le A D_i,\qquad
                         k_i+z_i\le c_{R,A} D_i
\]
contribute only \(O_{R,A}(s_F)\) to the total actual excursions. Choose \(\epsilon\) first and then \(c_{R,A}\) sufficiently small and absorb the two losses in (5). There is no bound on the arities here. The first hypothesis permits many contacts along a genuine path. For example it holds if the chosen leaf-tree cost is bounded by a fixed multiple of its terminal diameter, by (1),(2).

For a **single** owner with \(k_i+z_i=O(s_F+1)\) and \(M_i/(s_F+1)\to\infty\), we necessarily have \(D_i/M_i\to0\) by (5), taking \(\epsilon\) arbitrarily small. This rules out one dominant distance, even when the number of labels is itself linear in exterior length. For many owners the marked-label cost in (5) counts each appearance separately. Replacing it by the number of distinct labels without further argument would not be justified.

## 3. What a spread-out tree needs

For the same finite problem (1), the next [geometric estimate](shared_leviathan_ears.md) uses a minimum tree of the kind in §1 and no order or signed input. After discarding portions of an arbitrarily small fraction of its total length, disjoint connections to **different** segments of that tree are bounded by a constant times k, independently of M and of any ambient order. Long regions lacking such connections still need control of their missing incidences. It is not proved here that all the M costs are paid by the exterior.

[Finite checks](shared_leviathan_check.py) and [receipt](shared_leviathan_check.txt) cover 1,157 block splits, 3,918 attachments at true labels, 1,050 matching extensions, 320 weighted-tree sums and 61,746 rounded-cut paths. They test finite geometric interfaces separately from the price inputs.
