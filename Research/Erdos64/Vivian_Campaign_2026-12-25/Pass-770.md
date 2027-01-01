# Pass 770 — Arbitrary parallel contacts in large near-bottom cell bands

1 January 2027 UTC. **Open.** [Pass 769](Pass-769.md) proved uniform growth for arbitrarily large same-band triangle cells when their intercell graph is simple, and charged extra parallel contacts explicitly. Here the parallel exception is removed on a new infinite palette: cell lengths in the lower one percent of any allowed dyadic band with base power P≥256. There are no assumptions on the actual port distances, parallel multiplicities, or exterior degrees. We prove fixed one-step expansion at least \(1+1/750\) in these tiled regions.

## 1. Retain the actual model

Use the true order-minimum, actual induced triangle-region hypotheses and induced physical degree≤3 from Pass 769. Let Q be the simple triangle contact graph; its forbidden integer cycle-length bands are \([2D/3,D]\) for powers D. The cells are disjoint induced Q cycles tiling the whole region U, with
\[
                    P<L_i\le (101/100)P,\qquad P\ge256
\]
one common dyadic P. There are k cells, \(u=3\sum_i L_i\) physical U-sites, e actual intercell contacts, s=|S| exterior vertex labels, and p_i intercell ports at cell i, so \(\sum_i p_i=2e\). Contacts between the same two cell labels may be parallel, though Q is simple and all ports on a cell are distinct.

Choose independent uniform cyclic port intervals of length \(D_L+1\), \(D_L=\lfloor(3L-1)/7\rfloor\), at each cell and retain every actual contact whose two ports were selected. As previously, \(D_L+1=\lceil3L/7\rceil\), so each actual contact, including parallel copies, survives with probability at least 9/49. Every pair of selected contacts at each cell has compatible shorter cyclic distance at most \(D_L\).

## 2. An analytic cap on retained parallel multiplicity

Let two retained contacts join the same L- and M-cells. Write d,e' for their shorter cyclic port distances in the two cells. Both are positive, because each free port has at most one intercell incidence. Their actual simple two-cell Q-cycle spectrum includes the short-short and long-long realizations
\[
 A=2+d+e',\qquad C=2+L+M-d-e'.
\]
The two cells are disjoint and their contacts use distinct ports; both are genuine physical cycles regardless of any additional parallel copies.

Because the ports were selected from compatible intervals,
\[
 A\le2+\frac{3(L+M)}7\le2+\frac{6.06P}7<P.
\]
The strict inequality holds for P≥256. A cannot lie in \([2P/3,P]\), so \(A<2P/3\). On the other hand
\[
 C=L+M+4-A>2P+4-2P/3>4P/3,\qquad
 C\le L+M\le2.02P<8P/3 .
\]
Since the forbidden band at the next power is \([4P/3,2P]\), this forces \(C>2P\), which gives the exact necessary distance constraint
\[
                           d+e'<L+M-2P+2\le P/50+2.        \tag{1}
\]

Every selected interval has cyclic length less than half its cell circumference; hence distances between its ports are just the ordinary coordinate differences within the interval (including intervals wrapping around the original cyclic numbering). Suppose there are m retained parallel copies. Their L-port coordinates are all distinct, as are their M-port coordinates. Taking the contacts with extremal L-port coordinates yields \(d\ge m-1\) and \(e'\ge1\), so by (1), \(m<P/50+2\) if m≥2. The same conservative cap holds for m=1. Thus, **without a bound on actual original parallel multiplicity**, the entire retained multigraph has at most
\[
                             B=P/50+2
\]
copies per label pair. This is a real bound on the retained contacts, not an assumption that incompatibility alone removes all parallels.

## 3. Contact and exterior-port bill

From the retained multigraph choose one representative contact per distinct label pair. The resulting simple graph has compatible ports at every cell. By Pass 769's all-common-band spectral argument it has no cycle of four or more distinct cells, so its edge count is at most \(3(k-1)/2\). Reinstating the at-most-B parallel multiplicity gives an upper bound \(3B(k-1)/2\) on the number of contacts in the retained multigraph. Taking expectations against the original e actual contacts yields
\[
               e\le\frac{49B}{6}(k-1),\qquad
               \sum_i p_i\le\frac{49B}{3}(k-1).              \tag{2}
\]
Every original contact, not just a fixed choice of representatives, was sampled. This is the reason the parallel cost can be incorporated directly.

At each canonical free port not used by an intercell incidence, choose one actual exterior incidence. Apart from the possible single genuine defect these incidences exist by full ambient stars. Denote the selected port count of cell i by \(h_i\); then \(\sum h_i\ge\sum L_i-\sum p_i-1\). The disjoint power-8 arc-packing proof of Pass 769 works unchanged: in each cell the distance-two graph of selected ports has at least \((h_i-L_i/2)_+\) available three-triangle arcs. A maximal arc packing retains at least one fifth of these, because any such arc intersects at most five possible arcs including itself. Each retained arc supplies an actual proper length-eight path between distinct outside labels; selected physical interiors are pairwise disjoint. Simple dyadic-free equal-price projection to the exterior labels gives at most \(2s\) such paths at the true order minimum.

Combining the resulting \(10s\ge\sum (h_i-L_i/2)_+\) with (2),
\[
\begin{aligned}
10s&\ge\tfrac12\sum_iL_i-\frac{49B}{3}(k-1)-1\\
   &\ge \left[\tfrac12-\frac{49}{3}\left(\tfrac1{50}+\tfrac2P\right)\right]\sum_iL_i .
\end{aligned}
\]
We used \(k\le\sum L_i/P\) and discarded the positive end constant \(49B/3-1\). At P≥256 the bracket is at least
\[
 \tfrac12-\frac{49}{3}\left(\tfrac1{50}+\tfrac1{128}\right)
                  =0.045729\ldots >1/25.
\]
Since \(u=3\sum_iL_i\), the promised uniform structural expansion follows:
\[
                    \boxed{|N_H[U]|\ge (1+1/750)|U|.}
\]
This holds for all the described large near-bottom bands, with arbitrary real contact patterns including parallels. If a ball is almost but not completely covered by these cells, apply the inequality to its actual induced tiled subset and count untiled sites in its exterior boundary as usual.

The same reasoning works with any fixed fraction \(\eta>0\) satisfying the displayed strict inequalities: take \(L_i\le(1+\eta)P\), retained pair bound \(B=2\eta P+2\), and coefficient \(\frac1{30}[\frac12-\frac{49}{3}(2\eta+2/P)]\) whenever positive and the short-short bound remains below P. Thus the asymptotically permissible width is up to any fraction strictly below \(3/196\), without a finite cycle-type census.

[Control source](check_pass_770.js), [receipt](check_pass_770.txt): 70,000 exact two-cell spectra over dyadic bases 256 through 16384, checking the compatible parallel diameter necessity and the uniform numerical coefficient. These supplement the analytic two-cycle and expectation proof. The unrestricted problem remains open; the rest of the allowed band, interband mixing and arbitrary dense balls still need structural transfer. No new universal radius floor, no user Codex work.
