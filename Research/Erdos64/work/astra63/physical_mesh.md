# A power saving for physical cycle gaps through any specified edge

31 December 2026 UTC. This is a written transfer from [the signed test after deleting vertices](apex_tiles.md#8-the-stronger-deletion-result) and the [finite strip partition](quantitative_strip_partition.md). The geometric inputs are replaced by a **physical cut test** and a rank measured along a large crossing matching. No bound on degrees, no logical slots, and no bound on the original terminal width are needed. The exponent here is intentionally conservative.

## 1. Result

Take a finite simple dyadic-free graph G of order \(n\le 2N\), where N is the least order in the one-defect class, infinity permitted. Suppose \(z=O(n^{9/10})\) sites have degree below three. Delete **any** set of \(h=O(n^{4/5})\) vertices. Write F for the remaining graph. All path and cycle lengths count physical unit edges.

Take different connected sites s,t in F and the actual set A of simple s,t lengths. Suppose its excess
\[
           E(A)=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-2a)
                             \le O(n^{9/10}).
\]
For \(\delta=1/1000\), put \(g=\lceil n^{1-\delta/100}\rceil\). For sufficiently large n **every nonshortest s,t path can be strictly shortened by dropping fewer than g of its own undirected edges**. Its minimum length and all gaps between consecutive attainable lengths are therefore \(O(g)\). In fact every path can be moved to a shortest one by these decreasing replacements.

