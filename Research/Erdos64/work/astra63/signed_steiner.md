# A common Steiner forest for many two-ended regions

31 December 2026 UTC. The expense of closing many passages can be bounded **once** even though no single cycle need meet a substantial part of the family. A minimum connecting forest in the complement has separated central portions. Their signed length estimates survive every parity selection of the outside edges. This will be used for long strings of blocks.

## 1. Result

Let G be finite, simple and dyadic-free with \(n\le2N\), N the one-defect minimum, infinity allowed. Let z count the vertices of degree below three. Use h actual connected regions \(A_i\), each with two distinct designated ends \(s_i,t_i\). Require the following.

* Their edges are disjoint. They can have common vertices only at shared ends. Every edge incident to an interior vertex belongs to that region.
* For each i some simple \(s_i,t_i\) path is available outside \(A_i\), avoiding its edges and internal sites. It may use other regions.

Write \(E_i\) for the largest \(b-2a\) over integer intervals \([a,b]\) of actual prices of simple \(s_i,t_i\) paths **inside** \(A_i\). Then
\[
                    \sum_i(E_i)_+
           \ll z+\sqrt{nh\log(2+n/h)}.                            \tag{1}
\]
Use zero for the square-root term at \(h=0\). The constants are absolute with the [local comparison](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) as input. In particular the sum has a fixed power saving whenever z and h do. There is no condition on the orders, widths or number of articulations of the individual regions.

Keep only the regions with positive excess and take h to be their count for the proof. We can assume \(1\le h\le n\). Indeed a nonpositive count needs nothing, and each retained region has an interior site. Form F by deleting all their interiors and their edges. Keep all ends as terminals, even isolated ones. At most \(z+2h\) vertices of F are low, because every lost incidence at a surviving vertex was at a terminal.

In each component of F meeting the terminal set choose a minimum-edge tree connecting the terminals of that component. A single terminal uses just itself. Put T for the resulting forest. Mark as nodes all the terminals and all vertices of T of degree at least three in T. Suppressing other sites divides T into \(O(h)\) nonempty segments between nodes. Indeed every leaf is a terminal. No minimality in the order comparison is involved in this optimization.

## 2. Isolation inside the connecting forest

Put \(r=10+\lceil\sqrt{n/h}\rceil\). Consider a segment with edges indexed along \([0,l]\) and vertex coordinates the integers there. A path in F between two vertices of T with open part outside T can replace in T any subpath of their tree path having only nonterminal degree-two internal vertices. The union stays connected on the terminals after this subpath is removed and its open sites dropped, and one may take a spanning tree. Therefore the price of the new path dominates the length of **each** such subpath. This argument applies separately in every component.

In particular any such departure of length at most r from a coordinate in \([3r,l-3r]\) ends on this same segment at coordinate displacement at most its length. To reach another segment, even at a shared node, the tree path would have to use at least \(3r\) edges toward one of the two ends.

For each segment with \(l>8r\), measure distance from these \([3r,l-3r]\) sites to off-forest sites on paths that stay off T after the start. The neighborhoods reached through \(\lfloor r/2\rfloor\) for different segments are disjoint. A meeting would give a departure and return on different segments at cost at most r. In each neighborhood choose a positive cutoff layer up to \(\lfloor r/2\rfloor-1\) of minimum size, allowing an empty layer. These sizes sum to \(O(n/r)\).

Induce a graph K in F on the sites reached through this layer together with the interval \([2r,l-2r]\) of the segment. It is connected, the different K are disjoint, and each meets T in just its indicated interval. At an interior site of the source interval every neighbor is still present. An off-forest vertex short of the cutoff layer has all its neighbors present too, since any edge to T together with the approach produces a return of cost at most r. Count the margins of length r on the retained segment as possible losses. Thus
\[
                  \sum_K z(K)\ll z+h+hr+n/r ,
\]
where \(z(K)\) counts vertices below degree three in K. Moreover the distance between its two specified interval ends **equals \(l-4r\)**. Indeed every path split at its segment visits pays each displacement by the tree optimality test, regardless of the length of the off-segment pieces.

