# A single escape from a marked starting region

Use the [marked local law](two_ended_marks.md) with its finite
comparisons, conditional on a unique infinite 2-connected block
\(B\), one end and at least one mark, if this event has positive
probability. As there, root in \(B\), retaining the private finite
groups attached to its vertices. Write \(F\) for the whole graph
before adjoining the common apex \(z\) to the marks. All paths and
cycles are simple, all lengths physical. A dyadic is a power of
two at least four.

A **change** is a positive absolute length difference between two
finite sections of a double ray with the same two exterior tails.
Let \(g\) be the gcd of the changes, zero if there are none. We
allow the two tails to go to the same end.

**Main conclusion for all \(g\).** Almost surely \(F\) is
exhausted by [increasing invariant vertex sets](#exhaustion-by-invariant-sets-with-finite-components)
inducing only finite components. In particular the marked law
is hyperfinite, with no bound on the number of disjoint rays
to the one end.

**Further conclusions for \(g=1,2\).** Almost surely the following hold.

1. For each fixed \(r\), join marks in \(F\) whenever their
   distance in \(F\) is at most \(r\). All components of this
   graph on the marks are finite. In particular there are no
   infinite connected regions staying within a bounded distance
   of the marks.
2. For each even \(m\ge2\), every finite set in \(B\) lies in
   the interior of a finite connected region carrying a menu of
   paths to the apex at **every** exit. Each menu covers an
   interval of width \(m\), with at most a parity restriction
   that automatically matches for closure. For two disjoint
   such regions and any specified pair of exits, some fixed
   \(a\) between two and the sum of the region orders, counting
   private groups, gives the following exclusions on the
   lengths of paths joining the exits outside both regions:
   \[
                   [D-a-m,D-a]\qquad(D\text{ dyadic}).        \tag{1}
   \]
   The region order can be bounded uniformly on a set of
   arbitrarily high root probability.
3. Consequently four disjoint regions of bounded order cannot
   occur in series with three sufficiently long intervening
   crossings if each crossing has maximum length at least twice
   its minimum minus a bounded constant, and successive gaps
   at most \(m+1\). See the precise test below.

The condition on \(g\) holds in particular if **every bivalent
of \(B\) is itself marked**, even with just two disjoint rays
to the end. In the general case we give a residue version for
\(g>0\) and describe a necessary exhaustion for \(g=0\).
These conclusions do not exclude a marked one-ended block.

## Concatenation with only one escape

A starting region consists of a finite connected set \(P\subset B\)
and a tip \(x\in P\) with a ray from \(x\) missing \(P\) thereafter.
Include all private groups at sites of \(P\) for paths to the
apex. Such regions with an apex path exist, since a group
containing a mark supplies a private arm.

Every change \(h\) has a finite connected patch with two tips,
two paths between them differing by \(h\), and two disjoint
rays leaving the tips immediately and avoiding the patch
thereafter. Take the union of the two interchangeable sections.
Conversely such a patch gives a change. Almost surely each
occurring \(h\) has witnesses arbitrarily far from any given
finite set, even if a connected enclosing guard and all its
finite sides are included in the witness. Here a guard is a
finite connected set disjoint from the patch separating it
from infinity. Such guards exist by one-endedness, joining
the finitely many neighbors in the infinite component after
patch deletion. As in [the guard argument](remote_switch.md#a-cycle-giving-a-switch),
test for witnesses within each integer radius. The set of
possible centers cannot be finite nonempty by mass transport,
and some radius works. Countability handles all \(h\).

We can extend the starting region by any one occurring
change. Place two disjoint successive guards around \(P\)
and take a distant patch \(Q\) for the change with its own
guard. Take their enclosing regions, including all finite
sides, disjoint. In \(B-(P\cup Q)\) the old tip has access
to infinity on restoring it with its outgoing edges. Its
original ray can bypass \(Q\) inside the guard of \(Q\)
between first and last visits. On restoring just the two
tips of \(Q\) with outgoing edges, both have simultaneous
disjoint escapes. Indeed after any one deletion one of their
original rays survives. Use an intact guard of \(P\) to
bypass any visit to \(P\), and apply
[the ray form of Menger](remote_switch.md#disjoint-rays-and-guards).
All reroutings stay off the source patch and can be shortened
to simple paths or rays.

Connect the old tip to the two new rays, stopping at first
contact. This is possible since the graph outside both
patches has just one infinite component. Follow the struck
ray back to its start, append either passage through \(Q\),
and keep the other ray as the new escape. The connector meets
either passage only at the joining tip, and the
unused escape avoids the enlarged region after its start.
Thus every old apex-to-tip length admits both new increments,
independently of all earlier choices. There is no need for
three rays to the end.

## Maximizing the set of residues

Suppose \(g>0\). For a starting region take the set \(A\)
of all apex-to-tip lengths modulo \(g\) using it. Choose one
with maximum cardinality. Whenever we extend the tip by a
fixed path of length \(j\) outside the region, and enlarge the
region while retaining an escape at the new tip, the new
residue set is exactly \(A+j\). It contains this translate
and cannot be larger. The extension must meet the old
region only at its tip. We can also add finite vertices to
the region without moving the tip if the escape is retained.

For any requested \(m\) we may arrange that a common interval
\([T,T+m]\), \(T\ge1\), realizes **every** integer there whose
residue belongs to the final set \(A\). Take finitely many
occurring changes with gcd \(g\). Bounded repetitions give
two possible totals differing by \(g\), by separating the
positive and negative terms of a Bézout identity and using
opposite choices in the two totals. Repeat these batches
independently. This gives an arbitrarily long progression
of step \(g\), added to each of finitely many original
representatives, one for each residue. The ranges of the translated progressions
overlap in an arbitrarily long interval and the residues
are still maximal. We may require \(T\) itself to be realized
and leave arbitrarily much room above \(T+m\).

Here is the general obstruction. On any ray from this tip
\(x\) avoiding the region thereafter, take the site \(y\)
at position \(j>0\) with an arm to the apex of length \(c\)
meeting neither the ray elsewhere nor the region. Enlarge
the region by the ray prefix and the support of the arm
in \(B\). The remaining ray is an escape, so
\(c-j\in A\). If \(D\equiv 2c\pmod g\), necessarily
\[
                       j+c\notin[D-T-m,D-T].                \tag{2}
\]
Otherwise the required length \(D-j-c\) belongs to the
starting menu, giving a forbidden simple cycle. Arms at
different positions need never be used together. More
generally the same conclusion holds for a finite prefix
and an arm whenever the final site still admits an escape
avoiding the whole union after that site.

## Removing the extension requirement at small gcd

When \(g=2\), \(B\) is bipartite. Otherwise an odd cycle
has two disjoint escapes leaving it immediately, by
2-connectivity and the ray criterion, trimming at last
visits to the cycle. Its arcs would give an odd change.
Fix a bipartition color \(\chi\) in \(\mathbb Z/2\). For
each private arm (including non-power costs) of length \(c\) at \(v\) record the value
\(c+\chi(v)\). If both values occur, the maximum cardinality
above is two. Indeed join the two bases in \(B\) by a finite
path, possibly trivial. Take a tip on that path adjacent
to the infinite component of its complement. Both arms
extended along the path to the tip are available separately
and have opposite parity. If just one value \(e\) occurs,
every starting apex-to-tip length has parity \(e+\chi(x)\),
since a path must use a private arm and then a path in \(B\).

Thus for \(g=1,2\), (2) holds for **every** dyadic and every
simple path of length \(j\) from \(x\) in \(B\) meeting the
starting region only at \(x\), ending at a remote base with
a private arm of length \(c\). No continuation to infinity
is required. For \(g=1\) or a full residue set the required
length is automatically covered when in the interval.
For the remaining parity case, \(j+c\) has the only available
parity at \(x\), as does \(D-j-c\).

In particular remove the starting region with its groups,
restoring \(x\) with just its edges to the exterior. In the
component containing its escape, **all** simple paths from
\(x\) to any mark outside the region have lengths avoiding
\[
                     [D-T-m-1,D-T-1].                       \tag{3}
\]
Indeed the final edge to \(z\) completes the private arm.
All but finitely many sites of \(F\) are in this component
by one-endedness and local finiteness. Apply (3) to distances
there, taking \(m\ge r\). Discard the finitely many marks outside
this component and those within distance \(r\) in \(F\) of the
deleted region.
Any two remaining marks within distance \(r\) in \(F\) have
distances from \(x\) differing by at most \(r\) in the component.
An infinite connected set of these marks would have unbounded
distances and have to cross a prohibited interval. The graph
joining nearby marks is locally finite, so restoring the
finitely many removed or omitted marks cannot create an
infinite component. An infinite connected set within distance
\(s\) of marks would give an infinite connected set of marks
for \(r=2s+1\), by choosing one at each site.

A further consequence at \(g=1,2\) is that there is no infinite
[class of overlapping cycles](infinite_block_gaps.md) at any
fixed scale \(L\) in \(B\). Otherwise take \(m\ge L\) and the
infinite 2-connected block after deleting the starting region,
as in the finite puncture argument below. This block contains
all but finitely many vertices of \(B\), so still has an infinite
class at scale \(L\) by local finiteness. Stop the escape at its
first hit of this block. Choose a different site in that block
with a private arm. Such sites are infinite in number since
marks occur, each group is finite and an invariant finite
nonempty set of sites is impossible by mass transport.
The lengths of paths inside the block between the hit and
that site are unbounded with eventual successive gaps at
most \(L-2\), by the cited overlap argument. With the fixed
escape prefix and final arm they cannot avoid the intervals
in (2), where the extension requirement has been removed.

## Exit menus and crossing lengths

Keep \(g=1,2\). Enclose any prescribed finite subset of \(B\)
and the starting region in a finite connected set. Extend
the tip along its ray to the last visit to that set, adding
the prefix. Beyond it join all the neighbors of the enlarged
set in its infinite complementary component by a finite
connected collar within the component. Include the collar and
all former finite complementary components. The resulting
region \(W\) has all its exits in the collar. Include also
the groups at all its vertices, excluding \(z\) from its order.
Every exit \(p\) receives a translate of the starting menu
by proceeding from the extended tip to the collar along
the next edge of the ray, then within the collar to \(p\).
Take the starting interval sufficiently long, as above,
so both endpoints of the translated width-\(m\) interval
are realized, with \(m\) even. In particular its upper end
is at most the region order.

For two such disjoint regions choose one realized length at
the second exit and the menu at the first. Their starting
sum is \(a\). For any simple path between the exits meeting
the regions only there, every dyadic in the translated
interval is realized by closure at the apex. This follows
from exactly the same parity check, now using the arm at the
other exit extended inside its region. This proves (1).
All witnesses inside a region are finite. Since every root
admits such a region, for each \(\eta>0\) a uniform bound
\(H\) on the order suffices with probability at least
\(1-\eta\) under the conditional law. This uses the
increasing union over all bounds and asserts no moment
bound on the required order.

For a nonempty finite family of crossing paths with minimum
\(d\), maximum \(b\), and gaps at most \(m+1\) in the distinct
lengths, let \(D\) be the least dyadic at least \(d+a\).
Then (1) implies
\[
                 b+a+m<D<2(d+a).
\]
Indeed the prohibited interval must start after \(d\),
and jumping over it would require a gap at least \(m+2\).
The strict upper bound uses \(d+a\ge3\) and exclusion of
equality to a dyadic. In particular if \(b\ge 2d-K\), then
\[
           (a+m-K)/2 < D/2-d < a .                          \tag{4}
\]
Thus each such minimum is close to a power of two,
independently of the order of the intervening graph.

For clarity take four pairwise disjoint regions of orders at
most \(H\), in order, and between each consecutive pair take
a nonempty finite family of paths with fixed exits, internally
outside **all** four regions. Require interiors from different
families to be disjoint. Within a middle region join the incoming
and outgoing exits by a fixed simple path, possibly trivial.
Write \(d_i,b_i\) for the extremes in family \(i\), and suppose
\(b_i\ge 2d_i-K\) with \(K\ge0\) and all gaps at most \(m+1\).
For each consecutive sublist add the lengths independently,
including the fixed joins in \(a\) instead of in the variable
lengths. The sums again have gaps at most \(m+1\), by increasing
one summand at a time from all minima to all maxima. Closures
use just the endpoint menus and the intervening joins are
disjoint from both. Hence (4) applies with \(a\le4H\),
\(K\) replaced by \(3K\), and \(d\) the sum of the corresponding
minima. All six consecutive sums are within \(C=4H+3K+1\)
of powers of two.

This is impossible if all \(d_i>10C\). Indeed the individual
powers are larger than \(9C\). Two unequal such powers have
sum at distance at least the smaller from any power, whereas
consecutive pairs must have sums within \(3C\) of powers.
Thus the three powers are equal. Their sum is at distance
that same power from the nearest power, contradicting the
allowance \(4C\). This proves the claimed serial obstruction.

## When the gcd is small

Every edge of \(B\) lies on a double ray. After deleting
one vertex, at least one of its ends still reaches infinity.
Use the ray criterion for the two ends of the edge. Thus
any finite piece meeting the rest only at two poles and
used on a double ray is traversed between the poles if an
interior edge is used. Either tail has to leave the piece
and the poles cannot repeat. One may substitute any simple
passage. In particular all passage lengths agree modulo
\(g\), using equality for modulus zero.

Suppose all bivalents of \(B\) are directly marked. If
\(g\notin\{1,2\}\), work modulo \(g\) for \(g>2\) and
modulo four if \(g=0\). No two bivalents have a path of
length two or six, by closure through the apex. Suppress
the bivalents, retaining weights one to three, with all
stretches forming a matching. Indeed no three bivalents
are consecutive, and two distinct bivalents cannot have
a common neighbor. There are no loops by 2-connectivity,
and a parallel pair would have equal weights by substitution
and congruence, contrary to simplicity or the matching rule.
The resulting graph is infinite, simple, locally finite,
one-ended, 2-connected and of minimum degree at least
three, by projecting paths and lifting through the disjoint
strands.

A two-vertex separator would cut off a nonempty finite
component by one-endedness. Restore the two contacts and
only the links to and within that component. Lift to the
physical strands. Adding the terminal edge makes the piece
2-connected by projecting excursions through the exterior.
Its only internal bivalents are clean in the sense of
[the clean strand theorem](clean_strands.md), and all
passages agree in the indicated modulus. That theorem
with zero exceptions makes it just a path, impossible
at the interior vertices of the suppressed graph.

In the resulting 3-connected graph use the
[cycle with three escapes](many_ends.md#a-finite-cycle-with-three-escapes).
Here the exits need not go to different ends. To recall,
choose a cycle minimizing the finite complement of the
infinite component off it. There are at least three
contacts on the cycle, so a chord or path through a finite
component would allow bypass of an open arc containing a
contact, improving the choice. Thus every site sees the
infinite component by the degree bound. The matroid of
disjoint escapes immediately off the cycle is loopless
of rank at least three by the ray criterion. For each
independent pair, the two arcs have congruent weight by
lifting the escapes to a double ray. For either endpoint
of any cycle edge compare with the same third site in a
parallel class different from those of both endpoints.
Subtracting the arc congruences shows twice the weight of
the edge is zero in the chosen modulus. Every edge of
this cycle would therefore be stretched, contrary to the
matching rule. This proves \(g\in\{1,2\}\).

## Other possible costs

Suppose \(g>0\) and let \(q\) be its largest power-of-two
divisor. There exists a double ray with a power arm of cost
\(c\) off it for which \(q\mid 2c\). Here an arm may use
\(B\) as well as the private groups and must meet the ray
only at its base. For \(q\le2\) any private power arm
suffices. Otherwise suppose every such arm has cost at
most \(q/4\).

Use [the reduction to bounded exact links](two_ended_marks.md#reduction-to-bounded-exact-links)
with modulus \(q\) and \(L=q/4\). Its use of longitudinal
double rays requires only that every edge be on one, and
that all changes on such rays vanish modulo the modulus.
Both hold here for ordinary double rays. Each parallel
alternative can be substituted, and each tested spare
arm off such a traversal satisfies the assumed bound.
Thus unequal parallel lengths are excluded by the
placement count. Exact link lengths are uniformly bounded
and the reduction stabilizes locally, giving an infinite
simple 2-connected graph of minimum degree three with the
same one end. The [finite part argument](two_ended_marks.md#no-finite-part-behind-two-vertices)
again excludes a finite component behind two vertices,
as it needs only the same substitution property. Apply
the preceding cycle argument in this 3-connected graph,
now with modulus \(q\). At \(q=4\) a stretched matching
again cannot cover a cycle. For \(q\ge8\), every weight
on the cycle is a positive multiple of \(q/2\), hence even
and at least four. Each contributes positive excess on
expansion, contrary to the placement bound on the physical
cycle of length at least \(q\). This proves the claim.

For this \(c\), arbitrarily large dyadics satisfy
\(D\equiv2c\pmod g\), with bounded ratios of successive
ones, by periodicity modulo the odd factor. In particular
(2) has eligible targets. For \(g>2\) this does not show
that the corresponding arms occur along any one prescribed
ray, nor does it remove the escape condition there.

Finally if \(g=0\), the block admits an increasing
exhaustion by finite two-pole series-parallel expansions
of exact length. The lengths are unbounded and so are the
power arm costs available off double rays. To see this, perform the same fair reductions
by series suppression and parallel merging. Unequal
parallel lengths are impossible by substitution alone.
If every edge stabilizes, obtain the infinite simple
weighted graph of minimum degree three as before.
The finite part argument works with equality of lengths,
as it would give a positive weight with twice that
weight zero in the integers. The cycle with three escapes
then gives the same contradiction. Thus the expansions of
some one edge grow strictly along a subsequence.

Their union has at most one vertex incident with edges
outside the union. Such a vertex must stay a pole once
included, and with both poles fixed only parallel merges
could enlarge the expansions, contrary to local finiteness.
By 2-connectivity and simplicity the union therefore
contains every vertex and edge. Lengths must be unbounded
since each vertex of an exact expansion belongs to a
through path, and bounded length would confine the
expansions to a fixed ball. If all power arms off double
rays were bounded, use any power-of-two modulus at least
four times their bound in the bounded-link argument above,
since equality implies congruence. This is impossible.
The exhaustion also forces the end to have just two
disjoint rays, since three fixed starts would eventually
have to exit through only two poles.

## Exhaustion by invariant sets with finite components

**Theorem.** Under the marked one-ended hypotheses, for every
value of \(g\) there are increasing invariant sets of vertices
exhausting \(F\), each inducing only finite components. The
same assertion holds within \(B\). In particular the marked
law is hyperfinite. This uses the finite comparisons in the
bounded-link argument but no uniform bound on group orders,
degrees or arm costs.

First suppose \(g>0\) and fix the least power \(c\) as in the
preceding section, so \(q\mid 2c\) and some double ray has
such an arm off it. Call a finite connected vertex set
\(W\subset B\) admissible if between **every two distinct
boundary sites** of \(W\) there is a path inside \(W\)
having an arm to \(z\) of length exactly \(c\) off it. The
arm meets the path only at its base and stays within \(W\)
and its groups until the apex. Boundary sites are those
with neighbors in \(B-W\).

Every prescribed finite set of \(B\) is contained in an
admissible set. Indeed take the indicated double ray and
arm. Include the prescribed set and all arm sites of \(B\)
in a finite connected set \(T\), adding both ray prefixes
through their last visits to \(T\). The two remaining tails
leave this enlargement immediately from two distinct sites,
unless one or both last visits are at the base itself.
In either case add one further step along each tail to have
distinct tips, still calling the enlarged set \(T\).
The ray section between the tips still has the given arm.

Use the [finite puncture argument](universal_turns.md#intervals-collars-and-cycles)
in \(B-T\), with \(T\) now the enlarged set. There is an
infinite 2-connected block \(J\) there with finite complement
\(S\) in \(B\). For detail the unique infinite component
of \(B-T\) has all its cut vertices on a finite tree
joining its neighbors of \(T\). At such a cut every
remaining piece must see \(T\) by 2-connectivity of \(B\).
Thus there are finitely many cut vertices and blocks,
and only one infinite block by one-endedness. The other
components of \(B-T\) are finite in number and finite.
Each component off \(J\) in the infinite component of
\(B-T\) attaches to \(J\) only once and therefore meets a
neighbor of \(T\). In particular \(S\) is connected.

Stop the two tails at their first hits of \(J\), distinct
by disjointness. Inside \(J\) take a finite 2-connected
subgraph \(A\) containing all the neighbors there of \(S\),
including the hits. Such a subgraph is obtained by finite
ears. Put \(W=S\cup V(A)\). Its boundary sites are in
\(A\). Link any two disjointly within \(A\) to the two
hits, in some matching supplied by Menger, allowing
trivial links. Follow the ray between the hits. The
interior of this ray section and the whole arm before
the apex are off \(A\), so this gives the desired passage.

For each integer \(H\) let \(U_H\) be the **edge union**
of all graphs \(B[W]\) for admissible \(W\) of order at most
\(H\) in \(B\). Every edge is eventually present by the
construction. We claim all components of \(U_H\) are finite.
Otherwise take an infinite geodesic ray in one, measured
in the intrinsic metric of \(U_H\), by local finiteness.

Choose the starting region in (2) with \(m=4H+2\). From
its tip \(x\) follow a simple ray avoiding the region
thereafter and eventually following the geodesic ray.
Indeed trim the latter beyond the region, and link to it
in the unique infinite component outside the region,
using the escape at \(x\) and stopping at first contact.
Number the new ray starting with zero at \(x\).

Take an arbitrarily large dyadic \(D\equiv 2c\pmod g\)
and put \(j=D-T-c-2H\), using \(T\) from (2). The ray edge
from \(j\) to \(j+1\) belongs to some admissible \(W\)
of order at most \(H\). For large \(D\) this whole set
misses both the starting region and the finite initial
part before the geodesic tail. Indeed it lies within
distance \(H\) of the indicated edge even in \(B\), which
is locally finite. The first and last ray visits
to \(W\) are **distinct**, since it contains the edge.
Their indices differ by at most \(H-1\), since every
edge of the connected \(B[W]\) belongs to \(U_H\) and
the tail is geodesic there. This is why the construction
uses an edge union.

Replace that whole section by the admissible passage,
keeping the old prefix and the infinite suffix. The
result is simple by first and last contact. Its arm
misses the rest of the ray and the starting region.
The new position \(j'\) of the arm base differs from
\(j\) by at most \(H\), since both old and new sections
have length at most \(H-1\) and \(j\) was in the old
section. Thus \(j'+c\in[D-T-m,D-T]\), contradicting (2).
This proves the claim. In particular, for each fixed
\(r,H\), centers having an admissible set of order at
most \(H\) containing their entire radius-\(r\) ball
have only finite components under adjacency at distance
at most \(r\).

If \(g=0\), use instead the
[edge overlap classes](infinite_block_gaps.md#a-sufficient-condition-and-the-geometry-of-large-gaps)
of cycles of length at most \(H\) in \(B\). Each class is
finite. Indeed for an edge take an exact expansion in the
exhaustion above containing it, of through length greater
than \(H\). Any cycle using both an edge of the expansion
and an exterior edge has to traverse the expansion between
the two poles, so is longer than \(H\). Thus the entire
class of the edge stays in the finite expansion.

For \(g>0\) select the sites of \(B\) all of whose incident
edges belong to \(U_H\). For \(g=0\) select those with all
incident edges in a single class at scale \(H\). In both
cases the selected sets increase and exhaust \(B\), in the
second case because any two incident edges are on a common
finite cycle and degrees are finite. Components induced by
selected sites are finite, since all their edges lie
in a single component of \(U_H\) or in a single class,
respectively. Include the whole private group of each
selected site to obtain the exhaustion of \(F\).

All these tests are invariant and measurable. In particular
the double ray with a given arm can be tested by a finite
arm together with the two-ray escape criterion outside
that arm, and changes are likewise tested by finite patches
and two escapes. No choices of a particular ray, exhaustion
by exact expansions, or starting menu are needed in the
definition of the selected sets. For the hyperfinite
conclusion delete edges incident to the unselected sites.
Under the original law conditional on the marked event,
the root and all its neighbors are eventually selected.
The expected deleted degree tends to zero by dominated
convergence since it is bounded by the original degree. At each fixed stage one can also discard
the selected components above any sufficiently large size
cutoff for arbitrarily small further expected deleted degree.
