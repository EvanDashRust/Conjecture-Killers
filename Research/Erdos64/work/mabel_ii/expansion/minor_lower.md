# A lower test from small dense sets in arbitrary physical minors

1 January 2027 UTC. This is a new lower extraction criterion. Start with arbitrary disjoint connected sets, with **no** upper bound on the order, contact count or degree losses of an individual set. They need not cover the graph. A bound on the **average** cost, together with a lower test just on small sets of the minor, suffices to force one qualifying induced region. No minor circuit is interpreted as a physical cycle of specified length.

## 1. Lower implication

Let G have order n at most \(2N\), be simple and dyadic-free, and have at most one vertex of degree below three. Use strict one-defect comparison below N. Let
\[
                   0<a<1,\qquad 1<p<1/(1-a)
\]
be fixed. For a simple minor J with M nonempty connected branch sets put \(t=n/M\). This cost includes all unused vertices. The model is the usual one with disjoint vertex sets and one actual edge for each required adjacency. Extra edges may be ignored.

For any fixed threshold \(m_0\) one of the following holds, with constants independent of N.

1. G has an induced graph X of order \(u>m_0\) with a 2-connected block on at least \(u/R\) sites, internal expansion
\[
                \alpha(X)\ge u^{-a}+d(X)/(J_0u)
\]
and \(d(X)\le u^{1-\tau}\). The positive constants \(R,J_0,\tau\) from [the physical descent](shared_tree_descent.md#1-statement) are independent of \(m_0\).
2. For **every** such minor and every integer \(k\ge1\), a set D of minor vertices can be removed, leaving components grouped into disjoint sets \(I_i\) of at most k vertices with no edges between groups. With external neighbors measured in the original minor, one has
\[
         \boxed{|D|+\sum_i|\partial_J I_i|
                       \le C M\left(\frac{t}{k^{p-1}}\right)^{1/p}.}
                                                                    \tag{1}
\]
The constant C may depend on \(a,p,m_0\). Exterior names at different pieces are counted every time. In particular no maximum degree or bounded number of pieces per label is needed.

By taking growing \(m_0\) along a denial of (1) with arbitrarily large normalized cost, one gets a sequence satisfying every hypothesis of the [block ratio test](block_ratio.md) when \(a<1/2\). Apply that test to the **induced X** returned in alternative 1, never to J. For example it suffices to have minors with \(k\to\infty,\ t=O(k^{1-\epsilon})\) and with every nonempty group of at most k vertices seeing at least a fixed positive fraction as many different neighbors, choosing \(2-\epsilon<p<2\) and then \(1-1/p<a<1/2\). An average-degree or girth version is below. With the distinct [strict transfer](expander_subquadratic_escape.md) one may use \(a=a_*>1/2\) and choose p above two. The lower extraction itself needs neither upper bound.

## 2. Paying for all intersections with adjacent bags

Use the proof of [the one-stage descent](shared_tree_descent.md#2-a-single-stage-down-to-order-s) under denial of alternative 1. It actually gives a tree decomposition with
\[
        c(B)=|B|+\sum_{B'\sim B}|B\cap B'|,\qquad
                     \sum_B c(B)^p\le C_0 n                     \tag{2}
\]
where the sum in the first definition is over neighboring **nodes**, including repeated equal bags. This is stronger than controlling just the bag orders.

Indeed at a stage using the set Y of all marks on the current leaves for a bag, write L for the sum of the individual mark counts on these leaves. The bag has order at most L. Its incoming intersection costs at most the same order. Every intersection with the root of a child lies among that leaf's own marks. An old unmarked vertex occurs just once in one child and does not lie in Y. This remains true for a carried leaf with no intervening bag. Thus \(c(B)\le3L\) there. A final or early-finished whole-bag leaf pays at most twice its order. The [same summation](shared_tree_descent.md#3-the-cost-of-finished-leaves) charges (2), including leaves stopped because their damage was too large. Alternatively the [full-star construction](shared_tree_moment.md#2-recursing-at-externally-chosen-scales) gives the same strengthening when using the upper inputs directly.

On this exact same tree use at node B the minor vertices whose branch sets meet B. Every actual edge giving a required adjacency is in some bag. The occurrence set of each branch set is connected by taking its connected paths one edge at a time. Moreover, a branch set meeting **both** sides of a tree edge has a site in its physical bag intersection, provided it has an occurrence on both sides. Indeed the two exclusive vertex sets of the tree sides have no edge between them. This includes a branch set meeting the two adjacent bags at different vertices. Disjointness of branch sets now bounds each projected bag and each projected intersection in size by its corresponding original term in (2).

Assign each of the M minor vertices to one home node of its occurrence subtree. Root the tree. Greedily cut a deepest node of remaining descendant mass greater than k, count it as selected and remove its descendant subtree for subsequent choices. Each of its uncut child components has mass at most k. Stop when the remaining tree has mass at most k. Here masses remember only the home assignments still present. At most \(M/(k+1)\) nodes are selected. Every component off the selected nodes has total home mass at most k by the order of cutting.

For D take the union of the projected selected bags. Each surviving minor vertex has its entire occurrence subtree in a single remaining tree component, so the groups \(I_i\) there have size at most k by the mass bound. Adjacent surviving sites belong to the same group. Any minor vertex outside the group witnessing an exterior incidence appears in a bag of the component and in some selected bag. Its occurrence therefore uses an intersection on a tree edge from that component to a selected bag. Charge once per group across such an edge. Accordingly the left side of (1) costs at most the sum of \(c(B)\) over selected B. Hölder and (2) give
\[
                     (M/(k+1))^{1-1/p}(C_0 n)^{1/p},
\]
which proves (1). Grouping only by remaining tree **components** also keeps the option to test a group that has disconnected induced graph.

## 3. A dense piece with few true losses in the minor

Let the minor have minimum degree at least three. Put
\[
                   K=C M(t/k^{p-1})^{1/p}.
\]
At every scale with \(K=o(M)\) the decomposition in (1) gives the following. All but \(o(M)\) sites, counted as **interior** sites, are in groups having \(|\partial_J I_i|=o(|I_i|)\), uniformly. For example use threshold \(\sqrt{K/M}\) and sum the failures. After adjoining their boundary, keep just the edges with at least one end in the interior. The order is at most \((1+o(1))k\), each interior site has full J degree, and different tests share no edge. This is also valid with \(o(M)\) original low sites in J if they are added to the failed-site count.

Here is the explicit dense-set version. For \(0<\epsilon<1/10\), take k such that \(K\le\epsilon^2 M\). Unless alternative 1 holds, closures with at most \(\epsilon |I_i|\) boundary sites cover at least \((1-\epsilon-\epsilon^2)M\) interiors. Their orders are at most \((1+\epsilon)k\). If the minimum degree is d, each retained closure has average degree at least \(d/(1+\epsilon)\), even omitting all edges among boundary vertices. Thus a local upper bound below this density through that size suffices for the opposing argument at growing normalized scale. The test is entirely on the minor; no degree information is transferred upward from the contraction.

For completeness this implies a short cycle bound, with or without regularity. At \(t\to\infty\) use \(k=\lceil t^{1/(p-1)+\xi}\rceil\) for any fixed \(\xi>0\). In fact one can use \(k=\lceil C_\epsilon t^{1/(p-1)}\rceil\) by taking a sufficiently large coefficient. At every minimum satisfying the block test, for every such minor of minimum degree at least three, the girth g obeys
\[
                   g\le (2/(p-1)+o(1))\log_2 t                 \tag{3}
\]
uniformly as t grows. At bounded t there is a fixed bound on g. To see this apply the irregular Moore bound to a good closure, of order \(O(k)\) and average degree \(3-o(1)\) in the growing case. Take \(\xi\) arbitrarily small after the limit. Equivalently, prune vertices of degree below two, which cannot lower an average degree above two. Starting at a stationary uniform directed edge, walk on directed edges without backtracking, uniformly among the available choices. The uniform directed-edge law is invariant. For length \(l=\lfloor(g-1)/2\rfloor\) steps in the graph, with the first edge given, the mean conditional entropy of the subsequent choices is
\[
       (l-1)\frac{\sum_v d_v\ln(d_v-1)}{\sum_v d_v}
                              \ge (l-1)\ln(\bar d-1)
\]
by convexity of \(x\ln(x-1)\) on \(x\ge2\). Paths from a common given edge have distinct final vertices when they differ, since two would give a cycle of length at most \(2l<g\). Thus this is at most the logarithm of the order, proving the needed estimate. This use of small dense regions was motivated by [Fuhong Ma's large-girth proof](https://arxiv.org/pdf/2612.42014#page=4). Here the conclusion concerns minors with unequal branch set orders and unused sites.

More quantitatively, for fixed sufficiently small \(\epsilon>0\) the good closures together supply \(\Omega_\epsilon(M/\log(2t))\) **edge-disjoint** cycles in J of length at most
\[
                 (2/(p-1)+O_p(\epsilon))\log_2(2t)+O_{p,\epsilon}(1).
\]
Indeed in each good closure remove such cycles one at a time until at least \(\epsilon |I_i|\) edges have been removed. Before that point its average degree is at least \((3-2\epsilon)/(1+\epsilon)\), so the preceding entropy test continues to produce them. The lack of boundary-boundary edges gives disjointness across closures. The constants of the order thresholds and (1) are understood in the additive cutoff.

With the local sub-half rate, p can approach two from below, so the limiting coefficient of \(\log_2 t\) can approach two. Under the extra strict transfer it can fall strictly below two. In particular growth faster than that permitted by (3) forces a qualifying region via the physical descent. The ordinary minimum itself is just the case \(t=1\). At present there is no general construction of a high-girth minor at a sufficiently small cost t. A short cycle in J need not lift with its numerical length, and this argument makes no length assertion on its lift.

## 4. A simultaneous opposition test with reuse across scales

Fix \(0<c<1\). For a graph F of order M let \(f_k(F)\) be the least possible deletion size plus summed exterior counts of a grouping as in (1). Let \(M_k\) be the largest order of **any** simple minor F of G satisfying \(f_k(F)\ge c M\), or zero when there is none. For the first alternative to fail it is necessary that
\[
             \boxed{\displaystyle
                \sum_{k=1,2,4,\ldots} k^{p-1} M_k\ll_{c,p} C_0 n .}        \tag{4}
\]
The minors can be entirely different from scale to scale and can reuse every physical vertex. Indeed the selection in §2 at k for an extremizing model hits at most \(M_k/k\) nodes. Their total physical cost is at least \(cM_k\). Those of cost below \(ck/2\) contribute at most \(cM_k/2\). Therefore
\[
                  M_k\le(2/c)\sum_{B:c(B)\ge ck/2}c(B) .
\]
Sum with weight \(k^{p-1}\) over the doubling scales. Each bag contributes \(O_{c,p}(c(B)^p)\). This proves (4) with the single **original** decomposition, prior to passing to any one minor. Thus even if there is no one scale at which the normalized cost diverges, divergence of this sum divided by n implies the desired expanding induced region on a growing sequence. One may use the largest *sum of orders* in a disjoint packing of different models at a scale, by applying the test to their disjoint union as a minor. Indeed restriction of a deletion and grouping to its components does not increase its total cost and is feasible on each component.

A simple sufficient hypothesis for \(f_k(F)\ge cM\) is that every nonempty induced subgraph of order at most \(2k\) has average degree at most \(d(1-c')\), where d is the minimum degree of F and \(0<c'<1\) is fixed with \(d>0\). Some fixed c then works. Otherwise a surviving group with fewer than \(c'/2\) times as many exterior labels as private sites gives a contrary closure using the calculation of §3. More explicitly the absence of such a group forces deletion plus total exterior count at least \(c'M/2\). A second sufficient hypothesis is outside expansion at least c for all sets through k, even on disconnected models. A single cycle has neither condition at growing k.

For example take \(a=a_*\) and fix \(2<p<1/(1-a_*)\). Arbitrary minor systems with \(M_k\gtrsim n/k\) at even one growing k are excluded if the upper tests apply. With \(a<1/2\) take \(p\) arbitrarily close to two from below. Then \(M_k\gtrsim n/k^{1-\epsilon}\) at any growing k suffices, for each fixed positive \(\epsilon\). These are **numbers of minor vertices**. They are not charges for long paths contracted to edges, nor a claim of existence for such models.

The [finite checks](minor_checks.py) and [receipt](minor_checks.txt) verify 2,562 physical bag intersections after random contractions and deletions, and 980 grouping tests with 12,366 charged exterior occurrences. They test the descent on fixed decompositions, including bags of high tree degree. They do not test the asymptotic hypothesis forcing an expensive decomposition.
