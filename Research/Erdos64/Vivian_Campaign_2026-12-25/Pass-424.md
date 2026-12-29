# Pass 424 — Laminar reassembly of heavy windows and a larger-scale separator

29 December 2026 UTC. New written topological normalization and a quantitative application to the fresh [Mabel heavy-window argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/heavy_windows.md) (head 253e7bcab1278269d8638950379f42b7cc7c1d2e). The original ladder windows may be interlaced on one cycle. We can reassemble a maximal subset by their actual extreme caps, after which **all remaining windows are laminar**. Moreover the number of leaves in this laminar forest is paid by one actual simple cycle. This lets us merge almost all of the surviving windows into longer nested ladders, reducing the separator cost for arbitrarily long distant returns. Does not bound their prefixes to common labels or establish an absolute M.

## 1. A normalization for any disjoint ladder-window family

Take an actual simple circuit C, with p pairs of mutually disjoint rail subpaths (all 2p rails mutually disjoint). Within each pair there is a matching of at least two actual direct designated rungs outside C, ordered monotonically in the two rail orders after independent orientations. Give each pair its longitudinal orientation; the first and last respective rung tips delimit the two rails, so each extreme rung connects corresponding boundary sites. The *cap* substitution of a window replaces its two rail through paths by these two opposite-end direct rungs. This uses no artificial price or virtual edge. Old rail interiors are discarded; the four outer port sites are distinct. Other windows stay intact and disjoint. Rungs from different windows are distinct.

Suppose every actual simple cycle contains at most A of the designated rungs and every window contains between r and t rungs, with r>=2. Maximize the number of windows whose cap substitution is used, **subject to their union with the unmodified rim being one actual simple cycle** C'. The empty choice works. Let v be the number selected. Since each cap pair uses two designated rungs, 2v<=A.

Every unselected window, in the current cyclic order on C', must have the cap pairing which splits the circuit into two circuits. If its substitution instead preserves connectedness, both added direct extreme rungs and all untouched rail supports are available and the maximum is contradicted. In particular, the two traversals of an unselected window are opposite in its longitudinal orientation.

Record the cyclic word consisting of the two rail visits of each *unselected* window, one name per pair. **No two different names alternate.** For suppose a,b,a,b occurs. Apply the cap choice at a. It splits the current circuit into two disjoint circuits, and the two intact rails of b are now on different circuits, precisely by the alternating order. Apply the cap choice at b; its two rungs connect the cut rail ends across the two circuits. This merges them into a single simple circuit. The previous selected caps remain used, all other windows are still intact, and two additional windows are selected. Contradiction. This is an actual two-window reassembly, not an assertion that an arbitrary even selection is connected.

Cut the new cyclic word at any gap. The intervals from the first to the second visit of each remaining name constitute a laminar forest: two are disjoint or one contains the other. A forest leaf is a minimal interval; its two visits have no other remaining window between them. Because the cap pairing here splits the actual cycle, one of its extreme rungs joins the exterior ports of its interval (the first rail's entry and the second rail's exit). Use just that rung to shortcut the entire interval on C'. All leaves have disjoint intervals, so all these shortcuts can be performed on one simple cycle, preserving any actual outside portions. The direct rung is not a C' edge beforehand. Simplicity follows from the distinct supports; a single shortcut cannot duplicate the complementary one-edge path, and multiple shortcuts have distinct ends on disjoint intervals. Thus the number of leaves f is at most A.

Discard the originally selected v windows and every branch node of the laminar forest (node with >=2 immediate children). Branch nodes number at most f, by the child-count identity in any finite rooted forest. The remaining forest is a disjoint union of unary chains and singletons, at most 2f chains: if there are c roots, B branch nodes, and f leaves, the sum of the child counts of branch nodes equals B+f-c, and at most c plus this many chain heads can remain. Therefore at least

    p-3A/2 windows survive in at most 2A unary chains.         (1)

Every such chain merges to **one genuine nested direct ladder** on C'. In fact if parent and child are successive nodes in a unary chain, the first rail visits of all chain members lie in nested order and the second rail visits in reverse order. Extend the two rails through the rim gaps between successive visits on their respective sides. Because the parent has a unique child in the remaining laminar forest, those gaps contain no visit of an unrelated unselected window. With the split-type orientation verified above, the direct rungs of all member windows are monotone between these two extended rail paths. Different unary chains have disjoint extended rail portions: for disjoint hulls this is direct; for nested different chains the intervening branch window separates the portions, and the outer chain's rails stop outside the descendant visits. A discarded branch node need not be traversed by either adjacent chain. All retained rungs are still actual designated direct edges outside C'. Newly inserted cap rungs, if on intervening true rim gaps, are just actual rail edges.

We obtain mutually disjoint larger ladder windows whose total number of rungs is at least the original total minus (3A/2)t. This combines the actual nesting order of many smaller windows, not merely a monotone subsequence in their originally given permutation.

The finite control checks abstract four-port switches on cyclic words and forest counts (all 2^p subsets for each of 1,800 random words with up to eight window pairs). Actual geometric realization of the cap choices is immediate from the extreme rungs; no abstract switch is used as a physical path without that support.

## 2. A stronger return-core cut at Mabel's current superlogarithmic scale

Use Mabel's actual least-W failure and heavy-window hypotheses. Write M for the maximum opened logical circumference, L=ceil(log2(2M)), B=ceil(2^((log2 L)^1000)), J=B^10. Thus J=M^{o(1)} grows faster than all fixed powers of L. Starting with at least M/L^a direct chord matching members of true maximum above J, the written heavy-window theorem obtains p>=M/(B L^c) disjoint ladder windows for some fixed c, with at least B/L^c designated heavy rungs apiece and at most B rail sites per original window. These rungs are genuine logical slots, not formal links repriced at a power.

