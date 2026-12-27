# Pentagon coverage without a disjoint factor

**Written finite proof, 27 December 2026 UTC.** Let H be a nonempty finite simple triangle-free cubic graph. If every vertex lies on a five-cycle, then H has a simple cycle of length a power of two. The five-cycles need not be disjoint. No leastness or size assumption is used. This extends the [spaced-turn proof for a factor](pentagon_factor.md) in the triangle-free case.

Assume H has no such cycle. We will use absence of triangles, squares and octagons already in choosing the pieces.

## Choosing the pieces

Two different pentagons that meet must share edges. Each common site belongs to a common edge by cubicity. If just one edge is shared their symmetric difference gives an octagon, since the nonempty even support has eight edges and girth is at least five. If three or more edges are shared its size is at most four, impossible. Thus there are two common edges and the symmetric difference is a six-cycle. The two common edges cannot be disjoint, since then both are chords of the six-cycle, where even a single chord gives a triangle or square. The common part is a path of two edges.

Take a maximal family of disjoint pentagons. Any pentagon meeting one of them has only two additional vertices, so it cannot also meet another. Every uncovered vertex is therefore on an ear of three edges at two diagonal corners of one chosen pentagon, with its two internal sites uncovered. Ears belonging to *different* chosen pentagons cannot share just one internal site. Indeed the resulting pentagons would then share just one site, impossible. Nor can they share both, as the two resulting pentagons would share just their joining edge.

At a given pentagon there is at most one such ear. If two ears use the same feet the exterior incidences are fixed and the ears coincide. With disjoint feet all four internal sites are distinct. A common internal site would be adjacent to two sites of the original pentagon, giving a triangle or a square. The two disjoint diagonal pairs can be connected by two unit arcs to make an octagon with the ears, since deleting the fifth site leaves a four-site path whose two end edges each run between the pairs. With one common foot, number the pentagon \(0,1,2,3,4\) with ears \(0,5,6,2\) and \(0,5,7,3\). The sites 6 and 7 are different by triangle exclusion. Now \(0,1,2,6,5,7,3,4,0\) is an octagon.

This partitions the graph into ordinary pentagons P and pieces X on seven sites, each obtained from a pentagon by one of the indicated ears. At each P all five sites have one remaining incidence. For X with ear \(0,5,6,2\) they are \(1,3,4,5,6\). The exact internal path lengths at X are

| Type | Unordered pair | Prices |
|---|---|---|
| A | 34, 56 | 1, 4, 5 |
| B | 13, 14, 15, 16 | 2, 3, 5, 6 |
| C | 36, 45 | 2, 4, 5 |
| D | 35, 46 | 3, 4, 6 |

These are the paths on a theta with arm lengths two, three and three. They can be checked by direct enumeration. No remaining incidence at X can lead back into X. An extra edge of type A is already present, and other types have a path of length two or three. An internal seam at P likewise gives a square.

Contract pieces only for indexing. The resulting quotient is 5-regular with no loops. Each remaining edge is a seam at a separate socket in each piece. For two parallel seams the two endpoint menus must admit neither a sum of two nor a sum of six. At P use G for a consecutive pair with prices 1,4 and T for a diagonal pair with prices 2,3. By the table the only possible parallelism has type D on one side and A or G on the other. In particular a B turn, or a T turn, cannot go to a repeated neighbor. There are no triples of parallel seams. At X the graph of pairs of types A,D is a union of two matchings and contains no triangle.

## Prices on quotient circuits

Use a simple quotient cycle of length h at least three. Its distinct pieces give independent choices, and the h seams also count. Put t equal to the number of T turns and a,b,c,d equal to the counts of A,B,C,D. The extrema of the physical lengths are
\[
       l=2h+t+b+c+2d,\qquad u=5h-t+a+2b+c+2d .
\]
If \(t\ge2\), the two unit increments fill the gaps of at most three in every other menu. Thus every integer in the interval occurs. It suffices for a hit that
\[
            u-2l=h-3t+a-c-2d\ \ge -2,                          \tag{1}
\]
since the first power at or above l is at most \(2l-2\).

We use the following tests with at most one turn of type C or D.

