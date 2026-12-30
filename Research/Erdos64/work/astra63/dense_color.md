# A dense family of crossings with one common exterior label

30 December 2026 UTC. This conditional activation test extends [activation after resuppression](healthy_core.md#conditional-activation-after-the-reduction). A nonconstant adjustable menu may have **arbitrary** common step. The extra input is a private physical route to a label at the right valuation. All costs count edges.

## Interface and separation

Use the graph of real tree parts and selected crossings from that activation argument, **after** the positive-price refinement in [polynomial band §6](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision). Write T for its t parts and m for the number of crossings. Let H be a set of h labels disjoint from these supports, all in the actual graph. Assume all tree turns required have been fixed at physical cost at most F. Use \(F\ge P=L^2\). Each visited part permits a single turn. A simple path of the projected graph lifts by its traversals in distinct physical parts, and the projection is simple.

Each crossing i is located in its own actual class. It has two distinct real tips at its two parts. Its interior misses all parts. Different crossings have disjoint supports including their actual tips, as provided by separating the selected classes before damage. This condition concerns real sites, not part labels. It has two passage prices differing by \(a_i\) with \(1\le a_i\le P\), and also a possibly different **reference** passage. Each passage has length at most P. From some site of the reference passage (even a tip), it has a separate arm ending at an actual \(\sigma_i\in H\). Require the following.

* The arm meets its reference passage just at its base. All its sites apart from that base and its final label miss the parts, the other crossings and the other arms. Its open interior misses H. The arm may share sites of its **own** crossing on alternative passages.
* At this same label the arm has actual prices \(c_i\), a power of two including one and two, and two prices differing by one. They need not coincide. Require
  \[
                      2^{\nu_2(a_i)}\mid 2c_i .                  \tag{1}
  \]
  All these choices obey the same separation. Write \(p_i\) for an upper bound on their prices.
* For fixed \(\eta>0\), either \(p_i\le F\), or the arm offers a physical interval of excess at least \(\eta p_i\), with the same support conditions and terminal. This holds by [prescribing the last actual edge](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) when the final decoration is a successful one-contact fold and any fixed prefix has length at most P, upon increasing F by a polynomial. The excess of a consecutive interval is its upper endpoint minus twice its lower.

There is an absolute C depending only on \(\eta\) and the absolute graph inputs such that
\[
                        m\le 2^{(2F)^C}(h+t).                  \tag{2}
\]
More precisely the threshold has logarithm \(O(P\log^2(2F))\) for fixed \(\eta\). This is small enough when \(F=L^{O(1)}\), \(P=L^2\), and the available density is exponential in a larger fixed power of L.

## Expensive arms and distinct endpoint counts

For each crossing orient one end as the first tip and one as the second. The two orientations will be counted separately. Independently color the parts red and blue with equal probabilities and keep crossings with first tip in red and second tip in blue. Project the first part of each of these to its actual label in H. The passage follows the reference from the first tip to the arm base, then the arm. A parallel pair or simple circuit of this bipartite projection lifts literally by one turn per red part and the common vertex at each label. In particular, if the arm starts at the second tip then the passage uses this blue site **internally**. No red turn can hit it. The second tips are distinct actual sites even when the blue parts coincide.

On such a j-circuit the full contribution outside the arms is at most \(2Fj\). Thus the edges with \(p_i>F_1=\lceil 4F(1+1/\eta)\rceil\) form a forest. A circuit on them would give independent intervals with positive total excess. Every cycle produced here is simple and has at least three edges, so this is impossible. Taking expectations discards at most \(4(h+t)\) crossings in the original family. Work henceforth with \(p_i\le F_1\).

Count **distinct pairs of part and label** by choosing just one representative per pair on this first side, then making the same random cut. The projection is now simple by construction. Every retained edge has a unit change at prices at most \(P+F_1\). All turns cost at most F. The balanced subdivision argument of [polynomial band §6](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision) gives average degree at most \(O((F+F_1)^4)\), since a denser graph would lift a dyadic. This uses only one crossing per selected edge and no degree bound on the labels. Taking expectations and repeating from the second side gives
\[
              \sum_{\sigma\in H}|V(G_\sigma)|
                         \le C_1 F^4(h+t),                     \tag{3}
\]
where \(G_\sigma\) has the surviving crossings ending at that label as edges **between their two parts**, keeping only incident vertices. The graphs in (3) can use the same part in different tests. We will use only one of them.

## One label and a path

In a fixed \(G_\sigma\), group by common \(a=a_i\) and common \(c=c_i\). There are at most \(P(1+\log_2 F_1)\) groups. In one group take any simple path of r crossings. Lift it with the reference passage at odd crossings, and the lower price of the change at every even crossing. Use actual tree turns at the intermediate parts. The odd arm bases have strictly increasing physical positions, since between them a whole even crossing intervenes.

Retain the most frequent residue of these positions modulo a. Translate the first retained position to zero, calling the resulting integers \(0=f_1<\cdots<f_k=R\). Then
\[
       k\ge r/(2a), \qquad k-1\le R\le 2Fr,\qquad
       k\ge\rho R,\qquad \rho=1/(4Fa).
\]
When \(k\le1\) the length bound is immediate. For all \(i<j\) the physical graph contains simple cycles of every length
\[
                    f_j-f_i+2c+au,\qquad 0\le u\le j-i .        \tag{4}
\]
Indeed use the two chosen arms into \(\sigma\) and the intervening path, adjusting whole even crossings only. At most one turn occurs in any part. Both arms at a time use distinct supports off \(\sigma\). By (1), arbitrarily large powers are congruent to \(2c\) modulo a.

For clarity here is the density dependence of [the truncated entropy argument](polynomial_cut.md#4-integer-selection-down-to-the-observation-spacing) in this setting. Use the first power \(T>R\) and a uniform random retained position. Measured in natural logarithms the relative entropy against uniform sites in \([0,T)\) is \(\log(T/k)\le\log(2/\rho)\). Set
\[
 b=\lceil\log_2(1024/\rho)\rceil,\qquad U=2c.
\]
Consider any power D congruent to \(2c\bmod a\), with \(2^{14}(U+1)/\rho\le D\) and \(16D\le T\). In the dyadic partition into parents of length \(16D\), those having fewer than \(\rho D\) positions carry less than one eighth of the mass. Inside any other parent having p positions take children of length \(S=D/2^b\). Suppose the child distribution of positions has total variation at most \(1/1024\) from uniform. Translate the source children in its first \(14D\) sites right by \(\lfloor(D-U)/S\rfloor-1\) children. There is an occupied source with occupied image, since empty children occupy at most \(1/1024\) of the length and the translation is injective within the parent. Two positions in that pair have gap in \((D-U-3S,D-U]\). The intervening complete children have total length at least \(D/4\), so \(j-i\ge15p/1024\). The shortfall in (4) at \(u=0\) is nonnegative, divisible by a and at most \(3S\le3\rho D/1024\). Thus (4) hits D, impossible.

Every such D therefore spends an absolute positive amount of entropy on the \(b+4\) levels from its parents to their children, by the chain rule and the lower bound of twice squared total variation for relative entropy. Each refinement level can be counted at most \(b+4\) times. There are \(O((b+4)\log(2/\rho))\) eligible exponents. Beyond exponent \(\lceil\log_2(2a)\rceil\) the two-part of a is settled and the odd part has power period at most a, with an eligible exponent in every a consecutive ones. It follows that
\[
                 \log_2(2+r)=O(P\log^2(2F)).
\]
Here \(r\le2a(R+1)\) and \(F_1=O(F)\).

A graph of average degree d has a simple path of at least \(d/2\) edges, by pruning to minimum degree and taking a longest path. This bounds the edge count of each group by \(2^{O(P\log^2(2F))}|V(G_\sigma)|\). Sum over the groups and then use (3). Together with the discarded expensive arms this proves (2).

## Scope of the price and label conditions

For a bivalent x with a nontrivial pendant having just one incidence to x and one to H after a successful fold, its two fixed leads give both a power and a unit pair at the unique true label, by [the one-contact comparison](two_direction.md#two-local-comparisons) and [the pendant theorem](pendant_unit.md). In particular when \(2^{\nu_2(a)}\le 8\), the two-lead arm always meets (1). Its interior contacts are distinct, since equal contacts would leave a full hanging piece attached just at that vertex, or make that vertex bivalent in the full graph. Hence the minimum length is at least three and the power price is at least four.

A direct edge alone does not give a unit pair. Also a power at one true label and a unit change at a different true label do not by themselves meet the hypotheses here. The argument neither identifies those labels nor puts two traversals through a common label on a simple cycle.
