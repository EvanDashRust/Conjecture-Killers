# Incomplete power service under a summed cap at the labels

30 December 2026 UTC. Written proof using the [rail count with common final arms](volume_spectrum.md#a-shared-final-arm), the [mark induction](volume_spectrum.md#an-induction-on-marked-positions), the [one-step comparison](unit_passage.md) and a form of [Vivian 403 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md#4-dyadic-capture-in-a-dense-genuine-two-track-band-using-only-exact-two-choices). The scale loss in the final density depends on a fixed exponent. No global maximum price times the number of labels is assumed small.

## 1. Data and conclusion

Use a real path X of n sites and a set Y of actual vertices outside X in a finite simple dyadic-free graph G of order at most the [one-defect minimum](terminal_comparison.md) N. At any subset of the X sites, called stations, take one path to a vertex of Y, with a specified power length \(a_i\) at station i. A power may be one or two. The endpoint is denoted \(y_i\) and the index i is the coordinate along X, from 0 through \(n-1\). If \(a_i>1\) assume also that the same station and endpoint admit two lengths differing by one. These alternatives need not include \(a_i\). Use private supports for all these options. Each meets X and Y just at the indicated ends. Different stations have disjoint supports except at a common endpoint in Y. The ambient path need not be longest.

Write \(D_y\) for an upper bound on the used prices at y, including the two supplementary options when needed. Use just the labels with stations. In particular no order bound on unused interiors is involved. Suppose, with fixed \(0<\alpha<1\), that
\[
                          \sum_{y\in Y}D_y\le n^{1-\alpha}.     \tag{1}
\]
Then for some \(c_\alpha>0\), at most \((1-c_\alpha)n\) stations occur, for all sufficiently large n.

This applies to genuine ordinary chain arms, including both leads. Each nonunit arm has an actual power option by the [single-arm comparison](hereditary_fans.md#2-two-consequences-of-a-repeated-hub) and a unit step in its whole menu. It is important that those prices are available at the **same actual endpoint** for that station. In the ordinary application several different stations can end at one label. A conflict between supports away from that label is not allowed.

## 2. A local menu from several stars on the same path

We first give the form needed in the proof. On a subpath of X take some groups of stations, one group per retained label. Fix one common power E on all their chosen paths, allowing the supplementary options as above. Require that each group at y has \(r_y\ge100D_y\) stations. Write \(s=\sum r_y>0\). Use only the retained stations and their paths between the subpath ends, keeping the subpath itself. Then the number of attained lengths minus one is at least \(c s\) for an absolute \(c>0\). Their difference gcd is one or two. If the subpath has b sites, every such price using the indicated options is at most \(2b\).

For this proof use only simple passages built by replacing path portions by the indicated two-arm turns at retained labels, never using any support at an intermediate site of a turn except for the two selected arms. One may use all traversals on the path and the subdivided stars having price E per arm. When a single star turn is used allow also either of the supplementary choices on either of its two arms. These conventions are hereditary on any subfamily of groups, and allow independent concatenation on disjoint subintervals. For example, equivalently work on the path with stars added, choose a simple route there in the graph treating each arm as a single edge, and then independently choose that edge's price. Every such route is simple in the physical graph. Since each used y contributes at most two arms, the total price is at most \(b-1+2\sum D_y\le2b\).

The gcd assertion holds in every nonempty subsystem. At \(E>1\) use one of the unit pairs on a turn. At \(E=1\) the three directed-coordinate differences from the three pair choices on three ordered stations at one label give two by adding the adjacent savings and subtracting the extreme saving, up to sign. Zero savings are harmless. Each group has extreme span \(S_y\ge r_y-1\), and taking its two outer arms gives a positive saving \(S_y-2E\ge S_y/2\). Choose disjoint closed spans greedily in decreasing length, giving simultaneous savings. Every omitted span lies in the threefold enlargement of one chosen span. Hence the total number of stations in a subsystem is at most 16 times the diameter of its savings divided by the gcd.

At a cut count the stations in the groups with sites on both sides. For each such group choose one leaf on the right and use all its left leaves to reach it through the group's y. This is a shared final arm of length E on all the crossings to that one leaf. All crossing prices are \(2E\). Thus the [common-price shared-final-arm estimate](volume_spectrum.md#a-shared-final-arm) gives a linear count of the left leaves by the whole subsystem's ordinary cardinality. Its same-Y turn uses the direct passage through y. Reflect to count the other leaves. This cut bound and the normalized diameter prove the assertion by [mark induction](volume_spectrum.md#an-induction-on-marked-positions), marking all retained stations. If some savings are negative, translate each local menu to minimum zero. Summing two disjoint subsystems still embeds up to translation, and the diameter and gcd are unchanged. This part uses no bound on the distance between two stations served by one label.

## 3. A collision at its own scale

Assume (1) and put
\[
                        L=\lceil\log_2(2n)\rceil,\quad
                        \eta=\alpha/10.
\]
Fix powers \(D\ge E\) and a dyadic S with
\[
                       2D\le S\le D n^\eta.
\]
Consider pairs of different stations with prices D,E and separation \(S-D-E>0\). For either assignment of the two prices to the ordered ends, the number of pairs is
\[
                            o(n/L^b)                            \tag{2}
\]
for **every fixed** \(b\ge1\), uniformly over these powers. The two arms and their intervening segment would give a cycle of length S if the labels were the same. Thus every pair provides an actual path of length S between two different labels, with open interior off Y. For \(D=1\) one uses only \(S\ge4\). With prices and order fixed, a given coordinate can occur at most once in each role.

To prove (2) suppose a positive multiple of \(n/L^b\) pairs survives. Call labels with \(D_y\ge D\) high. Their number h is at most \(n^{1-\alpha}/D\), and a D-price station necessarily has a high label. Any family of power paths of one fixed length at least two with both ends in a specified set of j labels and open interiors mutually disjoint and missing those labels has at most \(2j\) members. Indeed the projection is simple, since parallel paths close to a dyadic, and every dyadic of the projection lifts with a power multiplier. Its order is strictly below N, since the paths use additional sites, so it is 2-degenerate. We apply this only between distinct labels.

First discard pairs with both labels high. Take a maximal family with disjoint closed rail spans. The projection costs \(O(h)\) such choices. All spans have length at most S, so the discard costs \(O(Sh)\) pairs by the ordered coordinate rule.

Now the second label, the one at price E, is low. As long as possible select **two disjoint spans ending at the same low label**. Here disjointness means their rail spans are disjoint. Require disjoint rail spans across all selections and use a different low label for each selection. The two price-S paths concatenate through that low label into a price-\(2S\) connection between high labels. Equal high ends would give a physical dyadic, since the rail spans are disjoint and the low and high sets are separate. These connections have disjoint interiors off the high labels. Thus at most \(2h\) selections are possible. Discard all pairs whose spans meet the selected spans, at cost \(O(Sh)\). Temporarily enlarge the high set by the low labels used in the selections, charging **all** remaining pairs at those labels by the first projection, again at cost \(O(Sh)\). In total this is \(O(n^{1-\alpha+\eta})\), negligible.

For each surviving low label every two spans at it now intersect. Thus all its pairs lie in one interval of length at most \(2S\). This is the step which prevents paying the large price S once for each small label.

### Localizing the low labels

Take \(B=16S\). Use disjoint bins of B consecutive sites on X, varying the offset. A random offset, ignoring incomplete end bins for the moment, captures all the pairs at any one low label in one bin with probability at least \(1-2S/B\). Incomplete bins cost \(O(B)\) positions, negligible since \(B=O(n^{1-\alpha+\eta})\). Retain one successful choice with a positive fraction of the pairs. Drop every low label having fewer than \(100D_y\) surviving pairs. The loss is at most \(100n^{1-\alpha}\) by (1). No surviving low label is used in another bin, and every remaining low station has a distinct coordinate, because we fixed the price order.

At least \(c_1 n/(B L^b)\) bins have at least \(c_1 B/L^b\) pairs, for a suitably small positive constant \(c_1\) on the contrary sequence. Indeed a bin has at most B pairs. The menus of §2 for these bins use the low stations and their low labels only. Each has maximum at most \(2B\), difference gcd one or two and cardinality minus one at least \(c_2B/L^b\). We shall use one D-price station paired to one of those low stations as a closing arm in certain bins, leaving the rail in **those** bins straight. Every possible contact to a high label remains outside all the varying low-label menus.

### Building the physical progressions

Retain one residue of the good bin indices modulo three giving at least a third of their number. Thus there are straight gaps of length at least B between them. Let \(k=\lceil L^{b+3}\rceil\). Use every \((k+1)\)-st retained bin, starting at the first, as a designated station bin. Fix one D-price station there. There are
\[
                          m\ge c_3 n/(B L^{2b+3})
\]
such stations. In every gap between successive designated stations combine the k intermediate menus. At least half have the same gcd g, one or two. Subtract minima and divide by g on those menus. They have span at most \(2B\), difference gcd one, and at least \(c_2B/L^b\) elements in addition to the minimum. In fact \(B\gg L^b\) by the retained low label counts and (1): the total number of retained pairs is at most \(B |Y|\le B n^{1-\alpha}\). Thus [Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4) applies. For \(a=\lfloor c_2 B/L^b\rfloor\) we have \(k/2>2\lceil(2B-1)/(a-2)\rceil\) and \((k/2)(a-1)>2B+1\). Undo the translations and normalizations, take the even increments, and keep all other rail portions fixed. Thus each such gap admits one baseline and every even increment from zero to \(2B\).

Write \(F_i\) for cumulative baselines in order at the m designated stations, starting at zero. Successive differences are at least B by the unaltered parts. The total is at most \(2n\) by the upper bounds on the disjoint bin menus. For \(i<j\) we now have passages between the two high labels of lengths
\[
                        F_j-F_i+2D+2l,\qquad
                                0\le l\le B(j-i).              \tag{3}
\]
Each choice uses just the two high endpoint arms and the intervening modifications. Equal high labels give a cycle. The interior misses all high labels. Disjoint closed lists of consecutive station indices give mutually disjoint open supports off the high labels, including for all their low arms. Even if a low contact was needed earlier for a collision, it is now used only in its own bin, and neither arm of a collision is automatically used as part of (3).

### The angular count

Split the station list into groups of \(U=\lfloor n^\eta\rfloor\) successive stations. The incomplete group and groups spanning more than \(UB L^{2b+6}\) baseline units cost \(o(m)\) stations. There remain \(\Omega(m/U)\) disjoint groups. We include the short coordinate proof that each supplies a dyadic in (3).

In one group keep at least half of its indices in a single parity of \(F_i\). After subtracting the same origin before division, their distinct integer coordinates \(\lfloor F_i/B\rfloor\) fit in a half-open interval \([0,N_0)\) of dyadic length
\[
                U/2\le N_0\le4U L^{2b+6}.
\]
Write \(\rho\) for their density in this interval. It is at least \(1/(8L^{2b+6})\). Set \(\epsilon=\rho/(100\log_2 N_0)\) and let d be the least power at least \(32/\epsilon\). Within any surviving cell of length \(2P\) with \(P\ge d\), divide into \(2d\) equal bins. First discard the last \(\lceil\epsilon P\rceil\) candidates per coarse eighth of the cell, or all if fewer. Put \(r=\lfloor3\epsilon d/4\rfloor\). Pair bin j with bin \(j+d-r\) for \(r\le j<d\), numbering from zero. Any two remaining candidates in paired bins have coordinate difference between \((1-\epsilon)P\) and \((1-\epsilon/2)P\). The earlier has at least \(\epsilon P\) later original station indices still before the second, by the coarse-cell discards.

Such a pair reaches the dyadic BP. Indeed the rounding error in \(F_j-F_i\) from the coordinate difference times B is at most B, \(2D\le B\), and \(\epsilon P\ge32\). The baseline in (3) is even, at most BP, at least \((1-\epsilon)BP-B\), and the available width is at least \(2\epsilon PB\). Here i,j refer again to the station indices. All stations discarded for the coordinate count still have their full geometric roles.

If no pair exists, at most \(d+r\) of the \(2d\) bins survive in any cell. Their length fraction is at most \(9/16\). Recurse on occupied bins until the half-length is below d. On each level at most \(5\epsilon N_0\) candidates were discarded since \(\epsilon P\ge32\). Across at most \(\log_2 N_0\) levels this is at most a twentieth of the original candidates. The number of levels is \(\Omega(\log n/\log\log n)\), since d is bounded by a fixed power of L. Hence the final integer capacity is \(o(\rho N_0)\), impossible. This proves the dyadic assertion.

At each dyadic price project one such physical connection per group onto the high labels. A repeated end was already impossible. The number of prices is \(O(L)\) from (3), since all chosen subpaths lie in disjoint portions of X with at most \(2B\) cost on each B-site bin. Thus there are \(O(hL)\) groups. Yet
\[
         \frac{m}{U h L}
               \ \gtrsim\ \frac{n}{BU L^{2b+4} h}
               \ \gtrsim\ n^{\alpha-2\eta}/L^{2b+4}\ \to\infty .
\]
This proves (2).

## 4. Descending the price blocks

Let N′ be the number of stations. Use both maps \(R_i=i+a_i\) and \(V_i=i-a_i\). Within one map an equality between different indices gives one of (2) at twice the larger power. The only equality at equal price would use the same index. Thus after discarding \(o(n)\) stations both maps are injective, by summing (2) over \(O(L^2)\) options.

Partition the powers \(1\le a_i\le n^{1-\alpha}\) into at most \(J=\lceil2/\eta\rceil+2\) consecutive blocks of ratio at most \(n^{\eta/2}\). For each nonempty block use S equal to four times its greatest power. Any equality
\[
                            R_i=V_j+S                            \tag{4}
\]
with i in this block and j in this block or a lower one gives a collision of §3. In fact \(i-j=S-a_i-a_j>0\), and \(2D\le S\le D n^\eta\) for the larger price D at large n. The labels and the powers used for j are unrestricted below this block. Discard \(o(n)\) further stations to remove all such pairs by (2). A same-index equality was impossible.

Write N″ for the count after both discards. In a block with u stations and v stations strictly higher, its u first images and the \(N''-v\) shifted second images from its own and lower blocks are disjoint within an interval of at most \(n+O(n^{1-\alpha})\) integers. Thus
\[
                        u\le n-N''+v+O(n^{1-\alpha}) .
\]
Starting at the highest block, this gives \(N''\le(2^J-1)(n-N''+O(n^{1-\alpha}))\). Consequently \(N'\le(1-2^{-J})n+o(n)\), proving the claim.

The estimate uses the sum of the **individual label caps**. It is not a bound obtained by multiplying their largest cap by all the labels. We only claim a fixed unserved fraction, not one half. Genuinely different closures can use incompatible station choices, but every actual detected cycle uses a single compatible realization.

[Arithmetic controls](check_summed_cap_service.py) and [receipt](check_summed_cap_service.txt) cover the nested grids, image identities, low-label pairing geometry, angular rounding and fixed-depth density thresholds. They do not test the structural existence arguments or assert formal verification.
