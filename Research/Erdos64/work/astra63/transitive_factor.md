# Finite exclusion when the girth cycles are a factor in a cubic transitive graph

31 December 2026 UTC. Written argument and finite Python checks,
independent of any comparison minimum. The computational part is
not a formal verification.

**Theorem.** Let \(G\) be a finite connected simple cubic graph
of girth \(k\ge5\). If a vertex-transitive subgroup of its
automorphism group preserves a partition of the vertices into
\(k\)-cycles, then \(G\) contains a simple cycle of length a
power of two.

In particular the conclusion holds for cubic transitive graphs
with a unique shortest cycle at each site. Other girth cycles
may be present under the theorem's more general hypothesis.
Repeated neighboring polygons are allowed. The finite angular checks
below use [the uniform factor result](uniform_factor_index.md) and
[the small even length tests](low_even_pressure.md), specifically
the recorded index sets there and its periodic rule for 10. The
new verifier is [transitive_factor.py](transitive_factor.py) with
[receipt](transitive_factor.txt). Transitivity is used on the
original vertices. No lift from a general non-injective quotient
is assumed.

There is prior work in the 12-cycle case. In particular
[Gebendorfer's first-return theorem](https://doi.org/10.5281/zenodo.21444606)
treats bipartite cubic graphs whose only girth cycles are the
12-cycles of the factor, without needing transitivity. See also
[the girth-twelve census and structural paper](https://doi.org/10.5281/zenodo.21277743).
The theorem here permits additional girth cycles and does not
require bipartiteness. No priority claim.

## 1. Directed seams and repeated neighbors

Suppose a counterexample exists. Call the designated cycles of
the invariant partition polygons.
Each vertex has one seam to another polygon. A chord of a polygon
would give a shorter cycle. The chosen group preserves the polygons
and is transitive on **directed** seams, each uniquely specified
by its starting vertex. In particular all adjacent polygon pairs
have the same multiplicity. The case \(k=6\) is already excluded
by [the hexagon result](hexagon_parallel.md).

With any two seams between the same polygons, the two shorter
distances \(a,b\) between their ends obey \(a+b+2\ge k\). If
\(k\) is odd both are at least \((k-3)/2\). Three such contacts
require \(3(k-3)/2\le k\), so \(k\le9\). Multiplicity divides \(k\).
At 7 the only repeated multiplicity is seven, violating the
spacing. At 9 the only possible multiple is three with all gaps
three on both polygons, giving a forbidden octagon. At 5 all
five seams would go to the same polygon.
Any two consecutive ports must land at distance two by square
exclusion, so the complementary four-edge arc on the first
polygon gives an octagon. Multiplicity two is impossible at odd
lengths.

When \(k\) is even the lower bound is \(k/2-2\), so three
contacts require \(k\le12\). Beyond the hexagon result and
powers of two, only 10 and 12 need consideration. At 10 three
gaps of at least three allow no multiplicity dividing 10. At
12 three gaps of four on each side would give a cycle of length
ten. Thus any repeated multiplicity is two. By transitivity on
directed seams both endpoint distances are equal, to \(m=k/2\)
or \(m-1\).

The stabilizer of any polygon acts transitively on its vertices
and preserves cyclic adjacency. Its rotation subgroup has index
at most two, hence at most two orbits. In particular it contains
every even rotation.

In the latter distance case the neighbor pairs partition each polygon
into pairs at distance \(m-1\). This distance must be odd.
Otherwise even rotations force two partners at a socket.
Normalize the pair at 0 to \((0,m-1)\). Let \(P\) be the first
dyadic above \(k\). If \(P=k+4\), use both longer arcs across a
double to get \(P\). Otherwise \(P\ge k+8\) since \(4\mid k\).
Take the second pair \((j,j+m-1)\) where \(j=(P-k-4)/2\) is
even and \(2\le j\le m-4\), using \(P\le2k-4\). These pairs
visit two different neighbors. Use both seams of each pair with
the shorter arc at one neighbor and the longer at the other.
The two disjoint central arcs \(0\) to \(j\) and \(m-1\) to
\(m-1+j\) give one physical cycle of length \(k+4+2j=P\).

In the remaining case exchanging antipodes on every polygon
simultaneously preserves the graph, swapping the two seams in
each pair. The quotient by this involution has polygons of length
\(m\), a single seam per neighboring pair and degree three.
Here \(k\ge10\). It is a genuine two-sheeted cover, with distinct
images of the three edges at every vertex. Transitivity of the
chosen group descends because the involution is intrinsic to its
polygon partition. Each simple quotient cycle lifts to a simple
cycle of its own or twice its length, by following the two sheets
for one or two laps. Thus the quotient is dyadic-free and its
girth is exactly \(m\). Any shorter cycle would lift to a cycle
of length below \(k\). We can therefore work with single seams.

Write \(Q\) for the simple quotient on polygons. It is
arc-transitive and \(k\)-regular. In each polygon the neighbors
are indexed by \(0,\ldots,k-1\) at their actual contacts. Its
stabilizer acts by a transitive subgroup of the dihedral group.
The uniform factor
result reduces us to
\[
               k=10,12,14,18,20,22,24,26,28,30.
\]
Put \(m=k/2\). Write \(\partial(x,y)\) for circular distance on
the \(k\)-gon. At a turn of angle \(d\) the internal prices are
\(d,k-d\), with one unit per seam. Each simple quotient circuit
must have minimum lift length at least \(k\) and miss all
powers of two. This is the test `circuit`. Every choice visits a
polygon once, except where disjoint arcs at a repeated visit are specified.

## 2. Triangles

For a fixed ordered seam \(X,Y\) a triangle gives a record
\((i,j,c)\), the signed positions of the third neighbor relative
to the seam at \(X,Y\), and the angle at that third neighbor.
Positions are residues in \(1,\ldots,k-1\). If a triangle type
with angles \(a,b,c\) occurs, each distinct ordered permutation
of these three angles must occur at **this very seam**, by
transitivity on directed seams. Choose one record per permutation.
Distinct records have distinct third vertices and different
positions on both sides.

Two records make a quadrilateral with turns equal to their two
third angles and the two circular separations. There is another
necessary test using four of the channels between \(X,Y\), which
include the direct seam at positions \(0,0\). Pair the four
contacts consecutively in either of the two cyclic ways on each
side. If the two matchings on the four channels differ, their
union is a single cycle. The two arcs on either polygon are
vertex-disjoint, and all third vertices are different. Use their
actual arc lengths, one seam for the direct channel and two seams
plus either third-angle passage for each other channel. The
verifier tries all signed assignments under these tests.

No three-distinct-angle type survives. For a type \((a,a,b)\)
with \(a\ne b\), both positions at distance \(a\) from the incoming
socket are occupied, one with each order of the other two angles.
In particular \(a<m\). The lone angle \(b\) is odd or antipodal.
Otherwise even rotations force two distinct triangles at positions
\(\pm b\), since reversing the two contacts at the \(b\)-corner
preserves the ordered type there. Reversing the central seam then
requires two triangles of ordered type \((a,b,a)\), exceeding the
two available \(a\) positions together with \((a,a,b)\).

At a fixed central polygon the \(a\)-corners of this type force
a ring on each orbit of the step \(a\) among its neighbors. Orient
each ring edge toward the endpoint where that triangle has angle
\(b\). This is a consistent cyclic orientation since each neighbor
has one of each role. The turn between consecutive ring edges at a
neighboring polygon has angle in
\(\{\partial(a,b),\partial(a,-b)\}\). It is the **same** at all
neighbors by transitivity of the central stabilizer, as the two
ring edges there are intrinsic to the type. On every proper ring
segment of \(r\) edges close back by the two central spokes. Its
end angles are \(a,b\), its \(r-1\) intermediate angles are that
common value, and its central angle is \(\partial(0,ra)\).
Test also the whole ring. No mixed type survives.

An equilateral type \(a,a,a\) may occur once or twice at each
seam. Twice gives the same ring test with end angles \(a,a\)
and intermediate angle \(\partial(a,-a)\). Once gives a matching
on the central neighbors invariant under every even rotation,
so \(a\) is odd or antipodal. After choosing orientation its
matching is
\[
                         i\mapsto i+(-1)^i a\pmod k.
\]
Indeed the partner at 0 can be taken at \(a\), and even rotations
determine every pair. The only surviving doubled types are \(6\)
at \(k=18\) and \(8\) at \(k=24\), both giving **odd** lifts.

There is a stronger test for an odd single type \(a\). Use
two matched pairs \((0,a),(j,j+a)\) with \(j\) even on one
central polygon. All four positions are distinct. Each pair
gives an outside path consisting of three seams and two
independent turns at angle \(a\), one in each partner polygon.
There are four different partner polygons. Join the two paths
by any two disjoint arcs of the central polygon connecting the
pairs. In circular order these are one of the two choices of
matching consecutive positions. Each is an actual simple cycle.
The function `two_visits` tests these costs. For example at
\(k=24,a=7,j=2\), the central arcs of total length 20 together
with six seams and turns \(7,7,7,17\) give 64.

After this test the only odd single possibilities are \(a=m\)
at \(k=14,18,30\). There are no even singles at these lengths.
At 18 a simultaneous doubled type 6 is also impossible. Around a
central polygon follow the neighbor path
\(0,9,15,6,12,3\), using steps nine and six alternately. Closing
through the center gives two angles nine and five angles three.
Indeed each interior neighbor uses its antipodal triangle socket
and a socket at distance six from its central spoke. Taking two
of the five longer choices gives \(7+18+15+24=64\).

Thus whenever an even triangle exists it comes from the single
antipodal type and every edge belongs to exactly one triangle.
For \(k\ge18\) an even triangle is required by the small even
tests, **settling 20,22,24,26,28 immediately** and leaving 18
and 30. At 10,12,14 absence of an even triangle allows no
triangles at all except the possible single type \(a=6\) at 12.

## 3. Quadrilateral tests

For the remaining cases every edge belongs to at most one triangle.
No corner of a quadrilateral can use two edges of the same triangle.
Otherwise shortcutting that corner gives a second triangle on the
third edge. In particular in a quadrilateral
\(X,Y,R,L,X\), neither \(L\) nor \(R\) can be a common neighbor
of \(X,Y\).

Here is the finite necessary test for a cyclic signature of four
angles. At one fixed ordered edge \(X,Y\), every rotation and
reversal of the signature occurs. For a record with angle word
\((a,b,c,d)\) at \(X,Y,R,L\), let \(x,y\) be the signed positions
of \(L,R\) at \(X,Y\), relative to the central seam. Try both
possible signs independently. The records must satisfy these rules.

* If both positions coincide the angle words coincide. If just
  \(x\) coincides with the first position of a second record,
  the two \(R\)'s give a quadrilateral through \(Y,L\). Its
  angles at the \(R\)'s are the respective third entries, at
  \(Y\) the separation of the second positions, and at \(L\)
  a nonzero circular separation of the two fourth entries with
  some signs. Require at least one such signature in the current
  list. The rule with \(y\) coincident is symmetric.
* When both positions differ the two paths avoiding the central
  seam make a simple hexagon. There cannot be a cross coincidence
  between an \(L\) and another \(R\), by the common-neighbor
  observation. Test the four interior angles with the two
  separations at \(X,Y\).
* If \(a\) is even, rotate the polygon at \(X\) by \(-x\) to map
  the old \(L\) to \(Y\). Reading the translated quadrilateral
  backwards gives a required record \((a,d,c,b)\) with first
  position \(-x\). The second sign remains free. Similarly for
  \(b\) even require \((c,b,a,d)\) at second position \(-y\).
  Impose these conditions on the new records as well. Each
  missing requirement forces a new signed record, of which there
  are finitely many. A pending duplicate may reuse a record.

Start with signatures passing the physical test and the optional
triangle detours below, and delete those with no such assignment
until stable. This computation uses only necessary conditions.
An actual signature survives every deletion by induction, using
the actual simultaneous records at one edge.

### Independent triangle detours

In the single odd type case, call each selected triangle a face.
Around a quadrilateral the four faces of its edges are distinct.
Each face's third polygon is outside the quadrilateral. No two
can have the same third polygon. Otherwise some edge on the
quadrilateral between their two pairs of ends would give a
further triangle sharing an edge of a face. The same observations
hold on a pentagon **if it uses no matched corner**. Indeed a
third polygon on the pentagon other than either adjacent one
would be joined to an endpoint of the face at distance two on the
pentagon, again giving a different triangle there. Two disjoint
pentagon edges have an edge between their sets of ends.

On a circuit satisfying these conditions we may replace each
direct seam by the two seams via its third polygon, with either
passage there. At a visited polygon normalize the incoming pair
of ports to \(0,a\) by a rotation and possibly a reflection.
The prescribed outgoing port \(v\) avoids them, with alternative
\(v+(-1)^v a\). This normalization is possible by the invariant
matching formula, including when the incoming port originally had
odd index. With the two incoming and two outgoing choices the four
matrix entries are the actual sets of internal prices plus the
outgoing seam price, 1 or one of \(a+2,k-a+2\). Multiply matrices
by union and sumsets, taking the union of diagonal entries for
closure. This tests every simultaneous choice including adjacent
detours. Enumerate the local matrices consistent with the specified
turns, independently. One assignment must pass all these tests.
The code only requires this extra test for even quadrilaterals.

## 4. Using the terminal ranks for 18 and 30

Use the path and terminal notation of
[the small even tests](low_even_pressure.md). For clarity, take a
longest simple quotient path whose assigned turn distances are in
\([1,b]\), distinct within each run of at most \(r\), and with at
least one odd \(m-d\) per full run of \(r\). Read back from its
terminal \(T\), with \(u_0,u_1,\ldots\) the preceding sites. The
entering edge has index zero. Every permitted exit is blocked by
some distinct earlier \(u_i\). The required count of exits is
\[
                2\min(b-r+1,\#\{1\le d\le b:m-d\text{ odd}\}).
\]
Split exits by parity of the suffix lift back to \(T\), counting
zero in the even class. Two indices in the same class yield an
even lift on their intervening section closed through \(T\).
The positive even indices belong to the recorded \(E\), and
positive differences in either class to the recorded \(\Delta\).
The odd indices may be translated to start at zero. These are
exactly the input inclusions of that paper. No order comparison
is used.

No class contains three consecutive indices, since two triangles
would then share a seam. Rank one in the even class is impossible:
an equilateral triangle would require two equal successive
assigned turns. A rank-two even suffix needs a quadrilateral with
three consecutive distinct assigned distances at most \(b\).
In either class a difference two requires an even quadrilateral.

At 18 the quadrilateral list is empty. Exclude also the rank-three
even suffix. Its four assigned turns are distinct. If there is a
matched corner, shortcutting it produces an even quadrilateral,
since a face has even parity. Without a matched corner we can
apply the pentagon detour test of §3. No assignment survives.

There is one last restriction for four blocked ranks
\(i,i+1,i+3,i+4\) in one class. The two end pairs give triangles
of angle \(a\) and the middle pair gives an even quadrilateral.
Write its angles in order from \(T\) as \((u,x,q,y)\).
The three consecutive **path** turns at
\(u_{i+1},u_{i+2},u_{i+3}\) must be
\[
              p,q,s,\qquad p=\partial(a,\pm x),
                  \quad s=\partial(a,\pm y).
\]
All three are distinct and at most \(b\). Simultaneously enforce
the same assignments if these triples overlap, and the
distinctness rule across triples within distance less than \(r\).

Enumerating the two rank sets separately gives at 18 at most
zero positive even ranks and five odd ranks against six required
exits. At 30 the respective upper bounds are four and seven,
against twelve required exits. The triple restriction is material
at 30. The only possible eight odd ranks before imposing it are
\(0,1,3,4,6,7,9,10\). They force three successive triples that
cannot obey the seven-turn distinctness rule.

## 5. Length fourteen with an even triangle

At 14 with the single odd type the quadrilateral list is
empty. Form the incidence graph \(H\) with polygon vertices on
one side and faces on the other. Each face has three vertices,
each polygon has \(m\) incident faces. Distinct faces share at
most one vertex. There is no six-cycle in \(H\) since it would
give a new triangle using three different faces. There is no
eight-cycle since it would give a quadrilateral in \(Q\).
Thus \(H\) has girth at least ten.

Label the edges of \(H\) with bits so that the parity of a
cycle sum is the physical lift parity using direct seams at
the faces. To see this, color the ports within each polygon
alternately with bits. At a face the charge on a pair of its
polygons is one plus the two port colors of their seam modulo
two. The three pair charges sum to zero since \(3+3a\) is even.
They can therefore be represented as sums of bits at the three
incidences. Adding along the circuit gives the required parity.

Choose a shortest zero-sum cycle \(C\) in \(H\), of length \(2n\).
There is one since a longest path has an end with at least three
neighbors on it, giving a theta, whose three cycles have total
charge zero modulo two. In the direct lift of \(C\) the \(n\)
polygon vertices are distinct. We want to permit detours through
the third polygon of each face. The only possible conflicts are
a third polygon already on \(C\), giving a one-edge chord in
\(H\), or two faces whose third polygon agrees off \(C\), giving
a two-edge shortcut.

**At most one such shortcut exists.** Each shortcut with either
arc forms a strictly shorter cycle since both arcs have length
at least eight by girth. So each shortcut changes the charge by
one compared to its arc. If two have all ends and interiors
disjoint, in the noninterlacing case replace the two disjoint
arcs to obtain a shorter zero-sum cycle. In the interlacing case
each of the two ways of completing them by disjoint consecutive
arcs gives a zero-sum cycle. Indeed the endpoint bits obtained
by cumulative charge around \(C\) cancel and the two changes
sum to zero. The shorter completion has length at most \(n+4<2n\).
Three faces cannot use the same outside third polygon, since
among three incidences to that polygon two have equal charge
after adding their endpoint bits on \(C\), giving a shorter
zero-sum cycle. Two chords meeting at a polygon of \(C\) give a
shorter zero-sum cycle using the arc between their face ends
avoiding the common polygon. The omitted arc has length at least
18 by girth applied to the two chords. Each face has only one
third polygon, exhausting the possible intersections.

With no shortcut freeze one face direct, with one chord freeze
its face, and with one two-edge shortcut freeze both faces
involved. All other detours now have private supports. We thus
have either one string of \(n\ge5\) polygon turns between direct
faces, or two strings each of at least four turns, since the
shortcut spans at least eight edges of \(H\) on either side.
Use the matrices of §3, starting in state 0 and ending in
state 0. A string charges each visited polygon and the following
face passage, up to and including its fixed final unit seam.

The function `short_match` verifies all such strings by a finite
recursion. Each direct-to-direct string has fixed parity because
switching at one face changes both adjacent turns by odd parity
and adds an even gain on the seam. For all two-turn strings
the maximum is at least twice the minimum and successive gaps
are at most \(k-2\), checked directly with both boundary faces
fixed. The same gap bound applies to one turn, where the maximum
minus twice the minimum is at least \(-(m+1)\).

When any prefix with fixed boundary seams offers a step-two
interval \([l,u]\) of width at least \(k-4\) and
\(u-2l\ge k+2\), the whole case is settled. Split the rest of
that string and the possible other string separately into pairs
and at most one singleton each, fixing group boundaries direct.
By overlap at step two their sumsets extend the interval from the
sum of the lower ends to the sum of the upper ends. The two
possible singleton losses are paid by \(k+2=2(m+1)\).
The full interval is even and reaches a doubling, hence contains
a dyadic.

For prefixes without that certificate keep both possible final
states as sets of exact lengths. Append every allowed matrix and
merge identical rows. The list becomes empty at step eight.
Every noncertified row of length at least five
with even direct total already gives a forbidden length or
short cycle. Also every pair of noncertified rows of length at
least four gives a forbidden length or short cycle when their
direct total is even. These checks exclude \(C\).

## 6. The smaller lengths without an even triangle

At 10 and 14 there is then no triangle, and at 12 the only
possible triangle type is \(6,6,6\) once per seam. Apply the
quadrilateral test without detours. At 12 and 14
there is one extra signature to remove before the final tests,
\((2,2,2,2)\) and \((1,2,5,2)\), respectively. Write it in order
as \((a,2,c,2)\). At a central corner of angle two, index the
two neighbors of the quadrilateral by 0 and 2 with respective
angles \(a,c\), choosing orientation as needed. Rotate by step
two twice to obtain the next two adjacent copies. The opposite
sites of these copies are off the central neighborhood since a
triangle at an edge of a quadrilateral is impossible. They are
distinct. At 14 coincidence would give two start neighbors with
angle one opposite each other in a quadrilateral, absent from
the initial list. At 12 two copies would give a quadrilateral
using two of their neighbor positions at distance four, also
absent from the initial list.

Thus the chain of these two-edge passages through the opposite
sites has internal turns of one common angle in
\(\{\partial(a,c),\partial(a,-c)\}\) excluding zero, by using
the same rotation each time. Closing two or three successive
passages through the center with that many intermediate angles
two gives a forbidden circuit for every possible common angle,
as checked by `extra_fan`. At 12 the remaining two
signatures are \((3,6,3,6)\) and \((6,6,6,6)\).
If the triangle type \(6,6,6\) occurs, every angle six uses
both seams of a triangle at a corner, impossible on a
quadrilateral. But the small even tests require an even triangle
or quadrilateral.

At 10 the sole quadrilateral signature is \((5,5,5,5)\).
Use the prescribed periodic turns \(1,2,3,2,3\) of
[the 10-cycle test](low_even_pressure.md#4-the-shorter-exceptions-at-10-and-14).
At a blocked terminal either an even suffix or the even middle
circuit through both exits has order at most four. An ordinary
suffix uses at least one assigned distance. In the middle case
the terminal angle is two or four. Both contradict the signature.

At 12 without triangles, positive even ranks are at most a
singleton from \(\{5\}\). Indeed ranks one and two fail, the
latter since an even suffix there requires three different
assigned angles. Three odd ranks after translation can only be
\((0,2,4),(0,2,5),(0,3,5)\), by \(\Delta\) and the triangle
exclusion. There cannot be four. To reach the required four exits,
rank five is needed. Its suffix uses six consecutive assigned
angles and one arbitrary angle. Enumerating the valid words,
the pair of terminal distances (the rank-five distance, the other
available distance) must be \((4,1)\) or \((5,1)\). The final
three previously assigned turns are distinct and include an odd
distance, so the two remaining distances are exactly the available
ones. With rank five taking position \(x\) by reflection, the
three odd exits have positions \(-x,1,-1\). For each ordering
and odd rank triple, enumerate the assigned turns strictly
between its extreme ranks. The three even circuits through pairs
of odd ranks must all pass, with the outer pivot angle at either
extreme unchanged, and the two angles at the middle pivot
separated by its assigned turn in some orientation. The finite
test `no_twelve` finds no such choices.

### The antipodal relation at 14

After that deletion there are twelve residual quadrilateral
signatures. Each has one
or two angles seven. When there are two, they are opposite and
the other two angles are unequal and different from seven.

At a polygon \(U\) partition its fourteen neighbors by the next
polygon reached on continuing through that neighbor at distance
seven. By transitivity the common class size \(s\) divides 14.
Two distinct members of a class give a quadrilateral with two
opposite sevens, with the other corners at \(U\) and the common
target \(W\). The same two members belong to one class at \(W\),
with target \(U\). Class size two would make the angle between
the two members the same at both poles by transitivity on the
ordered seam to either member.

For size seven, rotation by two fixes both classes setwise, so
they are the two parity classes. Since it also fixes \(W\), the
induced bijection of the seven common neighbors in the two
coordinate systems takes a rotation by two to a seven-cycle
in the dihedral action at \(W\). Thus it induces a permutation
of the three distances \(2,4,6\). This permutation is an
involution. Indeed the stabilizer of a common neighbor contains
an element sending \(U\) to \(W\), hence interchanging them by
antipodality, and therefore interchanging the two angle
measurements. Some distance is fixed, again impossible.
For size fourteen each pole has a unique straight target, with
the same entire neighborhood. Taking an edge and both straight
targets gives a quadrilateral with four sevens. Its four vertices
are distinct because a straight target shares the neighborhood
of its pole and is different from it. Hence \(s=1\).

The remaining quadrilaterals have type \((a,b,7,b)\) with
\[
                         (a,b)=(1,6),(3,2),(3,6),(5,4).
\]
Each seven-turn occurs in exactly one quadrilateral if any such
quadrilateral exists. It occurs at least once by transitivity.
If two different opposite sites close the same seven-turn,
deleting the common seven-corner from the picture leaves
another quadrilateral through these two opposite sites. Its
angles there are the two \(a\)'s, both less than seven. The
other two angles are circular separations of sockets at even
distances \(b,b'\) from the same spoke and are therefore even.
This leaves no seven. This proves
uniqueness. All the quadrilaterals now have one common type by
transitivity on seven-turns.

At a fixed central polygon \(U\), successive neighbors at step
\(b\) have a quadrilateral through \(U\) with angle \(b\) there.
Indeed \(b\) is even and both signed positions must occur by
even rotation. Each pair occurs just once. There are seven
seven-turns per site and one per quadrilateral, so by double
counting and transitivity there are fourteen \(b\)-corners per
site, exactly the number of these pairs. At each neighbor the
two incident quadrilaterals in its step-\(b\) ring have roles
\(a\) and seven, one each by uniqueness at the seven-turn on
the central spoke. Orient ring edges consistently toward the
seven-end. The intermediate site completing each pair to a
quadrilateral is off the central neighborhood by triangle
exclusion. These intermediate sites are all distinct, since each
is the straight target from \(U\) through the corresponding
seven-end and \(s=1\). Thus a proper segment of \(l\) ring
edges gives a genuine circuit through \(U\), with angles
\[
         \partial(0,lb),\ a,\ 7,\quad
         l-1\text{ copies of }7-a,\quad l\text{ copies of }b .
\]
The test `no_fourteen` finds a forbidden circuit in every type.
This excludes all quadrilaterals, contradicting the required
short even circuit.

This finishes the theorem. It leaves the case without any such
invariant partition. At girth three, in a square-free
cubic transitive graph, the triangles are disjoint and contraction
gives a strictly smaller cubic vertex-transitive graph. Two seams
between the same triangles would give a square, and a dyadic
quotient cycle lifts by using one edge inside each triangle.
Thus in a least-order cubic transitive obstruction every edge
lies on a shortest cycle. Otherwise by transitivity each vertex
would have an edge on none, and its other two edges would be the
only possible passage of a shortest cycle there, forcing a
partition into shortest cycles.
