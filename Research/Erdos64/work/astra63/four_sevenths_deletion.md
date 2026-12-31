# A four-sevenths signed distance error with common deleted labels

31 December 2026 UTC. This improves the aggregate and single-pair exponents using [the positive-ladder volume bound](apex_ladder_volume.md), [residue shortening](residue_prefix.md) and a price-class split. The measurement is before restoring any deleted site. At a high maximum the proof uses groups of a prescribed **number** of bins of that scale, allowing their intervening shortest travel to be irregular. A single bound on the maximum of the whole terminal problem is unnecessary.

## 1. Statement

Use the [aggregate setup](aggregated_signed_distances.md#1-result). In a finite simple dyadic-free graph of order \(n\le2N\) delete h sites Y. Take m distinct components of the remainder with one pair of distinct terminals per component. Count degree-below-three sites z in those components **before** deletion. Write \(d_i\) for each actual distance after deletion, \(E_i\) for the maximum of \(b-2a\) over integer intervals \([a,b]\) in its simple terminal price set. Put
\[
                   r=1+h+m,\qquad
                   L=\log(2+n/r).
\]
There are absolute \(c,C>0\) such that
\[
                \sum_i(c d_i-E_i)_+
                          \le C\{z+n^{4/7}r^{3/7}L^{18}\}.                \tag{1}
\]
Thus at any fixed number of arbitrary vertex deletions a distance much larger than \(z+n^{4/7}\log^{18}(2+n)\) forces a positive signed excess of proportional size. All coexisting tests in (1) may use the **same** label set when accounting for degrees. No site of Y is available on any measured path. A test with prescribed exterior edges uses the trimming rule of [the aggregate setup](aggregated_signed_distances.md#1-result), costing \(O(m)\) additionally.

We prove that for \(D=\sum_i d_i\to\infty\),
\[
               z=o(D),\qquad rn^{4/3} L^{42}=o(D^{7/3})
           \quad\Longrightarrow\quad
               \sum_i E_i\ge\gamma D                            \tag{2}
\]
eventually, with \(\gamma>0\) absolute. Then restrict to positive losses in (1), with \(c<\gamma\), and use \(E_i\ge-d_i\) as in the aggregate setup. Passing to fewer components only decreases the scale up to an absolute factor, since \((r')^{3/7}\log^{18}(2+n/r')\ll r^{3/7}\log^{18}(2+n/r)\) for \(1\le r'\le r\). For h zero an isolated auxiliary label may be used in the individual bins.

## 2. The bins and their actual maxima

Choose an integer H with
\[
             1+n/D=o(H),\qquad r H^{4/3} L^{42}=o(D).                    \tag{3}
\]
This is possible by (2), since \(D\le n\). Use \(\ell=\log(2+H)\le O(L)\). In particular \(H\to\infty\). Use the distance bins in the separate components and restore their contacts to Y folded to one label per bin as in [the aggregate argument §2](aggregated_signed_distances.md#2-geodesic-bins). For precision, in each component partition the levels from one terminal into bins of H successive integer levels, choosing shifts by averaging. Keep the full bins on one geodesic, and on their levels the components containing their geodesic segments. Charge both ends, original losses and both boundary levels. These marks sum to \(O(z+n/H)=o(D)\). The uncovered length including edges between full bins and partial ends totals \(O(mH+D/H)=o(D)\).

The orders including at most one temporary vertex per bin sum to \(O(n)\). Discard \(o(D/H)\) bins to ensure uniform \(o(H^2)\) folded orders and \(o(H)\) marks, using (3) with tolerances tending slowly to zero. These orders are strictly below N, since \(H^2\) need not be small relative to n but the individual bins can also be required to have order below \(n/4\) by discarding \(O(1)\) more. The \(o(H^2)\) condition follows from \(n=o(DH)\).

Discard all failures of the one-label folds. Every duplicate edge or new dyadic gives a power between two **different** Y sites with open part in its own bin. The price is at most \(H^2+1\) eventually. At each price the projected graph on Y is simple by doubling, and dyadic-free by lifting cycles. Its order \(h=o(n)\) is below N so it has at most \(2h\) edges by the one-defect comparison. The failures therefore cost \(O(h\ell)=o(D/H)\) bins. This argument never uses one fold as a physical closure for another. A good bin with no Y incidences can use a single isolated auxiliary label for its local calculations.

Let A be a remaining bin's actual terminal menu avoiding the label, \(a=H-1\) its minimum by the distance coordinate, \(b\) its maximum and \(g=\gcd(A-A)\). With absolute positive constants,
\[
       H-1\le b\le H^2,\qquad b-a\ge c_0 b,\qquad
       |3A-A|-1\ge c_0 b/(H^{1/3}\ell^{40}),\qquad 1\le g<2000.                 \tag{4}
\]
The signed cardinality is [the positive-ladder volume bound](apex_ladder_volume.md#1-the-theorem), since the folded order is \(o(H^2)\), the marks are \(o(H)\), and \(b\ge H-1\). Translation and reflection of the menu preserve this count. The spread and gcd are [the per-bin estimates](apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin). They need only the order \(o(H^2)\), the marks \(o(H)\) and \(a=H-1\). In particular the large-gcd image argument on its chosen passage uses total physical arm length \(o(H^2)\), so all but \(o(H)\) offers are short on its scale. No assumption \(b=O(H)\) is used.

## 3. A short arm or a full signed margin

Work with the terminal core in each such bin. Mark its original losses and the joints of any omitted parts containing original losses. As in [apex tiles §3](apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin), an unmarked internal core bivalent can use a direct incidence or an unmarked private decoration to the folded label. A part hanging at one joint without either a mark or a label contact would contradict N after restoring its joint, pruning a possible leaf. These decorations are disjoint off that label and each meets the core only at its base.

Discard for this test every chosen decoration with more than H open sites and mark its base too. This costs \(o(H)\) further marks by the bin's volume. The bare core itself has not changed. Call the bin armed when any decorated bivalent remains. By [bounded-modulus service](damaged_gcd_service.md#bounded-modulus) it has a through traversal of length \(b'\in A\) with a private off-route arm to the label, of power price p satisfying \(2^{\nu_2(g)}\mid 2p\). The distance alternative there is impossible since \(a=H-1\) and the exception count is \(o(H)\). The arm uses a final decoration or direct edge. We shall need only an arm price c with
\[
           c=O(b),\qquad 2c\equiv 2p\pmod g .                  \tag{5}
\]

Here is the residue shortening of the apex-tile rank argument. If the arm begins with a nonempty bare prefix from a site x of the traversal to a decorating base w, let W be the component of the bare core off the traversal containing w. It has a neighbor on that traversal besides x by the through property. Keep W with its incidences to x and attach a temporary sink at all its other incidences to the traversal, merging repeated sink edges. This is a through network with poles x and the sink. Indeed every component after one interior deletion sees one of the poles, since a part attached at only the deleted site could not lie on a terminal path of the original core. Deleting either pole leaves a connected graph. Every through path in this temporary network has length at most b, since it substitutes for a portion of the original traversal between different contacts. By [residue prefixes](residue_prefix.md#a-through-network) the x,w prefix can be replaced within \(W+x\) in its own residue modulo g at cost at most \(4gb\). Restoring the same final decoration costs at most \(H+1\). This proves (5), also for an empty prefix. These are actual paths in the bin, except for the final label which unfolds by the chosen real incidence. In particular c itself need not be a power. The resulting arm misses its own traversal except at its start.

If the bin is unarmed, the terminal core has only \(o(H)\) internal bivalents. Every internal core site has degree at least two. By [the unit change for a through core](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [the damaged margin](damaged_margin.md) applied to this core,
\[
                   g=1,\qquad b-2a\ge\lambda b                 \tag{6}
\]
with an absolute \(\lambda>0\). Here all degree losses including terminal penalties amount to \(o(H)\). In particular the bin need not be free of all actual Y contacts to be called unarmed.

## 4. The armed comparison

We claim that only \(o(D/H)\) bins are armed. Suppose a fixed positive fraction are armed, and fix their traversals and arms. Along each geodesic measure positions from zero. Let \(F_i\) be the first position of bin i, \(x_i\) the prefix length on the chosen traversal to its station, and \(c_i\) its arm price. Keep a fixed positive fraction with common g and common residues
\[
                       F_i+x_i\bmod g,\qquad c_i\bmod g.
\]
These are at least \(\rho D/H\) starts for some fixed \(\rho>0\). The order and the choice of zero matter only within each one component.

For starts \(i<j\) in the same component use the first arm, the first traversal suffix, the intervening geodesic, the last traversal prefix and the last arm. Its length at the intervening minima is
\[
          Z_{ij}=F_j-F_i+(b'_i-a)-x_i+x_j+c_i+c_j .             \tag{7}
\]
This has the common residue \(2c_i\bmod g\), since \(b'_i-a\) is divisible by g. It recurs among arbitrarily large powers by (5) and periodicity modulo the odd part. At sufficiently high scale any interval \([P,K_0P]\) contains such a dyadic, with a fixed \(K_0\) independent of the data since \(g<2000\). The path is simple if the final labels differ. For coincident labels it gives a genuine cycle. If the maxima of the two endpoint bins are at most \(2B\), for \(B\ge H/2\), then
\[
                        |Z_{ij}-(F_j-F_i)|=O(B).
\]

On any sublist of u strictly intervening chosen bins with \(B\le b<2B\), hold all other portions at their geodesic costs. The possible increments on those u include **every multiple of g** between
\[
                      C_0 B J_0,\qquad c_0 uB-C_0 B J_0.        \tag{8}
\]
In fact the upper limit can be their full summed diameter minus \(C_0 B J_0\), where
\[
                               J_0=H^{1/3}\ell^{41}.
\]
Here is the interpolation in detail. Translate the minima to zero and divide each set by g. The resulting \(A'_i\) generate the integers. Their widths are at most \(2B\). For any \(2\le q\le2B\), the image of \(3(A'_i-A'_i)\) modulo q has size at least \(c_1 q/(H^{1/3}\ell^{40})\), by (4) and the number of representatives possible in a hull of length \(12B\). The same holds trivially at modulus one with a smaller coefficient. In [the positive-growth inequality](mode_reserve.md#2-common-modulus-reduction) use a single mode and three copies of the difference set. Until more than half of the q residues are occupied, a step thus increases the size x by at least
\[
                            c_2\min(x,q/(H^{1/3}\ell^{40})).
\]
Hence \(O(\log(2B)+H^{1/3}\ell^{40})\) summands suffice for more than half occupancy for every such q, by multiplicative growth and then additive growth. Two such lists give all residues. In particular \(O(J_0)\) summands suffice uniformly.

Use one such reserve on each side of a two-part addition. Once all residues modulo every possible width are present, adding a summand of width t increases cardinality by at least t by translating highest representatives of the residues modulo t. Thus each side has at most \(O(B J_0)\) missing integers in its hull. Distribute the other terms to the shorter side, so that at \(u\gg J_0\) with sufficiently large coefficient the two total widths differ by at most \(2B\), using the lower spread in (4) and bounded g. The two full hulls have more representations of each target in the stated middle than the summed missing counts. Enlarge \(C_0\) to make (8) empty below the required number of terms, then undo the normalization. This proof also works with \(H-1\le b\le K H\) at scale H for any fixed K, adjusting the constants. No signed combination is used on an actual path.

Any collection of disjoint groups of successive chosen starts within their individual component lists gives mutually disjoint open supports for tests (7)–(8), including the unused geodesic steps between their bins. Here disjoint means disjoint **index intervals**, even at their endpoints. When each of several groups realizes a prescribed common power price, there can be at most \(2h\) groups, by the same projection as in §2. This bound counts labels irrespective of whether some other tested groups used them already.

### Large maxima

Use dyadic classes \(B\le b<2B\) for B at least \(K H\), where K is a sufficiently large fixed constant to be chosen. In each such class and **within each component separately**, group its selected starts in order, taking groups of
\[
                         q=\lceil C_1 J_0\rceil
\]
and ignoring at most one remainder. The positive constants below are independent of K. Mark a group wide if its last and first starts are more than \(\delta qB\) apart, taking \(\delta>0\) small relative to \(c_0/K_0\). Wide groups cost at most \(D/(\delta qB)\) groups at this one scale B, by disjointness of starting intervals.

In every other complete group take the first and last as endpoints and the \(q-2\) intermediate class members for the increments. By (7) the baseline is at most \(\delta qB+O(B)\). Choose \(C_1\) sufficiently large, so (8) gives every price of the common residue throughout
\[
                       [3\delta qB,\ c_0 qB/2].
\]
This includes one and the same eligible dyadic for all these groups, by the choice of \(\delta\). Thus there are at most \(2h\) of them. Grouping and projection were at this one scale only. No disjointness between price classes is asserted.

It follows that the number of selected starts at this scale is at most
\[
                       (m+2h)q + D/(\delta B).
\]
Summing over \(O(\ell)\) dyadic classes gives \(O(r J_0\ell)+O(D/(KH))\). The first term is \(o(D/H)\) by (3). Take K large enough to make the second less than \(\rho D/(4H)\). Consequently at least \(\rho D/(2H)\) starts have \(b\le 2K H\), including a possible class overlapping the threshold.

### Bounded relative maxima

Put \(T=\lceil J_0\sqrt{\ell}\rceil,\ J=TH\). Partition each geodesic into consecutive J-intervals, ignoring partial ends and bins cut by interval boundaries. At most \(O(mT+D/J)=o(D/H)\) starts are lost. Since starts have spacing at least H within each component, \(\gtrsim_\rho D/J\) of the full intervals have \(\gtrsim_\rho T\) selected starts of these bounded relative maxima.

Use the [spacing argument of apex tiles §5](apex_tiles.md#5-payment-by-a-dyadic-at-the-common-vertex) on each such interval. Here are the scale details. In a translated enclosing dyadic interval of length comparable to J the H-spaced points have count at least \(\rho'J/H\), with \(\rho'>0\) fixed. For a sufficiently large fixed power of two M there is a cell of length \(4P\asymp J\), P a power of the prescribed residue, in which every M-th part contains at least \(\rho''(4P/M)/H\) points, with \(\rho''>0\) chosen small in terms of \(\rho'\). Indeed try a fixed number of successive eligible scales in decreasing order, making the ratios at least M and at most a constant depending on M and the residue recurrence. If the claim fails, in each tested cell discard one deficient part. Discarded lengths are disjoint, so they lose at most a fixed small fraction of the points. The total retained length falls by a factor at most \(1-1/M\) each round. A fixed number of rounds contradicts spacing since even the smallest part then has length comparable to J. A common finite list of eligible powers suffices in all intervals.

Write \(s_0=4P/M\). Choose starts in parts 0 and \(M/4-2\), indexed from zero. Their difference lies in \([P-3s_0,P-s_0]\), with \(\gtrsim_{\rho'} P/H\) selected bins strictly in between. Use (8) at scale H with constants allowed to depend on K. The upper available increment is at least a fixed positive fraction of P and the losses at either end are \(O_K(H J_0)=o(J)\). The discrepancy in (7) is \(O_K(H)=o(J)\). Thus P is attained, choosing M sufficiently large before H tends to infinity. The terminal prices have exactly the prescribed residue. Projection at the fixed list of prices gives only \(O_{\rho,K}(h)\) intervals, contradicting \(D/J\gg h\) from (3). This proves the claim on armed bins.

## 5. Interpolation without a label

Good unarmed bins now cover geodesic length \(D-o(D)\). Within each component group these bins by dyadic \(B\le b<2B\). In any class of at least \(C_2 J_0\) bins use the **whole** sum of their true menus. As for (8), there is a full consecutive interval between the sums of the minima and maxima with loss \(O(B J_0)\) at each end, since \(g=1\) by (6). Take \(C_2\) large enough. By (6) its signed excess is at least \((\lambda/2)\sum b\) over that class. The choices on these classes interleave on the actual geodesic but their supports are disjoint. Intervals may be added independently for the one terminal measurement.

Smaller classes altogether cost \(O(m H J_0\ell)=o(D)\) in geodesic length by (3). Leave these and every omitted portion fixed at their shortest prices. In each component the translated sum interval has excess at least the sum of the class excesses less its total fixed cost. Summing over components proves (2), hence (1).

This improves the aggregate signed error for large ratios of order to the number of labels and pairs. None of the estimates assumes that each bin maximum is comparable to its geodesic length. The cited geometric, additive and graph-comparison inputs are written proofs.

[Finite controls](check_apex_ladder.py) and [receipt](check_apex_ladder.txt) cover exact-channel degree checks, alternating ordered paths, collision thinnings, modular growth and endpoint arithmetic. They use synthetic inputs for the separate tests and do not establish the full graph-theoretic or asymptotic assertions.
