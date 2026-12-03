# Unequal children in a tree of physical forks

Take a finite rooted full binary tree. At a leaf place any dyadic-free cubic-interior ordinary pole with nonadjacent terminals and a simple 3-connected cap. At each internal vertex use the same-sided K4−st fork with its two child poles in the two replaced stems. The children can have different orders, spectra and depths. If the resulting physical pole is clean and narrow, its terminal distance d is **less than 32768**. In particular the construction cannot give narrow dyadic-free poles at unbounded distance, even with arbitrarily many different leaf inputs. This bound is finite and not a claim that an example exists below it.

For leaf i write h_i for its depth and a_i,b_i for its shortest and longest terminal lengths. The root spectrum contains S_i+[3h_i,4h_i]. For two distinct leaves i,j whose lowest common ancestor has depth t, that ancestor supplies physical simple cycles of all lengths

    S_i + S_j + [3(h_i+h_j−2t)−1, 4(h_i+h_j−2t)−2].

Indeed the two child paths meet only at the central vertex of the fork and close along either arc of the opposite triangle. All choices along the descending paths take place in separate copies. The displayed formula also covers sibling leaves, with offsets 5 and 6.

At the root let Δ=b−2d, which may be positive for the next inequalities. For each leaf, writing δ_i=b_i−2a_i, one has

    d ≤ a_i+3h_i,       δ_i ≤ 2h_i+Δ,       41δ_i ≥ 15a_i−117.

The first inequality follows by realizing that leaf's shortest path. The second uses b_i+4h_i≤2d+Δ. The third is the physical leaf bound in SerialWidthMargin.md.

Suppose Δ≤0. Give each leaf the triple (h_i,a_i,b_i) as a color. Each of the three coordinates is at most 2d, and there are at most (2d+1)^3 colors. The leaf masses 2 to the power −h_i sum to one. Some color has mass at least the reciprocal of the color count. Let h,a,b_0 be that color's data, and let k be the ceiling of the binary logarithm of the color count. At most k levels below depth h fail to split this particular color between the two children of some vertex. Indeed if r levels do not split it, there are at most 2^(h−r) leaf addresses of that color: at those levels each surviving prefix has only one continuation. No assumption about the relative positions of different colors is needed.

Thus, among 0≤i<h, all but at most k offsets of stage index i supply the three intervals [6i+5,8i+6] added to 2a,a+b_0,2b_0. If h≥4k+3 their union of offsets contains [24k+17,8h−8k−2]. Start at the first surviving i≥3k+2; it is at most 4k+2. Each subsequent index gap is at most k+1, so its interval meets or abuts the previous interval. The last surviving index is at least h−k−1.

Write δ=b_0−2a. Narrowness gives δ≤2h and hence a≤(82h+117)/15. If h≥60k+49, then

    8h−a−δ ≥ (8h−117)/15 ≥ 32k+18.

The three translates by the sums of extremes therefore meet or abut, since their spacing is a+δ. Their union reaches from 2a+24k+17 to 2b_0+8h−8k−2, at least twice the lower endpoint minus two (use δ≥3 and h≥60k+49). This gives a physical dyadic. Consequently h<60k+49. Also 15d≤127h+117 by the leaf inequalities above. If 2^m≤d<2^(m+1), then k≤3(m+2). For m≥15, 2^m exceeds [127(180(m+2)+49)+117]/15, first by direct arithmetic at m=15 and then by induction. This proves the bound.

For direct finite tests, let K(h,a,b_0) count the indices i<h where one of the three same-color intervals contains a dyadic. Any actual tree must satisfy

    1 ≤ Σ_(allowed h,a,b_0) 2^(−K(h,a,b_0)).

The stronger pair test uses all four sums of extreme lengths for two *different* leaf types at each possible common-ancestor depth. Every ancestor on a retained leaf's address has a nonempty sibling subtree. Therefore its type can be deleted whenever all the remaining types at that sibling position necessarily create a dyadic. This pruning preserves all real trees. Extrema tests alone need not certify the existence of leaf graphs.
