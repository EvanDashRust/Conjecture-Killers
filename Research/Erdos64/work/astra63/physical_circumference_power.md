# A fixed power saving for physical circumference without a maximum-degree hypothesis

31 December 2026 UTC. This combines the exact residue reduction, the tight matching of [one-sided alternatives](tight_two_pole_ladders.md), [the common-modulus construction](ladder_station_modulus.md), and the packing team's observation about successive unary inclusions. Instead of insisting on two proper power offers in every unused two-pole piece we use a sequence of nested crossings to reach a single genuine label. The crossings needed for this approach are incompatible with an ordinary through choice in that same interval. We keep the two uses apart.

## 1. Theorem and qualification

Let N be the least order of a finite simple dyadic-free graph of minimum degree two or higher with at most one bivalent, allowing infinity. Fix \(\epsilon>0\) and \(C_0<\infty\). There are \(\eta>0\) and \(C_1<\infty\) such that for every finite simple dyadic-free graph G of order \(n\le2N\) with at most \(C_0 n^{1-\epsilon}\) vertices below degree three,
\[
                        \operatorname{circ}(G)\le C_1 n^{1-\eta}.
\]
No upper bound on degrees, degree moments, number of high vertices, or shares of their incidence is imposed. No minimum-degree condition is asserted in induced neighborhoods without counting the losses.

This is an **asymptotic result under an order comparison**. If N is finite the existence of such constants at orders through \(2N\) is automatic. In particular it does not exclude that finite N. It rules out near-linear circumference even for unbounded families admitted by that comparison. It gives no numerical order ceiling or absolute upper bound on the logical parameter M. The unrestricted conjecture remains open in this work.

## 2. Reduction to the nested intervals

If the conclusion fails, take a sequence with \(n\to\infty\) and circumference \(n^{1-o(1)}\). Thus \(N=\infty\) on this denial. Here is the dependency route used before the last step.