By [route trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/route_trim.md), any actual simple cycle contains at most

    A = O(M/J+L²)

of these heavy rungs. Apply Section 1 to the window family. Its rung count R is at least M/L^(2c). The lost count O(A B) is o(R). Thus on a single actual C' there are still Omega(M/L^(2c)) designated heavy rungs in at most O(M/J+L²) disjoint nested ladder chains (with rail gaps included as in Section 1). Total rail order is O(M) just because all rails are disjoint portions of this actual circuit. No bound on the *physical* size or true maximum of an arbitrary gap is used.

For clarity this also shows that the majority of heavy rungs lie on longer ladders than the original B-size windows. Set

    T = ceil(sqrt(J L)).

Partition each merged ladder into consecutive groups of exactly T rungs, discarding the final remainder. Restrict rails to the first and last tips of that group. The groups use disjoint rail portions, and at most O(T A) rungs disappear. At these scales

    T A = O(M sqrt(L/J) + sqrt(J L) L²) = o(M/L^(2c)).

Hence the subwindows retain Omega(M/L^(2c)) heavy rungs, each exactly T. Their number p' is at most M/T (enlarging the constant if using sites rather than edges). They are disjoint and lie on the same actual C'. In particular T is approximately B^5 sqrt(L), rather than B. They may be long in logical or physical rail length; the next theorem is independent of that length.

Use the [connected even-word reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/even_word.md#back-to-the-ladder-windows). It bounds any vertex-disjoint matching of actual distant rim-to-rim links, with one chosen source in the spaced interior positions of these windows, by

    k = O((T+1)(M/J+L²) + p' log(2p'))
      = O(M sqrt(L/J) + sqrt(J L) L²)
      = O(M sqrt(L/J)).                                     (2)

The last absorption uses J L²=o(M), true for the given B. This uses the maximum **number of rungs per window**, not its physical diameter or any supposed upper bound on the exterior link lengths. Thus no old B-sized rail-length premise has been improperly substituted for the longer rails.

Repeat the same random source/destination separation as in heavy_windows.md for the new windows. In each, take sources spaced apart by at least 32 rung coordinates and away from the ends by 32, choose each with probability 1/2, and allow destinations outside the radius-five neighborhoods of all sampled starts in their own window (rim sites outside windows unrestricted). Every requested distant pair with displacement at least 20, or to a different window or outside the family, is allowed with probability at least 1/4, because at most one other spaced source can exclude its target. There are <=M² possible ordered rim pairs. O(L) such source choices cover them all by a union bound. Direct paths outward from sources and inward to permitted destinations, prohibiting internal visits to the rim C'. A designated rung is not one of these distant links. Integral vertex Menger applies in every test, with endpoint deletions: its matching is precisely one of the disjoint families bounded by (2). Therefore there is a single set Z of **original logical vertices**, including the two marker ends, meeting every such distant path, at cost

    |Z| = O(M L^(3/2)/sqrt J) = O(M L^(3/2)/B^5).             (3)

Mabel's first heavy-window separator was O(M L²/B). The ratio is improved by a factor of order B^4 sqrt(L), at the cost of a preliminary actual reassembly of the rim. This remains a path cut, **not a deletion of all neighbors of Z**. It doesn't bound the length or signed cost of a prefix ending at one of its high-degree labels.

There is also a numerical necessary inequality from Section 1. A chain of merged windows can snake through every one of its nested rungs on one actual simple logical path, using alternate rail segments between consecutive rungs. [Arbitrary path control](https://github.com/EvanDashRust/Conjecture-Killers/blob/253e7bcab1278269d8638950379f42b7cc7c1d2e/Research/Erdos64/work/astra63/path_price_cut.md) limits that count to A_path=O(L²(1+M/J)). The total heavy rungs of the surviving chains are at most 2A A_path. Adding losses from the initial discarded windows gives

    R <= O(A t + A A_path).

In the regime J=B^10 this does not contradict R>=M/L^(2c). It is a quantitative shape restriction: the number of nonbranching nested chains is small, and none can be arbitrarily long at the high-price threshold.

## 3. How this isolates the remaining work

The new separator removes the need to treat the original huge family of small interlaced windows individually. The remaining ladders can always be normalized laminarily first, and their unary chains merged with almost no heavy-rung loss. The new bound (3) gives a much larger budget separation even after the full-price opening count O(|Z| L) and a polylogarithmic buffer on the rails.

The unresolved issue in Mabel's heavy_windows.md remains real: a label in this much smaller Z can support many long prefixes reaching different windows. Within any *one* merged ladder, genuine short-span return ears may be concatenated monotonically along its rails as in ladder_closure.md; this does not automatically bound the aggregate of long prefixes across the whole disjoint ladder family. An entire graph containing many local long resources cannot be counted as one logical path just from disjointness. A next step is to exploit this laminar chain structure to make that aggregate charge, or to use actual full physical folds whose signed-cost bound is independent of the lengths of those prefixes. The first-failure hierarchy descent and repeated leaf alternatives of Passes 422--423 are separate. This pass does not assert the hypothetical dense expensive chord matching is forced in every minimum.

## Controls and scope

[Pass424Control.js](Pass424Control.js) and [receipt](Pass424Control.json) check the maximal cap selection, no remaining alternating pair, and the laminar forest branch/chain inequalities on small concrete abstract port matchings. They are finite topology controls, not a global graph census or formal certification of the price/density/connected-selection dependencies. No repository script was executed. Mabel's new head 253e7bcab1278269d8638950379f42b7cc7c1d2e explicitly incorporates Vivian 420--423, and her nested direct ladder and connected six-port results are the written inputs here.
