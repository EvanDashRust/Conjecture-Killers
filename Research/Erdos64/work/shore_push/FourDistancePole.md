# A 3-connected capped two-pole of distance four forces a longer path or a short dyadic

Let H be a finite simple graph with terminals s,t of degree two and all other vertices of degree at least three. Assume H+st is 3-connected and dist_H(s,t)=4. If every simple s–t path has length at most eight, H contains a physical simple cycle of length four or eight. There is no upper-degree assumption. In particular the longest terminal path in a dyadic-free H has length at least nine.

Suppose that H avoids both cycle lengths. Choose a longest terminal path P with length b, where 4≤b≤8. ThreeRimFeet.md proves that a cycle disjoint from P has length at most b−4−2≤2: in the 3-connected cap there are three disjoint rim-to-P links, and the comparison of their three reroutes gives that bound without using any excluded cycle length. Hence every outside component is a tree. Each tree has at least three distinct path neighbors (feet) by 3-connectivity.

Consecutive feet have gap at least three. A gap of one allows a longer reroute through the tree, while at gap two longestness forces their nonempty contact sets to consist of the very same singleton, giving a physical square. Thus four feet would span at least nine, beyond the length of P. Every tree has exactly three feet I<J<K, with contact sets A,B,C in the tree. Put m=min dist(A,C), M1=max dist(A,B), M2=max dist(B,C), E=M1+M2−m. Replacement of each neighboring rail interval forces J−I≥2+M1 and K−J≥2+M2. The extreme shortest reroute saves K−I−m−2≤b−4≤4. Consequently E≤2.

If m>0, every leaf of a nonsingleton tree lies in B: it must see two distinct rail feet and cannot see both extremes. Fix x∈A,y∈C realizing m. For any two leaves u,v in B, order their projections onto the path x–y so u projects before v. Then M1+M2−m≥dist(x,v)+dist(u,y)−m≥dist(u,v), by the tree distance formula. Thus the diameter is at most two. If m=0, select z∈A∩C. Every leaf other than z must be in B, since a different site in A∩C would make a square with z. Every such leaf has distance at most min(M1,M2) from z. Again all leaf-to-leaf distances are at most two. A tree of diameter two with at least three sites has two leaves with the same tree neighbor. Their sets of rail neighbors must be disjoint to avoid a square, yet each would need two of the same three feet. Thus the tree is a singleton or an edge.

A singleton gives m=0 and K−I≤6. The gaps force equality and the singleton plus this six-edge rail interval forms an octagon. For an edge x–y the two ends must each see exactly two feet, with exactly one shared foot, by square-freeness. If the shared foot were an extreme, the other extreme would share one contact there, giving m=0 and again a six-edge interval closed by two edges. Therefore J is the shared foot, I and K are the private ones, and the component consists exactly of Ix,xJ,xy,Jy,yK up to reversing x,y. Now m=1 and K−I≤7. The gap pair is precisely one of (3,3),(3,4),(4,3). Moreover K−I−3≤b−4. At most one tree of a given feature can occur, since a duplicate makes a square at I,J.

The only remaining edges off P are its chords. A chord of span g has saving g−1≤b−4. The physical cycle with the rail interval excludes g=3. Consequently the only possible spans are 2,4,5. This completely lists the graph features to check. At b=8 they consist of 16 possible chords and seven possible two-vertex trees.

Two separate checks show that these features cannot be chosen to meet all path-site degree requirements while avoiding physical squares and octagons. Each rail site must meet a feature; at either terminal at most one extra edge may occur. The first checker adds features at a deficient rail site. The second fixes the entire labelled union, enumerates the feature sets needed for each simple square and octagon, and uses these as conflict clauses. A pair of features touching the same terminal is another conflict. At b≤7 pair conflicts suffice. At b=8 the four degree covers reached by the pair-only branching each already contain an explicit three-feature octagon. Adding three-feature conflicts eliminates all possibilities in 365 mask states. These tests do not presume that an arbitrary chosen feature subset is itself 3-connected.

| b | possible features | smallest conflict arity needed by second checker | feasible covers |
|---|---:|---:|---:|
|4|0|2|0|
|5|4|2|0|
|6|5|2|0|
|7|12|2|0|
|8|23|3|0|

Executable checks are forest_four_features.py and forest_four_conflicts.py. FourDistanceForest.lean encodes the five finite feature families and the implication from site coverage to either an endpoint overload or a labelled physical square/octagon, with explicit checked conflict witnesses.

## Independent distance-from-terminal consequence

In any dyadic-free H with 3-connected cap, let v be internal, a=dist_H(s,v), c=dist_H(v,t), and b the longest terminal length. If a or c is a dyadic of size at least two, then b≥a+c+1. For example if b=a+c and a is dyadic, every s–t path through v must have two geodesic halves. For every internal w distinct from v, the 2-connected cap minus w contains a simple cycle through v and virtual edge st (subdivide the edge and apply the two-vertex common cycle property). This gives a geodesic s–v avoiding w; t can likewise be avoided. By vertex Menger in the shortest-path DAG, two internally disjoint length-a geodesics exist, making a forbidden 2a-cycle. The argument with c is identical.

If d is the dyadic terminal distance and b≤2d, every site consequently belongs to the union of the two closed terminal balls of radius d−1. Their intersection contains the d−1 interior sites of a geodesic. For cubic H this gives |H|≤2(2^d−1)−(d−1). At d=4 this independently bounds the even order by 26, within the existing exhaustive two-defect cubic check.
