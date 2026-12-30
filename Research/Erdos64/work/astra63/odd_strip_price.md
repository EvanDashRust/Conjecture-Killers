# A simultaneous charge for opening one track of many reverse ladders

30 December 2026 UTC. A weighted application of even edge
sets to the bounded-prefix occupied bank. External paths
may share arbitrary vertices and edges. Only a *single
forced passage* in a simple circuit needs many verified
slot choices. The claim does not assert that the entire
even edge set lifts as one physical cycle.

## 1. A finite inequality

Use a genuine logical opening and its independent whole
slots. Write \(d_e,p_e\) for their physical minimum and
maximum. Every simple logical circuit lifts to actual
simple cycles for all its slot choices, none dyadic.
Use the [ordinary estimates](rigid_width_exit.md#2-a-bounded-number-of-real-splits)
with absolute \(\gamma,\beta>0\): each nonbare slot has
\(p_e-2d_e\ge\gamma p_e\), cardinality minus one at least
\(\beta p_e\), and a unit change.

Take a simple logical circuit C with \(d(C)=O(M_0)\),
writing \(d\) additively for minimum costs. Use any
collection of mutually disjoint closed **strips**.
Each consists of two disjoint intervals of C equipped
with an ordered list of rungs \(x_j,y_j\),
\(1\le j\le n\), joining the two intervals by
proper logical C-ears. The rung interiors are disjoint
and the tips are distinct. The intervals run between
the two extreme rungs on each side. They have cyclic
order
\[
             x_1,\ldots,x_n,\ldots,y_n,\ldots,y_1 .
\]
Thus the exterior of a strip on C consists of two
open complementary arcs, one between the two rank-one
tips, the other between the two rank-n tips.
Every strip uses all its indicated logical vertices
as a closed set, including rung interiors. These sets
are disjoint across strips. All tests are in the
opening without the marker.

Fix a common scale D and constants \(c_0>0,C_0<\infty\).
On each rung the sum W of nonbare maxima is at least
\(c_0D\), the individual slot maxima are at most \(C_0D\),
and the number of bare steps is at most \(\gamma W/4\).
For each strip s of size \(n_s\) present a simple
logical path \(Q_s\) between the two complementary arcs
of that strip, missing its closed set entirely.
It may otherwise use C, cross other strips and interfere
with any or all other witnesses.

Assume that from **each internal vertex of each rung**
one can reach one of that rung's tips along it at
minimum cost at most B. There is no requirement on direct
chords. A path with prefinal minimum bill bounded by
B has this property. Then, for a sufficiently large
constant \(k_0=k_0(c_0,C_0,\gamma,\beta)\), if
every \(n_s\ge k_0\) one has
\[
            D\sum_s n_s
              \le C_1\left(d(C)+\sum_s(d(Q_s)+2B)\right).       \tag{1}
\]
In particular \(C_1\) need not depend on the congestion
of the witnesses or their logical lengths. One can
choose a different path independently for each strip.
We give the proof since pricing arbitrary disjoint
zigzags without arranging a closing circuit would be
insufficient.

## 2. Make the witnesses miss the other active strips

For each \(Q_s\), record all its visits to C together
with those to rung interiors of any other strip.
For the latter, append in thought a chosen path back
along that rung to a tip at minimum cost at most B.
Assign to each visit the side of its resulting C site,
namely the complementary arc of s containing it.
This is well defined by disjointness. Use the same
chosen tip on every visit to one rung if both ends
are cheap. In detail if the start of a prefix is
the cheap end for all interior sites, use that end
throughout.

Take two successive recorded visits assigned opposite
sides. Extend their intervening portion back to C by
the indicated paths, erasing loops in the resulting
walk. This includes the case when both visits use
the same rung with different choices of tip. There
is no other C visit, and the endpoints are distinct
as they lie on opposite sides. The resulting link
\(L_s\) has minimum cost at most \(d(Q_s)+2B\).
It misses every strip except the at most two strips
of the endpoints or of their extensions. In particular
it still misses its own strip. All occurrences of
C between the two sides of s must leave C somewhere,
so no one C edge alone can serve as this link.


Keep a subfamily of at least one fifth of the total
weight \(\sum n_s\), so that no such link meets
any retained strip. Indeed each s points to at most
two other strips it hits. Every induced undirected
subgraph has average degree at most four, so it can
be colored in five colors. Take a heaviest color.
Links of the retained family can still meet one another.

## 3. Opening a single track

For a retained s take \(L_s\) together with either C
arc between its endpoints. This is one logical circuit.
At every retained strip t the link misses both rails
and all rungs. The C arc uses each of the two rails
either wholly or not at all. At its **own** strip s,
exactly one of the two rails is used, because the
endpoints are on the two different complementary arcs.

Independently include each such circuit with probability
one half and take symmetric difference in the logical
edge set. All degrees are even. Each retained strip has
two bits indicating use of its two rails, and their sum
modulo two is fair: its own circuit toggles that sum.
Thus with some choice the strips where exactly one
rail is present have total weight at least
\(\sum n_s/10\), with the sum here over the original
family. This does not require these bits to be independent
between strips.

At every such strip the used rail runs between its
two extreme tips. Its entrance and exit edges outside
the strip are present, since its ends have even degrees
and have no other possible incidence in the symmetric
difference. No external edge in that set touches
the unused rail, including its ends: at each such
end at most one external C edge is available and the
degree is even. No rung interior has any incidence in
the set. These facts also hold when two strips are
consecutive along C.

Replace that one rail by the zigzag starting on
the used side and crossing at ranks \(1,\ldots,
2\lfloor n_s/2\rfloor\), following the consecutive
rail segments between crossings. After the final
crossing continue on the original side up to rank
\(n_s\), if necessary. This is a simple path with
the old ends: ranks increase between rungs, and each
rung is used only once. The two rail intervals are
disjoint and the only original edges retained at
the strip are the entrance and exit. Thus there are
no new repeated vertices except the existing
attachments to the exterior. The replacements are
simultaneous on all these strips. The resulting
logical edge set is even and each vertex of each
inserted zigzag has degree two there.

## 4. Counting the price

Decompose the resulting even set into edge-disjoint
simple circuits, ignoring isolated vertices. Repeated
vertices between different circuits are harmless.
At vertices of degree two both incident edges must
lie on the same circuit. Consequently every inserted
zigzag occurs **in full** on a single circuit, which
uses at least \(k_0-1\) inserted rungs. This is
why using XOR at the shared exterior vertices is
permissible even when one of them is a hub. No
individual physical cycle is required to revisit it.

On any circuit containing inserted rungs let W be
the total maximum of their nonbare slots. Let r be
the number of such rungs. Then \(W\ge c_0 rD\)
and their bare translation is at most \(\gamma W/4\).
By the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test),
varying all those nonbare slots independently
gives a true integer interval losing \(O_{\beta,C_0}(D)\)
at its two endpoints from the full hull, once
\(k_0\) is sufficiently large. Indeed excess
cardinality sums to at least \(\beta W\), individual
diameters are at most \(C_0D\), and each slot has
difference gcd one. Fix all other circuit slots at
their true minima, of sum d. The upper endpoint
minus twice the lower endpoint is at least
\[
                         3\gamma W/4-d-O_{\beta,C_0}(D).
\]
Since this is an interval of simple physical cycle
lengths and misses every dyadic, the expression must
be negative. Hence \(d\ge\gamma W/2\) for sufficiently
large \(k_0\). The growth of \(k_0\) here does not
use the witness costs.

