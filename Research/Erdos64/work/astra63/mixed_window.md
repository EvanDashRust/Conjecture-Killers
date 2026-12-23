# Elimination of every mixed passage

Use the physical inputs of foot_phases.md, with (9) of weighted_crossing.md also available on components obtained by removing a single chosen passage from W. Use the ordinary site-deficit bound (1) of site_deficit.md for a connected subgraph of W. In the application \(N=\infty\) these have the required comparisons. The argument does not require T3 beyond minimum degree three counting actual line incidences. It uses no second law.

Suppose there is a mixed pair. Write their physical feet x,y as positions 0,1 in new units dividing by their actual span n. The rest of F can now extend outside [0,1] but remains in a fixed compact interval. All limits and dyadics below use these units. Choose an **exact longest** proper x,y path P through W, of length \(n+o(n)\) by menu continuity. Give it coordinates by its own length from x divided by n. Put \(\Delta=1-v>1/2\). Proper x,y prices have only the two possible limits \(v,1\).

In particular, any proper P-ear (interior in W off P) or chord with an endpoint tending to a point of the open middle
\[
                              I=(v,1-v)
\]
has limiting price equal to its P span. Indeed its span is strictly below \(\Delta\), and replacing it cannot realize the loss \(\Delta\). In physical units no such ear has any positive gain, by the choice of P.

## A middle window with strict exterior comparisons

By the no-interval observation of foot_phases.md we can pick a closed positive-length window J in I arbitrarily close to \(1/2\) but disjoint from F. This suffices, independently of the extra crossing analysis below.

For an exterior foot z (strictly outside [0,1]), take first-hit routes to P via W with limiting contact j. Suppose first \(j=1/2\). Write \(l>0\) for the distance of z to the nearer endpoint of [0,1] and \(p=\ell+1/2\) for a limiting approach price \(\ell\) extended along P to either end. Both spans \(l,l+1\) admit the same p. Thus
\[
               v(l+1)\le p\le l,\quad
   (p+vl,p+l),\quad(p+v(l+1),p+1+l)
\]
are subject to the bound on p and exclusion of dyadics in the two open intervals. In particular \(l\ge v/(1-v)\).

If \(l>v/(1-v)\), those intervals overlap and contain the fixed point \((1+v)l\) in their union **unless** \(p=l\) and the point is its left endpoint. More uniformly, they contain any fixed number strictly between \((1+v)l\) and \((1+v)(l+1)\), since \(p\le l\) and \(p\ge v(l+1)\). Hence one common dyadic cell [D,2D] works for all these p,
\[
               p_{\min}\ge D-vl,\qquad
               p_{\max}\le 2D-l-1 .
\]
Consequently \(2p_{\min}-p_{\max}\ge 1+(1-2v)l\), giving \(2\ell_{\min}-\ell_{\max}\ge 1/2\).

If \(l=v/(1-v)\), then p is forced to be l. As \(p\ge1/2\), the strict inequality \(2\ell_{\min}>\ell_{\max}\) fails only at \(p=l=1/2\), when \(v=1/3\). In that case the second forbidden interval is (1,2), containing the dyadic \(1+v\) in these units by the mixed resonance. This is impossible.

By compactness the strict inequality holds with a uniform positive margin for any two approaches to the **same limiting** exterior z with contacts in a sufficiently small neighborhood of \(1/2\), even if the two contacts differ. Otherwise take limits with both contacts tending to \(1/2\) and use the bounds above. Feet tending to x,y but physically distinct from them cannot have an approach into that neighborhood, since continuing to the corresponding P endpoint gives a positive price at vanishing span. For positions strictly between x and y any first hit is at their own limiting coordinate. Joining to both ends along P gives two paths with total price \(1+2\ell\) bounded by the sum of the spans, which is one. Thus \(\ell=0\), with equality in both bounds. Choose J as at the start of the section. It follows that no line foot other than x,y can be joined directly to P in J for large indices. All limiting approach prices in J to a common exterior foot have maximum strictly less than twice minimum.

## Only boundedly many components touching the middle and the exterior

Write \(C\) for a connected component of W minus all vertices of P. Its labels are all P vertices it sees, including x,y if applicable, and any other actual line feet it sees. All C sites keep all incidences, so (9) of weighted_crossing.md applies with \(Z=0\). The number of labels is \(O(n)\) and prices of all proper passages between distinct labels are \(O(n)\). For two P labels use replacement. For two line labels use the original span bound. For a P label and another line foot continue along P to an endpoint different from that foot.

