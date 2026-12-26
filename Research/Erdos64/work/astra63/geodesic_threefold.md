# A self-improving detour comparison and the three-contact equality case

Use the hypotheses of [the degree-free geodesic argument](geodesic_dichotomy.md). A finite connected dyadic-free graph G of order at most N sits in a finite simple 3-connected H. Write d and b for the least and greatest simple lengths between two distinct terminals in G. The number of sites of G missing any incidence of H is at most \(C d^{1-\delta}\), for fixed positive C and \(\delta\). Here N is the [one-defect minimum](terminal_comparison.md), possibly infinite. The estimates include the structural and computer-assisted inputs of [geodesic weak pieces](geodesic_weak.md) and [no geodesic localization](no_geodesic_localization.md).

**Written conclusion.** As \(d\to\infty\),
\[
                         b\ge(3-o(1))d.                       \tag{1}
\]
In fact a finite extremal ratio forces a very special three-contact configuration, described below. This is a statement about the asymptotic comparison. It supplies no effective lower bound at a fixed finite order.

Enlarge C to at least ten and decrease \(\delta\) to at most \(1/2\). Let \(\lambda\) be the limit as r increases of the infimum of b/d over this class with \(d\ge r\), taking infinity for an empty class. Assume it is finite. By [marked detour](marked_detour.md) it is at least two. Take a sequence realizing it, \(b=(\lambda+o(1))d\). On **any** subgraph in the same class with distance tending to infinity, the same definition gives a uniform lower bound of \(\lambda-o(1)\) on the ratio, even if the new distances grow much more slowly. A subgraph of the original G retaining all H incidences except at three sites qualifies.

## What the moving threshold gives

