# Polynomial localization of low incidence loss

Use N the least order of a nonempty dyadic-free finite simple graph of minimum degree two and with at most one bivalent, or infinity if there is none. The following is a written deduction using [expander path deletion](expander_path_deletion.md). All bounds are finite implications with absolute constants. We do not assume the existence of counterexamples of arbitrarily many different minimum orders.

For X simple and dyadic-free of order at most N, mark a set Z containing every vertex of degree below three. Put
\[
 r(U)=|(U\cap Z)\cup\{v\in U:N_X(v)\not\subseteq U\}|,\qquad
 f_\lambda(u)=\frac{u}{100\lambda\log_2(2u)},\qquad \lambda\ge1.
\]
If W is inclusion-minimal nonempty with \(r(W)\le f_\lambda(|W|)\), then
\[
                             |W|\le C\lambda^{6000}
\]
for an absolute constant C. Both the scale and graph can vary. No bounded maximum degree condition. The factor 6000 is deliberately loose.

## Proof

Write \(n=|W|\). It suffices to exclude all sufficiently large n with \(\lambda\le n^{1/6000}\). Set \(R=\lfloor n^{1/10000}\rfloor,\ L=\lceil\log_2(2n)\rceil\). The [incidence expansion proof](incidence_core.md) divided by \(\lambda\) gives the induced graph \(J=X[W]\) vertex expansion at least \(c/(\lambda L^2)\ge1/R^2\). Also \(R^{2000}\le n,\ L\le R\) and the comparison through \(2000R^2<n\le N\) holds. Write \(d_0=r(W)\), so at most \(d_0\) sites in J have degree below three.

Use the frame conclusion of expander path deletion. Put Q and the at most \(R^{550}\) exceptional anchors into F. Set aside the interiors of the b explicitly deleted bad links, including their attachments, where \(b\le d_0+O(R^{500})\). These have separate interiors of size at most \(B=10R^2+10\). All other remaining vertices can be arranged in a rooted forest of height \(O(B)\) in which every edge between them has ancestor-related ends. Indeed take a depth-first forest on the remaining skeleton with the bad links omitted. Its height is at most \(100B\) by the path conclusion. Place each good slot interior with its attachments in a new chain below its deepest surviving anchor, or as a separate chain if neither survives. The two surviving anchors if present are ancestor-related by the skeleton edge. Do the same for the separate groups attached at one anchor. At any one anchor this last group has order at most B. Finally put each set-aside bad interior in a separate chain, temporarily ignoring its edges to the two anchors. There are no other missing edges among the forest vertices.

Take the forest preorder and divide into consecutive windows S of \(K=R^{620}\) sites except possibly a shorter last one. Form U from each S by including F, the ancestors of its first site, and both anchors of every bad interior meeting S. For a site of S, earlier neighbors in the forest order are accounted for by the ancestors of the first site if outside S, apart from the ignored bad incidences. A neighbor past the last site is possible only at an ancestor of that last site, again apart from bad incidences. This follows from contiguity of descendant subtrees. The bad interiors have had both anchors added. Charge any still missing bad incidence at an anchor in S to that anchor. This costs at most \(2b\) sites over the whole list.

In particular
\[
                \sum_S r(U)
         \le d_0+ 2b+4b+ O((n/K+1) R^{550})
         \le 7d_0+o(f_\lambda(n)).
\]
Indeed each original W-loss is counted once inside S, all additions are charged in full, and a bad interior is a contiguous chain of length below K, meeting at most two windows. The preorder tests charge \(O(B)\) per window, absorbed by the last term. The little-oh follows from \(\lambda\le n^{1/6000}\). This argument counts actual incidence losses at high vertices only once per window.

Every U is nonempty and has size at most \(4K\) for large R. It is proper in W. Therefore
\[
      \sum_S r(U)>\sum_S f_\lambda(|U|)
        \ge\frac{n-|F|}{100\lambda\log_2(8K)}
        >(15) f_\lambda(n)
\]
for sufficiently large n, since \(10000/620>16\). This contradicts \(d_0\le f_\lambda(n)\).

In particular, if no nonempty subset has zero losses, every such minimal region has size at least \(100\lambda\log_2(2|W|)\). The conclusion supplies orders tending to infinity at chosen scales while bounding each by a polynomial in that scale. It does not upgrade the small-order comparison to a proof at all orders.
