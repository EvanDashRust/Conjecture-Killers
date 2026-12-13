# Spanning trees and the order of the hub contacts

Use a sequence of graphs \(G\) of order \(n\to\infty\)
under the [two local tests](short_forests.md), with
\(o(n)\) bivalents, as in [the path packing theorem](no_lines.md).
They are finite, simple, 2-connected and dyadic-free.
All tree and graph paths are simple. Choose any rooted
spanning tree \(T\) and orient each edge towards the root.
Include a vertex among its own ancestors and descendants.

## Tight heights in every spanning tree

In any subforest with \(o(n)\) leaves there are only
\(o(n)\) vertices, counting isolated vertices as leaves.
Indeed the vertices of degree at least three number at
most the leaves by the tree degree sum. Their total
degree is at most three times the leaf count. Thus after
deleting the leaves and these vertices we have \(o(n)\)
disjoint paths. Their total order is sublinear by
[no linear packing](no_lines.md), taking any fixed
error fraction, using the corresponding fixed length
cutoff and counting shorter paths separately.

Consequently both assertions below hold **uniformly**
over choices of rooted spanning trees, even of rooted
forests on arbitrary subsets.

* The union of all ancestor paths of any \(o(n)\) specified
  sites has order \(o(n)\). Its leaves can only be specified
  sites or roots of trees meeting those sites.
* For every \(t_n\to\infty\), just \(o(n)\) sites have
  downward height at least \(t_n\). The downward height
  is the maximum distance in the tree from the site to
  a descendant. The retained sites above this threshold
  are ancestor-closed. Their terminal sites, with no
  retained children, have disjoint descendant trees with
  at least \(t_n+1\) sites each. This bounds their number,
  and adding the roots of the retained trees still gives
  only \(o(n)\) leaves. Apply the forest assertion.

In particular the downward height at a uniform vertex
is tight. For every fixed error fraction some fixed
height bound suffices eventually by diagonalization.

## A normal tree in every residual component

Choose \(T\) by ordinary depth-first search in \(G\).
It is **normal**, meaning that the ends of every edge
of \(G\) are comparable by ancestry. Indeed before closing
the search below a site, all its neighbors not already
visited have to be explored within that site’s descendant
tree. The following statements hold for every normal
spanning tree, irrespective of how it is chosen.

Take the enlarged hub set of the
[marked uniform limit](unique_block.md), including the
root of \(T\). Enlarge it once more to its ancestor
closure \(Y\). This still costs \(o(n)\) sites. This last
enlargement leaves all fixed-radius limiting probabilities
unchanged, since the retained original degrees are uniformly
integrable before the enlargement. Indeed the neighbors
of any sublinear set in that residual graph are sublinear
in number by uniform integrability, and we can iterate
for each fixed radius. This also controls the sites
at which a flag might change.

Each component of \(G-Y\) consists of **all** descendants
of a single vertex whose parent belongs to \(Y\).
These descendant trees are connected and no edge can
join two different ones by normality. Moreover all
exits of one such component go to sites of a **single
ancestor path** in \(Y\), from its lost parent to the
root of \(T\). This path is physical. No restriction
on distances between contacts along it is needed.

Keep the oriented surviving tree edges in a subsequential
marked uniform-root limit. Almost surely the component
carries a spanning tree \(T_\infty\) in which

1. every vertex has exactly one parent and finitely many
   descendants,
2. all parent rays eventually coincide, so the tree
   is one-ended,
3. every edge of the limiting graph has comparable ends
   in the tree.

