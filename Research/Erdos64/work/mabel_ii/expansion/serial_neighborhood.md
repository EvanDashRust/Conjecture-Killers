# A large detour in a minimum forces a sparse serial neighborhood

1 January 2027 UTC. Use [the internal-join convention](../../astra63/reallocated_joins.md) and the [central donor insertion](../../astra63/ratio_donors.md#a-donor-in-the-actual-hole) at either **actual order minimum**. A strict overall decrease is sufficient. In particular the edge tie-break is unnecessary. We first give finite inequalities in the observed prices. A fixed-cutoff consequence for thin balls uses additional inputs.

## 1. The two charges

Use a genuine private two-terminal chain as in [the serial descent](radial_uniform_serial.md#1-whose-minimality-is-used), in a graph H attaining either the ordinary minimum n or the one-defect minimum N. At the latter the possible defect is outside the open chain. The nonbridge blocks are simple dyadic-free, with two bivalent ports and all other sites full, each individually of order **strictly below N**. Internal joins are unit edges or identifications, and any exterior leads are retained. No additional edge can meet an internal chain site. The different blocks have passage menus \(A_i\), minima \(d_i\), maxima \(p_i\), and maximum successive gaps \(g_i\). Every block supplies a unit step, so \(g_i\ge1\). Fix a genuine ordinary donor P of order v. A bounded v is possible by [the bare leaf argument](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold) when any block exists.

The finite version can use a measured \(0<c\le1\) for which \(|A_i|-1\ge c p_i\) on the list. For an absolute c use [linear terminal cardinality](../../astra63/linear_terminal_unbounded.md#1-statement) and the unit pair. Put \(K=\lceil12/c\rceil+1,\ \xi=1/(4v)\), and
\[
                     F=\{i:p_i\ge16v(d_i+1)\}.
\]
For every nonempty \(I\subseteq F\) put \(P_I=\max_{i\in I}p_i\). Then
\[
                  \boxed{\sum_{i\in I}p_i< K P_I/\xi.}         \tag{1}
\]
For a single \(i\in F\), **all** other blocks of maximum at most U, whether in F or not and with no frequency restriction, satisfy
\[
        1\le U\le \xi p_i/K\quad\Longrightarrow\quad
         \boxed{\sum_{j\ne i,\ p_j\le U} p_j
                   \ \le\ c^{-1}(g_i+2KU).}                    \tag{2}
\]
This is also a local necessity on a physical witness circuit. If only i is replaced by the donor construction and we follow any new dyadic through the replacement, we can use in (2) any list of other actual ordinary bodies traversed by this circuit which allow independent variations together with i in the original graph. It need not be a serial list in the original graph. No estimate on the rest of the exterior is needed.

## 2. Actual comparisons

For each chosen i replace it by \(k_i=\lfloor p_i/(2v)\rfloor\) fresh copies of P in series with single unit edges between them. Thus \(k_i\ge2\), the order is at most \(p_i/2\), strictly smaller than the old order, and each new price x satisfies
\[
                 d_i+\xi p_i\le x\le p_i-\xi p_i .
\]
Indeed \(x\ge 2k_i-1\ge p_i/v-3\), and \(x\le k_i v-1\). Keep every interface between old blocks, including all identifications, without change. A replacement supplies two incidences at either end, has nonadjacent ports, and all its private sites are full. There is no new loop or duplicate. All internal cycles are confined to single copies or unchanged blocks. A cycle crossing a replaced block in a series string uses each such block once and also every other constituent between the terminal ends. One may test a shorter sublist by freezing the other positions, even if the changed positions do not form an interval in the string. The same argument applies to a single private block anywhere with its two ports left intact.

For any chosen list S with maxima at most B, [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) gives every integer between the summed extrema after trimming at most KB at either end, interpreting an empty interval literally. Indeed the summed excess cardinality is at least c times the summed width, and each menu has difference gcd one. For (1), if the stated inequality fails, replace all of I. The total price on them always lies in this trimmed interval at \(B=P_I\). Every new crossing cycle lifts to one original simple cycle of the same length by joint substitution. Thus there is no dyadic in the smaller graph, impossible.

For (2), replace i alone. Take the dyadic forced by the smaller order, necessarily crossing the replacement. Use the old menu of i and the additional list S of blocks traversed independently on this crossing. If \(c\sum_S p_j>g_i+2KU\), the trimmed interval of the other blocks has width at least \(g_i\), since their true widths sum to at least \(c\sum_Sp_j\). Its translates by successive members of \(A_i\) overlap. They cover the entire joint range except KU at each end. The particular new price in block i is at least KU from both old extremes. Thus the old joint range realizes the new price with the same frozen exterior. This is a genuine lift of the dyadic, proving (2).

One variant makes no cardinality or gap estimate on the other blocks. In any shorter replacement with new transit having clearances \(a,b\) from the two old extremes of i, consider any independent choices on the rest of this particular crossing with price set T. If T has an integer interval \([l,u]\) with \(u-l\ge g_i-1\), then no new hit can use an exterior price in \([l-a,u+b]\). Indeed \([l,u]+A_i\) is full between its own extremes. In particular one mandatory adjustable part suffices, provided it has enough consecutive prices **at this location**.

## 3. A dichotomy for all constituent prices

For this consequence use also the [detour divergence theorem](../../astra63/physical_detour_diverges.md) on strict-order ordinary bodies in its uniform form. Explicitly the additional parameter is a fixed J bounding the maximum of any raw with \(p<16v(d+1)\). All assertions here are valid for an observed finite list with this property, whether or not a universal J is known. We do not assume an evaluated J or infer one from a finite value of N. One may instead require the fixed-ratio case of that theorem.

Increase J to at least \(16v\). There is a fixed \(J_1\ge K(J+1)/\xi\) and an absolute constant C depending on these data such that each chain has one of the following properties.

* Every block has \(p_i\le J_1\). Their individual orders are bounded by a constant depending only on \(J_1\).
* With \(P_*=\max_i p_i>J_1\), one has
\[
                \sum_i p_i\le C P_*,\qquad
             \#\{i:p_i>J\}=O(1+\log P_*),
             \qquad
             \#\{i:p_i\le J\}\ll 1+g_* .                        \tag{3}
\]
Here \(g_*\) is the gap at **any** constituent attaining \(P_*\). If only the crossing of one edge in a physical graph is being tested, use the individual (2), since the simultaneous deletion argument for (1) needs the whole sublist on every crossing.

Indeed a block contains no hanging part and has circumference at most twice its terminal maximum, by two disjoint approaches to each cycle. Thus bounded order in the first case follows for instance by [the physical order bound](../transfer.md#1-a-logical-order-bound-before-expanding-any-slot). Apply (1) on all blocks above J and separately on each doubling band above J. Apply (2) at a largest block, with \(U=J\), to bound the remaining sum by \(O(1+g_*)\). This proves (3). Without J, exactly the same conclusion on the summed maxima holds whenever the indices outside F have bounded price as indicated. A more general immediate bound replaces the total outside F by \(O(g_*+U)\) plus the entire price of the outside-F indices above U.

Under the additional uniform [vanishing gap bound](../../astra63/vanishing_gaps.md), (3) forces the entire chain minimum to be \(o(P_*)\) in the second case at growing \(P_*\). To see this apply (2) to any fixed price cutoff and then use \(d_i+1\le\epsilon p_i\) above a sufficiently large such cutoff by detour divergence. This includes the cost of at most one more unit connector than there are blocks. A bare edge is handled separately. The use below needs only (3), so no gap rate is required.

## 4. The whole long portion of a thin corridor uses a fixed catalogue

Take an actual clean family of private chains as above in H, meeting only at shared ends, with at most \(C_0R^s\) chains and total order \(O_{C_0}(R^{1+s})\). Suppose \(R\to\infty\), \(0\le s<\delta\), and they carry \(\Omega(R)\) summed minimum price. Here \(\delta\) is from [the guarded path bound](radial_uniform_all.md#1-statement-and-order-convention). One source is [the delayed chains in a thin ball](radial_uniform_activation.md#2-delay-at-one-arbitrary-root). Under the fixed J input just stated, **the entire second class in (3)**, including all the bounded blocks on those same chains, has summed maximum
\[
                              O_{C_0}(R^{1+s-\delta})=o(R).       \tag{4}
\]
In fact on each such chain choose a largest nonbridge block of order \(v_i\) where largest here means its terminal maximum is \(P_*\). Its two bivalents and \(v_i<N\) give \(P_*\ll v_i^{1-\delta}\) by the path bound applied to the block itself. The sum of these powers is \(O_{C_0}((R^s)^\delta(R^{1+s})^{1-\delta})\) by concavity. Now (3) and the join count prove (4).

Consequently we can retain \(\Omega(R)\) of the original minimum travel on chains **made entirely** of a single bounded catalogue, with the same cap \(J_1\) even when the thinness factor \(R^s\) grows. The upper constant may depend on the fixed path and detour inputs. The catalogue itself is independent of \(s,C_0,R\). Each retained constituent has bivalent ports in its own block. On one chain there are boundedly many identifications by [the reallocation inequality](radial_uniform_serial.md#1-whose-minimality-is-used). By [the strict gain test](radial_uniform_serial.md#2-a-linear-bound-on-all-admissible-increases) with \(U=J_1\), only boundedly many constituents per chain admit one of the indicated order changes. The [finite type comparison](../../astra63/string_trade.md#three-integers-per-block) also excludes all but boundedly many per chain off a single supporting line for the catalogue, applying its internal-join proof with the actual order minimum. Indeed each comparison saves at least one vertex with the two outer degrees unchanged and with all new prices supplied on the old sublist. It needs only the block orders strictly below N.

Split away all these exceptional blocks, cut at the identifications and trim isolated bridge ends as needed. The resulting \(O_{C_0}(R^s)\) straight strings still have \(\Omega(R)\) blocks in all. In particular one of them has \(\Omega_{C_0}(R^{1-s})\) successive bounded blocks, with a unit bridge between successive blocks. The near-power obstructions of [the triangle substitution test](radial_uniform_serial.md#3-two-elementary-changes-giving-unit-gain) hold at the two ports of **each** retained block. Each string is in the original graph even if these may be reordered in a smaller-witness test.

An estimate on the price tail alone which deletes even a small positive fraction of the blocks would by itself bound only the *average* length of the resulting fragments. For a diverging consecutive length at fixed cap we used the full-chain distinction (3). No bound here forbids the surviving strings or estimates the activation time of any one of their real returns.

For fixed linear thinness the [finite catalogue proof](radial_uniform_catalogue.md) removes the additional detour hypothesis. For the endpoint arithmetic of §§1–2 here see [the arithmetic controls](check_boundary_turns.py) and [receipt](check_boundary_turns.txt), including the sharp one-step failures for the extra interval test.
