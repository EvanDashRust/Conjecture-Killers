# A persistent ear at every macroscopic position of a gap witness

29 December 2026 UTC. Written consequences of [the signed connected bound](general_signed_distance.md), [physical detour divergence](physical_detour_diverges.md), and the elementary separated-rail count in [the rail split](geodesic_slots.md). The argument does not require the initial path to be longest or the presence of a power-length offer on a fixed aperture. All gaps here are between **consecutive** lengths of genuine simple terminal paths.

## Statement

Let G be a finite simple 2-connected dyadic-free physical graph of order at most the [one-defect minimum](terminal_comparison.md) N. Specify two distinct terminals. Write p for the largest simple terminal length and c for the circumference. Use sequences with \(p\to\infty\), and assume \(z=o(p)\) bivalent sites in G. In particular an ordinary body below N qualifies. Here \(c\le 2p\), by disjoint approaches from the terminals to any cycle and taking its longer arc. All strict finite comparisons are licensed along such a sequence, since it implies \(N=\infty\).

Take consecutive terminal lengths \(a<b\), put \(g=b-a\), and let P be **any** terminal path of length b. A proper P-ear has distinct P tips, its open interior off P, and no P edge. Call one a shortcut if its length is less than its span (the separation of its two P tips). Then

\[
                              b\le 2a+o(p).                       \tag{1}
\]

More generally if \(g\ge\delta p\) for a fixed \(\delta>0\), every fixed positive fraction of P contains tips of shortcuts having length \(o(p)\), in the following strong sense. There is a common \(h=o(p)\) such that every P interval of h edges contains a tip of a shortcut of length at most h. The shortcut must have span at least g plus its length. These one-ear offers need not be simultaneous or disjoint.

The additive error in (1) is relative to the overall maximum p. The result alone gives no uniform gap ratio for gaps ending at \(b=o(p)\), and does not exclude a smaller positive limiting gap relative to p.

## 1. Distances inside a region with boundedly many exits

The following preliminary statements also hold with any normalization tending to infinity in place of p, provided \(c=O(p)\) and \(z=o(p)\) with that normalization.

**A split.** At a vertex x partition its incidences into two nonempty classes. Split x into \(x_1,x_2\), one for each class, with no edge between them. The split graph is simple, connected by 2-connectivity of G, and has at most \(z+2\) deficient sites. Every simple \(x_1,x_2\) path identifies back to a simple cycle of the same length. A cycle in the split graph might use *both* copies, so dyadic-freeness of the entire split graph must be checked before applying a comparison.

We only use such a split for an actual two-contact region R with ends x,y. This means a connected proper subgraph containing an x,y path, with every incidence of each site other than its ends retained, and with an exterior x,y path internally disjoint from R and using no edge of R. Split x according to membership of its edges in R. In the split graph the **other end y separates the two copies**. No simple cycle visits both, so every cycle projects simply and the split graph is dyadic-free. Its terminal maximum is at most c and its terminal minimum is at least the x,y minimum in R. Every terminal length avoids the dyadics by identification. The signed connected bound with any fixed tolerance \(\eta>0\) therefore gives
\[
                    d_R(x,y) \le O(\eta c)+O_\eta(z+1).
\]
Indeed a genuine interval of these lengths cannot have positive excess. Thus \(d_R(x,y)=o(p)\), uniformly even for a very long chain of ordinary pieces. For an arbitrary partition without another separating site the above cycle argument would be invalid.

**A bounded number of lost stars.** Let H be any connected subgraph of G and let at most k of its sites have lost an incidence of G, where k is fixed. If its largest simple u,v passage has length \(O(p)\), then
\[
                             d_H(u,v)=o(p).                       \tag{2}
\]
To see this, mark the k sites and the specified ends. Follow the chain of blocks from u to v in H, including bridges as blocks. A connected component hanging off the chain attaches at just one joint. It contains a marked site off the chain, since otherwise deleting the joint would disconnect G. Consequently there are at most k such joints, which we mark also. The new number of marks on the chain is \(O(k+1)\).

