# Adjustable projection with arbitrary repetitions at passive contacts

30 December 2026 UTC. This removes the dependence on the total number of bins in the adjustable analogue of [the occupied incidence proof](occupied_power_bins.md). It is useful at a threshold tending arbitrarily slowly to infinity. We use the simple-cycle argument of [point projection](ui_scales.md#large-logarithmic-range) to bound the order of an expanding subsystem before using the method of long parent cycles.

## 1. Uniform saving

Take t disjoint physical path intervals called bins, each of at most B sites, and a simple bipartite graph between two classes of bins I,J. For each edge there is a link consisting of two physical paths of lengths p and \(p+e\), \(1\le p\le B,\ e\in\{1,2\}\), between one site of each of its two bins. Its options have the same endpoints. All contacts on I are distinct. **There is no contact multiplicity bound on J**. The link supports avoid all bins internally and are disjoint across links apart from possible coincidences of the J contacts. Neither option uses a bin edge. If their union with the bins is dyadic-free, the number of edges is
\[
                              O(t B^{1-\delta})                 \tag{1}
\]
for an absolute \(\delta>0\). For definiteness take \(\delta=10^{-9}\). There is no minimum-order condition, and t can be arbitrarily large relative to B.

## 2. Small order after expansion

It suffices to work with large B. Take a common e by losing at most half the links. Multiply all costs, including rail distances, by two if \(e=1\). Now the two choices differ by two. This is only a change of units. A sufficiently large dyadic in these units gives a physical dyadic. Give each incidence its scaled bin coordinate. Retain edges whose shorter price plus the two contact coordinates agrees modulo two with the sum of two independent bits assigned to the endpoint bins. Some assignment retains at least half, and every **simple quotient cycle** on the retained graph has even physical price in the scaled units. Each turn on a bin has parity equal to the sum of its endpoint coordinates. Coincident sites allow a turn of zero. A cycle with j edges realizes all even integers at distance at most j from its center, charging the mean link price and the actual turns.

If the retained graph has positive edge density \(d=|E|/t\), choose a minimum-order subgraph of order n and edge count at least
\[
                         (d/2)\big(2n-n/\log_2(2n)\big).
\]
It exists. This graph has vertex expansion at least \(c/\log^2(2n)\) for a fixed \(c>0\). Indeed for a set of s sites at most half its order, with y external neighbors, assume \(y<s/2\). Both the set plus its neighbors and the complement of the set have smaller order. They cover the edges. With \(f(s)=s/\log_2(2s)\), minimality gives
\[
               2y>f(s+y)+f(n-s)-f(n)\ge c' s/\log^2(2n).
\]
For the last inequality use \(s+y\le3n/4\), bounding the denominator of the first term by \(\log_2(2n)-\log_2(4/3)\), and use \(\log_2(2n)\) for the second.

Put \(L=\log_2(2n)\). Necessarily \(L=O(\log^2(2B))\). Here is the large-order proof, to specify why repeated passive contacts cause no difficulty.
A depth-first search when a third of the vertices have finished has a stack of size \(\Omega(n/L^2)\), by applying expansion to the finished set. In the contrary large-order range take a simple logical path Q of \(q=\lfloor\sqrt n\rfloor\) edges on it. There are at least \(c_1 q/L^2\) path vertices A any two of which can be joined by a path of length \(O(L^3)\) internally outside Q.

For the last assertion remove Q. Repeatedly remove any nonempty set of at most half the remaining sites with fewer than \(c/(4L^2)\) times its size in remaining exterior neighbors. The cumulative set Z removed after Q has original boundary of size at most \(q+1+c|Z|/(4L^2)\). As long as \(|Z|\le n/2\), expansion gives \(|Z|=O(qL^2)\). The next removed set itself has size at most half of n, and by the same comparison its size is \(O((q+1+|Z|)L^2)=o(n)\), so there is no first crossing. The remainder has diameter \(O(L^3)\) by expansion there. Take A to consist of all vertices on Q reaching that remainder within \(C L^3\) steps without another Q visit. If too few, grow from \(Q-A\) in the original graph minus A. Until it hits the remainder its size is at most \(q+1+|Z|\), and at least \(q/2\). It therefore grows by a factor \(1+c/(2L^2)\) or more per step for sufficiently small \(c_1\). It reaches the remainder within the stated time. Trimming the path after its last Q visit gives the contradiction. Join the two approaches via the remainder, trimming any loops.

Use increasing prefix center coordinates on Q as in [adjustable projection](adjustable_projection.md), each link contributing its mean price and the turn at its tail, the first turn zero. Their increments are at most \(6B\), and the span is \(O(Bq)\). For two vertices of A with indices \(i<j\) and \(j-i\ge2\), closing by that short return gives a simple quotient cycle. Its center differs from the coordinate difference by \(O(BL^3)\), including the changed endpoint turns. All bin visits are single visits. Write \(H=C_2 B L^3\) for the error bound. For any dyadic \(P\ge 256BH\), no two A coordinates differ by P within \(P/(256B)\). Otherwise \(j-i\ge P/(12B)\) and the adjustable radius covers P. This argument uses no repetition of any J bin.

Enclose the coordinates in a dyadic interval of length between \(8Bq\) and \(16Bq\). At each parent size \(2P\) with \(P\ge256BH\) subdivide into the least dyadic number of parts at least \(512B\). At most half the children contain A coordinates by pairing children a translate P apart. The children in the last subdivision still have length at least one. After j such levels,
\[
                  c_1 q/L^2\le |A|\le 32 B q\,2^{-j}.
\]
If \(L\ge K\log^2(2B)\) for sufficiently large K there are \(\Omega(L/\log(2B))\) levels, since \(\log q\sim L/2\) and \(\log(BH)=O(\log(2B)+\log L)\). This contradicts the inequality, proving the order bound.

## 3. Short-order case with no passive degree cap

Use the retained subsystem ignoring the scaling of costs from now on. We bound its edge count by
\[
                            O(nB^{1-10^{-8}}\log(2n)).           \tag{2}
\]
Its edge density is at least \(d/2\). With the order bound this proves (1).

First suppose every J bin has degree at most \(4B\). We use [the basic repeated-passive projection](occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts) with no second contacts, using a single representative (the shorter choice) on every link. Its proof applies without the power hypothesis until the odd-part correction. To check this, use size \(4B\), \(z=B^{.00001}\), mass denominator \(4B/z\). The logarithm condition holds because \(\log_2(2n)=O(\log^2(2B))\). For a contrary lower edge count of order \(n(4B/z)z^{.999}\), the expansion, long-parent and sector computations in that proof give the active turns, using distant contacts only at I bins. At J, even the whole parent can use just a point in its individual bin. The end lists, thresholds, sampling and parallel-pair estimates count **incidences**, of which there are at most \(4B\) at any J bin. One chosen physical price per link is sufficient for all these steps.

Specifically the [progression construction](extra_tip_projection.md#4-generating-the-progression-at-y-correcting-it-at-x) in the basic case has an actual chain of \(K=\lceil z^{.120}\rceil\) active labels with ordinary passive visits, and a step W progression with \(W\le W_0=\lceil z^{.014}\rceil\). Use the provisional end lists at the representative prices. The residue modulo the odd part u of W, including these end links, is known independently of the choices in the lists. We can adjust **any one** of at least \(u-1\) internal link occurrences from its representative to its other price, or any subset of them together. Each adds e, coprime to u. Thus a number from zero through \(u-1\) of these changes makes the residue one modulo u. All these link occurrences are distinct, and no interior support overlaps the turning cycles or any other used link. They keep their tips and change the baseline by at most \(2W_0\), negligible in the same window calculation. No extra contacts are introduced.

The remainder of [the simple end graph closure](extra_tip_projection.md#5-simple-closure) uses the corrected residue and the same common price window. All simple cycles counted in the end graph visit any sampled J bin only once. Interior chains are disjoint in their labels and avoid sampled bins apart from the two ends. In a J bin shared by two consecutive selected routes a coincident pair of contacts contributes just the common site. Consequently the dyadic obtained there is physical. This proves (2) without its logarithm for the capped case.

Finally retain J bins of degree at most B as one class. For dyadic classes \(s\le\deg<2s\) above it, starting with \(s=B\), there are at most \(nB/s\) bins by distinctness of active contacts. Independently retain I bins at rate \(B/s\), then discard J bins of residual degree above \(4B\). Conditional on retaining one edge at its I end, expected degree at its J end is at most \(1+2B\), by simplicity of the original bin graph. Each edge of this class survives with probability at least \(B/(4s)\) for large B. Expected bin count is at most \(2nB/s\). Apply the capped estimate and take expectations. Summing the \(O(\log(2n))\) classes gives (2).