## 3. Independent menus on the forest edges

On a long segment use the full terminal menu of K and the two unchanged end portions. On a short segment keep its original price. Denote the best signed interval excess on each such menu by \(E_f\). The unchanged end costs are subtracted once in the excess. By [the physical signed bound through twice N](true_nested.md#1-a-local-distance-charge-beyond-the-comparison), with \(w_K\) denoting the order of K,
\[
             E_f\ge c_0(l-4r)-4r-C_2(z(K)+\sqrt{w_K\log(2+w_K)})
\]
on long segments, while short segments cost at most \(8r\).
Indeed the width in the local signed estimate cannot exceed \(w_K\). With b long segments we have
\[
 \sum_K\sqrt{w_K\log(2+w_K)}
 \le\sqrt{n\sum_K\log(2+w_K)}
 \le\sqrt{nb\log(2+n/b)}\ll\sqrt{nh\log(2+n/h)}
\]
by Cauchy–Schwarz and concavity, interpreting the empty case separately. The last comparison uses \(b=O(h)\) and monotonicity of \(v\log(2+n/v)\) for positive v. Hence with \(Z=z+\sqrt{n h\log(2+n/h)}\),
\[
                    \sum_{f\in T}(c_1 l_f-E_f)_+\ll Z            \tag{2}
\]
for a fixed \(c_1>0\), summing over the suppressed segments. No terminals or other T nodes occur internally in any changing segment. The K construction also keeps all of the original fixed portions available for all choices simultaneously.

## 4. The parity average

On the nodes of T put one edge per segment and one edge per retained region joining its two ends. Parallel edges are allowed. Every region edge lies on a circuit. Indeed its exterior route in G gives a walk after substituting abstract edges for passages through other retained regions and joining consecutive terminals of each F component by its tree. The route uses neither the omitted region's edges nor any of its interior.

On every simple circuit in this multigraph, including a two-edge circuit, the sum of the interval excesses of its edges is negative. Choose the maximizing intervals. Every independent sum of their prices is a simple physical cycle length since open route interiors are private and the circuit has distinct nodes. Simplicity of G excludes a pair of simultaneous bare edges with identical endpoints. The sums thus give a full integer interval starting at some \(a\ge3\), which would contain a power of two if it reached \(2a\).

Take a uniformly random even edge set of this multigraph. Each edge that is not a bridge is used with probability one half, by toggling a fixed circuit containing it. Partition any nonempty even set into edge-disjoint simple circuits and add their inequalities. We do not require the different circuits to be vertex-disjoint or to form one physical cycle. Taking expectations gives
\[
           \sum_{i:E_i>0} E_i+
             \sum_{\substack{f\text{ segment}\\f\text{ not a bridge}}} E_f
                                \le0 .
\]
Hence (1) follows from (2). In fact the sum of the original lengths of the nonbridge segments can also be added to the left of (1) with an absolute positive coefficient. There is no corresponding assertion about the lengths of bridge segments.

## 5. Use for long block strings

In the order range where [linear omission](linear_omission.md#1-statement) applies to each individual region, put \(p_i\) for the largest terminal price, \(c_i\) for its circumference and \(z_i\) for its own low count. Then
\[
                    \sum p_i \ll Z+\sum (c_i+z_i+1).
\]
Here one may use the original h even when some excesses are negative. If circumference is summed using a packing theorem, check whether the cycles attaining \(c_i\) are vertex-disjoint. Common end sites are permitted for (1) itself but can obstruct that further use. One can, for example, take interior subchains away from shared branch points. The order restriction in linear omission is \(N\), which is automatic in a denial by a growing sequence with \(n\le2N\).

[Local controls](check_signed_steiner.txt) check optimal connecting trees, the disjoint neighborhoods and the multigraph parity identity. These checks do not replace the signed estimate.
