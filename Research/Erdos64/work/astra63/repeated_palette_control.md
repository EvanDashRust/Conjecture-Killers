# An identical raw menu at density one sixth survives whole-body comparisons

30 December 2026 UTC. An arithmetic obstruction to one approach to the [stopped-body problem](dense_private_descent.md). This strengthens [the distinct-menu fan control](no_raw_fan.md) by allowing a **single repeated numerical type** on a fixed positive fraction of sites. No physical realization of the menus is asserted. The identical menu may change from instance to instance. Section 5 separately gives a physical comparison on a proper subfan, without any inheritance of one-defect minimality.

## 1. The hit table

Take n positions, numbered 1 through n, on a unit path. Each has a private arm to the same receiver, costing two unit leads plus a raw menu. Give every position divisible by six the same label A and each other position its own label. Assume \(n\ge12\) and take any integer \(B\ge n+4\). Set
\[
 H_{ij}=\{4+|r-s|:r\ne s,\ r\text{ has label }i,\ s\text{ has label }j\}.
\]
Thus \(H_{AA}=\{4+6k:1\le k<\lfloor n/6\rfloor\}\). Construct one finite positive integer set per label. A hit means that the indicated sumset contains a power of two at least four. For every integer shift \(0\le t\le B\),

* one term of label i plus t hits exactly when \(2t\notin H_{ii}\),
* two terms of labels i,j plus t hit exactly when \(t\notin H_{ij}\),
* any sum of at least three terms plus t hits.

Every genuine pair of fan positions therefore misses, although the same raw label occurs at \(\lfloor n/6\rfloor\) positions. The unary exceptions are necessary because a unary hit doubles to a self-pair hit. They occur only for A and have the form \(2+3k\) with \(k\ge1\).

### Construction

