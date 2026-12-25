# How many prices through one specified edge?

**Weighted rooted count.** Let J be a finite simple 3-connected graph on at least four vertices. Designate an edge st and put \(G=J-st\). Give the edges of G arbitrary real prices in \([1,W]\). Let k be the number of distinct lengths of simple s,t paths in G, b their maximum. Then
\[
                       b\le C(W+1)^2(k+1)^{10}.
\]
Thus the circumference in this metric (on assigning the root at most W) is \(O((W+1)^2(k+1)^{10})\) as well. The polynomial is meant for use at variable scales. There is no upper bound on degrees, girth assumption, dyadic hypothesis, minimality test or enumeration. This differs from [counting all cycle lengths](weighted_circumference_count.md). A long list of unspecified cycles need not a priori supply even two different lengths through st.

## Sectors of a path

Put P equal to a longest simple s,t path in G, numbering its sites by price from s. Write S for the set of savings from b over all s,t paths. It has size k and contains zero. A bridge is a chord of P in G, or a connected component off P in G with all its edges into P. Its feet are the sites on P it meets. A nonchord bridge has at least three feet by 3-connectivity. There is a site of P left after deleting two feet, since G has an s,t path of at least two edges. Every simple ear in a bridge with ends \(x<y\) and interior off P has price \(p\le y-x\) and saving \(\delta=y-x-p\in S\). We use two elementary rules.

1. Each nonchord bridge has at most \(k+1\) feet. Take a tree with all its feet leaves, by using one incident edge per foot. For any three feet \(x<y<z\), the saving from x to z along this tree exceeds the sum of the savings for x,y and y,z by twice the positive arm at y in their tripod. Thus fixing the first foot gives strictly increasing savings. Also three feet cannot have all three tree savings zero.
2. For ears in different bridges at \(a<c<b'<d\) using the pairs \(a,b'\) and \(c,d\), there is a saving
\[
                  \delta_{ab'}+\delta_{cd}-2(b'-c)\in S.       \tag{1}
\]
Go from a to \(b'\) by the first ear, back to c on P, then on the second ear to d. This route is simple because the two ear interiors are private. It cannot be used when a required endpoint coincides with another.

Stab the closed intervals of all positive savings by \(O((k+1)^2)\) sites of P. Indeed from r disjoint intervals one can keep at least \(r/(k+1)\) witnessed by distinct bridges, then vary them independently to get at least one more price than the retained count. Greedy stabbing at the earliest right endpoint suffices. Use each stab as a singleton sector, with the intervening open runs as other sectors. Let h be the number, so \(h=O((k+1)^2)\). Every ear with both ends in one sector has zero saving. There are at most two feet of any bridge in a sector by rule 1.

## Three or more sectors

For each fixed triple of ordered sectors, count the distinct feet in one named sector of bridges meeting all three, taking one foot from each of the other two as well. First take at most one choice per bridge, at loss at most two on the count. The retained named feet are distinct. The count is \(O(k^2+1)\).

Indeed if counting the first sector, fix the record with earliest first foot a, and its ear to the middle foot \(b'\). Use for every later first foot c the ear from c to its own third foot d. The inequalities in (1) are strict. The fixed first saving, the second saving and the reversal saving determine c. Reflect for the last sector. For the middle sector use as \(b'\) the latest middle foot with the ear from its own first foot a, and for c each earlier middle foot with the ear to its own third foot d. Again (1) determines c with at most \(k^2\) possibilities, even if either outside foot repeats across many records.

## Only two sectors

Fix a left and a right sector. For each bridge meeting exactly these two take the last left foot x and the first right foot y. The following bound is the main point:
\[
             2(y-x)\in S+S+[0,2W].                            \tag{2}
\]
Here the last summand is a real interval.

For a chord just use twice its price. With two left feet \(l<x\) and one right foot y, take a neighbor t' of y in the bridge. It lies on an l,x ear of that bridge. Indeed after deletion of y the remaining host is 2-connected, and the rest of the bridge has only l and x for contacts. Thus t' has disjoint approaches to them in the bridge, for otherwise one deletion would separate it from the surviving feet. All these approaches end at first hits and use no P-edge. The l,x ear is neutral. From t' split it in the two directions and append the edge to y separately. The resulting l,y and x,y prices sum to \(x-l+2w(t'y)\). Their two savings give (2). The case with one left and two right feet follows by reflection.

