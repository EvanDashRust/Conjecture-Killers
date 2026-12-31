# Short changed ears with spaced starts on a longest path

31 December 2026 UTC. This is a finite count for the **entire neighborhood** of the starts of all changed short ears. The path must be longest at its actual endpoints. Degrees and dyadic comparisons are irrelevant here. We use [the two-rail theorem](power_rail_count.md#1-statement-and-the-only-pair-test), [the ordered chord bound](linear_ear_signatures.md#2-width-after-dividing-out-a-common-divisor), [the median and residue argument](power_ear_count.md#the-two-halves), and [ordinary tree counting](tree_normalization.md#an-ordinary-terminal-count).

## 1. A bound independent of the number of different prices

In a finite simple graph let P be a longest path between two prescribed distinct ends. Let K be the number of distinct actual lengths between these ends. All positions below use integer edge lengths. Fix an integer \(R\ge1\). Take proper P-ears of length \(p_i\le R\), meeting P only at their two tips \(x_i<y_i\), with open interiors pairwise disjoint and edges distinct. Their length must differ from their own span \(S_i=y_i-x_i\). Thus \(S_i>p_i\). Suppose their left tips are spaced by at least \(5R\) along P. Then their number n satisfies
\[
                                  n=O(K-1)                     \tag{1}
\]
with an absolute constant. The same assertion holds for spacing at right tips by reversal.

At any cut of P the crossing records have the pair condition in [two rails](power_rail_count.md#1-statement-and-the-only-pair-test): the difference of their prices is less than R, and already the left-tip coordinates differ by at least \(5R\). Repeated right tips are allowed. Hence the crossing count is bounded by \(10^{14}\) times the number of actual prices on that interval with just the chosen records. This transfers to sublists because P is longest even in the whole graph.

We prove the required normalization for every nonempty sublist of r records. Use the savings set A on P with **just** these ears. It contains zero. Put \(M=\max A,\ g=\gcd A\). All single savings \(s_i=S_i-p_i\) are positive multiples of g. Also if \(x_i<x_j<y_i<y_j\) then
\[
                             g\mid 2(y_i-x_j).                  \tag{2}
\]
Use the traversal across both ears with the middle interval reversed. Its saving subtracted from the two separate savings is \(2(y_i-x_j)\). We claim \(r=O(M/g)\).

For \(g\le 2R\), greedily select disjoint closed spans from longest to shortest. A selected span of length S covers all starts that it discards inside its threefold enlargement, costing at most \(1+3S/(5R)\) records. This is \(O(s/g)\) for its own saving s: use \(s\ge g\) when \(S\le2R\), and \(s\ge S/2,\ g\le2R\) otherwise. The chosen savings add simultaneously, proving the claim.

For \(g>2R\), put \(g_0=g/\gcd(2,g)>R\). Every span has length at least g and has saving at least half its length. Partition P into half-open bins of width \(g/4\). There are no loops. No three ears are pairwise strictly crossing. Otherwise, naming them in left-tip order, (2) on the three pairs gives
\[
                       x_2\equiv x_3\equiv y_1\equiv y_2\pmod{g_0}.
\]
This forces \(p_2\equiv y_2-x_2\equiv0\bmod g_0\), impossible. Between any fixed two bins the multiplicity is at most two. Indeed two spans in that bin pair differ by less than \(g/2\), while their prices differ by less than \(R<g/2\). Their savings must be equal, so their right tips are strictly increasing in the left-tip order by the \(5R\) spacing. Three such records would cross pairwise. The [Capoyleas–Pach bound](https://www.sciencedirect.com/science/article/pii/009589569290003G) on the simple drawing on the bins gives \(O(1+L/g)\) records with both ends in any interval of length L. Now the threefold enlargement of a selected span in the same disjoint greedy choice costs \(O(S/g)=O(s/g)\) records, completing the normalization.

For completeness use the [median induction](power_ear_count.md#the-two-halves). Suppose \(n>C(K-1)\) in a minimal sublist counterexample, with \(K-1\) computed anew in that sublist and C sufficiently large. A single positive saving implies \(K-1\ge1\), so n is large. Cut the path between median left tips. Crossing records cost at most \(10^{14}K<.001n\). Each side then has at least \(.49 n\) whole records. Their savings sets A,B contain zero and add inside the full savings. Write \(a=\max A\ge\max B=b\) by renaming, and use bars for reduction modulo a. With H the stabilizer of \(\bar A+\bar B\),
\[
             K-1\ge (|B|-1)+|\bar A+\bar B|.
\]
This is the count of one extra representative above each residue of B by using both 0 and a, counting the possible repetition at 0 and a as in the cited proof. If \(\bar B\subseteq H\), the integer \(a/|H|\) divides all B. Our normalization on the B side gives \(.49n=O(b/(a/|H|))=O(|H|)\), impossible since \(K-1\ge |H|\). Otherwise Kneser's bound gives
\[
                   |\bar A+\bar B|\ge |A|-1+(|B|-1)/2 .
\]
Indeed \(\bar B+H\) has at least two H cosets. By minimality, \(C(K-1)\ge(1+1.5)\cdot .49 n\), impossible. This proves (1).

## 2. All changed starts at once

Let D be the set of all sites of P admitting **any** proper ear of length at most R and unequal span. No privacy among these witnesses is imposed. Then the union of their radius-R neighborhoods along P has size
\[
                                  O(R K).                       \tag{3}
\]

Choose a maximal family of such ears with one designated start each, spaced by at least \(5R\), and using at most one ear from each component off P. For this choice a direct chord is its own component. Split according to which tip is designated. The two versions of (1) give \(O(K)\) selected members, and their \(6R\) neighborhoods cost \(O(RK)\). Every remaining D site outside distance \(5R\) of a selected start must be a foot of a used component. The direct chords contribute \(O(K)\) feet. For the other components the number of distinct feet is \(O(K)\) by the [tree bound](tree_normalization.md#an-ordinary-terminal-count). To recall the calculation, assign a shared foot once and in each component connect its assignments by a tree with the feet pendant. In consecutive groups of five leaves take the first, third and fifth. Each of the three pair distances is strictly smaller than its P span by longestness and the overcount through an intervening leaf. The total number of those triples is \(O(K)\), even when many groups in one tree have overlapping routes. This gives (3) after adding the radius-R neighborhoods of these remaining feet. The argument costs only one factor R, including for the outer neighborhoods.

In particular every position outside these neighborhoods has the following property. Along an arbitrary physical path of at most R steps from that position, all its visits back to P are within P distance R from the original position. Split the path at successive P visits. At the first offending step with unequal span, the starting P site of that step would be within distance R of the original position, impossible. This uses just step lengths and the equality of the earlier spans. We use this observation to charge approaches that are not themselves proper ears.
