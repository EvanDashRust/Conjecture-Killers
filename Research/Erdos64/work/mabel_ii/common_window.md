# A circumference ceiling from one shared scale

1 January 2027 UTC. The essential graph operation is to start at a real cycle and add every sufficiently long available ear, stopping only when all remaining proper ears are short. This bounds the number of degree-two chains relative to their total length, even when the opening has extremely large order. In particular the order comparison of [the common-prefix growth argument](ports.md) can be dropped. A second version treats **nominal intervals** as in [the original ceiling §7](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices), when the unpaid prices are comparable. No terminal-path price qualification is needed here, even at the root.

## 1. Theorem

Work in ordinary derivations strictly below the one-defect minimum N. Use the original maximum marker-free logical circumference M over the derivation, and a rigid opening X having a real logical cycle C of at least \(cM\) edges for fixed \(c>0\). Use the vertex and edge sets of the opening with the marker absent. All menus are true physical choices down to the last join. Denote minimum, maximum and best interval excess by \(d_e,p_e,E_e\). Price one may be used on its own where actually offered.

Fix \(J\ge1,\ \delta>0,\ A\ge1,\ 0<\gamma\le1\). Allow a set of exceptional edges with both ends in a set of \(o(M)\) sites. A fixed edge offers either \(p_e\le J\) or \(E_e\ge\delta p_e\), with the unit convention above. Write F for all remaining nonexceptional edges. Suppose there is a **common** integer \(H\to\infty\). On every edge of F require one of the following.

* **Full prefix.** Use \([l_e,u_e]=[1,H]\), with actual prices of both parities at cost \(o(H)\). The true maximum may be arbitrarily larger than H.
* **Comparable true prices.** Use \(1\le l_e\le u_e\le p_e\le AH\) with \(u_e-2l_e\ge\gamma H\). No end parity assumption is needed here.

On the indicated interval assume the uniform lower count
\[
             |A_e\cap I|\ \ge\ |I|/2-o(H)
             \qquad(I\subseteq[l_e,u_e]\text{ an integer interval}).       \tag{1}
\]
Here \(A_e\) is the menu, distinct from the constant A. Then **\(M\to\infty\) is impossible**. Equivalently, there exist a fixed threshold T and tolerance \(\epsilon>0\) depending on the fixed data and the upstream estimates. With \(H\ge T\), errors and parity costs at most \(\epsilon H\), and at most \(\epsilon M\) exceptional sites, M is bounded. Otherwise use failures with thresholds growing, tolerances decreasing to zero and M growing. The conclusion holds uniformly in the order of X. In particular one can take the opening attaining M, including a root lacking a real enclosure.

The two alternatives may be mixed. On \([1,p_e]\) at \(H\le p_e\le AH\), the second applies with any fixed \(\gamma<1\) for large H. At unbounded true prices a full prefix can also be replaced by a nominal interval of upper endpoint at most AH and excess at least \(\gamma H\), if there are actual prices of both parities at cost \(o(H)\). The proof of this extension is identical.

All claims use the repository's [marked slot loss](../astra63/marked_slot_loss.md) and physical comparisons with their written dependencies. A fixed edge may more generally pass the [exact donor alternative](../astra63/relative_interval_slots.md#2-the-comparison) there. In this case do the genuine guarded substitutions **for marked loss only**, and in the price proof use the exact old interval whose excess is at least a fixed positive multiple of its lower end, hence of \(d_e\). The choices on F, C and all ears in this proof remain actual ones.

## 2. A short circuit cannot use four designations

Put a length \(\lambda_e=1\) on every ordinary logical edge and \(\lambda_e=d_e\) on an exceptional one. Write \(w(D)=\sum_{e\in D}\lambda_e\) on edge sets D. This is only an accounting length. In particular a fixed expensive edge has length one. For some fixed \(K_0\) and some \(\tau=o(1)\), every simple logical cycle D with \(k=|F\cap D|\) satisfies
\[
 \sum_{e\in D}d_e\le K_0 w(D)+\tau kH,\qquad
        k\ge4\quad\Longrightarrow\quad w(D)\ge\beta kH          \tag{2}
\]
for a fixed \(\beta>0\). These bounds use neither the marker nor the size of the opening.

