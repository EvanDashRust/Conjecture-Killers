# Bounded physical patches seen from a weighted skeleton

This is a transfer lemma for the [lowest violating node](lowest_route.md). It is useful because a uniform vertex in a physical expansion may lie deep in the interior of a slot, even when that slot has only two logical ends. The density in the conclusion is per **skeleton vertex**. All constants can depend on the fixed parameter A. The first assertion has no upper bound on the degrees.

## Statement

Use opened simple rigid skeletons G with their actual private slot expansions as in [the physical formulas](general_pole_geometry.md). These are subgraphs of bodies of order below the one-defect minimum N. Assume the [circuit inequality](lowest_route.md#weight-on-a-region) with fixed positive \(\eta\) and fixed \(K_A\). Let F be a subgraph on n skeleton sites with \(d=o(n)\) sites D covering every lost skeleton incidence, including the ends of omitted marks when present. Suppose \(n\to\infty\). All uses of unbounded sequences here express uniform comparisons at fixed A, not a sequence of different least counterexamples.

For each fixed \(k\ge4\) there is a bounded-order physical 2-connected patch over F containing at least k skeleton sites, with a unit change on every pair of distinct skeleton sites in the patch. If the logical degrees are uniformly bounded, there are **linearly many vertex-disjoint** such patches avoiding D. At unrestricted degrees the first assertion can instead ensure a new active link for every additional forbidden set of \(o(n)\) marked sites, as detailed at the end. It does not promise to avoid all those sites. Here active means a nonbare slot. Each patch consists of the full expansions of the edges of a logical 2-connected graph in F. Its only possible exterior contacts are skeleton sites. All sizes, multiplicities and orders of the small patches are measured in the actual graph unless explicitly called logical.

We prove the extraction since the usual [star cutoff](direct_star_cutoff.md) counts all physical sites and may return a set inside just one slot. This proof uses the same stable-expander and spoke inputs.

## Logical weight and the price cutoff

Every subgraph of G is 2-degenerate. A subgraph of minimum degree three would give a physical minimum-degree-three subgraph on restoring its slots, impossible below N. Degrees at the anchors cannot decrease relative to the logical degrees. Thus there are at most \(2n\) edges. There are at most \(2d\) bridges in F by contracting its nonbridge components. Every node of forest degree at most two contains damage by the three-edge cut test in the original 3-connected skeleton. Branching nodes are paid by leaves. The [circuit average](lowest_route.md#weight-on-a-region) gives total child maxima \(O_A(n)\) over the nonbridges.

Fix a sufficiently large integer s, put \(\theta=s^{-5},\ J=s^8\). Mark D and mark both ends of each bridge and of each edge with maximum physical price above J. Omit these edges and restore the other slots completely, keeping even the isolated skeleton sites. In the resulting physical graph X, all sites below degree three are among the marked original skeleton sites Z. For s large enough in terms of A, \(|Z|\le\theta n\) eventually. Include at least three original sites in Z by padding. One may include any other \(o(n)\) forbidden skeleton sites as well.

Call all n skeleton sites **original**. Every surviving slot has bounded order \(K=K(J)\) by the [price-to-order proof](maximizing_routes.md#at-the-actual-minimum), since the sum of its child maxima is at most twice its physical maximum. We also need the substantially smaller bound \(8J^2\) on **simple path lengths inside a slot**, including subpaths not traversing its full length. Each cycle in a child has length at most twice its longest terminal length by two disjoint links from its ports. A simple path in it therefore has length at most four times the square of that longest length, by partitioning a shortest connection at successive hits as in the same proof. Sum over the serial children, whose longest lengths sum to at most J, and add at most J joining edges. This proves the claim without estimating \(\log K\).

## A minimal set counted only on original sites

For W in X write \(m(W)\) for the number of original sites and let c count sites of W that are marked or missing any X incidence within W. Minimize W by inclusion subject to
\[
     m=m(W)>0,\qquad c(W)\le g(m)=\theta m+\frac{m}{s\log_2(2m)} .
                                                                    \tag{1}
\]
Use the induced graph. Existence follows from X. Minimality gives connectedness by discarding massless components and adding charges across the others. The sum of the g values of the components is at least g of the sum.

Each component of W off its original sites sees two different original sites in W. Otherwise it has at most one contact. With a charge inside, dropping it preserves m and cannot increase c. Without a charge all its stars are full. Keep its one possible contact and prune a leaf contact when necessary to contradict N. Thus every such component belongs to the bounded slot of its two ends. This allows more than one component assigned to the same slot.

For a nonempty proper partition of W let S be either side with a originals and let y be the outside vertex boundary of the **smaller side by physical order**. The following bound applies on both sides:
\[
                       |S|\le (1+3K)(a+y).                        \tag{2}
\]
Any nonoriginal component in W belonging to a slot with both ends among the a sites and the original boundary sites costs at most K per such edge, hence at most \(2K(a+y)\) in total. Otherwise a component meeting S has an end on the other side outside that list. A path to the end forces a nonoriginal boundary site on the larger side or an original endpoint in the boundary list. For precision, when S is the larger side an end on the smaller side may be adjacent into S at a nonoriginal vertex of S, and that vertex is in the boundary list. In either direction a nonoriginal boundary site pays at most K for its unique slot. This proves (2), and also \(|W|\le(1+2K)m\).

Write u,v for the two original counts. If \(y\) is at least half the smaller physical order, expansion is immediate. Otherwise the smaller side together with its y neighbors and the larger side alone are proper. If either \(u,v\) is zero, (2) already suffices. In the remaining case splitting costs at most \(2y\) more charges, since all losses are confined to the common y sites, and g is nondecreasing on the positive integers. Hence
\[
                     2y> g(u)+g(v)-g(m)
                       \ge\frac{\min(u,v)}{s\log_2^2(2m)} .
\]
This gives expansion at least \(1/(C_{s,K}\log_2^2(2m))\).

## Applying the stable modulus

We show m is bounded at fixed s,J. Suppose it diverges. Put \(L=\lceil\log_2(2m)\rceil\), take \(R=\lceil C_{s,K}' L^2\rceil\) with a sufficiently large constant, and put \(\ell=\log_2 R\). Then the expansion and order hypotheses of [stable expansion](stable_expander.md), including its [prescribed-anchor proof](prescribed_anchors.md), hold in W. We use the [same consequences as the star proof](direct_star_cutoff.md#proper-tests-at-the-actual-stars). Deleting a set Q of \(q\le R^{325}\) physical sites leaves E with a central simple 3-connected skeleton T on \(a>R^{490}\) anchors. Off-anchor pieces are the connected components after removing the anchors in E, keeping separate the components hanging at the same anchor, with at most two anchor neighbors and physical order at most \(20R^2\). The modulus has an odd factor so no power path including prices one or two connects distinct anchors in E. In particular every edge of T uses a distinct nonempty piece.

All T anchors are original. A nonoriginal W component has size at most K and at most two exterior sites. If it contained an anchor in E, a three-fan in T to three anchors outside the component, lifted through the disjoint slots, would contradict these two exits. The anchors used here have degree at least three in T, independently of their physical degrees.

For each off-anchor piece P use p for its **original** count, d for its charge count from (1), and \(Q_P\) for its neighbors in Q within W. Set aside Q, every piece containing a site seeing two members of Q, all pieces adjacent to nonoriginal Q sites, and all pieces containing any original vertex with at least three logical neighbors in the original part of Q. The two-neighbor exception costs at most \(\binom q2\) pieces by square exclusion. The nonoriginal sites have degree at most \(K+2\). There are at most \(2q\) of the last exceptional vertices, since keeping only their edges to the original part of Q gives \(3t\le2(t+q)\) for t such vertices by logical 2-degeneracy. These exceptions cost only \(\operatorname{poly}(L)\) sites at fixed s.

For every remaining piece with \(p>0\) we have
\[
                                |Q_P|\le 2p.                       \tag{3}
\]
Indeed any adjacency to an original site in Q is along an original slot. If through a nonoriginal fragment, that fragment must also attach to an original site of P at the other end, since P is connected and contains such a site. No nonoriginal Q deletion affects that fragment. Thus the Q site is a logical neighbor of an original site in P. For \(p=0\), there are at most two such Q neighbors, the only possible original contacts of that fragment.

### Bad pieces

For a family I of pieces take their union with all their adjacent anchors and actual Q labels in W. Write \(t=\sum_{I}p\). This set V has
\[
     t\le m(V)\le t+2|I|+\left|\bigcup_I Q_P\right|,
     \qquad c(V)\le\sum_I(d+2)+\left|\bigcup_I Q_P\right| .
\]
There is no claim of free incidences at the labels. Put \(x_P=d-\theta p\) and \(h=\lceil\sqrt L\rceil\). Use the [two-size argument](direct_star_cutoff.md#the-number-of-copies-pays-for-all-their-boundary-labels) with (3) in place of the old label count.

* For \(s^2<p<h\), set aside pieces satisfying \(x_P+4\le p/(s\log_2(6p^2))\). There cannot be p such pieces of the same p and the same \(Q_P\). Otherwise t is \(p^2\) and (3) pays for all Q neighbors by two per piece. This violates minimality, since \(m(V)\le p^2+4p<m\) and \(c(V)\le g(p^2)\). The exceptional physical volume is at most \(20R^2 h^2(1+q)^{2h}=2^{o(L)}\).
* For \(p\ge h\), set aside pieces satisfying \(x_P+2\le p/(1000s\ell)\). There cannot be \(R^{400}\) of them. Their t would be between \(R^{400}\) and \(R^{404}\), and the q cost is at most \(t/(1000s\ell)\). Thus \(c(V)\le\theta t+t/(500s\ell)<g(t)\) with \(m(V)<m\). The exceptional volume is polynomial in L.

Call a remaining piece good if \(p\le s^2,\ d=0\). On every other remaining piece,
\[
                 x_P\ge 1/2+p/(2000s^2\ell).                    \tag{4}
\]
For \(p\le s^2\) use \(d\ge1\), including p zero. In the middle range \(p/(s\log_2(6p^2))\) is increasing and exceeds six at the lower end for s large enough. Also \(\log_2(6p^2)\le2\ell\) eventually. At \(p\ge h\) use \(h/(2000s\ell)\to\infty\). This proves (4).

Let e count all the set-aside physical volume, \(e=2^{o(L)}\). Put \(U_0=a+\sum_{\rm good}p+e\), and let j count the bad pieces. Summing (4) gives
\[
 m\le U_0+2000s^2\ell\left(\frac m{s\log_2(2m)}+\theta U_0\right),
 \qquad j\le 2\left(\frac m{s\log_2(2m)}+\theta U_0\right).          \tag{5}
\]
In particular \(U_0\ge m/(5000s^2\ell)\) for large m.

### Good pieces

Every good piece has full physical stars off its exterior. Each passage from one exterior site to another through it costs at most
\[
                            D_s=20(s^2+2)J^2 .
\]
Indeed any simple path there has at most \(s^2\) internal original sites. Each of the at most \(s^2+1\) intervening nonoriginal segments is inside a single original slot, so the simple path estimate in that slot applies. This argument bounds prices even when there are many physical sites of zero original weight. It also bounds paths to a Q site from a site in the piece.

There is a physical power path between two exterior sites through each good piece. Two different exterior neighbors at one interior site give price two. Otherwise fold its exterior contacts to a single new vertex. With at most one edge to the exterior the piece alone is a forbidden one-defect comparison. Otherwise the folded graph is simple and the new site is the only possible bivalent. The order comparison is available for order \(20R^2+1\) since the original physical body has order at least m and is below N. A forced dyadic opens between different exterior labels by physical cycle exclusion. At least one of these labels lies in Q, since power paths between T anchors in E are forbidden.

At each fixed power, two such paths cannot have the same pair of ends. The simple pair graph is square-free, since a square lifts with the common multiplier. Thus as in [the fixed-price count](direct_star_cutoff.md) there are at most \(a+2q^2\) pairs. Among pairs from anchors to Q, charge neighbors beyond the first at each anchor to different pairs of Q sites, then count pairs internal to Q directly. Put \(C_0=1+s^2\lfloor\log_2 D_s\rfloor\). It follows that
\[
                         U_0\le C_0(a+2q^2)+e\le2C_0 a
\]
eventually by the lower bound from (5). In particular \(a\ge m/(10000s^2\ell C_0)\). Also
\[
               \limsup j/a\le4\theta C_0<1/1000
\]
for sufficiently large s since \(J=s^8\). The ratio \(e/a\) tends to zero. The use of the **path price** in \(C_0\) is essential here. We do not need a small \(\log K\).

We record why the final step of the [physical star comparison](direct_star_cutoff.md#the-number-of-copies-pays-for-all-their-boundary-labels) still applies. All but at most \(e+j\) edges of T use good pieces. The expansion of T is at least \(1/(4R^2)\) as in the stable argument. A maximal matching of good links has at least \(a/(24R^2)\) members by the same unmatched half argument. The modulus H divides twice the price of any passage of a good link, so \(H\le2D_s\).

On each matched link fold the Q contacts to a single vertex. No parallel edges occur by the two-neighbor exception, taking only the incidences of internal sites. A dyadic there costs a pair of actual Q labels with a power price through the piece and its two poles. Distinct matched links cannot repeat the same pair and price. This discards at most \(O(q^2 R^2)\) links using even the coarse physical order bound. On the others use [bounded spokes](bounded_spoke.md) at physical size \(20R^2\). All comparisons through \(20R^2+3\) are available, the bare pole passages obey the anchor congruence and their prices are divisible by \(H/\gcd(H,2)\). Interior attachments and the required stars are physical. The power spoke has cost a' with \(2a'\) divisible by the two-part of H. Its end is a genuine Q label. The number of records of label, pole potentials, passage length, position and spoke cost is polynomial in R. Hence one record occurs more than \(R^{10}\) times.

Use [two compatible links](trunc_skeleton.md#choosing-two-links) and [the shared label closure](outside_residues.md#two-slots-and-an-actual-shared-label) on these **physical** links. Their two interiors together cost at most \(40R^2\) exclusions, and the rest of the 3-connected skeleton survives even one more deletion. Its anchor count is larger than any fixed power of R here, so the surviving component is the large one by expansion. The outside return has bounded price by \(D_s\) up to a fixed factor (a polynomial in R would suffice). Since \(H\le2D_s\) is fixed with s, the first eligible power past the lower threshold \(R^{40}\) plus the outside cost is at most a fixed multiple of that threshold plus cost, using the order of two modulo the odd part of H exactly as in the cited proof. It is below \(|W|/R^{14}\) eventually. The prescribed-anchor theorem gives the forbidden cycle. This contradiction bounds m at fixed s and J.

## Finding an adjustable block

The obtained W has \(m\ge s/2\). Indeed \(c(W)\ge1\), since otherwise it would have minimum degree three and order below N. Also \(c(W)\le2m/s\). On its m original sites retain precisely the logical edges having their **complete** expansions in W. Mark the charged original sites, and the retained ends of slots containing a charged nonoriginal site. Write b for the number of these logical marks, \(b\le3c(W)\le6m/s\). Every unmarked original site has its entire logical star in this graph Y. Indeed an omitted slot in the initial pruning marked its ends. For a retained slot missing from W, if no nonoriginal site of that slot is damaged then each retained end must lose a first edge. Otherwise every incident component off the two ends would be retained with its entire boundary, and each such component reaches both ends. This argument permits a slot containing both a direct edge and other paths.

Let t be the number of nonbare slots in Y. Deleting them leaves a simple physical graph with all logical incidences outside at most \(b+2t\) marked sites unchanged from the original 3-connected skeleton. Apply [the embedded estimate](embedded_loss.md) there to obtain
\[
                            m\le C(1+b+2t).
\]
Since \(m\ge s/2\) and C is absolute, choosing s sufficiently large gives \(t\ge m/(4C)\).

There are at most \(2b\) bridges. There are also at most \(2b\) nonbridge blocks. In fact in the block and cutvertex forest, every nonbridge block with at most two cutvertices contains a marked noncutvertex. Otherwise its noncutvertices form a nonempty set behind at most two sites in the original skeleton, with all their logical stars intact and omitting the two marker ends. There is a third site in the complement if needed by padding Z at the start with three distinct original sites. Every leaf block, including a leaf bridge, costs a different mark at a noncutvertex. The number of branching nodes is at most the number of leaves, giving the block bound including isolated components.

Because Y is 2-degenerate, blocks of order below k and bridges account for at most \(4kb+2b\) edges in total. At most \(2b\) further edges join two marked vertices. For s large in terms of k and C there remains a nonbare slot in a block of order at least k with at least one end unmarked. This edge is new if both ends of every previously used edge were included in Z. The order of W is bounded in terms of the chosen constants. Expand the block fully inside W. It stays 2-connected by the port completion and the absence of one-contact parts. Any two distinct block vertices have a simple path in it using the indicated edge, by two disjoint links to its ends, permitting trivial hits. The actual slot offers a unit change by [the unit passage theorem](unit_passage.md#two-terminal-consequence), trimming any leaf leads first and restoring them. Indeed each closed side is an ordinary series of full bodies, possibly with identifications. Fix the other passages. This gives the asserted physical adjustment.

For the bounded logical degree conclusion, take a maximal family of disjoint such patches avoiding D up to the fixed bound just proved. If sublinear, delete all their skeleton sites together with D, marking all new neighbors as damaged. There are still just \(o(n)\) damaged sites by the degree bound. The proof applies to this new subgraph, with the same fixed parameters, so gives a further patch. Its support is disjoint because the slots are private. This proves the positive density assertion. This last deletion argument is **not** used without a logical degree bound.
