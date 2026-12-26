# A block test for residues three and four from a fixed root

This is a finite graph lemma. The proof uses the standard rooted SPQR decomposition and [the band and interior weight lemmas](clean_strands.md#decomposition-and-clean-pieces). It does not assume an order comparison.

Let B be a simple 2-connected graph without cycles of length four or eight. Fix distinct u,t and let p be the maximum simple u,t length. Give some sites other than u one of the marks D,W, with at most one mark per site. Require t marked D, **even if it has degree above two**, and every bivalent other than u marked. Suppose

* no two D sites are the ends of a simple path of length two or six,
* no W sites are adjacent, and no vertex has three W neighbors,
* a D site has at most one W neighbor.

**Lemma.** Fix \(f=3\) or \(f=4\). There is a D site v such that two simple u,v paths of length at most \(10p\) have different lengths modulo f. There is no assertion of a small absolute difference in this lemma.

Assume the contrary. We call an off-u site forced if we exhibit these two prices to it. Any forced bivalent has to be W. All u,t prices are congruent modulo f. The circumference is at most \(2p\), using two disjoint links from u,t to a longest cycle and its longer arc.

## Taking the innermost piece

Root the reduced SPQR decomposition at an additional edge ut, using a parallel root edge if needed, opening each node at its parent edge. Take a deepest nonseries node. There is one since B is not a path. Its expansion K with terminals a,b has the following properties.

1. It is either a parallel bundle of at least two paths, or a simple 3-connected R minus a virtual edge ab with every other edge replaced by a path. Call those paths strands. Their interior sites are bivalent in B. The virtual edge is never a physical step.
2. The only contacts of K with its exterior are its terminals. Neither u nor t lies in its interior. For a suitable naming, disjoint tails from u to a and t to b allow **every** simple a,b traversal through K. In particular all those traversals have one residue and length at most p. Every prefix of one of the extended traversals has length at most p.

Indeed S nodes open to series paths, so all remaining children here are paths. The lifting uses a circuit through the parent and selected edge at each higher node, with other expansions fixed, and then opens the parent. In a parallel bundle the construction gives common tails for all branches.

For any comparison below using two a,b traversals with a common suffix from v, their two a,v prefix lengths agree modulo f. If one enters v along a strand and the other avoids that strand, the site at distance i back on the strand is forced whenever \(2i\ne0\bmod f\). Take the first prefix shortened by i and the other extended backward by i, with the fixed initial tail from u. The extending path misses the strand's open interior. These lengths are at most \(p+i\).

## Modulo three

On a physical cycle of n edges with fixed access from u to one point, meeting the cycle only there, look at positions along the cycle from that point. For n odd the two consecutive positions \((n-1)/2,(n+1)/2\) have arc differences one. For n even, necessarily \(n\ge6\), the positions \(n/2-2,n/2-1\) have differences four and two. All are nonzero modulo three.

In a parallel bundle compare two strand lengths \(l\ge h\). If unequal they differ by at least three. The two positions on their cycle starting at a along the longer strand are both interior to it. For even n and unequal lengths note \(l-h\ge6\). For equal lengths the assertion holds since \(l=h\ge3\) by simplicity and square exclusion. Thus two adjacent bivalents are forced by the fixed u,a access, impossible. All costs are at most \(p+2p\).

In R take a peripheral cycle through a avoiding b. Indeed \(R-b\) is 2-connected. Decompose a cycle through a there into peripheral cycles avoiding b as in [the peripheral proof](fixed_two_spare_step.md#reduction-to-a-peripheral-cycle), keeping one containing an edge at a. Expand it and take the same two positions. Each that is an original vertex can reach b through the connected complement since the cycle is induced and the minimum degree of R is at least three. This complement connection does not need ab. Using the two arcs and this same continuation contradicts congruence of the a,b traversals. Thus both are bivalent interior sites, forced by the arcs as before. This is again impossible.

## Modulo four and a comparison at a strand end

In a triple of consecutive bivalent interiors of a strand, two W endpoints are excluded by the last rule or adjacency, two D endpoints by distance two. Thus the only possibilities are W,D,D or D,D,W. Four consecutive interiors would have to be W,D,D,W. In particular five are impossible. This bounds all strand lengths by five.

In a parallel bundle compare two strands using their common suffix at b. Every site at odd distance from b on either strand is forced. This excludes lengths four and five, since two of three consecutive sites would be W, already impossible by the marking rules. For length five use just the last three interior sites. Hence lengths are at most three, and by congruence all are the same. One and two are impossible by simplicity and square exclusion. On a length-three strand the last interior site is W, so the first must be D. Two such first sites are at distance two, impossible.

In R every strand admits the prefix comparison at **some** end. For an edge cd with both ends internal take an a,b path T through d in \(R-c\) by 2-connectivity. It does not use ab. In \(R-d\) take a two-fan from c to distinct sites of \(T-d\), stopping at first hits. This fan cannot use ab either.

* If a hit precedes d on T, use that hit to go via c and cd to d instead of staying on T. Both traversals have the same suffix from d.
* Otherwise call the hits j,k in order after d. Go to d on T, then either directly to c on dc or along T to j and up to c by the fan. Continue by the other fan path to k and then to b. Here the prefix comparison is at c.

For an edge ac use \(R-a\) to take a two-fan from c to b and to a second non-b neighbor of a. Such a neighbor exists by minimum degree. This gives the comparison at c, with the path to b as common suffix. For an edge cb use a traversal ending by that edge and one avoiding it. They exist since \(R-b\) is connected and b has another neighbor besides a,c. In all these assertions expand strands only after choosing the logical paths.

Thus distances one and three back from the indicated end force W at interior sites. Lengths four and five are excluded by the same triple test as in a parallel bundle. Every length-two strand has a W interior. A length-three strand has W near the comparison end and D near the other. In particular an a arm of length three has D next to a, and a b arm of length three has D **two steps from b**.

## Bands of the rigid piece

Use [the band decomposition](clean_strands.md#decomposition-and-clean-pieces) with modulus four. The proper three-edge cuts through ab split the interior vertices into an ordered sequence of connected bands, each of size at least two. At a band, contracting the two exterior shores gives a simple 3-connected graph with local root edge. At the two ends keep the corresponding actual terminal a or b. A contracted terminal has just two edges besides the local root edge. Consecutive bands are joined by two edges with distinct endpoints on each side. We call this pair a seam. These are the only links between bands. Each edge internal to a band has \(2w=0\bmod4\) for its strand length w, by [the interior weight argument](interior_weights.md). Indeed the exterior portions of any local traversal can be fixed for each incident edge, giving one residue for all local traversals.

Hence **all internal lengths are two**. Every such link supplies a W neighbor at each end, so the connected graph within a band has maximum degree two. It is a path or a cycle. For a cycle of k vertices, k must be even. Use two different vertices for an arrival and departure, following a chosen arm on either side. Such a choice exists by minimum degree at the terminals and simplicity. The two internal arcs have weights \(2j,2(k-j)\), which must agree modulo four. Thus \(k\ge6\), since four gives a physical eight-cycle.

For either shape, give the band its ordinary two colors. On one side, any two arms to vertices of the same color must have equal **effective prices** modulo four, and to different colors must differ by two. Here an arm includes a fixed exterior route to its actual terminal, cost zero outside a real end arm. To see the rule, continue to the same fixed opposite arm in both traversals. The prices inside the band have residue zero or two according to endpoint colors, including zero for a trivial internal turn. At an actual terminal, lengths are one to three, so equal residues give equal lengths, and difference two gives one and three.

At each vertex with two internal neighbors a further W neighbor is forbidden. Thus any a arm there must have length one. Any b arm there must have length one or three. Two arms of length three at a are impossible because of two D's with common neighbor a. At b, at most two arms have length three since they supply W neighbors. Moreover two length-three b arms to sites two **band edges** apart give a forbidden D,D path of length six, using four physical edges between the sites and one at either end.

### One band

If the band is a cycle, all a arms are bare and go to one color. Every vertex of the other color needs an arm to b by minimum degree three in R. These arms all have one length, necessarily one since there are at least three of them. Choose two a arms and follow each by the next band edge in the same cyclic direction and then a b arm. The paths have length four and are disjoint except at their ends, giving an eight-cycle.

For a path on k vertices, each end has arms to both terminals by simplicity and degree. If k is even, the two end arms to a have lengths one and three, as do those to b. The four arms alone form an eight-cycle. If k is odd, let A and B' be the common end-arm lengths on the two respective sides. We have \(A\in\{1,2\}\), \(B'\in\{1,2,3\}\), and the cycle of length \(2(A+B')\) leaves just three possibilities.

* \(A=1,B'=2\). The second site has no allowable arm, since an a arm would have length three at a site with two internal neighbors, and a b arm would need length zero modulo four.
* \(A=2,B'=1\) or \(A=2,B'=3\). At \(k=3\) the path and the a arms give eight. For \(k\ge5\), interior sites have no a arm since they would need length two or zero modulo four. For \(B'=1\) the second and fourth sites need length-three b arms. For \(B'=3\) the first and third have such arms. Both cases violate the length-six D,D test.

### Several bands

The first band is a two-site path. For a cycle, all but the two seam sites need a arms, bare and of the same color, impossible for \(k\ge6\). In a path the two ends exhaust the seam and each meets a. Every internal site therefore needs a bare a arm. Two consecutive such sites are impossible. Three vertices in the path would require two end arms of length three at a, also impossible. Thus the first band consists of two sites joined by a strand of length two, with lengths one and three to a.

An intermediate band is also a two-site path. It has only four outside incidences in R. A cycle would need at least six. For a path the two ends already need all four.

If \(b=t\), a length-three b arm is impossible, since t is D and another D would be two steps away. In the last band adjacent vertices therefore cannot both have b arms. A cycle requires b arms at all but at most two vertices, impossible. In a path the seam enters at the ends, both of which also need b arms. Every internal vertex needs one too, again impossible.

Suppose \(b\ne t\). We claim that neither link of the first seam can have length three. Write its two edges as \(cd,c'd'\), with \(c,c'\) in the first band. The following two c,d paths have the same price modulo four.

* The strand cd.
* The first band's strand from c to \(c'\), the other seam link, and a path within the second band from \(d'\) to d.

For this equality we require the within-band path and the route from d to b to be disjoint except at d. If the second band is a path then d and \(d'\) are its ends, each with an outgoing arm, so take that arm at d directly. For a cycle it is the final band. Use a b arm at d if available, otherwise choose a b neighbor different from \(d'\) and follow one direction from d to it without visiting \(d'\), using the opposite arc towards \(d'\) for the other path. Thus the disjoint choice is always possible. The congruence follows by using the same a,c arm and the same chosen suffix to b.

The forward comparison at d forces the site one step before d on a nonbare cd. We also have **reverse** access at b, independent of K. Indeed K has interior vertices, and if \(b\ne t\) there is an exterior vertex (t). Its component off K sees both a and b by 2-connectivity of B. An exterior a,b path costs at most \(2p\) since it closes by a path through K. Append it to the original u,a tail and erase loops. This gives a simple u,b approach missing the open K, of cost at most \(3p\). It can use a. From b take the reverse of the chosen suffix to d and compare the two c,d choices in reverse. Neither visits a. Their lengths are congruent, so the site one step before c on a nonbare cd is also forced. All lengths here are at most \(3p+p+1\) since each route from b to c was part of an a,b traversal. Thus length three would give adjacent W's.

The two seam lengths now lie in \(\{1,2\}\). In the second band the two arrival prices including the arms from a differ modulo four by two plus the difference of these lengths. By the color rule this is even, so the lengths agree, and the arrival sites are of opposite colors.

If the second band is a path, it has even order. Order at least four would require it to be the last, with every vertex adjacent to b in the skeleton. The alternating one and three would give two length-three b arms at separation two, impossible. Thus the second band also has two sites. Two unit seam links give eight by using both first end arms and the second band's internal strand. Two length-two seam links give eight with both internal strands.

If the second band is a cycle, it is the last. At least \(k/2-1\) sites of each color have b arms. Their lengths must be one on one color and three on the other, by the color rule. Since there can be at most two threes, \(k=6\). Two length-three arms to sites of that color are two band edges apart in this six-cycle. This is again impossible.

This exhausts all bands and proves the lemma. The reverse access was used only on the first seam and not on a bare a arm. The proof uses a simple length-two or length-six D,D path as a prohibition regardless of whether there is a shorter one.

## Independent small-order check

[The generator](check_residue_block.py) checks the lemma through order 14, without using the decomposition or band restrictions. Start at every allowable cycle and append open ears and missing edges within the order bound. This covers every 2-connected graph of interest by the ear decomposition, since subgraphs cannot introduce a forbidden length. A cycle newly using an ear is exactly that ear with an old path. The check additionally excludes no powers above eight at these orders. Only identical adjacency lists after relabeling need be kept once. For each u,t with congruent prices enumerate all relevant markings on bivalents, keeping t marked D regardless of its degree. Other marks at higher-degree sites can be omitted since only prohibitions refer to them.

Run with assertions on using `python -B check_residue_block.py`. The columns after order and graph count give the number of ordered pairs with congruent terminal lengths and the number of candidate assignments, first for three, then for four. [Receipt](check_residue_block.txt) with 6,387 graphs across the orders checked and no surviving marking. The written proof does not use this enumeration. Neither the SPQR inputs nor the proof of the lemma are formalized here.
