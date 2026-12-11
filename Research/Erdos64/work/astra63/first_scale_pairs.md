# First-scale lengths with common endpoints

**Written comparison, 11 December 2026.** Use the setting of
[short returns](short_return_core.md). In particular \(T\) is the
union of the short exterior paths, \(D\) is the first dyadic
above \(d-2\), and any path with distinct ends on \(T\) and interior
in a component \(W\) of \(R-V(T)\) has length at least
\[
 d=D-6M^2-2r+2,\qquad d-2>D/2.
\]
Here and below these paths have at least one vertex in \(W\).
Call such a path an ear. Suppose \(W\) is **clean**, meaning
all its vertices have degree at least three in \(H\). This includes
all components in the cubic case and all but at most one otherwise.

We obtain a first-scale alternative. Either there is a large
collection of disjoint paths in a specified graph on this side,
or many pairs of feet have **two consecutive ear lengths** at
the scale \(D\), with the same two feet for both lengths.
For only two feet the conclusion takes a stronger form with
three lengths and an alternative involving a single long ear.

## Two feet, without any order bound

Suppose \(W\) has just two neighbors \(c,c'\) on \(T\). Let \(e\)
count how many of these feet send exactly one edge into \(W\).
Then either some ear has length at least \(2D+e-2\), or the ear
lengths include all three integers
\[
                      D+e-2,\quad D+e-1,\quad D+e.
\]
In this latter case the complementary graph \(H-W\) cannot have
a \(c\)–\(c'\) path of any of the lengths
\[
                       D-e,\quad D-e+1,\quad D-e+2.
\]

Indeed keep \(W\) with both feet and the edges to them, with
no edge between the feet. Strip the \(e\) leaves, using the
neighbor inside \(W\) instead of a stripped foot as its new
representative. The two resulting representatives are distinct
since \(d>2\). In the resulting graph \(K\) both have degree at
least two, and all other vertices have degree at least three.
Since \(K\) is a smaller dyadic-free subgraph of the minimum
one-defect graph, both representatives must have degree exactly
two. In particular a retained foot sends exactly two edges into
\(W\). Every path between representatives becomes an ear upon
restoring the stripped edges.

Identify the two representatives, add a direct edge, or add a
two-edge path, in separate comparisons. Their distance at least
\(d-e>2\) prevents any loop, duplicate or common-neighbor loss.
These graphs are smaller than \(H\) even with one new vertex,
because all internal sites of the chain are omitted. Each has at
most one bivalent vertex and every other degree at least three.
A forced dyadic must open between the two representatives. In
the identification comparison a passage entering and leaving
the same preimage would already have been a cycle in \(K\).
Thus there are ears of lengths
\[
                        L_i+e-i,\qquad i=0,1,2,
\]
where each \(L_i\) is dyadic. As their lengths are at least \(d\),
each \(L_i\ge D\). Either some \(L_i\ge2D\), giving the long
alternative, or all are \(D\). In the latter case a complementary
path of any of the three indicated lengths closes with the
corresponding ear to give a simple cycle of length \(2D\).
Even without an upper length bound the complement has no positive
path length of the form \(i-e\), as the corresponding ear
would close to \(L_i\).

## Many feet and the disjoint-path alternative

For general \(W\) make the same graph \(K\). Keep all feet
with at least two edges into \(W\), retaining only their edges
into \(W\), and strip each singly attached foot. Write \(p_c\)
for the representative of foot \(c\), and \(e_c\) for 1 if it
was stripped and 0 otherwise. The representatives are distinct.
No site of \(W\) sees two feet, since a two-edge ear is impossible.
Thus \(K\) has minimum degree at least two, and all bivalent
vertices belong to the representatives. Let \(Z\) be this set
of bivalent representatives, with \(m=|Z|\ge2\) by minimality.

For distinct representatives, a simple path between them, extended
by their two possible stripped edges, reaches from foot to foot.
It splits at intermediate retained feet into ears. Thus its length
is at least \(d-2\), and at least \(2d-2\) if it contains an
intermediate foot. Define \(J\) to be the maximum total number
of vertices covered by pairwise vertex-disjoint paths in \(K\)
with distinct ends in \(Z\). Each such path has at least one edge.
Internal visits to unused representatives are allowed.

**Claim.** Either \(J\ge2D\), or the graph on \(Z\) joining
\(p_c,p_{c'}\) when there exist ears of **both** lengths
\[
          D+e_c+e_{c'}-1,\qquad D+e_c+e_{c'}
\]
hits every matching covering all but at most one member of \(Z\).
In particular in the latter case some single foot has at least
\(\lceil m/2\rceil\) partners of this kind. For \(m=3\) all
three pairs work. The inequality \(|V(K)|<2D\) suffices for
this conclusion, but is not required.

Take any such matching. For each pair independently either identify
the two representatives or join them with an edge. The distance
bound ensures the graph is simple and no other degree is lost.
The resulting smaller graph has at most one remaining bivalent
vertex. In a forced dyadic cycle count as changes the inserted
edges actually used and the mergers actually crossed, meaning
the two incident edges in the cycle belong to different preimages.
A noncrossing visit at a merger can simply be lifted at its one
preimage. At least one change occurs, since otherwise the cycle
lifts unchanged.

Opening the cycle at all changes leaves vertex-disjoint paths in
\(K\) with distinct ends in \(Z\). The matching uses distinct
vertices, and the cycle was simple, so there is no repetition
when noncrossing visits are restored or crossing sites are split.
The length of the cycle is the sum of path lengths plus one per
used inserted edge, at most the total vertices covered. Under
\(J<2D\) this dyadic is less than \(2D\), yet greater than
\(D/2\) by the path distance bound. Hence it is \(D\).
Two changes would already give length at least \(2(d-2)>D\).
With just one change the intervening path cannot use any
intermediate foot, since \(2d-2>D\). Thus one matched pair
supplies the precise ear length corresponding to its change.

If every pair in the matching missed at least one of its two
lengths, choose the operation for a missing length at every pair,
a contradiction. This proves the matching assertion. For the degree
bound, suppose the complement of the asserted graph had minimum
degree at least \(\lfloor m/2\rfloor\). It would have a matching
missing at most one vertex. Indeed in a maximum matching leaving
two vertices \(v,w\) uncovered, those vertices have no unmatched
neighbors. Every matched edge sends at most two incidences to
\(v,w\), since three would permit augmentation. Thus their
degree sum is at most twice the number of matched edges, at most
\(m-2<2\lfloor m/2\rfloor\), impossible. Taking complements
gives the claimed degree.

## Where such pairs can occur

For any pair with the two indicated ears put \(e=e_c+e_{c'}\).
Take **any** two disjoint paths in \(T\) joining \(x,y\) to
\(c,c'\) in either order, allowing trivial paths, and let \(z\)
be the sum of their lengths. At least one choice exists by the
short-return theorem. Then
\[
               z>r+D-P-C+1-e> (r-7C+3)/2-e,
               \qquad C=M^2 .
\]
Indeed the entire integer interval
\([P-r+C+z,Q-r-C+z]\) occurs between \(c,c'\) in \(H-W\),
using those two tails and the independent chain choices. Its
upper end is greater than \(D+2\) by \(Q>2D-6C+1-r\) and
\(D\ge512(C+r)\). It cannot contain \(D+1-e\), which would
close to \(2D\) with the shorter ear. This proves the first
inequality, and \(P-D<(5C+r-1)/2\) proves the second.
For the three-length conclusion the constant \(1-e\) can be
replaced by \(2-e\), improving the final lower bound by one.

In particular, two such feet on a shortest exterior return are
at separation strictly less than \((r+7C+1)/2\) along it, by
taking the portions at its ends as the disjoint tails. A pair
farther apart in the two-foot case therefore forces a long ear.
The large disjoint-path alternative is a statement about a
collection, with no assertion that its members can be joined
to form a cycle.
