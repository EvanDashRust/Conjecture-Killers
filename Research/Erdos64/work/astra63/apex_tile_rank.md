# A stronger count inside a single tile and the eight-fifths exponent

31 December 2026 UTC. This follows [the single-apex tiling calculation](apex_tiles.md). We first use [automatic service §7](automatic_service.md#7-separate-components-and-a-sparse-menu-without-deletion) on a family of *proper* off-path visits inside one tile, keeping the full original apex. The different off-path supports will have many short cycles collectively if each projected price count is too small. This calculation does not identify old P feet while leaving a common apex inside the test.

## 1. A second level of the price count

Use §7 of [the preceding estimate](apex_tiles.md#7-a-one-apex-cardinality-estimate-without-a-packing-parameter): a connected physical base, one common exterior site y, direct incidences or private full two-terminal restorations to y, a simple dyadic-free union of order \(V<N\), and \(z'\) marked base sites including every possible low site counting the restorations. Write b for the maximum simple terminal length in the base, and k for the excess cardinality of that actual price menu. Assume \(b\to\infty,\ V=o(b^2),\ z'=o(b)\). Then
\[
                          k\gtrsim b/V^{1/3}.                    \tag{1}
\]

Otherwise take \(k=o(b/V^{1/3})\). Since \(k\gtrsim b^2/V\) by the cited result, \(b=o(V^{2/3})\), and so \(k=o(\sqrt b)\). Also \(k\to\infty\). Choose \(T=\lfloor\kappa b/k\rfloor\) with a sufficiently small absolute constant \(\kappa>0\).

Take a longest prescribed-end path P in the base. There are \(r\gtrsim b\) different components W off P containing no marks and supplying a proper passage between different P contacts of length greater than T. Indeed repeat the cited argument with this T, deleting all those W. By the tree count they cost \(O(r+k)\) contacts rather than the previous order bound. Thus the remaining exact passage loses at most \(O(k+z'+r+Tk)\) positions. The narrow-decoration conclusion still needs a positive fraction of b losses, proving the claim about r for small enough \(\kappa\).

In each of these components take one such proper passage, maximizing at its two prescribed P contacts. Delete its first and last edges, getting a path of length greater than \(T-2\) with two different fixed inner ends in W. This path is longest for those ends inside W. Its terminal menu there has excess cardinality at most k. Indeed every competing path restores with the two fixed edges onto the same P span, so its length plus a fixed translation is in the original terminal menu.

In the full augmented graph take as exterior labels all P sites, y and all original marks. There are \(O(b)\) of them. Any other low sites can only be in the private contacts to y, whose open interiors are full by hypothesis. The W above still lie in **different components** after removing the labels. Any open restoration at one W is attached only at its own site after y is removed. Thus it cannot enlarge the simple menu at the prescribed inner ends or connect two W's. In particular the preceding price count still applies to the chosen path in the whole remaining component.

Fix the short-cycle threshold 4 in [automatic service §§1,7](automatic_service.md), so its size parameter is an absolute constant. Its packing count is at most V simply by order. Use the version for longest paths in separate components, at auxiliary integer cutoff \(T'\) larger than the fixed lower cutoff in that result. It gives
\[
              rT\le C\{T'(r(k+1)+b\log(2T'))+V/T'\}.
\]
We can take \(T'=\lfloor c T/(k+\log(2b))\rfloor\), with small fixed c, since \(k=o(\sqrt b)\), hence this cutoff tends to infinity. Absorption gives
\[
              V\gtrsim \frac{rT^2}{k+\log(2b)}
                     \gtrsim \frac{b^3}{k^2(k+\log(2b))}.
\]
This is impossible since \(\log(2b)=o(b/V^{1/3})\) and \(k=o(b/V^{1/3})\). This proves (1). Paths in different W's need not occur on a common terminal traversal.

## 2. The improved scales

Use the notation of [apex tiles §§1–8](apex_tiles.md). In its physical conclusion, with no bound on the terminal maximum, and in its logical conclusion, one may replace the size condition (8) there by
\[
                     (1+h)n^{5/3}\log^2(2n)=o(d^{8/3}).         \tag{2}
\]
Here h is the number of deleted sites and z, measured before deletion, satisfies \(z=o(d)\). In particular at bounded h this includes order \(n\le d^{8/5-\eta}\) for any fixed \(\eta>0\). The physical conclusion holds at \(n\le 2N\). We omit bins of order at least N, of which there are at most two for sufficiently large N because their sites outside the folded vertex are private. The small projections have only \(h=o(n)\) sites.

Take integer scales
\[
    1+n/d=o(H),\qquad H^{5/3}\log(2n)=o(J),
                     \qquad J=o(d/((1+h)\log(2n))).             \tag{3}
\]
These exist by (2). Carry out the same bin cuts and one-apex folds as there. At \(h=0\) an isolated dummy vertex may be used instead. The additional omission of bins with order at least N is harmless because \(d/H\to\infty\); their open parts are disjoint and the extra apex costs one per test. The failed folds among the initial good bins cost \(O(h\log(2H))=o(d/H)\) by projection. For every good successful bin write \(m_i\) for its actual maximum, \(n_i\) for its order including the one apex, \(g_i\) for the difference gcd, and \(k_i\) for its ordinary excess cardinality. We now have
\[
 \begin{split}
     &n_i=o(H^2),\quad z_i=o(H),\quad
       H-1\le m_i\le n_i,\quad \operatorname{diam} A_i\ge c m_i,\\
     &g_i<2000,\qquad k_i\gtrsim m_i/H^{2/3}.
 \end{split}                                                     \tag{4}
\]
Here §1 gives the last estimate. The large-gcd argument applies unchanged, since even the selected through path there has length at least \(H-1\). No estimate comparing the lengths of all such routes with the maximum is necessary.

## 3. Shortening the station at a bounded residue

Call an arm eligible if its cost c is at most \(10^4(m_i+H^{4/3})\) and \(2c\bmod g_i\) recurs among large dyadics. This replaces the requirement that c itself be a power when \(g_i>1\). The arm still meets a chosen genuine through route only at its station and avoids the apex until its end.

As in §3 of the previous proof, work on the terminal core B. Mark the original marked sites there and joints of hanging parts containing such a site. Furthermore mark the joint of every hanging part with decorated order above \(H^{4/3}\), counting its sites and restored exterior contacts. Mark also the base of every direct restored contact on B of order above this threshold. Apart from the joint and the common apex the charged parts are private. This costs \(O(1+n_i/H^{4/3})=o(H)\) additional marks. Every unmarked internal bivalent now has a decoration of order \(O(H^{4/3})\). When there are several choices choose one contact or attached part as in the preceding proof.

In the logical case the physical core is the full expansion of the logical terminal core. Indeed every edge of a slot on a logical terminal path belongs to some proper passage through the slot by its series structure. Every physical terminal path on the other hand projects onto one logical terminal path. Thus discarded parts can attach to the core only at logical sites, and each mark of a joint or a direct contact charges one logical site.

If no unmarked internal bivalent remains, \(g_i=1\) by the core unit test. At \(g_i=1\) any small direct contact on B or any small component at a core joint reaching the apex gives an eligible arm. Use a passage through that joint, and a simple path in the contact system to the apex. At \(g_i>1\) use the bounded modulus part of [damaged gcd service](damaged_gcd_service.md#bounded-modulus) on B with the indicated marks. We get a through route P and a compatible power arm. Its last part is a retained decoration of order \(O(H^{4/3})\). A possible prefix from the P station x to the decorating joint u lies in B and meets P only at x.

If this prefix is nonempty let W be the component of \(B-P\) containing u. Keep W, all its edges to x and a temporary sink q joined to the W ends of all other incidences to P. Merge repeated edges at q. There is another contact since W is inside the terminal core. Adding xq makes the resulting network 2-connected: after deleting any interior site each surviving W component still meets x or another P site, or none of its sites would lie on a terminal path in B. After deleting x or q use connectivity of W. Every x,q passage in the network before adding xq costs at most \(m_i\), since it restores to a passage from x to a different P site and substitutes for that P span. The [residue prefix lemma](residue_prefix.md#a-through-network) shortens the x,u portion in \(W+x\) to at most \(4g_i m_i\) in the same residue. No temporary edge is used physically. Restoring the same final decoration preserves privacy and \(2c\bmod g_i\).

Consequently a good bin with an unmarked bivalent has an eligible station. If there is no eligible station, its **core** B has only \(o(H)\) possible physical losses and \(g_i=1\). In the logical case this core has only \(o(H)\) lost logical stars. Indeed contacts to Y at the core were either eligible directly or explicitly marked. A discarded component hanging from the core must have an original mark or reach Y by the strict one-defect comparison. A component with a mark costs one mark at its joint. A small part reaching Y gives an eligible arm through its joint, while a large one is charged there separately.

## 4. Opening price classes

Call a bin armed if it has an eligible station. Suppose a positive fraction of bins are armed. Treat two possibilities after taking subsequences.

* For some fixed \(C_1\) a positive fraction have \(m_i\le C_1H\).
* On a positive fraction we have \(m_i/H\to\infty\) uniformly, by taking a slowly growing cutoff if the first case fails.

The second possibility is needed only in the physical setting. Choose the corresponding positive fraction, followed by the same g and two common residues of §5 of [apex tiles](apex_tiles.md#5-payment-by-a-dyadic-at-the-common-vertex). Keep the same reference: the physical geodesic or the prescribed logical lift. As in that proof, \(\Omega(d/J)\) disjoint J intervals of reference length contain \(\gtrsim J/H\) selected starts. Each such interval will supply one real forbidden cycle or one genuine power path between different actual labels of Y.

In the first case after division by g and translation to minimum zero, any \(u\gtrsim J/H\) intermediate menus have total width \(\gtrsim uH\) and summed excess cardinality \(\gtrsim uH^{1/3}\) by (4). Individual widths are \(O(H)\). Hence [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) costs \(O(H^{5/3})=o(J)\). Endpoint discrepancies are \(O(H^{4/3})=o(J)\). Apply the spacing and pricing of [apex tiles §§5,8](apex_tiles.md#5-payment-by-a-dyadic-at-the-common-vertex) on the J interval. The common residue again recurs, so the resulting path or cycle realizes a dyadic.

In the second case write \(A\to\infty\) for a common lower bound on \(m_i/H\). In the current reference interval choose a dyadic class \(B\le m_i<2B\) with at least
\[
                  c_5 (J/H)\left(\sqrt{H/B}
                                      +1/\log(2n)\right)
\]
of its starts, for a sufficiently small fixed \(c_5>0\). These thresholds sum to at most a small constant times \(J/H\), by a geometric sum and the \(O(\log(2n))\) classes. In particular \(B\ge AH/2\). Use the first and last starts of this class as endpoints. The number u of its interior starts satisfies \(u/H^{2/3}\to\infty\) by (3) and
\[
                        uB\gtrsim J\sqrt{B/H}\gg J
\]
with diverging ratio. Vary only these u menus, holding all others at the reference. Their total width is \(\gtrsim uB\), summed excess cardinality \(\gtrsim u B/H^{2/3}\gg B\), and each width is at most \(2B\). The same primitive interpolation after division by g now costs \(o(uB)\). The reference distance is at most J and the endpoint cost discrepancy is \(O(B+H^{4/3})=o(uB)\). Thus we realize every integer on the recurring residue in an interval with lower endpoint \(o(uB)\) and upper endpoint \(\gtrsim uB\). This contains a dyadic of that residue by bounded multiplicative ratios between successive such dyadics.

The candidate prices may be distributed among \(O(\log(2n))\) powers. Different intervals use different bins including their two end bins and mutually disjoint connecting portions. Thus the real-label projection costs \(O(h\log(2n))\) intervals, impossible by (3). Hence there are only \(o(d/H)\) armed bins.

## 5. Unarmed bins

The logical case now follows from the sparse logical detour theorem on each unarmed good core, as in [apex tiles §6](apex_tiles.md#6-consequences). Each contains its original geodesic section. Its terminal maximum is at most \(C'H\) by the definition of logical good bins. Only \(o(H)\) logical stars have been lost by §3.

In the physical case almost all bins are good and unarmed. Their cores have only \(o(H)\) low sites and terminal minima \(H-1\). By the [damaged margin](damaged_margin.md) and [linear terminal theorem](linear_terminal_unbounded.md)
\[
                      m_i-2(H-1)\gtrsim m_i,\qquad
                              k_i\gtrsim m_i.
\]
All have \(g_i=1\). If a positive fraction have \(m_i/H\to\infty\), use a common dyadic class as in the second case of §4 with d instead of J. We get a full interval on the chosen bins with lower endpoint \(o(uB)\) and upper endpoint \(\gtrsim uB\), keeping the physical geodesic elsewhere. Its excess exceeds d eventually. Otherwise for an arbitrarily small fixed tolerance keep unarmed good bins with \(m_i\le C_2 H\) for sufficiently large fixed \(C_2\), losing at most that tolerance times \(d/H\) bins. Use their full menus and pay all remaining lengths at the geodesic. The same interpolation in step one costs \(O(H)\). Summing the signed margins proves \(E\ge\gamma d\) for absolute \(\gamma>0\) as in §6 of the previous proof. This proves the extension under (2).

In particular the physical version, with n an upper bound on order and \(n\le2N\), gives
\[
              E\ge c\,d-C\left(1+z+
                n^{5/8}\big((1+h)\log^2(2n)\big)^{3/8}\right).
\]
Use the estimate for the actual order, or use n in all inequalities. A violation for some smaller c and unbounded C gives (2) and \(z=o(d)\) by \(E\ge-d\), so the preceding conclusion applies.

[Arithmetic checks](check_apex_tile_rank.py) and [receipt](check_apex_tile_rank.txt) cover the exponents, crossing-preserving prefix and representative price counts only. This is not a proof of an absolute diameter bound or a check of the upstream comparison theorems.

## 6. Summing the inner counts over all provider components

We can do better than assigning the full original k to each inner pair in §1. Under its same assumptions,
\[
                          k\gtrsim \frac{b^{3/2}}{\sqrt{V\log(2b)}}.             \tag{6}
\]
Suppose this fails along a sequence. We have \(k\ge1\) eventually by the first count in [apex tiles §7](apex_tiles.md#7-a-one-apex-cardinality-estimate-without-a-packing-parameter). In fact that count implies \(V/(b\log(2b))\to\infty\), since
\[
                  b^2/V=o(b^{3/2}/\sqrt{V\log(2b)}).
\]
Consequently \(b/(k\log(2b))\to\infty\). Use \(T=\lfloor\kappa b/k\rfloor\) again and keep **distinct assigned feet** on the long components as follows.

The union of all feet of unmarked W with some proper price above T has order \(\gtrsim b\); §1 in fact charges only those actual P sites in discarding these W. Assign each of these sites to one such W touching it, then keep one assigned site \(x_W\) per used W. The tree count gives \(\gtrsim b\) remaining distinct W, as the original assignments number at most four per used W plus \(O(k)\) in total excess. In each retained W choose a proper passage of greatest length *starting at* \(x_W\), ending at another P foot \(y_W\). Its price \(b_W\) is at least half the unrestricted proper maximum: join \(x_W\) inside W to the first open hit on a maximizing route and continue by the longer part, unless that route already uses \(x_W\).

Choose a dyadic B with \(r\gtrsim b(T/B)^{1/4}\) of these records having \(B\le b_W<2B\). Indeed \(B\ge T/4\) and the sum of the displayed relative factors is bounded absolutely. Keep just this class. Let \(k_W\) be the number of different proper \(x_W,y_W\) prices minus one. The key bound is
\[
                             \sum_W k_W\lesssim B k .             \tag{7}
\]
For each price \(p\in[1,2B]\) take one realizing passage per W when available and different from the span, separating the cases \(x_W<y_W\) and \(x_W>y_W\). In each direction the assigned ends are distinct, different W have disjoint open interiors, and the length is fixed. The [short-changes bound](short_path_changes.md#1-bounded-changes-at-distinct-positions) applies to this selection at price p, costing \(O(k)\) records. At any W at most the one price equal to span was not charged, proving (7). There is no requirement to realize multiple prices simultaneously in W.

Strip the two end edges of each selected maximizing passage as in §1. Its interior pair has at most \(k_W\) excess choices. Apply the same automatic service theorem with \(O(b)\) deleted labels and parameter \(T'\). Thus for an absolute C, whenever \(T'\) exceeds the fixed threshold,
\[
                 rB\le C\{T'(Bk+b\log(2T'))+V/T'\}.
\]
Here \(r=O(b)\) and \(Bk\gtrsim b\) with \(\kappa\) fixed. The quantity \(rB/(Bk+b\log(2b))\) might not diverge at the chosen B. If it stays bounded on a subsequence, then
\[
    b(T/B)^{1/4} B\lesssim Bk+b\log(2b).
\]
The left side is \(\gtrsim bT\gg b\log(2b)\), so \(B^{1/4}k\gtrsim b T^{1/4}\), or \(B\gtrsim T^5\). We do not need to exclude that possibility. The private paths alone give
\[
     V\gtrsim rB\gtrsim b T^{1/4} B^{3/4}
        \gtrsim b T^4\gg b^3/(k^2\log(2b)),
\]
contradicting the assumed failure of (6). Otherwise restrict to the diverging case. Take \(T'=\lfloor c\,rB/(Bk+b\log(2b))\rfloor\le b\), for small c; the upper bound uses \(r\le b+1\). Absorb the first term and conclude
\[
 V\gtrsim \frac{r^2 B^2}{Bk+b\log(2b)}
      \gtrsim \frac{b^2\sqrt{TB}}{k\log(2b)}
      \gtrsim \frac{b^3}{k^2\log(2b)} .
\]
Again this contradicts the denial sequence, proving (6).

## 7. Consequence at five thirds

In (2) we may now use the stronger condition
\[
                 (1+h)n^{3/2}\log^{5/2}(2n)=o(d^{5/2}).          \tag{8}
\]
In particular fixed h permits \(n\le d^{5/3-\eta}\). In (3) choose instead
\[
   1+n/d=o(H),\qquad H^{3/2}\log^{3/2}(2n)=o(J),
                     \qquad J=o(d/((1+h)\log(2n))).
\]
At all good bins (6) gives
\[
        k_i\gtrsim m_i^{3/2}/(H\sqrt{\log(2n)})
                    \gtrsim m_i/\sqrt{H\log(2n)} .
\]
This replaces the denominator \(H^{2/3}\) of (4) by \(\sqrt{H\log(2n)}\). In §4 the interpolation loss in the first case is \(O(H^{3/2}\sqrt{\log(2n)})=o(J)\). In the second case \(u\gtrsim J/(H\log(2n))\gg\sqrt{H\log(2n)}\), with diverging ratio, just what is needed for \(o(uB)\) loss on the large-price class. In both cases \(H^{4/3}=o(J)\) still pays the endpoint allowance in §3. All other estimates survive, including the projection and §5. Thus for the physical conclusion at \(n\le2N\) we have
\[
                  \boxed{\,E\ge c\,d-C\big(1+z+
                         n^{3/5}(1+h)^{2/5}\log(2n)\big).\,}
\]
This last formula is a boundary-sensitive sufficient estimate, with no condition on the maximum terminal price. The logical result under (8) has the path-budget qualification in [apex tiles (2)](apex_tiles.md#1-results).
