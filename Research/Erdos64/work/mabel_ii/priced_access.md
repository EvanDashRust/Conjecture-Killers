# Short entrance to a large slot at an additive cost

1 January 2027 UTC. A quantitative version of [logical mark passage](../astra63/logical_mark_pass.md). The key is to pair entrances close on a reference path before passing to the next test. This resets both child distances. We use [star splitting](split_mesh.md) only for the first appearance of a designated edge. No rate on gaps between arbitrary high prices is used.

## 1. Statement

Use [the raw, derivation, p and k of star splitting](split_mesh.md#1-statements). Work in one connected logical subgraph F at a rigid occurrence there, with no marker. Fix J. Designate any set of edges, called green below, containing **every** edge with true maximum above J. Assume some simple path between the specified different logical sites u,v visits a green edge. Give each edge cost its true minimum, and write d for their distance, H for the least cost of such a green path. Then for an absolute \(c'>0\),
\[
              \boxed{\qquad H-d\le C_{k,J}p\,2^{-c'\sqrt{\log_2(2+p)}} .
                     \qquad}                                     \tag{1}
\]
The price p belongs to the original raw X, which need not be enclosed. Logical degrees and physical volumes have no cap. In particular at any proper rigid occurrence **every fixed cutoff** is accessible at this cost when such an edge exists. Indeed both the minimum at that occurrence and the minimum price of any one slot are bounded by [the signed estimate](../astra63/signed_global_tradeoff.md#1-result).

## 2. One test and its green ears

Put \(T=T(p)\) from star splitting. We prove \(H-d=O_{k,J}(\sqrt{pT})\). Every simple logical path anywhere in this opening has true maximum at most \(20p\) by the [path bill](../astra63/signed_geodesic_expansion.md#2-parameters-and-the-local-partition). By [logical volume with two sides](side_detour.md#1-statement) the log of the number of logical sites is \(O(\sqrt{p\log(2p)})\), applying that result to the original opening with path bound \(20p+1\). Fix the green edges of that opening throughout, designating all missing edges too if needed. Subgraphs inherit only those green edges actually present.

Suppose on a sequence \(B=H-d\) satisfies \(B/\sqrt{pT}\to\infty\). We work in successive tests. The first is F with its prescribed ends. A later test is a connected subgraph with specified ends, at most three sites missing host incidences and still some green route. Denote by \(d',H'\) its minimum and green minimum. In this step require
\[
                 H'-d'\ge B/4 .                                 \tag{2}
\]
We will construct two child tests with disjoint interiors, meeting at a single label, such that each satisfies
\[
                 d_{\rm child}\le C_0 T,\qquad
                 H_{\rm child}\ge H'-d'-C_0 T                    \tag{3}
\]
for a fixed \(C_0=C_0(k,J)\). The first bound does not involve \(d'\).

By [star splitting §3](split_mesh.md#3-two-disjoint-approaches-below-a-gap) take a simple terminal path P with total cost in
\[
                         [d'+T,\ d'+C_1T]
\]
at minima. Indeed the first route cost at least \(d'+T\) is at most \(H'\), and the gap before it is bounded by the first-exposure assertion. Since \(T=o(B)\), P has no green edge. It has at least \(T/J\) logical edges. A proper P-ear has different ends on P, no other P visit and no P edge. Any green such ear costs at least \(B/5\), by substituting it in P and using (2).

There are \(O((1+p/B)^3)=p^{o(1)}\) vertex-disjoint green ears including their tips. This is the [interval and two-order count](../astra63/cheap_terminal_marker.md#2-the-recursive-test-and-the-short-base) with minimum prices. At most \(100p/B\) disjoint closed spans fit by simultaneous substitution along P. Stab the spans greedily by that many sites. Across one site a monotone sublist in the two tip orders gives a single simple alternating path using those ears, with arbitrary ends, paying their actual costs in the \(20p\) bill. Drop the possible tip at the stabbing site. The two-order subsequence bound gives \(O((1+p/B)^2)\) ears per site.

Delete the P edges in this test, subdivide green edges for marking, and take a hitting set by [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3), replacing a subdivision site by either end. Add the terminals and all sites of initial damage in this test. Call the result Z. Thus \(|Z|=p^{o(1)}\) as an upper bound. Take the return core R of \(A=V(P)-Z\) in the current graph minus Z, keeping A and the union of all simple paths between different A sites, with the induced edges. As in [the core proof](../astra63/cheap_terminal_marker.md#2-the-recursive-test-and-the-short-base), no R edge is green and each component off R touching R in the graph without Z has just one joint there. Splitting a core path at successive A visits explains the use of a transversal only for proper ears.

## 3. Many close approaches, even at unbounded order

Call a joint x colored if it has a direct green incidence to Z or some component W hanging there with a green edge in W or in its incidences to x or Z. Each such W allows a green path from x to one actual label z of Z, open interior in W. Complete by temporarily merging Z to a site and adding the edge from x to it. Full host stars in W and connectivity after any one deletion in the original 3-connected host give a 2-connected completion. Indeed every component after a deletion reaches a surviving contact, or would already have been separated there. Thus every selected edge can be used between the two contacts by two disjoint approaches. Restore the actual last label. No temporary edge is used for a real price. A direct green incidence itself supplies the path for a direct color.

Set aside all joints having such a W with at least three label incidences, counting edges. There are \(O(|Z|\log(2p))\) of them. The [individual merge argument](../astra63/logical_mark_pass.md#proof) keeps actual physical slots for one such W per joint, with x retained. A duplicate gives price two. Otherwise every site but possibly x is full after merging, pruning x if it is a leaf. The comparison is below N, so we get a power path between different actual Z labels. Its length is at most \(20p\), since it projects to a simple logical path of whole slots. At a given power the paths have disjoint open parts off Z, so the simple projection on Z avoids dyadics and has at most \(2|Z|\) edges by the strict comparison there.

There are \(p^{o(1)}\) disjoint short approaches available in the following precise sense. One can request any number \(q=p^{o(1)}\) from different A sites to different colored joints not set aside. They can be made vertex-disjoint in R and have at most \(C_J'\sqrt{p\log(2p)}\) edges each. Length zero is permitted. This uses the [growth proof](../astra63/polynomial_marker.md#4-fewer-expensive-returns-with-uniform-growth-away-from-the-colored-joints) on the **logical** order. For any S of R missing all colored joints,
\[
                   |S|\le C_J(1+|Z|+|\partial_R S|).
\]
Indeed retain S with its full incidences, the other endpoints in R, and all parts hanging at S with their edges to Z. Use \(Z\cup\partial_R S\) as marks and omit edges just between marks. There is no green edge. Every unmarked star is full in the old host. For the three-neighbor condition any tested complement has at least three original sites. Apply [marked slot loss](../astra63/marked_slot_loss.md) at the fixed cutoff J. The original expansion is private and strictly below N.

Forbid the set-aside joints and all earlier approaches. They cost \(p^{1/2+o(1)}=o(T)\) sites. Until meeting a remaining colored joint the balls from all surviving A sites grow by a fixed factor by the displayed inequality, since they already contain at least \(T/J-o(T)\) sites. Use the bound on the logical log order from §2. Stop upon reaching a joint and trim to the last P site. Repeat. This proves the assertion. These approaches cost \(o(T)\) even at their maxima, since all R edges cost at most J.

## 4. Resetting the price by using the same actual label twice

Choose one green exit at each reached joint, with its original last label z. Group by z, by the bin of the starting site's P coordinate at minima in intervals of length T, and by side of z on P if z belongs to P. No start equals z. Use
\[
                   q=1+2(|Z|+1)(2+\lceil20p/T\rceil)
\]
approaches, a permitted number. Two of them agree in these data. Use their two separate joints \(x_i\), starts \(a_i\), hanging parts \(W_i\) when present, and common z. Keep in each child the hanging part, the joint, z, and the edges meeting the hanging part there excluding incidences to other labels. For a direct arm take just the edge. At most three sites lose host incidences in either child. Indeed all interior stars were full and at most one other label incidence is omitted. The two closed children meet only at z and miss the approaches except at the required joints.

**Use both children on a single simple cycle**, via the two approaches and the P interval between the starts. The common side condition ensures z is outside this interval. All choices inside the two child terminal menus are independent. The remaining cost at minima is at most \(T+o(T)\). Thus the two best signed excesses sum to at most \(T+o(T)\). Applying (1) of [star splitting](split_mesh.md#1-statements) to each child gives
\[
                           d_1+d_2=O(T).
\]
This bound is independent of the parent's cost \(d'\), however far from the starting end the matched approaches began. It uses only the two selected child tests at their own true terminals. The cycle cannot be a logical digon since the two approaches begin at different P sites.

Now every green path in one child can replace in the old terminal route. With z on P use its own approach and replace the span to z. With z off P use the two approaches and both arms via z, the other child at its minimum. The new route is simple by the joint property and the disjoint approaches. Its additional bill outside the tested child is at most \(d'+O(T)\). This proves (3). A direct child is consequently impossible by the individual slot minimum bound \(O(T)\). In every remaining child z has degree at most two, indeed just one if the hanging part sees two different labels.

## 5. The arbitrary-path contradiction

All constants in (3) apply uniformly to every eligible test in this one opening. Only the first test can have more than three missing stars. The proof of a single step used absolute inequalities once p is sufficiently large, with \(q\) uniformly bounded by a fixed power of \(1+p/T\). No compactness choices are iterated for a growing number of tests. Take
\[
                           b=\lceil 100p/B\rceil .
\]
The decrease of \(H'-d'\) in (3) is at most \(2C_0T\) per level. Since \(pT=o(B^2)\), (2) persists for b levels.

Use the [two-child continuation](../astra63/cheap_terminal_marker.md#6-a-long-arbitrary-path-by-continuation-through-the-two-tests) at these actual logical tests. From either terminal one can start a simple path of cost at least b times \(B/4\), with the other terminal avoided when it has degree at most two inside the test. For detail, at an inductive step proceed along P from that end. If the common z is absent from P or occurs after the two starts, enter the first child via its approach and a full green route, then continue in the second child starting at z. If z occurs before both starts, take a green child route backwards from z to its joint, follow its approach back to P and reach the second approach via the interval between starts. Continue from the other joint avoiding the already visited z by the strengthened induction claim. The starts have the same side when z is on P. A low-degree other terminal cannot be z since z in that case has its P edge and the two distinct child edges. No start can be a terminal. All continuations avoid earlier material by construction. The added green child costs at least \(B/4\). This proves the inductive claim starting with the trivial path.

This exceeds \(20p\), a contradiction. Hence \(H-d=O_{k,J}(\sqrt{pT})\), proving (1). The result does not prescribe a particular green edge when other slots above J are present.
