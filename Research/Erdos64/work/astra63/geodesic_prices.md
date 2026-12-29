# A geodesic price interval controlled by order and maximum

Let G be a connected finite simple dyadic-free graph of order \(v\le N\), where N is the [one-defect minimum](terminal_comparison.md). Use any two distinct terminals. Let d be their distance, p the length of a longest simple path between them, and b the number of sites of degree below three. Put
\[
                   w=v/d,\qquad r=p/d,\qquad H_*=wr=pv/d^2 .
\]
There are absolute \(c,C>0\) such that the true terminal menu has an integer interval \([l,u]\) satisfying
\[
              2l-u\le -c d+C\big(H_*\log_2(2H_*)+b\big).       \tag{1}
\]
The bound is finite and quantitative in form, with the constants and dependencies of [the physical tile estimates](physical_tile_cut.md). The same hypotheses allow arbitrarily large terminal degrees. No completion or raw test on G is required.

Thus for \(b=O(1)\), at bounded order to distance ratio the interval has negative signed cost linear in d as d grows. The same follows for
\[
         v=o(d^{3/2}/\sqrt{\log(2d)}),
         \qquad\text{or for}\qquad
         p=O(d),\quad v=o(d^2/\log(2d)).
\]
Conversely a growing sequence of ordinary bodies whose best signed cost is bounded below by \(-o(d)\) must have
\[
                vp=\Omega(d^3/\log(2d)).
\]
Indeed if \(H_*\ge d\) this is immediate and otherwise the logarithm in (1) is \(O(\log(2d))\). In particular near a fixed maximum-to-distance ratio the order in that case is at least quadratic up to a logarithm. These conclusions for actual through spectra are complementary to the [sublinear sparse connector bound](sublinear_connectors.md).

## Proof

The inputs we use from [the physical calculation](physical_tile_cut.md#longest-physical-cycle) are the following. In any connected physical graph strictly below N with specified distinct ends, write z for the number of sites below degree three, counting also the ends. Write q for the terminal maximum and x for the minimum. For \(q>J_0 z\), with \(J_0\) a sufficiently large absolute constant, there is a unit change and
\[
                            q-2x\ge \xi q
\]
for some absolute \(0<\xi\le1\). The signed-cardinality estimate in the same calculation licenses the [explicit interval loss](route_trim.md#an-explicit-interval-loss) on sums of independent such menus. At cutoff H it yields an interval with total endpoint loss at most \(E(H)=O(H\log(2H))\) from the sum of extrema.

Fix a geodesic from the first terminal to the second and use distances from the first as levels. Each physical edge changes level by at most one. Put \(T=\lceil A w\rceil\) for a sufficiently large absolute A chosen after \(J_0,\xi\). We can assume \(d\ge3(T+1)\), since otherwise \(d=O(w)\) and taking the singleton price d proves (1).

For one residue modulo \(T+1\), use every complete slab of levels
\[
                     j,\ldots,j+T,\qquad 0\le j\le d-T,
\]
starting in that residue. Adjacent complete slabs have one intervening geodesic edge. Within each slab take the component of the induced graph on those levels containing the geodesic section of T steps. These components have disjoint vertex sets. A simple passage in each between its designated ends gives a simultaneous terminal path by keeping the connecting edges and the two end portions of the original geodesic. The latter meet the slabs just at the used endpoints. The through minimum of each component is T by the distance levels, so for the maxima q we have
\[
                               \sum q\le p.                       \tag{2}
\]
All chosen components omit actual geodesic sites and hence have order strictly below N.

Only boundary levels can lose an incidence at a site not already low. Across all \(T+1\) choices of residue each site belongs to at most two boundary levels counted with multiplicity. Hence one residue has
\[
                        \sum z\le b+2v/(T+1).
\]
Use it. Discard slabs with \(T\le J_0 z\) or \(q>H=\lceil ArT\rceil\). Use the original geodesic in discarded slabs. The total geodesic length D outside the remaining slabs satisfies
\[
\begin{aligned}
  D
   &\le 2(T+1)+ (d+1)/(T+1)
              +J_0\big(b+2v/(T+1)\big)+Tp/H \\
   &\le O_A(w)+J_0 b+ (2J_0+3)d/A .
\end{aligned}
\]
The last term of the first inequality is from (2). This use of the simultaneous **prices** avoids paying the order of a slab as its price.

Combining the retained spectra gives a true full interval. Adding the fixed original portions has signed cost at most
\[
             D-\xi\sum_{\rm retained} q+2E(H)
                       \ \le\ -\xi d+(1+\xi)D+2E(H).
\]
An empty retained sum uses the price zero before adding the fixed portions. Choose A large enough to absorb the indicated multiple of \(d/A\). Since \(w\le wr\) and \(H=O_A(wr)\), (1) follows.

## Application to individual long slots

Whenever a series slot itself is connected and has full degrees off its two distinct outer ports, (1) applies directly to it at true order below N. This includes a chain of ordinary bodies with all actual identifications and unit leads. In particular the count of inner bodies is immaterial. Its bare or marked skeleton length may differ from its physical minimum. An estimate of the form
\[
                           v\le R(d+1)
\]
for fixed R therefore implies \(2l-u\le-cd+O_R(1)\). If \(vp\) is unbounded at fixed d, the elementary test alone is not enough.

The [local replay](check_geodesic_prices.py) and [receipt](check_geodesic_prices.txt) check the slab, disjointness and simultaneous passage claims. The analytic dependencies are not formalized here.
