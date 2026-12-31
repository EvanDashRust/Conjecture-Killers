# A sparse set of switchable turns forces bounded quotient girth

31 December 2026 UTC. Written argument. This gives a high-girth obstruction at **unbounded degree**, using one pair of turns in each of a positive proportion of cells. All other turns may be rigid and may be expensive compared with a seam. No order minimum or raw terminal-interval comparison is used.

## 1. Statement

Let Q be a nonempty finite simple graph of order n. Represent each vertex by its own connected physical graph on at most B vertices, and each edge by a unit seam between the prescribed sites in those graphs. Unused edges can be ignored. Sockets for different seams can coincide. The physical pieces are mutually disjoint. A **good** vertex comes with two specified incident seams whose two contact sites admit simple internal passages of lengths differing by one or two. Only these two seams are promised to work.

Fix \(0<\alpha\le1\). Assume there are at least \(\alpha n\) good vertices of degree at least three. Write z for the number of vertices of degree **below two**. Then for some polynomial \(F(B/\alpha)\) with absolute coefficients, either

* Q has a cycle of length at most \(F(B/\alpha)\), or
* \(z>\alpha^2 n/10000\), or
* one simple cycle of Q lifts to an actual physical cycle of dyadic length at least four.

Arbitrary bivalents are allowed, without a length bound on their runs. The polynomial assertion uses the balanced clique subdivision theorem, as in [dyadic-step projection](DyadicStepProjection.md). It is not a numerical value for the coefficients. In particular the result does not require the independent through choices at **every** pair of ports in [the mixed-turn theorem](mixed_turn_quota.md). Bare pieces need only be connected. No condition on their proportions is imposed beyond the stated good count.

The same conclusion holds if some of the counted good vertices are bivalent, provided **at most one counted bivalent** lies on each maximal chain of bivalents, including each cycle component of bivalents. This version is proved together with the first.

## 2. High priority for a sparse set of roots

Suppose \(z\le\alpha^2 n/10000\) and the girth is large as specified below. Set
\[
 p=\alpha/200,\quad r=\lceil 1/p^2\rceil,\quad K=2r+3,\quad
                         \eta=\alpha^2/1000 .
\]
Sample the counted good vertices independently at rate p, obtaining S. A sampled vertex sends both specified edges out if their other ends are outside S. Otherwise it sends none. The expected number of successful sampled vertices is at least \(\alpha n p(1-2p)\). The expected number of unsuccessful ones is at most \(2p^2 n\).

We claim the expected number of vertices outside S in components of \(Q-S\) of order less than r and containing no vertex of degree below two **in Q** is at most \(16p^2 n\). Require girth greater than \(2r+2\). At a fixed potential starting site of degree at least two take two different first steps. Grow a forward tree from each out to distance r, keeping one continuation at degree two and two at every higher degree. Stop early at original leaves. Both trees are disjoint, without repetitions. For a small component of the stated kind, neither tree can reach distance r or an original leaf along a path avoiding S.

Here is the bound on failure of one forward tree. Between branching sites a directed chain has at most one sampling candidate, so the chance of a cut there is at most p. This includes a partial chain at either end. At its first branching vertex there is at most another p chance of a cut. If that vertex is reached and not sampled, both forward subtrees must fail. These events use disjoint sets of sampling trials. If the depth limit or an original leaf is reached before a further branch, failure requires a cut on the way. Thus by induction the probability of failure is at most \(3p\), since \(2p+(3p)^2\le3p\). This proof also covers an initially sampled candidate within a chain. For a start in the interior of a chain the two partial lengths on opposite sides still use disjoint trials. The two starting trees therefore give the claimed bound with room to spare.

In every component of \(Q-S\) of order at least r, take a maximal set of roots at mutual distances greater than \(2r\) within it. Their closed r-balls are disjoint and each contains at least r vertices. Take one root in every smaller component. The expected total root count is at most
\[
                           n/r+z+16p^2n .
\]
Every nonsampled nonroot sends one edge toward a nearest root, decreasing its distance by one. Color sampled sites 1, and all other sites \(K\) minus their distance to a nearest root. All sent edges strictly increase color, so each is counted just once. The expected excess of the number of retained edges over n is at least
\[
              \alpha np(1-2p)-2p^2n-n/r-z-16p^2n>\eta n .
\]
Fix one outcome with at least this excess and call the retained graph J.

