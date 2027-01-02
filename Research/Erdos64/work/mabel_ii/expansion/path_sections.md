# Pricing a long path by disjoint sections of the two-cut tree

2 January 2027 UTC. The first lemma is graph theoretic. Its use is for a path much longer than the circumference. At a two-vertex interface, the path may have visited both vertices on the side we want to discard. We choose the outer endpoints **before** taking the new section and pay for a short strip on either side of it. This keeps both terminals and the simultaneous substitutions honest.

## 1. A decomposition of a specified path

Let G be a finite connected simple graph. Put \(c=\max(3,\operatorname{circ}G)\), taking the circumference of a forest to be zero. For different s,t choose a simple s,t path P of length p. There is a linear list of panels, each with a vertex bag and a set of actual edges with endpoints in the bag, with the following properties.

* The edge sets partition the edges of G. The bags containing any one site occur consecutively. Each split between panels has a boundary S of one or two sites in both sides and no other shared site. Each whole side is connected.
* Along P the panel numbers of the edges are nondecreasing. At most \(3c\) consecutive edges have the same panel number. At a split write r for the number of P edges on the first side. The transition site \(P_r\) is in S. The first and last P visits to S are each within c steps of r.
* At two splits with transitions more than \(2c\) apart the boundary sets are disjoint. All the panels strictly after the earlier split up to and including the last panel before the later split form a connected graph.

Use the block chain of G between the terminals. Use one panel for a bridge. In each nonbridge block take [the elementary tree of two-terminal pieces](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces), keeping original edge occurrences and treating all new edges as paired markers. These splitting statements are purely topological. Keep a shortest tree path between nodes containing the entrance and exit of the block. Assign every original edge on branches off that tree path to its point of attachment on the path. Thus one tree node with all those branches gives one panel, omitting the markers continuing along the tree path. Concatenate in block order. Assign each component attached off the block chain, with its attachment edges, to any panel containing its joint. It cannot supply a P edge.

The edge partition and consecutive-site property follow from the tree construction. Across a tree edge the two exterior contacts form the common pair. On either side each site can reach one of the pair, and the pair is joined on that side. Indeed restoring that side alone with its one artificial edge is 2-connected by reversing all splits there. On deleting the artificial edge its ends are still connected, including for a dipole. Across a block boundary use its joint. This proves the first bullet, including the occurrence of every prescribed boundary site in the assigned panels on both sides.

The shortest tree path ensures the two block terminals are on opposite sides of **every** selected tree edge and neither is in its pair. Hence the path has to change sides at that pair an odd number of times, at most twice by simplicity. Thus it changes exactly once. At a joint the change is also unique. This proves monotonicity. When both boundary sites occur on P, the portion between them stays on one side of the split and closes to a simple cycle with a connection on the other side. Its length is at most c.

