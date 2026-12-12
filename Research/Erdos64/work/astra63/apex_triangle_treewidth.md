# A triangle-free graph of treewidth four with one extra vertex

**Finite computer-assisted lemma.** Let \(F\) be a finite simple
triangle-free graph of treewidth at most four. Obtain \(J\) by joining
one extra vertex \(z\) to any subset of \(V(F)\). Triangles through \(z\)
are allowed and its degree is unrestricted. Suppose \(J\) contains
no simple cycle of length 4, 8 or 16.

1. If a width-four decomposition of \(F\) has a designated bag \(B\)
   and every vertex of \(F-B\) has degree at least three in \(J\), then
   \(|V(F)|\le19\).
2. For any \(Q\subseteq V(F)\) with \(|Q|\le1\), if every vertex of
   \(F-Q\) has degree at least three in \(J\), then \(V(F)=Q\).

The second assertion uses a singleton or empty root bag, obtainable
by attaching it at a bag containing \(Q\). In particular a finite set
of ordinary sites with all incidences retained cannot be trapped
behind one ordinary site and one extra vertex. That extra vertex
may also be isolated.

## Replay

Run the [checker](apex_triangle_treewidth.py) from this directory with
Python 3.10 or later. It imports the path-combination routines in
[VerifyTreewidthFour.py](../../outputs/VerifyTreewidthFour.py).

~~~text
python3 apex_triangle_treewidth.py
CLOSED targets (4, 8, 16) shapes 435 states 1227 factors 410 joins 502660 placements 38540 legal 9276
acyclic rules 3330
ordinary order by nonisolated ordinary slots [(0, 0), (2, 4), (3, 10), (4, 18), (5, 18)]
ordinary order including unused root slots 19
~~~

## Why the test covers every graph in the lemma

Use the [ordinary treewidth procedure](width_structure.md#instantiation-and-replay-at-treewidth-four)
with five ordinary slots and the extra vertex in a permanent sixth slot.
Its degree field is the constant 3 and has no acceptance condition.
Canonicalization compares only permutations of the five ordinary
positions, with the sixth position fixed even in degree ties.
Every placement at a join also fixes that position.

Delete all edges internal to \(B\cup\{z\}\). This changes no required
degree outside that set. Root the decomposition at \(B\), include \(z\)
throughout and assign each remaining edge to the first forget of one
of its ends. Change one vertex at a time, padding spare positions
with isolates. At a forget add any star from the forgotten vertex
to the remaining bag, requiring the forgotten degree to reach three.
There are no edges internal to the surviving bag. In particular a
spoke is added when its ordinary end is forgotten. Join children by
identifying their bags with interiors disjoint. The result of one
forget is called a factor. Each child contributes a union of factors,
so associativity permits adding one factor at a time.

Each matching of bag endpoints with a disjoint set of internal bag
vertices records all possible total lengths through 16 of systems of
vertex-disjoint nonempty paths. There are up to three paths. Splitting
by edge ownership gives a system in each operand. The union procedure
allows shared endpoints, requires internal positions unused on the
other side, and concatenates at every shared endpoint. A closed
component tests a dyadic only when it is the entire nonempty union.
Every simple cycle using both operands has this form. Forgetting
disallows a path end there and erases an internal-position flag there.
These operations include the added star as an operand.

A join cannot create a triangle, since a path between two different
bag vertices on either side needs at least two edges. At a forget,
two edges of the new star cannot complete a triangle because there is
no prior edge between their other ends. A new ordinary edge \(xy\)
by itself makes an ordinary triangle exactly when an old path of length
two joins its ends. The middle vertex is off the bag, hence ordinary.
Thus the sole extra prohibition tests the length-two bit for that
endpoint pair with empty internal bag set. No edge to \(z\) receives
this prohibition.

The closure tests every nonempty state against every factor, including
all distinct placements of the factor. For speed it indexes forbidden
and present bits by the same pair of path shape and total length.
A new placement excludes all earlier states forbidding any of its
present bits. A new state excludes all earlier placements containing
any of its forbidden bits. These are precisely the ordinary disjoint
mask tests. A nontrivial derivation of the empty state is tested too.

All predecessor rules enter the order calculation, even for a result
already seen. The empty seed has zero forgotten sites, a forget adds
one, and a join adds the two numbers. The acyclic dependency check
therefore bounds the number of forgotten sites by the recursive
maximum. The table adds the nonisolated ordinary slots. Restoring
at most \(5-i\) further ordinary sites in a root with \(i\) nonisolated
ordinary slots gives the bound 19. With at most one such slot the
only possible state is the seed, which has no nontrivial derivation.
