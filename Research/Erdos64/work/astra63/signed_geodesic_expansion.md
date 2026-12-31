# A signed interval or nearly linear concentration in a heavy opening

31 December 2026 UTC. This is a width-free test in a derivation of a genuine ordinary raw strictly below the one-defect minimum N. We measure a logical route first at the sum of its slot minima, then pay for all compatible choices at maxima. Binary height is used only between a bounded-price list of expansions. The signed bound concerns a single physical interval in the original menu.

## 1. Statement

Let X have actual terminal menu A, minimum d and maximum p. For an integer interval in A write its excess as its upper endpoint minus twice its lower endpoint. There are absolute constants \(\gamma,\beta>0\) and \(C<\infty\) with the following property. Increase the threshold on p sufficiently and put
\[
                    S=2^{\beta\sqrt{\log_2 p}} .
\]
At least one of these holds.

* A contains an interval of excess at least \(\gamma d-Cp/S^2\).
* At a rigid occurrence in the derivation, of raw maximum above \(p/S^2\), a set of at most \(S^{250}\) logical sites has at least \(p/S^{15}\) **different outside neighbors** in its skeleton.

In particular for \(d\ge p/S\) a failure of the signed test \(E>\gamma d/2\) requires this second alternative. A single site then has degree at least \(p/S^{265}=p^{1-o(1)}\). The graph degree in this conclusion is the logical degree at that occurrence. Each nonmarker incidence represents at least one different real edge at the logical anchor. There is no assumption on physical or logical width.

An interval of excess \(E\) with lower endpoint a on a terminal route yields a dyadic if there is a genuine independent closing path of length at most E. Thus the same alternative applies to enclosed raws with such a small closing price at distance \(d\ge p/S\). Availability of that exterior is an additional condition.

## 2. Parameters and the local partition

