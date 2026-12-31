# Excluding three steps at one vertex without a degree bound

31 December 2026 UTC. A direct finite proof. This removes the cubic-neighbor requirement from the **single-center exclusion** of [the previous radius-three argument](served_radius_three.md). It uses the larger marked distance fourteen. No asymptotic result, projection bound or minimality hypothesis enters.

## 1. Statement

Let F be a nonempty finite simple graph with a set M of marks. Assume that

* F has no square and no octagon,
* no path of length two, six or fourteen joins different marks,
* every mark has degree at least two, and every unmarked vertex has degree at least three.

Then some vertex of F is at distance greater than two from M, allowing infinity.

In particular **every simple graph of minimum degree three with a vertex of eccentricity at most three has a cycle of length four, eight or sixteen**. Delete that vertex and mark exactly its neighbors. Different marks joined by one of the prohibited paths would close with their two true edges to the deleted vertex. All distances from the deleted site were at most three, so the resulting marked graph contradicts the assertion above.

Work by contradiction. Write S for the unmarked sites with a marked neighbor, and U for the remaining unmarked sites. Every site sees at most one mark by the length-two test, and we write \(p(s)\) for the unique mark at \(s\in S\). The [short served-site proof](served_radius_two.md#2-short-chains-among-the-served-sites) gives the following rules.

* On a path of unmarked sites, two S ends separated by two steps have different marks, and S ends separated by four steps have the same mark.
* The bipartite incidence graph of S against U is a forest. At any one site of U, at most two S neighbors have another S neighbor, by [the six-step comparison through a common mark](served_radius_two.md#3-paying-for-leaves-and-triangles).
* U is nonempty, since all unmarked sites in S would give full coverage.

Every member u of U has \(k(u)=|N(u)\cap S|\ge1\) by the assumed distances. Call it single at one and rich at two or more.

## 2. The possible U components

On a path of three U vertices, both ends are single and their S neighbors have the same mark. Indeed the two S-neighborhoods are disjoint by the square. Every choice from each gives equal marks by the four-step rule, whereas two choices at one end would have different marks by the two-step rule.

A rich vertex with a U neighbor has that neighbor rich as well. The neighbor cannot see a further U site by the last paragraph, so needs at least two S neighbors. Thus the rich components in \(F[U]\) are isolated vertices and isolated edges.

Every other U component is a triangle of single sites. To see this, each such site needs at least two U neighbors. On any simple U path \(u_0,\ldots,u_4\), write \(s_i\) for the S neighbor at position i. We have \(p(s_0)=p(s_2)=p(s_4)\). If \(s_0\ne s_4\), the whole path together with its end incidences and two edges to this mark gives an octagon. Hence \(s_0=s_4\). On a path through \(u_6\) we would also have \(s_2=s_6\), contrary to the octagon on \(s_0,u_0,u_1,u_2,s_2,u_6,u_5,u_4\), since \(s_0\ne s_2\). On a cycle of length five or six the equality at separation four forces equality at separation two, again impossible. There is no square, so the only cycles are triangles. A two-step extension from a triangle to two new U vertices would give equal S assignments on two of its corners, by going around the triangle both ways in the four-step equality. No further vertex has two neighbors on the triangle, by the square. Since the component has minimum degree two, this proves the claim.

The three S neighbors at a U triangle are distinct and carry a common mark m. Write X for all S sites obtained this way. A site x belongs to at most one such triple. If it belonged to two, pick a different S site in each triple, distinct also from each other. From x to m via each respective U triangle edge and that chosen S neighbor we have two internally disjoint four-step paths. This gives an octagon.

## 3. Rich sites need triangular contacts

Two different rich sites sharing an S neighbor must have k equal to two. On either side of the shared neighbor one can use any other S neighbor to give a four-step equality across it. The remaining choices on a side cannot have equal marks. Also no two rich sites can have two common neighbors by the square.

No rich site r has two S neighbors a,b both of which are shared with other rich sites. For suppose a is shared with v and b with w. Then v and w are distinct by the square. Take the other S neighbor c of v and d of w. The four-step comparisons give \(p(c)=p(b)\) and \(p(d)=p(a)\), two different marks. We have \(c\ne b,\ d\ne a\) by the square. The two four-step paths from \(p(a)\) to \(p(b)\) via \(a,v,c\) and via \(d,w,b\) now give an octagon.

An S site with no other S neighbor has at least two U neighbors. If it does not belong to X these are all rich sites. An isolated rich site r in \(F[U]\) has \(k(r)\ge3\); every S neighbor without a further S neighbor must then belong to X. There is at least one by §1.

For an edge \(rt\) of rich sites, any S neighbor a of r not adjacent to t has no further S neighbor. Indeed such a neighbor b would give the path \(b,a,r,t,c\) for every S neighbor c of t. The equality \(b=c\) is already impossible by the square. Thus the four-step test wrongly forces all those c to share a mark. If r and t share an S site then each other S neighbor of r is unshared with every rich site and so must belong to X. If r and t have no shared S site, then every S neighbor of r has no further S neighbor, and at most one of them is shared with another rich site. We have proved that every rich site has a neighbor in X.

If there are no U triangles then there are no rich sites either and U is empty. It remains to exclude just one such triangle.

## 4. Three kinds of exit

Fix a U triangle with vertices \(t_x,t_y,t_z\) and corresponding S sites \(x,y,z\) of mark m. We will use the following facts at these three sites.

**Type A.** A site of the triple with another S neighbor has that neighbor also marked by m. For example, at x its neighbor a cannot be y or z by the square. If \(p(a)\ne m\) we get the six-step path \(p(a),a,x,t_x,t_y,y,m\). Consequently there is at most one such a at x by the square. Moreover two sites x,y of the triple cannot both have such neighbors a,b. They would be different, again by the square, and
\[
                         m,a,x,t_x,t_z,t_y,y,b,m
\]
would be an octagon. Thus there is at most one site of type A.

At any site of the triple **not** of type A, choose a rich neighbor. This is possible because its one mark and one single U neighbor do not give its full degree, and §2 permits no second single neighbor. Use type B if the chosen rich site has another X neighbor, and type C otherwise. Make the choices once.

Here are the separation checks for any two chosen positions, say x with r and y with q. Their rich sites are distinct by the square. Neither meets any other position of the triple for the same reason. In particular r and q cannot be adjacent: the path \(x,r,q,y\) together with \(y,m,z,t_z,t_x,x\) would give eight. Define
\[
        A_r=(N(r)\cap S)-\{x\},\qquad A_q=(N(q)\cap S)-\{y\}.
\]
Both sets are nonempty. Within each set the marks are distinct and differ from m.

* A common member would give a four-step x,y path via r and q. Close with the four-step path through all three triangle vertices.
* An edge between the sets would give a five-step x,y path. Close with the three-step path through \(t_x,t_y\).
* A common mark at two members would give a six-step x,y path. Close with \(x,m,y\).

Each is a physical octagon, since the ancillary S sites are outside the triple and the rich sites are outside the U triangle. Thus the two sets are disjoint, have no edge between them and have disjoint mark sets.

**Type B.** Suppose x and y both have this type. Choose \(b\in A_r\cap X\) and \(c\in A_q\cap X\). Their marks are different from each other and from m. In b's own U triangle reach b from \(p(b)\) in four steps, using a different S position of that triple and the triangle edge to the single neighbor of b. Continue to m by \(b,r,x,m\). Do the same at c using \(c,q,y,m\). These two seven-step arms meet only at m. Indeed the two additional triangles have different marks, their S triples are disjoint, and neither their triangles nor their triples meet the central triangle or its triple. Thus there is a fourteen-step path between different marks. This excludes two sites of type B.

## 5. The exits of type C

Suppose x has type C with rich neighbor r. We obtain one or more three-step paths from r to marks other than m. They have one of the following two forms.

* If r is joined to a rich t, then t cannot see x. Otherwise x is shared and §3 makes another neighbor of r belong to X. For any S neighbor a of t use \(r,t,a,p(a)\). Its mark cannot be m. If it were m, choose one of the other two positions of the central triple, say y, different from a. Then \(r,t,a,m,y,t_y,t_x,x,r\) is an octagon. This case supplies at least two different marks.
* Otherwise r is isolated in \(F[U]\) with at least three S neighbors. Every S neighbor without a further S neighbor lies in X, and at most two neighbors have a further S neighbor. Thus \(A_r\) consists of exactly two sites b,c with further S neighbors. If b,c are adjacent, use \(r,b,c,p(c)\) and \(r,c,b,p(b)\). If they are not, choose their respective S neighbors \(b',c'\). They differ by the square. Their marks agree, say at n, by the four-step path through r. Moreover \(n=p(b)\) or \(n=p(c)\), since otherwise \(p(b),b,b',n,c',c,p(c)\) is a six-step path. Use \(r,b,b',n\). In all cases the terminal marks are in the mark set of \(A_r\), hence differ from m.

In either case no interior of these exits belongs to the original triple or U triangle, and any S site used by an exit has a mark other than m.

Two positions x,y of type C allow choosing exits at r,q with different terminal marks. If either is the first case, use its two choices. Otherwise use the disjoint mark sets of §4. The chosen exits have disjoint interiors and avoid each other's endpoints:

* Two rich-edge exits use different U dyads because r and q are not adjacent. Their final S sites have different marks.
* With a rich-edge exit \(r,t,a,p(a)\) and an isolated-rich exit \(q,c,c',p(c')\), we have \(a\ne c'\) by the marks. We have \(a\ne c\) because an isolated rich site with k at least three cannot share an S neighbor with t.
* With two isolated-rich exits the first S sites are in disjoint sets with no edge between them, and the final S sites have different marks.

Join the exits at m using the six-step path \(r,x,t_x,t_y,t_z,z,m\) and the two-step path \(q,y,m\). The resulting fourteen-step path between different marks is simple by the checks above. This excludes two sites of type C.

## 6. The last configuration

We must have exactly one site of each type. Take x of type A with S mate a, y of type B with rich r, and z of type C with rich q. Use a two-step exit \(r,b,p(b)\), with \(b\in A_r\) in the corresponding notation, and a three-step exit at q. If the latter has two different marked choices take one different from \(p(b)\); in its single-choice case the mark sets at r and q are already disjoint. If the q exit uses a U dyad, r is not its partner. If it goes via two S sites, the first belongs to the other set of §4. In either case the final S sites differ by the choice of marks. So these exits are disjoint. They also miss a, whose mark is m.

Use the connections \(r,y,m\) and \(q,z,t_z,t_y,t_x,x,a,m\). They are simple with only m in common and avoid both exit interiors. Their combination with the two exits has length
\[
                              2+2+7+3=14 .
\]
This contradiction completes the proof.

## 7. Locality and controls

[The explicit local transfer](absolute_radius_three.md#2-the-marked-test-is-local) gives a radius within which these choices can be made, hence the result can be used inside a much larger graph with exceptional sites. Its main estimate allows a set of centers at arbitrary degrees.

The [finite control](check_triangle_radius.py) and [receipt](check_triangle_radius.txt) test 1,806,551 connected U patterns with contact counts through six vertices, using the two- and four-step consequences on singleton assignments. They also replay the named price templates for each permutation of the central positions, including twelve final ABC paths. Those templates separate sites as in the written argument. They check lengths and simplicity at that stage, not the preceding general disjointness proof.