Inside one panel the P portion projects to a simple path in the corresponding skeleton. Indeed its ends are skeleton sites and all the intervening excursions use full distinct links with their true endpoints. Give each of these links its actual passage length as weight, the other links weight zero. Every simple skeleton circuit has weight at most c by lifting those passages, choosing arbitrary real realizations on unused links, including the complete exterior for any continuing edge. A parallel pair cannot use the same physical edge twice since the occurrences are private. Thus [the ten-cycle path cover](width_cycle.md#2-a-genuine-simple-skeleton) bounds the weight of the path in a simple 3-connected skeleton by \(5c/2\), by summing the ten upper bounds and paying every path edge at least four times. For a triangle or dipole the path belongs to a single circuit. This gives the second bullet. Always retain the skeleton sites in a panel's bag, even if they meet no actual edge in that particular panel. For instance two continuing virtual edges of a triangle may share a vertex incident with neither end of the remaining edge. No vertex isolated in a whole middle strip can occur when its two boundaries are disjoint, since all such sites have incidences in G and both sides at each split are connected. A panel with no P edge causes no change in r and does not require the use of a fictitious crossing.

For the last bullet let the transitions be \(P_i,P_j\) in that order. Write X,Y for the two boundaries and H for the middle panels. If X and Y share v, the part \(P[i,j]\) costs at most \(2c\). If the same pair occurs twice and the part is nontrivial, its ends are precisely that pair and we can close by the earlier exterior alone. For any other nontrivial part with v on it, close the two portions on either side of v by a path in the earlier exterior and one in the later exterior respectively, omitting trivial portions. Each such closure is simple since that exterior has at most two boundary vertices and the indicated portion connects them. If v is absent from the part, join \(P_i\) to v by the earlier exterior and v to \(P_j\) by the later one. These paths have only v in common, by the consecutive-site property and \(X\cap Y=\{v\}\) in this case, and close the whole part.

Once \(j-i>2c\), X and Y are therefore disjoint. Each component of H has to meet both boundaries. Indeed H together with the earlier exterior is connected, as is H together with the later exterior. If there are two components, each uses one site of each pair and the P portion in H lies in just one of them. It can close by paths across the two exteriors and through the second component, a simple cycle longer than c. This proves connectivity.

## 2. A long section with free interfaces

Take P longest between its ends. Choose two splits with
\[
                                    j-i>30c .
\]
Let x be the **first** visit to X, y the **last** to Y in P order. Write \(d_P(x,y)\) for their P separation. Then
\[
           j-i\le d_P(x,y)\le j-i+2c.
\]
One may replace the entire x,y span by any simple x,y path in H. Its only intersections with the preserved exterior are its ends. Indeed the earlier exterior meets H only on X, the later one only on Y. The fixed portions of P before x and after y have not met any of the corresponding boundary sites. Thus the maximum M in H is at most \(d_P(x,y)\). Importantly the original x,y span need not itself lie in H.

Choose two further splits with respective transitions a,b in
\[
                [i+4c,i+7c],\qquad [j-7c,j-4c].
\]
These exist by the \(3c\) bound on the jump of transition index. All four boundaries are pairwise disjoint. The left strip of panels between i and a is connected by §1. In it take a path from x to its first hit on \(P[a,b]\), which exists since \(P_a\) belongs to that strip. Its hit can only be on the a-boundary, hence within c steps of a. From y do the same in the right strip between b and j. The bags of the two strips are disjoint by consecutive appearances and the two disjoint inner boundaries. Their two initial paths and the intervening P portion form one simple x,y path in H. Consequently
\[
                        \boxed{j-i-16c\le M\le j-i+2c.}         \tag{1}
\]
This use of the two strips removes any need to reconnect a specified pairing after the long middle part has been fixed.

For sections separated in transition coordinates by more than \(2c\), their whole H graphs are disjoint by the disjoint-boundary property. The replaced P spans are also disjoint. Any one choice per section can be installed **simultaneously**. A site inside H missing any incidence of the original graph belongs to its two boundaries, a total of at most four sites. This includes every large-degree site with lost edges, independently of the number of edges lost there.

## 3. A fixed long prefix and the cheapest suffix

For any two boundaries X,Y as in §2 a path between the members of X in H costs at most c. In fact such a path exists by connectivity and closes with the earlier exterior. Use the trivial connection at a singleton. The same is true at Y. Hence for **any** \(x\in X,y\in Y\) one has
\[
                             d_H(x,y)\le j-i+2c.                \tag{2}
\]
Connect to \(P_i\), use the P portion, connect from \(P_j\), and erase loops in the resulting walk.

Take a shortest s,t path Q, of length d. The transition rule of §1 holds on Q in the **same** panel list. Write \(r_i\) for its transition coordinate at the split with P transition i. If several splits have the same i, fix the indicated one. The first hit of X on Q precedes the last hit of Y, since X separates s from Y. Replacing between them using (2) gives
\[
                  0\le r_j-r_i\le j-i+2c .                     \tag{3}
\]
Here the Q transitions themselves are in order, and the replaced part includes both. We will only move a **single** interface from P to Q. We do not require that the last Q hit of each boundary precede the first Q hit of the next.

In particular keep P through its first hit of X, take a shortest connection inside H to the last Q hit of Y and finish along Q. This is one simple s,t path. The fixed outer portions have no site in common by the disjoint boundaries, and meet the chosen connection at just their named ends by their first and last hit rules. Its length b satisfies
\[
                       i+d-r_j-2c\le b\le j+d-r_j+2c.            \tag{4}
\]
All sections from §2 whose right transition precedes i by more than \(2c\) can still be used independently at their **original** two ends on P. The new connection and the Q suffix are outside every such section by the panel order and disjoint boundaries.

## 4. Consecutive prices from a short list of dense sets

Here are the only arithmetic inputs needed below. Suppose \(A_i\) are finite nonempty integer sets, each of diameter through \(2T\) and excess \(|A_i|-1\ge aT\) for some fixed \(0<a\le1\). Translate minima to zero. Put \(G_*=\lceil 2/a\rceil\). Suppose one of the sets contains \(G_*+1\) consecutive integers. If \(W=\sum\max A_i\), then at some \(K=K(a)\)
\[
                  [KT,W-KT]_{\mathbb Z}\subseteq\sum A_i.       \tag{5}
\]
Reserve that one set, at a loss of at most \(2T\). Every remaining difference gcd h is at most \(G_*\) by counting multiples in the diameter. Group the sets with the same h. In each nonempty group divide by h. The sets have gcd one, summed width w, summed excess k and maximum individual diameter \(H\le2T/h\). Since \(w/k\le 2/(ah)\), [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) fills all integers between endpoint losses \(12Hw/k\) in this normalized sum. On multiplying back, even after rounding, one obtains a progression of difference h with losses at most \(50T/a\) at either end, or total group width at most \(100T/a\) when the rounded interval is empty. Freeze the latter group at zero. Add the other progressions to the reserved interval consecutively. Each addition preserves full coverage between the attained ends since the step does not exceed the current width plus one. For example \(K=3+101G_*/a\) suffices.

For actual prices use the following local inputs on any connected true section below the numerical one-defect order N.

* At terminal maximum M with z low sites, [linear cardinality](../../astra63/linear_terminal_unbounded.md#1-statement) gives excess at least \(M/F-z-1\) for a fixed \(F\ge1\).
* For each fixed j and \(M\ge C_j(1+z)\), increasing the constant enough, one has an interval of j steps. Indeed keep the through core at the two ends. Every omitted component attaches at a single joint. One such component per newly low site must contain an old low off that joint by the strict one-defect test, pruning a leaf joint if necessary. Thus this core has at most \(2z\) low sites. Use [the bounded private lemma](finite_private.md#1-local-lemma) **with this physical core as the host**, marking its low sites and the two ends. A path witnessing an edge in the private open part traverses the whole part between its two different contacts. The j independent changes there give the interval, which may occur anywhere in the menu.

Both tests are on actual connected graphs. The absolute coefficients include the indicated earlier finite and mathematical inputs. This route uses no gap extrapolation from Pass 804.

## 5. The full interval theorem

Let G be connected simple dyadic-free of order at most \(2N\), with s,t any two different sites, and define \(c,d,p\) as above. Let J be a list of at most j exceptional sites, j fixed. Suppose that in the sections H of §2 **missing J** at most z sites outside the four boundary sites are low in G. It suffices to have this condition for the particular disjoint sections selected below. It is automatic with \(j=0\) when G itself has at most z low sites.

With the inputs of §4 there is an absolute \(C_j'\) for each fixed j such that the actual s,t menu contains
\[
       \boxed{\ [d+C_j'(c+z+1),\ p-C_j'(c+z+1)]_{\mathbb Z}.\ }   \tag{6}
\]
There is no hypothesis on maximum degree or on the ratio of the physical order to p. The graph need not be 2-connected.

Take \(a=1/(4F)\), use \(G_*,K\) of §4 and take \(T=\lceil A(c+z+1)\rceil\) for a sufficiently large fixed A, for example \(10^4(F+C_{G_*}+1)\). For an integer target r strictly between \(3c\) and \(p-3c\) take a split with transition in \([r,r+3c]\), available by §1. Let L be largest with \((2L+3)T\le p\). For \(i=1,\ldots,L\) take a section using splits with targets \(2iT,(2i+1)T\). If L is too small the assertion is empty after increasing \(C_j'\).

These sections are disjoint, even at their boundary sites. Keep each original P span as an option. Disregard sections meeting J or of order at least N, retaining just the original P there. At most \(j+2\) are disregarded since the total physical order is through \(2N\). On every other section the low count in H is at most \(z+4\). Use the x,y from §2. Their actual maximum inside H lies in
\[
                              [T-19c,T+5c].
\]
Allowing the unchanged P as well, the highest price is its original span by longestness. The combined menu has diameter through \(2T\), excess at least \(aT\), and contains the required fixed interval, by §4. Only the graph H with its genuine edges was used in those two inputs. Even if the old span uses a different part of G, the unchanged option works independently of every other section as proved in §2.

For each \(1\le i\le L\), put the single transition of §3 immediately after section i. Use the two splits with targets
\[
                       (2i+1)T+10c,\qquad (2i+1)T+50c .
\]
Write \(b_i\) for the resulting price before any section changes. Use \(b_{L+1}=p\) with all L sections and no transition. We have
\[
 \begin{split}
           |b_{i+1}-b_i|&\le 8T \qquad(1\le i\le L),\\
                       b_i&\le d+(2i+2)T\qquad(i\le L).
 \end{split}                                                      \tag{7}
\]
Indeed (4) gives \(b_i=(2i+1)T+d-r_i'+O(60c)\), where \(r_i'\) is the shortest-path transition at the second of the two splits and the absolute error is at most \(60c\). By (3) this last coordinate increases by at most \(2T+5c\) at successive choices. The last jump is bounded by the remaining P length plus \(2c\), using \(p<(2L+5)T\). These estimates do not even need monotonicity of the \(b_i\).

Every undisregarded section through i is independently usable in the path for \(b_i\). Thus for \(i_0=j+3+\lceil (2K+20)/a\rceil\), if \(L\ge i_0\), at each \(i_0\le i\le L+1\) one has by (5) every integer in
\[
                            [b_i-(K+12)T,b_i-KT].
\]
In fact the total variable width is at least \((\min(i,L)-j-2)aT\), since diameter dominates excess. These intervals overlap by (7), also for the jump to p. This proves (6), for example at
\[
                       C_j'=(2i_0+2K+40)(A+1).
\]
This coefficient covers the short case \(L<i_0\) by emptiness. The uniform constant is expressed in the earlier unevaluated coefficients. A common simple s,t path is built for each claimed price, without asking two different systems of choices to coexist.

In particular if \(p/(c+z+1)\to\infty\) one obtains a central interval between endpoint losses \(O(c+z+1)\) even at prices far below p. If also \(d=O(c)\), as in a 2-connected graph, its signed excess is \(p-O(c+z+1)\). For an application with an arbitrary number of separated low sites see [the terminal-set consequence](path_marks.md).

[The controls](path_sections_check.py) and [receipt](path_sections_check.txt) include intersecting visits to a pair, an independent check of concatenated choices and finite arithmetic bounds.
