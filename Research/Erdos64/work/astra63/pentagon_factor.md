# A spanning factor of pentagons forces a dyadic cycle

**Written finite proof, 27 December 2026 UTC.** Let H be a nonempty finite simple cubic graph whose vertices are partitioned into disjoint pentagons. Then H contains a simple cycle of length a power of two. A spanning 2-factor of pentagons is an extra hypothesis. No order comparison, connectivity, high girth or embedding assumption is made.

Contract the designated pentagons as sites. Call the other edges seams and the five actual vertices of a site its sockets. A seam within a site uses a diagonal and the complementary three-edge arc gives a square. Two seams between the same two sites give four or eight. The independent arc choices for the two turns are from \(\{1,4\}\) or \(\{2,3\}\). For two of the former take 1 and 1, for one of each take 4 and 2, for two of the latter take 3 and 3. The seams add two. Thus under dyadic avoidance the quotient Q is simple and 5-regular, with the five incident edges cyclically ordered at each site.

## Three local tests

A turn is good if consecutive in the cyclic order, bad if diagonal. On any simple cycle of Q of length h with t bad turns, the actual prices include exactly the choices
\[
                        2h+t+3i+j,\qquad
                      0\le i\le h-t,\quad 0\le j\le t .
\]
This counts one seam per site, with independent short or long arcs in disjoint pentagons. For \(t\ge2\) all integers from \(2h+t\) to \(5h-t\) occur. Thus such a cycle works whenever \(h\ge3t\) by doubling. We will use the following extra small cases.

1. Two bad turns always work. For \(h=3,4,5\) take 8,16,16 respectively.
2. Three bad turns always work from \(h=4\) on. For \(4\le h\le8\) use 16 for \(h\le6\) and 32 for \(h\ge7\).
3. Four sites always work, regardless of t. With one bad turn the lengths \(h=3,4,6,7\) all work. This follows from the formula, using 8 at three sites and 16 at the other sizes. At four sites with t zero take 8, and with t four take 16.

Two all-bad triangles cannot contain the same site in a dyadic-free graph. If they share an edge the other edges give a quotient square. If only the site is shared, use the two unit arcs of a matching of its four used sockets. Such a matching exists by deleting the fifth socket. Both arcs pair sockets from different triangles since each old pair is diagonal. Thus the two excursions become one simple cycle. Its six seams, four two-edge arcs at the unshared sites and these two unit arcs give sixteen.

## A longest path with spaced bad turns

Among simple paths \(x_0,\ldots,x_m=v\) of Q whose bad internal turns have index difference at least seven from one another, choose one of maximum length, and among those minimize the number of bad turns. It has at least one edge. If there is a bad turn, let s be its last index.

The two possible good exits from the incoming socket at v must lead to earlier sites on the path. Write p and q for their indices in increasing order. Thus \(p<q\le m-2\). At v these exits are diagonal to each other. For any pivot index i having an edge to v other than the path edge define its forward turn by this edge and \(x_i x_{i+1}\), and its backward turn by this edge and \(x_i x_{i-1}\) when defined. At a good internal site these two turns cannot both be good. In the pentagon two consecutive sockets have no common consecutive neighbor.

Suppose s exists. For either good exit landing at \(i<s\), its suffix cycle \(x_i,\ldots,v,x_i\) has exactly one old bad turn strictly inside the suffix and the forward turn at i is good. Indeed if there are r old bad turns strictly inside, \(r\ge1\), the total is r or \(r+1\). At \(r=1\) a second bad turn already works. At \(r\ge2\) the length is at least \(7(r-1)+3\ge3(r+1)\), also impossible. Here the end at v is good on the suffix cycle.

We claim \(p\ge s\). Suppose otherwise. Close the middle cycle consisting of the segment from \(x_p\) to \(x_q\) and both links to v. Its p turn is good and its v turn bad.

* If \(q<s\), q is a good internal site by the unique old bad turn after p. Its forward turn is good by the suffix test, so its backward turn is bad. The middle cycle has precisely two bad turns.
* If \(q>s\), the middle cycle contains s internally, has length at least four and has two or three bad turns.
* If \(q=s\), the backward turn at q must be good or there would be two bad turns. Rotate to the path \(x_0,\ldots,x_q,v,x_{m-1},\ldots,x_{q+1}\). The turns at q and v are good, no other bad turn is created and s has been removed. The other bad turns keep their indices, so the path contradicts the tie-break.

