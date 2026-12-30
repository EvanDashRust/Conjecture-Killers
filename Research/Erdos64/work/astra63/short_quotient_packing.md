# A short-cycle quota for subcubic quotients with variable turn prices

30 December 2026 UTC. This is a finite application to assemblies of bounded pieces, even when the **physical** girth is small. It also gives a stronger [subcubic loss estimate](explicit_subcubic_loss.md) in the unweighted case. The key changes are using shortest logical cycles directly, assigning fractional links through trees left off those cycles, and keeping parity for each actual choice of a turn.

## 1. Statement

Let Q be a nonempty finite simple graph of maximum degree three, order n, and total deficit
\[
                              z=\sum_{v}(3-d_Q(v)).
\]
Use either of two conventions.

* **Bare.** A circuit has its usual length. Put \(G_0=2^{120}\).
* **Variable.** At each vertex, for each unordered pair of distinct incident edges, choose two positive integer prices \(p,p+\delta\) with \(\delta\in\{1,2\}\) and \(p+\delta\le B\). Use \(G_0=10^{20} B^3\), with B an integer at least two. A circuit can use either price at each of its vertices, independently, and its length is the sum of the prices.

A direct physical instance of the variable convention uses disjoint pieces and one real seam edge per logical edge. For each pair of seams of a piece, use the lengths of two simple internal passages **plus one** for their prices. Different turns at the same site may use completely different menus. A simple logical circuit visits each selected piece only once, so all its choices are simultaneously real. There is no requirement about the girth inside a piece. Extra contacts or edges can be ignored as long as the passages still have the stated private supports.

Suppose no logical simple circuit realizes a power of two at least four. Then:

1. At girth at least \(G_0\) in Q, including an acyclic Q, one has \(n<10z\).
2. Every inclusion-maximal packing of vertex-disjoint logical circuits of orders at most \(G_0\), covering together s sites, satisfies
\[
                                n\le10z+11s.
\]
In particular a cubic quotient requires **at least one eleventh of its sites** on such a packing, with their actual local prices. This does not exclude the short circuits themselves.

For the second assertion remove the s packed sites. The remainder has no short circuit by maximality. Each removed site costs at most one additional deficit in the remainder, since it has used two incidences on its own circuit. Apply the first assertion, with the empty remainder allowed separately.

## 2. Greedy polygons and small tree labels

Suppose to the contrary that the logical girth is at least \(G_0\) and \(z\le n/10\). Greedily choose shortest logical cycles, deleting their vertices only, until a forest remains. Call the chosen cycles polygons, write S for their total order and \(v=n-S\). A polygon has no chord, by the shortest choice. Let a count the edges between polygons and f the edges from polygons to the forest. If c counts its tree components, including isolated sites, and \(z_S,z_T\) split the original deficit according to the two sets of vertices, then
\[
                         S-z_S=2a+f,\qquad f=v+2c-z_T .
\]
In particular \(S\ge(n-z)/2\ge0.45n\).

Set \(B_*=1\) in the bare case and \(B_*=B\) in the variable case. Divide the forest into connected pieces of order at most
\[
                       r=\lfloor G_0/(10^6 B_*)\rfloor
\]
by cutting at most \(4v/r\) edges. For example root each tree and detach the subtree at a deepest site whose current subtree has order at least \(\lfloor r/3\rfloor\). Each child subtree is smaller and there are at most three, so each detached piece has order at most r. Keep any last small tree too.

Call one resulting tree a label. All its contacts to polygons are at **different polygons**. Two at the same polygon would give a cycle using an arc of at most half that polygon and at most \(r+1\) further edges. It would have been a shorter cycle when that polygon was chosen, since the entire final forest was then available.

A tree label with only one contact to polygons has at least two total units of original deficit plus incident cuts. In fact for a tree of w sites the total of contacts, deficit and incident cuts equals \(w+2\). Thus at most \(z_T/2+4v/r\) polygon contacts are lost by ignoring all labels with fewer than two.

Use the following weighted list of possible links between polygons. Its weights count incidences in this argument only. They are unrelated to the lengths of the variable turns.

* Use each direct edge between polygons as one link of weight one, with a private label.
* At a tree with two contacts, use the connecting path and the two contact edges as one link of weight one.
* At a tree with more contacts take a cyclic list of the contacts in any order. Each successive pair, including the closing pair, gives a link of weight one half on the corresponding path through the tree.

At each polygon vertex the total link weight is at most one, since a polygon has only one remaining incidence there. Distinct links sharing such a vertex have the same label. A given label meets any one polygon with at most two links. The links through a common label are **alternatives**. They need not be disjoint. In a circuit constructed below the same tree is used at most once.

