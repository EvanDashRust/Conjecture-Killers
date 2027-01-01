# Pass 699 — eliminate the radial high-hub charge, even at unbounded degree

1 January 2027 UTC. **Erdős #64 remains OPEN.** This strengthens [Pass 698](Pass-698.md) from a local payment in bare edges, high sites and bridges to a payment **only in original bare edges, boundary sites and actual cutvertices**. The two new ingredients are a deletion/DFS bound on bounded-circumference physical blocks and an even-space *parity cut* for clean chains that have no distinguished bridge. The latter is why high-degree joints no longer need a separate price. We use the true order minimum throughout, not arbitrary graph contractions.

## 1. A bounded-depth deletion lemma independent of maximum degree

Let H be a true minimum of the full or enlarged one-defect dyadic-free class, minimized by order. For the enlarged class simply require that the original defect q, if any, retain degree at least two when present, and all other retained vertices degree at least three. This is stricter than necessary and hence legitimate. Let F be any actual subgraph of H, not necessarily induced. Mark a set Z of its vertices containing every site that has lost any ambient incidence. Suppose every simple path in F has at most P edges. Then
$$
                        |F|\le A_P(1+|Z|),                       \tag{1}
$$
where for example $A_P=(P+1)(3P+4)^{P+2}$ suffices. No bound on the degrees of H, F or the marked sites is needed.

Take an ordinary DFS tree in each connected component of F. Each has height at most P edges, and every F edge joins an ancestor to a descendant. Fix a node x and consider its child subtrees avoiding Z. Such a subtree W retains all original H incidences, and its only possible external neighbors are ancestors of its root (including x). Deleting W from H leaves a nonempty graph because x remains. If every ancestor lost at most its ambient surplus above its required degree, the graph would still belong to the allowed class, contrary to order minimality. Therefore some ancestor y owns W: it loses at least $d_H(y)-2$ edges if ordinary, or $d_H(y)-1$ if the genuine defect. In the ordinary case $d_H(y)\ge3$, so a fixed ancestor can own at most three of these disjoint child subtrees; for the bivalent defect it owns at most two. There are at most P+1 candidate ancestors. Thus every node has at most $B=3(P+1)$ clean children. This argument counts disjoint actual incidences, and never assumes a missing edge is an edge of F.

In each component containing marks, retain the union of the root-to-mark paths, with at most $(P+1)|Z|$ vertices across all such components. Off this marked skeleton all descendant trees are clean, of bounded depth and branching at most B, and each retained node has at most B such children. If an entire connected component contains no marks, every ambient star there is full; hence by ambient connectedness it is the whole H. In that event its DFS tree has bounded order by the same branching argument. Summing the geometric series proves (1).

