# Point names on connected pieces in which every three bases are on a path

31 December 2026 UTC. We give a bound on the density of point incidences with general connected bins and a cost proportional to a **physical length** in each bin. The coefficient on the number of labels is polynomial in B. The proof uses [the thin-pair trace](thin_tuple_trace.md) and [the signed core](SignedTripodCore.md). The observation about several repeated names in §2 is independent of expansion and of any degree assumptions.

## 1. Data and statement

Use K actual labels off disjoint connected graphs \(X_i\) in a finite simple dyadic-free graph, and a size parameter B. Each bin \(X_i\) has order at most B. Its incident links go from different bases in it to **different** labels. A label may be used again in any other bin. The links are private apart from such common point labels: their supports miss every bin site except the indicated base and every label except their indicated end. Each link supplies either a price one or two, or a choice of two prices differing by one. Options at one link need not be simultaneously available. Every three distinct bases in one bin lie on some common simple path in that bin, in some order.

For each i require all the indicated prices to be at most B. For any two different incident links of that bin, take a traversal between their bases inside \(X_i\), and the two links at their indicated prices, ending at the labels. Let \(D_i\ge1\) bound the lengths of all these simple label-to-label passages. We can use a smaller subgraph and a smaller list of prices per link at the outset. We assume \(D_i\le B\), increasing B by a constant factor as needed.

Put \(w_i=\lceil B^{1/10000}\rceil+D_i\). Then the total number m of links satisfies
\[
                        \boxed{m\ll\sum_i w_i+B^{100}K .}         \tag{1}
\]
No order comparison is used. It is enough to prove this when all links use the same type: power one, power two or a unit change. Indeed split into these three lists and sum, using the original upper bounds. We take B to be a sufficiently large integer. The orders of the host and the numbers of bins and points can be arbitrarily large compared to B.

## 2. A numerical circuit with separate witnesses

Consider u distinct labels on one bin of pair-price bound D. Write \(\Pi_{ab}\) for the nonempty set of available pair prices as in §1. In the case of the common power p, for each triple there is some order \(a,b,c\) and prices in its three entries satisfying
\[
                             q_{ab}+q_{bc}=q_{ac}+2p .
\]
Use the two sections and the entire a,c stretch of the simple path through the bases. In the varying case each pair entry has two consecutive prices by varying one of the links.

We claim that if \(u\ge C_* D\) for a sufficiently large absolute constant, there is a **simple cycle of distinct labels**, with one selected price per transition, of total dyadic price. There is no assertion that this cycle can be installed on one bin. The intended physical use takes distinct witnessing bins on the different transitions.

Set \(g=2p\) in the first case and \(g=1\) in the second. Take \(q=32\). In every coloring of the edges of the complete graph on q vertices in at most four colors, one color has at least 124 edges. In that color the sum of the binomial coefficients \(\binom{d_v}2\) is at least \(32(7.75)(6.75)/2>\binom{32}2\) by convexity. Two vertices therefore have two different common neighbors, giving a monochromatic four-cycle. Choose q of the labels as junctions. Divide the others into blocks of three, ignoring a remainder. Each block can go from a designated first label to a designated final label at a price \(a_i\le D\), with an alternative of price \(a_i+g\). Indeed use the above relation, with the third label internal only on the longer choice, or use a varying pair directly. These are still orders and prices of transitions on the abstract labels. Fix also a price \(b_{ij}\le D\) between the final label of any block i and the first label of any other block j, and one for each needed junction-to-block transition.

Write r for the number of blocks and \(s=\binom q2\). There is an ordering of the blocks giving s disjoint successive lists of length \(l=\lfloor r/s\rfloor\) with the following property. For a list take the visits in its order, at their lower prices, beginning and ending at its assigned two junctions. Use a fixed bijection between lists and pairs of junctions, with either orientation. There is one number \(\mu\ge1\) such that in **each** list we have
\[
     \text{base cost on its first }\lfloor l/16\rfloor
                  \text{ blocks}< l\mu/5,\qquad
     \text{base cost on the full list}>2l\mu/3,                 \tag{2}
\]
including the two transitions to junctions in either test.

