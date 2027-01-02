# Short activated arms landing on long external paths

2 January 2027 UTC. This strengthens [the mixed-window test](mixed_savings.md). The arms need not share many **equal** last sites. They may land at different positions of external paths whose total length is on the same order as the tested path, up to a small power. No routing through those external paths is assumed in advance. In the last case pair the landings in their order on the external path. These new ears can have either sign of price change, so prepare two orders of cycle, one just above a power and one just below.

## 1. Statement

Use [the mixed price hypotheses and notation](mixed_savings.md#1-setup), including \(B=10^6\), \(p=H^\xi\) (lowercase p here), \(0<\xi<10^{-10}\), a dyadic-free host with subpower bisection, and the arithmetic and edit inputs there. Add [the ordinary short-change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions). A physical path Q has length in \([H/p,H p^{o(1)}]\) and its ends have ambient distance \(p^{o(1)}\). Use the same edge-disjoint windows with all but \(o(|Q|)\) edges covered, each of length \(l\le H/p^{180B}\). Private windows retain all their conditions. In each arm window require at least \(l/p^2\) distinct internal positions carrying arms with two consecutive prices through \(p^{o(1)}\).

The arms may now land anywhere on at most \(H/p^{500001}\) pairwise disjoint simple external paths, called donors, of total order at most \(Hp\). Singletons are allowed. No site receives more than \(H/p^{10^9}\) arms. The donors are entirely off Q and the private window options. All arm interiors including alternatives are disjoint from one another, the donors, Q and the other window options. A unit pair uses the same starting site and the same final site. Different arms can have the same final site.

Under these conditions the configuration is impossible at sufficiently large H. In particular, in a test with one external donor of order \(O(H)\) and one arm per designated position, some individual donor site would have to receive \(H^{1-o(1)}\) arms if the other hypotheses hold with the indicated powers for arbitrarily small fixed \(\xi>0\).

## 2. One label per block

Partition each donor in its path order into disjoint blocks of \(\lceil p^{510000}\rceil\) sites, allowing a smaller final block. Use their names as labels. There are at most \(H/p^{500000}\) labels, and each receives at most
\[
                             H/p^{10^8}
\]
arms. All uses below are single turns at a label. Such a turn between positions i,j on Q follows their two arms and the **unique intervening segment** in the donor block. It may use a zero-length segment, and is simple with two prices differing by one. Its cost is at most \(p^{510001}\). No interior of such a turn can meet a turn using a different label unless a position was selected twice, which will not be allowed.

Apply [the short return, maximization of private windows and three stopping scales](mixed_savings.md#2-three-stopping-distances). On the return or on an edit, if an added site meets a donor block, discard all its arms. This costs at most \(H/p^{10^8}\) per added site in place of the old \(H/p^{10^9}\). An open arm hit costs one. These costs are negligible for the same tests, since even \(p^{9002}H/p^{10^8}=o(H/p^{10000})\).

Thus there is one cycle of length \(H/p^2\le M\le H p^{o(1)}\). Write D for the largest power through \(4M/5\), \(G_a=\lceil M/p^a\rceil\). At the first stop, of length \(D+(2G_{50},3G_{50}]\), either enough whole private windows survive for the [private finish at \(a=10B\)](mixed_savings.md#2-three-stopping-distances), impossible, or at least \(M/p^3\) arms are still available. In notation for the interval just used, the difference above D is an integer greater than \(2G_{50}\) and at most \(3G_{50}\). Every kept arm and its donor block now miss the cycle except at the actual start of the arm. The donor order remains independent of this cycle order.

## 3. A turn whose price depends on both positions

Use [the middle-position calculation](mixed_savings.md#3-the-successive-middle-tests) in the new order around the first-stop cycle, with the original panel sizes \(W_t\sim M/p^{1000+t}\) through \(t=100000\). If at least \(M/p^4\) middle positions occur at a level, the same supply of panels has at least \(4W_t/p^5\) such positions each. Excluding any \(p^{300000}\) labels still leaves at least \(2W_t/p^6\) of them in one subpanel, by the label cap and the subpanel count. We check the [two-label menu condition](colored_savings.md#4-obtaining-the-offers-from-interior-occurrences), where the arm length estimate for individual labels cannot just be imported.

Set \(U_0=p^{510001}\). Discard positions within \(10U_0+10\) of the ends of this subpanel. Use one remaining position j on the left and all later remaining k with \(k-j>10U_0\) and a **different** label. This leaves at least \(W_t/p^7\) values of k because \(H>p^{10^{10}}\) and even the whole first label costs at most \(H/p^{10^8}=o(W_t/p^6)\).

For each k take an earlier occurrence i of its label and a later occurrence l of j's label in the two exterior subpanel ranges of this panel. Then \(i<j<k<l\). Fix one true turn of price \(a_{ik}\) between i and k and one of price \(a_{jl}\) between j and l. Neither price need be a sum of functions of the two positions separately. Take the actual savings
\[
        k-i-a_{ik},\qquad l-j-a_{jl},\qquad
                  j-i+l-k-a_{ik}-a_{jl}.
\]
For the third move follow the first turn from i to k, the reversed middle to j, and the second turn to l. Its ends and both physical donor segments are private in this one move. All three savings are positive by the clearances. The first two less the third give \(2(k-j)\), and changing one arm gives a unit difference between two positive savings. These are legal window options using at most two different block labels. Hence \(1\in V-V,\ |3(V-V)|\ge W_t/p^8\) for the savings menu V including zero.

The [integer matching of these offers](colored_savings.md#3-the-integer-batches) now applies verbatim. Indeed its target is between \(2G_{50}\) and \(3G_{50}\). The ratio to \(W_t\) is between \(p^{100}\) and \(p^{110000}\), and the number of suitable panels exceeds the required step count. Repeated labels are excluded, so the turns in the selected options have disjoint actual donor support. This would give D on one true cycle.

Thus the [little branching count](mixed_savings.md#3-the-successive-middle-tests) leaves at least \(M/(2p^3)\) positions on whole final panels of order at most \(W_*=W_{100000}\), with each label in at most \(p^{1001}\) final panels. This is still before assigning a label to just one panel.
## 4. Prepare both directions before choosing the sign

From this **same** first-stop cycle make two independent continuations at edit cap \(G=G_{3000}\). Stop at first length at most \(D+3G\) in one, and at most \(D-2G\) in the other. Their two differences in absolute value from D belong to \([2G,3G]\), with opposite signs. The same [edit budget](mixed_savings.md#2-three-stopping-distances) holds for each. All lengths stay above \(M/3\), and the cap, length-drop comparison and \(O(p^{9001})\) insertion bound are unchanged with this constant alteration. Each continuation drops only \(O(M/p^{50})\) old edges in total, including its inserted-edge charge.

Retain just the whole panels whose paths survive on **both** cycles. A panel lost in its entirety costs its missing edges. A panel only partly retained has an internal boundary at an inserted edge. At each new site in either test discard any arm hit openly and any entire block hit on the donor, at cost through \(1+H/p^{10^8}\). Thus total loss in positions is
\[
       O\big(M/p^{50}+p^{9001}(1+W_*+H/p^{10^8})\big)
                                                    =o(M/p^3).
\]
Keep one panel of most occurrences per label, discarding that label's arms on all others. This leaves at least \(M/(3p^{1004})\) positions. Every assigned panel and label family is equally available on both cycles. Reversal of an old panel does not change its price list.

## 5. Repeated and single actual destinations

Distinguish the **physical sites** of the donors from the block names. If at least half the remaining positions use physical sites with more than p arrivals, work only with these sites and use the [ordinary star count on panels](mixed_savings.md#4-the-finer-stop-after-little-branching). Indeed separate the starting positions by more than four times the subpower arm bound on each panel, using a most numerous residue in the panel. This costs a factor \(p^{o(1)}\). The total number of physical destinations is at most the number of starting positions before this separation divided by p. Thus it is negligible after separation. Both signed maps on a destination are injective at any chosen prices by spacing, and the same argument gives aggregate excess at least \(M/p^{1007}\) on the panels. At a panel with a turn, both choices on one arm give the gcd-one condition. All turns here use just their common physical final site and no donor edge. Every resulting price is at most the old panel length by the spacing. The [uneven sum theorem](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) therefore gives the needed savings at the upper stop as in that calculation.

Otherwise use just sites with at most p arrivals, keeping one arm per such physical site. This retains at least \(M/(6p^{1005})\) positions. Pair them within each block in their order on the donor, omitting at most one per block. These losses are negligible by the number of blocks. The paired ears now have disjoint open supports, even when viewed as alternatives in one panel. Different starts are still distinct.

The total of the larger ear prices over these pairs is \(O(Hp)+Mp^{o(1)}\le M p^4\) eventually. Each donor edge is used at most once, including the segment backing both prices of its turn. Omit pairs of cost above \(p^{1200}\), losing at most \(M/p^{1196}\) more. At least \(M/p^{1007}\) pairs remain. Compare each pair with its span on the panel and choose one of its two prices different from that span.

Use all genuine endpoint paths supported by each panel and its indicated pairs as the price menu there, including the unchanged panel and both versions of each turn individually. The [distinct starting positions theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) gives total excess cardinality \(K\ge M/p^{2300}\) by its count at the at most \(p^{1200}\) different ear prices. If the count separates the two signs or the two orientations use the sum of those bounds, changing only the fixed constant. Every panel with such a turn has two consecutive prices. The menus on different panels have disjoint open supports and the same actual ends as the old portions on either cycle.

Write S for their total width. It is between K and \(M p^5\), since a simple path costs at most the panel edges plus all the ear costs there. The maximum individual width is at most \(W_*(1+p^{1200})\), by counting pairs at their different starting sites. Thus the loss at either end in [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) is at most
\[
               12W_*(1+p^{1200}) S/K=o(G).
\]
Let the sum of all **changes** from the old portions range from \(-a\) to b, with \(a,b\ge0\). All integers are attained except possibly within \(o(G)\) of these extremes. Since \(a+b=S\ge K\gg G\), one of \(a,b\) exceeds \(4G\).

If \(a>4G\), retain the upper-stop cycle and choose the required negative change. Otherwise use the lower-stop cycle and the required positive change. The gap magnitude is between \(2G\) and \(3G\), so in either case one genuine simple cycle has length D. This proves §1. No two paths on the different stops were combined.

The conclusion concerns a prescribed path with enough real short arms to a disjoint set of paths. It does not assert the existence of that configuration in an arbitrary minimum.
[Finite controls](expander_donor_check.py) and [receipt](expander_donor_check.txt) test the alternating path identity with variable donor distances, disjoint pairings inside a donor, choices of either stopping sign and the power budgets.
## 6. A sparse loss on a cycle that is already closed

We record the cycle form used for [disordered contacts](expander_rail_distance.md). Take \(H\ge n^a\), fixed \(a>0\), and \(p=H^\xi\) as in §1. Let a simple cycle have a designated subarc of H edges, and let its remaining length be \(o(H)\). Suppose at least one site in every \(r=n^{o(1)}\) consecutive internal sites of that subarc originally had a designated activated arm. Drop at most \(Hn^{-\gamma}\) of the designated starts for some fixed \(\gamma>0\). For all those retained assume the same price and privacy conditions, missing the entire cycle except at their starts, and with the donor order, number of paths and multiplicity caps of §1. Such a cycle is impossible.

Indeed partition the H edges into complete successive panels of \(\lfloor H/p^{181B}\rfloor\) edges and one shorter tail, with \(B=10^6\). Every complete panel begins with at least its length divided by \(2r\) designated internal starts, since its length dominates r. Drop a panel if fewer than half survive. Their total length is at most \(4r H n^{-\gamma}=o(H)\), and the retained panels have at least their length divided by \(p^2\) usable starts. The uncovered arc and the tail cost \(o(H)\). Apply §§2–5 directly, **beginning at the true cycle**, with no short return step and \(M=H+o(H)\). All good windows are of the arm type, so the first stop necessarily retains the required arm case. This proof requires only the initial regularity of the starts **before** the declared losses. The original arms at lost starts need not occur on this cycle.