Sum over the circuits. Every edge charged to d
is a C edge or belongs to a retained link, and
is charged only once. Every active strip supplies
at least \(n_s/2\) rungs. This proves (1), for
example with \(C_1=40/(\gamma c_0)\).

### A useful saturation consequence

Take \(A>0\) fixed, \(B=O(D)\), and size
\(k\ge k_0\) a sufficiently large **fixed** integer
depending also on A and the bound for \(B/D\).
If each strip has \(k\le n_s\le 2k\) and a
witness costing at most \(AD\), (1) gives
\[
                          \sum_s n_s=O(M_0/D).                 \tag{2}
\]
Indeed \(C_1(A+2B/D)\le k/2\) permits absorption.
More generally any subfamily with
\(C_1(d(Q_s)+2B)\le n_sD/2\) has the same bound.
The cost here is the **least** cost of an actual
witness path avoiding the entire closed strip.


## 5. Mixed prices

The same argument permits a separate \(D_s\) per
strip with the same \(c_0,C_0\) and a common B:
\[
       \sum_s n_sD_s
          \le C_1\left(d(C)+\sum_s(d(Q_s)+2B)\right).       \tag{3}
\]
Use \(n_sD_s\) as the weight in the five-color choice
and expectation. In each final circuit take the
interpolation **separately in each strip** that is
present in that circuit. Its compulsory zigzag alone
has at least \(k_0-1\) rungs in its own class. Thus
its variable interval has surplus at least \(\gamma/2\)
times its sum of nonbare maxima, including the negative
charge for its bare parts on the rungs. Add these
actual intervals; the roof, floor and total surplus
add. All rail steps still belong to the d bill.
This proves (3) without assuming all the strips at
different scales could be found disjoint by separate
one-scale arguments. Their disjointness for (3) must
be verified before use.