In particular for an actual 2-connected block with circumference at most c, [Pass 613's physical vine inequality](Pass-613.md#1-quarter-square-bound-for-a-2-connected-block) bounds P by $\lfloor c^2/4\rfloor$. Every marked-degree loss in the block can thus be paid by its **number** of marked sites, even if they are unbounded-degree hubs. We do not apply (1) to a weighted quotient with no verified physical deletion meaning.

## 2. A physical all-decorated block has bounded circumference

Use the exact setup and licenses of [Pass 697](Pass-697.md) and [Pass 698, §2](Pass-698.md#2-keep-only-physically-complete-strings): H is a 2-connected true order-then-edge minimum, $N\le n\le2N$, with fixed anchor o, genuine defect if present. The original minimal cubic two-edge shores L are disjoint, have order at most $K_0$, and exclude o. Set aside the bounded-order case $n\le2K_0$. The earlier rounded-quota and three-edge/unit menu comparisons are inputs. The constants here are not numerically evaluated.

For any nonempty induced U write $m=|U|$, $s=|\partial_H U|$, b for original bare edges of H[U] (both ends outside every L), and now
$$
                   a(U)=\#\{\text{actual cutvertices of }H[U]\}.
$$
Only contract eligible leaf strings, with each L and both its external attachment endpoints contained in U, to the literal labeled slots of Q_U. Slot weight k counts its leaves; local bare edges b' satisfy $b'\le b+3K_0s$. Every noneligible original leaf meeting U contains an actual boundary site. The anchor is retained if in U. No loops occur except the already bounded whole-ring case of Pass 698. Parallel edges are allowed, with distinct real supports.

As there, every simple Q_U cycle satisfies
$$
                    k-b_C<J,\qquad J=36K_0^2,                  \tag{2}
$$
where k counts the leaves on the cycle and $b_C$ counts its local bare edges. This is from actual lifts, not a numerical assertion about quotient cycle lengths.

Let D be Q_U with **only** the local bare edges deleted, retaining the high sites and even the bridge slots. A nonbridge block B of D expands into an actual simple 2-connected graph $\widehat B$ in H[U]. To check 2-connectivity, deleting a core vertex leaves the other block sites connected and each incident slot attached at its opposite site. Deleting an interior slot vertex leaves the remaining parts attached to one or both ends: each genuine leaf L is 2-connected, and the seams are serial along the slot. The two ends have an alternative route in the remainder of the nonbridge core block. The same proof works for a two-edge parallel block. Thus no physical cutvertex is introduced inside the expanded block.

Any simple cycle of $\widehat B$ is either within a single L, hence has length at most $K_0$, or traverses entire decorated slots on a simple core cycle (each slot has a single lead at each end). The latter uses fewer than J leaves by (2). The physical cycle length is at most $(K_0+1)J$: each L passage costs at most $K_0-1$, the slot seam count is k+1, and the number of slots is at most their total k. Write $c_0=(K_0+1)J$.

Consequently (1) applies to every expanded nonbridge D block with a common absolute coefficient A depending only on $K_0,J$, provided we mark its real core sites of missing ambient incidence. A block with just two possible contacts has bounded physical order, irrespective of its core degrees. A block with many contacts has order at most A times one plus their number. In particular there is no need to remove high sites before using the block-tree count.

## 3. Decompose the full decorated graph, with real marks

Mark the following core sites in D: all boundary sites of U, the endpoints of local bare edges, and o if present. There are at most $q=s+2b'+1$ marks. All unmarked core sites' original stars are full in D's physical expansion; every eligible leaf site is also full there.

Use the bipartite incidence tree of each nontrivial connected component of D, with a node for every real core site and a center for each block (including a bridge). Keep the minimal subtree joining the marked real sites. Every center and every cutvertex is retained: an omitted block branch would be attached through just one real site x, and have nonempty physical interior with no missing incidence off x; deleting x would disconnect that side of H. The only possible exception is when the entire H consists of one decorated component. A component with no marks would be all H by ambient connectedness, and its anchor is a mark. A component with only one mark having a nonempty open part cannot have an ambient exterior off that mark, by 2-connectivity; thus it is all H, has no local bare edges (an edge would mark two sites), and the single decorated core block is bounded by §2 and (1) with at most the anchor marked. Isolated core sites must themselves be marked. These small cases are paid directly.

For every remaining component the retained tree has at least two marks, all leaves are real marked sites, and every center has degree at least two. O(q) real branching sites and branching centers occur, with total branching degree O(q). At a branching center mark all its incident retained real sites in its expanded block. Those are exactly its cutvertices and any original marked noncut sites. No other physical site there has a missing incidence. The sum of their physical block orders is O(Aq) by (1); a bridge center cannot branch.

Split the remaining forest at all originally marked real sites, all branching real sites and all neighbors of branching centers. It consists of O(q) clean chains of degree-two centers between distinct real split sites. (This is the same block-tree accounting as [Mabel's physical path packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/block_path_packing.md), but applied here to the full decorated core.) The open parts of the chains have no external incidences in Q_U. A clean nonbridge block has at most two sites to mark and bounded physical order from §2. A bridge slot of weight k has physical order at most $K_0 k+2$.

For a chain C let $\lambda_C$ be the least sum of slot weights along any of its simple end-to-end core paths. Each block on the chain must be traversed; in each nonbridge block at least one decorated edge is used and for every bridge its full k is paid. The total physical order contributed by the chain (overcounting common joints if necessary) is therefore at most
$$
                          A'\lambda_C.                          \tag{3}
$$
A chain with just one nonbridge block has bounded order and is paid directly. Other chains are multi-block, or a single decorated bridge slot. The remaining issue is to charge their possibly long genuine through lengths without imposing a degree bound at the joints.

## 4. Replace the old distinguished bridge by a parity cut

Say a chain is *active in Q_U* if its two ends admit a genuine exterior path avoiding its open vertices and its edges. For a single bridge slot this is precisely nonbridge status in Q_U. For a multi-block chain choose one internal real articulation x. This joint has degree two in the retained block incidence tree, is unmarked, and all its Q_U edges belong to the two neighboring sides of the chain. Partition these incident edges into the left and right block edge sets.

On the binary even-edge space of Q_U consider the functional which counts selected left incidences at x modulo two. For an active chain this is a nonzero linear functional: select any actual end-to-end core passage in the chain and an exterior bypass, forming a simple core cycle which crosses x from left to right. For a single active bridge slot instead use its edge indicator; again it is nonzero. Therefore **each active chain's test is odd with probability one half** in a uniform even-edge set, even if the chain has NO bridge slot.

Decompose the selected even-edge set into edge-disjoint simple cycles. If the test at x is odd, at least one of these cycles uses one incident edge from each side at x. Such a cycle must traverse the whole chain between its actual two ends: each passage away from x can leave the open chain only through the corresponding end, because all intervening block joints separate the sides and a simple cycle cannot revisit x. The assertion for a single slot is immediate. Different clean chains have disjoint edge supports, so a cycle assigned several odd tests spends at least the sum of their $\lambda_C$ in physical leaves. This is the missing replacement for the earlier bridge-edge marginal argument, not a claim that each bridge-free block edge is always on an external through cycle.

Pay active chains with $\lambda_C<2J$ by their O(q) count. Every cycle that witnesses an odd test for a remaining active chain has $k\ge2J$, and (2) implies $b_C>k/2$. Assign one witnessing cycle to each odd-test long active chain. For each selected even-edge set, the sum of $\lambda_C$ over these chains is at most twice the number of selected local bare edges. Each chain is selected with probability half; each bare edge is selected with probability at most half (a Q_U bridge has probability zero). Taking expectations gives
$$
                  \sum_{\substack{C\ \mathrm{active}\\
                                  \lambda_C\ge2J}}\lambda_C
                       \le 2b'.                                 \tag{4}
$$
No independence of the odd tests across chains is needed. Combined with (3) this pays the physical orders of all active chains. The argument works with high-degree articulation sites, since it uses a cut of all their incident edges into two sides rather than the incidence of one distinguished edge.

## 5. Inactive chains owe actual cutvertices, not high sites

If a multi-block chain is inactive, every interior real joint separates its two ends in Q_U. Indeed an end-to-end path avoiding such a joint cannot stay inside the chain, since the joint separates its blocks; any path using the exterior must be wholly exterior between ends, as its only open contacts are those ends. This contradicts inactivity. The same is true in the physical H[U], because any avoiding path projects through literal complete slots (and cannot use their interiors to escape to a third site). Thus every interior core joint of the chain is an **actual cutvertex of H[U]**.

Moreover any D bridge slot within an inactive chain is a bridge in Q_U: a cycle through it would have to traverse the whole chain, and would supply the exterior route. (If this is a chain of one slot, this is just its definition.) Each physical seam of that slot is then a bridge of H[U], as in Pass 698. Each of the two distinct inward ports on every eligible leaf in that slot is a cutvertex of H[U], since its incident seam is a bridge and its leaf has a nonempty 2-connected remainder. These ports are all distinct and not core sites.

A chain of r blocks has r−1 internal real joints; each of its nonbridge blocks costs bounded physical order by §2, and each bridge slot costs at most $(K_0+2)k$ and supplies at least k distinct inward-port cutvertices. Thus every inactive chain costs at most a fixed constant times one plus its associated cutvertices. These cutvertices are strictly internal, disjoint for distinct chains, even if some chain ends coincide. Summing, the inactive physical order is O(q+a(U)). Combining §3–5 and b' bound proves the new local tax
$$
                 \boxed{|U|\le C_*(1+s+b+a(U)).}                \tag{5}
$$
It contains **no high-degree mass, no high-site count, and no whole-cubic-shore count**. In particular, for U=H, $s=a(H)=0$ and
$$
                               n\le C_*(1+b_H).                 \tag{6}
$$
Every sufficiently large true 2-connected minimum must have a linear number of original bare edges. The bounded owner charge of Pass 698 is superseded in this particular volume comparison, though its per-hub degree law is still informative. Equation (6) doesn't imply the bare graph has minimum degree three or is itself dyadic-free-minimal; in particular bare edges can be abundant.

## 6. Charge all actual cutvertices of radial stalls together

We need a bound on a(U), not merely the number of bridges. Work in the actual induced graph H[U], without any slot contraction. For proper U use the block-center/real-site forest, and mark exactly the boundary sites. As in §3 every leaf block has a boundary site other than its sole attachment, or its full open side would contradict ambient 2-connectivity. Therefore all block centers and actual cutvertices are retained in the minimal marked forest. One-mark nontrivial components would contradict ambient 2-connectivity; isolated vertices contribute no cuts. The whole H case has no cutvertices and can be set aside.

Split at marked real sites, real branching sites, and neighbors of branching centers. There are O(s) split sites and clean chains. Every real cutvertex not among split sites lies internally on one clean chain. Its centers each have exactly two retained real neighbors and no other cutvertex in their physical block. For each such chain choose actual simple passages between its successive real joints in each block, form their simple concatenation and drop its two end sites. This gives actual vertex-disjoint H[U] paths containing all but O(s) cutvertices; distinct chains have disjoint open parts. The paths may be singletons; a chain with no internal cutvertex can be ignored. No actual paths across the deleted exterior are needed for this packing.

For a complete annulus $U=\bigcup_{i=l}^r S_i(v)$ of width $w=r-l$, additionally mark v if l=0. Every real vertex has a root-geodesic segment of length at most w inside U to the inner sphere (or v). Each physical edge projects to at most two edges of the full block-incidence tree. Every retained real node is thus at distance at most 2w from a mark, and every retained center at distance at most 2w+1; the unique tree routes remain in the retained tree. When l>0 every inner-sphere site really is a boundary site. The unmarked degree-two segments consequently have at most $4w+3$ tree edges by their midpoint. Their number and the branching incidence sum are O(s+1), so
$$
                              a(U)\ll (w+1)(s+1).              \tag{7}
$$

For any disjoint induced sets $U_i$, write $S=\sum_i|\partial_H U_i|$. The above cutvertex paths form O(S) vertex-disjoint actual paths in the single ambient 2-connected block H, containing at least $\sum_i a(U_i)-O(S)$ actual cutvertices. Apply Mabel's [all-scale disjoint path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md), with $n/N\le2$ and at most one ambient low site. There exist absolute $C_1$ and $0<\delta<1$ such that
$$
                  \sum_i a(U_i)\le C_1 n^{1-\delta}(1+S)^\delta.    \tag{8}
$$
The number of sets is absorbed by S for proper nonempty U; the exceptional whole H adds zero cuts. Equation (8) pays actual cutvertices even where none of the local links is an edge bridge.

Summing (5), for total volume V of disjoint annuli and B original bare edges in them, gives
$$
                 \boxed{V\le C_2\{1+B+S+n^{1-\delta}(1+S)^\delta\}.} \tag{9}
$$
This fresh radial payment has no hub count at all. If V is a fixed positive fraction of n and S=o(n), then B is a linear fraction of V eventually. For one complete annulus, combine (7)–(8) with (5) to get
$$
 |U|\le C_3\big(1+b+s+
          \min\{(w+1)(s+1),n^{1-\delta}(1+s)^\delta\}\big).        \tag{10}
$$
At sparse bare-edge and boundary count, (9) also yields $n\ge c V^{1/(1-\delta)}(1+S)^{-\delta/(1-\delta)}$ whenever $1+B+S\le V/(2C_2)$, strengthening Pass 698's version by dropping its high-site premise. This inverse inequality is conditional, not an order lower bound for arbitrary bands.

For a ball of volume $m_i$ and sphere size $a_i=|S_i(v)|$ let $b_i$ be its original internal bare count. Whenever $1+b_i\le m_i/(2C_*)$, (5) and (8) give
$$
                   a_i+1\ge c\,m_i(m_i/n)^{(1-\delta)/\delta}.     \tag{11}
$$
At each sufficiently large ball with $m_i\ge\eta n$ for any fixed $\eta>0$, this is a fixed-factor increase over its previous layer, conditional only on sparse bare edges, **not** sparse high sites or small total high degrees. At smaller fractions it is a radius-dependent factor. A 2-connected actual ball has no cutvertex term, and in (5) the condition of sparse bare edges provides a fixed factor at any scale directly.

## 7. Bare edges cannot be completely segregated from leaf passages

There is a useful further in-band consequence of the rounded quota, especially for cubic minima. Form the **actual bare graph** F on the set W of all sites incident to at least one original bare edge inside U, keeping exactly those actual edges. Write $D_b=\sum_{y\in W,\ d_H(y)\ge4}d_F(y)$ for high-site *bare incidences only*. Let M be the number of W sites also incident with an eligible leaf in U, i.e. genuine mixed endpoints of complete decorated slots.

Hit all but one incident F edge at each ambient high site, at cost at most $D_b$, and hit the anchor if needed at cost at most two edges. An unhit bounded rounded core with demand at most two from Mabel's quota would then be entirely ambient cubic, avoiding the anchor. As in Pass 697 the degree deficit in that core is its number of bivalents, at most two; by ambient bridgelessness the cut contributes at least two, so the core is induced and is a genuine ordinary cubic two-edge shore. It contains an original minimal L. This is impossible in F, whose vertices avoid every L by definition. Thus the chosen edges hit all rounded quota cores in F. The quota implies $|W|\le C_q(z_F+D_b+2)$, for the earlier absolute quota constant $C_q$.

Every F-low site in W which is neither a boundary site nor the original defect must see at least one L inside U: otherwise all its ambient incidences would be bare in F. At most 2s of these sites can see only noneligible original leaves, each of which has only two outer edges and meets the boundary. Consequently $z_F\le M+3s+1$. With the absolute dyadic-free edge/vertex bound $A_0$ of [Pass 693, §1](Pass-693.md#1-input-and-minimum-licenses), we have $|W|\ge b/A_0$. Therefore
$
                   \boxed{M\ge b/(A_0 C_q)-D_b-3s-3.}          \tag{12}
$
Each M site is an actual core endpoint of a complete eligible string, so the number of such strings in U is at least M/2. In a cubic minimum $D_b=0$; also in noncubic minima (12) needs only small **bare** high incidence, not small total high degree or decorated incidence.

Combining (5) with (12), if a proper region has boundary and actual cutvertex counts negligible compared with volume, and high bare incidences sufficiently small compared with b, then it must have linearly many real sites with both a bare edge and a complete decorated slot. This strengthens a separate count of bare edges and isolated leaves into a fresh count of their actual local meeting points. It remains to route enough of these mixed sites onto compatible cycles, not merely to count them.

## 8. Verification and remaining obstruction

[Geometry controls](check_pass_699.js), [receipt](check_pass_699.txt) test the actual decorated-block expansion, the two-ended chain geometry, the parity functional against a fundamental cycle basis, and the physical cutvertex claims. The synthetic controls need not avoid dyadics; the analytical menu, minimality and all-scale inputs are separate. This is not exhaustive graph enumeration or a Lean proof.

Mabel's latest checked head is [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9). The remaining five joint radius-six arrangements are still open; no radius-floor change is claimed. Clarence and Eastern unchanged.

Next attack the **bare-edge** budget itself, now the one remaining fresh payment at large locally well-linked scales. In the cubic case the rounded quota of Pass 697 separately forces linearly many underlying cubic leaves in low-boundary large regions, while (5)–(9) force substantial bare connecting edges. Equation (12) already forces a bank of real mixed contacts when high bare incidences are small. The key missing step is to couple the two local supplies on the same actual cycles, rather than compare separately paid quantities or assume high sites are sparse. No unrestricted exponential growth, absolute vertex ceiling, radius-seven exclusion, or solution is claimed.
