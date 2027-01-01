# Shared incidences pay for large slots that miss the interval test

1 January 2027 UTC. This charges the obstruction to the [partial logical region theorem](../../astra63/marked_slot_loss.md) back against **physical** degree deficiency. No assumption of a common apex, bounded degree, or survival of connectivity after deletions is needed. The fixed-cutoff version in §6 has an effective coefficient via the marked-region search. The stronger series version uses unevaluated constants.

## 1. Quantities and conclusion

Use \(G,n,N,U,u,B,b,d,D(U),S(U)\) as in [shared pressure](shared_pressure.md#1-actual-regions) and [one-defect comparison](../../astra63/terminal_comparison.md#exact-reduction). In particular \(|G|\le n\), with either minimum allowed to be infinite. The count \(b\) uses the distinct exterior sites of U in G. Write \(v=u+b,\ D=D(U)\) and \(a=93/94\). Recall the [finite local estimate](shared_strict.md)
\[
                         3D\le a u+4383b+89d.                   \tag{1}
\]

For an integer J and \(\lambda>0\) let \(L(J,\lambda)\ge1\) be any valid constant such that
\[
                 \ell\le L(J,\lambda)(1+\#\text{marks})
\]
in the partial logical region theorem at maximum-price cutoff J and required interval excess \(\lambda p\). Here \(\ell\) counts logical sites. All marks and ordered contacts are in the actual graphs of that theorem. Use the same constant across all graphs satisfying its hypotheses.

There exist absolute \(\lambda,\eta,c>0\) as in §4. Put
\[
     L_j=L(2^j,\lambda),\qquad
     W_R=\sum_{j=8}^R 2^{(1+\eta)j},\qquad
     P_R=\sum_{j=8}^R 2^{(1+\eta)j}/L_j .
\]
For every finite \(R\ge8\), when \(v<N\) we have
\[
 \boxed{(3+cP_R)D\le a u+4383b+89d+
                     3cP_Rd+4cW_R(4+2b+d).}                     \tag{2}
\]
At arbitrary \(v\le n\) this gives
\[
                  D\le\frac{a}{3+cP_R}u+
                  O_R\big(b+d+v^{2/3}\ln(2v)\big).             \tag{3}
\]
Only nonempty U are needed here. Three consequences follow.

* At an unrestricted minimum there is a fixed positive vertex expansion rate on every nonempty side of order at most half with \(e(U)-S(U)/2\le(251/188+\epsilon_0)u\), for some absolute \(\epsilon_0>0\). This includes equality at the old endpoint \(251/188\). Section 6 gives a computable rate, requiring a finite search that has not been run.
* For arbitrary sets of \(o(n)\) high vertices at growing unrestricted minima with edges minimized second, their sum of degrees is at most \((31/94-\epsilon_1)n\) for some absolute \(\epsilon_1>0\).
* If \(P_R\) is unbounded, every \(U\) with \(u\to\infty\) and \(b+d=o(u)\) has \(D=o(u)\). In particular the whole degree distribution of the unrestricted edge-minimized graphs would then be uniformly integrable. No divergence is established. A positive asymptotic incidence fraction at a vanishing fraction of high sites requires **convergence** even when the \(L_j\) are the smallest valid constants above. This is a restriction on the rate needed of the logical theorem, with no requirement to settle every large interval test.

The order guard in the partial logical theorem is strict. Neither (2) nor the proof uses a measured rate at the ordinary minimum in place of that guard.

## 2. A single logical region

First \(v<N\). Form \(X=G[U\cup B]\). Mark B and the d ambient low sites, padding to at least three sites when possible. Let z be the resulting number, at most \(b+d+3\). When fewer than three sites exist mark all, and handle (2) directly from \(D\le3u\), \(P_R\le W_R\), and (1).

Compress the inclusion-maximal nonempty connected unmarked sets with at most two distinct exterior neighbors, as in [the contact proof](../../astra63/folded_boundary_loss.md#3-one-successful-fold) without its upper size restriction.

* A side with fewer than two contacts is impossible by the strict one-defect comparison, pruning a possible leaf contact. Two intersecting unmarked sides would have union with at most two contacts by submodularity, since their intersection needs at least two. Adjacent disjoint sides also have at most two exterior sites in their union. Thus the maximal sets are disjoint and nonadjacent.
* Keep the remaining sites as anchors. At each unordered pair of anchors put **all** open sides at the pair and any direct edge there in a single physical slot. Either end has at most two incidences in this whole slot. Otherwise, with that end full, the opposite one is the sole possible defect after pruning a possible leaf. The [block-chain argument](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) shows that a nonbare slot consists of ordinary two-port blocks in series, allowing leads and identifications. There is no part attached at one joint away from the chain. Every open site has its entire star. The logical graph is simple.
* Every nonempty set of unmarked anchors has at least three logical exterior neighbors. Otherwise restore its incident open parts. Any connected component containing a chosen anchor would be a larger unmarked side, or a missed such side. Every subgraph of the logical graph is 2-degenerate. A subgraph of minimum degree at least three would restore, using all its slots, to a true graph of minimum degree at least three on fewer than N sites.

Let \(\ell\) be the number of anchors. Every incidence from U to B is at a slot with a B end. A slot with both ends in B costs at most four, and every other slot at most two. There are at most \(2\ell\) edges and at most \(2b\) with both ends in B. Thus
\[
                       D\le4\ell+4b+3d.                          \tag{4}
\]
The extra term at b will be absorbed by the marked charge. In the single-apex case \(D-3d\le2(\ell-1)\), when all the outside edges go to that one label.

## 3. Removing large slots at two different places

Fix the positive \(\lambda\) for now. For each logical edge e let \(p_e\) be its largest genuine physical transit price. Call a slot bad if its transit lengths contain no integer interval \([l,r]\) with \(r-2l\ge\lambda p_e\). Let \(k_j\) count bad slots with \(p_e>2^j\). Remove these edges with all their interiors, mark their poles, and retain all anchors. Every unmarked star remains full, the three-neighbor test off the new marks persists, and the physical graph is a subgraph of X. All remaining edges have precisely the slot data needed for the partial logical theorem. Consequently
\[
  k_j\ \ge\ \frac{\ell}{2 L_j}-\frac{1+z}{2}
      \ \ge\ \frac{D-3d}{8L_j}-\frac{1+z+b}{2}.               \tag{5}
\]

For a separate application of (1), remove only the **open parts** of the \(k_8\) bad slots in the actual graph X. Write w for the number of removed sites, all in U. The new interior \(U'\) has order \(u-w\), boundary size at most b in the remaining graph, and at most \(d+2k_8\) low sites there. Indeed only the two anchors of a removed open part could lose edges. The initial deficit in the removed part was at most its number of edges into B, since all its sites were full in X. This is at most four per slot. The deficits at retained U sites can only increase on passage from U to \(U'\). Hence
\[
       3D\le a u+4383b+89d-a w+190k_8
          \le a u+4383b+89d-(a-190/256)w .                      \tag{6}
\]
Here \(w\ge256 k_8\) since \(p_e>256\). It is essential to pay for **both** possible new low anchors before taking the saving. We may retain all edges between retained sites in this application of (1), even a direct edge omitted in the logical test.

Already (5) at 8 and (6) give a strict margin at a fixed cutoff, for **any** fixed positive \(\lambda\). No path moment is needed for that assertion.

## 4. Simultaneous payment at all cutoffs

The following is useful specifically on a bad slot. Apply [the interval calculation on one chain](../../astra63/terminal_forest_boxes.md#4-intervals-on-the-clean-chains). Its single-chain argument uses no upper bound on the number of low sites outside the slot. In a nonbare slot let \(p,d_*\) be the true maximum and minimum, and let M be the largest transit maximum of a constituent nonbridge block. There are absolute positive \(c_1,C_1,C_2\) such that
\[
                    p-2d_*\ge c_1p-C_1,
\]
and the chain offers an interval \([l,r]\) with \(l-d_*\le C_2M,\ p-r\le C_2M\). This uses the unit and cardinality results at each ordinary block and integer interpolation on the private serial choices. An actual through path is obtained for each length in the interval. A direct edge in parallel with an open part belongs to its own nonbridge block together with the alternative passages.

Take \(\lambda=c_1/2\). Badness implies \(c_1 p/2<C_1+3C_2M\), so \(M\ge c_2p\) for an absolute \(c_2>0\) by decreasing it also for the bounded prices. This block is 2-connected, with just two bivalents and order strictly below N. Use [one path in a block](../../astra63/block_path_power.md#1-statement) on a maximizing path in the block. Its order is at least \(c_3M^{1+\eta}\) for some absolute \(c_3,\eta>0\). Decreasing \(c_3\) pays for deleting the two poles from this count. In particular the **open** part of each bad slot with \(p>256\) has at least \(c_4p^{1+\eta}\) sites for a fixed \(c_4>0\), irrespective of whether the logical edge is a bridge.

The open parts are disjoint. Summing the geometric series below each price gives, for an absolute \(c_5>0\),
\[
                    w\ge c_5\sum_{j=8}^R 2^{(1+\eta)j} k_j .
\]
Combining with (5) and (6), and writing \(c=(a-190/256)c_5/8\), gives (2) with \(1+z+b\le4+2b+d\) in its last term.

## 5. Extending to either order minimum

When \(v\ge N\) invoke [the physical partition](expander_partition.md#1-partition-statement) on X, of order \(v\le n\le2N-1\), marking B and the d low sites in U. Use \(s=\lfloor v/4\rfloor\), treating bounded v directly. Each private part \(I_i\subseteq U\) has its full star, with actual exterior \(A_i\subseteq Y\), and \(|I_i|+|A_i|\le s<N\). We have
\[
          |Y|+\sum |A_i|=O\big(v^{2/3}\ln(2v)+b+d\big).
\]
Apply (2) to every nonempty \(I_i\) with its actual exterior. Its low count is zero. The term 4 per group costs at most four times the total number of exterior labels counted with multiplicity. Indeed an empty exterior would give a full smaller witness. Now \(D(U)\le3|Y|+\sum_i D(I_i)\), since every internal degree at a private site could only decrease. This proves (3). The error \(v^{2/3}\ln(2v)\) can be replaced by \(v^{1-a'}\) using the [strict exponent](expander_power_partition.md#1-result) \(a'>1/3\) there.

For the fixed expansion assertion put \(b_*=a/(3+cP_8)<31/94\) and take \(\epsilon_0=(31/94-b_*)/4\). The degree sum implies \(D\ge(31/94-2\epsilon_0)u\) in the stated regime. The coefficient strictly exceeds \(b_*\). Thus (3) gives a positive boundary fraction for large u (one may first assume \(b\le u\)). Small u use connectivity and \(u\le n/2\). For the high-degree assertion take \(U=V(G)-H\) with H high, as in [the initial degree identity](shared_pressure.md#1-actual-regions). Each incidence counts in \(D(U)\). If \(P_R\) diverges, take the upper limit of (3) at each fixed R first, then let R increase. For uniform integrability use the total degree bound \(4n\) to see that any nonvanishing tail at rising thresholds would be carried by \(o(n)\) high vertices.

## 6. A computable improvement at the fixed cutoff

Use \(M=M(256)\ge1\) from [the finite marked-region search](radial_rank_cutoff.md#3-two-finite-order-functions), increasing it to at least one. It bounds logical order per padded mark with **all** slot maxima at most 256. The integer M is computed ahead of the graph order. The same hypotheses hold in §3 after removing every slot with maximum above 256 and marking its ends. Thus (5) at 8 holds for these removals with \(L_8=M\), as does (6). This also corresponds to \(\lambda=1\), since a slot with positive minimum can never meet the excess test at that rate. Put
\[
 A=256a-190,\quad r=A/(8M),\quad
 \beta=\frac{a}{3+r},\quad \mu=31/94-\beta>0,
 \qquad T=2^{340012}.
\]
The finite estimates give
\[
 (3+r)D\le a u+(4383+A)b+(89+3r+A/2)d+2A\qquad(v<N).
\]
Here \(A<64,\ r<8\), and \(b+d\ge1\) since a closed full nonempty set contradicts \(v<N\). Consequently
\[
             D\le\beta u+1525(b+d)\qquad(v<N).
\]
At \(v\ge N\) repeat §5. For \(v\ge 8,\ s=\lfloor v/4\rfloor\) the partition charge is at most \(2^{340001}(v^{2/3}\ln(2v)+b+d)\). The sum over the groups costs at most 1525 times this bill, including the old sites in Y, which each cost at most three. Bounded v are immediate. We have at every order
\[
                  D\le\beta u+T(b+d+v^{2/3}\ln(2v)).             \tag{7}
\]

Thus with \(u_0=\lceil\max\{2^{100},(8T/\mu)^6\}\rceil\) the expansion in the first assertion of §1 holds at \(\epsilon_0=\mu/4\), with rate \(1/u_0\). Indeed \(d=0\), and we may assume \(b\le u\). For \(u\ge u_0\) the logarithmic term is at most \(2u^{5/6}\), using \(\ln(2v)\le v^{1/6}\). The lower bound \(D\ge(\beta+\mu/2)u\) then gives \(b\ge\mu u/(4T)\). Smaller sides use \(b\ge1\). Also every set H of high sites in the edge-minimized case with \(n\ge u_0,\ |H|\le\mu n/(4T)\) has
\[
                        \sum_{x\in H}d_G(x)\le(31/94-\mu/2)n
\]
by (7) on the complement.

In particular if the internal density condition holds on all sides at the ordinary minimum, [the finite expansion upper bound](expander_finite.md#1-the-finite-result) gives \(n<(2^{16670}u_0)^6\), since \(\lceil\log_2(2n)\rceil\le2n^{1/6}\) beyond that threshold. This is only a conditional ceiling. Neither the prerequisite finite computation of M nor the internal density hypothesis is established by this deduction.

## 7. Alternative profile with all slots and just the cutoff search

The computable constants \(M(2^j)\) also suffice to test convergence with an exponent greater than one. Here an asymptotic conclusion suffices. Suppose some sides have \(D\ge\rho u\), \(b+d=o(u)\), \(u\to\infty\), for fixed \(\rho>0\). First suppose \(v<N\). Then \(\ell\ge\rho u/5\) eventually by (4). At each fixed j the number \(k'_j\) of **nonbridge** logical edges with \(p_e>2^j\) satisfies
\[
              k'_j\ge \ell/(2M(2^j))-O(1+z).
\]
Indeed (5) applies to every edge above the cutoff. There are at most \(2z\) bridges by [the forest proof](../../astra63/packing_circuit_cost.md#application-to-sparse-damage-with-physical-prices), since any node of degree at most two after contraction of the bridgeless pieces contains a mark by the three-neighbor test.

For each nonbridge slot with price above 256 select the open interior of a maximizing passage. The selections are vertex-disjoint. **Each lies in a block of X**, because one simple logical cycle containing its edge can be realized with this passage. A different cycle may be used for every justification. The [all-scale path estimate](../../astra63/all_scale_paths.md#1-the-result) applied once to these paths in X bounds the sum of their order moments of exponent \(1+\eta'\), clipped at \(1/((1+z)/v+1/N)\), by \(O(v)\) for some absolute \(\eta'>0\). The clip tends to infinity. For every fixed R, summing over the finitely many thresholds gives
\[
                       \sum_{j=8}^R 2^{(1+\eta')j}k'_j\ll v ,
\]
with absolute implied constant, for all sufficiently late members depending on R. Use \(|P_e|=p_e-1\ge 2^j\) on a counted path and sum the geometric series below its clipped order. The lower bound on \(k'_j\), divided by u before taking the limit, proves
\[
                     \sum_{j\ge8} \frac{2^{(1+\eta')j}}{M(2^j)}
                                      \ll 1/\rho .               \tag{8}
\]
If \(v\ge N\), use §5. The private groups account for \(D-o(u)\) in summed deficits, and their exterior bill is \(o(u)\). Those above any sufficiently slowly decreasing fraction of exterior to private order cost \(o(u)\) private sites. A remaining group has relative deficit at least \(\rho/2\), relative exposure tending to zero and order tending to infinity, since its exterior cannot be empty. Apply the strict-order argument to these groups. This proves (8) without the restriction on v.

Even excluding all concentration would leave the case of a nearly cubic interior with a genuinely small vertex boundary. The pressure estimate alone gives no vertex ceiling.

[Accounting controls](shared_fold_check.py) and [receipt](shared_fold_check.txt) test 25,000 rational partial-sum inequalities. These are numerical ledgers, with no assertion that their sample costs or constants come from physical graphs. The logical theorem and the two-port inputs are written dependencies.
