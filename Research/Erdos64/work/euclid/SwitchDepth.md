# A square-root bound on full depth from sibling switches

2 January 2027 UTC. The two sides of a saturated fork can be used for more than one comparison. Along a plain run, switching through an unused sibling before descending changes the side for all subsequent moves until the next switch. An even number of switches keeps the required entrance and exit. The prices of the switches form an arithmetic progression.

## 1. Statement

Use a clean two-terminal physical network from [CleanPrices §1](CleanPrices.md#1-theorem). Consider a full binary tree of actual parallel nodes as in CleanPrices §5, all of the same cardinality k. Both branches at each split supply the entire palette of that node. In a branch there are actual disjoint paths on the two sides, each of length one to three, leading to the next parallel node. Every subdivision site is an actual internal bivalent of the original opening. Thus each root-to-child movement decreases the maximum by the sum of the two path lengths, from two to six. All choices are in the opened graph, with distinct interiors for the branches. A plain step on a particular ray means both flanks in the **chosen** branch have length one. Nothing is assumed about the other flanks.

Let m be the root maximum, \(h=\lceil 10^{12}\sqrt m\rceil\). If \(m>1000h\) and every node at depth h has an internal bivalent on some through path, the tree cannot have full depth h. In this statement the condition on the terminal nodes is required only when those levels exist. For example it holds if the terminal maxima exceed the two-exception bound in CleanPrices §5. The common shifted distance condition on actual bivalents of the entire root is essential.

## 2. A plain run in each of three large subtrees

Choose three different grandchildren of the root. In each subtree take a random ray down to depth h, uniformly at binary forks. For each side use the marked tree in [ForkDepth §1](ForkDepth.md#1-marks-at-a-prescribed-depth) with origin the corresponding grandchild. At the steps from global depth \(\lceil h/2\rceil\) through \(h-1\), every subdivision site occurs at physical depth at least \(h/3\) and at most \(3h\) on that side. By (1) of that note the expected total number on both sides in this range is at most \(2(3h+1)256/(h/3)<5000\). Hence one ray in the subtree has at most 5000 nonplain steps in this range. The remaining steps include a consecutive plain run of length
\[
                                H=\lceil100\sqrt m\rceil
\]
by dividing the remaining positions among at most 5001 runs. Fix such a ray and a run on it for each grandchild.

At each of the three chosen terminal nodes choose a true internal bivalent on a through path. Reach it from the original left pole along the left flanks of its ray and the prefix of that path. The total length is at most m by extending to an actual root traversal. Two of the three lengths have equal parity. The corresponding approaches agree up to the left pole of their last common parallel ancestor, and are disjoint from there on. This follows by the disjointness of the two physical alternatives, including their separated continuing poles. Trim their common prefix and join the remaining paths at that left pole. We have a simple even path between distinct internal bivalents. Let \(c\le 2m+2\) be its even price plus two. The last common ancestor is above both chosen plain runs.

## 3. Switching along one run

In one of these approaches let M be the maximum of the node where its chosen plain run starts. At the successive nodes of that run, numbered \(0,\dots,H-1\), the price available by crossing through the **unchosen sibling** is
\[
                              M-2i.                            \tag{1}
\]
Indeed take a largest through traversal in that sibling, at the full price of the node, including the sibling's own two flanks. Its internal sites are private from the continuing branch. After this optional crossing take one ordinary step along the continuing branch on the current side. At the next node the other pole has not been visited. Equivalently, the approach constructed so far meets the next node in its entry pole only. This proves by induction that any list of switches gives a simple path down the run and that each successive crossing uses new sites. With an even number of switches the original side at the bottom of the run is restored. Thus the previously fixed tail to the bivalent is clear, as is the other approach going up to the common ancestor. We obtain a single simple path in the physical network. No use of a fresh apex in the middle of a traversal is required.

For an even t between \(H/8\) and \(H/2\), the costs **including the final two units** fill every even integer from
\[
                   c+tM-t(2H-t-1)\quad\text{to}\quad
                   c+tM-t(t-1).                                \tag{2}
\]
The sums of t distinct integers from 0 through \(H-1\) run through their entire integer interval. For instance advance the greatest available index by one when possible, starting with the initial segment and stopping at the final segment, using another movable index whenever the greatest one is blocked. Apply (1) to these index sums.

The width in (2) is \(2t(H-t)\ge H^2/8>2m\). The lower endpoints increase by at most \(2M\le2m\) at the next even t. They increase strictly since every new term is positive and the minimum t-subset sum of the crossing prices increases. Thus the even intervals meet. The first lower endpoint is at most \(2m+2+(H/8+2)m\); the last upper endpoint is at least \((H/2-2)(m-6h-2H)\). The latter exceeds twice the former by the displayed size hypotheses. Hence an even power of two at least four is attained. Removing the two units, this gives a simple path of length \(2^j-2\) between the chosen internal bivalents, impossible.

This is a bound on **full** depth. An individual long branch with small siblings is not excluded by this argument. The next use is on a high minimum, where every available alternative, including the sibling, must still have a high price.
