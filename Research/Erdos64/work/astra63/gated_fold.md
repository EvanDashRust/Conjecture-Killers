# A failed fold after an adjustable approach

Use the embedded setting and growing-sequence convention of [the hanging-component proof](large_hanging.md). In detail X is a finite simple dyadic-free subgraph of a finite simple 3-connected H, with \(|X|\le N\) for the [one-defect minimum](terminal_comparison.md). A maximizes the order m of at most h disjoint paths, \(m\to\infty,\ h=o(m)\). The set C contains every site with an H incidence missing in X and \(|C|=o(m)\). We use the previous written and computer-assisted inputs of the cited proofs.

Take distinct sources a on \(A-C\), each with a private approach to a site x outside A and C. At x take a connected nonempty hanging component V off A and C. Its only exits are to x and to C. Use all its incidences. The approaches meet A only at a, miss C, and meet their own \(V\cup\{x\}\) just at x. All records including their approaches, sources, bodies and joints are disjoint outside C. Let M be the maximum first-hit price from x through V to C. There are at least two different actual C labels by host connectivity.

Assume each approach offers a menu of difference gcd one or two, of diameter at most a fixed K, with maximum price at most \((\log_2(2M+4))^K\) times a fixed constant. These are actual simple approaches with the same ends, and the support restrictions include all choices. We can retain just this menu. No change on the packing itself is assumed.

**Conclusion.** In all but \(o(m)\) records, folding all C ends of the edges out of V to a single vertex, retaining x with just its edges to V, is simple and dyadic-free. Consequently V has precisely two label edges to two different labels, with distinct inward ends, and one or two edges at x. This is an assertion about the **original** component. There is no upper bound on its order or the costs of its branches.

A successful fold has these edge numbers by the one-defect test, pruning x if a leaf. For example, if the folded vertex has degree at least three then only x can be low and any pruning leaves at most one bivalent. If the degree there is two and x has at least three, the same comparison applies. Distinct inward ends follow from simplicity. We prove the assertion on failures next.

## A deepest failure and one opening price

Suppose there are \(\Omega(m)\) failures. Root the block tree of \(V\cup\{x\}\) at x, using bridges as blocks. A block B with entrance u represents its entire descending component off u, with u restored, and all its actual edges to C except those at u. The first block represents the original component because V is connected. Choose a deepest block whose fold fails. Each child component joined at a site of \(B-u\) now folds successfully, even though the child can be arbitrarily large.

Take a failed opening of price \(P_0\), a power allowing two, between distinct actual labels. A duplicate gives two. A dyadic in a simple fold must use the folded site, and equal actual labels are impossible. Its two ends are reached from sites \(v_y,v_z\in B-u\), by a direct final edge or through a successful child. The two routes cannot be in one child, since a simple path between its label ends could not leave and revisit the child's joint and the child's fold succeeded. The base sites may coincide. Between them there is at most one B passage. With \(c=\max(1,\operatorname{circ}(B))\), and \(q_y,q_z\) the maximum costs up to the specified labels in the chosen last branches (one at a direct edge), we have
\[
                            P_0\le c^2+q_y+q_z                     \tag{1}
\]
by the vine bound. Use the actual last edge in each branch when defining its maximum.

At each \(P_0\) the openings give a simple dyadic-free graph on C by projection, hence at most \(2|C|\) edges by the one-defect test in this unbounded sequence. We can discard \(o(m)\) to take \(P_0\to\infty\) uniformly. Orient with bounded outdegree and thin to a positive fraction with different **tails** within each \(P_0\) class. Name the tail y.

Use the entire block chain from x through B to \(v_y\), then the selected last branch to y, with the given approach before x. Write E for all these prices, \(p=\max E\). In particular
\[
                     p\ge c/2,\qquad p\ge q_y.
\]
We use all options in the earlier blocks as well, so the sum of the maximum approach price and all the earlier block maxima is at most p. For any selected exit the approach menu works with a shortest continuation at a cost at most \(\min E+K\). Changing the approach is independent of changing the continuation.

## When the other last branch costs at most \(p^{7/4}\)

