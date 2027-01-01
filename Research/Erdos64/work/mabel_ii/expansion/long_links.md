# Large minimum prices are sparse without a strict signed slope

1 January 2027 UTC. This changes the comparison order in the signed-scale argument. Many previously separate links can be tested at once by deleting their **actual poles** and retaining the geodesic between their first and last internal sites. Each remaining clean section contributes its full ordinary cardinality. The elementary sumset cardinality inequality then replaces the use of one very long individual visit.

## 1. The packing result

Let X be simple and dyadic-free of order u. Use a numerical one-defect cutoff N such that no nonempty simple graph of order strictly below N with minimum degree at least two and at most one bivalent avoids all dyadic cycles. Assume \(u\le 2N\). Take an integer \(t\to\infty\), \(k=u/t\), with \(k/t\to\infty\) and \(\ln u=O(\ln t)\). Work with a trial graph P of expansion at least \(1/(4t)\), order \(u-o(u)\) and the [actual link decomposition](expander_finite.md#2-geometry-and-the-integer). Use \(O(k)\) low sites in X, \(O(k)\) explicit omitted sites Q and \(O(k)\) sites of P seeing any remaining omission. All link interiors including their hanging groups are disjoint and have at most \(8t\) sites. They communicate inside P only by their own two poles. Write \(d_e\) for the minimum price of a true through path in e.

Fix \(1/2<y<1\). Apart from \(o(k)\) links, every link with \(d_e>t^y/2\) has a **subset** of its through prices with maximum \(p\ge d_e\) and at least \(c p\) distinct members for an absolute \(c>0\). We do not require that p be a fixed fraction of the maximum on the whole link. In particular for any \(1\le A=o(t^y)\) all but \(o(k)\) of these links contain two prices a,b with
\[
                     \boxed{A\le 2|a-b|\le t^y .}               \tag{1}
\]
No bound on the degrees at the poles or number of coincident poles is made. The result uses the [finite local inputs for unarmed cores](expander_armed_only.md#2-which-price-results-are-actually-used) and the [linear cardinality theorem](../../astra63/linear_terminal_unbounded.md#1-statement), independently of an all-scale path power or an ordinary multiplicative margin.

## 2. Exposing the right comparisons

Suppose a family of \(m=\Omega(k)\) such links fails the subset claim. For each choose a shortest transit. The portion between the first and last internal sites has length \(d_e-2\). It is a geodesic inside the open link since any shorter alternative would extend using the unchanged first and last edges. The open part can have more than one component. Keep only the component containing this geodesic. It has no edge to any other open component. None of the poles is in any open part.

Use as deleted labels Y **all distinct end poles of the selected links and all of Q**, giving \(h\le2m+|Q|=O(m)\). Form W on the retained components and Y, using the true edges in each retained component and all actual edges from it to Y. Omit edges among labels. In particular a pole appearing in many tests is present just once before deletion. After deleting Y all m measured geodesics are in different components. The low-site count z on them **before** deletion is \(O(k)\) by the original lows and the surviving neighbors of the other omissions. There is no charge for edges to the poles. The actual order w and summed distance D satisfy
\[
          w\le u\le2N,\qquad w=O(mt),\qquad
          D=\sum_e(d_e-2)\gtrsim mt^y,\qquad z=o(D).
\]
The first bound uses a literal subgraph of X. For this comparison we do not need to restrict the visits to fresh external labels. The arithmetic application will use only actual through routes avoiding Y.

## 3. Obtaining many long clean portions

Choose \(1-y<b<y\), \(H=\lceil t^b\rceil\). Take a fixed sufficiently small \(0<\epsilon<1/10\) with
\[
          b(1-\epsilon/20)>1-y,\qquad b(1+\epsilon)<y .
\]
Set \(\eta=\epsilon/20,\ M=\lfloor H^\epsilon\rfloor,\ L=\log_2(4+H)\). We have
\[
                wH^\eta=o(DH),\qquad
                (1+h+m)M L^{1000}=o(D/H).                       \tag{2}
\]
Use the [armed-bin calculation §§1–3](expander_armed_only.md#1-a-qualitative-part-of-the-deletion-argument) in this aggregate version. We spell out the dependence on the number of components, since applying a single-component bound repeatedly would incorrectly charge the same external names.

Take bins of H consecutive levels separately along each geodesic. Use the distance from its first end after deletion. Averaging the shifts costs \(O(w/H+z+m)\) total marks at the boundary layers, ends and originally low sites. The skipped final or initial intervals and connecting edges cost \(O(mH+D/H)=o(D)\) in geodesic length. Retain the connected part containing the chosen section in each full bin. The first estimate in (2) permits discarding \(o(D/H)\) bins so that the rest, including one temporary folded site, have order at most \((H-1)^{2-\eta}\) and \(o(H)\) marks uniformly. If a bin even with that temporary site has order at least N discard it as well. Only \(O(1)\) such bins exist by disjointness off the temporary sites and \(w\le2N\). A failed Y-fold gives a path of power price at most \(H^2+1\) between two distinct Y sites. At each power all open paths are disjoint even across components. The simultaneous projection on Y therefore costs at most \(2h\) members at that power. Indeed \(h=O(m)=O(u/t^y)=o(N)\), and the lifted cycles and duplicate-pair tests are genuine. In total this costs \(O(hL)=o(D/H)\) failures.

The [sparse and armed arguments](expander_armed_only.md#3-eliminating-the-bins-that-still-have-many-internal-bivalents) use the component-wise grouping of [the original aggregate proof](../../astra63/near_square_signed.md#3-sparse-bins-yield-real-openings). For each full block of M bins, a grid test uses a single geodesic and always restores the original final label of each arm. The total loss from incomplete blocks is at most \(mM\). In the nonsparse large-maximum groups the loss is \(O(m H^{4\eta} L)\), again covered by (2). All counts of disjoint openings at one common power use Y only once, projected across all components. The dyadic grid prices have \(O(L)\) different exponents. The estimates in (2) therefore suffice exactly as in the one-path argument. No unarmed signed estimate is invoked.

It follows that the surviving unarmed bin cores between their prescribed ends have \(o(H)\) internal bivalents uniformly, and that they account for \(D-o(D)\) geodesic steps. This is the only conclusion used from that analysis.

## 4. The correction may use many portions of one link

In one link with at least half of its geodesic length so covered, vary the through path of **every** good unarmed bin independently. At least one such link exists by the aggregate coverage. Each variation lies strictly between its two original boundary levels except for possible other sites at those levels. Different bins have disjoint level sets. The unchanged parts of the geodesic between them still join the original passage ends, using the old first and last edges to the two poles. All alternative choices are ordinary simple transits of this one link. No actual or synthetic extra label is used internally.

For each such bin, with bivalent count \(o(H)\) and maximum \(p_i\ge H-1\), the linear ordinary count gives at least \(c_0 p_i\) prices, with fixed \(c_0>0\), at true order below N. The sum of finite integer sets has cardinality minus one at least the sum of the individual cardinalities minus one per set. Varying all bins thus gives at least \((c_0/2)\sum_i p_i\) different prices. The unchanged price is at most \(2+\sum_i p_i\), since at most half the measured geodesic was left out. The resulting subset has at least \(c p\) prices at its **own** maximum p, with \(c=c_0/6\). Apply the argument on any claimed family of failures of this fixed constant. This proves the \(o(k)\) assertion.

Without (1), partition \([1,p]\) into intervals of at most \(\lfloor t^y/2\rfloor\) integer positions. The prices in each occupied interval must have span below \(A/2\). Thus the subset has only \(O((1+p/t^y)(1+A))=o(p)\) members, impossible. This last summation is the reason we do not require H to exceed A. The desired shift can be much larger than the individual surviving geodesic sections.
