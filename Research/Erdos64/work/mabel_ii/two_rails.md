# Two arbitrary physical rails with no external path bound

1 January 2027 UTC. This removes the qualification of the surrounding opening in [the two-rail application](several_hubs.md#7-direct-physical-application) for rungs with a relative upper bound. A local closure pays for a family of intervals, and a single simple cycle pays for all the selected changes of order.

## 1. Result

In a finite simple graph without simple cycles of length \(4,8,16,\ldots\), take two disjoint physical paths X,Y with at most L edges each. At distinct integer positions \(x_i\) on X offer private passages to arbitrary positions \(y_i\) on Y. A passage meets the two paths only at its ends, its price counts all physical edges, and the supports of different passage menus are disjoint except for coincident ends on Y. Assume that the offered maxima \(p_i\) tend uniformly to infinity, \(p_i\le C L\), C fixed, there is a unit difference on each menu, and uniformly
\[
                  |A_i\cap I|\ \ge\ |I|/2-o(p_i)
                     \qquad (I\subseteq[1,p_i]).                \tag{1}
\]
Then there are **\(o(L)\)** passages. In particular no hypothesis on the maximum length of paths in the ambient graph, the order of the two sets of tips, the number of distinct Y tips or the price scales occupied is necessary.

We use [multiple exterior labels](several_hubs.md), [simultaneous one-label sparsity](many_scales.md), the [two-interval transversal](../astra63/arbitrary_ladder_matching.md#a-geometric-cutting-calculation) and the displacement selection of [weighted inversion blocks](../astra63/dense_weighted_rails.md#2-weighted-inversion-blocks). Only integer prices of actual independently available passages enter. Condition (1) gives \(\min A_i=o(p_i)\), \(|A_i|-1\ge p_i/3\) eventually.

## 2. A return that leaves the other tips free

Take any two passages f,g. Keep a sublist H **strictly between** them on X, whose Y contacts are all strictly on the same side of the closed Y interval between f and g. Choose any scale D at least
\[
 \max\{1,\ \text{length of the X interval},\
       \text{Y diameter of }H\cup\{f,g\},\ p_f,p_g,\ \max_{i\in H}p_i\}.
\]
Then \(|H|=o(D)\) uniformly. We can therefore also count both exterior sides separately.

Here is the verification. Close the X interval by f,g and the Y interval between them, fixing prices on f,g. This is one simple return costing at most \(3D\). The rail of Y contacts of H is entirely free. In particular it can supply subpaths between H tips, even if the closing interval on Y is one vertex. Every simple path between the ends of the X interval using this X segment, the free Y segment and passages of H uses rungs of summed maxima \(O(D)\). Otherwise close a route of summed maxima \(W\gg D\) with \(W/D\to\infty\). Its other costs are at most \(5D\). The summed minima are \(o(W)\) and the [uneven sumset estimate](../astra63/uneven_sumsets.md#an-uneven-sumset-test) gives endpoint losses \(O(D)\). This interval contains a power of two, impossible. The path bound applies also to the simpler test with just isolated Y labels, and to disjoint X replacements through different labels, giving assumption 4 of [the several-label theorem](several_hubs.md#1-statement) with \(M=D\). Its assumption 2 follows from [one-label sparsity](many_scales.md) on every smaller length.

For assumption 3 it suffices to give the count in [the isolation test](several_hubs.md#6-a-useful-sufficient-condition-for-isolation). In one band \([s,2s)\) take a representative per different Y tip. Associate to every pair their two closed intervals on X and Y. A disjoint family can be detoured on X simultaneously using the respective Y intervals, and thus has size \(O(D/s)\) by the path bound. Cut both rails by \(O(1+D/s)\) sites meeting all pair objects by the cited two-interval transversal. Remove the representatives at the cuts, at most one per site. Divide the pieces further into bins of diameter at most \(s/100\), costing \(O(1+D/s)\) bins. Between a bin on either side there is at most one remaining representative since two would give an unhit pair. In this simple bipartite graph every simple circuit lifts using independent rungs with turns costing at most \(s/100\) apiece. Its size is bounded by an absolute constant. Indeed with r rungs and \(r\to\infty\) the maxima sum to at least rs, the minima are \(o(rs)\), and the endpoint losses are \(O(s)\), again forcing a dyadic. A longest path in each subgraph now has an end of bounded degree, so the total number of representatives is \(O(1+D/s)\). The top price D, if needed, is covered by the same estimate. This verifies the last input. The several-label theorem proves the claim.

## 3. Paying every inversion block on a single simple cycle

Suppose there are \(\Omega(L)\) starts. Take the first and last, called a,b, and orient Y so \(y_a\le y_b\). By §2, all but \(o(L)\) contacts are in this closed Y range, taking \(D=(C+2)L\). Set a,b aside as guards and work with those interior contacts. If a nondecreasing list has size \(\Omega(L)\), use the strictly increasing integers \(x_i+y_i\) in an interval of length at most \(2L\). A price from each of two menus plus their coordinate difference is always a real simple cycle length. Apply [the simultaneous reflection theorem](many_scales.md) to get a contradiction. Thus one must delete \(\Omega(L)\) contacts to achieve nondecreasing order.

Consequently there are blocks with the following properties.

* Each block consists of a pivot and \(d\ge1\) strict inversion partners all to one side of the pivot on X. Thus they are all on the opposite side on Y. Over all blocks \(\sum d=\Omega(L)\).
* The closed X ranges are disjoint, and the Y ranges are ordered in the same direction, with equality allowed at a boundary. Every Y range has positive length.

For convenience here is the unweighted rank calculation. Sort by Y, breaking ties by increasing X. In the current list let d be the largest absolute rank displacement. At zero the list may be kept. Otherwise reverse both orders if needed so some contact at X rank u has Y rank \(u+d\). There are at least d contacts later on X and earlier on Y. They are strict inversions by the tie rule. Keep d of them with the pivot for the block, all in X ranks through \(u+2d\), with Y ranks between \(u+1-d\) and \(u+d\) inclusive. Delete X ranks within \(4d+1\) of u from the recursive task, including the block. Recur separately to either side. The displacement bound ensures the two remaining ranges are strictly separated in both rankings, on the correct sides of this block. Restore any reversals. The lists retained at displacement zero form a nondecreasing list together. At most \(11d\) deletions were made per block of d partners, proving the assertions.

For each block choose its pivot and a partner of **largest** maximum. Install these two rungs to carry two disjoint tracks from the left sides of the block to the right sides. In increasing X order the earlier rung goes from the left X prefix to the right Y suffix, the later from the left Y prefix to the right X suffix. Their Y order is strict and opposite. Between blocks continue both tracks straight along the corresponding rails. Join the left ends by a and the right ends by b, adding the intervening rail portions. This is **one simple cycle**. The two tracks never meet before these end joins. If consecutive ranges touch on Y and the two selected tips there agree, the connecting piece is a single vertex used once. Positive Y lengths within the blocks prevent a third visit there. The same convention applies at the guards. In particular the number of track exchanges, even or odd, has no effect on the number of cycles.

The rail cost is at most \(2L\). If the sum of all selected maxima divided by L were unbounded, the same interval argument as in §2 with largest maximum \(O(L)\) gives a forbidden dyadic. Thus
\[
              p_a+p_b+\sum_{\rm blocks}
                 (p_{\rm pivot}+\max_{\rm partners}p_i)=O(L).   \tag{2}
\]

## 4. Using the next pivot as a closing passage

In a block with partners later in X, take as guard the pivot of the next block, or b at the end. It lies beyond **every** partner in X and weakly above the current pivot in Y. Thus all partners lie strictly outside their two Y tips, on one side. For earlier partners use the preceding pivot, or a. Apply §2 to this block and its guard. For D use the sum of

* the X and Y ranges needed for the block and guard,
* the two pivot or guard prices, and the largest partner price.

These D sum to \(O(L)\). Indeed the coordinate ranges are contained in two consecutive block ranges and their gap, counting the guards as singleton blocks. Such extended ranges have bounded multiplicity in length on each axis. The prices are paid by (2) at most a bounded number of times. Every D tends to infinity uniformly, and §2 gives \(d=o(D)\) uniformly. Summation contradicts \(\sum d=\Omega(L)\).

This proves §1. The supports used to test an individual block may differ completely from those on the charging cycle in §3. Each is independently verified on its own simple cycle. There is no assertion that an arbitrary set of local tests can itself be traversed together.

In a qualified rigid opening one can still use [the higher-price test](several_hubs.md#7-direct-physical-application) or [translation](translation.md#3-a-star-much-more-expensive-than-its-rail) in its stated setting. An isolated very short rail and an arbitrarily large menu need not satisfy the relative cap of §1.
