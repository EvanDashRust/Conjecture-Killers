# Polynomially small tests by folding the boundary at a chosen depth

31 December 2026 UTC. A refinement of [vertex fragmentation](polynomial_fragmentation.md) and [induced pieces](local_full_star.md). It avoids any loss depending on the ambient order n at a given relative scale. The output uses marked auxiliary sites. We require a genuine star at every unmarked site only up to naming neighbors that have been set aside. The applications preserve real paths and actual two-terminal interiors.

## 1. Statement

Let G be a finite nonempty simple dyadic-free graph of order n, Z any z sites including all vertices of degree below three, and N the least one-defect order, allowing infinity. Take
\[
                     2\le V\le \min(N,n/(1+z)).
\]
There are absolute \(C,J,\rho>0\) and a set \(Y\supseteq Z\), with \(|Y|\le Cn/V^\rho\), admitting the following tests. Each test is a finite simple dyadic-free graph \(F_i\) with marks \(E_i\). We have
\[
                 |F_i|\le V^J,\qquad
                 \sum_i |E_i|\le Cn/V^\rho,\qquad
                 \sum_i |F_i|\le n+\sum_i|E_i|.
\]
The tests can in fact have order **strictly below N**. The following statements specify the exact interface.

* The sets \(V(F_i)-E_i\) partition \(V(G)-Y\). Each contains whole components of \(G-Y\), and induces precisely the original graph there.
* Every unmarked site keeps its degree. Its incidences to marked sites correspond one for one to its original incidences into Y, possibly at renamed ends. Its other incidences are actual G edges. Thus any piece with all sites unmarked, including any open region all of whose incident edges avoid the marks, is literal. There is **no** license to lift paths between two different incidences at a common marked name.