Use [the absolute physical binary height estimate](physical_width_minimum.md#5-making-the-loss-explicit-in-shape) from [deterministic parallel](deterministic_parallel.md). Its last calculation gives an absolute \(b_0>0\) such that any actual full binary tree of the specified incompatible splits, with node maxima at most p, has height less than \(p\,2^{-b_0\sqrt{\log_2 p}}\) for sufficiently large p. This uses its height calculation alone, which is independent of the width hypothesis in the separate minimum statement. The bounded donor and order license are those of the physical height proof. Choose \(0<\beta<b_0/1000\), so the height bound is at most \(p/S^{1000}\). Put
\[
          T=\lfloor p/S^2\rfloor,\qquad
          D=\lfloor p/S^{40}\rfloor,\qquad
          r=\lfloor p/S^{60}\rfloor .
\]
In particular all these numbers diverge and \(S^{O(1)}=p^{o(1)}\). Call an ordinary raw occurrence heavy when its own maximum exceeds T. A raw of maximum above T is also above \(p/S^2\), since prices are integers.

Suppose throughout that the second alternative of §1 fails. In a heavy rigid opening \(R-e\) every simple logical path has sum of true maxima at most \(20p\). To recall why, the terminal maximum of the opening is at most p by physical substitution. Each marker-free circuit can be approached twice disjointly from the terminals, so has true maximum at most \(2p\), by the two complementary arcs. A circuit through e is itself a terminal traversal after e is omitted. Use the [ten-cycle cover](unrestricted_paths.md#2-arbitrary-paths), ignoring the marker in each measurement.

We use a local operation inside such an opening. The graph tested is the opening with at most one further slot deleted, or a nonsingleton shore after deleting e and two other edges of a three-edge cut. Thus all logical sites except at most six retain every R incidence. Prescribe two different connected logical terminals whose passage maximum in this test is at most p. Choose P **shortest with edge lengths equal to the true slot minima** in the test. Every logical step costs at least one. Thus the number m of its steps is at most p. A proper P-ear between contacts at least r steps apart has physical maximum at least r, since even its minimum is at least the price at minima of the intervening P portion.

Partition the \(m+1\) P sites into consecutive bins of r sites, with at most one shorter last bin. For each two nonadjacent bins hit all proper passages between them by a vertex cut, allowing their tips. Indeed take just the off-P sites and their incidences to those bins and direct edges between the bins. A matching of vertex-disjoint passages has size at most \((20p/r)^2\). On a monotone subsequence in the two tip orders all its ears concatenate in a single simple zigzag path, realizing their true maxima. Vertex Menger and the two-order bound therefore give the cut. The union Z of all these cuts has
\[
                    |Z|=O((1+p/r)^4)=O(S^{240})\le S^{250}.
\]
Consequently \(|N_R(Z)-Z|<p/S^{15}\).

Partition the P sites separately into tiles of D consecutive vertices and at most one shorter remainder. Keep the P edges inside each tile. In the test graph with Z removed each component off P has surviving P contacts in at most two consecutive bins, or none. Put each with nonempty contacts all in one tile into that tile together with all its surviving incidences there. Also put in every chord with both ends in one tile and outside Z. Keep the true slots of each retained edge. Restore all P vertices in their tiles even if in Z. Reserve the original single P edge between consecutive tiles as an independent connector. Empty one-site menus mean a trivial passage at that site.

These tiles are disjoint and connected, with independent through choices on the original P. Write \(z_i\) for the number of physical sites below degree three in tile i including its endpoints in the count. The sum satisfies
\[
            \sum_i(1+z_i)
                =O\left(1+|Z|+p/S^{15}+(1+p/D)(r+1)\right)
                =O(p/S^{15}).                                   \tag{2}
\]
Indeed apart from the original damaged sites, the sites in Z or neighboring Z, and the tile ends, an omitted incidence can only be at a P contact within \(2r+2\) steps of a tile boundary. The open interiors of the omitted slots are **absent**. A remaining damaged end of any omitted slot is a logical site. Every retained slot has full interior stars. In particular (2) charges distinct neighbors rather than every deleted edge. This is why a heavily used high-degree vertex alone need not be charged by its degree.

## 3. Output of one partition

For a tile of true through maximum \(p_i\le T\), keep one of the following two outputs.

* When \(p_i>C_1(1+z_i)\), keep the entire physical tile-end menu. It has a unit pair, linear excess cardinality \(|A_i|-1\gtrsim p_i\), and
\[
                            p_i-2d_i\ge c_1 p_i
\]
where \(d_i=\min A_i\). Take \(C_1\) a sufficiently large absolute constant by [ordinary counting](linear_terminal_unbounded.md), [the through-core unit test](physical_tile_cut.md) and [the damaged margin](damaged_margin.md). The total degree deficit in that test is at most \(3z_i\).
* Otherwise use the P portion at minima, charging its physical cost, at most \(C_1(1+z_i)\), entirely as fixed units. The trivial tile is included here.

The tile maxima sum to at most p, since they can all be used simultaneously. For the at most \(p/T\) tiles with maximum above T, use just the original P portion with each slot available in full. **Unpack** each whole nonbare slot into its immediate raw terms and unit joins. Also unpack the inter-tile connectors this way. The total number of logical steps unpacked is
\[
                          O((p/T)D+1+p/D).
\]
Small raw terms will be kept with their entire menu. Heavy raw terms go on a list for further processing. Every heavy immediate term on P necessarily occurs on the list: a slot in a low tile is on a through passage of that tile and thus cannot hold that term.

For accounting, a slot with j immediate raw terms has at most \(j+1\) fixed units, by the [series convention](general_pole_geometry.md#physical-bodies-and-decomposition). If a local operation emits K raw terms, small or heavy, and u fixed units including the frozen tile costs, then
\[
                u-K\le O\left(p/S^{15}+(p/T)D+1+p/D\right)
                         =O(p/S^{15}).                          \tag{3}
\]
The retained good tile menus do not count as raw terms in this inequality. Every output combination with any choices in the listed heavy raws is an actual through path. All fixed costs use actual prices of the original route or its held terminal sections.

## 4. Choosing the heavy expansion

Starting at X process actual heavy raw occurrences. Always distinguish their immediate raw terms, even within a single slot. Compatibility means that the two terms can be used on the same terminal template of this raw. Within a slot they are compatible. In a rigid opening any one slot has at most one incompatible slot, forming the [three-edge cut](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) with the marker and the given slot. In a parallel opening the two slots are alternatives.

Use these nonbinary rules.

1. With no immediate heavy term, take a local operation on the whole opening. With just one, avoid its entire slot. This still leaves a terminal path, by 3-edge-connectivity or the other parallel branch.
2. Except at the binary split below, if the heavy terms all lie in two incompatible slots with one containing exactly one such term and the other at least two, delete the former. In every remaining case where some pair is compatible, take the whole opening. If both incompatible slots have at least two heavy terms each, either choice still gives at least two retained terms.

In a rigid case take the partition operation of §§2–3 at the two marker ends, with the indicated deletion if any. In a parallel case use a minimum-price permitted branch and unpack that whole slot directly. Its accounting charge in (3) above K is at most one. Whenever a nonbinary operation continues on exactly one heavy term, its parent maximum exceeds the continuing maximum by more than T. Indeed there exists a compatible **other** heavy term, whether or not the minimizing route uses it. Otherwise every other heavy term lies in the sole incompatible slot and the stipulated deletion would have forced at least two terms. The compatible other can be realized with the continuing maximum on a genuine path for this separate numerical comparison.

The remaining case is a binary split. Exactly two immediate heavy terms lie in separate incompatible slots. Use the [actual binary expansion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit). Keep one such child, its slot's further raw terms and actual units, and also the two shore turns from the marker contacts to the chosen slot in the nonsingleton shores in the rigid case. The turns and continuing slot are genuinely independent. A parallel node needs just its two leads and the full chosen serial list. A shore is 2-connected with three distinct contacts unless a singleton. For a nonsingleton shore of true turn maximum at most T keep its full turn menu. It has a unit change, linear excess cardinality and
\[
                            p_i-2d_i\ge c_1 p_i-O(1)            \tag{4}
\]
by [one-spare unit variation](spare_unit.md), [ordinary counting](linear_terminal_unbounded.md) and [the damaged margin](damaged_margin.md). Count at most two such constant losses per binary step. For any turn of maximum above T perform the partition on that shore at the two designated contacts. All raw terms encountered there are small, since the only immediate heavy terms of the parent were the indicated two. The two shore choices have all comparisons in the same original opening. No new 3-connected skeleton is presumed inside a shore.

To choose the binary continuation start at any heavy occurrence and take a **shortest downward succession of binary choices to reach a nonbinary step**, stopping at once if that is the current step. This exists by strict decrease of order. If its length is b, every node before depth b in the unrestricted tree of these choices must split into exactly two real incompatible heavy children. This is a full physical binary tree, even with the additional raw siblings in the chosen slots. The expansion of large turns in the accounting does not affect that original tree. Hence \(b\le p/S^{1000}\) by §2. At the nonbinary step recurse separately on each emitted heavy child.

## 5. Summing the costs on the one actual expansion

The realized tree with vertices only at processed heavy raws has at most \(p/T\) leaves. Their original full menus add after translation to the starting price menu by simultaneous substitution, so their maxima together cost at most p. The number of branching vertices is at most the same. The differences
\[
      p_{\rm parent}-\sum_{\rm continuing\ heavy\ children} p_{\rm child}
\]
are nonnegative and sum telescopically to p. Thus §4's unary nonbinary steps cost at most \(p/T\) occurrences. The number of turns above T in binary steps is at most \(p/T\) as well: their independent full maxima fit in the indicated differences, irrespective of the later choice of a cheaper route within them. In particular there are \(O(S^2)\) partition or parallel nonbinary calls and large-turn calls together. Every binary stretch was chosen with the preceding bound, so the total binary count is \(O(p/S^{998})\).

Let U be the final number of fixed units and q the final number of retained unexpanded small raw terms. When local inequalities for fixed units minus emitted terms are added, every continued heavy term must be charged back once. At each binary expansion of the actual crossing slot the charge above the raw count is at most one. Equations (2)–(3), the total number of processed occurrences, and the direct parallel calculation give
\[
                          U-q=O(p/S^{13})\ \text{from above}.    \tag{5}
\]
There are \(O(p/S^{998})\) small shore terms with the possible constant loss in (4). This uses no count of the total number of small terms.

The terminal menu contains the sum of all retained raw, good tile and small shore menus with shift U. They have positive integer extrema \(d_i,p_i\), each with \(p_i\le T\), a unit difference and \(|A_i|-1\ge c_2 p_i\). Each ordinary raw has the extra margin
\[
                         p_i-2d_i\ge2+c_2p_i
\]
by [the two-unit margin](bare_count_prices.md#1-statement-and-charging-convention), decreasing the common constant \(c_2>0\) as necessary. Put \(V=\sum p_i\). The excess of the full upper hull endpoint over twice the full lower endpoint is therefore
\[
 \sum_i(p_i-2d_i)-U
       \ge c_2 V+2q-U-O(p/S^{998})\ge c_2 V-O(p/S^{13}).
\]
Furthermore \(d\le U+\sum d_i\le 2V+O(p/S^{13})\), by (5) and \(q\le V\).

The [uneven sumset test](uneven_sumsets.md#an-uneven-sumset-test) now loses only \(O(T)\) at either end of the hull, since the total excess cardinality is at least \(c_2 V\). If the guaranteed interval is empty, \(V=O(T)\) by the same lower bound and the trivial cardinality upper bound by the summed diameters. In that case \(d=O(T)\) and the singleton at d suffices after increasing C in §1. Otherwise the guaranteed excess is at least
\[
                         (c_2/2)d-O(p/S^2).
\]
This proves the first alternative and completes the result. The proof does not claim that its final through route minimizes the original raw. Its minimum can increase on the selected substitutions, which is compatible with the last estimate.