The first two cases already give dyadics. This proves the claim.

## The last bad turn is far enough back

If s exists then \(m-s\ge7\). On the same middle cycle there are no bad turns strictly between p and q. Since v is bad, the only options without a dyadic are as follows.

* The turns at p and q are both good. The middle cycle has one bad turn, hence length at least five and \(q-p\ge3\). Since \(q>p\ge s\), q was good on the path. Its good backward turn implies a bad forward turn. Its suffix cycle has exactly one bad turn, hence \(m-q\ge4\).
* The middle cycle is an all-bad triangle. Then \(q=p+1\), and p has a bad forward turn. Its suffix cycle has exactly one bad turn. It cannot have length three, four, six or seven. If its length were five, the suffix at q would be a square. Thus \(m-p\ge7\).

Either way the claimed gap holds.

## The other two exits

A bad extension at v would now be legal on an unvisited site, even when s exists. Thus all four exits go to different earlier sites other than the predecessor. Name their sockets in order \(A,B,C,D\) following the incoming socket. The good exits are A,D and the bad ones B,C. Also use a letter for the corresponding pivot position on the path.

If s exists, neither bad exit can land before s. Otherwise with r old bad turns strictly inside that suffix, its cycle has t between \(r+1\) and \(r+2\). Its length is at least \(7r+2\ge3(r+2)\) since \(r\ge1\). This forces a dyadic. Thus all four pivot positions are at or after s if it exists. The forward turn at either B or C must be good, since otherwise its suffix has two bad turns. Whenever one of B,C is later than another pivot its backward turn is therefore bad, since it is then an internal good site on the original path.

For any diagonal pair of exits the middle cycle between their pivots has no old bad turns strictly inside. The earlier forward turn and later backward turn must both be good, except when that cycle is an all-bad triangle. At most one diagonal pair can give this exception by the triangle test at v.

Reverse the cyclic naming if necessary so that A is earlier than D. If their diagonal pair is not exceptional, A has a good forward turn. Consider the diagonal pair A,C. If A is earlier, C has a bad backward turn. If C is earlier, its forward turn is good and A has a bad backward turn because it is later than another pivot. Either way the corresponding middle cycle has exactly two bad turns.

The only remaining case is an all-bad triangle from A,D. Then the backward turn of D is bad. The pair B,D is diagonal and cannot be another exception. If B is earlier it would require the backward turn of D to be good. If D is earlier it would require the backward turn of B to be good. Both are impossible.

Thus every graph in the stated class has a simple dyadic cycle. This closes both exceptions to the [earlier rotation argument](pentagon_rotation.md) by changing the optimized path. It also applies to a graph containing such a cubic subgraph, since extra edges do not affect the selected simple cycle.

## Verification boundary

An independent reading of the frozen proof checked the two-triangle switch, the spacing inequalities, the rotation at \(q=s\), and the last diagonal cases including a possible pivot at index zero.

[PentagonFactor.lean](PentagonFactor.lean) checks eleven arithmetic and endpoint implications with Std. It encodes a missing quotient price by the impossibility of all the integer choices in the displayed price formula. The power predicate permits the powers one and two, which cannot be realized by that formula for a circuit of order at least three. The history predicate uses zero for s when there are no old bad turns. The clearance lemma is stated with this convention too. Its conclusion about m in that case is stronger than required.

The geometry of the quotient, actual path existence, membership of an edge in the path, the consequences of performing the rotation and the exclusion of two overlapping all-bad triangles are proved in writing. In particular the formal last step assumes that the forbidden triangle at A,D cannot coexist with a forbidden triangle at B,D in **either** temporal order. A full Lean theorem on finite graphs is not claimed.

~~~sh
lean PentagonFactor.lean
~~~

[Pinned 4.34.1 receipt](pentagon_factor_lean.txt). The same source passed 4.33.1 and 4.36.0. No exhaustive graph-order check or minimum-counterexample assumption enters the proof.