* **One T and at least one X.** The circuit works. In the presence of a B,C or D turn, one unit increment from T and the indicated menu give a whole interval of width at least four. The other menus then fill, and (1)'s numerical margin holds. With only A turns at X retain just one A and use G choices at the others. Adding the unit to A misses only the increment two, and after adding G turns at most this increment is missing. The missing length \(2h+3\) is odd.
* **No T and at least two X.** The circuit works. Two B turns, or one B with C or D, give a full interval by the table, with margin (1). Otherwise retain only two of the X menus, using G at every further A. For AA the sums of increments are \(0,3,4,6,7,8\), for AB they are \(0,1,3,4,5,6,7,8\), for AC they are \(0,2,3,4,5,6,7\), and for AD they are \(0,1,3,4,5,6,7\). Additional G turns leave at most the same low holes. AA and AC can miss only \(2h+2\) among even prices in the interval. If this is a power, the next one \(4h+4\) is still at most the maximum \(5h+2\). AB can miss only an odd price. AD can miss \(2h+4\), whose double still fits through \(5h+3\) for \(h\ge5\), and \(2h+4\) is not a power for h three or four. The margins all satisfy (1).
* **Only P sites.** Two T turns always work. Three work for \(h\ge4\). One works at \(h=3,4,6,7\) and every four-site circuit works. These are the elementary tests of [the factor argument](pentagon_factor.md#three-local-tests).

## The path and good exits

Take a longest simple path \(x_0,\ldots,x_m=v\) with chosen seams in the quotient, requiring all internal X turns to be A or B, and any two T turns to differ in index by at least **four**. Break ties by the fewest T turns. An internal P turn is good if of type G. An X turn is good if of type A or B. A good exit at v, meaning good with the incoming edge there, must lead back to the path. We will handle a possible return to the predecessor explicitly. At a pivot \(x_i,\ i\le m-2\), the turn made by its link to v with its edge to \(x_{i+1}\) is the forward turn. Use \(x_{i-1}\) for its backward turn when defined.

Consider a suffix closed at such a pivot by a good exit. Let r be the number of old T turns strictly inside it. With \(r\ge2\) it has
\[
                        h\ge 4(r-1)+3=4r-1.
\]
If the pivot supplies a further T then \(t=r+1\), with no C,D, so (1) holds. Otherwise \(t=r\) and the one possible C or D still allows (1). With \(r=1\) either there is exactly one T or the pivot gives a second one. A single T together with an X works. Two T turns also work when \(h\ge4\), by (1) with no C,D. At \(h=3\) two T turns work if all sites are P. With \(r=0\) and at least one X, a miss requires just one X and no T by the price tests. We will use these conclusions with the stated terminal type.

## An X cannot be terminal

At X an arrival at socket 1 gives four B exits, reaching at least two different earlier sites other than the predecessor. An arrival at an outer socket gives one B and one A exit, to distinct neighbors since the two exit sockets make type B. The B exit cannot lead to the predecessor. If the A exit does, the predecessor is X by the parallel test. Closing the suffix via the B exit would then contain at least two X sites. This works by the preceding tests. In particular the possible three-site exception with two T turns needs two P sites and cannot occur.

Thus take two different earlier pivots \(p<q\le m-2\) at good exits. The longer suffix at p has at least four sites. By the tests a miss requires that its only X is v and it has no T, including at p. The suffix at q then also forces a good forward turn at q. Since the original path turn at q was good, its backward turn must be T. Two consecutive sockets in a pentagon have no common consecutive neighbor. The middle cycle on \(x_p,\ldots,x_q,v\) now has just that one T and the X at v, which works regardless of its turn.

## The two good exits at a P terminal

The exits have a diagonal turn between them, so they lead to different neighbors. If one leads to the predecessor, the predecessor is X. The suffix closed by the other good exit includes this X. Its only possible miss has just that one X and no T, since the three-site exception with two T turns cannot have X as the internal site. Switch the last seam of this suffix to the parallel one. The v turn changes from G to T. The internal X may now have any turn. This works by the one-T test.

Write \(p<q\le m-2\) for the good pivots. If any T occurs on the path let s be its last index. Then \(p\ge s\). Indeed if \(p<s\), the good suffix at p must consist only of P sites, have just one old T strictly inside, and a good forward turn at p. If \(q<s\), the same holds at q. Its backward turn is T, giving precisely two T turns in the middle cycle, including the turn at v. If \(q>s\) then the middle cycle has at least four sites and two or three T turns, impossible. If \(q=s\), its backward turn must be good to avoid two T turns. Rotate to \(x_0,\ldots,x_q,v,x_{m-1},\ldots,x_{q+1}\). Both new internal turns at q and v are good, the reversed portion has no T, and all earlier T positions are unchanged. This violates the tie-break.

Suppose the longer suffix from p contains an X. It must be the only X there, and no T occurs in that suffix cycle. If the X lies after q, the shorter suffix also forces a good forward turn at q. Thus q gives T backward and the pure P middle cycle has two T turns, impossible. If the X lies between p and q inclusive, the middle cycle contains that X and has one or two T turns. One T works. Two also work for \(h\ge4\) if the X is an internal site. If the X is at a pivot it could supply a C or D turn, so for \(h=4,5\) one must check the prices directly. With two T, one X and the other sites G, **all four X menus give a hit at both orders** by the table. For \(h\ge6\) inequality (1) applies.

The remaining exception has \(q=p+1\), with an X at p, a backward T at q and all sites from q onward P. Indeed an X at q would leave only a single T in the middle cycle. We shall close this exception below. In particular the predecessor of v is always P, and from p to v there is at most one X. When s exists we have \(m-s\ge4\). In the exception \(s<p\) and \(m-p\ge3\). If the whole suffix is pure P, the bound \(m-p\ge7\) follows as in the factor proof. Either both pivot turns in the middle are good, giving \(q-p\ge3\) and \(m-q\ge4\) by the one-T tests, or there is an all-T triangle, giving \(q=p+1\) and one T in the suffix at p. That suffix cannot have three, four, six or seven sites, and five would give a square at q.

## The other two exits dispose of the exception

A T extension at v is now legal. Both remaining exits go back to earlier pivots, not to the P predecessor by the parallel test. Neither can reach an index i before s. Otherwise let \(r\ge1\) old T turns be strictly inside that suffix, and use
\[
               h\ge4r+2,\qquad r+1\le t\le r+2.
\]
At \(t=r+1\) the possible C or D costs at most two in (1), leaving a margin at least \(r-3\). At \(t=r+2\) there is no C or D, giving margin at least \(r-4\). The only case still to check is \(r=1,h=6,t=3\). Here \(m-s=4,\ i=s-1\). All sites after s are in the suffix from p, since \(p\ge s\) and \(m-p\ge3\) imply \(p\le s+1\). The pivot and s are P. Thus at most one X occurs, of type A or B. The interval starts at 15 or 16 and contains 16.

So each bad exit has a suffix with no old T strictly inside. A T at its forward pivot would give two T turns. With a P pivot there are no C,D turns, so this works at order at least four, and at order three the predecessor of v is P, also giving a hit. With one T any X in the suffix gives a hit. Thus both additional pivots have good forward turns and both of their suffixes are pure P. In particular they are different from each other and from p and q, by the parallel test on P sites. All four pivots are at or after s if there is any s.

Name the exits \(A',B',C',D'\) in cyclic order after the incoming socket at v, reversing that order if necessary so that \(A'\) leads to p and \(D'\) to q.

In the exception, both additional pivots are after p and hence after q. Let j be the pivot of \(B'\). The middle cycle on \(x_q,\ldots,x_j,v\) is pure P with a T at v since \(B',D'\) are diagonal. It also has a T at j since its path turn and its forward turn are good. The only possible miss is an all-T triangle with \(j=q+1\). Now use the four-site circuit \(x_p,x_q,x_j,v,x_p\). Its turn at q is the good original path turn. The turn at v between \(A',B'\) is good, that at j is T, and \(x_p\) is X. The one-T test gives a dyadic.

Otherwise every site from the earliest of all four pivots to v is P and no T occurs strictly inside. If the middle cycle of \(A',D'\) is not an all-T triangle, both pivots on it are good. The pivot of \(C'\) and p both have good forward turns. On their middle cycle the later pivot therefore has a backward T and v has a T, giving exactly two. If \(A',D'\) do give an all-T triangle then q has a backward T. The diagonal pair \(B',D'\) gives a second cycle with at least two T turns, since if q is earlier the later pivot of \(B'\) has a backward T. The only possible miss is another all-T triangle. The two triangles share the edge from q to v, and their other edges form a pure P square, impossible.

This proves the claim. The presence of the short cycles is an assumption for the decomposition. We have not shown that every vertex of a general least graph lies on one.


## Verification and full scope

Only the initial partition uses coverage by pentagons. The quotient argument also works if some vertex-disjoint physical pieces in a larger graph carry five distinct labelled sockets, each supplied by exactly one designated seam to another piece in the collection, with the displayed P or X menus available on all pairs. Additional prices and edges can be ignored. The parallel test and the entire path argument use only those prices. Each circuit switches through its visited pieces once.

The arithmetic in the proof is independent of computer searches. The [small checker](check_pentagon_coverage.py) reconstructs all simple path menus, the octagon from the second ear, the parallel-pair test and all the low-turn price tests through order 23. The [receipt](check_pentagon_coverage.txt) counts these controls, with no claim of exhaustive host generation. A separate reading checked the pivot order, the possible parallelisms, and the two boundary cases with three and six quotient sites. The [Lean calculation for the pure factor](PentagonFactor.lean) does not formalize this extension.

~~~sh
python -B check_pentagon_coverage.py
~~~