To see this use a random permutation and let \(\mu\) be the mean of \(a_i+b_{ij}\) on a uniformly chosen ordered pair of different blocks. At position k write \(Z_k\) for this cost using that position and its successor. Count just the first \(m-1\) such terms for a list prefix of length m. The missing last cost and two junction prices total at most \(3D\). Each term has mean \(\mu\) and second moment at most \(2D\mu\). Adjacent terms have product expectation at most \(2D\mu\). For nonadjacent terms, conditioning two independent ordered distinct pairs to be disjoint multiplies the upper bound \(\mu^2\) by at most \(r(r-1)/((r-2)(r-3))\), using nonnegativity. Thus the variance of this sum is \(O(lD\mu+l^2\mu^2/r)\). Since \(l\ge C D\) for any required fixed C by increasing \(C_*\), Chebyshev and a union bound over the \(2s\) tests give (2).

Take the first dyadic \(P\ge l\mu/4\), so \(P\le l\mu/2\). On each list choose a prefix just before the base price first exceeds \(P-4\) after the shorter prefix in (2). Adding a block changes the price by at most \(3D\) in absolute value. The chosen price therefore lies between \(P-4-3D\) and \(P-4\). The \(\lfloor l/16\rfloor\) or more independent increases of g supply both
\[
                    P+j,\quad P+j-g
\]
for an appropriate \(0\le j<g\). Here \(l/16\) can be made much larger than D. Color the pair of junctions by j. On a monochromatic four-cycle take the lower choice on \(4j/g\) of the four links, the upper choice on the rest. This is integral since \(g\in\{1,2,4\}\). The total is \(4P\). All labels internal to these links were allocated to disjoint block lists and there is no internal junction visit. This proves the claim.

## 3. A logarithmic calculation at bounded system size

In any subsystem on t bins and K labels, consider its weighted incidence graph with one edge per link of §1. We first have
\[
                      m\le C_1\sum_i D_i
                                +C_2 B^{11}K\log^{14}(2+K).    \tag{3}
\]
Mark a pair in one bin as rare if **some price in its entry** \(\Pi_{ab}\) is available at that pair of actual labels in at most B different bins in the subsystem. If two rare pairs in one bin meet at a label, take one such triple for that bin. Specify a rare price for each of the two pairs. Include also the three prices of §2, or a pair of consecutive prices on one pair in the varying case. Thus the indicated price entries have common gcd dividing a power of two. In the varying case select for the consecutive prices one of the two rare pairs, so that it suffices to use only the two-edge graph, or include any extra price on the third edge.