If E is the total link weight then
\[
            2E\ge S-z_S-z_T/2-4v/r\ge S-z-4n/r,\qquad E>0.38S.       \tag{1}
\]

## 3. A scale and its blocked neighbors

Index each link by the largest power of two t not exceeding the length of its smaller polygon. At scale t, use all links so indexed. Use as active sites the polygons of orders \([t,2t)\), and as passive sites the successive windows on larger polygons of at most \(\lfloor t/(128 B_*)\rfloor\) vertices each. Use the minimum number of such windows. There are at most \(260 B_* S/t\) passive sites. There is no link between two passive sites.

The link count between any two sites is at most 400. In fact at the earlier choice of the two polygons, the smaller had order at least t and both polygons were still present. Partition any active polygon into at most twenty arcs of at most \(t/8\) vertices. A window at the larger polygon already fits this bound. Between one such arc and another there cannot be two links. Their labels must be different since a tree meets any one polygon at most once and the cyclic pairing uses a given unordered pair at most once. The two links and the two portions of the arcs between their contacts would form a simple logical cycle of length at most \(t/4+2(r+1)<t\), impossible at that step.

Use \(t=2^j\). Set
\[
   (N,H)=
   \begin{cases}
       (10^{18}(j+1),10^{21}(j+1))&\text{bare},\\
       (10^7 B^2,10^{10}B^2)&\text{variable}.
   \end{cases}
\]
At the active sites partition into blocks of D consecutive positions, \(t/(256 B_*)\le D\le t/(64 B_*)\), using blocks of \(\lfloor t/(128 B_*)\rfloor\) and adding any remainder to the last one. In the bare case **instead** take \(t/64\le D\le t/32\), as in [the sparse-list rule](unbounded_polygon_scales.md#1-sparse-choices-on-a-short-block).

We claim the following conditions are impossible on any nonempty subfamily at this scale.

* Every active block with a contact has link weight greater than \(3D/8\).
* Every passive site with a contact has link weight greater than \(400(4H+20)\).

Grow a path of distinct sites and distinct labels as in [the labeled-link argument](uniform_path_edges.md#2-labeled-links-at-the-large-scales). At an active transition use a contact in the same block as the arrival. In the bare case use the simultaneous online choices there. In the variable case require separation in the block of at least \(D/16\).

We detail why the pressure argument there still applies, conditional on the long-section price check of §4. For any site use as pressure the number of labels already used on the path incident there, plus the maximum matching size between old sites and unused labels in its links to old sites. Call a fresh site blocked at pressure at least H. A label has at most two incidences at any **one** site, sufficient for all the counts, irrespective of its global multiplicity.

Five distinct blocked neighbors reached by distinct unused labels would give three nested-return circuits exactly as in [the proof there](uniform_path_edges.md#blocked-neighbors). To recall the construction, each blocker has at least \(H/2\) witnesses of one kind. They are either contacts to distinct used trees or links with distinct unused labels to distinct old sites. Select \(\lfloor H/16\rfloor\) per list, all labels distinct across the lists and different from the five chosen labels. Stop each approach at its first hit on the base path in its indicated site or used tree. The ordered objects of the path alternate sites and used links. Drop its first and last two objects. Use a fixed tree inside each fresh site for the continuation through its link to the terminal.

For the parity calculation in the bare case assign every edge its usual length one. In the variable case give each edge an auxiliary integer as follows. At a trivalent site with edges \(i,j',k'\), let \(p_{ij'}\) denote its lower turn price. Assign to incidence i the integer
\[
                       p_{ij'}+p_{ik'}-p_{j'k'}.
\]
The sum of any two assigned incidences is twice the lower price of their turn. At a bivalent site use that lower price on both incidences, and at a leaf use zero. Give each edge the sum of its two assigned numbers. Thus **twice** the lower-price total of any simple circuit is its sum of auxiliary edge integers. Negative integers cause no problem, as the order of the objects is their path order.

Measure the tip position and extended approach length for each witness with these edge integers. Keep common parities of both quantities within each list, retaining more than \(15N\) positions. By adding the third parity of the distance from the arrival at the terminal to a fixed root there, find three lists agreeing in the sum of their three bits. Use the earliest first position and the latest last position among the other two lists as outer positions, and the remaining list's one-third and two-thirds ranks as inner positions. The gaps are at least \(4N+8\) objects each.

The outer return through the terminal and the inner return directly through its blocker then have even auxiliary totals, since all the common portions in tree paths cancel modulo two. Replacing the intervening portion of the outer circuit by the inner return gives the sum of these totals minus twice the difference of the inner tip positions. The difference is even. One of the three circuits therefore has total divisible by four in this calculation. All three are simple. First hits inside a used label tree merely change the path used there to another single path in that same tree. Corners inside old sites and fresh sites are disjoint, and no other label or site is reused. Even if two links of one label share a contact edge in the list, they cannot be used at two different places in any tested circuit. Each circuit has one or two disjoint path sections with at least N internal active turns on one section, and at most twenty further sites. Each tree passage including its contact edges uses at most \(r+1\) logical edges.

Once §4 proves the long-section assertion, the five blocked neighbors are impossible. As in the labeled proof, keep terminal pressure at most H. Forbidden links by old sites and used labels number at most \(800H\). A maximal matching of fresh blocked targets against unused labels costs at most eight further covering targets or labels, so excludes at most \(8\cdot400\) links. These are upper bounds on excluded weight too. At a passive terminal there is an allowed extension. At an active terminal use
\[
                         400(4H+20)\le0.015D .
\]
This holds from \(t\ge G_0/2\), the above parameters and the block size bounds. There remain at least \(0.36D\) distinct positions because each has weight at most one. This suffices for the bare rule or to choose a variable-case position at distance at least \(D/16\). Arrival and departure links cannot share a contact, since they have distinct labels. Pressure at the next site rises by at most one over its previous value. This would extend forever, which proves the claim.

## 4. Long-section prices

In the bare case use [the original calculation](unbounded_polygon_scales.md#3-paths-at-one-scale). Even in the presence of the tree links, \(r'\) internal active turns give base price at most
\[
                  (2r'+2)t/32+40t+(2r'+22)t/64
                          \le r't/8+100t.
\]
This uses \(r+1\le t/64\) for link length. The original two batches then supply a dyadic whenever the auxiliary sum is divisible by four, since there it is the actual base price.

Consider the variable case with \(u\ge N\) internal active turns in all. The auxiliary total divisible by four gives an **even** lower-price total v. Use short arcs at internal active turns. At one such turn the logical passage arc has d edges with
\[
                       t/(4096B)\le d\le t/(64B).
\]
It uses \(d+1\) vertices, including the two contacts, at lower-price total at most \(B(d+1)\le t/32\). Each internal passive visit costs at most \(t/128\). A label insertion costs at most \(Br\) for its interior vertices, since prices already include the outgoing edge at each site. Thus
\[
       v\le ut/32+(u+2)t/128+40Bt+(2u+22)Br
                    \le ut/8+100Bt .
\]
This estimate permits all corner sites and all links adjoining them.

Reserve \(\lfloor u/2\rfloor\) internal active turns on their original arcs. They contain at least
\[
                           Z=\lfloor u/2\rfloor t/(4096B)
\]
logical vertices. At each use the optional change of one or two. Pair the changes of one, dropping a possible single leftover. Together these moves supply all even increments from zero to a maximum at least \(Z-1\ge4Bt\).

At every remaining internal active turn instead allow replacing the short arc by its complementary long arc and using the lower price at each new turn on that arc. This includes **recomputing both contact prices at their changed turns**. The new cost is at least \(t-d+1\) by positivity and at most \(2Bt\). The gain is between \(0.9t\) and \(2Bt\). Pair the odd gains, dropping at most one. All resulting optional moves are even and at most \(4Bt\), and their sum is at least
\[
                             0.9t(u/2-1)\ge v.
\]
They are independent of one another and of the reserve because the visited polygons are distinct. The initial interval of even increments thus absorbs these further moves without gaps on the even lattice. Every even value from v through \(2v\) is attainable. This includes a power of two of size at least four. In particular only one logical circuit and one turn at each used vertex are required for the physical lift.

## 5. Charge all the links

Remove at one time all the links of a failing active block or a failing passive window, charging their weights there. The failure of the two conditions together in §3 on every nonempty subfamily shows this can be continued to exhaustion. The total active charge over all scales is at most \(3S/8\), since every polygon is active at just one scale.

The passive charge over all scales is at most
\[
                      260B_*S\sum_{2^j\ge G_0/2}
                              \frac{400(4H_j+20)}{2^j},
\]
where \(H_j\) is the value H used at scale \(2^j\). In the variable case use \(\sum_{2^j\ge G_0/2}2^{-j}\le4/G_0\) and \(H_j=10^{10}B^2\). In the bare case use \(j\ge119\) and \(H_j=10^{21}(j+1)\). In each case the displayed total is less than \(0.001S\). Together these bounds contradict (1). This proves the result.

This is a written argument. The proof uses the online Fourier estimate only for the bare case. In particular an assembly of small physical pieces with variable turn menus needs no assumption of large physical girth, and no residue condition comparing the menus at different vertices.

The [local checks](check_turn_quota.py) and [receipt](check_turn_quota.txt) exercise the doubled turn labels, nested-return parity, tree degree and contact counts, and interval arithmetic. The [path version](weighted_path_concentration.md) uses the same price argument at scales with arbitrarily large matching concentrations.
