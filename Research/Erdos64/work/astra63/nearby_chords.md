# Direct incidences at every distance, and simultaneous folding on the packing

We work in the embedded setting of [adjacent weak pieces](adjacent_weak.md) under its inputs, the [remote unit-edge result](remote_unit.md), the [equal-price count](linear_ear_signatures.md) and [consecutive prices](consecutive.md). The deductions are written and asymptotic. The finite interval arithmetic is separate from the existence of the graph configurations.

## One arm with a consecutive run at an unknown price

Here is a rule for the *actual* position of a run. Let D be a dyadic at least four. Two independent arms i,j have full maxima \(B_i,B_j\in[D,2D)\). Suppose each has q consecutive prices starting at \(p_i,p_j\), respectively, for some \(q\ge1\). Put \(\delta_i=2D-p_i\) and similarly for j. The second arm has minimum b and ordinary maximum gap g. Suppose that with the arms there is a physical connector of cost \(s-r\) for every
\[
                 r=u,u+q,\ldots,v,\qquad
     0\le u\le s/4,\quad b+u<v\le s\le D/8,\quad v-u\ge g .
\]
Require simplicity of the cycle for all choices. Then a dyadic is attained whenever
\[
               s\le\delta_i\qquad\text{or}\qquad
               s\ge 4\max(\delta_i,\delta_j).                    \tag{1}
\]

Indeed the q consecutive prices in i and the connector fill \([p_i+s-v,p_i+q-1+s-u]\). Adding the ordinary prices of j fills an interval with endpoints
\[
                A=p_i+s-v+b,\qquad Z=p_i+q-1+s-u+B_j .
\]
We have \(Z\ge D\). If \(A>D\), then \(p_i+s>D+v-b\), so \(Z>2D\). If \(A>2D\) as well, then \(s>\delta_i\), whence the second alternative of (1) holds. Thus
\[
                   Z\ge4D-\delta_i-\delta_j+s-u\ge4D,
\]
and \(A<4D\). This covers all cases. The possible last powers are D, \(2D\), \(4D\). Merely knowing that some q consecutive prices occur, with no care about their position, would not justify choosing one particular target beforehand.

## Nearby chords pooled across scales