In particular at the actual unrestricted order-minimum, or the one-defect minimum, and for any surviving edge on a cycle, **all successive lengths of cycles through that edge differ by \(O(n^{1-1/100000})\)**. This includes the initial gap from zero. The edge can be prescribed after the vertex deletions. First remove it, adding at most two low sites to the original count. The whole terminal menu in the remaining graph between its ends has excess less than one, since every such price closes with one unit. The comparison \(n\le2N\) follows from [the two-copy test](terminal_comparison.md#exact-reduction).

## 2. Intrinsic distances on both sides of a sparse cut

We use the following consequence of [apex tiles §§7–8](apex_tiles.md#8-the-stronger-deletion-result). On a connected residual pair at distance d after deleting a sites in a graph of order at most n, if b other sites were already low **before** that deletion, the signed excess satisfies
\[
                  E\ \ge\ c d-C\{1+b+((1+a)n^2)^{1/3}\}.        \tag{1}
\]
The constants are absolute, unevaluated. Indeed otherwise use \(E\ge-d\) and a sequence with \(d\to\infty,\ b=o(d),\ (1+a)n^2=o(d^3)\), taking c smaller than the coefficient in that theorem. For zero deletions also use [the signed order bound](true_nested.md#1-a-local-distance-charge-beyond-the-comparison).

Here is the **order qualification** when the graph might have order between N and \(2N\). In the proof with deletions \(a=o(d)\), all uses of order comparison on the individual good tiles and their attached arms are on graphs of order \(o(H^2)=o(d)\), with H the bin length there. The single new apex is included. These are below N since \(d\le n\le2N\). Each fixed-price projection on the a labels also has order below N. Only good bins enter the count, congruence, arm and linear-margin arguments. The common-axis argument across many bins uses actual paths between labels and the small projections, with no comparison on their whole union. Thus the same proof applies with this order qualification. No large-order lift preserving the entire ambient degree bound is assumed.

Let K be an induced connected subgraph in F and let Y be a set of y sites covering the edges from K to its complement. If one genuine s,t path meets K in exactly one nonempty interval of its vertex list, with extreme sites x and w, then
\[
                 d_K(x,w)\ll n^{14/15}+((1+y)n^2)^{1/3}.         \tag{2}
\]
In fact for (1) inside K restore temporarily the original deletion set and all sites of Y outside K, with the true edges from K into them. All original stars except at \(Y\cap K\) are intact. Delete the restored sites for the measurement. The cost is \(O(z+y+1+((1+y+h)n^2)^{1/3})\), bounded as in (2). For each component off K exactly the same reasoning applies since all edges to its exterior in F meet Y. Coincident ends use a trivial path at zero cost.

If there are two outside portions and both lie in one component, use the two crossing edges to close any x,w passage with any connecting passage in that component, giving a simple cycle when \(x\ne w\). This bounds the sum of the two signed excesses by two. Otherwise the two exterior portions when present are in different components. Vary the passages to the terminals in their components and the x,w passage independently. The sum of these excesses less the number of crossing edges is at most \(E(A)\). This also applies to a path starting or ending in K. Equation (1) gives (2) in every case. The only way the external supports are used together is in these disjoint components.

## 3. Shortening links on the tested path

Take a nonshortest P with no strict shortening dropping fewer than g edges. Then \(g\le m=|E(P)|\le n\). Use [the strip partition §§2–8](quantitative_strip_partition.md#2-a-domain-with-an-outside-crossing-for-every-inner-contact) with physical edges, n here in place of its M. We give the replacements explicitly. Use
\[
  N_*=\lceil n^{1-\delta}\rceil,\quad R=100N_*,\quad
  T=\lceil n^{1-.7\delta}\rceil,\qquad
  r=\lceil n^{1-50\delta}\rceil,\quad
  b=\lceil n^{1-4\delta}\rceil,\quad B=\lceil n^{2\delta}\rceil.
\]
A link is a proper P-ear of length at most r strictly shorter than its span. It has span at least g.

Every r-edge interval of P contains a link tip. Otherwise let I be its middle quarter and take the closed ball about I up to a level \(1\le l\le\lceil\sqrt n\rceil\) containing at most \(\sqrt n\) sites **at that level**, by averaging. Any walk of length at most \(r/3\) starting in I, read at successive P visits, moves in P index by at most its length. Indeed it cannot leave the original r-edge interval in that budget, since all passages before and including its first exit cost at least their spans. Rounding I inward is harmless. Thus the ball meets P in one interval, exactly the extension by l at both ends. Its two extreme contacts have intrinsic distance at least \(r/5\) by the same argument (a shorter path preceded by at most l P edges still fits the budget). But its cut is covered by that last level. Apply (2) to get \(O(n^{14/15}+n^{5/6})=o(r)\), impossible.

## 4. Not even one isolated pair

We replace [opposite pair exclusion](opposite_strip_exclusion.md#1-finite-scale-consequence) by the following direct argument. Use the following hypotheses of that test, now in F.

* Let X,Y be disjoint rail intervals on P of length at least \(N_*\), separated by at least two steps in P and each within one of the short bins of the strip proof (combined length below g). Read X forwards and Y backwards. Every proper same-rail return costs at least its rail separation. For two proper rungs with strictly inverted orders between the oriented rails, the sum of their two rail gaps is at most their combined cost. These two tests follow by direct substitution and reversal respectively, or by joining the two same-rail pairs at a meeting point for intersecting rungs. A proper passage misses P internally and uses no P edge.
* Some proper P-ear E whose tips are outside X,Y, replacing its span, gives a simple s,t path containing X and omitting Y. Interchange the names if necessary.
* Apart from \(O(Br)\) exceptional sites in \(X\cup Y\), every departure from the two intervals to P outside them or to the open E, internally outside P and E and starting on an edge outside them, costs at least \(r/3\).

Let \(F_0\) be P together with E. Off \(F_0\) measure distance from the nonexceptional sites of the two intervals, using only paths missing \(F_0\) after departure. Choose \(1\le l\le\lfloor r/10\rfloor\) with \(O(n/r)\) sites at that level. Let K be induced on the two intervals and the off-\(F_0\) sites reached through level l. It may have two components. Its exterior cut is covered by a set Z of \(O(Br+n/r)=O(n^{.952})\) sites. Use the four rail ends, the exceptional sites and the last level. No new open site sees a site of \(F_0\) outside the pair by isolation. A direct edge from an ordinary interior position to such an outside site is excluded too.

If there are fewer than \(n^{.996}\) vertex-disjoint X,Y paths in K, take a vertex separator S of that size by Menger, allowing tips. In \(K-S\) take the union of components meeting \(X-S\) and restore all X sites. Take the **induced** graph L there. It is connected, contains all of X, meets P nowhere else, and misses the open E. In particular no site of Y is in L. Its cut in F is covered by \(Z\cup S\), even where restoring X sites also restores edges between them. The distance in L between the ends of X is its full length by the same-rail test, splitting at visits. But (2) on the original P gives
\[
                     |E(X)|\ll n^{14/15}+n^{2.996/3}=o(N_*).
\]
This is impossible.

Otherwise K is connected. Trim the disjoint paths to proper rungs, including possible direct edges. Keep only ones of length at most \(Q=\lceil n^{.005}\rceil\). By vertex disjointness we lose at most \(n/Q= o(n^{.996})\) paths. Thus there are at least \(n^{.996}/2\) retained rungs. We now use the rank argument of [the clipping proof](opposite_strip_exclusion.md#4-clipping-and-ordering-without-an-ambient-height).

At each rail site use the number of retained tips at or before it on that rail. Any proper rung of length t changes rank by at most \(t+Q+2\). For instance if the X rank exceeds the Y rank by d then at least d retained rungs go from at or before this X site to strictly after the given Y site. Except for a possible tie at X they invert the given rung. Their X tips have to be within \(t+Q\) steps before that site by the inversion test, and are distinct. Exchange X and Y for the other sign. Every same-rail piece changes rank by at most its length, including a single rail edge.

Split any K path between the ends of X at successive rail visits. Each piece costs at least one and changes rank by at most \(Q+3\) times its length. Thus those ends are at distance \(\Omega(n^{.996}/Q)=\Omega(n^{.991})\) in K. But the path with E inserted meets K just in X. By (2), their distance is at most
\[
                         O(n^{14/15}+n^{2.952/3})=O(n^{.984}).
\]
The contradiction excludes even one such isolated pair. This is the step where charging one site for all its incident cut edges is needed.

## 5. Finishing the finite partition

For precision these are all changes to the [finite strip proof](quantitative_strip_partition.md). Its path here is the physical P in F at the stated scales. All order tests are on real paths in F.

1. Use its §2 with the link coverage of §3 above. The coverage is its only use of the original diameter hypothesis. Distinct links interlacing with both small endpoint gaps allow the same reversal, since fewer than g old edges would be lost. The domain of minimal span without a robust crossing is unchanged.
2. Its §3 uses only that test, the intersection bound and the four-jump table. The number of bins is \(k_0=O(n^{.00001})\). The looser rectangle bound \(O(k_0^4)\) suffices. A link between the two bins has span at least g, so the bins are separated by more than two P steps. Use exactly its anchor rule with \(R=100N_*\); richness still means B stellar sources spaced more than \(10r\).
3. In its §4 take the isolated-pair count parameter to be one and \(q=30\). Any run of q small steps with none rich supplies one interior pair of lengths at least \(N_*\), and an actual crossing E leaving one and skipping the other. Include the same \(10r\) enlargements. Apart from \(O(Br)\) stellar and end exceptions on each interval, departures to P outside this pair cost more than r. A departure to the open E costing less than \(r/3\) would extend to a prohibited outside ear by the nearer portion of E of length at most \(r/2\). This gives all of §4 above and is therefore impossible.
4. In its §§5–8 we have \(Br=O(n^{.952})=o(b),\ b=o(N_*),\ R=o(T)\). With \(J_0=1+k_0^4=O(n^{.00004})\) the number of peeled steps is \(O(J_0+m/T)=O(n^{.0007})=o(B)\). Thus the total hub length costs \(O(n^{.9997})=o(g)\). The remaining dropped-edge bills have orders \(O(n^{.9967}+n^{.99934})=o(g)\). These bounds include all mixed changes and all movements inside a hub. The link choices before applying [held-link parity](held_links.md#1-a-closed-tour-of-held-links) use disjoint open interiors by the same \(10r\)-separation argument. The nonidentity selection again gives a strictly shorter path between the original ends. This contradicts the test defining P.

Thus the strict shortening result holds. For the initial gap apply (1) on F itself to get \(d_F(s,t)=O(n^{2.8/3}+n^{.9})=o(g)\). Every subsequent price gap is at most g by the shortening, even if the witnessing path for the upper price is not the longest.

The argument does not exclude a particular power from falling inside one of these gaps. It measures length against total order and can be weak for small circumference. [Finite controls](check_physical_mesh.txt) test the sparse cuts, replacement and ranking implications independently. The analytic estimates and the preceding combinatorial partition remain written inputs.

The two separate proof reviews checked the cuts, degree-loss and order hypotheses, rank displacement, and the changes to the finite geometric proof. One caught a missing original-deletion term in an earlier draft of (2). The \(14/15\) exponent here includes it since \((2+4/5)/3=14/15\). The [earlier strip control](check_quantitative_strip.txt) covers the endpoint assembly. [Vivian 671](https://github.com/EvanDashRust/Conjecture-Killers/blob/66c6bee8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-671.md) explores a distinct route to many oppositely ordered ears at an upper gap endpoint. The proof above uses the original finite partition directly.
