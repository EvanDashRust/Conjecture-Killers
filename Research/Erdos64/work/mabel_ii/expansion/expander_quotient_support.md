# A connected representative of a cycle-space quotient

1 January 2027 UTC. This modifies [the common connecting forest proof](../../astra63/signed_steiner.md). For the [rank application](expander_basis_moment.md) it is important to minimize a representative of the **chosen quotient**, as a connected subgraph. An arbitrary large-girth subgraph obtained by deleting pivot columns need not satisfy the local distance comparisons.

## 1. The support bound

Let X be a finite simple dyadic-free 2-connected graph of order \(n\le2N\), with z sites of degree below three. Use \(N\) for the one-defect minimum, possibly infinite. Write \(\mathcal C(X)\) for the binary cycle space. Fix any surjective linear map
\[
                        \pi:\mathcal C(X)\longrightarrow V,
                 \qquad \dim V=h\ge1 .
\]
Among connected subgraphs H with \(\pi(\mathcal C(H))=V\) take one minimizing its edge count. Then \(\dim\mathcal C(H)=h\), its cycles map injectively at the level of the entire cycle space, and it has no leaf. Let \(m\) denote the number of H edges lying on some simple H cycle. Use any \(0<\delta\le1/4\) no larger than the exponent in [all-scale paths](../../astra63/all_scale_paths.md#1-the-result). Put
\[
               p=\frac1{1-\delta}>1,\qquad
               b=\frac p{p+1}=\frac1{2-\delta}.
\]
There is an absolute constant C with
\[
                 \boxed{\displaystyle
             m\le C\left(z+n
             \left(\frac{h}{n}\ln(2+n/h)\right)^b\right).}       \tag{1}
\]
No asserted rank or length uses a single circuit obtained by joining different cycles. The condition that H be connected is used even though its bridges do not enter the left side. We do not bound their lengths here.

In the argument we use only that any k vertex-disjoint simple paths in X have summed order at most
\[
                         C n((1+z+k)/n)^\delta.                  \tag{2}
\]
All the paths in question are in this original block, and \(1/N\le2/n\). The same proof with (2) replaced by the trivial bound n gives (1) with \(b=1/2\), independently of the power saving.

## 2. A replacement in the kernel

A leaf of H could be deleted. If a nonzero binary even edge set in H mapped to zero, delete one of its edges. This keeps H connected, because each edge of a nonempty even set lies on a cycle. Any preimage of a desired vector may be toggled by that even set to avoid the deleted edge. This contradicts minimality and proves the dimension assertion.

Split H into segments whose internal vertices have degree two. Use the sites of degree at least three as nodes, or pick one node on a pure cycle. Loops and parallel segments can occur. There are \(O(h)\) segments, by \(\sum_v(\deg_H(v)-2)=2h-2\). If \(h=1\), H itself is a cycle. Use coordinates from 0 to \(\ell\) on each segment of length \(\ell\), with the two ends denoting the same site on a loop.

Consider any actual path P with distinct ends on H, whose edges and internal vertices are outside H. Then \(\mathcal C(H+P)\) has dimension \(h+1\). Its unique nonzero kernel vector Z contains all of P. Call the two contacts additional nodes, and split the old segments there. For **any** resulting H portion f with edges in Z one has
\[
                                  |P|\ge |f| .                    \tag{3}
\]
Indeed all edges of f occur in Z by parity at the internal degree-two sites. Removing f and its open sites from \(H+P\) leaves a connected subgraph. One can first delete an edge of f, which is on a simple cycle, then trim the leftover open paths of f. Every desired vector in V still has a preimage, since an even set in \(H+P\) uses all or none of f, and toggling Z removes it if present. The new connected subgraph thus costs at least as much as H. This proves (3), even if f was part of a bridge segment in H.

The following two consequences matter.

* If a contact x is at least a distance D along its segment from either segment endpoint, then any such P starting there of length below D must return on the same segment within coordinate displacement \(|P|\). Indeed one of the two segment edges at x belongs to Z. Follow it until a contact or node. The full portion has length at most \(|P|\).
* For two contacts \(x<y\) internal on the same segment, if \(y-x\le\ell/3\), then \(|P|\ge y-x\) regardless of \(|P|\). If Z uses the portion between them this is (3). Otherwise it uses both outer portions, and \(\max(x,\ell-y)\ge(\ell-(y-x))/2\ge y-x\).

The second assertion is a necessary separate check. A long departure is not covered by the short-departure argument. In a single circuit of H a kernel relation may take the complementary arc. Split each original segment of length at least three into consecutive subsegments each of length at most \(\lfloor\ell/3\rfloor\), using at most five pieces. Split lengths one and two into individual edges. There remain \(O(h)\) pieces, each permitting the second test for its internal sites whenever that test is needed. In the first test a site far from its new piece ends is also far from the original ends. If H has a loop, its new pieces have distinct ends by simplicity.

## 3. Small disjoint neighborhoods by a cut

We may take \(1\le h\le n\). For \(h>n\) the right side of (1) dominates n and hence m up to a constant. In fact \(|E(X)|=O(n)\) also follows by partitioning the vertices into a bounded number of sets or, more directly, by the absolute linear edge bound for dyadic-free graphs used in [the marked limit proof](../../astra63/absolute_chord_quota.md#2-setup-of-the-contradiction). Alternatively H alone has \(m\le n+h-1\), which suffices if using any fixed linear bound on h.

Take
\[
                    R=20+\left\lceil(n/h)^{1/(p+1)}\right\rceil,
                         \qquad M=\lfloor R/2\rfloor.
\]
In each new piece of length \(l>8R\) take the source interval \(I=[3R,l-3R]\) and retain also \(J=[2R,l-2R]\) for later use. In X let W consist of off-H sites reached at distance at most M from I using paths off H after the first site. The W for different pieces are disjoint. A meeting would give after simplification an ear of length at most \(2M\le R\) from one I to another, forbidden by the first test of §2. Any H neighbor from an off-H site of W lies on J by the same test, using \(M+1\le R\).

Use vertex Menger between I and the off-H layer of distance exactly M in the graph on I and W retaining only edges inside W and between I and W. A cut may use either kind of terminal. Let k be the total size of minimum cuts, summed over all pieces. The corresponding k disjoint paths are vertex-disjoint even between pieces, and each has length at least M. By (2)
\[
               kM\le C n ((1+z+k)/n)^\delta,
        \qquad k=O(1+z+n/R^p)=O(z+hR).
\]
The second inequality follows immediately if \(k\le1+z\), and otherwise divide by \(k^\delta\). This is where a single thin distance layer chosen by averaging would lose a power.

In each piece induce \(K\) on J, the off-H sites reached from surviving sources after the cut, and the off-H cut neighbors of those reached sites or surviving sources. It is connected, using all J even where a cut site was a source. Every surviving source retains its entire star, since any H neighbor belongs to J by §2 and any other neighbor is reached or included from the cut. Each reached off-H site has distance below M, so it too keeps all neighbors, including all its H neighbors. Only the margins of J, cut sites and original low sites can be low in K. The K are disjoint, meet H exactly on their respective J, and satisfy
\[
                       \sum_K z(K)=O(z+hR).                     \tag{4}
\]
The actual distance between the ends of J in K is \(d_K=l-4R\). Split any path there at its H visits. Every intervening excursion between distinct J sites pays its full displacement by the second test in §2. The same is true along H edges. Summing proves the asserted metric equality.

## 4. Aggregate price on these disjoint tests

For each K let \(e_K\) be the largest \(b'-2a'\) over integer intervals \([a',b']\) of its actual simple J-end path lengths, including singleton intervals. Set \(D_K=1+\lceil\log_2(1+w_K/d_K)\rceil\), where \(w_K\) is the longest interval width. We use [the disjoint escape test](../../astra63/signed_escape_without_width.md#1-results) with its [order extension](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison). In particular for fixed small absolute \(\gamma,c>0\), if
\[
                   e_K\le\gamma d_K,\qquad
                    z(K)+D_K\le\gamma d_K,                       \tag{5}
\]
then K has at least \(c d_K\) disjoint simple paths each of order at least \(c d_K/D_K\). This is the **path conclusion** in the proof through twice N, not just the numerical bound on \(e_K\). In its band test the simultaneous sections are disjoint, so those with at least N sites number at most two, and are left unchanged. Shrinking the uncovered allowance first and increasing the fixed band constant absorbs them. All comparison tests then occur in individual smaller sections.

Sum \(d_K\) over those K satisfying (5), obtaining D. Keep \(\Theta(d_K)\) of their certified paths in each. These are disjoint in X. By (2) and Cauchy–Schwarz
\[
  D^2
   \ \ll\ \left(\sum_K D_K\right) n((1+z+D)/n)^\delta
   \ \ll\ h\ln(2+n/h)\ n((1+z+D)/n)^\delta .                    \tag{6}
\]
For the second estimate use \(w_K\le |K|\), disjointness, \(O(h)\) tests and concavity of the logarithm. Thus
\[
               D=O\left(z+n((h/n)\ln(2+n/h))^{1/(2-\delta)}\right).
\]
This follows at once for \(D\le1+z\) and otherwise by dividing (6) by \(D^\delta\). A K failing (5) only through its second condition costs \(O(z(K)+D_K)\) in distance, covered in sum by (4) and the same estimate.

Use the two fixed margins and the maximizing interval in K for a long piece f. This gives signed excess \(E_f=e_K-4R\), since the unchanged margins add \(4R\) to both endpoints. On short pieces keep the singleton original length, with \(E_f=-l_f\). Using \(e_K\ge-d_K\) in the unfavorable tests, we have proved
\[
        \sum_f (\gamma l_f-E_f)_+
                    \ll z+n((h/n)\ln(2+n/h))^b .                 \tag{7}
\]
Indeed \(hR\ll n(h/n)^b\), and \(h\ln(2+n/h)\ll n((h/n)\ln(2+n/h))^b\) for \(1\le h\le n\).

## 5. Returning to actual cycles

Suppress each new piece to an edge, retaining its indicated route choices. A simple circuit in this multigraph, including a two-edge circuit if present, lifts to a simple physical cycle for **every** choice of one traversal from each edge interval. Each changing portion lies in its own K, disjoint from all other such tests and from H outside J. The unchanged portions are private to their edge. All lifted lengths are at least three by simplicity. Their full integer interval must have upper endpoint below twice the lower one by dyadic avoidance. Hence the sum of the \(E_f\) on the circuit is negative.

Take a uniformly random binary even edge set of the multigraph. Each nonbridge edge occurs with probability one half by toggling a fixed circuit. Decompose each even set separately into edge-disjoint simple circuits and add the inequalities, without using the whole set as one cycle. Thus
\[
       \sum_{\text{nonbridge }f} E_f\le0,\qquad
       \gamma m=\gamma\sum_{\text{nonbridge }f}l_f
                         \le\sum_f(\gamma l_f-E_f)_+ .
\]
Now (7) implies (1). The replacements in this last step are only tests for actual dyadic cycles. They are not required to preserve the image under \(\pi\). The kernel was used solely to justify the metric and disjointness properties before these tests.

## 6. Why the segment subdivision is needed

A shortcut near the ends of a segment can be perfectly legal in the minimizing H. Take a nine-cycle in the order \(0,1,\ldots,8\) and an additional three-edge path from 1 to 8, with private internal vertices. Project onto the coordinate of edge 34. The representative can be the whole nine-cycle. It is optimal since the shortest cycle through 34 has length nine. With node 0 the additional path shortcuts coordinate displacement seven at cost three. It cannot replace the seven-edge side while retaining that prescribed direction. This example tests the metric assertion before using dyadic avoidance.

Run `python -B expander_quotient_checks.py` with NetworkX. [The checks](expander_quotient_checks.py) and [receipt](expander_quotient_checks.txt) enumerate every minimum connected representative in 539 tested nontrivial quotient maps on 55 small graphs, checking 1,572 actual ears including the long-displacement failure mode. They also verify the parity incidence count in [the rank application](expander_basis_moment.md) and rational exponent arithmetic. These are controls of the combinatorial steps. They do not prove the underlying signed geodesic or disjoint-path estimates.