Use an optimal packing A of at most h paths with total order m in a dyadic-free \(X\subseteq H\), H simple 3-connected, \(|X|\le N\). Take the three-socket long arms of [physical intervals](physical_intervals.md#three-sockets) simultaneously at different scales, with their support and fixed-cost conditions. Write \(D_i\) for the dyadic floor of each full arm maximum, \(\min_i D_i\to\infty\), and \(L_i=\log_2(2D_i)\). At each arm supply a chord \(b_iw_i\) on its own packing path (an actual edge of X between nonconsecutive sites). Require distinct \(b_i\), allowing the \(w_i\) to repeat. Suppose for some fixed K
\[
          \operatorname{dist}_A(a_i,b_i)\le L_i^K,\qquad
          \operatorname{dist}_A(b_i,w_i)\le D_i/L_i^{110}.        \tag{2}
\]
**Then the number of records is \(o(m)\).** This assertion needs neither a cap on the multiplicities at w nor any restriction on the long target multiplicity.

Suppose there are at least \(\rho m\) records for fixed \(\rho>0\). Retain at least half with a common direction of the chord, reversing the coordinate convention if needed, so b is the left tip. At each D use the ordered bins \(U,V\) of the two long-arm ends from physical intervals, with \(L=\log_2(2D)\). There are \(O(mL/D)\) pairs. By the partner argument drop \(O(m L D^{-4/5})\) records at this D so the remaining arm prices have maximum gap, even counting the first price,
\[
                            o(D/L^c)                           \tag{3}
\]
uniformly for every fixed c. The loss sums to \(o(m)\) on the diverging dyadic tail.

Take the largest power of two \(t=t(D)\le D/L^{100}\). Split each packing path into t-site blocks, starting at the initial site and allowing a shorter final block. Discard records with \(a_i\) within \(3D/L^{110}\) sites of a block end. This costs \(O(m/L^{10})\) at this D, since \(h=O(m/D)\) whenever D occurs. Thus the chord and the source lie in the same block, which is within U by aligned dyadic partition. The discarded total is \(o(m)\).

Use chords of **all remaining scales** to count how many lie wholly in each block. A block is poor if it has fewer than \(\rho t/10\) such chords. To handle truncation, pad the path *coordinates* to cover any incomplete last blocks. All t's are at most \(m/h+1\) for sufficiently large scales when h paths are used optimally, up to the extra factor \(L^{-100}\) in their definition. In particular the padded coordinate length over the paths is at most \(2m\). Alternatively use the largest occurring t and \(h\le m/(D_{\max}-1)\). These are just coordinates. Distinct paths remain separate.

The blocks are laminar. Discard every record poor at its own block. Each such record's chord lies in a maximal poor block, and these maximal blocks are disjoint. Thus at most \(\rho m/5\) records are discarded. In the following tests we may still use the actual chords of discarded records counted in these blocks. In particular every retained block has at least \(\rho t/10\) available chords.

On such a block take S to be the savings from the straight route using just the block path and its counted chords. They are nonnegative by packing optimality, at most t, and contain zero and a positive value. By [the equal-price theorem and its normalized width estimate](linear_ear_signatures.md), applied to actual chords with distinct left tips,
\[
             |3S|-1\ge \rho t/40960,\qquad
             1\le\gcd S\le5120/\rho .                           \tag{4}
\]
Only the path order and the selected chords in this block are involved. In particular an edge counted from another scale requires no use of its long arm. Overlaps between choices within S are harmless. Selections in different blocks are independent.

## Finding the two ends and doing the arithmetic

Some scale D has at least \(m/L^2\) records left, since the sum of these thresholds over the diverging tail is \(o(m)\). Some ordered pair U,V at that scale accounts for \(\gtrsim D/L^3\) of them. Group these by the gcd q in (4) at their own block and take a largest class. This loses only a constant depending on \(\rho\).

Every retained arm has q consecutive prices, by [the fixed-run theorem](consecutive.md) in its W with the two fixed costs added. The order of the union of simple terminal paths grows with D. The bound on q is fixed **before** invoking that theorem. Select a starting price \(p_i\) for each run. Keep a common dyadic floor E of \(2D-p_i\), losing \(O(L)\) in the count. We now have \(\gtrsim_\rho D/L^4\) records. Choose one per source t-block, keeping
\[
                         n\gtrsim_\rho D/(tL^4).
\]
Order these by source. Their target coordinates are weakly decreasing within V, by the [reversal test](adjacent_weak.md#two-counts-for-the-long-side) using the long arm prices. If \(x_i,y_i\) are the actual coordinates of the two ends, \(z_i=x_i-y_i\) increases strictly, and \(s=z_j-z_i\) is the sum of the straight connecting segments on U and V for \(i<j\). It is at most \(D/64\). This uses no formal edges in the physical construction.

Choose 17 entries spread in rank from first to last with consecutive rank gaps at least \(n/20\) eventually. If their total z range is at least \(8E\), take the two extremes. Otherwise take two successive entries with gap \(s<E\) by averaging. In either case (1) holds, and \(\gtrsim n\) original selected entries intervene. Use the whole t-blocks of these intervening entries, all strictly between the two ends. The V segment stays unchanged, trivial if the labels coincide.

Divide the savings in each of those blocks by q, preserving their triple-sum sizes. Group into packets of \(r=\lceil8\log(2L)\rceil\) using natural log, leaving any incomplete packet straight. By [the same Plünnecke–Ruzsa calculation](physical_intervals.md#near-tips), each packet has \(\gtrsim_\rho t\) ordinary sums, minimum zero and gcd one. Total normalized width W is at most nt and the sum of excess cardinalities is \(\gtrsim_\rho nt/r\), while maximum packet width is at most rt. By [uneven sums](uneven_sumsets.md) the missing endpoints cost \(O_\rho(r^2 t)\) each. Restoring q gives an attainable progression of savings as in the arithmetic rule with
\[
               u=O_\rho(r^2 t),\qquad
               s\ge v\gtrsim_\rho nt/r .
\]
Indeed the total width dominates the sum of excesses, \(n\gtrsim_\rho L^{96}\), and maximum actual savings cannot exceed the length of the source segment. In particular \(v\gg D/L^6\) while \(u=o(v)\). By (3) the other arm minimum b and maximum gap g are \(o(v)\). The two end arms avoid the altered blocks and meet A only at their respective two ends. The V turn and U route are disjoint, and a common target is visited only once. The arithmetic rule gives a physical dyadic. This proves the assertion about nearby chords.

## Application to a direct contact and a weak piece

Use [the neighboring weak-piece setup](adjacent_weak.md#statement) with sparse label set C. Choose disjoint weak records on the packing with entry sites \(a_i\), body path lengths tending uniformly to infinity and both actual labels on \(C\cap A\). In addition take a direct edge from \(b_i\in A-C\) to \(w_i\in C\cap A\), with \(a_i,b_i\) on one path at distance at most a fixed constant. Require the intervals between \(a_i,b_i\) to be disjoint and miss C. A singleton is allowed.

Suppose there is an actual power-price opening from one of the labels \(y_i\) of each weak piece to \(w_i\) via that piece, the intervening segment and the direct edge. Its interior must miss C. Equal label ends making a simple dyadic are already impossible. The two arms of the opening have different supports, so the passage via the weak piece has no other site on A. Then there are \(o(m)\) records. This applies in particular to failures of a common fold due to these two contacts. No restriction is placed on the relative power prices.

To prove this, use D for the dyadic floor of the full maximum from \(a_i\) to the actual \(y_i\) used, including the lead and label edge. It tends uniformly to infinity by the three-contact comparison. The opening price is at most \(2D+O(1)\). At each price orient as in [the neighboring proof](adjacent_weak.md#using-the-opening-at-its-actual-price), keeping a constant fraction with distinct tails at that price. Openings of price two, if present, cost only \(O(|C|)\). When the private tail is y, count 1 there costs \(o(m)\) over all D, since there are \(O(L)\) possible opening prices at D. For the rest w has multiplicity \(O(L)\) at D. If the direct edges are packing edges they cost at most \(2|C|\), so omit them.

By (2) and its conclusion we can omit all records with
\(\operatorname{dist}_A(b_i,w_i)\le D/L^{110}\).
Omit also those with \(\operatorname{dist}_A(w_i,y_i)\le D/L^{111}\). To verify this last charge, discard sources within the fixed distance bound of a U-end and y sites too near a V-end **by using a common shifted binning**, as follows. Partition each physical path into bins of \(D/128\) sites with one uniform random offset per path, using truncations at **both** ends. With probability bounded below, \(a_i,b_i\) lie in one bin U and \(y_i,w_i\) in one bin V. These bins differ by the long-arm span. For simultaneous use across scales choose the offsets by reducing a common uniform shift modulo the dyadic bin widths on each path, so the partitions are nested. Some choice retains a constant fraction of the indicated records. The [target-run count](adjacent_weak.md#two-counts-for-the-long-side) applies verbatim with these bins. Its counts use \(O(m/D)\) bins, nesting and the diameter bound, all unchanged. Inside one constant run a direct chord to a different point of V is impossible except at a run end by the comparison with the neighboring two long arms. Thus the retained family is \(o(m)\), as asserted.

The remaining records satisfy the distance variant of [remote unit edges](remote_unit.md#extra-distance-flexibility), with \(j=112\), since \(a_i,b_i\) have bounded separation. At D split into \(O(L)\) classes with distinct w, so the chords form a matching in each. Use \(J=4\), for a total \(O(m/L^3)\) at each D, summable in the diverging tail. This is the final contradiction.

## Folding many decorations locally

Consequently in the same embedded packing, consider any fixed bound K on the order of disjoint intervals in the individual paths, all missing C, each decorated at its sites by private weak pieces with entry there and both labels on \(C\cap A\), or by direct edges to \(C\cap A\). Require at most one decoration per site. For the moment require all weak pieces to have distinct sockets and full stars in the body as above, with their maximum body path lengths tending uniformly to infinity. All supports off A are private across the entire system. Fold the label ends to a single fresh site **separately per interval**, retaining the path edges. Then only \(o(m)\) intervals give a nonsimple fold or a dyadic.

Indeed a new dyadic opens through two decorations at different sites joined by the appropriate subinterval. Contact edges within a single weak piece already pass its individual fold. Direct-direct openings have bounded power price and disjoint interiors off C, costing \(O_K(|C|)\). The direct-weak case was just proved. For weak-weak use [the neighboring argument](adjacent_weak.md) from the power opening on. The bound three there was needed to **produce** an opening by the spacer comparison. Once given the opening, a bounded intervening length suffices throughout, with disjoint intervals to order the tips. No label charge for a different interval at a different price has been counted as automatically independent.

This is a common fold on bounded portions of the packing even for decorations of unbounded and unrelated prices. It does not yet include arbitrary long accesses, bivalent decorations on a different part of the return core, or an unrestricted conclusion at a fixed one-defect minimum. [Finite checks](check_unit_bins.py) · [receipt](check_unit_bins.txt).
