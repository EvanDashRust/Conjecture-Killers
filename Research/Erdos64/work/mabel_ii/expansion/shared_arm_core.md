# A physical block carrying most of a shortening and the cost of short shortcuts

2 January 2027 UTC. Two consequences of the [reflected station test](shared_reflected.md). Fix the positive-density list of [large common powers at one true label](shared_same_power.md). In this note assume also the signed estimate there, so the corresponding true arm menus \(A_i=u_i+\mathcal L(E_i)\) have
\[
        \min A_i=o(m),\qquad P\in A_i,\quad P\asymp_\epsilon m,
              \quad \max A_i\le m,\qquad u_i=o(m).
\]
Each arm keeps its own actual approach; P is the common power. The estimates apply to every retained station after the indicated simultaneous selection, not to arbitrary nonstation menus.

## 1. Any independent family of unit menus

On a fixed P traversal of an arm consider any list of independent sections, with current prices \(b_j\) and full integer menus \(L_j\). Require actual simultaneous choices to the **same** real hub with every other part of the traversal fixed. Suppose each menu has a unit change and its excess cardinality is at least \(\lambda\) times its width, with \(\lambda>0\) fixed. Write \(a_j=\min L_j\), \(s_j=\max L_j-a_j\). For every sublist,
\[
                         \boxed{\quad
       \sum_j(b_j-a_j)\ll_{\epsilon,\lambda}\max_j s_j.\quad}  \tag{1}
\]
The constant depends also on the fixed station density choice. Thus the independent excess over minima of **all** terms through scale T is at most \(O(T)\), without a bound on how many such terms are available.

Indeed put \(B=\max s_j,\ S=\sum s_j,\ V=\sum(b_j-a_j)\). By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test), with \(C=\lceil12/\lambda\rceil+2\), the sum of the translated menus covers \([CB,S-CB]\) whenever this is nonempty. All positive integers in \([CB,V-CB]\) are therefore attainable decrements from P since \(V\le S\). These decrements are forbidden offsets. Use (1) of the reflected test at step one, or \(V<2CB\) if this interval is empty. This proves (1).

## 2. The macro block on the prescribed arm

Take the terminal block chain of the actual \(E_i\). Write \(b_j\) for its passage prices in any one fixed realization of \(P-u_i\). There is a nonbridge block on the chain with
\[
                    b_j-\min L_j\gtrsim_\epsilon m .           \tag{2}
\]
Its terminal maximum is at most m, its minimum is \(o(m)\), and all but at most one internal site are full in that block. Here \(L_j\) is that block's own fixed-end through menu.

In fact any part hanging off a chain joint contains a true internal bivalent away from the joint, by restoring the joint and pruning it if a leaf. The graph has at most one such bivalent. Hence at most one extra loss is present in any one nonbridge block. Every nonbridge block therefore has a unit pair and linear excess cardinality by [one spare](../../astra63/spare_unit.md) and [ordinary cardinality](../../astra63/linear_terminal_unbounded.md), with the unit pair handling bounded prices. The block's own order is strictly below N. Bridges have no excess. In total the excess over minimum of the chosen traversal equals \(P-\min A_i=\Omega_\epsilon(m)\). By (1) all widths below \(cm\) together cost less than half of this, with sufficiently small fixed c. There are at most \(1/c\) other blocks, since their maxima sum to at most m by the chain. One gives (2). The minimum bound follows from the original sum of minima. No price is chosen jointly in two paths inside the selected block.

The terminal passage of this one block can be changed independently at the frozen prices of all other blocks, so every independent saving there is still tested at the same station P. Also the selected block supports may share at most the final hub across the retained arms. Thus linearly many disjoint actual long passages after dropping any shared end are obtained **inside single 2-connected blocks**, including when the ambient graph need not be 2-connected.

## 3. Many savings through one coarse scale

Take any of the chosen terminal traversals of (2), of length \(p\asymp_\epsilon m\). It admits a family of genuine independent proper shortcuts on disjoint closed spans with total savings \(\Omega_\epsilon(m)\). Indeed follow a shortest passage of price \(d=o(m)\) and cut it at its successive visits to this traversal. Its projected spans cover the whole coordinate interval \([0,p]\) by continuity of linear interpolation, even with reversals. The open parts of the actual successive pieces are disjoint. A longest-first disjoint selection covers at least one third of the total length, by expanding the selected intervals by one of their own lengths on each side. Omit all selected pieces which do not shorten. The total savings remain at least \(p/3-d\), by charging every selected price just once against d. Each shortening truly is an ear or chord, and the disjoint replacements concatenate physically with the unchanged exterior. No shortest projected walk is claimed to realize these simultaneous replacements.

By [the multiset bound](shared_saving_density.md#1-the-multiset-estimate), for some fixed \(c_\epsilon>0\) the members with savings at least
\[
                             c_\epsilon\sqrt m/\ln^{5/4}(2m)
\]
still account for \(\Omega_\epsilon(m)\) total savings. The constant is chosen small enough that the sum below this threshold costs at most \(p/8\). There are at most \(O_\epsilon(\sqrt m\ln^{5/4}(2m))\) such members by disjointness. Equivalently an arm passing the common-power test cannot pay its linear detour by arbitrarily many individually inexpensive cuts of that realization.

For the sublist of these passages with savings in any fixed band \([T,2T]\), if K members occur their maximum multiplicity is at least
\[
                         c_\epsilon K^2/(T\ln^3(2T)) .
\]
This follows directly from the first line of (1) of the multiset estimate and \(\mu\ll_\epsilon T\ln^2(2T)\). Thus a dense scale of shortenings can require repeated **values** even when their physical supports are pairwise disjoint.

[Finite checks](shared_density_check.py) and [receipt](shared_density_check.txt) cover 33,464 simultaneous shortcut substitutions, 939 station exclusions and 616 restorations of scaled subset sums. They test the indicated finite calculations only.
