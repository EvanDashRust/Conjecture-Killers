# Pass 777 — A second-layer volume bill around near-bottom longest cycles

1 January 2027 UTC. **Open.** Pass 776 bounded the internal chords of an actual cycle in a band-avoiding triangle quotient. We now charge *short exterior returns*, not just chords, and obtain a second-neighborhood volume theorem. This improves the conditional circumference-versus-order relation for longest cycles near the bottom of an allowed band. No graph census or assumption about how the exterior components are attached is needed.

## 1. Shifted line sets for real ears of length two, three or four

Let \(s\in\{4,6,8\}\). Suppose an integer set \(T\) has every nonzero pairwise difference plus \(s\) outside all dyadic bands \([2D/3,D]\). With \(W=\operatorname{diam}T+s\), we claim
\[
                         |T|\le128 W^{17/40}.
\]
For \(W\le4096\), the trivial integer bound \(|T|\le W\) suffices since \(4096^{23/40}<128\). For larger width, nonsingletons have \(P<W<4P/3\) for a dyadic \(P\ge4096\).

Repeat the actual cluster construction from [Pass 771](Pass-771.md), retaining the new additive shift. Translate extremes to \(0,R=W-s\). A left point satisfies \(R-x+s>P\), a right point \(x+s>P\), and any remaining point is middle. The extreme clusters are disjoint and nonempty. Every left-right difference plus \(s\) exceeds \(2P/3\), so it exceeds \(P\). Thus the sum of their diameters is less than \(W-P<P/3\). For a middle point the two extreme gaps plus \(s\) sum to \(R+2s>P+s\), with both below \(2P/3\), and neither may lie in \([P/3,P/2]\). Hence both exceed \(P/2\). Every left-middle or middle-right difference plus \(s\) is in \((P/3,2P/3)\) by the cluster definitions and therefore in \((P/2,2P/3)\). Each corresponding sum of cluster diameters is less than \(P/6\).

Let the child widths \(W_i\) include the shift \(s\), and put \(\alpha=17/40\). With two clusters,
\[
 \sum W_i^\alpha\le2^{1-\alpha}(P/3+2s)^\alpha<P^\alpha.
\]
With three, \(T_0=\sum W_i\), \(B=P/6+2s\). The two actual intercluster gaps exceed \(P/2-s\), so \(W>P+T_0-4s\). The Cauchy-Schwarz bound \(\sum\sqrt{W_i}\le\sqrt{5B}\) and the concavity bounds from Pass 771 give
\[
 \frac{\sum W_i^\alpha}{W^\alpha}\le
 3^{1-\alpha}\left(\frac{5P+60s}{23P-12s}\right)^\alpha<1 .
\]
Indeed the first concavity bound \(3^{1-\alpha}T_0^\alpha/(P+T_0-4s)^\alpha\) increases and the second \(3^{1-2\alpha}(5B)^\alpha/(P+T_0-4s)^\alpha\) decreases; evaluate at their crossing \(T_0=5B/3\). The exact inequalities at \(P=4096\) are checked for every shift; their ratios improve as \(P\) increases. Induction on the strictly smaller diameters proves the claim. This is a bounded-*shift* theorem at arbitrary width, not a high-scale approximation.

## 2. Real short ears on a longest cycle

Let Q be a simple cubic graph avoiding the bands above (in particular the quotient of a dyadic-free full physical triangle inflation). Fix an actual longest cycle \(C\), of allowed length \(L=P+\Delta\), \(0<\Delta<P/3\), \(P\ge32\). An ear has two distinct endpoints on \(C\), all its interior vertices outside \(C\), and actual length \(\ell\in\{2,3,4\}\). Consider any family of mutually vertex-disjoint such ears, including disjoint endpoints. Let \(d\) be the shorter arc distance between its endpoints.

Longestness gives \(\ell\le d\) because the longer arc plus the ear is itself a simple cycle of length \(L-d+\ell\). Equality is impossible: the shorter arc plus the ear would be a cycle of length \(2\ell\in\{4,6,8\}\), forbidden in Q. Write \(t=d-\ell\ge1\). Since \(L-t>L/2>P/2\) is an allowed cycle length, either \(t<\Delta\) (near ear) or \(t>L-2P/3\) (far ear).

**Near-ear cost.** For every near ear choose its shorter actual arc. Any vertex-disjoint subfamily of arcs has total savings less than \(\Delta\). Otherwise select a first partial sum reaching \(\Delta\): each summand is below \(\Delta\), so the sum is below \(2\Delta\). Replacing those arcs by the real disjoint ears gives a simple cycle of length in \((P-\Delta,P]\subset(2P/3,P]\), forbidden. Greedily select a longest remaining arc and discard all arcs intersecting it, until none remain. If its span is \(d\), all discarded arcs have both endpoints in the extended cyclic interval of at most \(3d+1\) vertices. Endpoints are distinct across the ear family. Thus the discarded group, including the selected ear, has at most \(\lfloor(3d+1)/2\rfloor\le8(d-\ell)=8t\) ears, since \(\ell\le4,t\ge1\). The selected arcs are disjoint, so the whole near family has size at most \(8\Delta\).