In this case \(P_0\le6p^2\). If y is off A, the [off-path arm bound](variable_projection.md#bin-and-point-projections) with the approach menu costs \(o(m)\) records. Now take y on A. We specify a third tip on \(C\cap A\) apart from negligible exceptions.

If \(q_y\) tends uniformly to infinity, use the **other label of its own successful child**. This child is a genuine three-socket piece by [the physical three-contact facts](geodesic_weak.md#physical-facts-for-a-weak-piece), including when a leading edge must be trimmed. The minimum of its two label-arm maxima is \(\gtrsim\sqrt{q_y}\) by the cycle and vine bounds. The alternative from a to the other label also has the same maximum prefix up to \(v_y\), so has maximum \(\gtrsim\sqrt p\). If that label is off A, discard by the arm bound again. Otherwise the formal separation from a is at least this maximum by packing optimality. For the third-price comparison approach a longest a,y passage from this other label inside the child, avoiding its entry socket until first hit. The usual two-arc construction costs at most the child circumference plus one, \(O(p)\), since the chosen turn also has at least half that circumference. The hit can be internal, including at the other inward socket. Following the two sides separately gives prices of sum at least p and maximum \(O(p)\). The opening itself need not use this third tip.

It remains to consider bounded \(q_y\), by subselection. Use z from the opening. Its formal separation from a, when on A, is \(\gtrsim\sqrt{P_0}\) by (1), a passage of price at least \(c/2\) to \(v_z\), and the \(q_z\) option. An off-A z is discarded by the arm bound. Approach the actual longest a,y passage from z through its last branch up to \(v_z\), then take an arc to \(v_y\) inside B avoiding u, stopping at first hit. The arc is trivial at a coincidence and otherwise follows a cycle through the two sites. Thus the first hit is internal and this approach costs at most \(q_z+c\). The two alternative prices sum to at least p and are \(O(p^{7/4})\) each.

In either subcase we have the [oriented three-tip count](source_reserves.md#the-third-arm-may-cost-od32) after coloring globally to separate the chosen tail and third labels. We spell out the two adjustments to its scales. Both p and the separation to the third tip are at least a constant times \(P_0^{1/4}\). Thus the outer-bin \(O(m/\log^j D)\) bound on dyadic main scales \(D\gtrsim P_0^{1/4}\) is summable first over D and then over \(P_0\) for \(j\ge5\). The light and fine-bin errors sum geometrically at this lower threshold, and the target overlay still costs \(O(|C|)\) once, as in [short connections](short_exterior_connections.md#proof). For the upper price use \(D^{7/4}\) in the three scale checks of the source-reserve proof. It is \(o(D^{2-1/1000})\) in the large bins and \(o(D^2/\log^j D)\) for each fixed j in local dispersion. The two endpoint accesses are the only increased costs in that calculation. Weaving and the small-bin sum test still use the lower bounds or the price sum alone. All menus here have fixed diameter. This proves that this whole case costs \(o(m)\).

## An expensive other branch

Now \(q_z>p^{7/4}\), so \(q_z\to\infty\) uniformly by (1). Its successful child supplies a three-socket piece W. Use one fixed approach through the earlier chain and a short passage to \(v_z\) in B. Access to its entry including a possible lead costs \(O(p+1)\), since we can reach \(v_z\) from u at cost at most c. Write \(D_0\) for the dyadic floor of the larger maximum from a through W to its two labels. Thus
\[
         p=O(D_0^{4/7}),\qquad P_0=O(D_0^2).
\]
Both labels are on A after an \(o(m)\) discard, by the off-path test applied with either of their actual diverging maxima and an available change. These two arms have the required short access.

We need to pay for the *other* attachments along the chain to y, which could be much bigger still. If \(M\le D_0^4\), keep W and put \(D=D_0\). Otherwise apply [the hanging descent](large_hanging.md) to the original V, with any fixed original approach, replacing W by its output. This applies since the original access is at most polylogarithmic in M. It loses only \(o(m)\) records. The dyadic floor D of the new larger arm maximum satisfies \(D\gtrsim\sqrt M\). Indeed in that proof the sum of block circumferences F up to the stop is \(\gtrsim\sqrt M\). If the stopping circumference is at least \(F/2\), a passage to a label through another site of that block pays at least half that circumference. Otherwise the stopping maximum exceeds the \(4/3\) power of the earlier cost bound, itself at least \(F/2\). This proves the displayed lower control on D. In both cases we now have a long arm at maximum in \([D,2D)\) to one actual label z* on A, with the other W label also on A, and
\[
         p\le D^{3/5},\quad P_0=O(D^2),\quad M=O(D^4),\qquad
         \text{access to W}\le O(D^{4/5}).                       \tag{2}
\]
These bounds hold eventually with the stated slack in the first exponent. Changing W did not change the price family E or the opening used for orientation.

The chosen y occurs \(O(L)\) times per D, where \(L=\log_2(2D)\), by (2) and privacy at \(P_0\). Two possibilities for the short tip require different checks.

* For \(y\in A\), set \(w=y\). If \(w=z^*\), discard by [the first long-target count](adjacent_weak.md#two-counts-for-the-long-side) with polylogarithmic multiplicity. Its access version is checked in [bounded patterns](bounded_patterns.md). We keep the entire short menu E from a to w.
* For \(y\notin A\), a positive fraction with diverging p would violate the off-path arm bound. So it suffices, by subselection, to handle bounded p. Keep one reference record at each such y, across scales, and drop these \(O(|C|)\) records as sources. Extend each remaining E by the reverse of one fixed short passage at its reference, giving a bounded adjustable menu to the reference source \(w\in A-C\). The references are distinct between different y and no longer belong to any retained record. In particular \(w\ne z^*\). The resulting multiplicity at w is \(O(L)\) per D. When we thin at w to one record, the short interiors are private, including at the off-A y.

If w lies in the original long target bin, the record is at one end of a constant-target run, as in [the target-run argument](adjacent_weak.md#keeping-the-adjustment-away-from-the-return). Indeed list the records of a bin pair in source order. The long targets are weakly decreasing by reversal. With the same long target on each side, compare the short arm separately to the two neighboring long arms. Each long price alone beats the two within-bin gaps and would force the short target to be on opposite sides of this common target. The other two sources are different from w. No comparison uses the short and long options of one record simultaneously. By the second long-target count these end positions total \(o(m)\).

## Supplying the signed sizes on the short side

Use the actual y on A here. For each D group take sections \(V\cup\{x\}\) rooted at x and the inside end of the chosen edge to y, with that edge omitted. These are distinct sites since the opening uses only edges from below its entrance. Every simple path between them follows the block chain used for E, and conversely. Adding the original access menu and the fixed final edge gives exactly E. A single translate of the section spectrum therefore suffices for its signed cardinality.

Use [the pooled potential](pooled_potential.md#use-at-a-fixed-scale) with common exterior C, two marks per section. Its path bound can be \(O((1+M)^3)\) individually, hence \(O(D^{12})\) across this class. Indeed every block below x has circumference at most \(2M\), extending a traversal from its entrance via a different site to C. Each descending chain of blocks has at most \(M+1\) blocks by the first-hit bound, since every nonempty final branch sees C. Any path uses at most two such chains, with at most \((2M)^2\) edges per block. The direct bridge convention is harmless. This is the [long-access check](long_access_cut.md#statement).

Consequently, outside \(O(m/L^{10})\) records at D we have
\[
                            |3E-E|\ge \min E/L^F
\]
for a fixed sufficiently large F. For detail take the section distance threshold \(L^{230}\) in the pooled estimate. Above it retain the signed lower bound with denominator \(L^{210}\). The minimum of E exceeds this section distance by at most \(1+O_K(L^K)\) under (2). Below the threshold use one signed value, and above it increase F to absorb this possible additional cost. The assertion for the reference construction at bounded p needs only one value. In both cases E or its fixed translate has a bounded menu at cost \(O_K(\min E+1)\), by choosing the shortest continuation with the adjustable access.

Now at each D split the remaining records into \(O(L)\) matchings of short tips by their w occurrences. Apart from possibly the reference extension the starts lie outside C and destinations in C. With references the two tip sets are still disjoint. Apply [the power-scale return theorem](power_returns.md) at this D with \(J=5\) in each matching. In doing this use the gap and ordered-pair tests on the original long family before thinning, or apply them within the matching as in that theorem. The short and long options at the *same* source may intersect. All other supports have the required privacy. The resulting \(O(m/L^4)\) cost is summable over the diverging dyadic tail, proving the contradiction.

**Scope.** The last step is an actual exact-cycle test. It does not use a physical traversal with the signed multiplicities. This is a written proof with [local arithmetic and routing checks](check_power_returns.txt), using the cited earlier comparison and finite inputs. An arbitrary rigid initial access, including a single mandatory edge, does not supply the menu assumed in this result. In particular this has not removed all the hypotheses in the [linked obstruction](linked_obstruction.md).
