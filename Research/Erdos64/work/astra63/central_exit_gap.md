# Distance or a new gap at actual central exits

Use the [large-gap body and chain hypotheses](central_diameter.md), with the actual low core S, low cutoff L and gap G. For a central block K call the sites adjacent to its node in the contact subtree its **exits**. These are actual vertices of K. Distances and simple path lengths in K use only edges of K. In particular paths may visit other exits. Write \(T\) for the total number of original exterior contact occurrences.

Fix an integer \(d\ge1\), let \(H=100000,\ h=12Hd\), and suppose
\[
                                  G>2L+3h.                       \tag{1}
\]
Call K exceptional if it meets either test.

* Two exits have distance greater than d in K.
* All exit distances are at most d, but some two distinct exits have a gap of size at least \(G-h+2\) with a positive low cutoff at most \(2d\) in their actual simple path lengths in K. Require also the **physical exterior witness** specified below for the gap.

**Finite theorem.** If B is the sum of the numbers of exits over exceptional central blocks then
\[
                                  T\le 2300 B .                  \tag{2}
\]
The conclusion is in the original configuration. It does not refer only to a minimum with new markers. The proof uses the earlier comparison estimates in [damaged offsets](damaged_offsets.md) including the stated computer-assisted dependencies.

In the second outcome a sum of actual link intervals runs from \(a\) to \(2a+k\), with \(k\ge1,\ a\ge G-h\), and a fixed nonnegative integer c. Every price in \([a+c,2a+k+c]\) occurs on an exterior path between the two exits, meeting K just there. No independence between different exterior paths is needed. At a power P with \(0<P-a<L+h\), there is a largest realized low price w obeying
\[
          1\le w\le2d,\qquad w\le v=2P-2a-k-c-1.
\]
There is a path in K of length w and another of length at least \(v+a+k+2\), and none with length strictly between those cutoffs. The numerical band endpoint v need not be an actual length. This is a genuine internal gap imposed by a single exterior connection with the specified prices. It does not say K is an ordinary two-port with all other stars full.

## The reduction before pricing

