# Short generators after any sparse edge deletion

29 December 2026 UTC. Written consequence of [cycle stretch](cycle_stretch.md), including its use of [physical detour divergence](physical_detour_diverges.md).

Take any finite simple dyadic-free graph G of order at most the [one-defect minimum](terminal_comparison.md), with circumference c and z sites of degree below three. Delete any k edges and call the remaining graph R. For each fixed \(\epsilon>0\) there is a constant \(K_\epsilon\) such that **every** simple cycle of R splits into cycles of R of lengths at most
\[
                        \epsilon c+K_\epsilon(1+z+k) .         \tag{1}
\]
Here a split along a path means cutting a cycle at two distinct sites, using the two arcs in their original directions and the splitting path once in each direction to close them separately. At each split the two new cycles are strictly shorter than the old one. In particular these small cycles generate the integer cycle lattice with orientations and the binary cycle space. In a growing sequence with \(z+k=o(c)\) their maximum required length is \(o(c)\), uniformly over the deletions.

Indeed in a nonbridge block B of R every site bivalent in B is either deficient in R or has an incident component off B. Every such component meets just one B site. If the component itself contains no deficient site of R, restoring the joint and pruning it if a leaf gives a smaller one-defect graph. The comparison is strict since the other sites of B are omitted. This charges each bivalent to a distinct deficient site of R, giving at most \(z+2k\). A simple cycle lies in a block B. If its length exceeds (1), with the constant chosen by the stretch result at factor one, it is not isometric even within B. A shortening path split at cycle visits has some proper portion between two visits of length less than the shorter cyclic distance, by the triangle inequality. Splitting along that portion gives the claimed shorter cycles. Recurse.

## Near-preservation of total length

One can additionally ensure that the sum of the lengths of all terminal cycles produced from a given cycle of length \(m\le c\) is at most \(m+\epsilon c\), by enlarging the constant in (1). In particular from a cycle of length \(\Omega(c)\) with \(z+k=o(c)\), there is a decomposition into cycles of maximum length \(o(c)\) with **only \(o(c)\) added edge occurrences in total**, counting all repetitions. The original edges can be tracked as distinct occurrences, and each of these appears once.

To prove this take \(0<\epsilon\le1\) and fixed \(K\ge 16/\epsilon^2\). Use the stretch bound at K to set the new constant in (1). Split every still larger cycle using a path of length \(r<x/K\), where x is the shorter arc, so the other arc has length \(y\ge x\). This is possible by applying the stretch theorem to the current cycle in its original residual block. The quadratic potential on lengths decreases at each split by
\[
             (x+y)^2-(x+r)^2-(y+r)^2
             =2xy-2r(x+y)-2r^2
             \ge x(x+y)/2>\epsilon c x/2 .
\]
Consequently the sum of x over the splitting tree is at most \(2c/\epsilon\). Every split adds exactly \(2r\) edge occurrences. Their total is at most \(4c/(K\epsilon)\le\epsilon c\). Take a slowly decreasing \(\epsilon\) in the sequence statement, after each fixed constant is available. No effective decay rate is asserted.

## Signatures, cost and limitations

Assign elements of any group to oriented edges, with reverse orientations assigned inverses. A closed walk has a product in order. If every terminal cycle in the splitting has identity product then the parent has identity product, since the path products along the new connections cancel when based at the two splitting sites in the proper order. Thus any nonidentity original circuit forces a smaller witness through (1). In particular the shortest odd cycle, when present, has length through (1).

For nonnegative edge weights w one of the terminal cycles D also satisfies
\[
               \frac{w(D)}{|D|}\ge \frac{w(C)}{m+\epsilon c}
\]
by summation, where C is the starting cycle. The signed-generation and density conclusions use counting. Individual small cycles can visit one another and a splitting path can meet previously produced pieces. Only the individual simplicity, the orientation identity and the total extra cost are guaranteed.