Suppose now the feet are \(l<x<y<r\). Work just in the bridge, with feet as endpoints only. Take all vertices of l,x ears as one set I and those of y,r ears as another set K.

* If these sets intersect, choose two such ears meeting at a site. Keep one path and replace on the second the section from its first to its last common site by the corresponding section of the first. The union is then a tree with four named leaves, with left and right paths sharing a possibly trivial segment. These paths are neutral. Some matching of the two left sites to the two right ones has sum of tree prices exactly \((x-l)+(r-y)\). Indeed if the common segment is nontrivial, choose both paths in the matching to traverse it. It is then counted twice, as it was in the original sum. At one common vertex either matching works. Subtract the prices from the two spans to get (2) with last summand zero.
* If I and K are disjoint, they have a joining edge. Here are details. In the connected graph made from the interior of the bridge and only the l and x contacts, I is the chain of blocks from l to x, bridges included. This follows from the block tree and the two disjoint links to the ports within any nonbridge block. Thus every remaining component of the interior outside I attaches to I only once. The same holds at K. Take a shortest connection **inside the connected off-P component** between \(I-P\) and \(K-P\), both nonempty. Its ends are internal to their respective ears and its interior misses both sets. If it has an internal vertex, deleting the two ends isolates that vertex from both sets, by the attachment assertions. No other route to P exists. This contradicts 3-connectivity of J. The joining edge therefore exists. Choose an ear of each pair through its end of that edge. Their union with the edge is a tree. The two matching prices now sum to \((x-l)+(r-y)\) plus twice the edge price. This proves (2).

Consequently the possible gaps \(y-x\) lie in \(O((W+1)k^2)\) intervals of length less than one. In each such interval the distinct inner pairs increase strictly in both coordinates because successive P sites cost at least one. Use (1) with the first pair fixed and each later pair in turn. There are at most \(k^2+1\) pairs there. This argument uses just one bridge per distinct pair.

At one fixed inner pair x,y there are at most \(k^2+1\) distinct extra left feet. Fix the least such foot l with its neutral ear to x. Each other extra foot c has an ear to y in another bridge, since at most two left feet occurred in any one bridge. Now \(l<c<x<y\), so (1) determines c from the latter saving and the reversal saving. Reflect to count extra right feet. Thus per sector pair the total number of distinct feet is \(O((W+1)(k+1)^6)\), regardless of bridge multiplicities.

## Closing the count

Expose all intersector feet, stabs and the two terminals. The total exposed count is
\[
 O\big(h^3(k+1)^2+h^2(W+1)(k+1)^6+2\big)
                       =O((W+1)(k+1)^{10}).
\]
Between consecutive exposed sites every internal site must meet a neutral chord in its own sector. Indeed its two P incidences are insufficient, and a nonchord bridge has at least three feet. No neutral chords strictly interleave by (1). No such chord can have both ends strictly within the run. Otherwise take an innermost one. Some site of P lies strictly between its ends by simplicity, and its required chord cannot cross the first or lie in a smaller subinterval. This is impossible. Hence each internal site of the run lies at price distance at most W from an exposing end, since its neutral chord costs at most W. The run including the end edges has price at most \(3W\), since a jump between those two neighborhoods uses one edge at most W. Summation gives the stated bound.

For any cycle in J avoiding st, link s,t disjointly to two different sites of the cycle, allowing trivial links and stopping at first hits. This is possible in G by 2-connectivity of J after deletion of an edge from a 3-connected graph. The longer arc gives \(b\ge w(C)/2\). A cycle using st costs at most \(b+W\). This proves the circumference assertion.

The edge-root condition matters. To apply the estimate inside a physical terminal slot one needs a genuine rigid skeleton or another source of the two- and three-contact facts. If every virtual link has some representative physical path of length at most W and different link interiors are private, choose one representative per link. Each logical passage through the opened skeleton gives a simple physical path of the same price. Thus k for that choice is at most the number of physical traversal lengths with fixed outside links. There is no automatic bound on prices of virtual links.