**Far-ear cost.** For a far ear \(d>L-2P/3>L/3\). As in [Pass 776](Pass-776.md), a random rotated partition of \(C\) into two contiguous halves separates its endpoints with probability \(2d/L>1/2\). For each fixed length \(\ell\), choose a split retaining at least half the far ears of that length. Order retained port pairs by their first coordinate. Along an increasing or decreasing subsequence of second coordinates, put \(z=x\pm y\). Any two such ears, with the two within-half arcs, form a real simple cycle whose length is the positive difference of their \(z\)'s plus \(2\ell\). The ears have disjoint interiors outside C, so no intersection is concealed by these coordinates. Section 1 applies with \(s=2\ell\). Its width is at most \(L-2+2\ell\le L+6\le2P\). The increasing/decreasing product inequality then gives at most \(128^2(2P)^{17/20}\) retained ears. Restoring the retention factor gives at most \(65536P^{17/20}\) ears of each length. Summing three lengths,
\[
 \boxed{\#\text{vertex-disjoint short ears}\le 8\Delta+196608P^{17/20}.} \tag{1}
\]
Both bounds hold simultaneously for a single family, irrespective of the rest of the graph.

## 3. Actual exterior halos and a second-neighborhood order bound

Let \(h\) be the number of cycle vertices whose third incidence leaves C. By Pass 776, its two chord bounds give
\[
 h\ge L-\tfrac72\Delta-\tfrac{144}{25}P^{21/25}.
\]
Choose a maximal mutually vertex-disjoint family of all ears of lengths 2,3,4, and write \(m\) for its size. For each leaving port \(p\in C\) let \(x_p\notin C\) be its true neighbor and define its exterior halo
\[
             A_p=\{x_p\}\cup N_{Q-V(C)}(x_p).
\]
This is contained in the distance-two neighborhood of C, outside C. Discard all ports whose halo contains any interior vertex of a selected ear. A single exterior vertex \(z\) can belong to at most six such halos: if it has \(c\) cycle neighbors, those account for at most \(c\) ports via \(x_p=z\); its other at most \(3-c\) neighbors each have at most two cycle neighbors and account for at most \(2(3-c)\) additional ports. Hence at most \(18m\) ports are discarded, since every ear contains at most three exterior interior vertices.

The remaining halos are pairwise disjoint. If two intersect, their exterior neighbors are equal, adjacent or have a common exterior neighbor, making a real length 2,3 or4 ear between the two distinct ports. Its interior lies wholly in their halos and avoids every selected interior. Its endpoints are unused too, since the halo of each selected endpoint contained its selected ear's first exterior vertex and was discarded. This contradicts maximality. Moreover each remaining \(x_p\) has exactly one neighbor on C: another would have an identical halo and would either remain (contradiction) or have been discarded for the identical reason. By cubicity each remaining halo therefore contains exactly three distinct exterior vertices.

Combining the halo count, section 2 and Pass 776,
\[
\begin{aligned}
|N_Q^2[C]|&\ge L+3(h-18m)\\
 &\ge 4L-\tfrac{885}{2}\Delta
      -\tfrac{432}{25}P^{21/25}-10616832P^{17/20}. \tag{2}
\end{aligned}
\]
Here \(N_Q^2[C]\) is the closed distance-two neighborhood of the entire cycle. Even if the arithmetic right side is small, the inequality is valid; the trivial bound \(L\) may be stronger. It charges actual distinct exterior vertices, not walks or boundary incidences counted repeatedly.

**Consequences.** Along an unbounded family whose longest cycles satisfy \(\Delta=o(P)\), at least \((4-o(1))L\) quotient vertices must lie within distance two of the cycle. In particular \(|V(Q)|\ge(4-o(1))L\), not merely \(L+o(L)\). Explicitly if \(\Delta\le P/1024\) and \(P\ge2^{192}\), the three loss terms in (2) together are below \(P/2\): their ratios to P are at most \(885/2048\), \(1/1024\), and \(1/32\). Thus \(|N_Q^2[C]|>\tfrac72 L\) in that near-bottom range. The corresponding full physical triangle inflation has at least three times this many physical vertices; the quotient neighborhood lifts into the distance-five physical neighborhood of its cycle triangles.

For any allowed C not known to be longest, the same proof gives a dichotomy: either C admits a genuinely longer cycle via an exterior ear, or it pays this volume bill, provided all its length-2,3,4 ears satisfy \(\ell\le d\). This does not assert that all longest cycles lie near the bottom of their band; the bound is genuinely useful in that regime, and the cost constants are conservative. It is a geometric growth theorem around a cycle (not a radial expansion theorem for all BFS balls), with no global absolute vertex ceiling or new universal radius floor. The next obstruction is neutral longer ears: e.g. \(\ell=d=5\) would make length 10, which is allowed, so we cannot simply extend this accounting to larger halo radii by assuming every return saves a positive amount.

[Controls](check_pass_777.js) and [receipt](check_pass_777.txt) verify exact arithmetic for the shifted induction, 37,397 admissible bounded-ear span cases, and the explicit scale threshold. The proof and distinctions remain subject to independent review; not an end-to-end Lean theorem. Native Dot compute only. 