Retain the physical subinterval \(P_J\) of P in J. Call C external if it sees any label other than a site of \(P_J\). For every fixed closed subinterval \(J'\) of the interior of J, **only boundedly many external components can have a contact in \(J'\)**.

Indeed, take a sequence of such components and pass to a Hausdorff limit K of their P contacts. Every point \(j\in K\cap\operatorname{int}J\) is nonisolated in K. Otherwise put all actual contacts near that isolated point in X, and all remaining labels in Y. The X positions converge uniformly to j, and other P contacts are bounded away from j. Both classes are nonempty since C is external. For each Y label y, let \(m_y,M_y\) be the least and greatest price through C from any X site in physical units. Connectedness gives such passages. Uniformly
\[
                             2m_y-M_y\ge\eta n
\]
for some \(\eta>0\). For P labels this is the fixed positive limiting P displacement by the middle-ear calculation. For other line labels, the passages are first-hit routes to P so the strict exterior comparison applies. A sequence violating uniformity would contradict one of these conclusions on taking limits.

Now use (9) with weight zero on X, and \(K_0-m_y\) on the edges to y, choosing \(K_0=\max m_y\). The weighted minimum is \(K_0\) whereas the doubled-weight maximum is at most \(2K_0-\eta n\). The logarithmic error cannot allow this. This proves nonisolation.

If the number of components in the assertion were unbounded, choose two distinct ones at each index having P contact sets at Hausdorff distance tending to zero, by total boundedness of compact subsets of a fixed interval. Pass to a common limit K. It meets \(J'\), so contains four distinct positions in \(\operatorname{int}J\), say \(i<j<k<l\). Use the first component to join contacts tending to i,k and the second to join contacts tending to j,l. The ears are disjoint and their limiting prices equal their spans. Replace the whole interval i to l by the first ear, the reversed P interval k to j and the second ear. This gains \(2(k-j)>0\), impossible.

## One component touches only sublinearly many middle sites

For any sequence of components C, the number of distinct \(P_J\) contacts is \(o(n)\), uniformly. Write \(|P_J|\) for its physical edge length. Every simple path between its ends in the graph comprising \(P_J\) and all such C (no other P sites or feet) has price at least \(|P_J|-o(n)\). Indeed replacement in P can save only \(o(n)\), since the available span is strictly below \(\Delta n\).

Suppose C has linearly many contacts. Divide \(P_J\) into intervals of a sufficiently large fixed number of vertices so that linearly many intervals each contain at least three contacts. In each such interval take three in order \(a<b<c\) (physical indices). Form a tree in C with these three contacts as leaves, using one contact edge each. Its paths between the leaves have lengths \(d_{ab},d_{bc},d_{ac}\) at most the respective displacements by exact maximality. Since
\[
           d_{ab}+d_{bc}\ \ge\ d_{ac}+2
\]
by the positive stem to b, the a,c path saves at least two edges over the interval from a to c. Make all these substitutions as a **walk** on \(P_J\). Intersections inside C cause no problem. Erasing loops gives a simple path between the same ends and can only further reduce length. This contradicts the preceding observation.

The same saving argument discards chords of P involving sites in J. Such a chord has span \(o(n)\) uniformly by the middle-ear calculation, and saves at least half its span in physical units. For any fixed \(J'\) in the interior of J their intervals meeting \(J'\) at a tip are eventually inside J. A disjoint subfamily of total span comparable to the length of the union exists by greedy longest-first interval selection and threefold enlargement. Thus their union has length \(o(n)\), and they touch only \(o(n)\) such sites, since each spans at least two edges.

## Contradiction

Let H consist of \(P_J\) and **all** components C whose labels are entirely in \(P_J\), with all their incidences. Every C site has degree at least three. The only sites possibly losing degree other than the two ends of \(P_J\) are P sites with an external C, an omitted chord, or a direct line incidence not on P. On every fixed \(J'\) in the interior of J we have shown that their number is \(o(n)\). Letting \(J'\) exhaust the interior of J shows the same throughout \(P_J\). The degree deficit in (1) of site_deficit.md is \(o(n)\), regardless of maximum degree.

Yet the minimum and maximum path lengths in H between the ends of \(P_J\) both equal \(|P_J|+o(n)\) by replacement. Their common leading term is a positive multiple of n. This contradicts (1). Thus there is no mixed pair. Combined with foot_phases.md this excludes the first stationary line under the stated comparisons.
