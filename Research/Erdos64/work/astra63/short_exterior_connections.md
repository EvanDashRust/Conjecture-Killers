# Counting short exterior connections at the spine

Written consequence of [moving a spacer](folded_spacers.md) using the written [log-free argument](r1.md#using-the-power-witness-to-make-private-tips), including its dependencies. No formal verification.

Let X be finite, simple, dyadic-free of order at most N, with (T3) off Z as in [localization](t3_localization.md). Let A be the union of an optimal packing of at most h paths on m vertices with \(h=o(m)\), \(m\to\infty\). Take \(Z\subset C,\ |C|=o(m)\). Use disjoint weak records with tips \(x_i\in A-C\), interiors \(U_i\) off A and C, and **both** actual labels in \(C\cap A\). Use distinct sockets as in the spacer note. Write \(L_i\) for maximum length of a path inside \(U_i\). Assume the minimum \(L_i\) tends to infinity. No assumption on order per path edge in X is made.

Take disjoint pairs of records and exterior paths as in the spacer note with \(l+e_i+e_j\le3\). Assume either of the following for each pair, where the constants are fixed.

* Both have the same unordered label pair.
* \( \max(L_i,L_j)\le K\min(L_i,L_j)^K\) for some \(K\ge1\).

**Then the number of these pairs is \(o(m)\).** In particular this applies to disjoint adjacencies \(x_i x_j\) on the physical paths even when both contacts have only one lead. One loses only a constant factor in passing from all such adjacencies to a matching for a system of distinct tips. For this adjacency case the hypothesis that the interiors miss A can be dropped at a loss of at most \(2h+2|C|\) records. Each tip already uses one incidence to its paired tip. Any path section meeting its interior must use a path endpoint in the interior or an edge to C since x cannot supply both ends.

## Proof

Use the power projection of the spacer note. Every pair gives a path of price D between **distinct** physical labels. Order slack follows from the many A sites. Its interior can include the two private tips, but the projection only needs disjoint interiors missing all labels, which holds. For every fixed D there are \(O(|C|)\) pairs by hereditary sparsity. If there were a positive multiple of m pairs we could thus assume D tends uniformly to infinity by discarding a vanishing fraction.

Work separately in the two cases. Orient the projection at each D with bounded outdegree by hereditary sparsity, and keep a constant fraction with distinct tails y at this D. For equal label pairs choose the larger record. Its contacts include y, regardless of which record supplied y in the opening. Otherwise choose the record that supplied y. In either case write z for this chosen record's other label, **not necessarily the other end of the power path**. Randomly separate y and z by one common coloring across all scales, retaining a constant fraction overall. Each chosen x is globally private. The chosen y is private at its D. The estimate \(D\le 2L_i+2L_j+O(1)\) follows even by splitting a path at its spare. Hence the chosen L is \(\Omega(D)\) in the first case and \(\Omega_K(D^{1/K})\) in the other.

The trimmed graph B is 2-connected. A cut vertex v would leave a component containing at most one of the three sockets. With x omitted, or not in the component, it would have at most two exterior neighbors in X. If \(a=x\) is there, remove x from that component and take any remaining component, with outside neighbors only v and x. Something remains since x has two different inward neighbors. In all cases at least three other sites exist and (T3) excludes the set. This also treats deletion of x itself. Thus B has circumference \(c\gtrsim\sqrt L\) by the [vine comparison](vine_triples.md). The x,y and x,z maximum prices using B, lead and one true label edge are both at least \(c/2\) by disjoint approaches to a longest cycle. The two arms are alternatives. Longestness gives the same lower bound on both spans in the formal order. The [unit lemma](spare_unit.md) on B gives the x,y menu within its maximum b.

For the other prices use a cycle through the two inward label sites, approaching the chosen longest x,y route from z on the arc avoiding the spare, stopped at first hit. Cost at most \(c+1\). Joining to either side separately gives x,z and y,z options costing at most \(3b+1\), one at least \(b/2\). They are internally off A and meet all privacy hypotheses of the [short-arm extension](r1.md#A-short-arm-extension-of-the-summable-bound). The original two-record opening is **not** used for these routing comparisons.

Thus the log-free joint count applies with \(P_0=D\) and the lower scale S a sufficiently small constant times \(D^{1/(2K)}\), rounded down to a power of two. In the equal-label case take \(K=1\) for this estimate. Specifically the outer-bin term from rung prices at least S sums as \(O(m/\log^4 D)\) per D. Light pairs cost \(O(mS^{-2/9}\log^{14/3}(2S))\), and heavy labels and private-tip fine-bin charges cost \(O(m/S)\). These are summable over dyadic D with vanishing normalized tail. Use the single global overlay for fine bins at y, charging \(O(|C|)\) just once as in the [multiplicity proof](low_density.md). These applications depend only on the privacy, arm, span and scale hypotheses above. The contradiction proves the claim.

For clarity, the same estimates with the [polynomial variant](low_density.md#polynomial-variant-of-the-same-scale-conclusion) allow replacing the second size condition by
\[
          \min(L_i,L_j)\ \ge\ (\log(2+\max(L_i,L_j)))^M
\]
for fixed \(M>2\cdot10^5\). One can take \(S\asymp (\log D)^{M/2}\) after rounding. The outer-bin bound is \(O(m S^{-10^{-5}})\) per D, summable with this choice, and the other savings remain summable. This refinement uses that additional written input.

**Gap.** No argument here makes the tips consecutive or their approaches short. Different labels with much more disparate prices are also not covered by the count. At fixed price the physical projection itself needs no scale comparison.
