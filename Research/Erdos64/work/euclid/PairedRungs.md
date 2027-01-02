# Pairing rungs permits independent switches all the way to the rails

2 January 2027 UTC. This strengthens [LongPathSurplus §3](LongPathSurplus.md#3-one-nonbridge-block). The main difference is to allow the original path to skip two whole consecutive rungs at once.

## 1. Two conclusions

Take a finite simple 2-connected graph G with circumference c. Fix any distinct s,t in G and let p be the maximum simple s,t length. Define the loss of a full integer interval \([l,u]\) of s,t prices to be \(l+p-u\). This charges both the initial length and any unafforded upper tail.

1. Suppose G is dyadic-free of order strictly below the one-defect cutoff N with z sites below degree three. Under the local linear price count and unit inputs in LongPathSurplus §2, there is an interval of loss
\[
                                   O(c+z).                     \tag{1}
\]
No slope assumption is needed for this two-connected assertion.
2. Suppose G plus one further site x with its actual incidences is simple, dyadic-free, and of order **at most N**. Count by z the sites of G below degree three **before x is omitted**, keeping the prices in G alone. Then, using the additional finite price bound specified below, an interval of loss
\[
                         \boxed{O(c^{\,2-1/300}+z)}             \tag{2}
\]
exists. More specifically, in the ladder below the total original length in rung pairs with any internal incidence to x in their retained tests is \(O(c^{2-1/300}+z)\). This latter assertion uses no ordinary linear count or unit test. The estimates have no factor for the degree of x or the order of the graph.

In particular if there is an s,t path of length b outside G internally and edge-disjoint from it, in a common dyadic-free host, then \(p\ll b+c+z\) in the first case and \(p\ll b+c^{2-1/300}+z\) in the second. For example a cycle in the augmented graph through x costs \(O(c^{2-1/300}+z)\), since its two neighbors on the cycle have such a return of length two. This is a strict exponent improvement over the elementary quadratic estimate for this class. It requires that the graph after omission is 2-connected.

## 2. The switches

Use [LadderLoss](LadderLoss.md) on a longest s,t path P of price p. If \(p\le c\) the minimum singleton suffices. Otherwise keep the two rails of its cycle C and the rungs in P order. Recall that P follows one outer cap portion, uses successive rungs with alternating directions of travel, joining them by the actual rail pieces in between, and ends on the other cap portion. The two rails are disjoint, with the tips on each rail in the same order. They may coincide for two consecutive rungs at their joining site. Use the actual rung tests \(U_i\) with maxima \(w_i\le c\).

Group rungs 1 and 2, 3 and 4, and so forth, leaving at most one final rung at its original price. In a pair the initial tip of the first and final tip of the second are on the same rail, say the first rail. They are distinct by simplicity of P. Keep these as endpoints and permit either

* any true transit in each of the two tests, with the original intervening piece on the second rail, or
* the intervening **first-rail** piece alone.

Every combination works on one actual simple s,t path. In fact the first-rail portions used inside different pairs and between pairs are ordered, with common ends allowed. The second-rail stretches used inside different pairs are disjoint even at their ends, since on P there is no shared second-rail tip across a pair boundary. The tests themselves are private off their endpoints and meet C just at their own tips. At an unpaired final rung and at the original ends of P the same ordering applies. No use of x is made here.

Write \(w=w_i+w_{i+1}\) locally, \(b\) for the cost of the first-rail option and e for the second-rail connection between the two traversals. The true menu of a pair here consists of the first value b and \(e+L_i+L_{i+1}\) for the individual test menus. Its maximum is \(e+w\) by longestness, its minimum is at most b, and its width is at most \(3c\). Across all pairs
\[
                            \sum (b+e)\le c .
\]
The other fixed parts of P cost at most \(2c\). Thus even a sublist of pairs of total w mass M has width sum at least \(M-c\).

## 3. The ordinary case

Use the counted low-site allowances \(r_i\) in the tests of LadderLoss, including their endpoints. Let J be a large absolute constant. Discard pairs with \(w\le J(r_i+r_{i+1})\), using the original portions there. This costs \(O(c+z)\) on the whole list. For every other pair the larger rung has maximum more than \(J/2\) times its allowance. By the local count and unit tests its menu has cardinality excess at least \(\beta w\) for some fixed \(\beta>0\) and has a unit step. The whole pair menu inherits both properties, since the opposite rung may be fixed.

If the sum M of the remaining w values is less than \(2c\), (1) is immediate. Otherwise their total width W is between \(M-c\) and \(M+c\), and the summed cardinality excess is at least \(\beta M\). By [uneven interpolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md) the loss at each end of the combined hull is at most \(\lceil36c W/(\beta M)\rceil=O(c)\), or pay its entire width if less than twice this number. The bottom of the hull, after restoring fixed parts, is at most the total skipped-rail cost plus the fixed costs, \(O(c+z)\). Its top is p. This proves (1).

## 4. Genuine prices and short congruence after omitting x

Count \(r_i\) now before omission of x. That is, include the terminals, and charge an internal site only if still below three when its actual edge to x, if any, is retained. By the proof of LadderLoss, \(\sum r_i\le z+1000c\). Discard the small pairs at cost \(O(c+z)\) as above with a sufficiently large fixed J. Each remaining pair has one rung of length \(w_j\ge w/2\) with \(w_j>(J/2)r_j\).

The rung test \(U_j\) is 2-connected on adding its terminal edge, or is a single edge. For the nontrivial case start with the rung path with a terminal cap. Every off-ladder component included in §6 of LadderLoss has at least two distinct rung contacts by 2-connectivity of G. Moreover after any single loss in such a component each remaining part still reaches a rung site, also by 2-connectivity of G and the fact that all its external edges went to that rung. After a loss on the rung itself each component retains another contact. This verifies the completion even at interior nodes of the attached parts.

Every nonexceptional internal bivalent in \(U_j\) has an actual direct edge to x. Thus no two of them admit a simple path of length two or six in \(U_j\). The [clean-strand bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/clean_strands.md) gives difference gcd one or two when \(w_j>3000(r_j+1)\). A constant menu is excluded by the same theorem. Apply [AdditivePuncture §1](AdditivePuncture.md#1-statement) with the single external site x. Writing \(k_j=|L_j|\) gives
\[
                        w_j\le10^{4000}(k_j^{300}+1+r_j).
\]
Choose J large enough, for instance \(10^{4010}\) for these two tests. It follows that \(k_j-1\ge\beta w^{1/300}\) for an absolute \(\beta>0\), using \(k_j\ge2\). The pair menu therefore has difference gcd 1 or 2 and cardinality excess at least \(\beta w^{1/300}\).

These are statements at a single pair of true original endpoints. Different appearances of x have **not** been identified as different vertices in any graph under a minimum comparison.

## 5. Three genuine end choices and the parity problem

Among the retained pairs consider those where either test has an **internal** site adjacent to x. Such a site lies on a real through path in its own test by the completion just checked. A pair of this kind can therefore be traversed with a specified actual neighbor of x on it. We claim that the sum of their w masses is at most \(O(c^{2-1/300})\).

For either fixed gcd \(g=1,2\), write M for the mass in this list with that gcd. On any sublist of mass \(m\ge2c\) use the complete pair menus, translate each by its minimum and divide by g. Their widths are at most \(3c\), their total width before division at most \(m+c\), and their summed cardinality excess at least
\[
                \beta\sum w^{1/300}\ \ge\ \beta m/(2c)^{299/300}.
\]
By uneven interpolation every compatible integer, **in the required residue modulo g**, occurs after losses at most
\[
                            L_0=C_\beta c^{2-1/300}
\]
from each end, enlarging the constant to include division and rounding. This applies to the whole sum for that sublist only. In particular no bound on the size of each individual gap of one menu was needed.

Suppose \(M>100(L_0+c)\), increasing \(C_\beta\) so \(L_0\ge c\). Choose three pairs in this list in their P order, the first and last and a middle one where the cumulative mass reaches \(M/2\). Each two have strictly intervening mass at least \(M/2-4c\), since each w is at most \(2c\). Fix through choices at these three carrying an actual neighbor of x apiece, and put all other pairs at the first-rail option. In this **one path** two of those three sites have the same index parity. Keep those two as ends of a segment, with the original fixed choices at all three designated pairs. They are distinct because they are internal to disjoint tests.

Between those two pairs, activate all intervening list members except the possible third designated one. Their mass is at least \(M/2-6c\). All other intervening pair costs together, including portions of the three fixed choices and the fixed joining pieces, are at most \(12c\). The two real edges to x close each segment to a simple cycle. At the first-rail values this length is even by the parity choice. If \(g=2\) the whole residue of cycle lengths is therefore even. If \(g=1\) no restriction is necessary.

The combined minimum cycle length is at most \(12c+c+2\), and the combined maximum is at least \(M/2-6c\). After the two endpoint losses \(L_0\) there is still a closed range with upper end at least twice its lower end, of lower end at least three. It contains a power of two, automatically even. Every price in the required residue in that range is physically realized. This contradicts the original graph. The claimed mass bound follows after adding both gcd classes.

## 6. Recover the full interval

Return to the s,t path problem. Fix all pairs counted by §5 at their original P costs, also the discarded small pairs. Their combined cost, including any unpaired rung and all fixed rail portions, is \(O(c^{2-1/300}+z)\). At every remaining pair the usual low bound now holds with x absent because neither interior saw x at all. Use J also large enough for the two ordinary tests in §3. That calculation gives a translated interval of loss \(O(c)\) in addition to the fixed costs, proving (2). An internal incidence at a discarded pair never supplies a second use of x in the interpolation argument.

The gain over a quadratic bound is small in exponent but uniform with one omitted site of unrestricted degree. No claim about the same exponent after several arbitrary vertex omissions is made here.
