# All raw occurrences at once

31 December 2026 UTC. A deterministic accounting consequence of [the physical path moment](uniform_path_moment.md). This concerns the *entire* derivation of an ordinary two-pole body, including occurrences reached on mutually incompatible passages. We distinguish node counts from the number of sites of the logical opening at a node.

## 1. Keeping a maximum forest

In any [physical derivation](general_pole_geometry.md#physical-bodies-and-decomposition) below N, let n be the order of the root body. Its two poles are bivalent and all other sites full. Write \(p_v\) for the actual (uncharged) maximum terminal price in the ordinary body at occurrence v. Distinct occurrences count individually even when isomorphic. There is some fixed \(\tau>0\) with
\[
                   \sum_v p_v^\tau \ll n.                        \tag{1}
\]

At every v choose a maximum template and realize it with recursively chosen maxima on its used children. This is legitimate simultaneously **as a definition** for all v. There is no simultaneous placement of overlapping alternatives in one path. The genuinely realized maximum path at a single v will be denoted \(P_v\). Form a forest on the occurrences by keeping a parent-to-child edge exactly when the parent's chosen route uses that child. Write \(\mathcal R\) for its roots.

The open interiors of the paths \(P_r\) at roots \(r\in\mathcal R\) are pairwise vertex-disjoint. For incomparable occurrences the open bodies are disjoint. At an omission the parent's chosen route cannot enter the open interior of the omitted child, since a simple passage using such a vertex would have to traverse the child. The same is true for its descendants' open interiors. The only possible shared sites with that omitted child are its two poles. A pole of an ancestor cannot lie inside a proper descendant, by the actual marker-and-joins convention at every step. This proves the claim also for comparable roots by following the choices down to the first omitted child.


Since \(p_r\ge2\) by 2-connectivity and simplicity, omitting the two poles leaves a path on \(p_r-1\ge p_r/2\) vertices, allowing a singleton. Consequently
\[
                   \sum_{r\in\mathcal R} p_r^{1+\tau}\ll n .       \tag{2}
\]
The same estimate holds for any antichain of original occurrences. It is essential that (2) also allows the roots just constructed, which need not form an antichain.

For every retained parent edge \(v\to w\) one has \(p_w<p_v\). In a dipole there are two actual leads. At a rigid node even a single child with two identifications uses a slot on a route of at least two slots. At each v the sum of its retained children's maxima is at most \(p_v\), as these are genuine consecutive pieces of the parent path. Thus in each forest tree with root r every depth level has price sum at most \(p_r\). To preserve the full exponent, put one token on each edge of \(P_r\). At v charge \(p_v^{\tau-1}\) to every token of its contiguous subpath \(P_v\). Each token passes to at most one child per step. The distinct integer prices on its chain therefore cost at most
\[
                   \sum_{j=1}^{p_r} j^{\tau-1}\ll_\tau p_r^\tau
\]
in all. This proves (1) using (2). In particular
\[
  \#\{v:p_v\ge T\}\ll n T^{-\tau}.
\]


## 2. Slots and parent contributions

For each actual opening use its real slots e, not the marker. Put \(p_e=\max A_e\) for the genuine through maxima including actual leads. Write \(u_v\) for the number of **physical unit edges contributed by v** on \(P_v\), namely used bare slots and used leads and joins, excluding every child's own interior edges. At the same exponent, decreasing it first to at most one,
\[
 \begin{split}
 \sum_{v}\sum_{e\text{ at }v} p_e^\tau &\ll n,\\
 \sum_v u_v p_v^\tau
       +\sum_v\sum_{\substack{e\text{ at }v\\ e\text{ omitted by }P_v}}
                           p_e^{1+\tau}&\ll n.                    \tag{3}
 \end{split}
\]
For the first claim each slot maximum is its own actual units plus the sum of the child maxima. Subadditivity at exponent \(\tau\) and (1) give the bound. The count of all bare edges and joins over the original derivation uses each true unit edge exactly once and is \(O(n)\) by 2-degeneracy below N.

For the first term on the second line every token in a tree of §1 is contributed at exactly one final node on its chain. The charge is at most \(p_r^\tau\) per token. For the omitted slots, choose independently as descriptions their maxima realized by the already fixed child routes. Each such passage uses a whole slot including its actual unit edges. The open interiors of all these specific paths are disjoint. Indeed at the first place where one passage omits an inner slot it cannot meet that slot internally. Incomparable slots can share only ends. This uses the actual passage choices inside the outer slots, not arbitrary paths through them. Thus (1) of the path moment applied after dropping both poles pays the omitted slots with \(p_e\ge2\). The omitted bare edges are paid by the unit count again.


In particular, apart from \(O(n/T^\tau)\) units, every physical edge falls into one of the following categories for **each** fixed maximizing forest.

* It is a direct contribution to a selected route at an occurrence of price below T.
* It belongs to an omitted slot of price below T as one of that slot's own bare or joining edges.

Indeed the direct units in an omitted slot of larger price e cost at most \(p_e\), and the large-price contribution bounds follow from (3). This statement concerns the price of the slot when it is omitted. It does not say its parent raw also has a small price.

## 3. Hereditary form

Use the same constants at every actual subroot, taking n there to be the physical order of that body alone. Equations (1)–(3) also hold over disjoint root bodies with n equal to their total order, and on a family sharing only ends by paying those ends in the total orders. For example, for each chain of \(k\) raw occurrences the outermost body has order at least \(c k^{1+\tau}\), since its price is at least k. For any disjoint family of true two- or three-terminal blocks with only terminal deficiencies and maximum individual simple path lengths \(L_i\), the total physical order of the blocks is at least \(c\sum_i L_i^{1+\tau}\) by the single-path use of the moment, with one exponent fixed for at most three low sites. When these blocks lie in one 2-connected host with sparse low sites, one can also let the blocks have arbitrary internal damage for this last estimate with the **host** order on the left. If the contacts are shared, cut the selected paths at their at most three contacts first and count only genuinely disjoint open parts. In this variant a bounded-length contribution per block is paid separately by its open sites whenever each has at least one.

These are volume lower bounds at all levels and do not bound physical order from above at any unbounded price. The estimate for all slots at once has exponent \(\tau\) rather than \(1+\tau\) because a child that occurs on a parent's route has already contributed to its parent's count.


The [finite controls](check_raw_ground_prices.py) and [receipt](check_raw_ground_prices.txt) test disjoint edge assignments and the two moment calculations on synthetic maximizing forests. No realizability of the numerical nodes by actual ordinary bodies is claimed.