A strict local minimum on any simple cyclic word of colors along a cycle of J has sent both its cycle edges. It is therefore a good turn. Between successive strict minima the colors first increase and then decrease, with no equal neighbors. That portion has length at most \(2(K-1)\). Consequently **every** simple circuit of J of length m has at least \(m/(2K)\) available good turns. A switch at such a turn does not prescribe the route at any other turn.

## 3. Two shallow contractions

We need a dense graph whose cycles are still simple circuits of J after lifting through trees. Put \(l=\lceil4/\eta\rceil\). In J discard the tree components. The excess of the number of edges over the number of vertices has not decreased. In each remaining component make a nearest-root partition using a maximal set with mutual distances greater than \(2l\), as above. A multisource breadth-first forest gives connected cells with trees of radius at most \(2l\), with each containing the whole closed l-ball of its root. There are at most \(n/l\) cells, since the girth is greater than l.

Require girth greater than \(8l+2\). Contract the cell trees, losing exactly one edge per vertex lost, since a further internal edge or a parallel pair would lift to a shorter cycle. The resulting simple graph has at least \(1+\eta l\ge5\) edges per vertex. Peel vertices of degree at most two, retaining a nonempty subgraph of minimum degree three.

Choose a positive integer h below and impose also the girth requirement
\[
                         \operatorname{girth}(J)>(4l+1)(8h+4).
\]
Each cycle of length a in the last graph lifts to a simple cycle of length at most \((4l+1)a\) in J. Thus another nearest-root tree contraction with separation greater than \(2h\) gives a simple graph L. Each h-ball before this step is a tree except possibly edges at its boundary, and contains at least \(2^h\) vertices by minimum degree. The excess at this step before contracting is at least half the then vertex count. Consequently L has at least \(2^{h-1}\) edges per vertex.

Each vertex of L is represented by a disjoint tree in J, using the two tree systems and the edges between first-level trees selected in the second one. Its diameter is less than
\[
                       T=(4l+1)(4h+1).
\]
Each edge of L is an actual edge of J. Consequently any simple circuit of L with a edges expands by the unique tree paths to a simple J circuit of order in \([a,Ta]\). At equal contacts in a tree, use only their common vertex. Choosing a tree in each original physical piece realizes a baseline for all these turns. The diameter of a physical tree implementing any one L vertex is at most \(TB\). Changing the internal passages in original pieces can be done after the J circuit is fixed, at the full range of disjoint supports of §1.

## 4. An even circuit with independent large jumps

Write
\[
      R=TB,\quad s=10R,\quad t=100 K R^2,\quad
                       q=2+3t(2+s).
\]
By [Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012), at least \(Cq^2\) edges per vertex suffice for a balanced subdivision of a clique of order q, with C absolute. Choose h so \(2^{h-1}\ge Cq^2\). This is possible since q is polynomial in \(B/\alpha\) and h. For example take h a sufficiently large absolute constant times \(\lceil B/\alpha\rceil\). The girth requirements in §§2–3 then have a common polynomial upper bound \(F(B/\alpha)\).

Let d be the common number of L edges on each branch of this subdivision. Construct three paths between the same two clique vertices, disjoint except at those ends. Each has the sequence of clique vertices
\[
                  x,a_1,b_1,\ldots,a_t,b_t,y .
\]
For every slot \(a_i b_i\) also allow the alternative through s extra clique vertices and \(s+1\) branches. All the extra vertices and the \(a_i,b_i\) are different over the three paths. Only x and y are common. Every branch has the stated private internal vertices by subdivision. Hence any pair of paths and any independent slot choices on them give a simple L circuit with the simple J lift just described.

