# Closed supports of large terminal price at every fixed scale

31 December 2026 UTC. This separate consequence generalizes [the matching of minimal shores](matched_shores.md) using [marked slot loss](marked_slot_loss.md). It uses no maximum degree assumption. All constants can depend on the fixed threshold. The argument is at or below the one-defect comparison order N.

## 1. Fixed-price matching theorem

Let G be any finite simple dyadic-free graph of order n at most N. Mark an arbitrary set \(Z_0\) containing every site of degree below three, padding it to at least three sites if possible. For a connected nonempty set U with exactly two different outside neighbors x and y use the **open** x,y transit menu through U with the incident edges. That is, use all simple x,y paths with nonempty open interior in U and avoiding any direct edge xy. The closed support is \(U\cup\{x,y\}\).

For every fixed integer \(J\ge1\) there are finite \(D_J,C_J\) such that the following holds. A candidate has closed support off \(Z_0\), size of closed support at most \(D_J\), and maximum transit price **greater than J**. For any inclusion-maximal family of candidates disjoint on their closed supports, with t members,
\[
                             n\le C_J(1+|Z_0|+t).                  \tag{1}
\]
One can impose in addition inclusion-minimality of U among the sets satisfying the contact, avoidance and price tests, before the size bound. Thus in any growing sequence with \(o(n)\) low vertices there are linearly many pairwise disjoint true supports over any one fixed price threshold. Each support contains a physical transit with more than J edges. No upper bound on the degrees of its two contacts in G is required.

These sets have only two outside **vertices**. Each sends one or two edges into U. We do not assert two outside edges in total. The supports need not be single 2-connected bodies and their decompositions may include chains.

## 2. A local order bound

Use a simple dyadic-free physical graph X of order strictly below N, marking sites B so that all remaining sites are full in X. Assume every nonempty connected set V missing B behind at most two exterior sites has maximum transit at most J if there are two exterior sites. Then
\[
                            |X|\le A_J(1+|B|).                    \tag{2}
\]
Indeed fewer than two outside sites is impossible by the comparison at a sole joint, pruning it if a leaf. With two, retain just the edges meeting V. Both exterior sites have degree at most two in this graph, or the same comparison at the other end applies. There is no branch hanging off the chain at just one joint. The true arm is therefore an ordinary block chain with possible outer leads and identifications, by [physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). Each such V has bounded size by the [bounded maximum order test](mixed_price_barrier.md#1-law-and-conclusion).

The inclusion-maximal such sets V are disjoint and nonadjacent, by the submodular boundary proof of [the local compression](folded_boundary_loss.md#3-one-successful-fold). As there, on the remaining sites group all pieces at each pair, including a possible direct contact edge, into one physical slot. It has maximum at most J because passage between the two poles uses just one of those alternatives. It has bounded order by the degree bound at both poles of the grouped piece or directly by its price bound. An unmarked set of remaining logical sites behind at most two neighbors would lift on restoring all incident pieces to unmarked physical sites behind those neighbors. Its connected component containing a remaining site would contradict maximal removal. Thus the marked-region hypotheses hold, with intact physical stars and all slots of maximum at most J. [Marked slot loss](marked_slot_loss.md) bounds the logical order by \(O_J(1+|B|)\). The slots also number at most a constant times that amount. Select a genuine power at each by a direct edge, common neighbor or pole identification. At each of the boundedly many prices, projection gives a simple dyadic-free logical graph of order below N, with at most twice as many edges as sites. Restoring their bounded open parts proves (2).

## 3. Hitting and physical size

Take a connected U of minimum inclusion with its closed support off \(Z_0\), two exterior contacts and maximum greater than J. Work on the graph X of its closed support, using just edges meeting U. Mark the contacts and one arbitrary site of U. X is strictly below N. Any nonempty connected test set avoiding these three marks has all its true G incidences. It lies properly in U and any exterior sites belong to the same closed support. Thus inclusion-minimality gives exactly the hypothesis of (2). Consequently every such minimal set qualifies at \(D_J=\lceil4A_J\rceil\).

Now let Z contain \(Z_0\) and the entire closed supports of the maximal matching. For any nonempty Y with \(Y\cup\partial_G Y\) missing Z, work in the induced graph on that union and mark its exterior sites \(\partial_G Y\). Again every unmarked star agrees with G. If any connected subset of Y behind two sites has maximum greater than J, take a minimal one. Its closed support would be disjoint from Z and it has at most \(D_J\) sites, impossible. The induced graph is strictly below N since Z is nonempty. Thus (2) gives \(|Y|\le A_J(1+|\partial_G Y|)\). In fact \(\partial_G Y\ne\varnothing\) by the strict comparison on a component. We have the hypothesis of [expansion away from a boundary](physical_gap_boundary.md) at \(\rho=1/(3A_J)\) on enlarging \(A_J\) to at least one. The extra exclusion (T) there is automatic at order at most N. It follows that \(n\le C_\rho |Z|\), and \(|Z|\le |Z_0|+D_Jt\). This proves (1) including the version with global inclusion-minimality. Orders below three can be handled by increasing \(C_J\).

## 4. Cost on an actual cycle

Remove the open parts of these supports and insert a marked edge between each of their two contacts. Allow a parallel copy if there was already a direct edge there. Consider an actual simple circuit in this multigraph using k marked edges and l other edges. The latter edges are true units. The original graph supplies every length
\[
                         l+\sum_{i=1}^k P_i
\]
where \(P_i\) are the whole transit menus. The contacts and open interiors are all disjoint between the selected supports. Parallel circuits are treated as two-edge circuits, never as a power of length two in the original graph.

Write \(p_i,d_i\) for the maximum and minimum of \(P_i\). Each has a unit pair. Each satisfies
\[
                         p_i-2d_i\ge c p_i
\]
for an absolute \(c>0\), since for r ordinary terms the [two-unit margin](bare_count_prices.md#1-statement-and-charging-convention) pays \(2+\gamma p\) per raw term and there are at most \(r+1\) bridges. The nonempty open transit with full interiors cannot consist only of bridges. When \(k\ge D_J\), use a unit pair on \(D_J\) of the menus first. The sum gives an interval of width \(D_J\). Every remaining term can be added with no gap between its successive translates. Relative to the sum of the respective minima and maxima, the losses at either end are at most \(D_J^2\). A dyadic would be forced unless
\[
                   l>c\sum_{i=1}^k p_i-3D_J^2.
\]
The interval in this application starts above two. For smaller k the same bound is automatic after decreasing c to at most one. In particular the estimated cost per packed visit can be prescribed large before taking the matching. This is a restriction on actual cycles. Equation (1) does not place a specified number of marked visits on a single cycle or bound the dependence of \(C_J,D_J\) on J.

The [finite controls](check_terminal_scale_matching.py) and [receipt](check_terminal_scale_matching.txt) test set disjointness, the additional mark in a minimal-price piece, and the interval calculation on synthetic inputs. They do not test the one-defect or marked-limit implications.
