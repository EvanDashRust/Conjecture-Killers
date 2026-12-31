# A polynomial saving for all strict two-edge nesting, including within a class

31 December 2026 UTC. This combines [the polynomial estimate for class changes](polynomial_nested_depth.md) with the facing caps of [Vivian 669 §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/a1d022c8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-669.md). Charge the **whole signed menu of each cap** in its own physical shell. Keep its positive distance term too. In review of the cap calculation the packing agent pointed out that the very same test applies to each of the one or two **entire** corridors of the unchanged class. This eliminates the need for an interval seed and gives a square-root cost up to a logarithm for such a run. All footprints have bounded multiplicity over any one nested hierarchy.

## 1. Statement

Use a finite minimum H in the one-defect class, of order N, simple and dyadic-free, minimizing order and then edges. Choose its possible bivalent site as root, otherwise any root. Use genuine physical induced connected shores avoiding the root, each with exactly two cut edges. For **any**
\[
                      S_0\supsetneq S_1\supsetneq\cdots
                                     \supsetneq S_l
\]
of such shores, with h the number of transitions changing physical series class,
\[
              l\ll\sqrt{(h+1)N\log(2+N)}
                \ll N^{1-\delta} .                              \tag{1}
\]
All inclusions count, even those with one persistent port. The last inequality uses the class-change bound \(h=O(N^{1-\eta})\) with its absolute, unevaluated exponent. Any fixed \(0<\delta<\eta/2\) works after decreasing \(\eta\) below one. No degree bound is imposed.

In particular the number k of **edges** in any physical series class obeys
\[
                              k\ll\sqrt{N\log(2+N)}.             \tag{2}
\]
Two distinct edges are in the same class if deleting both disconnects H. This is an equivalence relation by the full-cycle test in [Vivian 664 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/0108b4ba/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-664.md). A chain of original shores need not follow a sequence of canonical single slots. We use the refinement for changes only at the end of the proof.

## 2. A physical estimate with few exposed sites