Put aside every block with an internal mark, meaning a mark other than its two successive chain contacts. Such blocks are nonbridges, at most \(O(k+1)\) in number. In each there are at most \(z+O(k+1)=o(p)\) bivalent sites. Every one is an original bivalent, an endpoint, a lost star or a hanging joint. Its maximum passage price between its two contacts is at most the given through maximum, by independent concatenation along the chain. Its minimum is \(o(p)\) by [physical detour divergence](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals), using its equivalent additive form.

Group all other blocks in maximal consecutive runs, breaking also at marked joints. There are \(O(k+1)\) runs. Each whole run keeps every G incidence at all but its two ends, by construction. A single bridge costs one. If a run is all of G, (2) follows directly by 2-connectivity and physical detour divergence. Otherwise an exterior path between its two ends exists. For an omitted edge between its ends use that edge. Any component with vertices outside the run meets both ends, by 2-connectivity and the full internal stars. The two-contact test therefore shows that the minimum across the entire run is \(o(p)\). Concatenating the independently shortest passages proves (2).

## 2. Separating physically distant rails

Here is the needed bounded-scale form. If two disjoint subpaths A,B of P satisfy
\[
                            d_G(A,B)\ge \tau p
\]
for fixed \(\tau>0\), they can be separated from each other by \(O_\tau(1)\) vertices, allowed to lie on A and B. Their lengths have no effect on the bound. The same assertion holds for arbitrary disjoint simple rails, under the same comparison and \(c=O(p)\) hypotheses.