1. Use [the long-cycle placement](small_star_circumference.md#2-getting-the-reserve-and-exact-setting), without imposing either of its degree restrictions. Take the block containing a longest cycle, pay its new low sites by the hanging components, and use [a private reserve](exterior_reserve.md). For each fixed required width one may take bounded order and retain at least half the circumference in the exterior traversal. A diagonal choice lets this width tend to infinity slowly enough for the volume budget. The new reference cycle can differ from the original one.
2. Use [the simultaneous restriction](simultaneous_changes.md) and [the exclusion of the sparse alternative](sparse_unarmed.md#7-conclusion). We get an exact e with \(g=e/\gcd(e,4)\to\infty\). This is where one needs an interval on an *actual* part of the circuit. The cutoff \(\beta\) may be decreased at the outset as in [the exact matching proof](exact_bad_matching.md). Use the whole-bin preparation of step 1, including [moving endpoints](moving_hulls.md), on the final nearby cycle. The initial reserve forces e large. The diameter and small-component comparisons use their original order bounds.
3. Use the maximum paths \(P_X\), one per bin, and actual exterior labels H as in [the maximum construction](pure_bin_maximum.md#2-forming-the-maximum-routes). Use [the tight estimate](tight_two_pole_ladders.md#2-paying-one-power-in-place-of-two) **instead of** the unproved local two-offer hypothesis there. It needs just one offer for each residual pair of demands. The [mixed estimate](mixed_maximum_service.md) in this use takes the modified thresholds of [tightness §3](tight_two_pole_ladders.md#3-tightness-and-bounded-test-lengths). Its \(4/3\) credit at other demands forces the one-offer pairs to cover all but \(o(t)\) sites, with t the total of the path lengths.
4. Each matched pair of sites supports an unused physical alternative U. The intervals between its poles are laminar on each \(P_X\). These intervals have different endpoints at every occurrence, and different unused open parts are private away from H. The actual proper prices of U vary, are at most the span s of its pair and agree with s modulo g. By [the preliminary restrictions](ladder_station_modulus.md#1-two-preliminary-restrictions) all but \(o(t)\) spans satisfy \(s\le Q=n^{o(1)}\) and their maxima \(\lambda\le s/1000\). For the second restriction only the following use of switching is needed. If the exceptions cover a positive fraction of sites, select maximal offending intervals. They are disjoint and have total span \(\Omega(t)\). Switch these intervals to their actual U maxima. The new total length is at least \(t/1000\), so errors that were \(o(t)\) remain negligible. All original matched pairs outside these intervals keep their offers and exact two-site credit. No pair straddles a switch boundary with just one endpoint lost, by laminarity and absence of common endpoints. Each new open path portion has power offers on all but \(O(1+\lambda/g)\) sites by [the maximum service inside a clean branch](large_gcd_service.md). The new portions earn at least \(3/2\) per served site by the image count. Only the new portions themselves need near-total service, and their total length is \(\Omega(t)\). This contradicts the total capacity. The argument makes no assertion that a much shorter global route with many earlier charges would retain that capacity estimate.
5. Take the [common-modulus cells](ladder_station_modulus.md#3-one-common-modulus-on-prescribed-cells). The divisibility chain of frequent savings is used inside each dyadic parent independently. In a good cell all but \(o(L)\) sites are endpoints of retained matched rows, and the following data hold uniformly.

## 3. Numerical and physical data in one cell

A positive fraction of the total \(t=n^{1-o(1)}\) length lies in disjoint good parents of size \(1024L\), for a common power of two L growing as at least a fixed power of n. We have \(1024L\le n^{\alpha/8}\) and \(|H|=O(n^{1-\alpha})\) for fixed \(\alpha>0\). These parents miss H. Each of their 1024 cells has L sites. The following d can depend on the parent, with \(1\le d\le Q=n^{o(1)}\).

* In each cell all savings divisible by d between \(Q^2\) and \(L/3\) are available on simple through paths preserving its two ends. They use only the actual path there and private open parts of matched rows contained in that cell.
* Write the retained rows of one cell as \([x_i,z_i]\), in integer coordinates along the path, with \(s_i=z_i-x_i\). Each has a real crossing from \(x_i\) to \(z_i\), internally outside all the paths and H, with cost
\[
                  d\le\lambda_i\le s_i/1000,\quad
                  \lambda_i\equiv s_i\bmod d,\quad s_i\le Q .
\]
The lower bound follows from variability and agreement of **all** through prices modulo d. In particular the spans are at least \(1000d\).
* There is a proper power arm at one of the two poles, to an actual label in H. This arm visits no other path site and costs at most Q, after trimming the negligible exceptional rows. It comes from the matched pair's own support. Only that pole with its actual arm will be used. The crossing on the same row is **never** used with this arm.

For clarity the force of the simultaneous fold and disjoint-power arguments is exhausted before this last step. The next prices refer exclusively to these actual paths and arms.

## 4. Correcting the approach by steps of two

Use only the rows wholly in the middle eighth of the cell. Write M for the number of sites of that eighth. Still \(M-o(M)\) sites are matched in this list. At most \(O(Q)\) more are lost at the cuts, since the spans are at most Q. Order these closed intervals by containment as a forest of maximal proper children.

There are at most \(M/(1000d)\) leaves, since their spans are disjoint. The number of branching nodes is no larger. The nodes with a single child form at most \(2M/(1000d)\) chains: each such chain ends just above a distinct leaf or branching vertex. Do **not** split these chains at irregular spacings. For every step from a unary node to its child the open gaps on both sides contain only unmatched sites, by the definition of a child and laminarity. All these gaps are pairwise disjoint. Thus only \(o(M)\) unary steps have anything but a one-edge advance on each side.

Group consecutive nodes of each chain into disjoint triples from outside in. Keep triples with **last** step of size one on both sides. There are at least \(M/8\) kept triples for large n. Indeed from \(M/2-o(M)\) nodes we lose at most \(2M/(1000d)\) nonunary nodes and \(4M/(1000d)\) residues when grouping. After division by three only \(o(M)\) more triples are lost. Some chain therefore supplies at least \(d+1\) triples.

For one of the first d such triples write \(i,j,k\) for its rows, from outside in. On an approach starting from the left, follow the original path to \(x_i\), cross on i, move **backwards** to \(z_j\), cross back on j and continue to the right along the original path. The other choice uses k instead of j. The increment relative to going straight, using \(h=j\) or k, is
\[
                 \lambda_i+\lambda_h+z_i-z_h-(x_h-x_i).
\]
On a separate approach starting from the right the last two terms have opposite signs. The change from j to k is \(-2\bmod d\) from **either** direction, since the two gaps both change by one, cancelling, and \(s_k=s_j-2\). Both increments themselves are even if d is even. The d alternative choices thus realize a full coset of the multiples of two modulo d.

For the last triple use the proper arm on the innermost row, at its actual pole w. From the side of w approach it directly after the pairs of crossings. From the other side take one extra crossing at the outer row of this last triple, then follow the original path inward to w. Each access is a single simple path. Along each side the used vertices occur in successively deeper disjoint pieces of the same chain. An earlier two-crossing section returns to the side it started on, and its farthest used site on either side is no deeper than its second chosen row. Unused and intervening rows impose no demand. Only one crossing is taken at any row, and the final arm misses all the others. There is no simultaneous demand on the two approaches.

Let \(l,r\) be the endpoint coordinates of this cell. For the left approach of cost a form \(l+a\); for the right approach of cost b form \(r-b\). If d is even, each crossing has the parity of the distance between its ends, so the two expressions have exactly the same parity, that of w plus the arm cost. Thus **both** sets cover the same entire parity class modulo d. For odd d both cover all residues. All the costs lie in \([L/4,3L/4]\) since w lies in the middle eighth, every detour is in the outer interval of the first chosen row of span at most Q, and all extra costs are \(O((d+1)Q)=o(L)\).

## 5. Closing the test

Use cells numbered 2, 11, 20 from zero in the parent. Two give the same class. For separation nine choose \(D=8L\), and for separation eighteen choose \(D=16L\). Each is an even dyadic. Use a right approach of cost b at the earlier cell i and a left approach of cost a at the later cell j with
\[
                         (l_j+a)-(r_i-b)\equiv D\bmod d .
\]
The price of their concatenation with the straight intervening path exceeds D by between \(L/2+1\) and \(3L/2+1\) in the first case and between \(3L/2+1\) and \(5L/2+1\) in the second. It suffices to save this exact multiple of d. The eight or seventeen whole intermediate cells offer all d-multiples from their summed rounded lower endpoints \(o(L)\) through their summed rounded upper endpoints, at least \(8L/3-o(L)\) or \(17L/3-o(L)\) respectively. This gives D, using price adjustments **only in these intermediate cells**.

This is a physical power path between H sites, or a forbidden simple cycle if the labels agree. Use one test in each good parent. Their open parts are disjoint and miss H. At each of the two fixed prices the graph of openings on H is simple by doubling, and dyadic-free since each cycle lifts to one of length multiplied by D. It has at most \(2|H|\) edges by the one-defect comparison. The total number of successful parents is at most \(4|H|\), but \(\Omega(t/(1024L))\) parents were required. Since \(1024L\,|H|=o(t)\), this is impossible. This proves §1.

Separate reviews of the terminal intersection tests, the switch transfer, the common modulus and the final parity choice found no obstruction to the argument. The [local replay](check_physical_circumference_power.txt) tests actual crossings and the two-sided residue calculation, and the [second endpoint proof](ladder_final_turn.md) uses a different arrangement. These calculations do not verify the full chain of earlier results. This is a written proof relying on the cited results, including their computer-assisted inputs.
