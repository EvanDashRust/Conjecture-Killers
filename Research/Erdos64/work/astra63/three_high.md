# Opposite high degrees when three columns are high

This extends [the one- and two-column comparison](high_opposite.md). Keep all its hypotheses, including \(n<N\). If exactly three columns are high, every high row has degree four. This is a finite, computer-assisted theorem. It places no upper bound on order or on the degrees in the three high columns.

In particular, under these tight bipartite hypotheses, if **each side has at most three high sites**, the numbers of high sites agree and all are of degree four. More generally, write \(E\) for the common total degree excess. If \(E\le3\), then each part has exactly \(E\) high sites, all of degree four. In the bipartite exterior at a genuine one-defect minimum, the case \(E=0\) is independently excluded by [the earlier argument](terminal_comparison.md).

## The code on five indices

Use the [deletion and two tests](high_opposite.md#delete-one-high-row). Suppose \(z\) is a row of degree at least five. Delete \(z\) and choose **any five** of its neighbors. Index them by \(0,\ldots,4\), with two-row sums \(s_i\). The quotient \(W\) has dimension \(\dim U-2\), where \(U=U_1\oplus U_2\oplus U_3\). In each block use even subsets of \(d_j+1\) symbols, so an edge (a two-element subset) is exactly a bad block.

For each triple of indices the kernel of
\[
   (x,\epsilon,\eta)\longmapsto
   \phi(x)+\epsilon(s_i+s_j)+\eta(s_i+s_k)
\]
has dimension at least four. Its projection to \(U\) is injective on the kernel, and every nonzero projected vector has at least two edge blocks. In particular the two equations \(q_1=q_2=0\) on this subspace have only the zero solution, for the binary quadratics in [the projection argument](high_opposite.md#projection-and-equality). The same polynomial sum as there bounds the dimension by four. Thus the map is onto for every triple. The argument with five indices in \(W/\phi(U)\) proves that \(\phi\) is onto.

Identify \(C=\ker\phi\) with a binary plane. In block \(j\) its image is a linear map \(\psi_j\) with values in even subsets, and each nonzero vector of \(C\) has at least two edge blocks. Fix representatives \(Q_i\in U\) of \(s_i+s_0\) with \(Q_0=0\). At a pair \(i,l\), a block \(j\) is **active** at \(c\in C\) when
\[
                  Q_i^j+Q_l^j+\psi_j(c)
\]
is an edge. Its score at the pair is the number of such \(c\), from zero to four. By test 1 each \(c\) needs at least two active blocks, so the three scores sum to at least eight. Adding an element of \(C\) to any \(Q_i\) merely permutes the four tests at each incident pair. We may also change the base index, adding a common vector to all \(Q_i\) so that the new base has representative zero.

Call an element \(v\in W\) admissible when **every** representative in \(U\) of \(v\) and of all \(v+s_i+s_l\) has at least one edge block. By test 2 each physical row label \(y_b\) and each \(s_i\) is admissible. We will need one additional observation for admissibility.

**Edge in each specified block.** For any index triple, in any fixed block, an admissible element has an edge somewhere among the representatives after the four shifts given by zero and the three pair sums of the triple. Indeed the representatives comprise a translate of the four-dimensional projected kernel above. On the kernel itself the product of the two factors \(1+q_j\) for the other blocks sums to one. On a translate the sum is unchanged, since a translation affects only degrees below four in a polynomial of degree at most four. Some representative has both other quadratics zero. Those blocks are not edges, so the specified block must be an edge.

## Local tables

Classify a block according to the number of edge images among the three nonzero elements of \(C\). Use T, N, O, Z for three, two, one, zero. Since each nonzero element has at most one nonedge, the only unordered types are
\[
  \mathrm{TTT},\,\mathrm{TTN},\,\mathrm{TTO},\,\mathrm{TTZ},\,
  \mathrm{TNN},\,\mathrm{TNO},\,\mathrm{NNN}.
\]
The codes below use a bit mask for each even subset, and binary direction names \(0,1,2,3\) for \(C\), with addition by exclusive or. The local information for one block is as follows.

* **T.** Its three nonzero images form a triangle. Use its three symbols and call all other symbols outside. Write a block value as \((a,S)\) with \(S\) its outside subset. On the triangle it has the edge vector \(\psi(a)\), toggled by all three symbols when \(|S|\) is odd. In this convention coordinates add linearly. For the difference of two points, with \(a=a_i+a_l\), the block is active at all directions except \(a\) if the outside difference has size zero or one. It is active only at \(a\) for size two, and is never active for larger size.
* **N.** Two of the images are edges and the third is not. They are either the same edge (type D) or two disjoint edges (type P). Write \(k\) for the unique nonzero direction with nonedge image. In D the score is four exactly when the outside difference has size one, and is two at outside sizes zero or two. In that latter case the active pair of directions differs by \(k\). Other sizes give zero.
* In P record the parity bits at the two disjoint edges. Label the two directions for the edge images by \(a,b\), so \(k=a+b\). With no outside difference the score is four on parity \(11\) and two on \(00\), the active pair then differing by \(k\). With one outside symbol the score is two. Its active pair differs by \(a\) when the first edge has odd parity and by \(b\) when the second does. With at least two outside symbols the score is at most one. These statements follow by toggling each of the two edges independently. In particular the score-four pairs of any N block form a bipartite graph, using the outside parity in D or the first parity bit in P.
* **O.** The map is injective since a map of smaller rank has an even edge count. A translate with three active directions has three distinct edges. Among those three edges exactly one pair intersects, since their three differences give all nonzero images of \(C\). Thus the edges can be written \(\{a,w\},\{b,w\},\{v,t\}\) on five distinct symbols. The fourth element of the translate is a four-set. The image plane is generated by \(\{a,b\}\) and \(\{a,w,v,t\}\). This also shows score four is impossible. In this five-symbol representation every translate with score three has zero outside part, since an outside symbol common to its three edges would make all three intersect.
* **Z.** If some translate has score four, it is either constant or a pair of disjoint edges repeated twice. Indeed two different edges in it must be disjoint, and four pairwise disjoint edges could not add to zero as the elements of an affine plane do. In the nonconstant case the image is a line generated by a four-set.

## Two T blocks

Write the two T point coordinates as \((a_i,S_i),(b_i,T_i)\) and set \(\rho_i=a_i+b_i\). By changing representatives in \(C\) put \(a_i=0\) for all \(i\). At any pair the T scores must be \(3,3\) or \(3,1\) in some order, since their sum must be at least four.

* With scores \(3,3\), the missing directions must differ, so \(\rho_i\ne\rho_l\). The third block must be active at both \(0\) and \(\rho_i+\rho_l\).
* With scores \(3,1\), the one active direction must be the missing direction of the other block, so \(\rho_i=\rho_l\). The third block must have score four.

A repeated \(\rho\) occurs among five points. This excludes TTT and TTO. It also excludes TTN as follows.

In D, across distinct classes modulo \(\{0,k\}\) the third score has to be four. A repeated \(\rho\) and a point in the other class would thus form a triangle of score-four pairs. With just one class there are at most two values of \(\rho\), each occurring at most twice by the same bipartiteness. In P take a repeated \(\rho\) pair. Its parity vectors differ by \(11\). A third point using either other parity vector would give two pairs with scores two and different directions \(a,b\), both of which would have to equal the same \(\rho\)-difference. Thus only the initial two parity vectors occur. Within each vector the \(\rho\)-differences are all \(k\), again allowing at most two indices. Both arguments contradict five indices.

For TTZ the third block is active at zero at every pair. Thus its ten pair differences are edges. The four differences from a base index form a star by the [intersecting edge argument](high_opposite.md#rank-and-the-one-high-case). Name its five symbols by the five indices so that the difference at \(i,l\) is \(\{i,l\}\).

If the Z map is nonconstant, let its image be generated by a four-set \(J\) and its kernel direction be \(k\). A pair not contained in \(J\) has score two and forces \(\rho_i+\rho_l=k\). There cannot be two outside indices, since they and any third index would force three pairwise differences all equal to \(k\). Thus exactly four of the five symbols comprise \(J\). Those four indices have the same \(\rho\), and the last differs by \(k\).

The routine TTZ enumerates these alternatives. For the zero map we can normalize the \(\rho\) values to an integer partition of five into at most four classes. Permuting the three triangle symbols simultaneously realizes every invertible linear map of \(C\). Changing the base index adds a common \(\rho\). These give all permutations of its four values. In the line case take \(\rho=(0,0,0,0,1)\) with kernel direction \(1\). The two outside families start at the empty set, have distances at most one across different classes, and have distance two in exactly one family within each class of equal values. The generator outer_sets introduces new symbols in order of first use. A family is determined up to symbol renaming by the multiset of its nonempty incidence patterns. The routine also identifies interchanges of the two T blocks and permutations within each class, translating outside subsets to reset the base to empty. In the line case such an interchange can be followed by restoring \(a_i=0\) without changing Z since all \(\rho_i\) are in its kernel.

## Remaining types

For TNN at least one N must score four at every pair, since \(3+2+2<8\). Two bipartite graphs cannot cover the pairs of five indices. Their two color bits would have to distinguish all five points.

For TNO choose representatives with \(a_i=0\) in T. The nonedge direction of N is the sole edge direction of O, by the conditions on \(C\) itself. Normalize it to direction 1. N must score at least two, and where it scores two both other blocks must score three. Such a pair exists by bipartiteness of the score-four pairs. Thus O has the stated five-symbol representation, with image list \(0,3,29,30\) in bit masks. Here the edge is on symbols zero and one, and the four-set of mask 29 meets it in just symbol zero.

The routine TNO uses the following exhaustive choices.

* T and D outside sets have pairwise difference of size at most two. The D masks include either choice of signs on the two inner coordinates consistent with even total weight. In P the outside differences have size at most one, so there is at most one outside symbol after translating the first point to zero. Enumerate all even subsets on five symbols. At each pair N must be active at zero because T at score three misses zero, and T at score one requires N to have score four. Thus the N active set contains zero and has size two or four.
* Along any pair where N scores two, the O outside sets agree by the score-three property. The graph of these pairs has at most two components. In fact it contains the two cliques from a bipartition of the score-four pairs. On the component through the base, the outside sets are empty. On a possible other component the outside set is constant of size at most two, since O must have positive score across components. Thus only the masks \(0,32,96\) for those outside symbols need be used.
* Enumerate all O values on the five inner symbols with the required parity. For each pair require O active in all directions where T and N are not both active. This imposes precisely the remaining pair tests.

For NNN the three nonedge directions are different. In block \(j=0,1,2\) label the nonedge direction by \(j+1\). For D use the color \(0\) or \(3\) given by outside parity. For P use the two incidence parity bits of the two edges as a color, putting the smaller of the two nonzero edge directions in the low bit. A score of four requires color difference 3. At a pair, at least one such difference is necessary. If only one occurs then the two other blocks both score two. The lines of their two active directions have to be complementary, so must have the same direction. The difference zero gives direction \(j+1\). Differences 1 and 2 at a P block give its two edge directions as specified by the corresponding bit.

The routine classes lists all ordered-by-value sets of five color vectors passing this necessary condition, with the first vector zero. Distinctness follows from the necessary difference 3. The four lists DDD, DDP, DPP, PPP have lengths \(0,0,0,5\). For each surviving PPP pattern nine of the ten pairs have exactly one difference 3 and the remaining pair has three. On those nine pairs every score is at least two, so outside sets at each block differ in at most one symbol. For the last pair their difference has size at most two by going through a third index. The routine Ppatterns lists the outside sets with these bounds and parities. At each point we can use a shift in \(C\) to fix the two inner pair choices at the first block, as a P map is injective with image all such toggles. The routine lifts tries all four choices at each other block, retaining only the exact pair tests.

## Arbitrarily many other symbols

The preceding routines have specified all the symbols used in \(C\) and the five difference representatives, allowing empty padding. Call these the listed symbols. Each admissible label has at most two further symbols in each block by the edge-in-each-specified-block observation. Retain the exact set of its listed symbols in each block and only the **number** of further symbols there. Normalize the listed sets by taking a minimum over translations by \(C\). This label record ignores the names and total available number of further symbols.

The routine interfaces forms all records satisfying the single-label restrictions above. At any sum of two records the listed sets add by symmetric difference modulo \(C\). For respective outside sizes \(x,y\) the possible resulting size among \(0,1,2\) ranges from \(|x-y|\) to \(\min(2,x+y)\) in steps of two. Allow all of these independently in the three blocks. This deliberately permits enough further symbols for every local combination without checking global compatibility.

To see why it is safe to remove some records, let \(B\) be a current list containing every actual physical row record. Give one bit \(f(v)\) to each record in \(B\). Force that bit to zero on every pure single edge (one edge block, two empty blocks). Require
\[
                f(v)+f(w)+f(t)=0
\]
for each allowed triple of records with \(t\) a possible sum of \(v,w\). Repeated records are allowed. For any solution, place its bit on each physical row via its record. Each remaining cubic column has three row labels adding to zero in \(W\), so these row bits define a linear functional on \(W\). The coordinate incidences of the high columns are single edges and span \(W\) by surjectivity of \(\phi\). Hence this functional vanishes. Consequently every **actual** row record has bit zero in every solution.

Use binary elimination to retain only the records whose individual coordinate equations belong to the equation span. Iterate to stability. The routine then forms all possible sums of two retained records that are themselves admissible. Every \(s_i\) must belong to this list. Starting at any possible \(s_0\), its other four records are fixed by adding the listed differences \(Q_i\), with no change in the outside counts. Require all five to occur. No record passes this test.

## Replay and scope

Run the self-contained [checker](check_three_high.py) with assertions enabled.

~~~sh
python -B check_three_high.py
~~~

The [receipt](check_three_high.txt) gives 45 TTZ, 240 TNO, and 640 NNN representatives before the final duplicate check. For identical symbol counts and image lists we may treat two representatives as equal when, modulo \(C\), a common translation and permutation of the five points identifies them. Normalizing each possible base and sorting the translated points gives this exact check. The routine tests 45, 96, and 128 representatives respectively, with zero survivors in each case. None of these counts purports to enumerate physical graphs. The reduction to the finite checks and their interpretation above are written mathematics. There is no new formal proof.

The new conclusion still needs a tight bipartite subgraph. The argument leaves more than three high columns, and degree four remains possible in the counting argument even with fewer high columns. This is a necessary condition at a finite one-defect minimum, not a resolution of Erdős–Gyárfás.
