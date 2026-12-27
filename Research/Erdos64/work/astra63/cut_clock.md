# A finite test on nested two-edge cuts with unbounded off-path order

This argument is independent of the geometric transfer and of any estimate for a large minimal core. It uses a longest path and exact power comparisons. In particular no upper bound is put on the physical order or the return cost of an individual layer. It is useful when a very large side of a two-edge cut can be avoided on the two traversals of its layer. The result is a finite obstruction, leaving jumps in traversal length and stretches with few small adjustments unresolved.

## Setting and conclusion

Let H be a 2-connected graph of minimum order among all unrestricted minimum-degree-three counterexamples to Erdős 64. There is **no upper degree bound**. More generally take any finite simple dyadic-free 2-connected graph of minimum degree at least three for which the specific smaller unrestricted comparisons below are licensed. A minimum only within the cubic class does not automatically license those comparisons.

Two conventions at a finite minimum are worth distinguishing.

* At the [one-defect minimum](terminal_comparison.md#exact-reduction) the same result applies to a chain of genuine two-edge cuts with distinct contacts on both sides whose layers avoid the possible bivalent q. There is at most one layer containing q, so one can split there. A singleton shore at q is omitted. In the comparisons below K and K with the new bivalent are both smaller than the host because at least one vertex lies on each side of the tested layer. Thus the one-defect comparison applies directly, without any doubling or discarded oversized test.
* An unrestricted minimum is bridgeless. A bridge would give two one-defect sides, and identifying the defects in two copies of the smaller side gives a strictly smaller unrestricted graph, using that side directly if it has no defect. If there is a cutvertex v, each component restored with v meets v exactly twice by bridgelessness and minimality. There are just two components since any two restored sides already give minimum degree three. Each restored side has order at least the one-defect minimum N, while the whole has order at most \(2N-1\) by identification. Thus both sides attain N and are 2-connected. Consequently v is the only cutvertex and has degree four. In applying the argument to such a host, discard cuts with a repeated contact, all at v and numbering at most two among pairwise edge-disjoint cuts. Split also at a layer containing v if necessary. The remaining chains have the same conclusion separately, by the through-pair and contact tests below. No comparison of their orders with N is needed.

For \(h\ge1\), take strictly nested shores \(S_0,\ldots,S_h\) of pairwise edge-disjoint two-edge cuts, in increasing order, with connected intervening layers \(W_i=S_i\setminus S_{i-1}\), \(1\le i\le h\), as in [the finite layer proof](connected_two_cuts.md). There is no common upper bound on the \(|W_i|\). Write \(b_i\) for the greatest length of a simple path in \(S_i\) between its two ports. The layers have two distinct incoming contacts, two distinct outgoing contacts and two links at each transition. Let \(t_i\) be the **largest** total length of two vertex-disjoint paths in \(W_i\) joining the incoming to the outgoing pair, either matching, permitting zero-length paths. Indeed every two-edge cut in a 2-connected graph of minimum degree three has connected sides and two different contacts on each. In a layer a single vertex cannot block all paths between its incoming and outgoing contact sets, since its deletion would separate \(S_{i-1}\) from the complement of \(S_i\) in H. Menger therefore supplies two such paths, also for intersecting contact sets. Put
\[
 F_1=0,\qquad F_{i+1}=F_i+t_i+2,\qquad
 L=F_{h+1},\qquad M=\max_i(t_i+2).
\]
For each i,
\[
                    b_i\ge b_{i-1}+t_i+2 .                   \tag{1}
\]
Take the longest inner path and the two disjoint through paths of the layer, joined by the two physical edges. This concatenation is a simple outer terminal path. Thus \(C_0=b_h-L\ge b_0\), and \(b_i\le C_0+F_{i+1}\). When a longest outer path traverses every inner cut, \(C_0=b_0\) by optimality on each region.

Fix an integer \(T\ge2\) and \(0<\sigma\le1\). Call layer i usable if \(t_i\le T\) and two of its through totals differ by one or two. In a cubic host, inactive layers of the bounded-layer proof are not usable. Let A be the largest \(F_j-F_i\) for \(1\le i<j\le h\) such that there are **fewer** than \(\sigma(F_j-F_i)\) usable layers strictly between i and j. Put \(A=0\) if the list is empty.

**Theorem.** With an effective constant \(c(\sigma,T)>0\),
\[
             C_0+M+A+1\ \ge\ c(\sigma,T)\, L .               \tag{2}
\]
In particular a long maximizing chain with bounded \(t_i\), bounded initial \(b_0\) and a given bound on the number of consecutive inactive layers has bounded length, regardless of all off-track orders. Indeed for \(t_i+2\le m\) and at least one usable layer in every g consecutive layers, take \(T\ge m,\ \sigma=1/(4mg)\). An interval of advance at least \(4mg\) contains at least \((F_j-F_i)/(2mg)\) usable layers strictly inside, by counting full groups of g. This gives \(A\le4mg\).

The coefficient in (2) will be explicit but small. No condition on the mean physical volume of the layers is used.

## Prices for closing at one layer

Fix the two paths attaining \(t_i\). Since the layer is connected, either a single edge joins the two paths, or some component off them touches both. In the latter case take such a component with all its edges to the two paths but no edges of the paths themselves. Denote the sets of **distinct physical contacts** on the first and second paths by P and Q. Keep all incidences, allowing several at a single contact. Every off-track vertex retains its full degree at least three.

Every simple passage between two different P contacts, internally off the tracks, costs at most the length of the first track. Replacing its segment between the contacts does not meet the second track, so this follows from maximality of \(t_i\). The same holds for Q. Let X consist of the union of all simple paths between different P contacts with interiors in the component, or the singleton P if there is only one contact. Define Y analogously for Q. Every vertex of X can reach a P contact inside X for cost at most the first track length. If X and Y intersect, reach one contact of each kind using their two paths to a meeting point and erase loops. This gives a connector of length at most \(t_i\), meeting the tracks only at its ends.

Otherwise work in the off-track component together with the P contacts **omitting all Q contacts**. In this graph every component outside X attaches to X at exactly one vertex. To see this when there are at least two P contacts, from any two alleged attachment vertices there are two disjoint paths in X to distinct P contacts, allowing trivial paths. Trim to first hits of P. Indeed after any one deletion, each surviving vertex of X reaches a surviving P contact by one of the two directions on a defining contact-to-contact path. Apply vertex Menger. A path between the two attachments through the outside component would therefore lie on a P-to-P path, contrary to the definition of X. With one contact the assertion is immediate. Apply the same argument at Y, omitting all P contacts for that test. Omitting the opposite track matters when a contact has several incidences.

Take a shortest link between X and Y in the off-track component with both sets of contacts present, with endpoints x in X and y in Y. Either xy is a direct edge or its interior belongs to a component U off \(X\cup Y\). In the latter case U is contained in one component of each of the two preceding tests. Hence its **only** exterior neighbors are x and y. Every vertex of U retains its full degree in H counting these incidences.

Keep U and all its incidences to x and y. Remove an attachment vertex if it has only one such incidence. Write a,b for the resulting roots, using the inward neighbor for a removed leaf. If both leaves have the same tip, the physical two-edge connector already suffices as a short option. Otherwise the roots are distinct, both of degree at least two. Every nonroot retains its full degree, at least three. Indeed an inward root lost only its own leaf, and a retained attachment vertex has at least two incidences by construction. Call the resulting graph K. It may retain a track vertex when that vertex is x or y and has several incidences. No other track vertex belongs to K. Use these two separate comparisons.

* If \(2|K|+1<|H|\), add a new vertex adjacent to a,b in K. The new graph has minimum degree three except for that one bivalent. If dyadic-free, identifying the bivalent vertices in two disjoint copies gives an unrestricted counterexample of order \(2|K|+1\). Each cycle lies in one copy, and the merged degree is four. Hence a dyadic traverses the new vertex, yielding a physical a,b price \(P-2\) in K for some dyadic P.
* If ab is absent in K, add it. This simple graph has smaller order than H and minimum degree at least three. A dyadic uses the new edge and gives a physical price \(P'-1\) in K for some dyadic \(P'\). If ab is present, take that edge with \(P'=2\).

Restore the zero, one or two removed leaf edges. The resulting two x,y prices are within two of the respective powers and differ in parity. The K's are disjoint between layers and omit both \(S_0\) and the complement of \(S_h\). Thus **at most one** layer needs to be discarded for the size check in the first comparison. Indeed two disjoint such graphs together with even two of the omitted vertices would exceed \(|H|\).

Append disjoint paths in X and Y to the respective tracks, of total cost at most \(t_i\), using the same approaches in both options. Stop immediately at a contact that is already on a track. The interiors in U miss both approaches. Choose a connector, and form the incoming and outgoing caps by joining the corresponding pairs of rail ends via the connector and their two rail portions. Write \(l_i,r_i\) for their lengths. Each cap is simple. They are alternatives, never used together in a single layer. The equation
\[
                l_i+r_i=t_i+2\,|\text{connector}|
\]
gives \(F_i+l_i\equiv F_i+r_i-t_i\pmod2\). Call this bit the phase. In the two-option case choose phase zero, and let \(p_i=P\) or \(P'\) according to the chosen option. For a short direct, common-tip or intersection connector use \(p_i=0\) and allow either actual phase. We have
\[
        p_i-2\le l_i,r_i\le p_i+2t_i+2,\qquad
        p_i\le r_i+2\le b_i+2\le F_i+M+C_0+2 .                    \tag{3}
\]
The last inequality uses that the outgoing cap lies inside \(S_i\). In particular the marker powers are bounded using an **actual terminal length**, which need not control the order of U.

## An exclusion on the integer clock

Assign every integer \(x\in[F_i,F_{i+1})\) its layer's value \(p(x)=p_i\) and phase. Omit the at most M integers of the possible discarded layer. Thus \(p(x)\) is zero or a power of two, all positive values have phase zero, and
\[
                            0\le p(x)\le x+C,\qquad C=M+C_0+2 .
\]
Set
\[
 \lambda=\frac{\sigma}{32(T+1)^2},\qquad
 E=\lceil 16(M+A+(T+1)^2+1)\rceil .
\]
For assigned \(x<y\) of equal phase, with \(\Delta=y-x\), no dyadic D can satisfy
\[
                E\le\Delta+p(x)+p(y)-D\le\lambda\Delta .     \tag{4}
\]

Indeed (4) forces different layers \(i<j\), with \(F_j-F_i\ge\Delta-M>A\). The maximum reference cycle using the two chosen caps has length
\[
                     H_{ij}=F_j-F_i+r_i-t_i+l_j .
\]
This is even by phase equality, and differs from \(\Delta+p(x)+p(y)\) by at most \(4M+2\), by (3). The cycle consists of the caps, both seam edges at every transition and the two through paths in each intermediate layer. Any independent through choices give a simple cycle, even if the matching varies. The needed even decrease from the maximum to D is between \((T+1)^2\) and \(2\lambda\Delta\).

There are at least \(\sigma\Delta/2\) usable internal layers. In each, subtract a chosen pair of step-related prices from its own maximum. This gives reductions \(u,v\) in \([0,T]\) with \(v-u=1\) or 2, and zero is also available. There are at most \((T+1)^2\) different ordered types. Some type occurs at least \(2\lambda\Delta\) times. The nonzero reductions have gcd one or two, and every even integer from \((T+1)^2\) through the number of occurrences is a sum of distinct-layer reductions. For \(u=0\) this is direct. Otherwise divide by their gcd and take at most \(u/\gcd(u,v)-1\) copies of the larger normalized reduction to get the required residue modulo the smaller. Their total cost fits because of the threshold. Fill the balance with the smaller. The number of terms never exceeds the unscaled target, so separate layers suffice. This would give a physical dyadic, proving (4).

## Finite counting lemma for the shifts

The following proof uses only the clock properties just stated. Suppose there are L integer positions \(0,\ldots,L-1\), at most m missing, and \(p(x)\le x+C\) on assigned positions. All positive shifts are powers of two of phase zero. Zero shifts can have either phase. Assume (4) is excluded for equal phases. Here C,m,E are nonnegative integers, \(E\ge1\), \(0<\lambda\le1\).

Choose R a power of two at least \(256/\lambda\). Let \(k_1\ge1\) be least with \(4(1-1/R)^{k_1}\le1/4\), and set \(\delta=R^{-k_1}\). Let \(k_2\ge k_1\) be least with \(4(1-1/R)^{k_2}\le\delta/16\), and put \(\gamma=R^{-k_2}\). Define
\[
        J=2+\log_2(1/\gamma),\qquad
        V=\left\lceil\frac{5E J^2}{\lambda\gamma}\right\rceil .
\]
Then
\[
 L < \max\left(\frac{2E}{\lambda\gamma},
                      \frac{16(V+C+m+1)}{\delta}\right).       \tag{5}
\]

To prove it, suppose L reaches both bounds and take the least power \(P\ge L\). For \(k=k_1,k_2\) consider each phase separately among assigned positions with \(p(x)\le P/R^k\). In a dyadic block in the first k levels of R-fold subdivision of \([0,P)\), at least one of its R children has no such position. Indeed with child width w take a point in child 0 and another in child \(R/2+3\), numbered from zero, if every child is occupied. Their displacement exceeds \(Rw/2+2w\) and is less than \(Rw/2+4w\). The two shifts add at most \(2w\), and \(w\ge\gamma P\ge E\). Therefore (4) holds with \(D=Rw/2\), impossible. Iterating through k subdivisions, the combined number of such positions is at most
\[
                   2P(1-1/R)^k\le4L(1-1/R)^k .             \tag{6a}
\]
Thus at most \(L/4\) assigned positions have shift at most \(\delta P\), and at most \(\delta L/16\) have shift at most \(\gamma P\).

Keep the positions above the latter cutoff. The remaining shifts are powers in \((\gamma L,2L]\) since \(C\le L\), so there are at most J values. For each such p let
\[
                  I_p=\{x-p:p(x)=p,\ x\text{ retained}\}.
\]
For distinct \(p<q\), no two integers \(z<z'\) in \(I_p\cap I_q\) can satisfy
\[
                           E\le z'-z\le \lambda\gamma L.
\]
Use \(x=z+p,\ y=z'+q\). Then \(\Delta\ge q-p\ge p>\gamma L\), the phases are both zero and \(\Delta+p+q=2q+z'-z\), contradicting (4) for \(D=2q\). These powers are at least four by the lower bound in (5).

In each interval of \(\lfloor\lambda\gamma L\rfloor\) successive integers there are therefore at most E common images. The full image range \([-C,L-1]\) needs at most \(5/(\lambda\gamma)\) such intervals. Summing the pairwise overlaps shows one can delete at most V further positions so that all retained images are distinct. Deleting at most C more discards negative images.

We now have distinct sources and distinct images both in \([0,L)\), missing at most \(m+\delta L/16+V+C\le\delta L/8\) positions apiece. Hence the total downward displacement is at most \(\delta L^2/8\), by subtracting their sums from the sum of all L positions. But at least \(L/2\) retained shifts exceed \(\delta P\) by (6a) and the bounds on all deletions. Their sum exceeds \(\delta L^2/2\), a contradiction. This proves (5).

For the physical application \(m\le M\), C and E are given above and \(\lambda\) depends only on \(\sigma,T\). The right side of (5) is at most an explicit constant depending on those two parameters times \(C_0+M+A+1\). This proves (2).

## Allowing disconnected layers

Keep the 2-connected host hypothesis and allow layers to be disconnected. Menger still gives the two traversals, and (1) holds. Let G be the greatest total clock advance in any consecutive run of disconnected layers, zero if none. The same argument gives
\[
                     C_0+M+A+G+1\ge c'(\sigma,T)L .
\]
Only connected layers can be used to make the caps. Together with the possible one discarded layer, every run of layers unavailable for caps has total advance at most \(2G+M\). If no layer is available then \(L\le2G+M\) already. Otherwise assign every integer clock site to a nearest available layer start \(F_i\), breaking ties towards the smaller i. The distance is at most \(2G+2M\). Thus use \(m=0,\ C=C_0+2G+3M+2\) in the counting lemma. The displacement in (4) now has error at most \(4G+8M+4\) relative to the actual reference length. Take \(E=\lceil32(M+A+G+(T+1)^2+1)\rceil\), with the same \(\lambda\). If (4) holds the two assigned layers are distinct and ordered and their advance exceeds A. The earlier adjustment calculation still has at least \(\sigma\Delta/2\) usable layers and yields the same contradiction. In particular isolated disconnected layers of small advance are harmless.

## A separate finite restriction on inactive runs

For this additional result use cubic layers as in [the ladder classification](connected_two_cuts.md). Suppose there is an aligned ladder of n positions, indexed \(0,\ldots,n-1\). All rung prices at position i are at most \(2i+C\) for some \(C\ge1\). The rung is a unit edge or a private two-edge shore, as in the layer proof. For the nonbare rungs assume the single-power opening test, allowing one exceptional position. Under the minimum-order license used in this note, at most one exception is needed by the same bivalent comparison. Write U for the unit positions and call the remaining positions nonbare.

For a nonbare rung of price set A, call an even price p in A paired if \(p+q\) is dyadic for some \(q\in A\), with equality of the two choices permitted. Every nonexceptional nonbare position has at least one paired even price since it offers a dyadic P. Let e count **only** the unit positions \(i>0\) for which the preceding rung fails to supply two distinct paired even prices. Then
\[
                 n\le 2560\bigl(e+\lceil C/2\rceil+2\bigr).  \tag{6}
\]
Also, writing f for the number of nonbare positions offering two odd prices with dyadic sum, we have
\[
                           2f+|U|\le n+\lceil C/2\rceil+1 .  \tag{7}
\]

To check (6), first take one primary offered power in each nonexceptional nonbare position j. For each unit position \(i>0\) take one additional distinct paired even price in its preceding position \(j=i-1\) if possible. Two unit positions cannot be consecutive by square exclusion. If the preceding position is exceptional but has paired prices, one is enough for this additional choice. Assign each primary price to its own position and each additional price to the following unit. At most \(e+2\) positions now have no assigned price. For each chosen price p physically at j make the image \(j-p/2\). All images are distinct by the negative-sign companion argument in [the two-price count](pocket_amplification.md#why-a-sum-of-two-prices-suffices-for-a-rung). They lie in \([-\lceil C/2\rceil,n-1]\). Discarding at most \(\lceil C/2\rceil\) negative images leaves an injection into the n positions. Equivalently, without discarding, translate all images upward by \(\lceil C/2\rceil\). Comparing the sum of assigned positions to the least possible sum of that many distinct images gives
\[
                    \sum p/2\le n(e+2+\lceil C/2\rceil).
\]
Here the assigned position is always at least j, and the sum of s distinct unshifted positions in \([0,n)\) is at most \(s(s-1)/2+s(n-s)\).

For \(n\ge512\) take S the largest power at most \(n/32\). In the [aligned estimate with no B columns](mixed_aligned.md#counting-lemma) discard the exceptional position if necessary and the primary powers at least S. If h primary powers were discarded, then
\[
                         n\le14(h+1)+8S+6 .
\]
This gives \(h\ge n/20\) and \(S>n/64\), so the sum of the chosen half prices exceeds \(n^2/2560\). This proves (6), including small n by inspection of its right side. For (7) keep one token of price one at every unit and two odd companion prices at each of the f positions. The two odd prices must be distinct, since twice an odd price greater than one cannot be dyadic. The images \(j-(p-1)/2\) are distinct by the same collision argument. A larger price in a collision cannot be a unit. Counting the available integers proves (7).

In the cut setting, concatenate any consecutive inactive layers into a single ladder, starting at layer s. Each individual position j, counted from zero in that run, adds two to the maximum-passage clock up to the next position. A rung path of any price p closes between the outgoing rail ends of its layer by following both rail tails. If the layer starts at clock \(F_i\), has r positions and this rung is at local index a, that terminal path has length \(p+2(r-1-a)\). It is at most \(b_i\le C_0+F_i+2r\). Therefore one may use \(C=C_0+F_s+2\) in (6) and (7), regardless of the orders of the private rung interiors. In particular a long initial inactive run with \(C_0=o(n)\) forces a positive fraction of unit positions immediately after a rung with just one paired even price. This only price is itself a power. These conclusions do not force the existence of a second paired price.

## Limitation

No assumption that the two-edge layers around an arbitrary core meet the activation or longest-transit requirements is justified by the number of ports alone. Formula (2) gives a finite alternative when they do not. It does not control a sequence dominated by a single unusually expensive traversal or long stretches without enough small adjustments.

## Finite controls

The [clock checker](check_cut_clock.py) tests simple root paths, terminal maxima, tree-free cap costs, and exact reference-cycle lengths in explicit cubic layers with both trivial and nontrivial through paths. It also tests reduction menus, endpoint choices in the porosity calculation and the two signed price exclusions. The [receipt](check_cut_clock.txt) records 384 physical cycle checks and 20,420 contact-hull comparisons with repeated incidences, including 2,540 disjoint-hull cases. The fixtures include dyadics and are controls of the identities only. The abstract exclusion and order comparisons are written proofs.
