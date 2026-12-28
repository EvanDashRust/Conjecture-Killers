# A proportional bank from arbitrary terminal trees

Fix a geodesic P of d edges in a 2-connected dyadic-free graph, \(d\ge2\). Use actual exterior components of the graph minus the sites of P. Include the edges to their contacts on P, omitting spine edges. Consider **any** collection of these components admitting the [terminal-tree representation](all_terminal_trees.md#the-real-trees). Namely, after compression a component is a tree whose leaves are its distinct contacts, whose internal degrees are at least three, and whose edges are actual bare units or provide independent physical intervals \([l,2l+1]\). Tree paths give actual passages. Internally disjoint choices on vertex-disjoint subtrees are independent. A two-contact component must be a nonbare edge in this representation.

This includes ordinary two-contact components and components with arbitrarily many contacts, no internal deficient site, no central block and passing two-lead tests on the smaller ordinary blocks, as in [Vivian 359](https://github.com/EvanDashRust/Conjecture-Killers/blob/8769bd5140c46fdc2995a0e1a993f2ab73a6c4e5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-359.md) and the [tree proof](all_terminal_trees.md). In the latter application the order is strictly below the one-defect minimum. No such order comparison is needed after the representation is supplied.

Write T for the number of **contact occurrences**, so different components may count the same spine site. We prove:

* \(T\le 5212 d\).
* If \(T\ge\epsilon d\) for fixed \(\epsilon>0\), then at least \(c_\epsilon d\) mutually disjoint bounded spine intervals support independent changes of one. They give a genuine terminal interval \([b,b+w]\) with \(b\ge d,\ w\ge c'_\epsilon b\). The costs of these changes need not be bounded.
* In the presence of a compatible outside return of bounded signed cost on scale d, a positive fraction of these changes have **bounded actual prices**. We state the condition precisely below.

Thus a proportional interval need not be predicated on a positive fraction of ordinary components with some preassigned span bound. Even a linear count with repeated spine contacts across branching trees suffices. This result alone does not give a factor of two.

## Representatives

Work in each tree with at least three leaves. Let I be its internal tree. As in [the short-star construction](all_terminal_trees.md#a-packing-of-short-stars), write \(k_v\) for the number of leaf neighbors of v. Let B consist of the sites with \(k_v\ge2\), U those with one. Use the following records, with their actual physical support.

1. Keep the two-contact passage of each two-leaf tree.
2. At each B site keep the passage between its extreme direct leaves. It is either a bare path of length two or contains a nonbare edge and has excess at least zero.
3. Within each maximal run of U sites of degree two in I, take consecutive disjoint triples, leaving at most two sites. In a triple consider the two passages between leaves at neighboring sites of the triple. Each has three tree edges. If either contains a nonbare edge, keep one such passage, of excess at least minus one. Otherwise all three leaf edges and both internal edges are bare. Keep the bare length-four passage between the outer leaves as **counting record**. For a unit change we will instead use a shorter passage inside this same triple.

There is disjointness of the open supports of all records, even when two lie in the same original tree. Inside a triple we never claim independence of its two alternative neighboring passages. Across different components only the spine positions can be repeated.

By [the all-scale count](geodesic_excursion_scales.md#two-per-bin-per-scale) the interval records number at most \(30d\), and at most \(30d/r\) have span at least r. Bare two-step records have span one by square exclusion and geodesicity, and no two such records have the same pair of endpoints, again by squares. Bare four-step records have span at most three and no two of them have the same pair of endpoints by octagon exclusion. These two types number at most d and \(3d\), respectively. There are at most \(34d\) records altogether.

## Total leaves, including large centers

Use B and U also for the unions over these trees. For \(j\ge0\) the B sites with extreme span in \([2^j,2^{j+1})\) have at most \(14(j+1)^2\) direct leaves each by [the one-center estimate](geodesic_excursion_scales.md#leaves-at-one-center). The interval records there number at most \(30d/2^j\). The bare B records each have exactly two leaves, since the span is one. Thus
\[
        \sum_{v\in B}k_v\le 2d+
                420d\sum_{j\ge0}(j+1)^2 2^{-j}=5042d .
\]

In each nontrivial I its leaves are in B. Thus there are at most \(|B|\) sites of I-degree at least three in total. Suppressing the degree-two U sites leaves at most \(2|B|\) vertices across the trees, as every other retained site belongs to B or has degree at least three. Here a trivial I consists of one B site. So there are at most \(2|B|\) runs in step 3. If q denotes the number of triple records, then \(|U|\le5|B|+3q\), including those at branching sites. With r two-contact components this proves
\[
               T\le 5042d+5|B|+3q+2r\le5212d .
\]

## A bank on disjoint bounded spans

Suppose \(T\ge\epsilon d\). Choose a fixed \(J\ge2\) large enough that
\[
              420\sum_{j\ge J}(j+1)^2 2^{-j}+150/2^J
                                   <\epsilon/2 .
\]
In the bound \(\sum_B k_v+5|B|+3q+2r\), records of span at least \(2^J\) now account for less than \(\epsilon d/2\), by the same estimates. Each remaining record carries a bounded coefficient, at most \(14J^2+5\). Thus at least a positive multiple of d of the records have bounded spans. For a fixed pair of endpoints there are at most three records, one per type. Enlarge these short closed intervals by three positions on each side, clipping to the spine. Each enlarged interval meets at most a fixed number of other such intervals by counting integer endpoint pairs. Greedy thinning therefore retains at least \(c_\epsilon d\) records with disjoint enlarged intervals.

Every retained record gives a real interval \([l_i,l_i+w_i]\) on some span \(g_i\ge1\) within its enlargement, with \(l_i\ge g_i,\ w_i\ge l_i/2,\ w_i\ge1\).

* On an interval record take its stated choices. It has \(l_i\ge2\) and \(w_i\ge l_i-1\).
* A bare two-step record gives the spine edge or the detour, prices one and two.
* At a bare four-step record from a triple, the absolute differences of the two consecutive leaf-coordinate pairs are each two or three. They are at most three by geodesicity, and a difference of one would give a square. If both differences were three, the outer leaves would coincide or have separation six, both impossible. Hence one neighboring pair has span two and a three-edge passage, giving prices two and three. The middle coordinate lies within three of the outer coordinates. This is the reason for enlarging the counting interval.

Independently replacing the indicated segments gives the true interval with
\[
                   b=d+\sum(l_i-g_i),\qquad
                   w=\sum w_i\ge\tfrac12\sum l_i .
\]
The substitutions meet the rest only at their indicated ends. Since \(\sum l_i\ge c_\epsilon d\), one can take \(c'_\epsilon=c_\epsilon/(2+2c_\epsilon)\).

## What an actual outside return pays

Suppose every member of an outside integer interval \([\alpha,\beta]\) closes each of the chosen paths and the optional unchanged spans to a simple physical cycle, independently. This holds for example with interior entirely outside the given graph and joining the two specified ends of P. A singleton is allowed. Put \(\sigma=2\alpha-\beta\).

Choose one record a with largest lower price. Use its interval first. For each remaining record i add either the old price \(g_i\) or its entire new interval, at will. These sums are contiguous since \(l_i-g_i\le l_a-1\le w_a\), and the available width cannot decrease. This also holds for the two types of bare changes. The new through interval starts at \(d+l_a-g_a\), with the same upper price \(b+w\) as before. Its excess above doubling is
\[
       -d+(w_a-l_a+g_a)+\sum_{i\ne a}(l_i+w_i-g_i)
                      \ \ge\ -d+\sum_{i\ne a}w_i .
\]
The outside interval adds excess \(-\sigma\). Since an integer interval of avoiding cycle lengths has excess at most minus three, necessarily
\[
                       \sum_{i\ne a} w_i\le d+\sigma-3 .          \tag{3}
\]
This holds for **any** such disjoint bank, even a single record. In particular if \(\sigma\le M d\) for fixed \(M\ge0\), at most \(c_\epsilon d/4\) of the nonreserved widths can exceed \(4(1+M)/c_\epsilon\). Thus for sufficiently large d a positive fraction have bounded actual offered prices since \(l_i\le2w_i\). No bound on \(\alpha\) is needed, and no restriction is implied on prices outside an offered interval.

Consequently, on a geodesic with a compatible exterior of this kind, either there is a linear family of bounded-price independent unit changes or these tree components have sublinear total contact count, in the successive-limit sense. More precisely, if the maximum number of such changes for each fixed price cap is \(o(d)\) on a growing sequence, then \(T=o(d)\). Components containing interior defects or central blocks need a separate argument. The conclusion does not provide a dyadic if the outside interval is absent or the contributions are insufficient.

For the connection with a wide gap, see [the compatible return construction](returned_exits.md). The [finite control](check_geodesic_tree_bank.py) and [receipt](check_geodesic_tree_bank.txt) exercise the overlap arithmetic, including negative excess, the forced switch inside a bare triple, the end-quarter count, and 3,500 direct sums with optional unchanged spans. These calculations use numerical menus and do not substitute for the physical independence checks in the proof.