For the endpoint trees x,y use the fixed physical tree paths between the turns of the two branches. At every other J vertex, whenever the realized turn is the specified good pair, take the shorter price of the two given paths as baseline. Otherwise use a fixed tree path within the piece. Each path including only its private interiors now has an unambiguous baseline cost before the pair is chosen. At each of x,y the three possible turn prices add to an even number, since the three paths in a common physical tree together use every participating edge twice. Therefore at least one of the three initial circuits, with direct slots everywhere, has even physical cost v. Keep this pair of paths.

Every branch including its interior tree turns, but excluding the two end-cluster turns, costs at least d and at most Rd. Every turn in an end cluster costs at most R even with changed internal prices. Also a circuit with a edges in L costs at most \(Ra\). In particular
\[
                             v\le (4t+2)R d .
\]
Each slot change recomputes both turns in the affected clusters \(a_i,b_i\), along with all costs on the replacement. The turns at other clique vertices keep their incident branches and prices. Thus the gains are independent, each between
\[
           (s+1)d-Rd-2R\ge 7Rd,\qquad (s+3)Rd .
\]
Pair the odd gains, dropping at most one. The resulting even jumps together add at least \((2t-1)7Rd>v\), and no jump exceeds \(2(s+3)Rd\).

Take any successive order of the jumps. At **every** stage the current baseline is even and the J circuit has length \(m\ge(4t+2)d\). By §2 the number of available minima outside the two fixed endpoint trees is at least \(m/(2K)-2T\). Pairing the options of increment one, with at most one loss, gives every even increment from zero to a value at least
\[
                  (4t+2)d/(2K)-2T-1>2(s+3)Rd .
\]
In particular the first dyadic strictly above v is reached at the stage preceding its crossing. That stage uses only a single circuit and actual simultaneous internal choices. The increments from one stage are never required to coexist with the large jumps already replacing the supports of another. This proves §1.



## 5. A second version permitting unbounded physical prices

Keep the numerical assumptions of §1, including the bivalent-chain convention. Each cell may now be a connected logical graph on at most B sites. Different cells are disjoint. Give every internal edge and every seam one of the following actual private prices.

* A bounded fixed path of length at most B, including an ordinary edge.
* A full interval \([l,2l+1]\), with no bound on l.

For a good cell choose two incident seams. The available simple through prices **including** these two seams, between fixed contacts in the two neighboring cells, must contain either

* a nonconstant bounded menu in \([1,D]\) whose difference gcd is a power of two, or
* a full interval \([a,b]\) with \(b>a\) and \(2a-b\le D\).

Here D is any fixed positive integer. These options must all stay in the cell and the two seams, without visiting another site of either neighboring cell. Only one through option per used cell is required. Assume that when using such a cell as a fixed internal connection one can always use its ordinary logical edges through a simple path, with their original private prices. This is automatic in the stated physical model.

Then the same alternative as in §1 holds with some threshold depending only on \(B,D,\alpha\). For fixed D the threshold can again be taken polynomial in \(B/\alpha\).

Use the sampling in §2, now viewing all successful sampled vertices as **edge interiors**. In the graph of nonsampled vertices use the parent edges directed to the roots, forming trees of radius at most \(2r\). The successful sampled pairs project to edges between these trees. For some outcome their count is at least three times the number of roots, and positive. Indeed subtract three times the root bound from \(\alpha np(1-2p)\), giving a strictly positive expectation. Every projected cycle of length a, including a loop or a digon, would expand to a simple Q cycle of order at most \((4r+2)a\). The sampled vertices are different and not members of the trees. At the same tree contact use the trivial path. In the loop case the two original Q neighbors of the sampled vertex are distinct. Thus for arbitrarily large required girth the projection is simple with sufficiently large girth.