Use the [earlier stage construction](no_raw_fan.md#the-menus) only on the labels other than A, with their original position numbers. Here are the details including the modifications. Put \(Z=16(B+n+2)\) and R the least power of two at least \(4096(n+1)Z\). Begin every label including A with
\[
                     [R,11R/8]\ \cup\ [2R,19R/8].
\]
These give all required hits of three or more terms by overlap of consecutive interval sums. They give no forbidden unary or pair hit since all forbidden shifts are positive and at most B. Start stage powers Q at \(32R\) and multiply by 32 at each new stage.

For an ordinary label at position i use unary entries \(Q-t\), one stage per class of positions and shift group as follows.

* For \(0\le t\le3\) use i modulo five.
* For each dyadic \(4\le K\le n+4\) use \(K\le t<2K\) and \(\lfloor i/K\rfloor\) modulo five.
* For larger unused shifts use one stage. In all cases restrict to \(t\le B\).

At two distinct indices in the first class the forbidden pair shift is at least nine. In the second it is less than \(2K\) or greater than \(4K\), and in the last it is smaller than either summand shift. Thus no unwanted hit occurs at \(2Q\).

For pair stages on the ordinary labels, use one stage of singleton cells with both roles at the same index. Then bisect the entire ordered interval recursively, one stage per depth, with each nonsingleton interval a cell split into left and right halves. Give left i and right j in cell c the respective entries
\[
                     3Q/8+cZ+i,\qquad 5Q/8-cZ-j-s
\]
for \(-n\le s\le B+n\), omitting \(s=4\) except at the singleton stage. Ignore positions of label A throughout these stages. At a common cell the sum hits Q at shift t exactly when the parameter \(s=t+i-j\) is available. This excludes the required \(4+j-i\) at distinct indices. Different cells have offset at least Z before the small corrections, and two same-role choices cannot hit.

For the new A stages use separate powers as follows.

1. Give A the unary entries \(Q-t\) for all permitted shifts in a single residue class modulo three other than two, one stage per class. For the remaining class give \(t=2\) its own stage, and all permitted larger shifts in this class a second stage. In this latter group every \(2t\) exceeds \(\max H_{AA}\), so all pair sums of shifts in the group do too. In the first groups they have the wrong residue modulo three.
2. Give A alone \(3Q/8\) and \(5Q/8-t\) for every \(t\notin H_{AA}\). At a separate stage give A only \(3Q/8\) and each ordinary label j the entries \(5Q/8-t\) for \(t\notin H_{Aj}\). All shifts here lie between zero and B. These are exactly the required remaining pair tests.

At any power stage the earlier entries are between R and \(19Q/256\). They cannot introduce new hits with the current stage at any allowed shift. The fractional entries are within \(Q/1024\) of the indicated fractions of Q. The only same-stage pair hits there are left-right sums at Q. Finally append \([S,2S-4Q_*]\) to every menu where \(Q_*\) is the last stage power and S the least power at least \(n^4Q_*\). With one earlier entry this always stays strictly between S and \(2S\) and with two last entries any positive forbidden shift keeps the sum strictly between \(2S\) and \(4S\).

Thus each menu has a unit change, cardinality at least \((1/2-o(1))\max P\) and \((\max P-2\min P)/\max P\to1\), but no interval \([a,2a+1]\). Each separate interval or stage range has upper end less than twice its lower end, and stages remain separated. The maximum is polynomial in \(n+B\) since there are \(O(\log(2n))\) stages.

## 2. Every whole-body test has a hit

Use [the template convention](no_raw_fan.md#what-the-method-can-test). A finite nonempty graph can have unit edges, called bare, and raw edges labelled by any of the above labels with arbitrary repetitions. A bare incident edge counts once for degree and a raw edge counts twice. Require counted degree at least three except possibly one site of degree two. The bare edges form a simple graph. Raw loops and parallel pairs count as circuits of length one and two in edges respectively, with the corresponding price test. A circuit can choose one price independently on each of its raw edges. Require at most B bare edges on any circuit containing raw.

As in the earlier arithmetic control, use the one-defect comparison and its bare consequences on the all-bare pieces. For example take the hypothetical unlimited comparison \(N=\infty\). Equivalently restrict to templates where these bare tests are licensed. No assertion of a fresh physical comparison at an unverified order follows from this arithmetic test.

**Claim.** Under those bare inputs every such template has a hit. Suppose otherwise. The table excludes raw loops and parallel edges of any type. Every simple circuit uses at most two raw edges.

It suffices to show that every nonbridge block W must have at least two sites of counted degree below three **within W**. Indeed a bridge block has this same property, and two distinct leaf blocks retain distinct losses away from their attachment sites. A component consisting of a single block is equally impossible. A bare nonbridge block has the property by the bare comparison. Fix a nonbridge block W with raw edges and suppose it has at most one such loss. Inside W call a bivalent vertex not incident to raw a spare. There is at most one.

### 2.1 Raw edges having bare bypasses

For naming only, partition the vertices into the connected components of the bare edges of W, including isolated vertices. If a raw edge has both ends in one component then so does every other raw edge. Indeed it lies on a common simple circuit with each other raw edge, and no third raw edge is available on that circuit. Thus all edges are within that component. Every raw edge has a bare bypass so by the unary rule every raw label is A.

Open W at a raw edge e. Every simple through path has at most one remaining raw edge. Give raw weight \(-2\) and bare weight one. All through weights agree modulo three. With no raw on the path the bare length is \(2+3k\), and with one raw the bare length is \(4+6k\), in both cases with \(k\ge1\). Substitution shows agreement of through weights on every child of the [reduced decomposition](clean_strands.md#decomposition-and-clean-pieces). All weights in the modular argument may equivalently be read as one modulo three.

A chain with degree-two interiors in W has at most one additional bare bivalent besides sites incident to raw. In particular a through chain without raw has at most two edges. A through chain with one raw has at most three bare edges. If the opening is just a path this contradicts the minimum unary or pair shift. Otherwise take a deepest nonseries node. Every nonmarker link there is such a chain and has at most one raw by extension to a root through path.

At a parallel node, if two alternative links include a raw edge, they form a circuit with at most four bare edges when one has raw and at most five when both have raw. In detail a path with r raw edges, r equal to zero or one, has at most two internal sites per raw edge plus its share of the spare. Hence it has at most \(1+r\) bare edges plus that same share of the spare, which is counted at most once across both paths. The required shifts are at least five and ten respectively. If all alternatives are bare, lengths one and two cannot agree modulo three, two unit links violate simplicity and two length-two links give a square.

At a rigid node use [the ordered bands](clean_strands.md#decomposition-and-clean-pieces). Each internal band link has twice its weight zero modulo three, so contains raw. There is at least one such link, since each band has a connected interior of at least two vertices. Each such link can be used with **any** other nonmarker link on a through route. Indeed by the [three-edge criterion](zigzag_choices.md#the-branching-nodes-at-a-fixed-count) an exception would require a three-edge cut containing the marker and that internal link. It is neither at a pole nor on a band seam. Hence there is only one internal link and no other raw link in this node. There is one two-site band, so the capped simple skeleton is the complete graph on four vertices. Its two triangles through the internal link avoiding the marker have that link in common and disjoint pairs of outer links. The internal link has exactly two bare edges, since its weight is zero modulo three and it contains one raw edge with at most three bare edges. Among the four outer links at most one is longer than one by the spare count. Thus one triangle uses just four bare edges and one raw edge, again impossible. This disposes of the bare-bypass case.

### 2.2 The two-component case

Every raw edge now joins different bare components. The common-circuit property forces them all between the same two components, and at least two raw edges are required. Call their endpoints contacts in each component. For any two distinct raw occurrences with labels i,j, any two simple paths joining their respective contacts in the two components have length sum belonging to \(H_{ij}\). These choices are independent. A trivial path is used when two contacts coincide.

We show both components are trees. Suppose one contains a bare nonbridge block J. Project each contact to its actual site on J or the attachment site of its hanging part. At least two projection sites occur by 2-connectivity of W. Every bivalent of J projects a contact except possibly one spare, because every branch at J must contain a contact. For any two distinct projections choose the corresponding occurrences, fix their exterior approaches and the other component's path. All simple lengths between those projection sites in J lie in a common translate of \(H_{ij}\).

These lengths have fixed parity since all occurrences of a given label have the same parity of position. Thus J is bipartite. Otherwise disjoint approaches from the two sites to distinct sites of an odd cycle, allowing trivial approaches, and its two arcs give both parities. The approaches exist by 2-connectivity. There are at most two distinct projections of contacts of labels other than A. Indeed two ordinary contacts at distinct projections have fixed mutual length in J by the table, and three such sites are impossible. On a cycle through two they are antipodal. A third on it cannot be antipodal to both. For a third off it take disjoint approaches to two different sites on the cycle. A hit away from the original two gives the same double-antipodality contradiction. If the hits are at the original two, each approach length must equal the other plus half the cycle, also impossible.

The bipartite J must have at least four bivalents by [spare unit](spare_unit.md), prescribing two bivalents (or arbitrary other sites as necessary). Color a bivalent red if it is a projection of a contact of type A. There are at most three nonred bivalents, two ordinary projection sites and one spare. If just one is red, there are exactly four bivalents and two are ordinary projections. The [two-spare theorem](fixed_two_spare_step.md) between those two contradicts their exact mutual length. Thus there are at least two red sites. Every two distinct red sites have all their path lengths congruent modulo six.

## 3. Two colored bivalents with up to three exceptions

**Lemma.** Let J be any finite simple bipartite 2-connected graph with no square. Color at least two bivalents red and leave at most three bivalents uncolored. Then some two red sites have a pair of simple paths whose lengths differ by two or four.

This lemma uses no minimality comparison. Suppose not. On any cycle of length \(2h\ge6\), the four distinct sites at clockwise offsets
\[
                          h-1,\ h+1,\ h-2,\ h+2
\]
from a red site t are not red. Otherwise the two arcs to t suffice. Furthermore, if a corner at such an offset can be reached privately from a red site s off the cycle, that is also impossible. Prepending the approach to the arcs gives the switch between s and t. A cycle graph itself is already excluded by the four uncolored positions.

Use [the piece reduction](movable_step.md#the-piece-containing-the-switch) as in [the forbidden-position argument](two_movable_sites.md#3-peripheral-cycles-with-one-forbidden-position). Here are the details needed to keep the fourth position. Pick a red s, suppress all bivalents and designate the strand through s as virtual. The retained vertices have degree at least three and there are no loops by 2-connectivity. If two nonvirtual strands are parallel, their cycle contains at least four bivalents, hence a red t. Either corner can be approached from s without earlier visit to the cycle, by connectivity after deletion of the other corner. All four specified positions from t must therefore be uncolored bivalents, impossible.

Otherwise forget a possible nonvirtual parallel to the virtual edge and take a final simple 3-connected piece R with virtual edge uv as in the cited reduction. To recall the construction, the two poles may have degree only two in the simplified graph but all nonpoles have degree at least three. The two-site case before simplification would already have given nonvirtual parallels, and order three is impossible by the nonpole degree. At a separating pair keep the pair and one component missing both old poles, with the pair as new virtual edge instead of any existing edge there. Such a component exists since the old poles are adjacent. The result stays 2-connected, with at least four vertices by the nonpole degree, and the order drops. Stop at R. Only u,v can have exterior incidences in the expanded nonvirtual piece. They are nonbivalent in J, and s is outside.

Use peripheral cycles of R avoiding u. They cover every edge of \(R-u\) by [cycle decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided) and 2-connectivity of \(R-u\). For each such expanded cycle every original corner can be approached privately from s. The unexpanded cycle is induced with connected complement, and each corner has an incidence to the complement. Start from u in this complement, replacing the approach up to v by an exterior approach there if uv is used, including when v itself is the destination. The exterior approaches from s to either pole exist by deletion of the other pole in J. Thus a red t on the cycle again gives four uncolored bivalents, impossible.

Nor can a nonvirtual off-cycle strand from a corner x contain red. At one of the four offsets from x there is a corner, since no bivalent on the cycle is red. Approach that corner from s privately, take either arc to x and extend to the red site on the off-cycle strand. The approach cannot use the open strand since it avoids x and begins outside the piece. This covers the spokes to u as well. Hence every other red site t lies outside the piece. Choose a peripheral cycle through v avoiding u, and a corner at one of the four offsets from v. Privately approach that corner from u inside the piece. No virtual edge is needed since v is on the cycle and distinct from that corner. The two arcs supply a u,v switch inside the piece. Two disjoint links from s,t to u,v in some order exist by 2-connectivity of J. Neither can enter the open piece since both poles are required ends and only they have exterior incidences. This proves the lemma.

The lemma contradicts the congruence modulo six obtained in Section 2.2. Thus both bare components of W are trees.

## 4. The two trees cannot supply the required degrees

Index leaves by the distinct raw occurrences, keeping repeated labels separate. Each tree is spanned by its contacts. Regard each occurrence as a leaf at its contact by adding zero-length twigs when needed. The splits on the occurrence set from all the edges of both trees are compatible. Indeed if two splits crossed, choose one occurrence in each of their four intersections. In each tree pair occurrences on the same side of its splitting edge. The two paths in that tree are disjoint, even allowing a trivial path. The different pairings thus give a simple circuit through four raw edges, impossible.

The sum of the two tree distances is itself a tree distance. For completeness, orient all splits away from a fixed occurrence. Their away sets are nested or disjoint. Build the inclusion tree adjoining any missing singletons and the whole set, with the fixed occurrence at the root. The edge for each split has length the sum of its multiplicities in the two unit trees. Missing singleton splits have length zero. Add a zero-length terminal twig at the root as needed and suppress degree-two interiors. Two occurrences are separated by precisely the edges representing their separating splits, with those multiplicities. All pair distances in this tree are therefore at least five by Section 2.2.

With at least three occurrences, the pendant length at any leaf is the sum of its two original exclusive lengths before joining the span of the other contacts. These count precisely the singleton splits. At most one such sum can exceed two. Otherwise two distinct occurrences each have an exclusive path of at least two edges on one of the two original trees. Each contributes a bivalent interior site not incident to raw, and the sites are distinct since exclusive paths at different occurrences are disjoint in their open interiors. This contradicts the one-spare allowance.

A tree with at least three leaves and no degree-two interiors has two leaves meeting the same branch site both of pendant length at most two under this allowance. For a star choose any two ordinary leaves. Otherwise each end of a longest path of the tree of internal sites has at least two leaf neighbors, so one such group avoids the exceptional leaf. This gives distance at most four. With just two occurrences the original trees are paths of total length at least five, already giving at least three bare bivalents. Both cases contradict the degree requirement and prove the claim of Section 2.

## 5. A genuine local comparison at the endpoints

For contrast suppose there is an actual bare path of d edges, \(d\ge3\), with private two-unit-lead ordinary arms of raw menus \(P_0,\ldots,P_d\) at all its sites to the same y, and the whole union dyadic-free of order strictly below N. Each raw part has degree two at its two poles and all other degrees full. Only this subfan is used. No assertion that the surrounding host is one-defect minimal is required.

Identify each endpoint base with the first pole of its arm instead of using the base lead. Join the other poles of these two arms by one edge apiece to a fresh w and add wy in place of their leads to y. For \(d\ge4\) optionally discard any one interior arm. Keep all other interior arms intact. The graph is smaller, simple and full except possibly the discarded base. In particular both endpoint bases and w have degree three and y has at least two retained interior arms plus wy. One cannot discard a middle arm at d=3 by this argument.

Any dyadic using wy lifts by the corresponding old endpoint arm of equal total price. Any dyadic avoiding w is old in lengths. Thus the forced dyadic uses both endpoint arms at w and lies in
\[
 d+P_0+P_d+2
 \quad\text{or}\quad
 d-(l-k)+P_0+P_d+P_k+P_l+6
\]
for retained interior indices \(k<l\). Indeed the endpoint path on the remaining fan is straight or uses a single y visit. If the same unordered endpoint menus are available at distance \(d-2\) elsewhere on a true such fan, the first option is excluded. Then the four-arm test must survive every permitted single deletion. This conclusion concerns separate witnesses, without requiring all of them together on a circuit.

The table in Section 1 always permits the four-arm hit at the relevant offsets, illustrating why this comparison alone does not close the problem. Its initial two intervals provide three-term and longer hits also at all shifts up to \(n+6\).

### A check on the price actually repeated

Let U be any common submenu of **whole** arm prices at a set R of positions on a unit rail, with disjoint open arms to the same receiver off the rail, each meeting the rail only at its base. Every pair of distinct positions admits all prices in \(U+U\) together with their rail distance, with just one receiver visit. For any nonempty finite set \(\mathcal Q\subseteq (U+U)\cap\{4,8,16,\ldots\}\) one therefore has
\[
 |R|\,|\mathcal Q|\le 1+\operatorname{diam}(R)+\operatorname{diam}(\mathcal Q).
\]
Indeed all sums \(r+Q\) for \(r\in R,Q\in\mathcal Q\) are distinct. A collision uses the smaller Q in two whole arms and closes to the larger power by the intervening rail.

More sharply, if R contains k positions in progression with step six, then \(k\le c\) for every \(c\in U\) not divisible by three. Choose the first dyadic D above \(2c\) in the residue of \(2c\bmod6\). Then \(D\le8c\) since doubling alternates the two nonzero even classes. If \(k>c\) two positions have distance \(D-2c\), a contradiction. In particular every genuine two-lead arm at all k positions with the same raw menu contributes such a c. On one raw body add a new bivalent vertex between its poles. This is below N in the subfan setting, so a forced dyadic gives a whole arm price c that is itself a power of two. The numerical construction above uses growing prices. It does not model repetitions of every-sixth-site arms at bounded price on arbitrarily long paths.

There is also a sharp limitation on simply freezing the A menu in Section 1. Every A occurrence has an ordinary neighbor i. For every raw A price a, the raw i menu must miss at the unary shift \(a+5\), by the actual adjacent pair test. The table prescribes all ordinary unary hits through B, hence forces \(\min P_A>B-5\). In any fixed-menu refinement one must allow these additional ordinary unary holes. This limitation is independent of the progression test.

## 6. Scope and controls

The arithmetic model works with the same menu at density tending to one sixth even when arbitrary graphs of whole raw copies are tested at the stated connector cap. The proof of Section 2 uses the bare comparison, the spare and two-spare theorems, and the structural graph inputs cited above. It does not supply any physical raw body having the constructed menu. In particular the result leaves open tests using internal sites or partial paths in true stopped bodies, inheritance of an exterior at a stated scale, and structural estimates not captured by whole menus. There is no conclusion at unbounded n with **one fixed** menu.

The [finite controls](check_repeated_palette_control.py) and [receipt](check_repeated_palette_control.txt) test the numerical table, the four forbidden offsets, the deepest-node length calculations, the coloring lemma on small bipartite blocks, the progression test and the fusion identities. They do not prove the graph comparisons or construct counterexamples.