For an integer menu A use \(E(A)=\max_{[a,b]\subseteq A}(b-2a)\), taking full integer intervals. In any connected simple dyadic-free graph of order \(w<N\) with at most four vertices below degree three, let A be the path menu of any two distinct sites, \(d=\min A\). For absolute \(c,C>0\)
\[
                        E(A)\ge c d-C\sqrt{w\log(2+w)}.          \tag{3}
\]
This is [signed escape](signed_escape_without_width.md#1-results) in its **physical order** form. Take c sufficiently small from that result. If \(E\le c d\), with width u put \(R=1+\lceil\log_2(1+u/d)\rceil\). Either \(d=O(4+R)=O(\log(2+w))\) or the disjoint paths there give \(w\gg d^2/R\). Since \(E\ge-d\) by the shortest singleton, this proves (3). At coincident terminals the trivial path needs no charge.

Consequently suppose t disjoint such subgraphs of total order w give independent terminal passages on a single genuine cycle with b additional fixed physical edges. If every choice gives a simple cycle, then
\[
              b+\sum d_i\ll b+\sqrt{tw\log(2+w)}.              \tag{4}
\]
Indeed take one best interval per subgraph, sum and translate by b. Since the whole interval consists of cycle lengths, the lower endpoint is at least three and the signed excess must be strictly negative. Apply (3) and Cauchy–Schwarz. A fixed edge can be shared by two **descriptions** only if it is paid for just once in b and traversed just once. We explicitly check the persistent-edge case below.

## 3. Charging one maximal class run

Take a maximal run \(S_i,\ldots,S_j\) of one class, with \(i<j\). Use four regions at most.

* On the outside take \(H-S_i\) if \(i=0\), otherwise the single preceding shell \(S_{i-1}-S_i\). In this region link the **outside** tips of the two edges entering \(S_i\).
* On the inside take \(S_j\) if \(j=l\), otherwise just the next shell \(S_j-S_{j+1}\). Here link the **inward** tips of the boundary of \(S_j\).
* Between them take the one or two components of \(S_i-S_j\), linking in each its incoming and outgoing sites, as justified next.

Use the actual induced graphs in all these regions. Each has order strictly below N. H is 2-connected and bridgeless by [terminal comparison](terminal_comparison.md#exact-reduction), so both sides of any two-edge cut are connected. When the outer region is an entire complement it has at most three low sites including the possible root. Its two outside tips may coincide, giving a trivial passage. In fact they can coincide only on a singleton side, by 2-connectivity. The entire inner region when used has at most two low sites.

For either neighboring shell \(A-B\) with a class change, the two cut pairs are disjoint and there is an outer-port bypass by [Vivian 667 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/c80c9fa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-667.md). The tips needed in this shell really lie in it, since any edge straight from outside A to B would belong to both cuts. The shell is connected. Every component reaches outside A in the connected complement of B, while the bypass joins the two outer contacts. It has at most four low sites from the two cuts. Thus **all** paths between its specified tips are available in (3), with no need to hold any other linkage on this shell.

For the middle use the same-class case of Vivian 667 directly on \(S_i,S_j\).

* If their boundary pairs have no common edge, there is no bypass in \(S_i-S_j\). Each of its components reaches both the inner and the exterior by connectivity of \(S_i\) and of the complement of \(S_j\). There are exactly two components since the two outer ports are separated, with two incidences per component, one at each boundary.
* If they share one edge it leads straight from outside \(S_i\) into \(S_j\). The one other edge on each cut attaches to a single connected middle component, by the same two connectivity facts. The shared edge itself is one whole connecting track.
* Sharing both edges is impossible since strict nesting would then leave a nonempty part with no edge to either side.

Every middle component therefore has at most two low sites. Distinct tips are forced there by 2-connectivity and the exclusion of a singleton bivalent outside the root.

The selected regions are vertex-disjoint. Use exactly the union of the two cut pairs as connecting edges, so \(b=4\) or 3. For **every** simultaneous choice of these single passages we get one simple cycle through both cut pairs. Read the two tracks between the outer and inner regions, closed by the single passage in each of those regions. The trivial outer passage if present is a single joining vertex. In the common-edge case that edge goes directly between the regions and is never traversed twice.

This cycle visits every nonempty intermediate shell \(S_a-S_{a+1}\), \(i\le a<j\). Indeed it crosses every intervening cut, since it visits both the exterior of \(S_i\) and the interior \(S_j\). It must use both edges in each pair. If it missed such a shell then its two consecutive cut pairs would coincide, already excluded. Thus the cycle has at least \(j-i\) vertices. Apply this to the shortest of the constructed cycles and use (4). Writing w for the total order of these regions gives
\[
                            j-i\ll\sqrt{w\log(2+w)} .            \tag{5}
\]

## 4. Summing without repeated payment

A shell of an unchanged class is used once in a middle. A class-changing shell may be used by either of its two neighboring runs, hence at most twice. The initial exterior and final innermost region are each used at most once. Consequently the w in (5) sum to at most \(2N\). There are at most \(h+1\) runs, so
\[
                   l-h\ll\sqrt{(h+1)N\log(2+N)} .
\]
Use \(h\le N\) then [the class-change estimate](polynomial_nested_depth.md#1-claims) on the original chain to get (1).

In fact **every edge f lies on an actual cycle of length \(O(\sqrt{N\log(2+N)})\)**. Here is a strict-order check to avoid applying (3) directly at order N. Write \(f=uv\) with u of degree at most three, possible by edge minimality, including at the defect. Take any other neighbor x of u. The graph \(H-u\) is connected and strictly smaller, with at most four low sites. Every x,v passage there closes via \(vu,ux\). Thus (3) with these two fixed edges gives the stated bound for a cycle using f, even with the prescribed second incidence at u. This implies (2) since every member of a series class occurs on every cycle through any one of them.

For interior runs the w in (5) charges just the immediate neighboring shells in addition to the run itself. If desired omit the two outermost runs altogether to use the same calculation with the order of \(S_0-S_l\) instead of N. Neither (1) nor (2) gives an absolute upper bound on N. Several unrelated branches may use the same high-level pieces in applications on different chains.

[Finite controls](check_all_nested_depth.txt) test the cuts, path products and multiplicities. These examples permit dyadic cycles and are used solely for the structural operations. The new conclusions are written implications of the cited inputs.