Peel to minimum degree three. Use the second radius-\(2h\) nearest-root contraction of §3. It gives a simple graph with at least \(2^{h-1}\) edges per vertex, provided the initial girth exceeds \((4r+2)(8h+4)\). Each remaining crossing is a successful sampled pair with its private support untouched. Expand the new cluster trees back through the previous trees, including one ordinary logical route through each successful pair used **inside** a tree. In each nonsampled cell use one spanning tree. Subdivide bounded fixed links into unit paths. The resulting disjoint logical trees have radii at most
\[
                      10(4r+2)(4h+1)(B+1)^2 .
\]
Indeed each Q step uses at most one cell transit of at most B edges and one seam, and a bounded subdivision costs at most B per edge. The physical lengths of the interval slots are not used to measure this radius. No cluster-tree choice touches the interior of a surviving crossing.

Now [dyadic-step projection](DyadicStepProjection.md) bounds the density by a polynomial in the radius for each fixed D, if no physical dyadic occurs. Choosing h a sufficiently large multiple depending on D of \(\lceil B/\alpha\rceil\) gives a contradiction. This proof avoids any simultaneous lifting of non-simple paths through a repeated cell, and requires neither tightness of the prices nor uniform integrability of the degrees.

The [finite checks](check_absolute_chord_quota.py) and [receipt](check_absolute_chord_quota.txt) include the retention rule and the slot inequalities in §§2–4. The second version uses the cited polynomial projection as a written input.


## 6. An explicit alternative at bounded degree

