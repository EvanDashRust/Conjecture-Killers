# A powered exit bound without a narrow terminal guard

2 January 2027 UTC. The [cubic-neighbor test](shared_cubic_load.md) has a consequence for **all** long paths in the same physical graph. When large receivers are confined to a short deletion list, that list can contain vertices of arbitrary degree. Extra deletion sites can be chosen after the paths have been fixed. This version of [the disjoint return test](ap_mass_returns.md) has no arithmetic progression hypothesis on any parent menu.

## 1. Scope of the list

Use a simple 2-connected dyadic-free G on \(n\le2N\) sites with subpower count z of sites below degree three. Require the short generator rank and [the internal cubic-neighbor bound](shared_cubic_load.md#2-the-full-maximum-forces-an-actual-cubic-neighbor-concentration) on strict-order tests, including individual folds. Suppose \(H\subseteq V(G)\) satisfies
\[
                      \max_{v\notin H} c_G(v)=n^{o(1)},
       \qquad c_G(v)=|\{u\in N_G(v):\deg_G u=3\}|.
\]
The bound is read as an upper bound even when there are no cubic neighbors. We make no assertion on the degrees at H, and no short-deletion assumption on G.

Take any vertex-disjoint family of paths with m sites altogether. Let q count the paths and let B contain H. Suppose at a fixed \(\epsilon>0\),
\[
                 1+q+|B|\le m n^{-\epsilon}.
\]
Write A for all path sites before deleting B. At surviving internal sites of these paths, count those x with either property:

* x has a neighbor in B.
* Some component of \(G-(A\cup B)\) has x as its only contact in \(A-B\).

Then the number of such positions is at most
\[
                              (1/2+o(1))m.                     \tag{1}
\]
Moreover there are \(m n^{-o(1)}\) vertex-disjoint paths with two different end sites in \(A-B\), internal sites outside \(A\cup B\), using **no** edge of the original path family. This includes one-edge chords. All the estimates are uniform by selecting contrary sequences of lists, paths and cuts. No common cycle through the returns is required.

## 2. True prices with short maxima

From each counted position x take a direct edge to B if possible, with price one. Otherwise take one of the open components in the second property. It has a B contact by 2-connectivity. These selected components have disjoint interiors, one per different x. Drop any carrying an original low or of order at least \(N-2\), costing \(O(1+z)\) positions. Fold their B contacts separately in the graph retaining only the edges meeting each component. A failure of simplicity or dyadic avoidance gives a passage at power price, including two, between different actual B names. Different such passages have disjoint interiors, allowing their own x. By [the fixed-power projection](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests), failures cost \(O(|B|\ln(2n))=o(m)\). The order on B is strict because \(|B|=o(n)\).

In each successful fold the two poles have degree one or two by strict comparison. The open interior has every true star restored. Since x is an internal path position it has an incidence outside this test. Now **every** proper price from x to an individual contact of B is subpower, uniformly over the retained tests. Indeed a polynomial-price failure would give a true internal site with polynomially many actual cubic neighbors by [the individual-fold consequence](shared_cubic_load.md#3-individual-folds-and-the-actual-graph). Its open set misses H. The chosen B names may vary, and the argument uses no distance hypothesis on the union of the B sites.

Take a genuine power through each folded part, by a common neighbor giving two or by identifying its two poles. The identified site has degree at least two. It is the only possible deficiency. A forced dyadic opens to a true power passage between the distinct poles since without the identification the test was dyadic-free. Restore the actual last label realizing it. All these prices are bounded by one common \(R=n^{o(1)}\). Together with the direct edges these arms are private off their last labels and avoid every original path site except at their assigned start and possibly their last label.

## 3. Use the images on the cut paths themselves

Delete B from the paths, making at most \(q+|B|\) surviving pieces. Include singletons. Let U be the least dyadic above \(2R\), taking at least four. At each retained start i with power \(p_i\) enter
\[
                         i+p_i,\qquad i-p_i+U
\]
in the coordinates of its **own surviving piece**. There are at most \(m+(q+|B|)U\) buckets, keeping separate pieces separate. The two entries at one station differ. A pair of equal entries on one piece gives an actual opening between the two last labels at a power through U using the closed subarc between the stations. Same signs give twice the larger power, and opposite signs give U. A common last label would already yield a simple dyadic cycle. In particular the subarc contains no label even if B itself included many old path sites.

Pair entries disjointly in each bucket. At any fixed power greedily keep pairs with disjoint closed spans across the pieces. Each span has at most \(U+1\) sites and can conflict with \(O(U)\) original pairs, since any meeting interval of length at most U has an endpoint in its U-neighborhood on that piece and each site supplied at most two entries. Every kept arm support is private and avoids B before its last site. Thus the kept openings project to a simple dyadic-free graph on B and number at most \(2|B|\) per power. The total excess in buckets is at most twice the pair count, hence \(O(|B|U\ln(2n))\). In particular the number of positions in §1 is bounded by
\[
          m/2+O\big(1+z+(q+|B|)U\ln(2n)\big)=m/2+o(m).
\]
This use of the [power projection](shared_clock_images.md#3-projection-over-many-final-paths) is simpler than a test with powers close to the lengths of the original intervals.

## 4. A transversal, even after a further loss

Delete B and every old path edge from the working graph. Every transversal of all proper returns between the surviving A sites has size \(m n^{-o(1)}\). Indeed if it had at most \(m n^{-\delta}\) sites on a subsequence at some fixed \(\delta>0\), adjoin it to B and apply (1) using a smaller positive exponent. Apart from \(o(m)\) omissions for original ends, deleted positions and low sites, any start not counted there has a third incidence different from its original two path incidences. A direct chord to a surviving different A site is already a return. Otherwise its open component has another such contact. A path through that component uses no old path edge since it has no internal A site. This contradicts the transversal. By [the elementary terminal forest calculation](ap_half_exits.md#7-short-access-and-a-separately-proved-disjoint-packing) with all terminals of one type, at least one fourth of this number are available in a vertex-disjoint packing. This proves §1.

In particular let \(p\ge n^a\) be the circumference at some fixed \(a>0\) and allow H of order at most \(p n^{-\sigma}\) with \(\sigma>0\) fixed. Take disjoint paths of common length \(\ell=p^{1-o(1)}\) in G with maximum cardinality q. In §1 use B containing H and any additional \(q\ell n^{-\sigma}\) sites. Thus there are \(q\ell n^{-o(1)}\) disjoint returns. By [the same-rail moments](expander_ap_returns.md#2-same-rail-moments), we can retain this count with lengths at most \(p^{1/2+o(1)}\). On a subsequence after the [simultaneous scale choice](expander_ap_returns.md#3-a-power-below-the-square-root), with q adjusted accordingly, there is even a fixed positive saving below the square-root exponent. These pure path-packing statements can be used directly in G. They require no price comparison for arbitrary path endpoints in an opening.

### A direct contrapositive

Even without specifying H, if for a chosen B of the permitted size **more than** \((1/2+\eta)m\) positions qualify at fixed \(\eta>0\), the proof forces \(\Omega_\eta(m)\) separate high sites outside \(A\cup B\), each with polynomially many actual cubic neighbors there. Indeed omit the same count of large-order, low and failed-fold cases, and use the same two images at cutoff \(n^{\epsilon/3}\) on just the direct and cheap arms. This gives at most \(m/2+o(m)\) positions. Every other selected component has a true price above that cutoff. Apply (2) of [the cubic test](shared_cubic_load.md#2-the-full-maximum-forces-an-actual-cubic-neighbor-concentration) with that fixed exponent. The interiors are private and the cubic neighbors it counts are genuine inside them. This argument requires a **fixed positive density** beyond one half. At exactly one half the image comparison leaves no surplus.

[Finite controls](shared_cubic_return_check.py) and [receipt](shared_cubic_return_check.txt) test the cut-piece collision rules and return packings. These returns need not lie on a common cycle.