Fixing the roles of the three labels and the two designated rare pairs, group by these at most five prices, in \(O(B^5)\) classes. The roles are positions, not prescribed actual names. The triangle or two-edge graph on the roles has a spanning tree of multiplicity at most B in the class because of the two **specified** rare prices. Each bin is used just once and the supports in different bins are private. Thus [thin tuple trace (1)](thin_tuple_trace.md#1-scope) with price cap B and three roles applies, at cost \(O(B^5 K\log^{14}(2+K))\) bins per class. Drop all such bins at the cost in the second term of (3).

In any other bin the rare pairs form a matching. Keep half of the names or more so no pair left is rare. Every price in each remaining entry has more than B possible witnessing bins. For a numerical cycle of §2, at most B transitions are needed, so use a different witnessing bin per transition. Each transition misses all labels except its two ends. A dyadic total is impossible. Thus the number of names originally in this bin was at most \(2 C_*D_i\), proving (3).

A different useful bound holds in a system of total order u counting bins and names, with \(\log_2 u>B^5\). If \(R=B^{110}\lceil\log_2(2u)\rceil\), then at **every** set of names of size at most \(\exp((\log(2R))^{500})\), the number of incident links satisfies
\[
                         m_0\le C_3\sum_i D_i+o(u).             \tag{4}
\]
To see this, restrict each bin to that list of labels. The data of all its actual names and the bit sets of attainable prices on the pairs have at most
\[
              \exp(O(B(\log(2R))^{500}+B^3))=u^{o(1)}
\]
possible values. A list larger than \(C_*D_i\) admits the numerical cycle of §2, and therefore cannot have B other copies of its same data. Its transitions would then have distinct simultaneous witnesses. All such exceptional bins together cost \(o(u)\) incidences. This proves (4).

## 4. The weighted system of minimum order

Give each bin weight \(w_i\) and each point weight \(b=B^{100}\). Use a constant d sufficiently large in terms of the absolute constants in §3. Denying (1) choose a minimum-order induced incidence subsystem F on bins and points of total weight \(W\ge400b\) having
\[
       m_F\ge d(2(W-100b)-f(W)),\qquad f(s)=s/\log_2(2s).
\]
As usual a system of total weight below \(401b\) has at most 401 links per bin and cannot witness the inequality, so \(W>401b\). Every vertex has degree greater than d times its weight. Every neighbor set has weight at least \(db B^{1/10000}\) by bipartiteness. When we restrict to an induced subsystem the assigned prices remain available and the original bounds \(w_i\) are retained.

Write u for the number of bin and point vertices of F, so \(u\le W\le bu\). We can assume \(\log_2 u>B^5\), since otherwise (3) with \(B^{11}\log^{14}(2+K)=O(B^{81})\) gives an immediate contradiction. Use R of (4), with \(u\ge R^{4000}\) eventually.

Here are details of the protection argument, to specify the dependence on \(w_i\). In F a vertex set X of order x and weight w has boundary of order y and weight l satisfying
\[
                  2(l-100b)> f(w+l)+f(W-w)-f(W)
\]
if \(w\le W/2,\ l\le w/2\). Indeed use the two smaller induced sets on X with its boundary and on its complement. Both have weight at least \(400b\) by the neighbor bound. This forbids separation by a deletion of up to 100 vertices, since at the lighter side \(l\le100b\) would imply \(l\le w/2\) by that same neighbor bound. As in [the weighted expansion estimate](point_density.md#3-shrinking-the-unprotected-sets), the unweighted expansion of F is at least \(c/(b\log^2(2W))\) and
\[
                     y\ge x/(10b\log_2(2bx))\qquad
                                     (x\le\sqrt u).             \tag{5}
\]
We used \(w\le b\sqrt u\), \(W\ge u\) and \(\log b=o(\log u)\). The ordinary degree cap B is independent of the cost weights. Subdividing each link at a record vertex thus gives a graph I of order at most \((B+1)u\), expansion at least \(c'/R^4\), in which deletion of at most twelve vertices leaves all surviving bins and points connected. For expansion, if the boundary of a side in I has size y, every F edge across the two sides away from this boundary uses a record vertex in the boundary. Thus the smaller original side off the boundary has \(O(b\log^2(2W)y)\) bin and point vertices. The record vertices on that same side are bounded by B times this count plus \(By+y\), using the ordinary ends and charging also the boundary vertices.

Take any induced E in I omitting \(O(R^{504})\) vertices with the same expansion up to a constant factor. Call a bin or point protected if, whenever surviving any further twelve deletions or fewer, it is in the giant. For every unprotected surviving site v take the original vertices in a small component containing it after the deletions, calling this set \(Q_v\). Its order is \(O(R^4)\). In F its outside neighbors are among a set D of \(O(R^{504})\) vertices and a list \(L_v\) of at most 36 vertices. In D use vertices missing in E and the ends of missing record vertices. For \(L_v\) use the same rule on the further deletions.

We use the [name-list reductions](point_core_cut.md#3-reducing-the-number-of-sites-in-the-small-sides), spelling them out so there is no assumption on point degrees.

* Close D under adding all point neighbors of the ordinary bins in D, at a factor of at most \(1+B\). Greedily take sets \(Q_v\) adding at least \(s=\lceil10^8 B^{110}\log_2(2R)\rceil\) new sites outside D and the earlier union. There are fewer than \(\lceil R^{600}\rceil\) such selections. Otherwise the union outside D has size at least \(s\lceil R^{600}\rceil\) and \(O(R^{604})\) at most, with boundary \(O(R^{505})+36\lceil R^{600}\rceil\), contrary to (5). Add the union to D and close again. Every \(Q_v-D\) has fewer than s sites.
* While \(s>B^{220}\), put \(s'=\lceil\sqrt s\rceil,\ l'=\lceil(Bs)^3\rceil\). Each \(Q_v-D\) has at most \(3B(s+36)\) different neighbors in D. Indeed any adjacency into D has an ordinary end outside D by closure, necessarily in this set or in \(L_v\). Group the sets by their actual list of neighbors in D. In one class fewer than \(l'\) successive sets can add at least \(s'\) sites each beyond the previous union in that class. Otherwise the union of these residual sets has order between \(s'l'\) and \(sl'\), with boundary at most \(3B(s+36)+36l'\). This contradicts (5), since \(sl'\le\sqrt u\) and \(s'\gg b\log(2Bsl')\) with diverging ratio. After the greedy selections in all classes add all the unions to D and close it. Replace s by \(s'\).
* Now \(\log(2+|D|)\le(\log(2R))^{500}\) for large B. Indeed the first enlargement has size at most \(R^{610}\). Each further round multiplies the logarithm by at most \((Bs)^5\), by counting the possible lists, selections per list and closure. If there is any such round, the initial s is at most \((\log(2R))^3\) since then \(B^{110}\le2\cdot10^8\log_2(2R)\). In the successive rounds \(B\le s^{1/220}\) and \(s'\le s^{.6}\), so the stated bound follows by geometric summation of their logarithms.

Order the final residual sets \(Q_v-D\) arbitrarily and allocate each vertex of their union X to its earliest set. This gives disjoint groups of size at most \(B^{220}\). By (3) inside each group the number of internal links in total is at most \(C_4 W\), with absolute \(C_4\). Here the logarithm of the group size is \(O(\log B)\). Each link between groups, or from X to the outside of \(X\cup D\), can be charged to its earliest end, since the other end is in that end's list \(L_v\). Such links total at most \(36u\). Finally links meeting D cost at most \(B|D|+C_3 W+o(u)\) by (4) on the points in D.

Consequently an absolute multiple of W bounds the loss of all links touching missing or unprotected sites. This constant is independent of d, which can be fixed larger than ten times that multiple. At least \(dW/2\) links remain even after discarding the missing record vertices themselves. This is the only supply of protected sites needed below. In particular there are at least \(dW/(2B)\) protected ordinary bins, far more than any of the reserve exceptions in the next step.

## 5. A central switch in a connected bin

Use [the signed core construction §§2–4](SignedTripodCore.md#2-routing-conventions-and-reserves) in I with the current R. The following checks replace its flank and degree assumptions.

There are at most B contacts per ordinary bin and it is connected with at most B sites. One may take a spanning tree inside every bin, including any **one** prescribed simple path in a bin when required. Keep points as individual vertices. The expansion, reserve sampling, diameter, and protection after deletions use the incidence graph, before expanding the bins. The mass of protected links proved in §4 ensures that at every fresh choice there is a protected ordinary bin with at least three different protected point neighbors which themselves have at least four available links to protected ordinary bins. Indeed the exclusions cost at most \(3u\) links at the points and \(2u\) at the bins. They are negligible against the available \(dW/2\).

Choose three such neighbors. In the ordinary bin take one path through their three different bases. Use a spanning tree containing this path. The middle base and its incident link give the central configuration. Its two exterior branches leave this bin through the other two bases on opposite sides of the middle base. At the central point choose two further protected neighbors, different from each other and the original bin. The flanks at the point meet just there. The four outside neighbors are distinct. Remove the two central sites and the five used record vertices before linking the two neighbor pairs by Menger. This and the possible extra cut use fewer than twelve deletions, so the same short disjoint linkage and three-stem estimates apply. A simple path in each physical tree expansion costs at most B. The only high-degree vertices left in the topology are points; each is one vertex in the count for shortening a stem. Each off-reserve system uses disjoint bins from the others. Reserve trees can be fixed once and for all. Thus choosing a different central tree in a fresh ordinary bin creates no consistency requirement.

For a central link of power price p the three circuits in this theta give signed sum \(2p\) by using the central route against both other branches and subtracting the circuit through the two branches. For a varying link take one circuit through it, with its two different prices in separate tests. Their difference is one. As in [the varying-link construction](relative_small_projection.md#1-a-core-for-a-fixed-difference-of-one-or-two), an external stem cannot meet that degree-two record node first on this circuit, so the change is usable with fixed end contacts. All other links can use any one fixed representative price. For either case each circuit is a simple physical cycle before the stems are added, with at least three protected bins or points. Its three arc switches sum with signs to its length. Only one such switch from any system is required in the final realization.

These give arrays of at most nine entries of size \(O(R^{10})\) as in the cited proof. There are \(R^{145}\) separate systems within the same omission budgets there, and therefore \(R^{50}\) identical arrays for large R. The remaining step creation, tree turns, directed zero-sum cycle and optional padding are exactly [the signed closing argument](SignedTripodCore.md#4-correcting-a-growing-modulus-at-the-end-trees). It uses only the positive dyadic signed sum of one array, at most four here, true positive whole prices, connected bin trees and distinct support except in a single chosen turn. The resulting circuit visits any point at most once. The physical expansion of a selected record misses all unselected contacts, since its only bin and point visits are its own two ends. This gives the contradiction to (2) and proves (1).

[The arithmetic control](check_collinear_points.py) and [receipt](check_collinear_points.txt) check the product estimate, simultaneous prefix placements, monochromatic four-cycle and dyadic sum on synthetic lists of all three changes. They test the numbering of transitions in the abstract cycle. The assignment of true disjoint witnesses uses the multiplicity hypotheses in §§2–3.
