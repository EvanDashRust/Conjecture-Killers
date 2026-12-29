# Four high branches at an exact two-defect cut

29 December 2026 UTC. Written reduction and finite linear-algebra check continuing [the switched middle test](switched_high_cut.md). Here M is the **two-defect minimum** and the maximum cut has exactly three monochromatic edges. All degrees are in the crossing graph.

**Result.** At least **five high vertices in each part** are necessary. There is no restriction on the degrees of those high vertices. This does not assert that such a cut exists, or treat the different one-defect or unrestricted minima.

Suppose A has exactly four high branches. By [the large-middle theorem](four_high_two_free.md) every high middle has degree four. There is at least one. Trim all but one, z, to arbitrary triples. Adopt the notation and three physical tests of [the deleted-row calculation](switched_high_cut.md#binary-data-at-a-deleted-row), with \(t=4\). In particular
\[
      P=\phi(U)\subseteq W,\quad C=\ker\phi,\qquad
      k=\dim(W/P)\in\{0,1,2\},\qquad\dim C=2+k.
\]
The map uses all four high-coordinate blocks U. The row labels in W have zero sum at each ordinary cubic branch, and \(s_i\) are the two remaining row labels summed at the four neighbors of z. Set \(\alpha=s_0+s_1+s_2+s_3\in P\). Indeed their four images are either all zero, two of each bit, or all plane elements since any three span affinely. Put z back at any three neighbors. The retained \(s_i\)'s become equal, and the new quotient is \(U/K\), with \(C\subseteq K,\ \dim K=4\). Here \(K/C\) is exactly the subspace of P killed by restoration.

## The four kernel projections

Use the word edge for a two-symbol subset, the bad state in one block's enlarged even alphabet. Every nonzero word in K has at least three edges. Call a class modulo K good if every representative has at least two edges, weak if every representative has at least one. In particular \(\alpha+K\), writing a class of any lift this way, is weak by the final-trim tests. It is the sum of two good labels, the common row and the bivalent sum at the omission.

For a projection of K, the pairs of symbols forming edges in its image form a union of complete graphs on disjoint alphabets, since the sum of two incident edges is a third edge. A complete graph on n symbols spans the even subsets there, of dimension \(n-1\). If the projection has rank r the sum of these dimensions is at most r. Each image occurs \(2^{4-r}\) times. At ranks at most one there are at most eight edge occurrences. The possibilities with at least nine at ranks two, three and four respectively are exactly
\[
\begin{array}{c|c|c}
     r &\text{image}&\text{edge occurrences}\\ \hline
     2&\text{triangle}&12\\
     3&\text{even subsets of four symbols}&12\\
     4&\text{even subsets of five symbols}&10 .
\end{array}
\]
At least 45 occurrences are needed over the four blocks, so only these types can occur and at most one has rank four.

In each rank-two or rank-three case the directions in K giving **nonedges**, including zero, form a plane. The blocks' nonedge sets cannot share a nonzero direction. For the first three planes identify K with \(\mathbb F_2^2\times\mathbb F_2^2\), taking them to the coordinate planes and the diagonal. Indeed the third is the graph of an isomorphism between the first two. The six remaining nonzero points form the graphs, with zero removed, of the two cyclic permutations of the three nonzero symbols of one factor relative to the other. A rank-four projection would need five nonzero directions missing from the first three planes, no two summing to a third, since its five missing nonzero states are the four-subsets of a five-set. The two remaining planes can contribute at most two each. Thus all four projections have rank two or three. A further plane disjoint off zero from the first three must be the graph of an isomorphism with no nonzero fixed point, hence one of the two three-cycles. Conjugating both coordinates together permits fixing either choice.

For the four projections use the plane maps
\[
          a,\quad b,\quad a+b,\quad a+Lb
\]
on \(c=(a,b)\), with L a fixed three-cycle. Identify the three nonzero symbols of each image with the edges of a fixed triangle by a linear bijection \(\tau\). Up to symbol renaming, a projection of rank two is just \(\tau\) of the indicated map. In rank three take that same value and toggle all four inside symbols according to a linear form on c. Its restriction to the nonedge plane is nonzero. Only the **three** possible restrictions matter. Indeed the three complementary edge pairs of the four-symbol set can be put in any order by permuting the triangle. A double transposition fixes one pair individually and swaps the members of each of the other two pairs. These relabelings give all four linear corrections by the two quotient coordinates. Thus taking one extension of each restriction suffices. The resulting search has \(4^4=256\) projection patterns, with no bound on symbols outside the three or four inside ones.

## Finite tests on one pattern

Represent an element \(x\in U\) by four even sets. For each block store the mask of the 16 directions c where \(x+K(c)\) has a nonedge there. Here \(K(c)\) denotes the actual word in U. Triple overlap of the masks is forbidden for a good class, and quadruple overlap for a weak class. The [checker](check_four_switched.cpp) first verifies that **every good element uses at most one outside symbol in each block**. It enumerates each inside set and zero, one or two outside symbols with even total size. Three or more outside symbols yield the all-missing mask. All four masks can be tested independently in the four blocks. No tuple having a block with two or more outside symbols avoids triple overlap. This assertion and the three finite checks below are computational inputs.

Let G be the list of good classes, now using one named outside symbol in each block, with representatives normalized modulo K. For individual good classes this is sufficient by renaming. For sums of two good classes the search tries equal and different names whenever both summands use an outside symbol in the same block. Thus any sum can use zero, one or two outside symbols. We always use the first outside name in the singleton case.

For such a sum w let \(T(w)\) be the set of directions where at least two blocks miss, that is, fewer than three blocks are edges. Changing the representative of w modulo K merely translates \(T(w)\) in the binary four-space. The search finds

* **Affine rank.** For every weak sum w of two good elements, \(T(w)\) has affine dimension at least three.
* **Translation.** For every such w there is no triple of good classes \(x,y,x+y\) whose translates by w are all good.

For the second test one outside name per block suffices throughout. If w uses two outside names, each of \(x,y,x+y\) would need exactly one of the two in that block, impossible by parity. If it uses one, any outside occurrence in those three classes must use that same symbol. When it uses none the three classes together use at most one since their sum is zero modulo K. Thus enumerate the triples in G, then take w as x plus any other element of G and test weakness and the other two translates. A good class is nonzero, so only triples of distinct classes with sum zero have to be tested.

### The cases k equal to zero or two

At \(k=0\), K is generated over C by the lifts of the three pair differences at the retained triple. Any representative of \(\alpha\) translated by an element of \(K-C\) represents **modulo C** the complementary pair sum of the four neighbors. It has at least three edge blocks. Consequently \(T(\alpha)\) is contained in the two-dimensional C for the appropriate choice of lift, contrary to affine rank.

At \(k=2\), \(K=C\). Use the four retractions in [the two-dimensional calculation](switched_high_cut.md#two-remaining-dimensions). For any ordinary row of nonzero plane image, the default retraction value and its translate by \(\alpha\) are good. This is true also at every \(s_i\) since its image is either the common value or the omitted bivalent sum. By the translation test no ordinary triple has all three row images nonzero, and neither of the two rows summing to a given \(s_i\) can have nonzero image together with the other one. Indeed each prohibited situation would give the tested triple after applying the retraction. Thus all three nonzero plane values occur on the physical rows, and each of their three indicators annihilates every ordinary triple and vanishes at all high contacts. This contradicts dimension two.

### The remaining case k equal to one

Number the \(s_i\)'s so \(s_0,s_1\) have image zero modulo P and \(s_2,s_3\) have image one. Restore neighbors 0,1,2. Now C is a hyperplane in K. In \(U/C\) write \(d=s_0+s_1\) for the nonzero element of \(K/C\), so \(s_2+s_3=\alpha+d\). By the pair test every member of \(\alpha+d+C\) has three or more edge blocks. Thus \(T(\alpha)\) lies in C. Affine rank makes C exactly its affine span, once a representative is chosen with \(0\in T(\alpha)\). Such a choice is possible, since all the deficient directions are in C and the set is nonempty. This fixes \(\alpha\) modulo C, without confusing it with the other class \(\alpha+d\).

Retract W onto \(P=U/C\) by killing \(s_0+s_2\). These are the possible row labels and bivalent sums after retraction, from the three deleted-row tests.

* A label of image one, called responsive, gives a class X modulo C such that \(X+K\) and \(X+\alpha+K\) are both good. Indeed all four cross pairs of indices can be applied in the original quotient to give the shifts by \(0,d,\alpha,\alpha+d\) after retraction.
* An ordinary row with image zero gives a class Y with \(Y+K\) good and with every member of \(Y+\alpha+d+C\) having at least two edges. These conditions use zero and the two same-image pairs.
* A high-contact row gives a class with a representative consisting of one edge in one block and zero elsewhere. Its image is zero modulo P.

Construct a finite graph with vertices the responsive possibilities X modulo C. Connect two whenever their sum meets either of the last two conditions. Equality of labels requires no edge. This graph must contain a path between some X and \(X+\alpha+d\). Indeed, an ordinary triple with any responsive row has two, and their sum comes from its third row. The indicator of each occupied component on the responsive rows therefore annihilates all ordinary triples and vanishes at all high contacts. The one-dimensional quotient permits only one occupied component. Each of \(s_2,s_3\) comes from one responsive row and a row of zero image, so their retractions also lie there. Their difference is \(\alpha+d\).

The last finite test gives **no such path**. Here are the details that keep the label alphabet bounded.

* Use the first and second outside names wherever \(\alpha\) has two. Every responsive X must then use one of these two names. Where \(\alpha\) uses one, the only possible outside name is that one.
* Where \(\alpha\) has no outside symbol, identify all outside names of that block into the first by parity. This leaves responsive labels admissible, since each has at most one. For an edge of the first kind its sum Y has at most one outside name there and retains that number even after the shift by \(\alpha\). Thus its edge test is unchanged. For an edge of the second kind a single two-symbol set remains such a set or collapses to zero. The latter simply identifies the two vertices. The element \(\alpha+d\) itself is unchanged.

Consequently a real connecting path maps to a walk with the same required endpoint difference in the finite graph. For each possible sum \(\alpha\) of affine rank three, the program translates to put a deficient direction at the origin and uses the unique linear hyperplane. Each candidate X from G gets both representatives modulo C. The different outside names where needed are tried independently. For an edge the two physical tests are applied to these actual classes modulo C. Connected components are checked by merging them along all allowed edges. The implementation never combines the two representatives over \(U/K\) into a single vertex.

## Replay and scope

Compile [check_four_switched.cpp](check_four_switched.cpp) as optimized C++20 and run without arguments. The [receipt](check_four_switched.txt) records 256 patterns and 36,672 single-label classes over them. The translation check uses 85,120 triples. At affine rank three there are 43,020 distinct normalized choices with their hyperplanes, giving 1,654,272 vertices and 1,350,288 allowed edges summed over the graphs. Any local survivor aborts the calculation. This is a computer-assisted exclusion with the stated order and degree conditions, without a proof-assistant certificate.

The [separate Python replay](check_four_switched.py), run with assertions enabled under Python 3.14, obtains the same totals by an independent basis choice, explicit subspace orbits and depth-first connectivity. It first generates all 280 unordered quadruples of mutually disjoint planes off zero in the binary four-space. The stabilizer of the first quadruple has order 72, partitioning its projection choices into 12 orbits. Weighting these orbits reproduces each of the counts in the [replay output](check_four_switched_replay.txt). Both programs implement the same mathematical reduction.