First suppose \(B=0\) and choose a smallest input as in [the template reduction](central_diameter.md#the-representation-and-the-comparison-used), keeping L,G,d fixed and requiring in addition that S has circumference at most \(2L\). That is true initially by [the actual core proof](proper_pair_trees.md#applying-the-obstruction-to-the-actual-core). Retain only the short-witness and proper-passage conditions of the template, not a new claim that all s,t paths in every smaller core are low.

The [two-edge cut descent](central_diameter.md#why-the-two-edge-cuts-separate-the-marks) works unchanged. There is no need for small internal diameter. A central block can contain at most one core contact, since its exits have pair distances at most \(d<G\). In the descent every surviving exterior component is kept whole with the same contacts, blocks and menus. Any exterior witness for a retained block in the smaller graph is also one in the original graph by inclusion. Circumference is hereditary. Consequently the cut test holds on the minimized configuration. We will first use only this zero-exception setting and return to B at the end.

Keep the same incidence-tree representation of each exterior, with each nonbare compressed chain a link and each central block its actual graph. Root at a contact and delete just one common residue of **block depth** modulo H, as in [the layer argument](central_diameter.md#deletions-in-the-alternating-trees). No band of chain widths is deleted. If t counts contact occurrences in this input, the total incidence cost j is at most \(10t/H\). Mark the incidence sites of removed nodes and both original marks. Each surviving tree path contains at most \(2H\) block nodes. Indeed each descending branch between consecutive deleted levels contains at most \(H-1\) blocks, and a path uses two descending branches. This applies also above the first deleted level and below the last one.

Keep S as actual unit edges, every central block as its actual graph and every surviving bare chain as one actual edge. Take **all** remaining weak compressed chains as links F, with independent true intervals \([l_e,2l_e+1]\). Write \(G_1\) for the resulting logical graph, \(L_0=G_1-F\) for its unit remainder, and Q for the multigraph on unit components. The primal degree and small cut conditions of [damaged offsets](damaged_offsets.md) hold with \(z\le2+j\) marks. Every unit component is an actual subgraph of order below N.

Within one original exterior component, after the deletions and removal of F each light fragment includes at most one contact. Otherwise its incidence-tree routes give a path between two contacts of length at most \(2Hd<G\). Splitting at successive contacts ensures a genuine proper passage, a contradiction. By [the fragment count](central_diameter.md#the-two-metrics-after-deletion) this gives \(m=|F|\ge t/2-j\). The component of \(L_0\) containing S is S with light fragments attached individually at just one contact. Every other light component is internal to a single exterior tree. Contracting the light fragments *before* identifying their contacts through S gives a forest of F edges. Identifying all vertices with a contact as a common vertex o gives Q.

Thus each simple circuit D of Q containing a link uses o, and it comes from a path in one of the contracted trees between two distinct contact-bearing vertices, with no intervening contact-bearing vertex. This includes loops and parallel pairs. In particular it has two specified, distinct actual contacts in S. The corresponding terminals are intrinsic to D in the uncontracted forest. They do not depend on the choices of trees inside central blocks.

## Temporary trees and marked pairs

Temporarily keep a spanning tree in which distances between exits are at most \(6d\) inside each surviving central block K. Retain S intact. These choices will vary. Each surviving exterior now consists of actual trees with F edges retained. Any simple path in one such tree **between contacts** uses at most h ordinary unit edges, since within a central block it follows the unique tree route and the incidence-tree path has at most \(2H\) blocks. Branches hanging off an incidence-tree path cannot be used by a simple path between its prescribed ends.

Split the exterior trees at every contact vertex, duplicating it solely as a boundary site of each resulting part. Discard branches not on paths between different contacts of a part. In a retained part the contacts are leaves, and every pair of them has a true proper path, with no internal contact. Conversely every exterior segment between consecutive visits to S of a simple circuit with links is such a pair path. Every such segment contains at least one link by the light-fragment property. These facts do not require short paths in \(K-x\) for a contact x.

The following interpolation uses the tree arithmetic of [Vivian 355](https://github.com/EvanDashRust/Conjecture-Killers/blob/a6eb0af00dd70d7e797020e369e29a79e0bfa829/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-355.md) on each of the actual thinned pieces.

For one part and one prescribed pair i,j write \(a_{ij}\) for the sum of the link lower prices on its unique route, \(\beta_{ij}\le h\) for its unit length, and \(k_{ij}\ge1\) for the number of links. The independent price interval is
\[
                  [a_{ij}+\beta_{ij},\,2a_{ij}+k_{ij}+\beta_{ij}].
\]
In particular \(a_{ij}\ge G-h>2L+2h\). The S return lengths have a common lower band power \(P_{ij}\) after adding this interval. Indeed their successive gaps are at most \(2L-2\) by core circumference and path flips, while a band change needs at least \(a_{ij}+k_{ij}+2\). Write \(d_{ij},b_{ij}\) for the shortest and longest S returns and \(\rho_{ij}=P_{ij}-a_{ij}\). The two tests give
\[
  0<\rho_{ij}< d_{ij}+\beta_{ij}\le L+h,\qquad
              b_{ij}+\beta_{ij}+k_{ij}+1\le 2\rho_{ij}.                    \tag{3}
\]

## Tree interpolation of the powers

In a retained part, contract only edges of zero a-length, that is the unit edges. The resulting tree has F edges and contacts that may now be internal. Distinct contacts remain distinct. The quantities a are its path sums. Every equality between two pairing sums on a quartet holds also for P. Indeed the difference after changing a to P has absolute value less than \(2(L+h)\), whereas any nonzero difference is a multiple of the smallest involved power, greater than \(2(L+h)\) by (1) and (3). Likewise if a contact j lies on the tree route i to k, then \(P_{ik}=P_{ij}+P_{jk}\). These comparisons are comparisons of integers only. They do not require simultaneous physical use of the compared paths.

It follows that P is realized by real edge lengths on this same F tree. Here are details for arbitrary signs and degrees.

* Split at internal contacts and use the three-point identity to reconnect the resulting assignments. For a route crossing several internal contacts, apply the three-point relation successively. Suppress unmarked degree-two sites, redistributing a segment value arbitrarily afterwards. It remains to treat a tree with all leaves marked and all internal degrees at least three.
* For two or three leaves take the single value or the usual three-arm solution. Otherwise choose two leaves i,j with a common parent v, which exist by rooting at a leaf and taking a furthest branch vertex. Set
  \[
       p_i=(P_{ij}+P_{it}-P_{jt})/2,\qquad p_j=P_{ij}-p_i .
  \]
  This is independent of the outside leaf t by the quartet equalities for cross pairings.
* If v has degree three remove i,j and mark v as a new leaf with \(P_{vt}=P_{it}-p_i=P_{jt}-p_j\). Required quartet equalities inherited from i hold because the constant shift occurs once on either side. Induct and attach the two leaves.
* If v has degree at least four, remove i alone. In the inductive solution the edge from j to v already has length \(p_j\). Choose t,u in two different remaining directions at v other than j. All three old pairing sums on i,j,t,u agree, so \((P_{jt}+P_{ju}-P_{tu})/2=p_j\). Add i with the indicated value.

Assign arbitrary values to F edges in discarded parts, which are on no circuit. Edges in different retained parts are disjoint. We obtain \(p_e\) on F with the required pair sums, and use offsets \(r_e=p_e-l_e\).

## Lower tests in the temporary trees

Fix a simple circuit using links in the graph thinned to the temporary trees. It has a list of exterior segments between S sites, with disjoint open interiors and disjoint link sets. There is no all-exterior circuit using a link, since all exterior parts before joining at S are trees. All sublist tests on S are genuine simple circuit tests with independent choices, including when two original segments belong to the same exterior component.

For a sublist circuit with k segments let A be the sum of their a-values and R the sum of their \(\rho\)-values. Let y count all its unit edges, including the exterior ones. For its lower band power D the endpoint tests give \(0<D-A<y\). Its S edges can be extended to a spanning tree of S. Every used S edge is on a tree route of a selected pair by parity at the fundamental cut. Consequently
\[
       y\le\sum(b_{ij}+\beta_{ij})<2R,\qquad
                  |D-\sum P_{ij}|<R.
\]
For \(k\le3\) this error is strictly below the smallest involved power. Indeed, at each involved f,
\[
              R<\rho_f+2(L+h)<\rho_f+a_f=P_f
\]
(with the same conclusion for k=1). Thus at k=2 the two powers agree and D is their sum. As in the single-use proof of proper_pair_trees.md, a circuit with at least three segments is impossible. For a shortest such sublist, connections in S between different ordinary portions split it into two smaller circuits. The connection graph on the ordinary portions is connected. At k=3 two different adjacencies force three equal powers, and their sum is too far from every power. At k at least four all splits would have to be two plus two, leaving only opposite adjacencies on four portions.

In particular for the original circuit \(C\) we have
\[
               |E(C)\setminus F|\ge r(E(C)\cap F)+1 .                    \tag{4}
\]
For a segment, summing the offsets on its F edges gives exactly its \(\rho\). Neither its unit edges nor the ordinary S portions were charged twice.

## Making (4) independent of the temporary trees

For a simple quotient circuit D, the pair path described above is a proper segment for **every** choice of these trees. No contact can occur internally, since then its fragment would be an intervening contact-bearing vertex in the contracted path. Inside each endpoint fragment there is only one contact. Its power \(p(D)\) lies strictly between \(l(D)\) and \(l(D)+L+h\) and is greater than \(2(L+h)\). It is therefore the same for every choice. By decomposing an arbitrary even projected set A into simple circuits, \(p(A)\) and \(r(A)\) also agree for all choices, without any individual uniqueness assumption.

Fix one initial family of trees and its coefficients. For any nonempty even projected set A choose a minimum-cardinality set J of light edges with \(A\cup J\) even in the logical graph. Such a set exists by pairing incidences within each light component. The restriction of J to any central K minimizes parity cost there, since toggling any even set within K preserves eligibility. By the tailored-tree argument of [the light metric lemma](metric_exterior.md#a-forest-tailored-to-a-parity-join), K has a spanning tree containing that restriction and having all exit distances at most \(6d\). To recall the argument, sign J edges negative unit and others positive. The restriction is a forest. Contract it, lift a breadth-first tree from a fixed exit, and compare its lifted root path P to a shortest original route R to the same site. P uses at most \(|R|\) positive edges, and nonnegative signed cost of \(P\triangle R\) bounds \(|P|\) by \(3|R|\). Apply this with the root at an exit and the target at any other exit to get the required distance bound. No tree-diameter bound for the other vertices is needed. No such thinning is made on S.

Use these new trees. Decompose \(A\cup J\) in the thinned graph into simple circuits. None is wholly light by minimality of J. Summing their inequalities (4), with the new assignment but the fixed sum on A, gives \(|J|\ge r(A)+1\). The light edges of any original simple circuit with projected set A are an eligible join. Thus (4) holds on the full logical graph, even for repeated visits to the same light component.

## The upper test either succeeds or exposes a gap at real exits

A simple circuit D of Q has a link lower sum a and a link upper sum \(2a+k\) with \(k=|D|\ge1\). It has \(a\ge G-h\) by the proper pair in a temporary tree. Using shortest light turns, the total light cost is at most \(L+h\), as witnessed by that tree and the shortest S return. The preceding power is the already determined \(P=p(D)\), since \(0<P-a<L+h\) and any other preceding power would also lie in this short range by the strict tests. In particular changing the band for fixed D requires a light-cost change of at least \(a+k+2\).

In any nonbridge block of the connected reduction the light components stay distinct and their turns between sites of that block do not change. Use the required [upper thresholds](metric_exterior.md#the-upper-tests-actually-needed-in-a-block) on the chain of actual light blocks of a simple quotient lift. Start with shortest turns. Increase one block at a time, leaving all other turns fixed, staying in the band P. In S every needed maximum can be reached by flips of size at most \(2L-2<G-h\), and bare bridges need no change.

The other nonbridge light blocks are whole retained central blocks K. Every exit of such a block in the local test is an original incidence site of K, since only at such sites can there be any external incidence. Write u for the shortest length of the particular traversal, between distinct such sites, so \(u\le d\). For three or more local exits one needs a price at least the maximum sum of the shortest distances via a third exit, at most \(2d\). A path through each third site exists by 2-connectivity. For two local exits one needs at least
\[
                 \max(u,2u+1-\lfloor3g/2\rfloor)\le2d+1
\]
where g counts projected marks off the exits. This price threshold is attained or exceeded in the actual block by [site deficit](site_deficit.md) when all bivalents in the local test are marked. In the preliminary leaf-block exclusion, mark the attachment as in [the connected reduction](damaged_offsets.md#connected-regions). These applications are to actual unit blocks below N.

For the current traversal let c be the total of all the other light turns and their other blocks. With the current turn at its shortest length, the lift still uses band P. Its upper test gives \(u\le v=2P-2a-k-c-1\). If we cannot reach or exceed the required threshold by an actual path of length at most v, let w be the largest actual path length at most v. Thus \(1\le w\le2d\), since w is strictly below the threshold. The rest of the lift supplies a genuine exterior path with every price from \(a+c\) to \(2a+k+c\). Indeed D uses each light component only once, and within its block chain the rest meets K only at the traversal ends. All compressed link interiors are private. Thus **every** simple path inside K between these same exits can be used in this lift. For each integer
\[
                     v<y<v+a+k+2
\]
a price y there would close to \(2P\). There is an actual path above v by attainability of the threshold or a higher value. No path length lies strictly between w and \(v+a+k+2\), so K is exceptional. This argument never assumes the band endpoint v itself is attained.

Thus in a zero-exception input we can increase the turn as required while staying in the band. The lower endpoint was already above P and the new upper stays below \(2P\). Doing this in succession gives
\[
             2r(D)\ \ge\ \widetilde b(D)+|D|+1
\]
for the sum of the chosen actual light turns. Along with (4) this is exactly what the [block and bridge comparison](priced_light_bridges.md#verification-of-the-bridge-charges) needs. There are no priced light bridges now, and no minimum **individual** link width is used in that comparison. The strict perturbation there deals also with a single link at two marks.

## Return to the original configuration

With no exceptional blocks the connected estimate gives
\[
                  t/2-j\le |F|\le596(2+j),\qquad j\le10t/H .
\]
Thus \((1/2-5970/H)t\le1192\), giving \(j<1\). There were no deletions, and the two-mark exclusion on the original 2-connected representation is a contradiction. This proves that \(B>0\).

Now use the [incidence argument on the original graph](central_diameter.md#a-positive-fraction-of-the-contact-count-in-the-original-input). Mark all incidence sites of the exceptional blocks in addition to the two ends. Any unmarked shore in the cut test would give a smaller input with no exceptional block, just excluded. The external path witnesses in this assertion would be in the original graph by inclusion. Delete the exceptional block nodes, retaining their incidence sites, and perform the layer deletion on original depth labels. Even when two contacts in a removed block are close, their removal as a **block** leaves the contacts themselves. Only surviving blocks need the exit-distance bound. With cost \(j\le B+10T/H\), the same comparisons give
\[
                   (1/2-5970/H)T\le1192+597B .
\]
Here \(B\ge3\), and this gives (2).

One consequence is a direct strengthening of [the central diameter estimate](central_diameter.md). If the ordinary diameter of every central block were at most d, the first outcome would be impossible. In the second, by [bounded first passage](metric_exterior.md#a-bounded-first-passage) at threshold \(w+1\le2d+1\) there would be an actual price above w of at most \(6d+3\), impossible since \(G-h>2h\). Thus with \(\Delta\) the largest ordinary diameter, zero if none,
\[
                        G\le 2L+36H\max(1,\Delta).
\]
The main gain is the location of a new gap specifically at two exits whenever those exits are not far apart. The new interior block can have other bivalents at other exits. Reapplying an ordinary two-terminal statement there without handling those sites would be invalid.

## Finite checks and the endpoint limitation

The [script](check_near_diameter.py) with [receipt](check_near_diameter.txt) checks the tree interpolation by exact integer rank calculations. On 9,887 placements of marked sites and F edges on trees through eight vertices it builds the proper path rows after splitting at contacts. It verifies that the three- and four-point equalities span their entire dependence space. It independently checks that the rows projecting to simple Q circuits span the same row space as all proper pairs, including 9,122 additional rows whose projection revisits o. This is a check of the interpolation and its interface, not of the whole diameter argument.

At the boundary \(G=2L\), the individual physical-cycle arithmetic need not imply interpolation. For any large dyadic L take an S path of length L and contacts at positions \(0,1,L-1,L\). Connect them to one exterior star center by four separate arms, each with six unit edges and one interval edge of price \([a_i,2a_i+1]\) where \(a_1=a_2=L-4\) and \(a_3=a_4=2L-4\). Every possible simple circuit uses just one contact pair and the intervening S path. Their bands have lower powers \(P_{12}=2L\), \(P_{34}=4L\), and \(P_{ij}=4L\) across the two groups. Every changed terminal path has price at least \(3L\). But \(P_{12}+P_{34}=6L\ne8L=P_{13}+P_{24}\), so no additive assignment on the links exists. The control checks 18 choices of L.

This is a logical test with many bivalents, formal intervals and no full-degree license. It illustrates a limitation of the rounding argument, not a possible full template or a counterexample to the graph conjecture.

### A numerical cutoff may be skipped

Take a cycle K of length \(P+1\), with P a power at least 32, and name consecutive sites 0,1,2. The distances among the three named sites are at most two. Between 0 and 1 the K prices are 1 and P. The sum of the distances via 2 is three. For an outside connection use a seven-vertex piece on fresh names \(a_0,a_1,a_2,b_0,b_1,b_2,z\). Take a triangle on the b sites, all \(a_i b_i\), and all \(za_i\). Its internal cycles have lengths 3,5,6 and its \(a_0,a_1\) menu is \([2,6]\), by direct enumeration. One ordinary edge and \(P-8\) triangles in series at successive corners, together with this piece, give a link of menu \([P-5,2(P-5)+1]\), since each triangle offers one or two. With six further unit edges this gives an outside 0,1 connection of menu \([P+1,2P-3]\). Internal cycles lie in the individual blocks. Mixed cycles add 1 or P to the indicated menu, always missing the dyadics. Thus with \(a=P-5,k=1,c=6\) we have \(w=1<v=2\) and the next real price is exactly \(v+a+k+2\). This physical example has extra bivalent sites and the three named vertices are test sites. It illustrates the cutoff issue without claiming a full central realization. The [window script](check_exit_window.py) and [receipt](check_exit_window.txt) check this control and the integer endpoints.
