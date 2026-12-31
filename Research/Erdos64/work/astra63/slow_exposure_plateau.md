# Least exposed pieces without a ratio of exposure scales

31 December 2026 UTC. Under the order comparison of [two successive deletions](residue_backbone.md), even a **small positive limiting exposure rate** is allowed. This supplement changes only the initial estimate on robust sites. All folding, packing and joining tests remain at the same physical comparison orders.

Fix a positive lower profile \(f_0\) on the positive integers with \(s f_0(s)\to\infty\). There is a constant \(\eta>0\) depending only on this profile and the upstream constants. Let G be dyadic-free and of order at most N. Allow arbitrary additional marked sites. Count as exposed in an induced vertex set V all its marked sites, all its sites below degree three in G and every site in V with an outside G neighbor, counting each site once.

Suppose V has order n and induced vertex expansion at least \(n^{-o(1)}\) along a putative growing sequence. Assume
\[
 b(V)\le\eta n,\qquad b(S)>|S| f_0(|S|)
                 \quad(\varnothing\ne S\subsetneq V).            \tag{1}
\]
Then such a growing sequence is impossible. More precisely a fixed sufficiently small \(\tau>0\) depending only on \(f_0\) also suffices in the expansion requirement \(\alpha\ge n^{-\tau}\).

To check this, let E consist of the exposed sites in V. On any unexposed region of size \(o(n)\) with at most three exterior neighbors in V, adding the neighbors gives \(m f_0(m)<3\) for the resulting order m, just as in [the shared-boundary proof](folded_boundary_loss.md). Thus every invocation of that proof has a fixed bound \(C_*\) on each low-boundary region and a fixed constant B in the estimate \(B(1+|E\cap U|)\). These constants are independent of \(\eta\). Use case 2 of the extraction, choosing \(T=n^\tau\) with \(\tau\le1/1000\) and the same order guard \(|K|\le n^{.97}\). The exceptional sets of that estimate have total size \(O(s|K|\log^3(2s))=o(n)\) at \(s=\lceil4/\alpha\rceil\). The contribution of all the remaining marked maximal sides is at most \(2B\eta n\), since each meets E and the sets are disjoint.

The remaining clean maximal sides have order at most B, and their number is at most \(D(|K|+|R|)\) by the power projection of Section 2 of the extraction, where D depends only on B. Consequently
\[
                       n\le(1+BD)|R|+2B\eta n+o(n).
\]
For \(2B\eta<1/4\), take \(\lambda=1/(2(1+BD))\). Then \(|R|\ge\lambda n\). Excluding the endpoints of dirty links costs at most \(2\eta n\) apart from the negligible exceptions. In the old-link selection of Section 5, the bad one-neighbor sets meeting E likewise cost at most \(2B\eta n+o(n)\), and their joints at most \(\eta n\). Other bad sets cost \(o(n)\) by the unchanged power projection. Thus if \((2B+4)\eta<\lambda/2\), the two matching arguments both retain at least \(\lambda n/2\) eligible robust sites before trying the small cover. This suffices for the same matching bounds. In particular the divisor is bounded by \(B+1\), so the choice of \(\tau\) in Section 4 is independent of \(\eta\) and of the expansion exponent at any particular n. The later [joining argument](residue_joining.md) is unchanged. This proves the claim.

## Application

Take a nonincreasing positive f, with \(f\ge f_0\), such that eventually \(f(n)\le\eta\) and
\[
                f(\lceil 3n/4\rceil)-f(n)\ge n^{-o(1)}.          \tag{2}
\]
Every inclusion-minimal nonempty set passing \(b(V)\le n f(n)\) now has bounded order. Indeed put \(h=|N_{G[V]}(U)\setminus U|\) for \(U\subset V\) of size \(u\le n/2\), and \(g=f(\lceil 3n/4\rceil)-f(n)\). If \(u+h=n\) the expansion estimate is immediate. Otherwise the two proper-set inequalities give
\[
       2h>(u+h)f(u+h)+(n-u)f(n-u)-n f(n).
\]
If \(u+h\le3n/4\), the first term gives a gain at least \(ug\) over the linear contributions at \(f(n)\). If \(u+h>3n/4\) and \(u\le n/4\), h itself is at least \(n/2\). In the remaining case \(n-u<3n/4\) and the second term gives at least \(ug\) of gain. In all cases (2) yields the needed expansion. No regularity of \(x f(x)\) between points is used.

For example take \(f_0(n)=a/(1+\log n)^2\) with \(0<a\le1/8\). The profile \(f(n)=\theta+f_0(n)\) works for any fixed \(0<\theta<\min(\eta,1/8)\). In this example, if G initially has at most \(\theta |G|/2\) exposed sites in its entire vertex set, repeat the extraction marking **all** sites of each chosen bounded set. As long as the total marked and low sites are fewer than \(\theta |G|\), the whole graph still passes. This supplies linearly many bounded sets with mutually disjoint originally unmarked and unexposed interiors, permitting boundary overlaps. The coefficient is unevaluated. For a different guarantee on disjoint *two-terminal* supports, see [fixed terminal scale](terminal_scale_matching.md).