For the first inequality, the [signed whole-slot estimate](../astra63/signed_global_tradeoff.md#4-closing-the-terms) gives \(E_e\ge a d_e-o(H)\) for some fixed \(a>0\) in the comparable class. Indeed \(p_e\le AH\), and the true price tends to infinity by (1). In the prefix or cheap-parity class \(d_e=o(H)\), so its minimum singleton suffices for this inequality. Decrease a to include the fixed positive alternatives. Choose the minimum on exceptional edges and on edges of price at most J. On a real cycle the sum of the resulting interval excesses is strictly negative, since otherwise the independently added intervals contain a power of two. This proves the bound with a uniform coefficient and uniform error. In particular it bounds the price of **every turn** on such a circuit even if that turn itself passes a designated edge.

Here is the second inequality by contradiction. Suppose \(k\ge4,\ w(D)=o(kH)\). The sum of the minima is \(o(kH)\). One of the k designations has minimum \(o(H)\). On this position use a pair of opposite parities at cost \(o(H)\). This is assumed in the first class, and follows for the second by [cheap consecutive prices](../astra63/cheap_consecutive_prices.md#1-statements) on a genuine serial slot. Hold this fourth position apart for the moment.

Choose any three other designations and put one with **smallest nominal span** third. With the reserved parity pair these three supply an interval covering their summed nominal range up to \(o(H)\) at either end. To check, take integers \(t=o(H)\) tending to infinity so slowly relative to H that the errors, the parity cost and 1 are \(o(t)\). Put \(w_0=\lfloor t/100\rfloor\). Take the third prices in the first \(w_0+1\) nominal sites, plus the reserved pair, and translate their sum by its minimum v to start at zero. There are at least \(w_0/3\) increments, diameter at most \(w_0+o(w_0)\) and gcd one. Before adding the pair the gcd can only be one or two by the count, and the extra difference is odd. In the first two menus every window of \(t+1\) sites hits its first quarter. Its combined deficit with any such window on the other menu is \(o(t)\). The [deficit cut](deficit.md#1-sharp-deficit-explicit-approach-length) applies with target t after shifting the two windows to start at zero. There is approach length at least \(t/2\), and the required length is at most \(12(w_0+o(w_0))\). Varying their starts gives
\[
          [v+l_1+l_2+t,\ v+u_1+u_2-t].
\]
Use the last \(w_0+1\) sites of the third menu as well. The two intervals overlap since the third span is at most either of the first two and each is at least a fixed multiple of H. This proves the assertion. Every further designation adds its nominal range with \(o(H)\) endpoint errors by overlap, since (1) allows no missing interval of length comparable to H. With a common smaller positive \(\gamma'\) all nominal excesses are at least \(\gamma'H\), also in the prefix class. The combined excess is therefore at least
\[
                     (k-1)\gamma'H-o(kH).
\]
The remaining steps fixed at minima cost \(o(kH)\). These are simultaneous independent choices on **one** simple real cycle, a contradiction. This proves (2) by subselection.

In the all-prefix case one has (2) already for \(k\ge3\). In the three-position argument use just the first window of the third, containing both parities at the indicated low cost. Two full ranges pay at least \(2H-o(H)\) and the others add by overlap. See also [the unit-toll version](unit_toll.md) when outside edges obey no fixed or common-scale test. The four-position formulation below avoids any parity assumption in a nominal end window.

## 3. A support built out of long ears

Let \(W=\min(M,H)\), choose a sufficiently small fixed \(\eta>0\) and put \(r=\lfloor\eta W\rfloor\). The choice may depend on (2) and the fixed price data. Let U be X with the exceptional edges removed. Start L with **all of C**, retaining any exceptions there. Adjoin successively any simple path in U with distinct ends on L, no other L vertex, no L edge and at least r logical steps. Stop when none exists. The graph is finite. Every remaining such ear in U has fewer than r steps. No algorithmic running-time bound is needed for this choice.

Write \(m=|E(L)|\ge cM\). The original [minimum pricing](../astra63/cardinality_prices.md#1-statement) gives \(w(L)=O(m)\), since exceptional edges in L lie only on C, whose actual minima sum to \(O(M)\). The graph L is 2-connected. Its total excess degree over two is twice the number of additions, at most \(2m/r\). Thus all junctions of degree at least three have summed degree \(O(m/r)\), and \(B=V(L)\) has \(m-O(m/r)\) sites. Partition B into disjoint bins as follows. Keep each junction as a singleton. On each remaining degree-two chain take consecutive vertex intervals of internal w-length at most r, using maximal initial intervals greedily. In a pure cycle open the ordering at one step. There are
\[
                          O(m/r)=O_\eta(m/W)                        \tag{3}
\]
bins, since a completed interval and its next cut edge have combined length above r, except at chain ends. In particular a very heavy single edge is skipped. Except for singleton junctions these bins are real rails of degree two in L. All but \(O(m/r)\) edges of L are within them.

Only \(O(m/r)\) F edges occur in L. For each bin with at least four internal F edges, all of its internal edges occur together when any is present in an even subset of L. Every such edge occurs with probability one half in a uniform even subset, by toggling a cycle through it. Partition the selected edges into simple circuits. In each partition the whole selected chain belongs to **one** circuit, by degree two. Apply (2) on each of those circuits, sum, and average, paying \(O(w(L)/H)\) positions. The other bins cost at most three each plus the cut edges. This averaging proves an incidence bound only. It supplies no menu on a disconnected even set.

## 4. The two-bin estimate

Consider private paths in U through F, of length at most r, from distinct sites of one bin X' to sites of a different bin Y', allowing the latter sites to repeat. Alternatively the destination is a single label outside L. Require all path interiors off L and off that label, no L edges, and mutual disjointness except at common destinations. Any such list has
\[
                                o(W)                              \tag{4}
\]
members, uniformly over all bins and labels. This also applies to subdivisions into smaller bins. In the off-L case there is no Y' rail turn.

Indeed any two close by their two rail intervals, possibly a singleton at the destination. This is a simple circuit of w-length at most \(4r\). Thus it has at most three designations by (2), taking \(\eta<\beta/10\). In particular at most one path uses more than one designation. Omit it. In start order the destinations are monotone after omitting at most two more entries. The [four-passage test with ties](chords.md#2-a-local-four-edge-test-with-ties) applies verbatim. Two ordered disjoint pairs whose destination ranges overlap in positive length give one simple four-path circuit of w-length at most \(6r\), impossible by (2). The remaining direction follows from the cuts with at least two arrivals on each side, after removing a minimum and maximum entry once each. A repeated tip costs a single vertex visit.

Orient each rail accordingly and realize all its steps at their true minima. Let \(x_i\) be the sum of the cumulative physical coordinates on the two rails, taking zero on the second for a fixed label. The \(x_i\) are strictly increasing integers. Write \(u_i\) for the sum of the minima on path i outside its unique F edge f. Every pair \(i<j\) permits all lengths
\[
                       A_{f_i}+A_{f_j}+u_i+u_j+x_j-x_i             \tag{5}
\]
on simple physical cycles. Only the indicated two paths and turns are used. Applying (2) to the extreme pair and to pairs through each i gives
\[
          \operatorname{diam}\{x_i\},\ \max u_i
                                   \ \le\ 4K_0r+3\tau H.         \tag{6}
\]
We may suppose there are at least two paths.

First suppose \(H=O(M)\). Every nominal interval contains a power of two at distance at least \(bH\) from both ends for a fixed \(b>0\). Indeed one may take the smallest power at least \(l+bH\), which is less than \(2(l+bH)\), choosing \(3b<\gamma'\). There are only a bounded number of possible powers P in \([bH,AH]\). Treat the lists having the same P separately. Translate the \(x_i\) to start at zero. Choose \(\eta\) so small that both bounds in (6) are below \(bH/20\) eventually. Compare the two sets
\[
               B_i=A_{f_i}+u_i-x_i,\qquad
               D_i=2P-A_{f_i}-u_i-x_i
\]
on \([P-bH/2,P+bH/2]\), with integer rounding. Each has at least half the sites up to \(o(H)\) by (1), and \(B_i\cap D_j=\varnothing\) for \(i<j\). The first \(B_i\) is a binary coloring. Every interior \(B_i\) agrees with it and each interior \(D_i\) with its complement up to \(o(H)\) errors, by comparison with the last \(D_j\) and first \(B_i\) respectively. Reflection about \(P-x_i\) sends the unrestricted \(B_i\) to \(D_i\). In particular **the extra path prices cancel in the center**.

As in [the single-scale count](many_scales.md#2-local-count-at-one-scale), the two colors at distances \(1\le d\le bH/5\) from each interior center differ up to \(o(H)\) exceptions. For each triple of distinct centers \(z_i,z_j,z_k\), the three integers \(z_i+z_j-z_k,z_i+z_k-z_j,z_j+z_k-z_i\) use only these distances and have precisely these pairwise midpoints. Two colors agree. For each center and each exceptional distance there are at most twice the list size choices of the remaining two centers. This bounds the list by \(o(H)=o(W)\).

If instead \(H/M\to\infty\), each used true maximum is \(\gtrsim H\) by (1). The left sides of (6) are \(O(M)\) by the **real circuit** minimum bound on the very same pairs. Apply [translation §3](translation.md#3-a-star-much-more-expensive-than-its-rail) to (5), with the original common scale \(K=\Theta(M)\). These are actual whole nonbare slots in the original derivation. No assertion on a general path in an unenclosed root occurs in this argument. Thus the size is \(o(M)=o(W)\). Subselection proves uniformity, since any contrary sequence has a subsequence in one of these two regimes.

## 5. All private returns are sparse

Consider a family of proper L-ears in U through F, edge-disjoint and mutually disjoint except at possible common final sites, with different starts, and starts disjoint from final sites. Every path has fewer than r steps. We show that there are \(o(m)\) starts.

For tips in different bins take a single representative per unordered pair. A simple circuit on at least four different bins lifts by the actual disjoint bin turns to one simple cycle of w-length at most \(2r\) per path, contradicting (2). In particular the simple projection has \(O(m/r)\) edges. In every subgraph an endpoint of a longest path has degree at most two, since three neighbors would give a cycle of length at least four. Charge both directions by (4). The total is \(o(m)\). For same-bin ears, fix any \(\rho>0\). Subdivide bins further into disjoint intervals of w-length less than \(\rho r\), numbering \(O_\rho(m/r)\) altogether. The same proof pays \(o(m)\) starts of span at least \(\rho r\). Only the **logical** span will be needed below, which is no larger than its w-length.

Suppose a positive fraction remain. Taking \(\rho\to0\) sufficiently slowly, retain \(\Omega(m)\) starts with spans \(o(W)\) uniformly in their own degree-two bins. Select a maximal family of disjoint closed spans. Each selected span blocks only \(o(W)\) starts, since even the blocked spans have length \(o(W)\) and the starts are distinct. We obtain \(j\gg m/W\) changes, with the ratio tending to infinity. Omit bins with at most three selections at a cost \(O(m/r)\).

Install these changes **simultaneously in L**. Remove the old subpaths and insert the proper ears. All new interiors are fresh and disjoint. Every changed degree-two chain still joins its original ends, and each new edge lies on some real simple cycle by substitution into old cycles. The new support has w-length at most \(w(L)+rj\). Mark one actual F edge per change. In an even subset, each modified bin with its marked positions occurs with probability one half, and when present its marks lie together on one simple circuit of the decomposition. As in §3,
\[
                        \beta H j/2 \le w(L)+rj.                 \tag{7}
\]
Here j denotes the retained count. Our choice of \(\eta\) gives \(j=O(m/H)\), impossible.

The same conclusion holds for private paths through F from distinct L sites to \(o(m)\) labels **outside L** with interiors off L and off all labels. Discard the sole arrival at every label receiving just one. Each remaining path has fewer than r steps, since it and a mate form a proper L-ear in U. Project to the bipartite graph of bins and labels, with one representative per occupied pair. A simple projected cycle has at least four edges and lifts to a real cycle with at least as many designations. It uses disjoint turns of cost at most r in visited bins and just a single vertex at each label. By (2) the projection is a forest. Restrict it to the labels that see at least two bins. Each such label has degree at least two, so all their incidences together number at most twice the number of bins. Pay these by (4) again.

Refine by \(\rho\) as before. Except for \(o(m)\) starts the entire used contact range at each remaining label lies in a single bin of span \(o(W)\). Set aside one fixed mate per label at a cost \(o(m)\). Each other arrival can now be paired through that label with the mate. This gives a proposed proper L-ear of length less than r. In a selection of disjoint closed spans a given label can occur only once, because all its proposals use the same mate endpoint. Thus all the selected ears have fresh disjoint interiors and the same proof of (7) applies. There is no need for a physical cycle to use three spokes at a hub.

## 6. Contradiction and use in the ceiling

Apply [the marked-path alternatives](two_pass.md#2-a-supply-of-paths-through-f-from-any-large-set) to \(B=V(L)\), of size \(\Theta(m)\). These use the marked-path transversal, [marked slot loss](../astra63/marked_slot_loss.md) on the part with no F and the connectivity of the **original completion**. They require only \(m\gtrsim M\), \(o(m)\) initially lost sites and the fixed comparison on the other edges. Neither a terminal price bound nor a bound on n enters that proof. The alternatives yield \(\Omega(m)\) private paths through F in U, either disjoint returns between distinct B sites or arms to \(o(m)\) labels with disjoint start and destination roles. The interiors have no B or label visits. A path using an L edge must be that single edge in F. Discard those \(O(m/r)=o(m)\) paths. Arms to B are covered by the return argument and the other arms by the off-L argument. This contradicts §5.

For the comparison in [relative interval slots](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) keep its exact fixed and short-price tests. On the class in §1 one no longer needs the balanced-pair recurrence or a bound on repeated incompatible spokes. A single common scale with a sufficiently small **subtractive** window tolerance replaces the exact intersection on the unpaid edges. With a moving-window version, testing only odd windows above \(\epsilon H\) with loss \(\epsilon H\) also suffices after decreasing \(\epsilon\), by using trivial loss on shorter intervals and dropping at most one site elsewhere. For comparable prices \(H\le p_e\le AH\) the error may equivalently be a small multiple of the individual price at fixed A. The fixed cutoff J, positive margins and A must be chosen before the tolerance. They cannot be selected from a growing counterexample.

A uniform common-prefix estimate on all sufficiently high edges is an extra hypothesis. A relative error \(o(p_e)\) on arbitrary separate prices may exceed the entire smallest prefix. The exceptional set above is charged in **sites**, even when exponentially many incidences might otherwise enter the bookkeeping. The conclusion is about M. It does not by itself bound all physical orders or settle a finite first failure below any numerical threshold.
