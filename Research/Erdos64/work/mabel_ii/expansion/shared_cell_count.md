# Many proper prices even with high incidence at omitted contacts

2 January 2027 UTC. In [the compact cell argument](shared_cell_compact.md) the counting step used a diameter hypothesis at the unused labels. We can dispense with it for counting. A set of forbidden vertices is kept fixed down a sequence of smaller open components. At a specified source, every component with many local prices supplies a contribution at a common single price. Exact transits are handled separately using just small forbidden cycles and a projection on the fixed forbidden set.

## 1. Rooted statement

Let X be a finite simple dyadic-free graph of order n. Take disjoint sets U,S,Z with U connected, induced, nonempty, and all neighbors outside U lying in S or Z. Use only the S sites adjacent to U as allowed labels, with at least two such labels. Suppose every U site occurs on a simple passage between **different** allowed labels, with nonempty open part entirely in U.

Fix **any** allowed label x. Let A consist of the lengths of passages from x to another allowed label with that same open-site requirement. Put \(p=\max A,\ k=|A|\), let z count the U sites below degree three in X, and write \(b=|Z|\). Then for absolute C on the combinatorial inputs below,
\[
            \boxed{\quad p\le C z+
                 k(1+b)^2 \exp\!\left(C\sqrt{\ln(2n)\,
                                               \ln\ln(4n)}\right).\quad}   \tag{1}
\]
The constant is not optimized. We use the [fixed-price short change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) and [ordinary tree count](../../astra63/tree_normalization.md#an-ordinary-terminal-count), without applying minimum-order comparison to a quotient or requiring a degree bound at any label. The number of actual incidences to Z is unrestricted.

In particular at a fixed pair \(S=\{x,y\}\), when \(z=o(p)\) and \(b=n^{o(1)}\), this gives at least \(p n^{-o(1)}\) proper prices at that **same pair**. The open-site condition holds, for example, when U is 2-connected with distinct feet available. The assertion concerns cardinality, without a location for any interval of consecutive integers.

## 2. Components at a longest passage

Take \(P=P_0,\ldots,P_p\) from \(x=P_0\) to \(y=P_p\) attaining p. Each P ear with nonempty interior in U off P has cost at most its P span, by replacing just that portion. Chords used below have at least one internal P position as tip. No direct label-to-label shortcut is used.

For each component W of \(U-V(P)\) let its active labels be **all** its contacts in \(V(P)\cup S\), denoted by \(S_W\). Its other contacts are in the unchanged Z. It has at least two active labels, and every W site lies on a proper passage between distinct active labels. Indeed split a witnessing passage from §1 at visits to \(V(P)\cup S\) and retain the part through the site. Its ends are distinct by simplicity. Use this same argument at every new test.

In any such W, at a designated contact i, every edge of W and every incidence to \(S_W\) occurs on a passage from i to a different active label. To see this identify the other active labels to one temporary terminal, suppress duplicate edges while remembering their actual labels, and add the marker from i to that terminal. This is 2-connected. Removing either terminal leaves W connected with its remaining contact. On removing an ordinary site every surviving component within W still has a contact to one of the terminals. Otherwise no site in that component could have been on a proper passage before removal. This proves the claim by taking a cycle through the marker and the indicated edge, choosing the indicated incidence at the last label when necessary. We use the marker only for finding a path.

Assign as many distinct internal positions i on P as available to one incident W apiece, choosing one incidence at each. We will make the specific selection in §4. The following bound holds for **any** such assignment. If t positions are assigned to j different W, then
\[
                                t\le 4j+O(k).                     \tag{2}
\]
Indeed at each W join those positions through a tree with the positions as pendant leaves and its other vertices in W. Ignore lists smaller than five. Each tree passage costs at most its span.
 Group consecutive leaves on P in fives separately within each tree. Leaves 1,3,5 in a group give three strictly shorter pair passages, since routing via an intervening leaf overcounts by at least twice its positive leg. The [tree estimate](../../astra63/tree_normalization.md#an-ordinary-terminal-count) bounds the total number of these groups by \(O(k)\), with up to four leftover positions per tree. Its terminal passages all use the same x,y and are genuine options in A.

## 3. At most two exact prices from a selected foot

For one W with an assigned internal P foot i write \(A_W\) for the entire proper price set from i to the other active labels of W. Put \(p_W=\max A_W\). Every such price is at most p. For an end on P use the span bound. For an end in \(S-V(P)\), concatenate the x-to-i prefix on P with the new passage. Its length \(i+t\) for a passage of cost t belongs to A.

Call a price in \(A_W\) useful if there is a realization to a label off P or a realization on P of cost strictly less than its span. There are at most **two** other prices in \(A_W\).

Indeed there cannot be exact passages from i to two other P positions on the same side. Read in the direction of that side, and call the two costs \(d_1<d_2\). If the paths meet in W, take the **last** common vertex along the shorter one. Let \(u_1,u_2\) be the lengths to it from i on the two paths. The shorter path's suffix misses the other path after this meeting. Combining the second prefix with that suffix gives \(u_2\le u_1\) by the span bound. Joining the two suffixes gives a P ear of cost
\[
                     d_1+d_2-u_1-u_2>d_2-d_1 ,
\]
again impossible. If the paths miss one another in W, use a shortest connector inside W between their open parts. Its positive cost c and the two prefixes up to the connector would satisfy \(u_1+c\le u_2\) and \(u_2+c\le u_1\) by the two separate splices. This too is impossible.

When there is at least one useful price, \(|A_W|\) is at most three times the number of useful prices. At any fixed t, a list of distinct W with distinct selected i having useful price t has size \(O(k)\). Indeed separate the realizations to a label off P, which give distinct parent prices \(i+t\). For the realizations on P, separate the orientation of the assigned foot. In each order we have genuine nonexact ears of common price t and distinct left tips, with private open parts in different W. Their simple x,y path prices are all in A, so the fixed-price short change count applies. It follows on any such list of components having at least one useful price that
\[
                        \sum_W\frac{|A_W|}{p_W}
                                  \ll k\sum_{t=1}^p\frac1t
                                  \ll k\ln(2n).                 \tag{3}
\]
This is an averaging argument at a single actual price per selected ear. It does not require each price to have a fixed end label throughout its component's whole menu.

## 4. The exact alternative and short arms

Omit from the following component tests all W containing an original X-low site, at cost at most z components. In each other W, merge just its incidences to Z onto one new vertex, keeping W and those incidences only. A duplicate or a dyadic in this graph opens to a power of two, allowing two, between distinct actual Z labels, with interior in W. For a fixed pair of real labels and a fixed power this can happen in at most one W, by doubling on disjoint open parts. Omit all these failed folds too, at cost \(O(b^2\ln(2n))\) components. When Z is empty there is no added vertex. The surviving folded graphs are simple and dyadic-free. We have made no test after putting the P contacts back in these folds.

Consider a surviving W with some internal foot i having **no useful price**. By §3 it has just one other contact on P or two, at most one to either side, and no other active labels. All proper passages from i to each of those contacts have exactly that span. We need the structure of W itself.

Orient every edge of W and its active incidences away from i in increasing distance from i. For an ordinary vertex use distance through W with no other active label, and at each target use its attained fixed price. Every edge is on a proper i-to-target path by §2. That path is shortest in the permitted graph for its target. Thus all its prefixes are shortest there, and the distance increases by one on every edge. In particular the orientation is consistent and every ordinary site has a predecessor and a successor.

There is **no ordinary merge**, meaning an ordinary site with two predecessors. Suppose v is such a site of smallest distance. Its distinct predecessors are ordinary, since i is the only site at distance zero. A predecessor u cannot have a second successor. Otherwise go from i to the other predecessor, then to v, back to u and out by that other successor toward a target. This is simple by the strict levels on both directed portions, with the sole backward step from v to u. It is an illegal longer route. Thus each predecessor has just one successor and, by minimality, just one predecessor. Its only further possible incidence is to Z, and at least one is required by its full degree. The two predecessors would therefore form a square with v and the folded vertex. All three ordinary vertices of this square are inside W. This proves the assertion.

Hence W with its initial contact i is a tree directed outwards, with only one first edge since W is connected. The terminal incidences are additional edges. At any consecutive run of ordinary vertices with just one successor each, every such vertex is bivalent before its Z incidences. Three consecutive such sites would give a square after folding. Thus such runs have at most two sites.

* If there is just one target, there is no branch. A deepest branch would have at least two ordinary children since all routes to the one target have its exact common length. Both children have just one successor each and are adjacent to the folded vertex. With the branch this gives a square in the fold. Thus W is an ordinary path interior of through price at most three. Price two is impossible by closing on P. At price three the two inner sites both see Z. Either P contact is therefore served by an arm of price two to an actual Z label. The two contacts can use different inner sites, so the arms are disjoint off Z.
* If there are two targets, the total number of terminal incidences is \(O(1+b)\). For a given target there are at most b incoming sites with just one successor, since each requires a true Z incidence and two using the same label would form a square with the target in X. At equal distances there is at most one site with both targets as successors, by square exclusion in X. For unequal distances, among the incoming sites of the nearer target with further successors each has an ordinary descendant incident to the farther target. Their descendant subtrees are disjoint by the common level of the incoming sites and the absence of ordinary merges. This bounds their count by the already bounded incoming sites at the farther target. Splitting each terminal incidence into a distinct leaf, the resulting tree has at most \(O(1+b)\) branching sites. The two-site run bound now gives \(p_W=O(1+b)\). The two P targets are on opposite sides of i. In a tree through the three contacts with its open part in W and contacts as leaves, the two paths from i have the exact prices. The remaining pair price is strictly smaller than its span, by twice the positive middle leg. We have a nonexact ear whose two ends lie within \(O(1+b)\) of i.

For distinct W of the second kind, with one distinct i each, there are \(O((1+b)^2 k)\) records. Greedily keep a sublist at mutual separation above twice the last radius in i, losing a factor \(O(1+b)\) by distinct integer positions. The resulting nonexact ears have different left ends. There are \(O(1+b)\) possible prices, so the short change theorem proves the bound.

## 5. There are many useful components

Count an internal position as served if it has a direct edge to Z or the first alternative of §4 at one of its incident W. Choose one such arm, of price one or two, per served position. These choices are disjoint off Z and meet P only at their own starts.

Partition the internal positions into disjoint blocks of five consecutive positions, with a final remainder. In any fully served block choose two arm starts as follows. With a mixture use adjacent positions of different prices. With just ones use distance two, and with just twos use distance four. The arms and P between them cost four or eight. They cannot end at the same label by dyadic exclusion. For any one pair of different Z labels and common cost there is at most one such block, again by doubling since the open supports are disjoint. Thus there are at least \(p/5-O(1+b^2)\) unserved positions.

Drop X-low sites and those with a chord or an incidence to a label of \(S-V(P)\). The last two costs are \(O(k)\), by the one-price change count for chords in either orientation and by the distinct prices \(i+1\) to the other labels. Every remaining position has an extra incidence to some component W. Use these for the assignment of §2 and retain one assigned i at each W. After (2), and the losses in §4, the number of different W left whose assigned i has a useful price is at least
\[
                 p/20-O\big(z+(1+b)^2(k+\ln(2n))\big).         \tag{4}
\]
Here an assignment with no useful price of the first kind in §4 would have made its site served. The omitted original low sites and failed folds were charged by number of components **after** the tree count.

## 6. Descent in physical order

Put \(M=1+\ln(2n)\). By (3)–(4), either
\[
                      p\le C_0\big(z+(1+b)^2 k M\big),         \tag{5}
\]
or one of the surviving W satisfies
\[
             |W|\le C_0 |U|/p,\qquad
             \frac{|A_W|}{p_W}\le C_0 M\frac{k}{p} .           \tag{6}
\]
Indeed for sufficiently large absolute \(C_0\), outside (5) there are \(\gtrsim p\) components, and the two summed bounds permit choosing the same W by discarding the largest quarter in each measure.
 Use (6) to restart with W, its active labels \(S_W\), the designated i and the **same Z**. All ordinary sites of W are full in X. In particular the term z in (5) vanishes from that point on.

For an explicit iteration take \(B=C_0 M\ge2\) after increasing \(C_0\), and \(u=\lceil\sqrt{M/\ln(2M)}\rceil+2\). If initially
\[
          p>2C_0 z,\qquad
          p/k>2(1+b)^2 B^{2u+2},
\]
the ratio of current maximum to current count stays above \(2(1+b)^2 B^{u+2}\) for at least u consecutive choices of (6). Indeed each loses a factor at most B, so (5) remains impossible by induction. At each choice the maximum itself exceeds \(C_0B^u\). The open order therefore drops by a factor greater than \(B^u\) each time. Since \(B^{u^2}>n\) on increasing \(C_0\) if needed, this is impossible. This proves (1).

For use with [the fixed-pair metric bound](shared_cell_diameter.md#1-a-fixed-pair-without-moving-an-endpoint), the diameter input is still needed there for gaps. The near-linear count (1) only needs the original degree-loss and exterior-label assumptions on U. In particular when \(|S|=2\), \(b=n^{o(1)}\), \(z=o(p)\), the count loses no power even if that diameter grows polynomially.

[Checks](shared_cell_count_check.py) and [receipt](shared_cell_count_check.txt) test the exact-leg restriction, the tree alternatives, and the arithmetic of the projection and descent.

## 7. An overlap charge without any metric hypothesis

In the [incidence setting](shared_cell_portals.md#3-the-incidence-graph-for-overlapping-closed-cells), take simple circuits with large turns at specified true label pairs. Suppose every such large turn has \(p_i\ge n^a\) at fixed \(a>0\), \(b_i=n^{o(1)}\) omitted labels, \(z_i=o(p_i)\) original lows in the open region and every open site on a proper passage between its two specified labels. Assume also the [bounded private input for a unit at that same pair](shared_cell_compact.md#2-a-unit-on-the-same-actual-pair). Let d denote minima, including the minima paid on any other turns. Without any bound on contact diameters, one may set aside \(n^{o(1)}\) large turns per circuit so that
\[
                  (1-3\xi)\sum_{\rm retained}p_i
                        \le 2\sum_{\rm all}d_i+n^{o(1)}         \tag{7}
\]
for any fixed \(0<\xi<1/4\).

In fact (1) gives \(|A_i|-1\ge c p_i\) at some common \(0<c\le1/2\), \(1/c=n^{o(1)}\). The largest gap on this individual list is at most \((1-c)p_i\) since each other gap is at least one. The unit comes from marking all omitted labels and the ends as in the cited private input. Use bands of maximum prices of ratio \(1+c/2\), as in [the port calculation](port_depth.md#2-a-circuit-estimate-across-all-price-scales). In each band the largest of the gaps is smaller than the smallest of the maxima. The [finite price overlap lemma](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) applies to any band with \(O_\xi(c^{-2})\) or more members, with threshold chosen sufficiently large. The number of bands is \(O(c^{-1}\ln(2n))\). Thus the total set-aside count and rounding costs are subpower.

Add the resulting integer intervals when nonempty. A band where the displayed trimmed interval in that lemma is empty can simply use its minima. Indeed for its sums \(d',p'\), emptiness implies \(d'>(1-2\xi)p'-1\). Hence even the singleton at \(d'\) has upper endpoint minus twice lower at least \((1-3\xi)p'-2d'-1\). In a nonempty band that signed amount is at least \((1-3\xi)p'-2d'-3\) by rounding. The simple circuit permits all these choices independently. The remaining terms can be fixed at their minima. Dyadic exclusion applied to the resulting **single** integer interval proves (7).

In particular, if all turns qualify and \(\max d_i\le c_0\min p_i\) at some fixed \(c_0<1/2\) on every circuit, its length is subpower. Choose \(\xi\) with \(1-3\xi>2c_0\) to get the bound directly. Thus [the separator conclusion](shared_cell_compact.md#4-a-separator-paying-no-repeated-incidences) holds with this price comparison in place of the contact diameter premise.

For another concrete sufficient guard, assume the cycle space of X is generated through \(s=n^{o(1)}\). At a specified turn let \(h_z\) be the greatest distance **in the open region alone** between neighbors of each omitted label z. Along a simple path in the cheap label graph from the first to the second label, only omitted labels occur internally. Bypass each of them between its two feet and erase loops. This gives \(d_i\le(2+b_i)(s+\max_z h_z)\), with zero maximum for an empty list. Existence of the cheap graph path follows from [incidence parity](shared_cell_diameter.md#2-what-a-large-value-of-l-requires) since the rest of the circuit connects the indicated labels externally. So when all the other assumptions hold and \(h_z\le n^{a-\epsilon}\) at fixed \(\epsilon>0\), we again get subpower incidence circumference. A remaining growing gap in this test can thus require distances approaching the full exponent a, including scales above a third of that exponent.
