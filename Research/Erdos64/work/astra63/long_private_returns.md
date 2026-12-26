# A positive limiting density of returns of diverging length

Work under precisely the growing embedded assumptions of [bare high linkage](bare_high_linkage.md). The graph \(X_i\) is finite simple and dyadic-free, of order at most the one-defect minimum N, inside a finite simple 3-connected host \(H_i\). The packing \(A_i\) maximizes order \(m_i\to\infty\) among packings of at most \(h_i=o(m_i)\) disjoint paths. Use any \(C_i\) of size \(o(m_i)\) containing all sites losing incidences from the host. Set \(T_i=A_i-C_i\). All comparisons use the actual packing in the whole graph. Omit indices where harmless.

Let \(p_i(L)\) be the maximum number of **vertex-disjoint** paths in \(X_i-C_i\) of length at least L with two distinct ends in \(T_i\) and interior off \(T_i\). In particular all \(2p_i(L)\) terminal sites are distinct.

**Theorem.** On any subsequence having limits at each fixed L,
\[
                    \lim_{L\to\infty}\lim_i\frac{p_i(L)}{m_i}>0.       \tag{1}
\]
Thus one can take a positive fraction of m disjoint returns with minimum length tending to infinity, along this subsequence. A fixed positive fraction is retained as the length grows. No numerical lower bound on that fraction is given. In particular, the result is stronger in its packing conclusion than forcing positive densities separately for each fixed length.

The proof is a written consequence of the earlier embedded comparisons and finite checks. It does not assume the high vertices are on these returns. It uses [bounded sources](quiet_sources.md) to handle a cut that physically deletes packing vertices.

## Simultaneous paths to distant sites

Put \(Y_r=\{v\in X-C:\operatorname{dist}_{X-C}(v,T)\ge r\}\), allowing infinite distances. After passage to a subsequence, for a fixed \(\delta>0\) and integers \(r_i\to\infty\) there are at least \(\delta m\) disjoint paths from T to \(Y_{2r_i}\) in \(X-C\).

Indeed by [failure of localization](bare_localization.md) one may take a fixed \(\alpha>0\) and a subsequence on which every physical region R with
\[
                |A-R|+|\partial_X R|\le\alpha m
\]
has order divided by m tending uniformly to infinity. This follows also directly from [the first-line result](line_first.md). A physical region would give a bare one by intersection with the induced core. To check the subsequence choice, if the optimal ratios were bounded eventually for each fixed tolerance, the forbidden localization would hold. Take a tolerance with unbounded ratios and a subsequence of diverging ratios.

For any fixed r suppose a separator S of T and \(Y_{2r}\) has at most \(\alpha m/4\) vertices in \(X-C\), allowing end deletions. Take R to be the union of components of \(X-(C\cup S)\) meeting the remaining T. Its missed A and outside vertex boundary together cost at most \(2(|C|+|S|)\). Every vertex in R has distance less than \(2r\) from T in \(X-C\). A shortest path in that graph, stopped if it first exits R, reaches either \(T\cap R\) or S. In the induced graph on \(R\cup C\cup S\) use \((T\cap R)\cup C\cup S\) as the boundary. Every other vertex has all its host incidences, hence degree at least three, and the bounded radius just proved. The [radius theorem](radius_N.md) gives \(|R|=O_r(m)\), a contradiction. Its finite tests hold eventually because the orders tend to infinity under the N comparison.

Menger now gives the stated disjoint paths at each fixed r with one common \(\delta\), for example \(\alpha/5\). Choose \(r_i\) increasing sufficiently slowly. Trim at the last visit to T. This is a physical volume argument, including sites in private hanging bodies.

## An alleged blocker produces large hanging components

Suppose the tail in (1) is zero. Then \(p_i(l_i)=o(m_i)\) for **every** diverging sequence of lengths \(l_i\), by the fixed-length limits. All further subsequences retain this property.

Take \(r=r_i\) as above. Apply the [marked-path theorem](long_access_cut.md) in \(X-C\) to marks \(Y_r\) and terminals T. Its disjoint alternatives can be trimmed about a mark to have no internal T site. Each then has length at least \(2r\). Thus there is a set \(Q\subseteq X-C\) of \(o(m)\) sites hitting all T paths through the marks, **including permission to delete actual terminals**. Work with \(C'=C\cup Q\) and the core \(G'\) on \(T'=A-C'\). Every site in this core has old distance less than r from T.

At most \(|Q|\) of the earlier disjoint paths to \(Y_{2r}\) meet Q. On each remaining one take its last site x in \(G'\). The entire prefix is in \(G'\), since every outside component touching the core has only one joint. The suffix reaches \(Y_{2r}\) from old distance less than r and therefore has length greater than r. Its open portion is in a hanging component at x containing a path of at least \(r-1\) edges. The joints are different, as are their components. This uses both distance thresholds. No claim that distance from the *surviving* terminal set is unchanged has been made.

## Both access regimes contradict the zero tail

Keep the assigned source and joint pairs. Among linkages in \(G'\) for those pairs meeting \(T'\) only at the specified sources choose one of minimum total length. Trivial links are allowed. The newly chosen approaches still avoid all the hanging bodies and still end at the same joints.

* If a fixed bound on approach length holds for a positive multiple of m pairs on a subsequence, use [the bounded-source theorem](quiet_sources.md) at \(C'\) on those pairs. Its proof needs only the zero-tail upper bound for disjoint ears, which holds even without restriction on their tips and is inherited by physical deletion. Alternatively pass to fixed-length limits for the restricted counts, which are dominated by the old counts. This is impossible.
* Otherwise a positive multiple of m of the approaches have uniformly diverging lengths \(\ell\), by a slow cutoff. Mark each eleven edges before its joint. Use [the deep-mark theorem](deep_marks.md) with its first-foreign-rail construction. It gives a positive multiple of m disjoint ears with a designated owner's source and mark on each. Keep all the minimizing rails as obstacles and as possible receiving rails in that construction, including the discarded short rails. For each designated owner the ear from its source through its mark to the first foreign rail has the part up to the mark avoiding every other rail. The part also avoids all other T sites. It therefore costs at least \(\ell-11\) up to the mark, since a shorter prefix followed by the old suffix, erasing loops, would improve the minimizing linkage. The ears have uniformly diverging lengths, again impossible.

These alternatives exhaust the lengths of the minimizing linkage. This proves (1). The proof uses marked paths of arbitrary length rather than a long-path transversal with a cost proportional to the requested length.

## Remaining issue

This closes the possibility that all long-return packings have vanishing limiting density. The long paths need not carry two prices. Their connection to a simultaneously linked high vertex also needs proof before using a high-degree argument on their supports. The result concerns growing orders bounded by N and supplies no amplification of a fixed finite minimum.
