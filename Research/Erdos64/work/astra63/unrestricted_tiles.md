# A logical circuit cannot be tiled cheaply, without a raw interval hypothesis

29 December 2026 UTC. Written extension of [the logical circuit cut](circuit_tile_cut.md) using [the order-based donor](donor_trim.md), [physical detour divergence](physical_detour_diverges.md) and [the physical unit comparison](physical_tile_cut.md). No lower bound on the signed interval excess of an individual slot is needed. In particular arbitrarily large through prices on the unselected part of the rim will be left available in full.

## 1. Statement and scale

Take any actual ordinary derivation strictly below the [one-defect order N](terminal_comparison.md) in the [usual physical convention](general_pole_geometry.md#physical-bodies-and-decomposition). Write \(M\ge3\) for the largest opened logical circumference increased to at least three. Let P be any upper bound, increased to at least three, on the sums of true slot maxima over all simple logical circuits in the opening under consideration. We can take the bound just for that opening. Set \(L=1+\lceil\log_2(2P+1)\rceil\).

Take a simple logical circuit C in the opening G, of r edges. Use any family of nonempty proper subarcs \(I_i\) of lengths \(t_i\le B\), \(B\ge1\), with pieces \(X_i\) exactly as in [the original tile cut](circuit_tile_cut.md#the-cut-inequality). Thus \(X_i\) is a connected logical subgraph meeting C exactly in \(I_i\). The pieces are edge-disjoint and have no shared sites except possible common consecutive endpoints of the arcs. For each piece count by \(z_i\) its arc ends, original marker ends and any sites missing an incidence of G. Write \(v=r-\sum_i t_i\).

Then for an absolute constant,
\[
                         r\le C_0\left(v+\sum_i z_i+B L^2\right).       \tag{1}
\]
This includes a dipole directly since then \(r=2\), so below work in a simple rigid opening. The constants are unevaluated. In particular the L used here is at the **physical price bound**, while B is a **logical length**. A polynomial price bound in M permits \(L=O(\log(2M))\). Independently [the earlier rounded bound](rounded_advances.md) permits \(L=O(\log^2(2M))\). The proof of (1) treats P as a given parameter and does not require a proof of polynomial pricing.

## 2. Splitting into logical blocks before pricing

In each \(X_i\) take the chain of its blocks and bridges between the two arc ends. Its edge set is the union of the paths between those ends. In particular every edge of the arc occurs, in order. A component hanging off the chain meets it at a single joint and contains a charged site off the chain. Otherwise it has its entire host stars behind one joint, impossible by 3-connectivity since both arc ends are outside that component. Mark the originally charged sites on the chain and each hanging joint. This costs at most \(z_i\) sites. All unmarked chain sites have their entire host stars in the chain.

Let \(n_i\) be the number of nonbridge blocks on this chain. Then \(n_i\le z_i+1\). Indeed each such block has at least one site other than its two passage contacts, by logical simplicity. If that interior contains no mark, it can have no host neighbor outside the block. Its only possible exterior neighbors are the two contacts. This is impossible whenever there is any further host site. At most one block could exhaust the host in this way. Different block interiors are disjoint. Also there are at most \(n_i+1+z_i\) bridges, since consecutive bridges have a marked joint between them. These bridge counts charge a single **logical** edge of the rim per bridge, regardless of the number of vertices inside its slot.

Use the individual nonbridge blocks as new pieces. Each has its own rim subarc and its own passage contacts. Charge the two contacts and all internal marks, writing \(z'_j\) for the number on block j. Their sum is at most \(\sum_i(2n_i+z_i)\). Their subarcs still have length at most B. On passing to them we have left uncovered only the original v edges and \(O(\sum z_i)\) further logical edges.

## 3. Large blocks

Fix once an ordinary donor of order a with terminal minimum m, with \(R=a/(m+1)\). As in [donor trimming](donor_trim.md#setup), a childless descendant in the original derivation is an ordinary bare leaf of absolutely bounded order by bare embedded loss. There is always such a body starting with the root. Thus a and \(R>2\) admit an absolute upper bound.

Restore every slot of a new block j in full. The expansion remains 2-connected. A deleted logical vertex leaves the rest of the block connected and the remaining parts of incident slots attached to their other ends. A deletion inside a slot leaves every surviving portion attached to a surviving pole, by the block-chain convention, and the original logical edge can be bypassed. All sites outside the \(z'_j\) charges have physical degree at least three, as full logical stars are present and the internal sites of a slot have their full incidences. This remains valid at identifications.

Let \(A_j\) be the actual menu between the two passage contacts, with minimum \(d_j\) and maximum \(b_j\). Write \(s_j\) for the new logical subarc length. We have \(s_j\le b_j\le P\). Indeed any passage projects to a simple logical path using whole slots and closes along the complementary old rim. Even if the complement is a single edge, it is outside this block's subgraph by the original piece assumption. Thus the upper bound is by a simple logical circuit.

For a sufficiently large fixed \(J_0\), retain only blocks with \(b_j>J_0z'_j\). The total uncovered logical length W is still at most \(v+O(\sum z_i)\). Every retained block satisfies
\[
  b_j-Rd_j\ge b_j/2,\quad A_j\text{ has a unit change},\quad
       |3A_j-A_j|-1\ge b_j/(200000\,\ell(b_j)),
       \qquad\ell(H)=1+\lceil\log_2(H+1)\rceil .                 \tag{2}
\]

In fact [physical detour divergence](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) in its additive form gives \(d_j\le\epsilon b_j+C_\epsilon(z'_j+1)\). Take \(\epsilon\) small compared with the reciprocal of the fixed upper bound on R. For the unit change apply [the through-core unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), since the core has at least \(b_j+1\) vertices. For the signed count apply [linear signed growth](linear_signed_count.md), increasing \(J_0\) to absorb the \(5z'_j+1\) term. These are comparisons on the expanded blocks themselves, which are strictly below N. The high-ratio test could not have been made on an arbitrary long bridge chain with a single charge for its two ends.

## 4. A true-cost inequality for any subset

Let S be a subset of the retained blocks with \(b_j\le H\) on S, for a positive integer H. Put
\[
                B_S=\sum_S b_j,\quad D_S=\sum_S d_j,\qquad
                V_S=r-\sum_S s_j,\quad E=2^{38}H\ell(H).
\]
Then
\[
                   B_S/2\ \le\ B_S-RD_S
                      \ \le\ (R-1)V_S+(R+1)E+3a .             \tag{3}
\]

Use the [explicit interval loss](route_trim.md#an-explicit-interval-loss) as in [the original tile argument](circuit_tile_cut.md#arithmetic-with-full-menus). Its hypotheses are supplied by (2). The selected sum contains all integers from \(D_S+E\) through \(B_S-E\). If the interval is empty the desired upper bound is immediate from \(B_S-D_S<2E\). Otherwise cover **every other rim edge** by its original slot, including edges of the arcs of blocks not in S. Unpack only these outside slots into k raw bodies and u actual units. Then \(u-k\le V_S\), by the number of actual leads on each, also for bare edges.

Every price in
\[
             u+\sum_{\rm outside} A_i^{\rm raw}
                                      +[D_S+E,B_S-E]
\]
is a genuine simple cycle length. All interiors of the selected supports miss one another and the rest of the rim. Shared endpoints are only used in the consecutive order on the circuit, including the two-arc case. Distinct slots have disjoint interiors, and the true cost zero for an identification is unchanged. One can keep the whole bodies of the outside slots and take all selected maxima simultaneously. This accounts for at least \(\sum_{\rm outside}(|Y_i|-1)+u+B_S\) physical sites, where \(Y_i\) is the ith outside raw body. This is precisely the order check of [the general donor inequality](donor_trim.md#a-version-independent-of-slot-boundaries), with even the untrimmed selected maximum available for the check. Thus
\[
                   (B_S-E)-R(D_S+E)\le(R-1)V_S+3a ,
\]
as claimed. No copies of a large menu were inserted into an original slot.

## 5. Summation and the surviving family

In fact one may discard a further \(O(L^2)\) of the retained blocks, of greatest maxima, after which
\[
                      \sum_{\rm remaining} b_j
                              = O(W+B L^2).                    \tag{4}
\]
This implies (1), since each discarded arc costs at most B and on the rest \(s_j\le b_j\).

First use (3) with \(V_S\le r\). Up to \(T=\max(1,\lfloor r/L\rfloor)\), the summed maxima are \(O(r)\) when \(T\ge2\). If \(T=1\) no retained block occurs there. In each shell \(U<b_j\le2U\) above T the number is \(O(r/U+L)=O(L)\). There are \(O(L)\) shells, proving that \(O(L^2)\) removals leave total maximum \(O(r)\).

To bound r itself use \(T'=\lceil C_4 B\rceil\) with a sufficiently large absolute \(C_4\). In shells above \(T'\), (3) again gives \(O(r/U+L)\) members per shell, with constants independent of \(C_4\). Therefore the total logical length Y on this tail satisfies
\[
                           Y\le C_5(r/C_4+B L^2).
\]
Use (3) on the retained blocks up to \(T'\) with \(H=\min(T',P)\), rounding P to an integer if needed. This time \(V_S=W+Y\) exactly, so
\[
        r-W-Y\le B_S\le 2(R-1)(W+Y)+O(C_4 B L).
\]
Choose \(C_4\) so that \(C_5(2R-1)/C_4\le1/2\). This proves \(r=O(W+B L^2)\), completing (4) and (1).

## 6. Consequences

All the [routing deductions after the circuit cut](circuit_tile_cut.md#forced-long-spans-at-many-distinct-sites) are purely logical consequences of (1) with this same L. In particular when \(r/L^2\to\infty\), choose \(B\asymp r/L^2\) with a sufficiently small fixed coefficient.

* At \(\Omega(r)\) distinct rim sites there are proper ears of cyclic span \(\Omega(r/L^2)\). This remains true after removing an off-rim set with \(o(r)\) distinct exterior neighbors. The tips at the far end and the ear interiors may be repeated.
* In a partition of the rim vertices into consecutive classes of at most B sites, with \(o(r)\) classes, there are \(\Omega(r)\) **edge-disjoint** crossings in G minus the rim edges. Indeed the original nonzero-path test gives an edge cover of size at most twice the packing. Its deletions and the class breaks would be the only losses in (1) besides the two marker ends.
* For bounded maximum logical degree the vertex version gives \(\Omega(r)\) vertex-disjoint ears of cyclic span \(\Omega(r/L^2)\), with constants depending also on the degree bound.

For arbitrary degrees these statements alone do not turn the edge packing into private crossings or force a dyadic in a remaining dense family. In particular the variable widths used inside the selected blocks in (3) are not assumed on any given arm from a common high-degree site.

[Finite controls](check_unrestricted_tiles.py) and [receipt](check_unrestricted_tiles.txt) check the bridge count, donor inequalities and the shell estimates. These are written results with separate finite and earlier computer-assisted dependencies.
