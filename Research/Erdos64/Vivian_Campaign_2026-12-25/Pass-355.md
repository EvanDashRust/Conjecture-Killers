# Pass 355 — An arbitrary terminal tree pays its actual signed-edge budget

28 December 2026 UTC. **Written finite extension with independent controls.** Pass 354 supplied exact or nearly doubling intervals in small contact trees. Here we remove the small-contact restriction for a large-gap class of genuine terminal-tree regions: the occupied dyadic powers themselves become additive on the actual tree, with no optimization over fictitious overlapping paths. The final payment depends on the sum of the tree's signed edge costs, NOT the worst signed deficit of any individual proper pair. A simple counting condition on the bare subtrees then forces exclusion for arbitrary numbers of contacts at sufficiently large separation. Genuine central nonbridge multi-contact blocks and failed smaller-body intervals remain outside the result.

## 1. Actual terminal-tree hypotheses

Use the genuine low-path core S of an ordinary full body X below the one-defect minimum N with terminal gap (L,L+G). As in [Pass 348](Pass-348.md) and [Mabel's proper pair cover](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/proper_pair_trees.md), assume G>=2L. Then S is connected and induced, has diameter <=L, circumference <=2L, and every bridge separates the original terminals s,t. Every remote region Y off S has at least two distinct contacts, and every proper pair passage has price >=G.

Suppose ALL remote regions have the **actual reduced tree representation** of [Pass 354](Pass-354.md): internal vertices have logical tree degree at least three, leaves are exactly the t_Y contacts, and every tree edge is either an actual bare unit or an actual private connected chain offering an interval [l_f,u_f] of positive integer lengths with u_f>=2l_f+1. Paths along the tree use independent private chains. These representations follow, for example, for regions with no central three-direction block in the contact subtree if their smaller ordinary singleton blocks pass the two-lead interval test of Pass 354. We require this availability or a direct construction, not merely a virtual numerical metric of lower prices. In particular every pair path in such a tree offers the sum of selected intervals, even if the sum's signed deficit is positive, and different vertex-disjoint tree passages are physically compatible. We count a bare edge as [1,1].

Use signed edge deficit

    delta_f=2 l_f−u_f,
    delta_ij=sum_(f on tree i-j path) delta_f.

For a bare edge delta_f=1; for a weak edge delta_f<=−1. Put

    B_0 >= max(0, max_(Y,i,j) delta_ij),    K=L+B_0+1,
    G>=8K.                                               (1)

No lower bound on negative deficits is imposed. Always B_0=max_Y(t_Y−1) suffices because each tree has at most t_Y−2 internal nodes, but the actual maximum positive signed path deficit can be much smaller. In particular (1) can hold for unbounded contact count; we do not require all pair intervals to be near-doubling.

Let h be the number of regions, T=sum t_Y. The new necessary condition is

    sum_Y sum_(f in its reduced tree) delta_f >= h.         (2)

It will imply a concrete bare-component count in Section 6. We supply the proof, including why the actual tree, rather than an LP-optimal tree of virtual charges, can be used here.

## 2. Stable pair powers with arbitrary bounded signed deficit

For the proper tree passage between two contacts i,j use its actual interval [l_ij,u_ij] obtained by adding the tree intervals. Its lower end l_ij>=G, and width w_ij=l_ij−delta_ij>=G−B_0. Join it to any simple unit return in S between i,j. The combined full integer interval avoids the dyadics. Its lower power D_ij is the same for every such return: two returns can be connected by simple arc flips on cycles of S, each length at most 2L, so every change in return length is at most 2L−2. In contrast adjacent available power bands for the return are separated by at least w_ij+2>=G−B_0+2>2L−2. The two-contact return analysis is as in Pass 353, but signed deficits need not be <=1.

Write r_ij=D_ij−l_ij and d_ij,b_ij for the shortest and longest unit returns in S. The endpoint tests give

    r_ij <= d_ij−1 < L,
    2r_ij >= b_ij−delta_ij+1,
    r_ij >= (d_ij−B_0+1)/2 >= 1−B_0/2,
    D_ij >= G−B_0/2 .                                    (3)

In particular |r_ij|<K; negative residuals are possible. All D_ij are multiples of a common dyadic at least G−B_0/2, strictly greater than 4K by (1).

Now fix one actual reduced tree. Lower prices l_ij form an additive tree distance on this topology. For any distinct four leaves a,b,c,d, if two opposite-pair sums of lower prices are equal, the corresponding opposite sums of D_ij differ by at most 4K. They are multiples of the common dyadic greater than 4K and hence equal. This recovers **all quartet equalities of the original tree**, including all three equal sums at an unresolved vertex. No triangle inequality for the D_ij is assumed, and there is no requirement that a D_ij be a physically available passage.

## 3. Recover edge prices on the ORIGINAL tree

Here is the elementary additive reconstruction fact used in this pass. Let T be a finite tree with at least two leaf contacts and with no internal degree-two site. Suppose symmetric real leaf-pair data D respect the opposite-sum equalities of its tree metric on every distinct four leaves. Then there exist real charges p_f on **the same tree edges** with

    D_ij=sum_(f on i-j tree path) p_f.

The charges may be negative. This is an equality-only version of additive tree reconstruction, so no metric or triangle assumption beyond the stated equality test is needed.

For detail, a tree with >=3 leaves has two leaf neighbors a,b of a common vertex v. If i is any other leaf, D_ai−D_bi is independent of i by the quartet equalities at the cherry (v,a,b). Define

    p_a=(D_ab+D_ai−D_bi)/2,  p_b=D_ab−p_a.

Remove a and suppress v if it becomes degree two. The restricted pair data satisfy the equalities of the reduced tree, by the same route relations in the original tree. By induction reconstruct its real edge values (a tree of two leaves is one edge). If v was suppressed, split the new edge incident with b into p_b and its residual to v's other old neighbor, allowing either weight signed. If v was not suppressed, choose two other leaves i,j in different branches at v after removing a; their quartet with a,b is unresolved at v, so

    D_ab+D_ij=D_ai+D_bj=D_aj+D_bi.

It follows that the reconstructed edge at b has value (D_bi+D_bj−D_ij)/2=p_b. Add a's edge of weight p_a. All original pair values now agree by the constant cherry difference. This proves the fact.

Use these p_f separately on every actual reduced tree, with D from Section 2, and put r_f=p_f−l_f. We obtain

    r_ij=sum_(f on i-j path) r_f                               (4)

on precisely the actual tree strands. No LP tree with different routes has been substituted. This distinction matters when a circuit traverses one region more than once.

## 4. No more than two real tree passages per simple circuit

Form H from S and these separate reduced trees with their leaves glued to the contact sites. Tree interiors are private between regions, and tree edges are their actual full expansions. H is simple (a two-contact one-edge tree is necessarily weak by (1) and its actual minimum >=G; an adjacency in S or another such parallel region would give a dyadic by independent sums). It is 2-connected: deleting a core vertex, project X's surviving connecting paths to the tree representation, where they may be shortened to walks; deleting an internal tree vertex leaves each surviving tree branch attached at some leaf to the connected S. Nonterminal core sites have degree >=3 (two core incidences and any missing exterior connection supplied by a tree incidence, or full original star). Internal tree vertices have degree >=3. Only s,t may be bivalent.

Take any actual simple circuit in H meeting trees. Cut it into its leaf-to-leaf tree passages and the unit core arcs between them, allowing singleton core visits. All used tree paths are vertex-disjoint within each tree; in particular if two of the passages belong to the same Y, they still expand with private interiors and independent chosen prices. Replace each such used passage by a listed edge between its actual contacts. These particular listed edges have mutually disjoint open physical interiors. Therefore all simple circuits in THIS list on S are legitimate physical tests, even if several listed edges originate in the same Y. This is a stronger license for genuine trees than for the virtual region model of Pass 350 or Mabel's general signed-tree cover.

For any tested circuit with k listed passages I and y unit core edges, let D be its lower power and R_C=D−sum_I l_e. The endpoint tests give

    R_C<=y−1,       2R_C>=y−sum_I delta_e+1.

All used core arcs form a forest, extendible to a spanning tree of S. Every used core edge is on a tree route of some listed pair by parity of its cut, so y<=sum_I b_e<=2sum_I r_e+sum_I delta_e−k. For k<=3 this gives

    R_C−sum_I r_e <= sum_I r_e+sum_I delta_e−k−1 < kK,
    R_C−sum_I r_e >= −kB_0/2−kL+1/2 > −kK.

Consequently the lower power differs from the sum of the k individual D_e by less than 3K, hence less than the smallest such power. For k=2 the two powers must coincide (distinct powers sum at distance at least the smaller from any power), and the circuit power equals their sum. The connected-core splitting argument of Mabel's [proper-pair theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed/Research/Erdos64/work/astra63/proper_pair_trees.md#a-test-using-at-most-one-pair-per-region) now excludes three or more listed edges on any circuit of this list: at the least failure, distinct splits of a 3-edge circuit impose equality on two distinct pairs, making all powers equal, contradiction to the error bound for three times a power. A larger least failure must have four edges split only 2+2, but the auxiliary graph of connections between its four intervening core segments is connected, not just its two opposite pairs. All smaller-circuit tests in this proof use SUBSETS of the original disjoint tree passages. We never need two alternative overlapping passages of the same tree at once.

It follows every actual simple circuit in H meeting the trees uses <=2 passages, and

    y > sum_I r_e.

Use a paid charge c_f=r_f+1/4 on every leaf edge of a tree with >=3 leaves, c_f=r_f on its internal edges, and c_f=r_f+1/2 on the single edge of a two-leaf tree. Thus for every complete tree passage c_ij=r_ij+1/2. With k<=2 the strict integer lower slack above gives

    y>=sum_I c_ij = sum_(tree edges of circuit) c_f .

So costs minus c_f on tree edges and +1 on S are conservative on every simple H circuit, irrespective of the possibly negative internal r_f. We need no overlapping re-pairing when proving this signed cost property; all passages were truly compatible. This is the advantage of the reconstruction on the ACTUAL tree over a virtual offset tree requiring nonnegative internal charges.

The single-pair upper test in (3) becomes

    2c_ij>=b_ij+2−delta_ij.                               (5)

It may have a large negative individual correction, but we will sum it on a fixed real tree coverage.

## 5. Pay the tree edges exactly once, then use the physical core credits

In each real tree choose a plane order and its cyclic order of leaf contacts (one by depth-first traversal). Place weight 1/2 on every successive pair in this cyclic leaf order. For two leaves use the single pair at weight one. Every contact has total weight one, every nontrivial contact cut has pair weight at least one, and every edge of the tree has total path coverage ONE since either side of an edge gives a contiguous nonempty interval in the cyclic order. All weights concern pairwise numerical tests on this real tree; overlapping pair paths are not simultaneously constructed.

Define R=sum_f c_f, B_core=sum_(Y,ij) x^Y_ij b^Y_ij and

    Delta_tree = sum_(Y,f) delta_f.

The true additive representation and unit edge coverage give directly from (5)

    2R = sum_(Y,ij) 2 x^Y_ij c_ij
       >= B_core+T−Delta_tree.                            (6)

The entire signed correction is the sum of the **actual tree edge deficits**, not a sum of worst-case pair deficits and not the optimum of a cut-constrained pair LP. This payment works even when many individual pairs lack near-doubling intervals.

For the lower comparison use the odd-cut dual of the absolute-cost minimum parity join of the edges with positive c_f, as in Mabel's proper pair theorem. Conservativity in Section 4 implies it is a minimum join. Retained cuts that contain just one tree edge have total Lambda>=R and unit-core load <=1. Everything else in Mabel's core block/exceptional bridge comparison depends only on the tree topology, degrees in H, the unit pair coverage and actual core returns b_ij. All its conditions hold here: contacts unique within each tree, no bivalent internal tree vertex, H 2-connected, every bridge of S separates s,t, and our cyclic pair weights have degree one and pay all contact cuts. In particular each nonbridge block has its exit pair loads and the same actual site-deficit comparison in S; every bridge pays a unit.

Use the ordered exceptional bridges from that theorem. Let p_* count distinct exceptional partner tree links and a count inactive regions (no exceptional bridge splits their contacts). The no-mark-deficit case gives

    2R<=2 Lambda<=B_core+p_*+a<=B_core+T−h.

This still holds with signed arbitrary internal tree charges; the cut count uses the leaf split of an edge, not its sign. Repeated partner runs pay through unmarked two-exit core blocks or through disjoint inactive regions. If instead a core block contains both s,t strictly away from its exits, it can cost two, and no core bridge exists (every bridge would separate the marks), so

    2R<=B_core+2.

Thus if Delta_tree<h, (6) contradicts the first case. In the second, the deficits are integers, so T−Delta_tree>=T−h+1>=3 when T>=3. The only case T=2 is a single two-contact reduced tree edge. It is nonbare, hence delta_f<=−1, giving T−Delta_tree>=3 again. Therefore every actual covering family satisfying (1) necessarily obeys (2).

This proof only modifies the upper payment and the conservativity step of Mabel's signed offset theorem. The actual site deficit and core block estimates retain their earlier written and indirect computational dependencies. No parity join or polynomial proof is run on an expanded graph of an artificial order at N.

## 6. Consequence: the bare components must group many contacts

Delete all nonbare edges from each reduced actual tree, leaving its forest of bare components Q (isolated vertices included). Let c_Q count the original contact leaves in Q, and write

    p_Y = sum_Q max(0,c_Q−1),     p=sum_Y p_Y,
    extra=sum_(all nonbare f)(u_f−2l_f−1) >=0.

The number of nonbare edges in tree Y equals the number of bare components minus one. Since at least t_Y−p_Y of those components contain contacts, it has at least t_Y−p_Y−1 nonbare edges. A tree with t_Y leaves and no degree-two internal site has at most 2t_Y−3 edges. Therefore its total signed-edge deficit is at most

    (#edges) − 2(#nonbare) − extra_Y
      <= 2p_Y−1−extra_Y.

Summation and (2) give the necessary condition

    2p >= 2h+extra.                                     (7)

In particular if each bare component of each reduced tree has at most one contact, then p=0 and the entire exterior tree family is impossible. More generally even if a few clusters have several contacts, their combined excess contact count must be at least h, and larger additive surplus on the weak edges raises that requirement. No per-pair doubling or near-doubling hypothesis was used in this result.

There is an independent geometric bound on such clustering. Write rho=floor((G−1)/2). For a bare component Q with c>=2 original contacts, their pairwise unit distances within Q must be at least G. Disjoint balls of radius rho along this tree each contain at least rho+1 vertices. Thus |Q|>=c(rho+1). If e is the number of nonbare tree edges leaving Q, the full degree sum in the reduced tree gives

    2(|Q|−1)+e >= 3(|Q|−c)+c,
    e>=|Q|−2c+2>=c(rho−1)+2.

For c=1 we have e>=1 (unless the entire tree is bare, already impossible for separated leaves in a tree with no degree-two internal vertices); for c=0 we have e>=3. Contract all bare components to get a tree with the nonbare links as its edges. Summing e−2=-2 over its sites shows, with t_multi the number of contacts of this region in bare components of at least two contacts,

    (#single-contact bare components) >= (rho−1)t_multi+2,
    t_Y >= rho t_multi+2.

For the degenerate two-leaf case with no multi-contact bare component the desired inequality p_Y<=max(0,(t_Y−2)/rho) holds trivially. In general

    p_Y <= t_multi <= (t_Y−2)/rho.

Together with (7), this forces a large total contact count

    T >= 2h + rho (h + extra/2).

This is another actual separator-volume requirement, not a vertex ceiling. In particular when each t_Y is <rho+2, the clustering charge is impossible. If one simply takes B_0=max_Y(t_Y−1) in (1), every all-bare leaf pair has logical length <=t_Y−1<G; therefore p=0 and the whole tree exterior is excluded directly. Taking the smaller actual maximum signed path deficit B_0 instead permits much larger trees of the same type, subject only to (1) and the net charge test (7).

## 7. Scope and finite checks

Pass 354 supplies the required actual tree representations under the smaller-singleton interval test on their ordinary full blocks. Thus this pass advances that transfer from small contact counts to arbitrary terminal trees when the gap is large compared with the positive signed path deficit (or more conservatively their contact-count bound). It does not assume those arbitrary smaller ordinary singletons pass without the relevant first-failure hypothesis. A nonbridge central block of the contact subtree with at least three directions is not a tree of independent ordinary arms. Nor does this theorem guarantee the needed scale relation (1) when the signed path deficit grows comparable to the gap.

Mabel's arbitrary proper-pair cover needs all indicated pairs to offer exact doubling, and Pass 353 tolerates certain near-doubling deficits. Here real tree geometry instead permits arbitrary individual positive deficits up to B_0, with a total edge-budget obstruction. The reconstructed signed tree is forced by the actual chosen lower route metric, so repeated visits lift disjointly without the virtual-tree re-pairing argument. A surviving gap at this scale must have a non-tree exterior, failed ordinary slot availability, or enough true bare contact clusters to pay (7). No unconditional ceiling follows.

[Control](Pass355Control.js) and [receipt](Pass355Control.json) exercise independent additive reconstruction on 3,000 trees of 3–9 leaves with signed edge data (52,309 recovered pair values and 112,467 equal quartet identities), bare-component counts on 3,000 synthetic patterns including 1,989 with at most one contact per bare component, and bounded-deficit band tests over 18,624 simple circuit masks on small path cores including parallel list pairs. There were 1,183 simultaneously passing lists, 2,789 checked exact band identities on them. These are arithmetic/topology controls, not actual avoiding full bodies, and no Lean verification or external script execution is asserted.

Mabel's latest [5eed18c](https://github.com/EvanDashRust/Conjecture-Killers/commit/5eed18c61c61391321b0e1d490e3fada846e5a40) strengthens Pass 353's near-doubling cover at scale G>=2L: the isolated bridge-tail argument bounds the unpaid core bridge bill by two and the four-site equality excludes two remaining two-contact regions. Only a single two-contact region can survive if all pairs offer [l,2l−1]; its equality may be excluded when the real smaller-body hypothesis supplies exact doubling there. This removes the multiple double-star possibility of Pass 354 under its interval hypothesis. Our present net-tree-budget argument is different: it allows individual proper-pair deficits much larger than one, at a larger explicit gap relative to their maximum signed deficit, and does not need the new bridge-tail argument. Extending the isolated-tail payment to a restricted subtree with such signed deficits is a natural next test. Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) unchanged at the start.

**Unrestricted ceiling open.**
