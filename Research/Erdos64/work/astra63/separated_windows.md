# Separating short sections of a path in groups of at most two

Let P be a simple path of m edges in a finite simple graph, along
a sequence m→∞. Ears have both ends on P and otherwise miss P, and
include chords. A family of ears here is vertex-disjoint including
the tips. Assume there is no subsequence with Ω(m) ears between
the first and third, and another such family between the second
and fourth, of four disjoint intervals in order. The two families
are allowed to meet each other.

**Conclusion.** On a subsequence there are o(m) pairwise disjoint
windows (consecutive runs of P vertices), each of o(m) vertices,
with total length Ω(m). They are grouped in ones or twos. There
is a set X of o(m) vertices, allowed to include vertices of P,
such that every ear from one group's windows to a P site outside
that group meets X. The spine edges of P are not ears.

For a longest terminal path of its prescribed parity, the
[interlacing theorem](interlacing_interval.md) gives the hypothesis
if the limiting normalized savings in that parity contain no
interval in some neighborhood of zero.

## A closed relation of ordered contacts

Scale P indices to [0,1]. For every two relatively open rational
intervals with strictly separated closures, pass diagonally to
a subsequence where the maximum family size between them divided
by m converges. Put (x,y), x<y, in R when **all** such pairs of
neighborhoods give positive limits. This is relatively closed
off the diagonal, and pairs in R cannot strictly interlace, by
the hypothesis with four disjoint neighborhoods.

A fixed union U of one or two open intervals with no R pair
from its interior to the exterior of its closure has only o(m)
disjoint ears from U to its complement on P. Indeed in any such
family the tips within δ of the boundedly many endpoints account
for O(δm+1) members. The remaining potential pairs form a compact
set off the diagonal and outside R, hence are covered by finitely
many rational neighborhood pairs with zero limits. Let δ decrease
to zero. Here we only use intervals whose interiors are the
intervals themselves, and endpoints may be excluded.

Consequently for any fixed finite system of such U one can block
all the indicated ears by o(m) vertices. Delete the spine edges.
For each U use vertex Menger between its P sites and all remaining
P sites, allowing the separator to include terminals. Disjoint
joining paths truncate to disjoint ears, by taking a consecutive
pair of visits to P where the side changes. Conversely every such
ear is present in this graph. Take the union of the separators.

## Nested pairs

If R is empty take an ordinary fine partition into open intervals.
Otherwise fix two strictly separated intervals supporting Ω(m)
disjoint ears. Take a weak limit μ of the normalized positions
of a uniformly sampled pair in such a family, along a further
subsequence. Both coordinate marginals have bounded densities,
by the family size and distinct tips. Its compact support lies
in R by testing open neighborhoods. Thus the first projection
has positive Lebesgue measure c, and as x strictly increases,
y can only decrease weakly.

For small ε>0 choose a finite list of support points (x_i,y_i)
with first coordinates ε²-dense in the first projection, strictly
increasing in x and strictly decreasing in y. For example use a
sufficiently fine grid and sample once in each positive-mass cell.
There are almost surely no coordinate ties by absolute continuity,
and the closures of the occupied cells cover the support.

For every consecutive pair use the two windows

    (x_i,x_{i+1})      and      (y_{i+1},y_i).

Their union U has the required separation property. A contact to
the outside of the outer pair would strictly interlace that pair.
A contact to the open central region would strictly interlace
the inner pair. Endpoints themselves are covered by the boundary
estimate.

Omit each group in which either length is larger than ε.
There are at most 2/ε such omissions. The remaining x intervals
have total length at least c−O(ε). Indeed adjoin all list points
on that side, so the resulting union has at most 1+2/ε connected
components, including isolated points. Its ε²-neighborhood covers
the first projection. This proves a fixed positive lower bound
on retained length independently of small ε.

## Passing to physical windows

For fixed ε, take the P indices strictly inside each interval.
Rounding costs only a bounded number of vertices, depending on
the partition. We may exclude s,t, where these denote the two
ends of P, including them in X. Choose ε tending to zero slowly
enough that the total number of windows and all separator sizes
together are o(m), and total retained length is still Ω(m).
All windows have o(m) sites. This proves the conclusion.

In bounded degree a concrete disjoint realization is useful.
Remove X everywhere except for restoring the spine, giving
vertices of X on P only spine incidences. For each group keep
its windows, internal chords and all components outside P in
this modified graph that meet the group, with all their contacts
to it. None can reach another P site outside that group, by
the separator. The retained subgraphs for the groups have
disjoint vertex sets. At most O(Δ|X|+number of windows) sites
have lost incidences, when Δ bounds the degrees before removal.
For a component kept off P all lost neighbors were in X. At a
window site outside X only missing spine continuations and
incidences to X can be lost. No endpoint identification is made.