## 6. A third destination in the maximizing opening

Use the [qualified maximizing rim](local_switch_arms.md#1-statement),
cutoff M, score \(b+\min(M,p_e)\) and
\(d(C),w(C)=O(M)\). Fix \(A>0\). Take a matching
of proper logical C-ears whose scores lie in
\([D,2D)\) with \(1\ll D\le M\). Assume each
satisfies the rung pricing of §1, and any interior
point reaches a tip along the ear at minimum cost
at most \(AD\). In particular this holds for
bounded prefinal score with \(D\to\infty\)
and all individual prices at most M. It also
holds for logical length \(o(D)\) with all
prices at most M, since then nonbare price
is at least \(D-o(D)\) and bare translation
is \(o(D)\).

Suppose at each rung x,y there is a path from
either of its tips to a **third** C site z, of
minimum price at most \(AD\). The path may overlap
the indicated rung but must miss all the other
rungs including their tips. Its interior misses C.
Different third destinations may coincide arbitrarily;
indeed the paths to them may share any vertices
or edges subject to the stated conditions. Require
\[
                   d_C(x,z),\,d_C(y,z)\ge R
\]
in shorter *score* distance. Then the number
of matching rungs is
\[
                             O_A(1+M/\min(R,D)).             \tag{4}
\]
Constants include \(b,c_0,C_0,\beta,\gamma\) and
the fixed opening bounds.

To prove this, use score bins of diameter at most
\(\rho\min(R,D)\) at a sufficiently small fixed
\(\rho>0\), skipping edges whenever needed and
breaking first at the boundedly many exceptions
from [clipping](clipped_routes.md#1-scope).
When \(R<1\) use the trivial count by distinct tips.
There are \(O(1+M/\min(R,D))\) bins.
No rung lies in one bin by maximality. The
simple graph of occupied bin pairs has bounded
circumference. Indeed take one rung per used
edge on a simple bin cycle and the linear turns
in its different bins. These lift to a simple
logical circuit. The minimum charge per turn is
at most \(\rho D\) since the internal edges are
priced within the cutoff after breaking at any
edge above M. There are only boundedly many
such edges, by the same clipping bound.
The calculation in §4 with
\(\rho<\gamma c_0/4\) now excludes every sufficiently
long simple bin cycle. Thus the simple graph has
bounded degeneracy by the neighbors of a longest-path
end in any subgraph, so only \(O(1+M/\min(R,D))\)
bin pairs occur.

Apply the [trimmed hull proof](mixed_score_ladders.md#2-the-one-scale-input)
at this smaller bin diameter. Within each pair the
two tip orders are reversed around C by score
maximality. After dropping two extreme rungs at
each end of each list the remaining closed hulls
on all bins are mutually disjoint. Indeed two
overlapping retained hulls in a common bin with
different partners would permit the four-ear
rethreading in that proof, with losses at most
\(4\rho D\) and gains at least \(4D\).
Include these and the earlier restrictions in the
choice of \(\rho\). The total discard so far has
the claimed order.

Choose a fixed k sufficiently large in (2), with
\(B=AD\). Split each list into runs of \(2k+1\)
rungs, dropping the final remainder. The third
destination of its middle rung is outside both
closed run rails by the distance assumption.
If it lies on the complementary arc at the low
rank end, use just the first k rungs of the run
as a strip. If at the high end, use the last k.
In either case the middle rung's two tips lie
on the other complementary arc of this strip.
The path from its specified tip to z is a witness
avoiding the chosen closed strip, by privacy.
Equation (2) bounds the number of full runs by
\(O_A(M/D)\). This proves (4).

## 7. Two applications

**Repeated receivers with separated starts.**
In the same setting of §6, allow repeated receiver
labels on C, with all starts different and outside
the receiver set. Keep all private supports except
at repeated labels. In one score class \([D,2D)\),
count the actual labels having two starts at
shorter score distance at least R. Then (4) bounds
the count of labels, taking one arm as the matching
rung and the reserved second arm from its receiver
as the third-destination path. The distance from
the reserved start to its own label is at least D,
so use \(\min(R,D)\). This applies with the stated
pricing conditions; it needs no unit change on a
different auxiliary path. In particular at separation
\(\delta D\) the label count is \(O_\delta(M/D)\).
If every such label in this class has at most
\(o(D)\) starts, their total is \(o(M)\) within
that class. This last estimate alone must not
be summed over an unbounded number of classes.

**Rim forks.** In the [simultaneous rim outcome](global_fork_routing.md#1-statement)
write x,y,z for the three distinct roles with y
the original occupied endpoint. Within a score
class satisfying the pricing conditions of §6,
take one record per distinct y. The third leg
together with either incident segment to x or
y supplies the required witness if its minimum
cost is at most \(AD\), with the individual
distances to x and to y at least R. Conclusion
(4) does not require z to be distinct across
these records. Conversely, if the z tips are all
distinct, one may take the x,z pairs as the matching
and y as the possibly repeated third role, applying
(4) with the price class and hypotheses checked
on that matching. A large score on a single leg
does not imply the required nonbare pricing of
the other pair.

These arguments do not rule out high multiplicity
at one actual label with origins concentrated in
a short group. Nor do they bound all longitudinal
witness costs by \(O(D)\). A mere bypass of an
individual point of a rail need not cross the
entire strip. No such inference is used here.


[Finite controls](check_odd_strip_price.py) and
[output](check_odd_strip_price.txt) check every XOR
selection on sampled strip systems of up to six
names with simultaneous repeated hub visits and
edge cancellations, followed by simple circuit
decomposition. They also test the middle-witness
placement. They do not verify the comparison
or asymptotic inputs.


## 8. A linear capped span sum at a single price class

In the repeated-receiver application of §7 let
\(l_y\) be the diameter of all starts at y in
the shorter cyclic score metric and put it zero
for singleton assignments. Then
\[
                     \sum_y\min(l_y,D)=O(M).                  \tag{5}
\]
There is no logarithmic loss in the possible
diameters, and no exceptional set of labels in (5).

Choose a small fixed \(\rho\) as in §6. Labels with
\(l_y\ge\rho D/16\) cost \(O(M)\) altogether by (4).
For each smaller positive diameter keep a pair of
starts realizing it, with that same actual y.
Partition the score circle into equal half-open
bins of width between \(\rho D/2\) and \(\rho D\)
and choose a uniform rotation of the boundaries.
This is possible by \(w(C)\ge2D\). Each chosen pair
is together in one bin with probability at least
\(7/8\). A step with price above M cannot occur
internally to a bin since its score exceeds the bin
width. Restrict to the labels with starts together.

The number of occupied bin pairs is \(O(M/D)\) by
the same representative projection as §6. For that
calculation distinct projected edges do not require
globally distinct y; each simple cycle uses just one
turn per bin, possibly trivial at a shared y.
The two endpoints of each selected arm lie in
different bins. Only distinct **starts** are essential,
and no y is a start.

Sort the labels within one such ordered pair in reverse
receiver order. Their two-start hulls are disjoint in
the source bin by the two-ear improvement. Drop the
first and last two labels at each pair for a total
cost \(O(M)\) to (5). At each source bin the retained
hulls across different target bins are disjoint by
the four-ear improvement exactly as in §6, choosing
the witnessing endpoints of the two retained labels
and two distinct discarded or other labels beyond
each. The retained hulls have total length at most
\(w(C)\), and each has length at least its assigned
diameter. This proves (5) by taking expectations.
It controls **span**, not multiplicity between the
same two extreme starts or the sum over unrelated
price scales.