In fact only the top of each finite component lacks a
parent. There are \(o(n)\) such sites by the
[component count](short_forests.md#physical-counting).
A directed descending path of length \(t\) at the root
is a finite test whose probability tends to zero with
\(t\) by tightness of the downward heights. This gives
bounded height almost surely, hence finitely many
descendants by local finiteness. There is no cycle in
the surviving tree edges. All these properties hold at
every site by mass transport.

To check comparability, record also the upward orientation
of each nontree edge. An edge leaving an ancestor for
a descendant in the reverse of that orientation always
has a descending tree path between the two ends, in
the finite residual graph. At an ancestor of height
less than \(t\), this fact for all its incident edges
to descendants is tested in a fixed ball by following
the designated tree edges. The height test itself just
checks absence of descending paths of length \(t\).
Take the union over \(t\). Thus almost surely every edge
has comparable ends, also in this limit. Connectivity
of the ambient component gives connectivity of the
tree and coalescence of any two upward rays by applying
comparability along a finite path. This proves all
three assertions. The decoration is jointly unimodular
since it is taken in the same local limit.

## Exits before and after restoring an apex

In the limiting component each finite descendant set
\(D_x\) of a vertex \(x\) has all its exterior neighbors
on the strict ancestor ray of \(x\). Indeed an outside
neighbor of a descendant must itself be an ancestor,
and cannot lie below \(x\). The list of exterior neighbors
is finite for each \(x\), although there is no uniform
bound here on how far up the ray it can reach.
Restoring all flags to the common apex \(z\) adds only
that single possible neighbor to this list. The restored
graph is simple and dyadic-free by the
[hub packing tests](apex_limit.md#marks-and-path-packing).

By [the exclusion of double chains](no_chains.md)
the residual component has a one-ended infinite block
\(B\) with at most finite groups attached at single
sites. Restriction of the tree to \(B\) is still a normal
spanning tree of the stated kind. A simple path with
both ends in \(B\) cannot leave it through a finite
group, nor can an upward ray from \(B\). Every nonempty
descendant set in this restricted tree has at least
two distinct exterior neighbors on its ancestor ray,
by 2-connectivity of \(B\). All finite groups at its
sites lie inside the corresponding full descendant
set, since their upward rays must enter at their bases.

There is also a simultaneous way to remember the
physical ordering of the removed hubs. In each finite
component order the lost incidences by the position
of their deleted ends along its single ancestor path.
Allow equality when the ends coincide. For each pair
record the path distance between these ends, truncated
at every fixed positive integer. This is finite data
on bounded balls of bounded retained original degrees,
for each fixed truncation. Pass diagonally as for the
tree decoration. Thus one can retain a total preorder
of all flagged incidences of a limiting component,
with gaps taking values in the nonnegative integers
or infinity. All finite order comparisons and addition
of gaps in monotone triples persist, since they hold
at every truncation with sums capped there. The flags
really are single incidences almost surely by the
power-two packing. In this sense a lost neighbor lies
beyond every fixed segment of the upward ray. Indeed
the distance up the tree to a deleted ancestor tends
to infinity locally since the limiting parent path
continues forever in the surviving tree.

For example let two distinct flagged sites have a
simple path of length \(l\) between them in the component.
If their recorded gap is finite, say \(a\ge0\), neither
\(l+2\) nor \(l+2+a\) can be dyadic. The first assertion
uses the common apex. For the second, transfer the
finite path and gap data and use the corresponding
physical ancestor interval in \(Y\), trivial when the
two deleted ends coincide. Its interior is disjoint
from the residual graph. More generally one may close
disjoint residual paths using multiple disjoint
intervals of finite length on this common ancestor
path whenever their endpoint pairing forms one
cycle. These restrictions do not control contacts
separated by an infinite limiting gap.

## Power witnesses after restoring the apex

Work in the residual limit with the common apex restored.
Take a finite nonempty descendant set \(D\), counting
all exits from it including the flags to \(z\). The same
argument works for any finite nonempty vertex set
excluding \(z\). A power includes one and two. Form a
graph on the individual exit **incidences**, joining two
when there is a path of power length between their
distinct outside ends that uses those two edges, with
all internal sites in \(D\).

If there are at least four exits, **no one incidence
meets all pairs**. Forbid any one incidence. Retain the
induced graph on \(D\) and replace all other exits by
edges to one fresh apex. Two exits at the same internal
site already give a path of length two since the original
restored graph is simple. Otherwise the comparison is
simple, the new apex has degree at least three and at
most the site losing the forbidden incidence can be
bivalent. This is a valid bounded comparison since deleting
the apex leaves a physical subgraph. A forced dyadic must
use the apex. Upon opening it, the two true ends are
different, since otherwise the restored graph already
had that cycle. This proves the assertion. Thus there
are either two incidence-disjoint pairs or a triangle of
pairs. Indeed in a graph with all edges pairwise meeting
and no common site, two intersecting edges force an edge
between their other ends. This does not assert disjoint
interiors of the witnessing paths.

More generally partition the exits into two classes of
sizes at least two, one of size at least three. If no pair
lies within a class, there are two internally disjoint
passages across the classes of total length a dyadic.
Here the ends on each side are treated as one formal
site for the disjointness assertion. Replace each class
by its own fresh apex. A repeated edge would give a pair
within that class. The two-site comparison applies, since
deleting the two new vertices recovers a physical subgraph,
and at most one apex is bivalent. The dyadic has to use
both apices, giving the two passages. They need not close
to one cycle at the actual outside sites.

### Two ordinary exits

No pair in the incidence graph can have both ends at
flags. In particular suppose \(D\) has at least two
flags and exactly two ordinary exits, to distinct ancestors.
Then from **each** of these ancestors there is a power
arm to \(z\) with its entire nonempty interior in \(D\).
Indeed forbid the other ordinary exit. The two arms can
intersect each other.

Consider a finite ancestor path with \(s\) sites. Take
\(k\) pairwise disjoint such descendant sets, off the path
and having both ordinary exits on it. If each selected
arm has length at most \(K\) for a power \(K\), then
\[
                             3k\le s+4K.
\]
Use all \(2k\) entries, one at each end of each set.
Two entries at the same position from distinct sets cannot
have equal costs, since these are powers at least two and
the two arms would give a dyadic cycle. For two distinct
positions from different sets the arms and intervening
path close a simple cycle. The only possible conflicts
are the pairs belonging to a single set. Apply the
[matched two-image count](power_extras.md#tail-recursion)
at threshold \(2K\). Each entry gives two images, and
at most one image per matched pair can be lost. This
proves the bound, without any limit on the number of
exits from other descendant sets at a given ancestor.

## Compressing several ancestor intervals

For a finite set \(D\) as above whose ordinary exterior
neighbors are on one ancestor path, retain the segment
between its first and last such neighbors. Assume they
are distinct. Use the induced graph on \(D\), all ordinary
exit edges and just the path edges on that segment.
One may also retain the common apex and its flags in \(D\).
Write \(w_i\) for the number of ordinary exits at path
position \(i\).

Partition the ancestor segment into consecutive nonempty
intervals. Collapse each interval to a separate vertex,
retaining edges between successive intervals. The degree
of a new vertex, counting multiplicities, is
\[
                   \sum_{i\text{ in interval}}w_i + e,
\]
where \(e\) counts the neighboring intervals, zero,
one or two. Assume the result has minimum degree at
least two, with at most one bivalent. For the two-site
test require at most two nonsingleton intervals, counting
a retained common apex against this allowance. Singleton
intervals need no allowance. Under the comparison by
order alone there is no restriction on interval count,
provided the comparison is below the minimum order.

There is a simple cycle in the uncompressed graph of length
\[
                            P+\sum_I s_I                      \tag{1}
\]
with \(P\) a power at least two, where \(s_I\) is the actual
length of the path of intersection with interval \(I\),
zero if unused. At least one of these spans is positive.
Indeed a parallel pair is itself the length-two witness
in the quotient. Otherwise the comparison forces a dyadic
cycle. Lift at each used interval by its unique path between
the two physical incidences. These paths are disjoint and
the lift is simple, also for a parallel pair since the two
exits there came from distinct path positions. Zero total
span would already give a dyadic cycle or duplicate edge.
In particular a uniform contraction cost equal to all the
erased edges need not be used. Only the actual spans count.

## A longer side passage always has a compatible arm

There is a stronger restriction for a family of cones with
just two ordinary exits. It also works directly in the
[decorated slot setting](nonbare_path.md), without a tree.
Take distinct poles joined by a slot \(X\) and a second
path of length \(d\), meeting \(X\) only at the poles and
avoiding all its private decorations and the apex. Require
dyadic exclusion in this whole configuration, with the
finite comparisons of the slot proof. Powers on arms
include one and two.

**Claim.** Suppose the slot is exact of length \(l\ge2\)
and \(l\ne d\). Let \(Q\) be the two-part of \(|l-d|\).
If no route of the slot offers a private power arm
to the apex off the route of cost \(c\) with \(Q\mid2c\),
then
\[
                      l<2Q-3,\qquad d\ge l+Q.
\]
In particular **whenever \(l>d\)** there is a compatible
arm for the change of size \(l-d\).

Indeed use the [matched arm assignment](power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion)
on any exact route. There are \(n=l-1\) internal positions
with a power arm at each, and the only possible conflicts
are pairs of sites using the same unused parallel
alternative. Their number \(r\) satisfies \(r<n/2\).
At least one position is a bivalent using its own
decoration, either on a literal path or by descent through
a traversed parallel part to a path of length at least
three. Under the contrary arm hypothesis \(Q\ge4\) and
every selected cost is at most \(Q/4\).

The distance on the route of each matched pair is
strictly less than \(Q/2\). Otherwise the two equal
parallel alternatives of that length form a physical
cycle of length at least \(Q\). Each alternative, of
length at least three, admits a passage with positive
[internal excess](armed_slots.md#induction-through-series-and-parallel-nodes),
twice the number of internal private arms minus its
length. All its used arms extend as off-route arms
on a route of the whole slot, with costs at most
\(Q/4\). Thus the two passages together contradict the
[cycle placement bound](armed_slots.md#two-placement-bounds).

At position \(i\) with cost \(a_i\) place
\[
                    i+a_i,\qquad i-a_i+Q.
\]
On the path these have at least \(2n-r\) distinct values
in an integer interval of size \(n+Q-2\), by the
[matched count](power_extras.md#tail-recursion).
Consequently
\[
                  3n/2 < 2n-r\le n+Q-2,
\]
which gives \(l<2Q-3\).

Suppose \(l>d\), so \(l-d\ge Q\). Reduce the same
images modulo the cycle length \(b=l+d>Q\). For any
unmatched pair the usual cycle placement proof still
forbids a collision. For a matched pair the forward
distance \(u\) is less than \(Q/2\). A collision of
like signs requires \(u=|a_i-a_j|\) and can occur for
only one sign, since the complementary distance exceeds
\(Q/2\). A cross collision requires a directed distance
\(Q-a_i-a_j\ge Q/2\), so can only use the complementary
distance. Both kinds together would give
\[
                b=|a_i-a_j|+Q-a_i-a_j<Q,
\]
which is impossible. There is also no collision within
one position. Therefore
\[
              3(l-1)/2 < 2n-r \le b\le 2l-Q.
\]
This forces \(l>2Q-3\), a contradiction. Since the
nonzero difference is a multiple of \(Q\), the assertion
follows.

### Application along a single ancestor path

Take a path of \(s\) sites in the normal tree restricted
to \(B\), going only upwards. Use disjoint descendant
sets off the path, each with exactly two exits in \(B\)
to distinct sites on the path. Include the two exit edges
and poles to make slots. Include private groups only at
internal sites, requiring at least one flag overall in
each such decorated set. These are slots because adding the pole edge
preserves 2-connectivity by compressing exterior excursions
in \(B\) after any one deletion.

With the decorated orders bounded by a fixed \(K\),
the number of slots of either of the following kinds
is \(o(s)\) as \(s\to\infty\), provided the pole intervals
are edge-disjoint **or** their lengths are uniformly bounded.

* The slot is varying.
* Its exact length \(l\) differs from its pole distance
  \(d\) on the ancestor path and either \(l>d\) or
  \(l\ge2Q-3\), for the two-part \(Q\) of the difference.

First, linearly many such slots would give linearly
many with bounded pole distance and edge-disjoint pole
intervals. With disjoint intervals this follows by
summing their lengths. In the bounded distance case
at most two sets can use the same two poles. Otherwise
take three, both poles and the apex joined at all
their flags. All sites including the apex have degree
at least three. Deleting the apex gives a physical
subgraph, a forbidden comparison. Thus each interval
meets only boundedly many others and greedy selection
suffices. In particular for \(l>d\) neither additional
condition on intervals is needed, since \(d<K\).

For a varying slot with an internal bivalent use the
[varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer).
If a varying slot has no internal bivalent, a nonbridge
block on its chain supplies a change of one or two by
the [two-spare lemma](fixed_two_spare_step.md). Some
internal site has a group containing a flag and hence a
[private power arm](apex_limit.md#power-costs-at-the-actual-physical-joints).
This site lies on a through route by 2-connectivity of
the completion. In the exact case use the claim with the
original ancestor interval as the second route. Thus all
retained slots have bounded changes \(h\) and
private power arms of bounded cost \(c\), with the
two-part of \(h\) dividing \(2c\). Keep one common
pair \(h,c\) on linearly many, using the armed route
on odd occurrences and the shorter change option on
even occurrences. All choices concatenate independently.
No arm can meet the remaining path away from its base,
since both poles are used by its own armed route.
Between consecutive armed passages there is a full
change passage. Keep one frequent position residue
modulo \(h\) for the arm bases. Their positions \(F_i\)
have positive density in their span, with cycles of
lengths
\[
              F_j-F_i+2c+hu,\qquad 0\le u\le j-i
\]
for all \(i<j\). The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
now forces a dyadic as in the varying-slot proof.

This restriction leaves exact passages agreeing with
the ancestor distance and some strictly shorter ones,
as well as unbounded overlapping intervals and slots
of growing decorated order.

## Varying slots with arbitrary overlaps

For the varying slots in the preceding application there
is a second, independent way to handle overlaps. **Every
matching of the poles has size \(o(s)\)**. Here a matching
means a collection of slots with all pole sites distinct.
There is no restriction on the pole spans. The private
interiors of the slots must still be disjoint.

In particular the number of varying slots of bounded
decorated order with at least two flags each is \(o(s)\),
even allowing repeated pole sites. Indeed by the
[two-exit test](#two-ordinary-exits) each such slot
supplies a power arm from each of its poles with cost
in \([2,K]\). At a common pole two distinct slots cannot
have the same cost, or the two arms give a dyadic cycle.
Thus each pole occurs boundedly often, and greedy
selection gives the assertion. With just one flag per
slot, a linear family would have to meet a set of
\(o(s)\) poles, by taking the ends of a maximal matching.

### The auxiliary system of lines

Suppose there is a linear matching. Retain a linear
submatching with one fixed pair \(h,c\) as above, with
an armed route and two change routes chosen in each slot.
Keep just its pole sites along the original path, in
order, with directed edges between successive sites
labelled by the physical distances. Add the matching
edges labelled by the bounded slots with all choices,
remembering the order of the two poles in each label.
These edges are separate from the directed ones even
on the same pair. Each finite simple passage using
these edges expands to an actual simple path, using
one route per traversed slot. Directed edges may be
traversed either way. Indeed consecutive gaps have
disjoint interiors and are entirely on the path, which
avoids all slot interiors. Arms used on distinct
traversed slots remain private except at the apex.

Root uniformly at a retained pole. The expected sum
of incident gap lengths is bounded by \(2s\) divided
by the number of poles. Since degrees are bounded,
this gives tightness of every fixed-radius labelled
ball, by first truncating the large gaps and then
counting sites near them. Pass to a subsequential
unimodular limit. The two path ends are invisible
in all fixed balls. Thus there are disjoint directed
double rays, called lines, covering the component,
and a perfect matching. The mean forward gap is finite
by truncation. The constraint excluding dyadic cycles
made from any finite simple passage between two
private arms on its traversed slots transfers, since
a violation has a finite labelled witness.

We will use the following immediate consequence.
There can be no arbitrarily long finite simple
passages using \(m\to\infty\) matching edges, with
the sum of all their gap lengths at most \(C m\)
for one fixed \(C\). Otherwise the odd and even
occurrences of matching edges give the preceding
[integer selection argument](#application-along-a-single-ancestor-path)
on paths of length at most \((C+K)m\).

### Excursions or a forest

Contract the lines abstractly to vertices, leaving the
matching edges in a multigraph. Almost surely this
multigraph is a forest, including exclusion of loops
and parallel pairs. Indeed a finite cycle gives a
simple excursion from one line to itself which avoids
it internally and uses a matching edge. Follow the
cycle, joining successive matching edges along each
intermediate line. The endpoints on the starting line
are distinct by the matching condition. This includes
a single matching edge for a loop.

Here are the stationarity details. For a fixed bound
\(J\), mark every start of such a replacement of a
forward interval of a line with at most \(J\) edges
in both the original and replacing paths. Count
edges in the labelled graph. If any finite cycle
occurs with positive probability then some \(J\)
gives a marked root with positive probability by mass
transport. Shifting to the forward neighbor preserves
the root law since it is an equivariant bijection.
Thus with positive probability the first \(n\)
positions on the root line contain linearly many such
starts by the ergodic theorem. On the same event the
total of the incident gap lengths in the radius-\(J\)
balls about these \(n\) positions is \(O(n)\).
Indeed the sum on a single ball is integrable, by the
degree bound and mass transport of the gap lengths.
Select starts with disjoint radius-\(J\) balls, losing
only a bounded factor, and omit the last \(J\)
positions. Making these replacements on the line
gives a simple passage using linearly many matching
edges of total gap cost \(O(n)\), impossible.

Finally move across the matching edge at the root and
then to the forward neighbor on the receiving line.
This too is a measure preserving root shift, being
a composition of two equivariant bijections. The
successive matching edges never immediately reverse
one another, since a gap is crossed between them.
In a forest of lines the successive lines are therefore
all distinct. This constructs simple passages using
\(m\) matching edges with total gap cost \(O(m)\)
almost surely, by the ergodic theorem and the finite
mean gap. This last contradiction proves the
matching assertion.