A singleton rail can itself be deleted. Otherwise use the proof of [one gap](geodesic_slots.md#one-gap) in G with threshold \(L=\lfloor\tau p\rfloor\). The rails need not actually be geodesics. They have no mutual edge. A component W of the graph off the rails touching both is ordinary here if it offers a path of length at least \(L/3\) between two distinct sites of a single rail, with its interior in W. Every crossing component is ordinary for large p. Indeed if not, the [two-core construction](geodesic_slots.md#components-where-neither-rail-has-a-long-return) gives an open bridging portion U with exactly two outside neighbors x,y. Each lies within \(L/3\) of its corresponding rail by a path disjoint from the open portion. For a singleton group of contacts one can take the corresponding rail site itself. Thus any x,y path through U has length at least \(L/3\). The subgraph on U and these endpoints using only edges touching U has full interior stars and, by 2-connectivity, an exterior path between its ends. It is proper since the two rails together with their short approaches cannot lie inside U. The two-contact conclusion in Section 1 contradicts this lower bound.

For clarity, if there were unboundedly many disjoint A,B paths, trim them to first and last hits and extract a monotone list by Erdős–Szekeres, reversing a rail if needed. Interpolate rung indices \(1,\ldots,h\) on each rail between the tips of the first and last rungs, extending constantly on the unused ends. Each rung costs at least L. A path linking sites of this ladder and otherwise disjoint from it has index span at most \(K=10+\lceil c/L\rceil\). Otherwise weave along the two rails across the intervening rungs, omitting at most one for the required final rail, and close with this path. This is a simple cycle of length greater than c.

For an index farther than K from the ends, if its component of the graph off the rails also holds another rung, a first connection there to another rung gives two same-rail returns of total length at least \(2L\). One costs at least L. Otherwise use the ordinary return of length at least \(L/3\) in its component. The contacts and the paths used stay in their respective index neighborhoods of radius \(2K\), by the preceding connection bound. In detail any two rungs in this component can be joined by a sequence of first connections, but for the first case one uses **only a first connection from the specified rung**, whose index distance is at most K. In the isolated case approach the only rung from each contact inside the component, with no other ladder hit. A selected segment off the ladder can meet another selected segment only if the corresponding index neighborhoods enlarged by K intersect, again by the connection bound. Thus greedily spacing indices by more than \(8K\) gives disjoint same-rail replacements away from both outer rungs. They install simultaneously on the cycle formed by those outer rungs and the two intervening rail portions. This costs at most c, bounding h in terms of \(c/L\). Vertex Menger proves the stated separation.

## 3. No isolated interval on the original path

Suppose \(g\ge\delta p\). On any proper P-ear of length t and span r we have
\[
                       t\ge r\qquad\text{or}\qquad r-t\ge g,    \tag{3}
\]
by replacing just its P span. Assume there is an interval I of at least \(\epsilon p\) edges with no tip of a shortcut of length at most \(\epsilon p\), for a fixed \(\epsilon>0\). We may decrease \(\epsilon\) and shrink the interval to \(\lfloor\epsilon p\rfloor\) edges. Keep the central half \(I'\) and its own central half J, rounding by at most two sites. For any P site u in \(I'\), every G path from u to a P site v costs at least
\[
                 \min\big\{|u-v|,\ \epsilon p/5\big\}.           \tag{4}
\]
Here and below the difference uses the P coordinates. For a path shorter than the second bound, read its successive P contacts. Every passage from a site still in I costs at least its P span by the hypothesis, so the total motion of the contacts to a first site outside I would be too large. This proves (4).

Apply Section 2 separately to J and each of the at most two P portions exterior to \(I'\), using (4) with a smaller fixed constant. The combined separator Z has bounded size. Choose a subinterval of J missing Z of length \(\Omega(p)\). Keep its connected component of \(G-Z\) and restore all its neighbors in Z, taking the induced graph H on these sites. The only H sites with a possibly lost G incidence are in Z, and every P site in H exterior to \(I'\) lies in Z. Let u,v be the extreme P sites of H **within \(I'\)**. Their separation is \(\Omega(p)\), hence so is their H distance by (4).

Every simple u,v route in H has length \(O(p)\). Split it at visits to P sites exterior to \(I'\), at most \(|Z|\) places. Each resulting segment has its internal P contacts between u and v. If its endpoints enclose \([u,v]\), its length is at most p by substitution for the corresponding part of P. Otherwise its P interval is disjoint from the interior of \([u,v]\), so it closes with that interval to a simple cycle and costs at most c. This includes the first and last segments. A single coincident P edge already costs one. This proves the claimed upper bound by summation. Equation (2) now contradicts the H distance lower bound.

It follows by diagonalization that the shortcut statement holds for some common \(h=o(p)\). More explicitly, if the least integer h for which it holds were at least \(\epsilon p\) infinitely often, the property would fail with \(h=\lfloor\epsilon p/2\rfloor\), supplying the excluded intervals I.

Finally no tip of a shortcut can lie strictly between coordinates a and \(b-a\), since the distance to either path end is then less than g. If (1) fails by a fixed positive multiple of p, such an interval exists and \(g\) itself is at least that multiple of p. The shortcut statement contradicts this. This is a written argument, not a proof-assistant verification.

## 4. A one-sided stretch consequence

The proof from (4) onward does not need the gap assumption. For any simple path P whose endpoint maximum is \(O(p)\), it rules out an interval I of length \(\Omega(p)\) such that for fixed \(K,\epsilon>0\)
\[
             d_G(x,y)\ge \min\{|x-y|/K,\epsilon p\}
                           \quad (x\in I,\ y\in P).
\]
Use the middle half of I, then its middle half, with adjusted constants. For a cycle C of length \(\Omega(c)\), set the normalization to c and open C at one edge e. The endpoint maximum of \(P=C-e\) is at most c, since any longer simple route would close with e. Thus the same test rules out a C arc of length \(\Omega(c)\) with
\(d_G(x,y)\ge d_C(x,y)/K\) for x in the arc and y anywhere on C. Take a shorter part of the arc at positive linear distance along C from the opening. This gives an independent proof of [the bounded-stretch cycle conclusion](cycle_stretch.md). The chord prices and the splitting of long returns in that proof are not needed here.

[Finite controls](check_gap_isolation.py) and [receipt](check_gap_isolation.txt) check the two-contact split and all gap-ear inequalities on labeled 2-connected hosts through five sites, including hosts with dyadics. They also check the interval surgery for all contact orders through eight hits. The asymptotic estimates and the separated-rail argument remain written inputs.
