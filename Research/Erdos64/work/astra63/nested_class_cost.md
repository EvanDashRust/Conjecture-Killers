# A superlinear order cost for nested changes of cut class

31 December 2026 UTC. Use the exact cubic setting of [two-color shells](two_color_shell.md). Let \(S_0\supsetneq S_1\supsetneq\cdots\supsetneq S_h\) be original physical two-edge shores avoiding the root. Require each transition to change cut class, equivalently to have an outer bypass, by [Vivian 664 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/0108b4ba/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-664.md). Let \(W=|S_0\setminus S_h|\). Then
\[
          W \gg h\sqrt{\frac{\log(2+h)}{\log\log(4+h)}}.
\]
All constants are absolute but the one arising from the rounded quota is unevaluated. **No bound on order or on the number of new leaves per annulus is assumed.** In particular bounded *average* physical order is impossible on a growing chain. One can also count just the changes in a longer chain. A composite transition retaining a bypass in its outermost subshell has a bypass, and an earlier through passage can precede a later bypass.

## 1. Grouping with a real cap

Recall [Vivian 663, final §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5200e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-663.md). A physical annulus with no original inclusion-minimal two-edge shore avoiding the root wholly inside has at most \(4C\) vertices. Indeed its induced graph has at most four deficient vertices. A 2-connected rounded quota core with minimum degree two and rounded deficit at most two here has at most two bivalents by subcubicity. Its original cut is at least two and at most the bivalent count. Thus it is an induced two-edge shore and contains an inclusion-minimal one, impossible. Apply [the quota](rounded_quota.md) with empty hitting set.

Group every \(\lfloor4C\rfloor+1\) successive strict inclusions, discarding any final remainder. Each group now has a bypass and contains a whole original leaf A. Write n for the number of groups. It suffices to establish the order estimate with n in place of h.

Call a group active if its E is nonconstant. Each active group has a choice of through totals \(u,u+d\) with \(1\le d\le4\), by [the two-color theorem](two_color_shell.md). Use a linkage for u as reference. A cross is a simple path between rails with interior missing both, wholly in the group. Such a path exists by taking consecutive hits on different rails along a bypass. We can arrange a cross price p such that \(2p\bmod d\) occurs at arbitrarily large powers of two.

Indeed if any through linkage uses A then it takes a full terminal passage, since both boundary edges are needed, counting an outer start in A as using the outward edge. A is disjoint from the inner shore. Its [two-defect comparison](terminal_comparison.md) gives a choice \(d=1\) or 2, in which case every p works. Otherwise use [Vivian 665 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/845002c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-665.md). An outer path using an edge of A exists by closing with a virtual cap solely for the linkage test. It avoids the inner shore and yields a cross containing A since consecutive rail hits enclosing A cannot be on one rail (splice to obtain a through linkage). Varying A supplies a translate of its actual terminal set at fixed hits, of difference gcd one. For \(d=3\) choose p not divisible by three, for \(d=4\) choose p even. The eventual period is at most two. The reference u and price p each cost at most the group's physical order, regardless of later substitutions.

## 2. Inactive stretches cannot hide at bounded mean cost

Let r count active groups. Consecutive inactive groups concatenate actual ordinary aligned ladders using their common physical edges, exchanging rail names as necessary. Each group contributes at least one column. All private ordinary two-contact rungs give a power of two by the [ordinary column comparison](mixed_aligned.md#ordinary-columns-in-arbitrary-degree). Other rungs are unit edges. Across these stretches the sum of the chosen cross prices is at most W, by disjointness of their vertices.

For any power \(S\ge8\), discard the at most \(W/S\) columns with price at least S. Sum the [aligned counting lemma](mixed_aligned.md#counting-lemma), with unit and power types, over at most \(r+1\) stretches. It gives
\[
             n-r\le 14 W/S + (8S+6)(r+1).
\]
Taking S within a factor two of \(\max(8,\sqrt{W/(r+1)})\) gives
\[
                      n\ll\sqrt{W(r+1)}.                         \tag{1}
\]
Here \(r\le n\le W\). This use of a variable cutoff also charges many long physical rungs in a *single* inactive group.

## 3. A quantitative position bound

Assume \(r\ge1\). At least \(r/2\) active groups have order at most \(B=2W/r\). Use the references of §1 and the unique totals elsewhere. For selected i write \(P_i\) for the sum of earlier reference totals plus both rail prefix lengths to its cross ends. Positions are nondecreasing, in \([0,W]\), with multiplicity at most two since each reference total is positive. For \(i<j\) a true cycle of length
\[
                        P_j-P_i+p_i+p_j
\]
uses the lower cap of i, both intervening tracks and upper cap of j, as in Vivian 665 §1. Each intermediate shell may choose either through pairing independently, preserving a single simple cycle.

Thin the bounded-order selection to a common \(d,P_i\bmod d,p_i\bmod d\) and distinct positions, retaining \(\gg r\) of them. Embed in the integer interval \([0,L)\) for the least power \(L>W\). Its initial density \(\alpha\) satisfies \(1/\alpha=O(W/r)\). We quantify the density argument of Vivian 665 §3 using an adaptive subdivision.

In a current dyadic interval of density \(\beta\ge\alpha\), use the least power R at least \(256/\beta\). Stop if the prospective child length \(u\) (parent length divided by R) is at most \(2B\). Otherwise subdivide. If every child has density at least \(\beta/2\), choose \(D=Ru/4\) or \(Ru/8\) to have residue \(2p_i\bmod d\). Both are large powers, so this is possible. Choose i in child zero and j in child \(D/u-4\). Then
\[
                   D-5u < P_j-P_i < D-3u .
\]
There are at least \((R/8-5)\beta u/2>6u\) selected groups strictly between. The price with the two caps is below D by a positive multiple of d smaller than \(5u\). Independently changing that many units of d on the intervening selected groups gives a forbidden cycle.

So a child has density below \(\beta/2\), and some other child has density at least \(\beta(1+1/(2R))\). Descend to it. The reciprocal density drops by at least \(1/(\beta(2R+1))\), bounded below by a positive absolute constant. Thus there are \(O(1/\alpha)\) descents, each shrinking length by a factor at most \(512/\alpha\). At stopping, length is \(O(B/\alpha)\). This proves
\[
                \log(2+W)\ll (W/r)\log(2W/r).                    \tag{2}
\]

If \(r=0\) use (1) directly. Otherwise (1) gives \(W/r\ll (W/n)^2\). Substitute in (2) to get the stated bound, using \(y\log(2y)\gg\log n\) only if \(y\gg\log n/\log\log n\) for large n.

The same lower bound up to an additive constant and a constant factor holds for the number of original minimal shores wholly in the annulus, by Vivian 663 inequality (12). There is no hypothesis here on their distribution. This does not put a uniform ceiling on depth, control a long *unchanging* class by depth, or transfer the cubic quota argument to an arbitrary-degree minimum. A branching tree of large side shores can still make W very large.
