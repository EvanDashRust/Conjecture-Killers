# A single omitted vertex on a long geodesic below the three-halves order threshold

31 December 2026 UTC. This is a written consequence of [narrow decorations](narrow_decorations.md), [damaged gcd service](damaged_gcd_service.md), [unit variation in a terminal core](physical_tile_cut.md), [the damaged margin](damaged_margin.md), [the linear count](linear_terminal_unbounded.md) and, for the last conclusion, [sparse logical detour](sparse_logical_detour.md). The high vertex is a genuine exterior site. No pricing hypothesis is imposed on an original incidence at that site.

## 1. Results

Let \(X^+\) be a finite simple dyadic-free graph of order n strictly below the one-defect minimum N. Let \(y\) be a vertex and \(X=X^+-y\). Take distinct connected terminals in X, and let A be their simple path lengths there. Put \(d=\min A\) and \(b=\max A\). Let z count sites of X with degree below three **in \(X^+\)**. Assume as \(d\to\infty\)
\[
                 b=O(d),\qquad n=o(d^{3/2}),\qquad z=o(d).
\]
Then for an absolute \(\gamma>0\)
\[
                  E(A)=\max_{[a,b']_{\mathbb Z}\subseteq A}
                                 (b'-2a)\ \ge\ \gamma d.         \tag{1}
\]
In particular the common apex need not be paid by its degree among the z losses.

Here is a logical version, **without a width hypothesis**. Start with a connected subgraph F of a genuine rigid logical skeleton R with marker omitted, keeping complete true slots, at physical order n strictly below N. Let z count the logical sites of F missing an R incidence. In \(F-y\) omit the logical vertex y with all incident slots. Take any two connected remaining sites. If their logical distance d tends to infinity, \(n=o(d^{3/2})\) and \(z=o(d)\), then
\[
      \frac{\max\{\text{physical cost of a simple logical passage
                               between them in } F-y\}}d
                             \longrightarrow\infty .             \tag{2}
\]
In particular for path budget \(O(d)\) the deleted site's degree may be unbounded and even a macroscopic list of its logical neighbors need not be in the initial damage. The analogous statement before any deletion is the cited sparse theorem.

## 2. A disjoint list of tests with one common exterior vertex

We use either setting. Work with the unweighted distance f from the first terminal **after deletion**, physical for (1), logical for (2). Work in its component. Take a geodesic P of length d. Assume a common upper bound \(C d\) on the physical terminal maximum, which is the denial regime for (2). All physical slots available on a single simple logical path can be chosen independently.

Choose an integral length H satisfying
\[
                 1+n/d=o(H),\qquad H=o(\sqrt d).
\]
Partition the integer f-levels into bins of H consecutive levels, shifting by a common residue modulo H. Count the sites of the first and last levels of every bin as boundary. There is a shift with total at most \(2n/H=o(d)\), by averaging. Take just the bins fully inside \([0,d]\), at most \(d/H+1\) of them; the uncovered P length including the edges between bins is \(O(H+d/H)\).

For each bin keep its induced graph and the component containing the corresponding portion of P. In the logical version now expand every retained slot. Call the resulting connected physical graph X_i. Its two terminals are the ends of that P portion. Additionally keep, for this test only, all incidences to y from the selected component, including their complete slots in the logical setting. Thus the augmented part \(X_i^+\) can consist of more than \(X_i+y\) and direct edges at y. It consists of \(X_i\), y and the restored two-ended contacts to y. These have private open interiors with all internal degrees full, attach only at a site of \(X_i\) and y, and may be single edges. Distinct tests meet only at y in their augmentations. All physical paths of the terminal test itself must be **inside \(X_i\)**. In a logical tile they therefore project to simple logical paths, with traversed slots used between their distinct poles.

Mark the two ends and all sites losing incidences, counting only the original low or damaged sites and the indicated boundary levels. In the logical case mark any such logical site irrespective of its remaining physical degree. At every other site of \(X_i\) its physical degree with the restored contacts is at least three, since every original incidence is present. Write \(z_i\) for the marks and \(n_i=|X_i^+|\), and \(m_i,d_i\) for the terminal maximum and minimum in \(X_i\). We have
\[
   \sum_i z_i=o(d),\quad \sum_i n_i\le n+d/H+1,\quad
      H-1\le d_i\le m_i,\quad \sum_i m_i\le C d .                \tag{3}
\]
The last bound holds by substitution on P in the original deletion graph. For a logical P, the true costs on intervening edges are separate. In any such use choose actual prices, not the unweighted logical length.

Call a bin good if \(z_i=o(H),\,n_i=o(H^2)\) with uniform tolerances tending slowly to zero, and \(m_i\le C' H\). Choose the first two tolerances by (3), so that failing one of them costs \(o(d/H)\) bins. The largest-maximum cutoff C' is a sufficiently large **fixed** constant, so failing it costs at most \(C d/(C'H)\) bins. The constant may later be taken arbitrarily large.

## 3. Width, modulus and a compatible station in a good bin

Let B be the physical terminal core of \(X_i\), the union of all paths between its two terminals. It is the chain of blocks and bridges between them. It is induced; every part off B has just one joint on B. Preserve marks in B and mark the joint of any discarded component containing an original mark. There are still \(O(z_i)\) marks. At every remaining internal bivalent in B choose a direct restored contact to y, or a whole unmarked attached part with its incidences and restored contacts to y. The latter must reach y; otherwise taking it with its joint, pruning a leaf joint, violates N. These are private connected two-terminal decorations of positive terminal incidence, full at every internal site and meeting B only at their individual bases. Use one decoration per required bivalent. All comparison orders are strictly below N, with the actual common y. These statements do not require a degree bound on a contact to y.

For the actual terminal menu \(A_i\) in \(X_i\),
\[
                \operatorname{diam} A_i\ge c_0 H,\qquad
                1\le g_i=\gcd(A_i-A_i)<2000                    \tag{4}
\]
with fixed \(c_0>0\). Indeed smaller than a sufficiently small absolute multiple of \(m_i\) in spread contradicts [narrow decorations §1](narrow_decorations.md#1-the-statement). It would need \(\Omega(m_i)\) different decorations each of terminal maximum \(\Omega(m_i)\), already impossible by \(n_i=o(H^2)\). For the gcd assertion use the [large-modulus case](damaged_gcd_service.md#setting). Otherwise on a terminal path of length \(l\ge d_i\) at least \(l-110l/2000-O(z_i+1)\) positions can supply power paths to y. They miss this path except at their own starts. The other intersections are limited to a matching of possible pair conflicts. In particular the sum of prices is \(O(n_i)\), so all but \(o(l)\) are at most \(l/100\). Use both images \(x+a,\ x-a+D\) at each such position x of power price a, with a dyadic \(4l/100<D\le8l/100\). A collision across groups gives a simple cycle of length twice the larger power or D; at different sites the first possibility requires distinct powers and hence a dyadic. In a conflicting pair at most one image is lost, since the two images at a position have sum \(2x+D\), and a position has distinct images. Thus at least \(3/2\) distinct entries per retained site would have to fit in an interval of at most \(1.08l+1\) positions, impossible.

Call the bin armed if a terminal traversal of B has a station with an arm to y meeting the traversal only at that station and otherwise contained in \(X_i^+\), and the arm price c satisfies the following condition. At \(g_i=1\) any such price is allowed. Otherwise c is a power of two including one and two, with
\[
                             2^{\nu_2(g_i)}\mid 2c .             \tag{5}
\]
The use of this condition is that \(2c\bmod g_i\) recurs among arbitrarily large powers, since it is itself a power, the two-part divides it, and doubling is periodic on the odd part. No bound on an individual spoke from the service theorem is needed: every such simple arm costs at most \(n_i=o(H^2)=o(d)\).

If there is any unmarked bivalent in B the bin is armed. For \(g_i>1\) this follows from [damaged gcd service, bounded modulus](damaged_gcd_service.md#bounded-modulus) since \(d_i\gg z_i+1\) with diverging ratio. For \(g_i=1\) simply take a path through the decorated bivalent. Moreover, if there is no such bivalent the bin must have \(g_i=1\) by [through-core unit variation](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short). It is then armed if any restored contact to y meets B, or any off-core part attached at a joint of B reaches y. Use a terminal path through the joint. These criteria allow a terminal itself as a station. We conclude that an **unarmed** good bin has no restored contact at all. In particular (2) does not require bounding the additional logical losses when y has a large number of incidences but does not create physical bivalents.

## 4. An elementary interpolation at the square-root threshold

Take any list of n' integer sets with diameters at most \(J=O(H)\), each containing at least two elements with difference gcd one for the entire set. If their diameters are also \(\gtrsim H\) and \(n'/H\to\infty\), their sum contains every integer between its extrema after discarding \(O(H^2)\) at each end. More generally the same conclusion holds for any fixed common difference gcd g on the residue of the sum, by first translating the minima to zero and dividing by g.

In the primitive case translate each set to minimum zero. Suppose a sublist has at least J sets. Its first J sets added successively cover all residues modulo each fixed positive \(a\le J\). Before coverage each next summand must strictly increase the occupied set of residues, since otherwise this nonempty set is invariant under translation by every element of the summand. Those elements generate modulo a. After these J terms, adding a set with diameter a increases the sumset size by at least a, using the translate by a of the last representative of each residue. Thus the sum on this sublist misses at most \(J^2\) entries between its extrema. Split the list into two nearly equal sublists. Each has total diameter greater than \(3J^2\) eventually. For any target at least \(2J^2\) in from both extremes, there are at least \(2J^2+1\) decompositions using the two full intervals. At most \(2J^2\) can involve a missing entry. This proves the assertion.

## 5. Payment by a dyadic at the common vertex

We show the armed good bins number \(o(d/H)\). Suppose a positive fraction are armed and take a common \(g=g_i\) on a positive fraction. Fix a terminal traversal with a station and arm as in §3 on each of them. For a reference in the whole deletion graph, use a minimum traversal on these bins and the original P on the other bins, with fixed true prices along P and at the intervening edges. Orient everything from the initial terminal. Let \(F_i\) be the length to the start of bin i on this reference. These positions lie in \([0,C d]\), successive selected positions separated by at least \(H-1\). Let \(r_i\) be the prefix length to the station **on its chosen armed traversal**, and \(c_i\) the arm length. Thin to common residues
\[
                            F_i+r_i,\quad c_i\pmod g.
\]
Their count k is still \(\gtrsim d/H\). These steps cost fixed factors independent of d. Write the retained list in increasing order.

For two positions \(i<j\) in that list take the arm at i backwards, the suffix of its chosen traversal, all the intervening reference portions up to the start of j, the chosen prefix there, and its arm. It is a simple cycle through y. Vary **only** the terminal transits on the strictly intermediate retained bins. By (4) and §4, whenever the number u of these bins is \(\gtrsim d/H\), we can attain every price in one residue between
\[
                F_j-F_i+o(d),\qquad F_j-F_i+c_0 H u-o(d).      \tag{6}
\]
Indeed the lower baseline before interpolation is
\[
           F_j-F_i + (\ell_i-d_i) - r_i+r_j + c_i+c_j,
\]
where \(\ell_i\) is the length of the armed traversal at i. The term in parentheses is \(0\bmod g\). The discrepancy is \(O(H)+o(d)\), and the interpolation loss \(O(H^2)\) is \(o(d)\). All errors are uniform on pairs with the indicated fixed lower fraction of intermediate bins. The residue in (6) is \(2c_i\bmod g\), a recurring dyadic residue. No choice at an endpoint uses that bin's minimum unless it happened to be the chosen traversal. At the intermediate bins the path never touches y.

Here are the spacing details for (6). Work on a subsequence with g and the retained residues fixed. In \([0,P_*)\), with \(P_*\) the first power of two above \(Cd\), the k positions have mesh lower bound \(H-1\) and \(kH/P_*\ge\rho>0\). Choose a fixed sufficiently large power of two K, say \(K>10^6/(c_0\rho)\) and \(K>100\). We can find a cell of length \(4D\asymp d\), with D a dyadic of the required residue, in which every one of K equal consecutive children contains at least
\[
                            \rho (4D/K)/(4H)
\]
retained positions. Indeed take a fixed large number R of successive **eligible** scales \(4D\le P_*\) in decreasing order, skipping to ensure that successive ratios are at least K. One can use ratios bounded in terms of K and g since the dyadic residue recurs periodically. At the first scale test each cell. If the conclusion fails, discard one low child per tested cell; pass to all the cells of the next scale in the remainder. The total discard of points costs at most \(\rho P_*/(4H)\), by the disjoint discarded lengths. Remaining length is at most \(P_*(1-1/K)^R\). Even the final children have length comparable with d because R is fixed. Therefore the number remaining is at most three times the remaining length divided by H, by spacing. Choose R large enough in \(\rho,K\) to contradict \(kH/P_*\ge\rho\).

Write \(u_0=4D/K\). Choose one retained position in child 0 and one in child \(K/4-2\), numbering from zero. Their difference lies in
\[
                          [D-3u_0,\ D-u_0].
\]
The intervening children give \(u\ge \rho D/(8H)\) intermediate retained positions. By the choice of K the price D lies in (6) for large d. This contradicts dyadic avoidance and proves the armed-bin estimate.

## 6. Consequences

In the logical situation every remaining good bin has no restored contact to y. The selected logical component of the f-bin, with all retained slots, is therefore missing at most \(z_i=o(H)\) stars of the same original R. Its terminal distance is \(H-1\) in logical steps by the geodesic defining that f-coordinate. Its maximum physical terminal length is \(m_i\le C'H\), contrary to [sparse logical detour](sparse_logical_detour.md). There are good bins by (3) at sufficiently large fixed C'. This proves (2).

In the physical setting fix a sufficiently small absolute \(\lambda>0\). In every good unarmed bin the only physical degree losses relative to the target of three are at the \(z_i=o(H)\) marks. By [the damaged margin](damaged_margin.md), [the linear terminal count](linear_terminal_unbounded.md) and [unit variation](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short),
\[
               m_i-2d_i\ge\lambda H,\qquad g_i=1.
\]
In fact we already have the second assertion by §3. Use the full menus of all such bins together. Choose \(C'\) large enough after fixing \(\lambda\) that the total of P lengths not inside these bins is less than \(\lambda d/10\) eventually, by (3) and §5. On the omitted portions keep P. By (4) and §4 the active bins give an interval with total endpoint losses \(O_{C'}(H^2)=o(d)\). The resulting signed excess is at least
\[
         \lambda H\cdot \#\{\text{good unarmed bins}\}
                                -\lambda d/10-o(d)\ge\lambda d/2 .
\]
This proves (1). It compares the minimum and maximum in the graph **after** deletion, without paying the degree of y. The terminals of a good tile are fixed while its through route varies.

[Finite controls](check_apex_tiles.py) and [receipt](check_apex_tiles.txt) check the integer and endpoint arguments separately. This written result leaves the regime \(n\gtrsim d^{3/2}\) and does not bound the order of a minimum.

## 7. A one-apex cardinality estimate without a packing parameter

The remaining sections give a stronger version of §1. In particular the physical assertion (1) does **not** need its assumption \(b=O(d)\).

Use any one test of the kind in §3. Write V for its physical order including its single exterior vertex y and all restored parts, z' for the mark count, b for its undeleted terminal maximum avoiding y, and \(k=|A|-1\) for that terminal menu. In this paragraph the test graph consists of a connected physical base and contacts from its sites to y supplied directly or by disjoint private two-poles as in §2. We claim
\[
          V=o(b^2),\quad z'=o(b),\quad b\to\infty
             \qquad\Longrightarrow\qquad
                          k\ge c b^2/V                          \tag{7}
\]
eventually, with an absolute c. Here a fresh component cut off by removing a pole is not a new uncharged degree loss.

Take a longest terminal path P in the base. Delete all chords and all components off P containing a mark. The number of different P sites losing incidences is \(O(k+z')\), by [the chord and tree counts](linear_terminal_unbounded.md#1-statement). For any threshold \(T\ge2\), delete also all off-P components having a proper passage between different P sites of cost greater than T. They number at most \(2V/T\), by disjoint open interiors. Thus all their P feet cost \(O(k+V/T)\) sites by the same tree count.

Among remaining components discard any with a proper passage differing in price from its P span. Their feet cost \(O(Tk)\) sites by [the short changes argument](automatic_service.md#3-remove-short-changes), with the following details. For components of total foot span at most \(2T\), take maximal disjoint closed hulls; each supplies a strict saving by longestness and these choices can be made independently, so at most k hulls were selected. The others have all their feet within \(2T\) of one of those hulls. For larger spans assign distinct covered sites arbitrarily to components meeting them. Those with at least five assignments account for \(O(k)\) sites by the tree count. For the remaining components take one assignment each and a passage to the farther extreme, strictly shorter than its span since it costs at most T. Separate the two orientations. The [bounded list of prices estimate](short_path_changes.md#1-bounded-changes-at-distinct-positions) bounds the selected passages by \(O(Tk)\).

Every path between the terminals in the retained graph has true price b. Every jump off P costs its full coordinate displacement by construction; total variation is at least b and P was longest. Mark the lost P sites as well, so there are \(O(Tk+z'+V/T)\) marks. Restoring each remaining contact to y separately, as in §3, gives genuine decorations at unmarked bivalents of the terminal core. In particular a retained component off the core touched by an old mark can cost only one new mark at its joint. The [narrow passage estimate](narrow_decorations.md#1-the-statement) applies at spread zero. Thus
\[
                        b\ll Tk+z'+V/T
\]
for otherwise \(V\gtrsim b^2\). Take \(T=\lceil C_1 V/b\rceil\) with \(C_1\) large enough to absorb the last term. This proves (7). It uses one actual common y in the test only; it does not make simultaneous replacements in several systems with that endpoint.

## 8. The stronger deletion result

In either assertion of §1 allow a set Y of h deleted sites, subject to
\[
                         (1+h)n^2=o(d^3).                       \tag{8}
\]
Here d always means the distance **after** this deletion, z is charged before it and \(z=o(d)\) as before. In (1) drop the bound on b. In (2) delete all logical slots incident with Y; as before the denominator is logical distance and the maximum is physical. No restriction is imposed on the sum of degrees at Y. The case \(h=0\) also follows from [signed escape](signed_escape_without_width.md) or [sparse logical detour](sparse_logical_detour.md) respectively.

Assume \(h\ge1\). Repeat §2 in the deletion graph at scales
\[
       1+n/d=o(H),\quad H^2=o(d/(1+h)),\quad
                      H^2=o(J),\quad J=o(d/(1+h)),              \tag{9}
\]
with H,J positive integers. This is possible by (8). Measure f in the physical metric for (1), using a true physical geodesic, and in the logical metric for (2). Restore all contacts to deleted sites Y. At each bin separately fold those ends onto one fresh y, with no other Y visits. The summed order outside the single apex per bin, excluding other unused vertices of Y, is at most n. First discard the \(o(d/H)\) bins failing \(n_i=o(H^2),\ z_i=o(H)\) as before. For the logical conclusion alone assume maximum at most \(C d\), and also use \(m_i\le C'H\) on the good list as in §2. The physical case makes no such test.

The number of failed folds among the retained bins is \(O(h\log(2H))=o(d/H)\). Indeed, in a failed bin a duplicate edge or new dyadic opens a simple path of power length at least two between **different** actual Y sites, internally off Y. Include any incident slot interiors in their actual physical forms. The open witnesses for distinct bins are disjoint, and each price is at most \(H^2+1\) eventually. At each price the projection is simple by doubling and dyadic-free by lifting a cycle, since the multiplier is a power. Thus it has at most \(2h\) edges by the smaller-order comparison. Every successful one-vertex system has actual order below N, as folding used only its real restored sites, possibly merging several into one. If it has no restored contact one may count an isolated y from Y. Use (4) and the station rule of §3. In that proof \(l\ge H-1\) and \(n_i=o(H^2)\) suffice for the large-gcd exclusion; no upper bound \(m_i=O(H)\) is needed. In fact we have
\[
     \operatorname{diam} A_i\ge c_2 m_i,\qquad
        k_i:=|A_i|-1\ge c_3 m_i^2/H^2                            \tag{10}
\]
by narrow decorations and (7), both with absolute constants. The endpoint rule at a bounded gcd uses \(z_i=o(H)\) and \(d_i\ge H-1\) only. Unfold any chosen arm to its **actual** terminal label in Y by its final edge.

### Interpolation at unequal maxima

For any list of \(u\gtrsim J/H\) of these bins with one common g, the sum of their actual menus realizes its residue at every integer from the sum of minima plus \(o(J)\) to that same sum plus \(c_4 H u\), where \(c_4>0\) is absolute. This version does not assume \(m_i=O(H)\).

To see this choose \(R\to\infty\) sufficiently slowly that \(R H^2=o(J)\). Group the bins in classes \(B\le m_i<2B\) with B dyadic. There is a **largest** B with at least \(R H^2/B\) bins, since the sum of all the thresholds starting from \(B\ge(H-1)/2\) is \(O(RH)=o(u)\). All larger classes together have \(O(RH)=o(u)\) bins; keep their minima. Use just \(\lceil R H^2/B\rceil\) bins of this class initially. After subtracting minima and dividing by g, their sets are primitive, have diameters at most \(2B\), and by (10) have summed excess cardinality at least \(c_3 R B\) and summed diameter \(\gtrsim R H^2\). Their summed diameter is also \(O(RH^2)\), since \(B\le H^2\) eventually. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) the resulting sum contains an integer interval of width \(\gtrsim RH^2\), with lower endpoint \(O(H^2)\). It absorbs by overlap the full extrema of all other menus in classes at B and below, whose individual diameters are at most \(2B\). Restoring the scaling and the translations, all but \(o(u)\) summands have contributed their full diameter up to the initial \(O(RH^2)=o(J)\) combined loss. This gives the assertion, taking \(c_4\) smaller than \(c_0/2\) of (4). All numerical estimates are uniform in a fixed positive lower bound for \(uH/J\).

### A common list of targets

Suppose again that armed good bins of successful fold have positive density. Pick one g, an arm and traversal in each kept bin and fixed residues as in §5. In the physical case keep the original geodesic as reference throughout. Its bin price is the minimum \(H-1\) on every bin. In the logical case use the reference of §5. In both cases the reference length is \(O(d)\), so the retained k positions \(F_i\) are still separated by \(H-1\) with \(k\gtrsim d/H\). Freeze the reference on all other bins.

Partition this **reference length** axis into intervals of length J. A positive constant times \(d/J\) of the intervals contain \(\gtrsim J/H\) of the chosen starts: sum first over sparse intervals and use spacing on the remainder. A final incomplete interval may be ignored. Within each of these dense intervals use the spacing proof of §5 on a common translated grid at scale J in place of d, decreasing \(\rho\) to a fixed positive lower density and using \(c_4\) in place of \(c_0\). This finds two starts with difference in \([D-3u_0,D-u_0]\), where \(D\asymp J\) belongs to the **same fixed finite list** of eligible dyadics for all the intervals, \(u_0=4D/K\). The strictly intermediate bins of the retained class number \(u\gtrsim J/H\). The preceding unequal-maxima calculation therefore gives a true price D by (6), with \(o(J)\) errors. In particular the endpoint discrepancies, including both arms, are \(O(n_i+n_j)=o(H^2)=o(J)\). The selected arms were required to have suitable individual residues, not identical labels.

Equal actual labels give a genuine forbidden cycle. Otherwise the construction gives a real simple path of that price with distinct ends in Y. Its interior misses Y and belongs entirely to the chosen bins, their incident supports and the reference between their starts. Different J intervals use disjoint bins and disjoint connecting pieces, since they have disjoint **start** lists in the reference order. They use no other part of a later or earlier bin. The same fixed-price projection therefore bounds the number of these intervals by \(O(h)\). This contradicts \(d/J\gg h\), proving the armed-bin estimate in both settings.

### Completion

For (2) the remaining good unarmed bins give precisely the sparse logical contradiction of §6. For (1) almost every bin is good, successful and unarmed. Each has \(g_i=1\) and
\[
                         m_i-2d_i\ge\lambda H
\]
by the same damaged margin. The interpolation proof above also applies to the list of all these bins, with \(u\asymp d/H\). Use \(R\to\infty\) with \(RH^2=o(d)\), and in classes above the selected B hold the minima. All these minima are \(H-1\), so the omitted signed cost is \(o(d)\), including the uncovered geodesic edges. The interpolation loss is \(O(RH^2)=o(d)\). All other good unarmed bins contribute their full extrema to the resulting interval, proving \(E(A)\ge\lambda d/2\). No control of the maximum on an exceptional bin is needed.

In particular in a physical graph as in (1) strictly below N with a sparse initial low set, after deleting h arbitrary vertices any surviving edge with an alternative path has a short such path. More precisely if G before deletion has z low sites and order n, and e survives off Y and still belongs to a cycle, its shortest alternative has length
\[
                O\big(z+1+((1+h)n^2)^{1/3}\big).
\]
Apply the physical version with e itself first removed, charging its ends as two additional losses. Every remaining terminal price closes by that one edge, so its interval excess is at most zero. The same statement works at original order N **when \(h\ge1\)**: the individual comparisons in the proof are on single bins strictly below N as they omit the P vertices of many other bins. The projection uses \(h<N\). The assertion about a shortest alternative does not bound the ambient diameter.

[Further arithmetic checks](check_apex_tile_bank.py) and [receipt](check_apex_tile_bank.txt) verify the uneven summand selection and the cost scales. These are separate from the cited all-graph arguments.