In the physical version of §1 with an additional maximum-degree bound \(\Delta\ge3\), we give a numerical polynomial threshold. This version uses §2 and the elementary polygon construction of [the variable-turn quota](short_quotient_packing.md#2-greedy-polygons-and-small-tree-labels), without balanced subdivisions. Use \(K,\eta,r\) from §2 and put
\[
 \begin{split}
   R&=2+\Delta\lceil4/\eta\rceil,\qquad
                 \beta=\eta/(2\Delta R),\\
   k&=10^4 BK,\quad N_0=10^6 Bk,\qquad
                 M_0=10^4N_0+\Delta,\\
   G_0&=\left\lceil10^9 B(M_0+K+R+r)/\beta\right\rceil .
 \end{split}
\]
Take B, \(\Delta\) integral. We show girth at least \(G_0\) is impossible assuming no simple quotient cycle has a dyadic lift, the premises of §1 and \(z\le\alpha^2n/10000\). Fix the retained J of §2 with at least \((1+\eta)n\) edges. At every subsequent step all circuits of J use the same physical turn model as before.

### Disjoint links

Greedily take shortest cycles in J removing their vertices until a forest remains. Call them polygons, with total order S. None has a chord. If there are a edges between them, f edges to the remaining forest and c forest components, the count is
\[
                    |E(J)|=n+a+f-c .
\]
Partition the forest by detaching a rooted subtree at a deepest vertex with current subtree order at least \(\lceil4/\eta\rceil\), keeping also the last smaller remainder of each tree when nonempty. Each piece has order below R and the number of cuts is at most \(\eta n/4\). Thus if \(f_i\) counts polygon incidences at piece i,
\[
                      a+\sum_i(f_i-1)\ge 3\eta n/4.
\]
A piece sees each polygon at most once. Two contacts with the same polygon, using the shorter polygon arc and a path through the piece, would have given a shorter cycle at its selection. Equal contacts on the polygon permit the trivial arc.

Use each direct edge between polygons, and one pair of incidences from every piece with \(f_i\ge2\), as links between different polygons. These links have length at most R in J and have mutually disjoint interiors outside **all** polygons. Since \(f_i\le\Delta R\), there are at least \(\beta n\) links.

### Site paths and three returns

Index links by the largest power of two t at most the order of their smaller polygon. At that scale use as active sites the polygons of order in \([t,2t)\). Split every larger polygon into passive sites consisting of consecutive windows of at most \(\lfloor t/(128 B)\rfloor\) vertices. Split each active site into blocks of the same upper size. In both cases use the minimum number. There is no passive-passive link. Between two sites at most 400 links are possible. To check, split either active polygon into at most 20 arcs of order at most \(t/8\), keeping a passive window whole. Two links on the same pair of arcs would give a simple cycle of length at most \(t/4+2R<t\) at the earlier polygon selection. If both contacts coincide, the two links themselves make the cycle, since two parallel direct edges in J are impossible.

Work in any nonempty sublist of links at this scale. Suppose every active block or passive window with a contact has more than \(M_0\) links. We build a path of distinct sites. At each internal active site arrive and depart in the same block at distinct J vertices. No separation is required. At a passive site stay in that window. To extend from a terminal site, suppose it had links to two older sites with indices \(i<j\) both separated from one another and j from the terminal by at least \(2N_0+10\) steps. There are three simple site circuits, namely each suffix returning through its corresponding link, and the middle section closed through both links and the terminal site. Internal active sites along the long section of each circuit number at least \(N_0\), since passive sites cannot be consecutive. At most three corners in each circuit need not comply with the internal turn rule.

These are all genuine single-circuit choices. The links returning to older sites are not used along the path since the gaps exceed one. For parity give each polygon site a common reference spanning tree of its physical material, using internal piece trees and all polygon seams except one, with the obvious path version on passive windows. Fix reference passages through the links. The three reference lengths sum to an even number. Each link contributes twice and each turn inside a site tree has parity the sum of two contact colors. At every site each incident contact of the three-circuit system occurs an even number of times in total. Thus at least one such circuit has even reference length. Different passive sites on one larger polygon are disjoint.

### Restoring parity and obtaining a dyadic

Fix this even circuit and let u count its internal active turns. Keep reference choices on corners, passive sites and links. Use one of the two polygon arcs at every internal active site. The short arc lies in the prescribed block and has augmented cost at most \(B(t/(128B)+1)\le t/32\). The long arc has cost at least \(0.98t\) and at most \(2Bt\). Here augmented cost counts one outgoing seam per visited J vertex. Equivalently the link contributions now pay for their internal J vertices alone. These price bounds hold for all passage choices.

Put the first \(k+1\) internal active turns on their long arcs and the rest on their short arcs. Within each chosen long arc, use the lower price of each specified pair at strict internal local minima of §2. A long arc contains at least \(t/(4K)\) such minima by the bound between successive minima, since its length is at least \(0.98t\). Use any fixed choices at the other positions. If the new total is odd, at least one active site's cost changed parity. Restore that entire visit to its reference tree path and freeze it. We still have k long arcs with all their switches available.

The resulting even total v obeys
\[
                         v\le ut/8+2Bt(k+10).
\]
Indeed the u active turns cost at most \(ut/32+2Bt(k+2)\). The passive turns number at most \(u+3\) and cost at most \(t/128\) each. Corners allow three more charges of \(2Bt\). At most \(2u+6\) links cost at most \(BR\le t/128\) apiece. These are upper bounds allowing double counting of corners.

Use the k surviving long arcs to supply all even increments from zero to at least \(kt/(4K)-1>4Bt\) by pairing the increments of one. At each other unfrozen internal active site still on a short arc allow its replacement by the complementary long arc, **including a fresh choice at both contacts**. Each gain lies in \([0.9t,2Bt]\). Pair odd gains, losing at most one. The resulting even jumps have size at most \(4Bt\) and sum at least \(0.9t(u-k-3)>v\), since \(u\ge N_0\). The reserve absorbs these jumps and gives every even value from v to \(2v\), forcedly including a dyadic. Each of these realizations follows a simple site circuit using each physical piece at most once.

### Counting all scales

Consequently neighbors among older sites must number at most \(4N_0+30\). Outside the last \(2N_0+10\) steps all indices must lie in an interval of diameter less than \(2N_0+10\). Thus at most \(400(4N_0+30)\) links at the terminal lead to old sites. Even excluding the at most \(\Delta\) incidences at the arrival vertex of an active turn leaves a fresh extension. Starting with any link this would extend forever. Our supposition on the sublist is false.

Delete in turn all links at a nonempty block or window with at most \(M_0\) links, until none remain. There are at most \(260BS/t\) active blocks and passive windows together at scale t, by their minimum-number partitions. Summing over powers \(t\ge G_0/2\), the number deleted is at most
\[
                   1040 B M_0 S/G_0 < \beta n .
\]
This contradicts the lower bound on disjoint links and proves the explicit alternative.
