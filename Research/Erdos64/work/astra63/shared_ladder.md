# Excluding short returns to distant positions, even through shared vertices

Use an actual nested direct ladder on a simple cycle C in an opening of the [least weak singleton failure](bounded_gap_singleton.md). The maximum logical circumference in the derivation is M, tending to infinity, and \(L=\lceil\log_2(2M)\rceil\). Give the tips of rung i coordinate i and the intermediate rail sites strictly increasing coordinates between the indicated integers. Give open outer and inner cap sites coordinate 0 and \(r+1\), respectively, for r rungs. There is no degree assumption at any of these sites.

Fix a,b positive integers. Count the integer parts of rail positions x that admit a simple logical path to a site y of C, of length at most \(L^a\), such that the open interior is off C and the absolute coordinate difference is at least five. Include direct extra edges. Count each position only once. Then
\[
                      \#\text{positions}=o(M/L^b).              \tag{1}
\]
There is **no disjointness assumption** on these paths. They may use one common off-cycle component or share a high target. The cap positions are not needed as starts. The proof uses [exterior ladders](exterior_ladder.md), [the opposite-rail switch](indispensable_strip.md#bypasses-of-intermediate-span) and the same finite density criterion as those notes.

## A finer scale for the support test

Put
\[
        U=\lceil 2^{(\log_2 L)^3}\rceil,\qquad
        V=\lceil 2^{(\log_2 L)^6}\rceil,\qquad
        R=\lceil 2^{(\log_2 V)^3}\rceil,\qquad K=\lfloor L^a\rfloor .
\]
In the given family of all paths of the stated form, **now allowing length up to \(2K\)**, take a maximal vertex-disjoint subfamily with distinct integer parts of the chosen starts. Its size is less than \(M/V\) eventually.

Here are the scale checks for this assertion. For spans in \([5,R]\) a family of size at least \(M/(2V)\) would give \(M/R^{O(1)}\) disjoint two-track modules by the intermediate-span argument. The [arithmetic there](indispensable_strip.md#combining-many-disjoint-modules) holds with R in place of \(D_*\). Indeed \(\log R=O((\log L)^{18})\), so \((\log R)^2=o(\log M)\), and the number of modules exceeds \(M^{1/2}\). This leaves precisely the same strict inequality in the final refinement criterion. For spans above R the [exterior matching theorem](exterior_ladder.md) applies with its scale parameter enlarged from L to V, its local threshold now \(2^{(\log_2 V)^3}\). The order test \(M\ge 2^{(\log_2 V)^3}\) holds eventually. All the price and signed-cost bounds by powers of L are also bounds by fixed powers of V. Its version for starts between rungs is checked [here](indispensable_strip.md#bypasses-of-intermediate-span). Caps are a separate exterior target. This proves the asserted size bound.

Let Z consist of all original vertices on those selected paths, so \(|Z|\le(2K+1)M/V\). If (1) fails, take a subsequence with at least \(cM/L^b\) counted positions. Discard the selected start positions and sites in Z. Choose one original witnessing path of length at most K per remaining position. Keep one rail and one residue class of integer parts modulo eight, still with \(\Omega(M/L^b)\) records.

Every such path hits Z by maximality. Stop at its first hit. **The truncated accesses are private off Z.** If two intersect earlier, take the portions to a first intersection giving a simple connecting path of length at most \(2K\). The interiors of these portions are off C. If a first hit of Z is on C, it is excluded from this earlier intersection. The two starts differ by at least seven in coordinate, so the connection could have been added to the disjoint family, a contradiction. A shared final site in Z is allowed. Each access now has an actual interval of signed cost at most K, by summing the weak intervals and unit edges. The true price need not be bounded by a polynomial in L.

## Disjoint small windows

Assume the starts are on A, relabeling the tracks if needed. Assign each record the next strictly later integer rung, discarding the last few positions if necessary. Split at the exceptional \(O(L^2)\) edges from [trimming on C](route_trim.md) and at all sites of Z on the rails. A start and its assigned rung are kept on the same intact piece, dropping at most one record per break. No assigned rung has a tip in Z. There are \(O(1+L^2+|Z|)\) pieces. The sum of the remaining rail lows is \(O(M)\).

Make disjoint blocks of U consecutive records inside each piece. Losing at most U records per piece is negligible since \(U L^b(1+L^2+|Z|)=o(M)\). The two rail portions in a block include all the starts and their assigned rungs. They can be taken disjoint between different blocks by the spacing of the assignments. With
\[
                           P=L^{10(a+b+2)}
\]
discard blocks of combined rail low above UP. This costs at most \(O(M/P)\) records, so \(\Omega(M/(U L^b))\) blocks remain. This number is much larger than \(|Z|L\).

In each such block we will find a simple power path between two different labels in Z, unless a forbidden dyadic already exists. Different blocks use disjoint rail and rung supports, disjoint also from the interiors of the truncated accesses. All paths between labels miss the other labels. At any fixed power the [projection argument](persistent_linkage.md#a-computable-comparison-under-fixed-relative-gaps) allows at most \(2|Z|\) such disjoint openings: a parallel pair closes twice the power, and a projected dyadic lifts with the common multiplier. The projection is 2-degenerate by the one-defect minimum. The paths all use at least two logical steps. Their physical prices are polynomial in M by [absolute pricing](absolute_prices.md) and the logical path bound. Thus \(O(|Z|L)\) is the full opening budget, a contradiction.

## One block

Work inside one remaining block and suppose no power path between different labels occurs. All pair tests along A with their two accesses avoid dyadics. A repeated label closes a real simple cycle and a different label pair would give the asserted opening. The same tests hold with any internal replacement using B and the rungs in the block, provided the passage is simple. The accesses are private and meet A only at their starts.

Apply [the four-position windows](signed_arm_access.md#four-positions-in-a-window) both to the starts along A with their access intervals and to the assigned rungs using coordinates given by cumulative rail-low sums. Take \(t=P^2,\ Z_0=P^4\). At either application at most \(O(U/P+P^2)=o(U)\) positions have low above \(4P^4\). Indeed the total coordinate span is at most UP, and each window of length \(P^4\) contains only \(O(P^2)\) expensive positions when no test can hit. For the rung version each pair closes a true cycle with the two connecting rail arcs. The signed bounds \(K\le P^2\) on accesses and one on each rung are sufficient.

Use disjoint consecutive groups of five records with cheap starts, cheap assigned rungs and combined internal rail gaps at most \(P^2\). All but \(o(U)\) records can be covered this way by initially partitioning into fives and dropping the bad groups. Every poor gap costs its own share of UP. Between the first and last starts of each retained group the three middle assigned rungs are available. A single passage along A may use any pair with the intervening B arc, or the unchanged track. The [triple identity](exterior_ladder.md#small-turns-between-prescribed-pairs-of-contacts) gives the two-role changes at actual prices \(O(P^4)\). These alternatives use disjoint spans in the two rails across groups. Use the first start of each group as a candidate endpoint. Consecutive groups are linked along the unchanged A rail. Its costs need not be uniformly small.

Group \(O(\log P)\) neighboring such triples into one step of two by the [first-collision argument](dense_vacated_band.md#a-finite-witness-extractor), with fixed intervening costs. Leave one final candidate endpoint after the complete groups. We have \(\Omega(U/\log P)\) successive steps of two and total baseline at most \(O(UP^4)\). All endpoint accesses have low at most \(4P^4\). The parity and coordinate criterion in [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md) therefore applies. In detail, the endpoint-density reciprocal and the maximum endpoint price are bounded by fixed powers of L. The logarithm of the coordinate range is of order \((\log L)^3\), so the number of refinement levels is at least order \((\log L)^2\), dominating the \(O(\log L)\) requirement. The arithmetic only uses the actual baseline differences plus the two endpoint costs. A hit uses the two indicated accesses and the intervening choices, independently on their own supports. This contradicts the supposition and completes the proof.

## Consequence for the surviving long-resource case

Suppose there are at least \(M/L^c\) direct rungs, their a-tips all of degree at least 163. In [the clean-window test](indispensable_strip.md#local-windows-in-a-nested-direct-ladder) set \(D=20\). A contact of a resource of span at least 20 has some other contact at distance at least ten in coordinate. Except for \(o(M/L^b)\) positions for each fixed b, **every** passage to such a far contact has logical length greater than \(L^a\), even if its endpoint or interior is shared. This includes direct resources. A component containing a marker site in the completion requires care: paths in (1) must avoid the marker. Splitting that component at the single added edge leaves at most two genuine sides. A side spanning less than ten affects only \(O(1)\) positions, and at each contact of a wider side one of its genuine contacts is at coordinate distance at least five. The marker endpoints on the base contribute at most two more positions.

Consequently if every long resource had a connecting passage of at most \(L^a\) steps from each contact to some contact at coordinate distance at least five, the large ladder would be impossible. More generally linearly many positions on the rung scale must still be incident to a distant resource with only long passages to all such contacts. Neither merely long routes in coordinate nor a shared hub alone can discharge this requirement.

Run `python -B check_shared_ladder.py`. The [control](check_shared_ladder.py) and [receipt](check_shared_ladder.txt) test the maximal packing and first-hit construction, with repeated final labels. They do not certify the asymptotic deductions or supply a universal ceiling.
