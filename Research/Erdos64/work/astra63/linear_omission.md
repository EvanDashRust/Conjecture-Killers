# A linear interval bill at bounded interior circumference

30 December 2026 UTC. This upgrades [terminal omission](terminal_omission.md) after [linear ordinary counting](linear_terminal_unbounded.md). Use the earlier, logarithmic omission theorem in the dependencies of the latter. The upgraded form below is a downstream consequence, with no bootstrap assumption.

## 1. Statement

Let G be a connected simple dyadic-free graph of order **at most** the one-defect minimum N. Write d for its number of sites of degree below three. For a fixed pair of distinct vertices let A be the set of lengths of simple paths between them, \(p=\max A\), and
\[
                    E(A)=\max_{[l,h]\subseteq A}(h-2l)
\]
over full integer intervals. If the circumference is at most g, including \(g=0\) for a forest, then for absolute constants \(c,C>0\)
\[
                      E(A)\ge cp-C(g+d+1).                       \tag{1}
\]
In particular if G is a genuine full arm with only its two ends possibly deficient and order **strictly below** N, we may take g to be just the circumference after deleting the ends, with no other changes. In this version one can fix the first and last edge of a maximizing path before taking the interval.

## 2. Proof

Put \(G_0=\max(4,g+1)\) and use blocks of \(B=\lceil K G_0\rceil\) consecutive edges on one longest terminal path, with a final remainder. Keep chords and off-path components with all contacts in one block as in [the original tile argument](terminal_omission.md#proof-along-one-fixed-end-longest-path), assigning one-contact ties once. Any crossing component has its extreme contacts within \(G_0\) of one another, by closing any proper passage between them with the old path. Thus the number \(z_i\) of low sites, counting the two ends too, in each full tile satisfies
\[
                     z_i\le 2G_0+4+d_i,\qquad \sum d_i\le2d.
\]
The tile maximum is B by substitution. If \(p\le B\), (1) follows from the minimum singleton with a larger absolute C. Otherwise all the full tiles have order strictly below N because another site of the old path is absent.

Take a sufficiently large fixed J. For every full tile with \(B>Jz_i\) its true menu \(A_i\) has a unit pair by [the physical tile test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), and \(B-2\min A_i\ge\xi B\) by [damaged margin](damaged_margin.md), counting total degree deficit at most \(3z_i\). In addition
\[
                           |A_i|-1\ge\beta B
\]
for a fixed \(\beta>0\) by the ordinary count with these low sites. All three assertions hold together on increasing J. Choose \(K\ge8J+1\). Full tiles failing the threshold have \(B\le 2Jd_i\). Fix them and the remainder at their original lengths, of total \(w\le4Jd+B\).

Use the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) on the good tiles after translating to their minima. Each difference gcd is one, each width is at most B, and the total excess cardinality is at least \(\beta\) times the total width. The loss at either end is therefore at most \(U=\lceil 12B/\beta\rceil\). If that central interval is empty (including a missing good list), \(p-w\le4U+2\) by the good-tile width lower bound \(B/2\), and the minimum singleton again suffices. Otherwise using the independent choices in the one path gives
\[
                     E(A)\ge \xi(p-w)-w-3U .
\]
All losses are \(O(g+d+1)\). This proves (1).

For the arm version, each terminal has degree at most two in the arm by [terminal counting](terminal_omission.md#terminal-counting-and-the-two-deleted-sites). Fix both end edges on a longest passage. The remaining component used after deleting the ends has at most four low sites. Its prescribed maximum is \(p-2\), since any longer route could be used with the same end edges. Apply (1) and restore both edges, costing two in excess. Handle \(p\le2\) directly.

## 3. Across an opening and inside a narrow through graph

For an opened logical graph with genuine complete slots whose open interiors are private, let \(p_e\) denote each maximum and \(g_e\) its **open interior** circumference. On every simple logical circuit independently adding attaining intervals gives \(\sum E_e\le-3\) by dyadic avoidance. By [Vivian 586 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e9e0a2a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-586.md), summing in expectation on a uniform even subset counts every nonbridge with weight one half and every bridge with weight zero. Therefore
\[
              \sum_{e\ {\rm nonbridge}}p_e
                      \le C'\sum_{e\ {\rm nonbridge}}(1+g_e).       \tag{2}
\]
The nonzero \(g_e\) are attained by mutually vertex-disjoint physical cycles. In [Pass 585 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/e96cf623/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-585.md), the same substitution gives \(\sum p_e\le C'(L(T)+\sum(1+g_e))\) for the selected slots to one receiver joined at their bases by a real disjoint-from-slot-interiors tree T. There must be at least two selected slots. These estimates have no logarithmic surcharge on the actual cycle lengths.

Also in [narrow decoration supply](narrow_decorations.md#1-the-statement) one can now demand \(\Omega(b)\) private open cycles of length \(\Omega(b)\), giving order \(\Omega(b^2)\). Indeed in the denying sequence of its §3 take any fixed \(\epsilon>0\). Among final decorations of maximum \(p\ge\epsilon t\), only \(o(t)\) can contain an internal cycle of length at least \(\epsilon't\), for any fixed \(\epsilon'>0\). Choose \(\epsilon'\) small enough in (1) to get excess \(\ge 3cp/4\) on the rest for large t. If the replacement approach costs \(D\le cp/2\), each such arm still has excess \(\ge c\epsilon t/4\). Two stations of this type at distance at most \(c\epsilon t/2\) would force a cycle interval hitting a dyadic, by using only their two private approaches and the rail gap. There are only \(O_\epsilon(1)\) such stations. This gives the very same estimate \(p\le C_1D+o(t)\) in that proof by diagonalization, with the stronger cycle threshold. The residue shortening and nested-chain contradiction require nothing else from the omission input.

These are comparisons for actual lengths. The constants are unevaluated. In particular the order lower bound alone is compatible with a very large minimum.

[Finite checks](check_linear_omission.py) and [receipt](check_linear_omission.txt) exercise the geometric tiling, loss and simultaneous path checks on small connected graphs. They do not test the cited physical margin or prove the asymptotic estimates.
