# Double groups with all foreign deletion probabilities at most one half

Use the unrestricted order-and-size minimum and [owner accounts](charged_owners.md) at half probability. Each double owner o has exactly two contacts in each of its two cubic components and no exterior contacts. Write s for their total number of nonzero sites, a for the number of zeros, X for the number of unmarked sites, and \(\rho\) for their total cycle rank. Write b for the number of contacts to o at \(L_2\), d for the number of these that are dual (capped at two), and \(\delta_x=(2-b)_+\). Use \(g\) at least as large as the ordinary eight-edge construction from disjoint owner-to-free legs. Single owners make independent deletion decisions of probabilities at most one half. Free high vertices survive.

Let W count four-edge label weight within these two components, with an extra pair through o allowed on deleting it. There is a choice of keeping or deleting o such that
\[
      12\mathbb E W+24\mathbf1_{\rm delete}+8a-4s+5X+6\rho+4g
                         \ge -6+5d-7\delta_x .                      \tag{1}
\]
The owner choice can be made before seeing the outside decisions. This is the double inequality at \(\beta=5/2\). In particular \(8a-4s=4k-4r-12P\) by the local site count. No restriction on the locations of zeros or sizes of components is imposed.

## The actual packet choices

Take a spanning tree in each cubic component. At a tree vertex use the following endpoint prices in twelfths. The original cubic degree means the number of neighbors within the cubic subgraph before taking these trees.

| Type | Original cubic degree | Keep | Delete | Delete and reserve owner leaves |
|---|---:|---:|---:|---:|
| A, a free choice without o | 1 or 2 | 12 | 12 | 12 |
| X | 1 | 9 | 9 | 9 |
| X | 2 | 6 | 6 | 6 |
| Zero | 3 | 0 | 0 | 0 |
| V, an owner choice without a free choice | 1 | 12 | 6 | 0 |
| V | 2 | 12 | 0 | 0 |
| D | 1 | 12 | 12 | 0 |

At an X leaf the two distinct foreign suppliers are single owners, so both are unavailable with probability at most one quarter. These prices underestimate the expected number of available incidences when using one per outer site. For a packet keep a center and any selection of its neighbors as outer sites, disjoint on cubic sites from every other packet. Its guarantee is the sum of the selected prices minus 12. Distinct selected sites of one packet cannot offer the same terminal, by square exclusion. The realized label, after dropping unavailable tips, has weight at least the number of available sites minus one. Ignore packets whose guarantee is nonpositive. This construction counts only standard two- and three-terminal labels. No independence between packets is used.

In the third mode the owner leaves are reserved, using no leaf V or D adjacent to o. A leaf cannot be a nontrivial packet center. If \(b\ge2\), select two of the reserved leaves, preferring dual ones, and use a pair through o at length four. This adds at least \(3\cdot 2^d\) units on this scale, since nondual suppliers are distinct by square avoidance and their survival probabilities multiply. For \(b<2\) set this extra gain to zero. The third mode is then unnecessary. The owner is not used in another group and its terminal capacity is removed for the two deletion modes.

## The finite closure

Use [the double checker](check_half_double.py) with assertions. The script computes lower envelopes and then checks the final envelopes anew against all generating transitions. Here is the recurrence and the comparison order. Root each tree at one of the two sites adjacent to o. There are at least two sites since the contacts are distinct. Every proper descendant subtree has zero or one owner contacts. Both tree roots are cubic vertices.

At each vertex charge \(c=8\) for a zero, \(1\) for X, and \(-4\) otherwise. Add three per missing incidence relative to its original cubic degree, counting both ends of each discarded non-tree edge. The sum is exactly \(8a-4s+5X+6\rho\). Retain the distance to the unique owner contact when it exists, truncating above six to seven. Reject the completion of the tree when the two owner contacts are at distance two or six, since o would then close a square or an octagon. Count b and the uncapped d additively.

In each mode separately store a paid value t and two exposure increments A,B. With child records \(t_i,A_i,B_i\) and vertex price p compute
\[
\begin{aligned}
 g_0&=\max(0,\ \sum_i A_i-12,\ \max_i(p+B_i)),\\
 t&=c+\sum_i t_i+g_0,\qquad A=\max(0,p-g_0),\\
 B&=\max(-12,\sum_i A_i-12-g_0).
\end{aligned}
\]
Here t is the best completed guarantee on the subtree. An unused subtree root can serve as an outer site of its parent's packet, with contribution \(t+A\) allowing the unused option. Alternatively the current root may itself be a center, using the available child sites and its parent. Its value before adding the parent price is \(t+B\). The truncation at \(-12\) cannot lead to a strict gain from this latter option since the added price is at most 12. These are all ways to use a packet across the root. Terms of zero marginal gain may be dropped, in particular when an owner leaf is to be reserved.

For each subtree keep also a number l of disjoint three-site legs. In postorder, whenever an unblocked leg passing through the root can be packed, select one and block the root. A leg has one endpoint adjacent to o and a free choice at the other. For this test keep the free and owner endpoints exposed at distance zero or one from the root, represented by the two-bit masks in the code.
 A root leg uses the two children as ends, or the root itself and one grandchild through an unused child. After selecting it no exposure reaches the parent through this root. This count is needed only as a lower bound. In the pair of trees \(g\ge\min(2,(l_1+l_2-1)_+)\), by the two-leg and three-leg comparisons through o, using the legs only in the independent eight-edge test.

A replacement row with the same owner distance, b,d and l is admissible if its two masks are subsets and all three of \(t,t+A,t+B\) in each mode are no larger. Indeed each of those price coordinates in the parent is the maximum of sums of the child coordinates plus constants. The leg condition propagates by the weaker order “strictly smaller l, or equal l and subset masks.” If some child l decreases, the parent l cannot increase. Equality after a child decrease would require a fresh leg at the parent, leaving its two masks empty. In case of equal child counts only subset masks enter, so the leg test cannot increase and a tie preserves the subset property. The computed table actually discards a row only at equal l. This stronger deletion condition suffices, since the weaker comparison with an original tree propagates by transitivity.

There are eight rows without an owner, 603 rows with one, and 51 root rows after the final componentwise reduction. The recheck takes every legal child multiset for a zero-owner root, for a nonroot with one contact in its subtree, and for a whole tree rooted at its distinguished owner contact. The tests include every degree loss. The final table uses only b,d,l and the three completed scores. For each of the 1,326 unordered pairs of root rows the maximum of the following three quantities meets the right side of (1) after adding the leg bound:
* the sum of the keep scores,
* the sum of the deletion scores plus 24,
* the sum of the reserve scores plus 24 and the extra pair bonus computed above.

The printed table and transition counts are in the [receipt](check_half_double.txt). These are local checks of (1) using the given physical hypotheses. They assume neither a cubic girth bound beyond the stated forbidden cycles nor any order restriction on a tree.