Denote the integer exponent of [the logarithmic cover](local_full_star.md#1-cover) by A. Set
\[
    j=100000(A+1),\qquad u=\lfloor V^{1/(2j)}\rfloor,\qquad
    B=u^j,\qquad H=\exp(u^{200}).
\]
It suffices to work for large u. Otherwise mark the whole graph out and use no tests. We will get order at most B and total cost \(O(n/u)\). In particular \(N\ge u^{2j}\) whenever needed. All projections where the number of possible names is unbounded use the **absolute** linear edge bound for simple dyadic-free graphs as in [the mixed-degree proof](absolute_chord_quota.md#2-setup-of-the-contradiction).

## 2. At orders above H

Use the [ordinary recursion](polynomial_fragmentation.md#2-recursive-data-and-a-sparse-cut). A node has m ordinary sites S, their entire original induced graph, a list of losses among them, up to two outside poles and at most one further exterior name. Its test graph on these sites is simple and dyadic-free. The auxiliary sites, including the poles, are always treated as outside. Each nonloss has all original incidences represented, the ordinary ones literally and the others going to outside names. Its represented outside ends stand for sites no longer ordinary on this branch and globally marked out. The initial graph has Z as losses.

Send nodes with \(m\le H\) to §6. At larger nodes first split off a union of components of order in \([u,m/2]\) if possible. Otherwise there is one giant component and fewer than u other sites altogether. Indeed small components can be accumulated to between u and \(2u\). Discard those other sites into Y. If the giant is now of order at most H, go to §6. Otherwise use its order for m in the remainder of the step.

Put \(t=m^{1/1000}\). If a nonempty ordinary subset of \(s\le m/2\) vertices has external neighbor set D of size \(d<s/t\) inside S, split into that subset with D and its complement in S including D, marking D on both sides and globally. Here \(d\ge1\), so \(s>t\). On these and the component splits restrict the existing outside incidences to the child. The duplicated sites are losses. The smaller-side tokens go to a child of order at most \(3m/4\).

If there is no such split, use [the mixed expander lemma](marked_dose_tail.md#2-a-finite-expanding-graph-input) in the ordinary graph, exactly as in [the expanding step](full_star_fragments.md#3-a-shallow-part-in-the-expanding-step). Delete K of order at most \(t^{83}\). In the surviving graph I the maximal small connected sides W behind at most two sites are disjoint, nonadjacent, each of order at most \(4t\), and have one or two robust exterior sites, their poles. Here small means of size at most half of I, and robust sites are all those outside the sides. There are no robust-to-robust edges. Each through passage in a two-pole side has price at least three, and all its prices agree modulo some integer above two. Set aside K in Y.

## 3. Safe folds and large children

Write \(K_0\) for K plus the old exterior names of this node. In the current test graph take for each power of two from 2 through \(m^{1/10}\) a maximal collection of paths of that length between different members of \(K_i\), internally off \(K_i\), pairwise internally disjoint at this length. Write \(T_i\) for the union of their open parts and \(K_{i+1}=K_i\cup T_i\). Do this for \(i=0,1,2\). The projection at each length is simple by doubling and dyadic-free by equal multiplication. Thus
\[
                 |K_{i+1}|=O(m^{1/10}|K_i|),\qquad
                 |K_3|=O(m^{.383}).
\]
In at most \(m^{1/10}-2\) sites off \(K_{i+1}\) it is safe to turn any chosen incidences to \(K_i\) into incidences to one new name. A duplicate gives a two-edge path. A new dyadic opens to one of the indicated paths unless its two end labels were the same, which would already violate the current test. Both are impossible. In this argument no assertion is made about unfolding a cycle through a previously merged name.

Discard into Y all ordinary sites of \(K_3\) and all W touching them internally, costing \(O(m^{.384})\) sites. Mark any other robust sites that were poles of such discarded sides, but keep those sites in the remainder. Other sides with a **pole** in \(K_3\) are still usable.

For each remaining W, one of the three stages permits a test on W with its at most two poles outside \(K_i\) kept and with its incidences into \(K_i\) folded. Indeed failure at a stage requires a pole in \(T_i\), and this can happen at most twice. Keep no edges among the new boundary sites. These are exactly the data in [the three-stage fold](polynomial_fragmentation.md#3-an-expanding-piece-and-the-folds), retaining all incidences of each nonloss in W.

* If \(|W|>u\), recurse on W with that test and just its inherited losses.
* For \(|W|\le u\) with an inherited loss in W, use this test immediately as a terminal piece, marking the losses and its boundary sites.

In both cases mark the poles globally and in the remainder if still there. No new ordinary losses enter the recursive child. The only remaining sides have size at most u and have **no** losses in their open part.

## 4. The remainder and the ancestor lists

The remaining ordinary graph D consists of the robust sites outside \(K_3\) with the remaining sides. Some of its robust sites are now marked. Every unmarked vertex still has all its incidences either within D or to \(K_3\). A direct edge between two robust sites could invalidate this observation after discards, but such edges were excluded above.

Every simple path in D has at most \(l=u^{92}\) sites. Indeed consecutive robust visits use through paths on separate clean sides of order at most u. At a surviving step both endpoint poles are outside \(K_3\). For clarity the proof of [the short-chain bound](polynomial_fragmentation.md#4-what-comparisons-a-short-chain-really-uses) needs all interior stars, never the spare incidences at a pole. Fold all needed incidences into \(K_0\). The through core has an internal bivalent by the [fixed step](fixed_two_spare_step.md) or the path test. Any off-core part hanging at one joint must reach the folded boundary, by the one-defect test after possible leaf pruning. Thus the internal bivalents have the private decorations required by [the decorated-chain theorem](polynomial_nonbare_chains.md#1-statement). Its comparisons are on one side with its poles and folded site, of order at most \(u+3<N\). A first violating chain with \(O((u+3)^{90})\) links would fit into \(O((u+3)^{91})<m^{1/10}-2\) sites missing \(K_1\), where the common fold is safe. The initial and final partial sides cost at most \(2u\) more sites. This gives the bound.

Take a depth-first spanning forest in D, so every edge is between comparable vertices and every root-to-vertex stack has at most l members. Partition D into private groups of size at most \(2v\) for \(v=u^{100}\), each seeing only a list of at most l additional ancestors among still unprocessed sites.

Specifically, while a current tree has size at least v, choose a deepest vertex with remaining subtree size at least v. Each child subtree has fewer than v sites. If their sum reaches v, take whole child subtrees up to first reaching v, keeping the parent. Otherwise take the whole remaining subtree including the parent. The additional list is the path of proper ancestors above the selected subtrees. Group the final trees of size below v together until reaching v, with a possible last smaller group. In particular there are \(O(m/v+1)\) groups. Mark all listed ancestors globally, **including in their own private groups**. An unmarked site has no edge to a previously processed private group, since it would then have appeared on that earlier group's list. All the lists together therefore cost \(O(ml/v)\) marks, also counting the marks in their own groups.

## 5. A separate depth for each group

A difficulty remains. A single separator vertex may lie on almost every ancestor list. Discarding every group whose list meets an obstacle to a common fold could discard the entire graph.

Starting with \(K_3\), run **\(l+1\)** further stages of §3, now only at powers up to \(4v\). All these take place in the same test graph at the expanding node. With an absolute C, the last set has size
\[
            |K_{l+4}|\le O(m^{.383})(Cv)^{l+1}
                             \le m^{.41}
\]
for large u, since \(\log m>u^{200}\). Discard into Y each private group with **private sites** meeting \(K_{l+4}\). This costs at most \(2v m^{.41}\) sites, since those sets were disjoint. Names already on ancestor lists remain available for the other tests even when their own private group is discarded. No unmarked vertex outside a discarded group loses a neighbor without a recorded boundary name, by the list property.

For a surviving group, among the \(l+1\) disjoint hit layers \(T_i\) with \(3\le i\le l+3\), one misses its entire ancestor list. Use that i. Keep the private group and those listed ancestors outside \(K_i\), with ancestors marked. These sites miss \(K_{i+1}\). Retain the group edges and the edges from it to the kept ancestors. Give each unmarked site its remaining incidences into \(K_3\) or into listed ancestors in \(K_i\) by folding them to **one** marked name. The group and list have fewer than \(4v-2\) sites, so that fold is safe. No other incidences to \(K_i\) are required. This terminal piece preserves the requested interface. A listed ancestor in \(K_i\) was already made a global mark, and every end in \(K_3\) came from a discarded or previously set-aside site. The lists and the extra name over all groups here cost \(O(|D|l/v+l)\), where the sharper count uses just the volume of D and a last partial group.

## 6. Moderate pieces and summation

We check that the marked sites and their copies are affordable. Start n ordinary tokens, creating an extra ordinary token at each boundary duplication of a sparse split. All other tokens follow disjoint child interiors or terminate. Write \(n'\) for the total number ever created. The total boundary duplication above H is \(O(n'H^{-.001})\). Charge \(m^{-.001}\) to each smaller-side token at the split, since its next order falls by a factor of at least \(4/3\). Thus \(n'\le2n\) and the total available inherited ordinary losses are at most \(z+O(nH^{-.001})\). A loss is counted once at termination or on entering the moderate calculation, since the only duplications were already charged.

* At an expanding step, \(O(m^{.5})\) covers all exceptional discards, their adjacent poles, and the additive l in §5. The charges sum to \(O(nH^{-.5})\) by giving \(O(m^{-.5})\) to every token there. Successive expanding orders on that token at least halve, as it continues only in a side of size at most \(4t\). The fewer than u disconnected sites set aside in §2 can be charged to such a step, to a positive-boundary split, or to a final moderate node of size \(>H-u\). These charges sum to \(O(nu H^{-.001})\).
* Marking the poles of a passed side of order \(s>u\) costs at most \(2/s\) per passing token. Successive such s on one token also at least halve. This costs \(O(n/u)\). Marking the poles and exterior names of small terminal sides with a loss costs a constant per terminating loss. The term \(|D|l/v\) over expanding nodes costs \(O(n/u^8)\), since these tokens terminate.
* The initial moderate nodes are the ordinary branches passed to this paragraph. Their ordinary orders sum to at most \(n'\) and each is at least u except possibly the original input. At each include its at most three boundary names as marks, in addition to its inherited losses. Where the enlarged order is at most B just take this graph. Those extra names cost \(O(n/u)\). At all other moderate nodes apply [the induced cover](local_full_star.md#1-cover) at threshold B. The number of such starting nodes is \(O(n/B)\), and their initial logarithmic multipliers are at most \(O(u^{201A})\) since their orders are at most \(H+3\). The resulting charge there is
\[
 O\left(u^{201A}\left(z+nH^{-.001}+n/B+n/N\right)
                                      +n/B^{1/2000}\right)=O(n/u).
\]
    Here \(z\le n/V\), \(N\ge V\), and \(u^{2j}\le V\). Include every marked ordinary site from the induced covers in Y.

The final Y consists of the original marks, the ordinary losses and marked sites, and all ordinary discards. An ordinary site can occur on different branches only after it has been marked on every branch where it is present. Outside names never become unmarked. Thus the star and partition requirements follow inductively. This proves §1 with \(J=1/2\) and \(\rho=1/(2j)\), increasing the coefficient for bounded u.

[Finite controls](check_folded_star_cover.py) separately exercise the depth-first grouping, the choice of a layer in the presence of shared ancestors, and the star interface. They test neither the expansion input nor the one-defect comparison.