Fix any geodesic P. Use [shortening and splitting through separation of escaping scales](geodesic_weak.md#Shortening-disjoint-approaches). These steps use just \(b=O(d)\) in place of the near-two assumption. All costs from this bound acquire at most a constant factor. After subselection the surviving set A is a union of \(o(d)\) intervals with relative (L), so has size \(o(d)\) by [no localization](no_geodesic_localization.md). Thus pairwise disjoint escaping sections cover all but \(o(d)\) of P. The following are the precise data used.

* The nominal scales D grow uniformly and are geometrically spaced. Each section has length at most D and at least \(D^{.97}\) different starts a in the section. There are \(O(dD^{-.08})\) different labels y,z per scale. The physical supports of all records are private off P apart from the labels, which are outside every private interior.
* Each start has a private link of length \(t\le 2D^{1.005}\) to x and a weak piece U at x with labels y,z as in [the physical facts](geodesic_weak.md#Physical-facts-for-a-weak-piece). There is one edge from each label to a distinct site v,w in U. With one lead from x use \(W=G[U]\), u the site at that lead. With two use \(W=G[U]+x\) with the two leads and \(u=x\). This gives a 2-connected W missing H incidences only at u,v,w, circumference \(c\ge c_0D^{1.02}\). All prices within the record are at most polynomial in D. A path between v,w may use u. In particular the graph obtained from W by adding a new two-edge v,w path is dyadic-free by the folded test. (For one lead just delete the pendant x from the fold.)
* For either terminal h of a record, meaning y or z, let p be the **longest** price from a via the private link and W to h. If h is on P this is a proper ear. Write \(f=\operatorname{dist}_G(s,\cdot)\) and also use a as its P index. Then
\[
            p\ge c/2,\qquad p\ge(\lambda-o(1))|a-f(h)|.
\]
Indeed two disjoint approaches from the relevant W sites to a longest cycle give the first. The distance in W between those sites is at least \(|a-f(h)|-t-2\). Apply the definition of \(\lambda\) for \(|a-f(h)|\ge c/(4\lambda)\), using \(t=o(c)\). For smaller offsets use the first bound. All errors are uniform.

## The necessary straddling record

For each fixed \(0<\sigma<1/2\) there must be a record with both labels on P, say \(y<a<z\), for which
\[
           p_y<(\lambda+\sigma)(a-y),\qquad
           p_z<(\lambda+\sigma)(z-a).                        \tag{2}
\]
We prove this by assuming every such record has at least one rich ear, meaning a price at least \(\lambda+\sigma\) times its span. The constants in the proof may depend on \(\lambda,\sigma\). The proof actually permits dropping any collection of sections of total length \(o(d)\) at the outset.

First consider records with both labels on P. Assign a rich ear whenever possible. Otherwise, in one of the two orientations, \(a<z<y\). Set \(R=y-a\). We have \(z-a\ge R/(4\lambda)\). Indeed if \(R<c/(4\lambda)\) the far ear is rich. Otherwise \(t=o(R)\), a cycle through u,v has both arcs of length at least \(R-t-2\), and the near ear has price at least \(R-o(R)\). A smaller near span would therefore give a rich ear. Assign the far ear in this ordinary case. Also there is a proper y,z passage avoiding x of length at least \((y-a)+(z-a)-O(t+1)\), by the two-fan from a site adjacent to x in [the physical facts](geodesic_weak.md#Physical-facts-for-a-weak-piece).

Put \(\eta=1/(1000(1+\lambda)^2)\). Discard every section with an assigned span \(\le D^{1.01}\), of total length \(o(d)\) by [the short-section argument](geodesic_weak.md#Paying-whole-escaping-sections). This uses the ratio \(D^{1.02}/D^{1.01}\to\infty\) and simultaneous disjoint ear substitutions. For ordinary assignments group by nominal D, y, side and a geometric R bin of ratio \(1+\eta\), reserving the two innermost in each class for partner use alone. The omitted starts number \(O_\lambda(dD^{-.08}\log(2D))\) per scale. Every remaining ordinary start has two possible inward partners within \(\eta R\), each with price to y at least \((\lambda/(1+\eta)-o(1))R\).

On the union V of assigned intervals take a minimum-cardinality closed interval subcover in each component. Denote the successive overlaps by \(o_i\) and the selected spans by \(l_i\). The chain in [augmenting an interval chain](geodesic_weak.md#Augmenting-an-arbitrary-interval-chain) gives the baseline
\[
      \lambda |V|+(\lambda+1)\sum o_i
                         +\sigma\sum_{\rm rich}l_i-o(d).
\]
Only consecutive selected intervals meet. Each ordinary interval with an adjacent overlap at least \(\eta R\) can charge that overlap, at most twice in total per overlap. Otherwise replace the operation between the two adjacent joins e,f as in the three cases there. In the interval orientation \(e\le a+\eta R<z\) and \(f\ge y-\eta R\). The inward partner \(a'\ne e\) satisfies \(a'<z\). If \(z<f\), the two ears \(a,z\) and \(a',y\) contribute at least
\[
           (1/4+\lambda/(1+\eta)-o(1))R .
\]
If \(z\ge f\), the partner ear and the proper y,z passage contribute at least \((1+\lambda/(1+\eta)-o(1))R\). These improve the certified baseline for that operation by at least \(R/6\), even charging both adjacent reversed segments. They use only its interval on P. The connectors and partner privacy are exactly those of the cited three cases. Take a nonconsecutive family with at least half the eligible weight. Thus for a fixed \(0<\xi<1\) each component earns \((\lambda+\xi)\) times its length up to uniformly vanishing relative error. The estimates hold on any subcollection of whole components.

Call a remaining section covered if it meets a component of V of length at least \(D^{1.01}\). All but \(o(d)\) of the covered length lies in V by the two-end protrusion bound. In the uncovered sections use records with at least one label h off P. Put
\[
                  R_i=\max(c_i/(4\lambda), |a_i-f(h)|).
\]
These prices to h are at least \((\lambda-o(1))R_i\). Group by D, h, bins of radius ratio \(1+\eta\), and spatial bins of width \(\eta\) times the lower bin radius relative to \(f(h)\). Discard singletons. This and the ordinary partner discard lose whole uncovered sections of combined length at most
\[
                 \sum_D O_\lambda(dD^{-.08}\log(2D)D^{.03})=o(d)
\]
when no start remains. Pair every remaining start with one other in its bin as a candidate, then select by decreasing radius forbidding closed interval overlap or repeated hubs. Put T equal to the sum of selected radii. Each selected return uses two private arms to h, with total price at least \((2\lambda-2\lambda\eta-o(1))R_i\), on a span at most \(\eta R_i\). The intervals concatenate so \(T=O(d)\).

Exactly as in [the whole-section payment](geodesic_weak.md#Paying-whole-escaping-sections), each selection of radius R accounts for sections in an interval of length \((2+4\eta+o(1))R\). Same-hub blockers are within R of the center f(h), and overlapping candidates are within \(2\eta R\) of the chosen start. Section sizes are uniformly negligible on this scale. Drop components of V meeting selected intervals. These cost at most \((\eta+o(1))T\) since the endpoint sections are uncovered and \(D^{1.01}=o(R)\).

Install all remaining components and selected returns, keeping P elsewhere. All off-P supports are private and selected off-P hubs distinct. Thus
\[
\begin{split}
 d-|V|&\le (2+4\eta)T+o(d),\\
 b&\ge d+(\lambda-1+\xi)|V|+(2\lambda-4\lambda\eta)T-o(d)\\
   &\ge \lambda d+\xi|V|+T-o(d).
\end{split}
\]
The middle estimate charges the dropped V length and the replaced base at the returns. This contradicts extremality since \(|V|+T=\Omega(d)\). This proves (2).

## Reading the equality case inside W

Choose (2) with \(\sigma\downarrow0\) diagonally, and put \(L=z-y\). Each span is at least \(c/(2(\lambda+1))\), so \(t=o(L)\). Write \(d_{ij},b_{ij}\) for physical extrema in W. Geodesicity and the bound on the two prices give
\[
 d_{uv}=a-y+o(L),\quad d_{uw}=z-a+o(L),\quad
 d_{vw}=L+o(L),\quad b_{uv}+b_{uw}=(\lambda+o(1))L .
\]
Indeed the two smaller distances have their respective lower bounds minus \(t+2\), then use the defining lower bound on each maximum. The third distance lies between \(L-2\) and their sum. Also
\[
 b_{vw}=(\lambda+o(1))L,\qquad
    2L-O(1)\le |C|\le(\lambda-1+o(1))L                         \tag{3}
\]
for **every simple cycle C through v,w**. For the first equality, approach any v,w path from u up to first hit. Its two directions give \(b_{uv}+b_{uw}\) at least the path length plus twice the approach cost. Use the defining lower bound for the reverse. For the cycle inequality, every component of \(W-\{v,w\}\) contains u, as any other one consists of U sites behind at most v,w in H. A cycle through v,w exists by 2-connectivity. Each arc has length at least \(L-2\), so approach it from u avoiding v,w up to an internal first hit. Use the two ways from the hit through one contact to the other, as separate paths. Their lengths sum to at least \(|C|+L-2\) plus twice the approach length. This proves (3), forcing \(\lambda\ge3\).

In particular \(b_{uv},b_{uw}\ge L-2\) from the circumference bound, so both smaller distances are at least \((1/\lambda-o(1))L\). All three pairs individually approach the same extremal ratio. The residual case requires the entire gap of at least \(L-o(L)\) between the longest v,w path and the longest cycle through v,w, while the extra two-edge v,w return still opens no dyadic. Neither two independent longest arms nor a pair of meeting paths gives the missing simple cycle.
