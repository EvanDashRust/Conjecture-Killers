# Hybrid light prices when the marker ends are together

Let \(G=J-st\) be a genuine rigid opening of a body below the one-defect minimum N. The restored logical J is simple and 3-connected. Let F be a nonempty set of links, and write \(H=G-F\), keeping all vertices. Assume s,t are connected in H. On ordinary edges of H use their true through minima \(d_e\) and some available upper costs \(b_e\ge d_e\) under both requirements below.

* If e belongs to any simple s,t path of H, \(b_e\) is the **true maximum**.
* Each nonbare bridge of H has \(b_e\ge2d_e\). Each bare edge costs one.

On each link assume a true interval \([\ell,2\ell+1]\). In all simple logical circuits with links write h for a common upper bound on the total b-cost of the edges in H. Suppose each link width exceeds \(100h\). Then this configuration is impossible.

## Obtaining both circuit inequalities

Apply [whole-circuit widths](whole_circuit_width.md) after subdividing H edges at their d-costs. This use is for interpolation only. Every simple cycle using links has independent choices at those costs by private physical substitution. A shortest lift in each simple projected circuit is a simple logical cycle after suppressing subdivisions, so the total of the shortest turns is at most h. The theorem supplies strict lower offsets on every circuit using links. In a projected circuit the lift maximizing b-cost has total ordinary cost at most h, as does the shortest d-lift. The link intervals on the two lifts overlap, so their preceding powers coincide. Thus with the notation of [component offsets](component_offsets.md) we have
\[
 r(C\cap F)<d(C\setminus F),\qquad
 2r(D)\ge B(D)+|D|+1,
\]
where C is any simple cycle using links and D a simple projected circuit with B its maximum b-turn cost. No degree claim on the subdivision is used.

## Paying every two-exit block

The weighted dual and parity cover in [weighted turn charge](weighted_turn_charge.md#weighted-cut-comparison) give \(R=\sum r_e\le\Lambda\) from cuts crossing a single link with loads bounded by d, and \(2R\ge B+m+\sum_D x_D>B+m\) with \(m=|F|\). Here \(x_D\) is the twice-normalized even-set cover and \(B=\sum_D x_D B(D)\). The block argument is in G itself, which is 2-connected. Every light bridge pays its b-cost at least once, and every nonbridge block with three or more exits pays \(2\Lambda_K\). These steps need just \(b\ge d\) termwise. An exit of K is a vertex whose light branch after removing the block edges contains a link end, possibly at the vertex itself. Every nontrivial branch contains one by 2-connectivity of G.

Suppose K has exactly two exits i,j. Its interior off them is nonempty and has no exterior neighbor in G besides the exits. At least one of s,t lies in that interior. Otherwise deletion of i,j in J separates it from every other surviving site outside K. If none exists, both s,t are i,j and all links run between them, impossible by simplicity of J with the marker present. Thus K belongs to the component of H containing **both** s,t. Project s,t to their respective attachments in K, retaining a site of K itself. These are distinct because one is a nonexit in K and all nontrivial branches attach at exits. Every K edge lies on a simple path between these attachments by 2-connectivity, and therefore lies on a simple s,t path of H. Consequently **all** K edges use their true maxima.

Restore these K edges in full. The result is a subgraph below N, its terminals i,j both have degree at least two, and its only possible other deficits are at the \(g_K\) marker ends off i,j in K. All nonexit logical stars agree with G. The physical distances and maxima coincide with the corresponding minimum d- and maximum b-turn costs by private substitution. By [site deficit](site_deficit.md),
\[
 B_K\ge 2\Lambda_K+1-\lfloor3g_K/2\rfloor.
\]
Here the turn load between i,j is at least one by the parity cover. Thus the only possible loss is two if both marker ends are interior to one block.

## Final payments

Every retained cut splitting no exits of any nonbridge block can normalize its nonexit sites to the side of its exits without changing any bridge or link crossing. It must cross at least one light bridge. A single such crossing gives an exceptional bridge forming a two-edge cut with the link. In the **logical** graph G, a fixed link has at most one exceptional partner. Indeed a two-edge cut in G separates s,t by 3-edge-connectivity of J, and the symmetric difference of two cuts for the same link would be a two-edge cut not separating them. Thus at most m bridges need the double payment. Their total extra charge is at most m because each nonbare bridge has \(b_e\ge2d_e\), which already pays twice its capacity, and every bare bridge costs one. When the two-unit block loss is present no exceptional bridge exists, since a cut of a link and a bridge cannot split the nonbridge block containing both s,t. As in [component offsets](component_offsets.md#cuts-of-size-two-and-the-marker), this gives \(2\Lambda\le B+m\) for \(m\ge2\), impossible.

For \(m=1\) the same proof gives the contradiction unless the two-unit block loss occurs. In that case \(2R\ge B+2\) and \(2\Lambda\le B+2\). Strictness of the single-link lower inequality gives \(R<\Lambda'\), where \(\Lambda'\) is the minimum d-cost of a light path between the link ends. Equivalently increase that link offset by a sufficiently small positive amount, retaining the lower inequality in non-strict form on the finite circuit list and obtaining \(2R>B+2\). The dual comparison then gives a contradiction again.

For clarity the two edge hypotheses are true maxima on all-light marker routes, and double d-cost on each nonbare bridge. In the weak-slot application the available interval on every nonbare edge makes its true maximum at least twice its minimum.
