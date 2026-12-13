# Three longitudinal tracks with finite two-pole regions

Let \(B\) be an infinite locally finite simple two-ended 2-connected graph
of minimum degree three, with a unimodular root law. Suppose there are
three vertex-disjoint longitudinal double rays, each with one tail in
each end. This is the case without an end-separating pair. Indeed
after deleting at most two sites the infinite component still meets
both distant guards if no pair separates the ends, so Menger gives
three disjoint paths between them. The
[diagonal net-flow argument](two_ended_marks.md#ends-and-guards)
works verbatim with three colors.

Assume the following local property. If a finite connected subgraph
has distinct poles, an interior vertex, all incidences of its interior
vertices in the subgraph, and becomes 2-connected on adding the pole
edge if necessary, it has two simple pole-to-pole paths whose lengths
differ by one.

**Conclusion.** Almost surely there is an edge common to simple cycles
of all sufficiently large even lengths. In particular for any fixed
\(r,m,L\) we get \(r\) runs, each of \(m+1\) consecutive even lengths,
with each new minimum greater than \(L\) times the preceding maximum,
all through one edge.

This excludes the dyadic-free case when every finite subgraph passes
the [two-site test](terminal_runs.md). Indeed the local property
then follows from the [unit passage](unit_passage.md#two-terminal-consequence).
To spell out the end degrees, the blocks of the finite subgraph are
in a chain between the poles, since adding the pole edge gives
2-connectivity. They cannot be all bridges since the interior degrees
are at least three. In a nonbridge block take its entry and exit as
terminals, possibly the original poles. All other degrees there are
at least three and both terminal degrees at least two. The two-site
test licenses the finite port comparisons of the unit passage, as in
[the comparison check](terminal_runs.md#scope-of-comparisons).
Fix the rest of the chain. No large-order assertion about finite
pieces is needed.

## A deterministic reduction to three connectivity

A finite region with two poles has all its interior incidences
retained, and includes at most one edge directly joining the poles.
For each fixed physical edge only finitely many such regions containing
it are possible. Here take regions with connected edge set and no
isolated vertices. For fixed poles this is immediate from local
finiteness, since interiors are unions of finite components after
deleting the poles. Otherwise along a subsequence at most one pole
is fixed and all remaining poles escape every finite set. Start at
an endpoint of the edge different from any fixed pole. It is
eventually interior. Every fixed vertex other than a fixed pole
eventually lies in the interior too, by following a finite path
avoiding that pole using 2-connectivity. Thus ultimately the region
meets all three double rays in its interior. Each such ray must exit
the finite region by distinct poles in its two directions, impossible
for disjoint rays.

Start with single-edge expansions. Visit each pair of original
vertices infinitely often in any enumeration with repetitions.
If both are still present and deleting them leaves finite components,
replace all those components with their incident edges and any
direct pole edge by one link between the pair. Its expansion is the
union of the replaced expansions. Each finite component touches
both poles, since 2-connectivity persists by projecting paths
between surviving sites, including paths avoiding one specified
surviving vertex. Expansions are finite, connected and private
apart from their ends. Their interiors have no other incidences,
so they are regions as above. Any change of the expansion containing
a given original edge strictly enlarges it. Hence all expansions
stabilize edge by edge, and the star of any surviving vertex
stabilizes by local finiteness.

The final simple graph \(J\) on the surviving vertices has the
stabilized expansions as links. Their edge sets partition the
physical edges, their interiors are disjoint, and any vertex in a
final expansion other than a pole was removed. Conversely a
stabilized pole cannot subsequently be removed. Projecting paths
still gives connectivity after one deletion. A nonbare expansion
becomes 2-connected on completing its poles. After any one deletion
a surviving interior site can reach a surviving pole within the
expansion by a physical path to a surviving pole, stopped at
its first pole. Thus every nonbare expansion admits the local unit
change.

Rays project to rays after possibly omitting an initial partial
traversal, since the expansions are finite and can be crossed
only between their poles. Conversely rays lift by independently
choosing one passage per link. These operations preserve the ends.
A finite separating set in \(J\) works between lifted tails in
\(B\) by projection, and a finite separating set in \(B\) can be
replaced in \(J\) by its surviving vertices and the poles of
expansions containing its removed vertices, by lifting. Thus \(J\)
is two-ended and retains the three disjoint longitudinal double rays.
Deleting two vertices cannot put the ends in different components.
A finite component after two deletions would already occur at a
finite stage by stabilization of the stars of all its vertices.
It would be processed at a later visit to that pair. This proves
3-connectivity.

We require no equivariant choice of this reduction. It will give
a finite witness specified entirely in \(B\).

## A physical strip

Use [the order of guards](two_ended_marks.md#ends-and-guards).
A guard is a finite connected separating set between the ends.
Between ordered disjoint guards \(A,D\) the strip consists of
all vertices except the open left component of \(B-A\) and the
open right component of \(B-D\). It is finite and connected.
Call vertices of a guard with a neighbor outside that guard
sockets.

We claim existence of a strip with the following property. For
**any** two distinct sockets on each guard, the menu of total
lengths of two vertex-disjoint simple through paths between the
prescribed pairs, inside the strip and in either pairing, has
nonzero differences of gcd one or two. Paths may visit additional
guard sites.

In \(J\) take nine disjoint ordered finite induced 2-connected end guards.
For existence take disjoint groups of seven ordinary connected
guards and enlarge the middle of each group to a block strictly
between its outer guards, as in the
[connected separator argument](../shore_push/GuardedSeparatingRimCalibration.md#connected-separators-suffice).
There are at least three vertices in the middle guard. In the
finite band, connectivity between any two of them survives deletion
of any other vertex by shortcutting excursions on intact guards,
one on each side. This places them in one nonbridge block.

Apply the [nine-guard window](../shore_push/GuardedSeparatingRimCalibration.md#integer-flow-consequence)
in \(J\), initially counting each link as one. This gives precisely
the stated menu property at the first and last guards in the torso.
The proof there is local. Three disjoint paths between those end
guards exist by Menger, and trimming to proper passages confines
them to the finite strip. The neighbor-to-rail fan condition in
the middle uses connectivity after at most two deletions, shortcut
on intact inner guards. The central 2-connected guard supplies a
cycle meeting two rails. Hence the finite harmonic orientation
and integral flow argument applies unchanged. Menger for the
initial three paths needs only finite witnesses. Take one path,
for each of its vertices a path avoiding that vertex, then paths
avoiding each possible two-site blocker of this finite family.
There are only finitely many candidates since one blocker site
must be on the first path and another on its avoiding path.

Lift the two end guards by including their vertices and the
expansions of the links of their 2-connected subgraphs. These are
disjoint physical guards by projection. Their sockets are torso
vertices, since interiors of expansions have all incidences
included. The torso through paths lift to physical through paths
in the strip. Indeed their end-guard portions stay in the lifted
guards and the proper middle passages miss both guards internally
by privacy. For every prescribed choice of the exterior socket
pairs, if one of these options uses a nonbare link, two independent
choices there with everything else fixed give consecutive physical
totals. If no option uses one, all the torso totals in the
argument are already physical. Either way the full physical
menu has the required gcd. This proves the claim.

## Repetition and a fixed edge

Suppose the conclusion fails with positive probability.
Condition on this invariant event and, by countability, on
existence of a witnessing strip of order at most some fixed
\(H\). Orient the ends by a fair random choice, reversing
the guards of a witness if necessary. Call every vertex of
any such bounded strip a candidate. This condition is intrinsic
in the physical graph, including the end-separation requirement.
Choose candidates by independent continuous priority minima in
balls of radius \(3H+3\), breaking ties for one witnessing strip
at each chosen center by further labels. Choices are finite by
local finiteness. The selected strips are disjoint. The centers
have positive root probability by visibility of the candidates
and positive selection probability in each finite ball.

In the law conditioned further on the root being a chosen center,
the centers are ordered as the integers, with stationary law
under successor shift. As in the
[stationary repetition lemma](two_ended_marks.md#stationary-repetition-of-witnesses),
a first or last center is impossible by sending all mass to it,
and the finite intervals follow from the order of disjoint
guards. Successor stationarity follows by transporting a bounded
test from each center to its successor. The gaps between strips
have finite mean order by allocating each gap site to the
preceding center. The mass sent per vertex is at most one,
so this expectation is bounded by the reciprocal of the root
probability of a center in the previous law.

Between successive strips choose two disjoint proper paths
from the right guard to the next left guard by Menger and
trimming. They touch the strips only at their sockets. Choose
these connectors and any further ties equivariantly using
labels. Let \(e_i\) be their total edge count after strip \(i\).
Its mean is finite since interiors lie in the gap. In strip
\(i\), use as outside pairs the corresponding connector ends,
and take a baseline pair of minimum total \(b_i\) in its menu.
In a spanning tree of the strip containing both disjoint
baseline paths, let \(c_i^L,c_i^R\) be lengths of the tree paths
joining the two left sockets and the two right sockets,
respectively. They are positive and bounded by \(H\). Tree
bipartition gives
\[
                  c_i^L+c_i^R\equiv b_i\pmod 2 .
\]

Give the stationary process an independent uniform initial bit
and extend it in both directions by
\(p_{i+1}=p_i+b_i+e_i\bmod 2\). This is still stationary.
Whenever \(i<j\) have equal phase \(p_i+c_i^L=p_j+c_j^L\bmod 2\),
closing by the right tree path at \(i\) and the left tree path
at \(j\) gives a simple even cycle of length
\[
          h_{ij}=c_i^R+e_i+\sum_{i<t<j}(b_t+e_t)+c_j^L .
\]
Indeed the two tracks are disjoint and a single cap joins them
at each end, regardless of the permutation at each intermediate
strip. The same holds for all independent replacements of
intermediate through pairs, with parity determined by total
change.

In an ergodic component fix a phase and a menu of positive
frequencies, not necessarily occurring together. Fix one
index \(i\) of that phase and take all later indices \(j\) of
the same phase. By the ergodic theorem, the number of selected
menu occurrences strictly between them grows linearly in \(j\).
Subtract its minimum from the menu. Its positive entries generate
all sufficiently large even integers by nonnegative combinations.
Modulo one positive entry the others generate the subgroup of
multiples of the gcd, and negative coefficients in the finite
group can be replaced by nonnegative ones. Add copies of the
chosen entry to attain all large targets in those residues.
A target \(D\) uses at most \(D\) positive summands. Thus for
some fixed \(\epsilon>0\) and \(D_0\), every even adjustment
from \(D_0\) to \(\epsilon j\) can be realized for large \(j\)
using separate strips.

Also \(h_{ij}=\mu j+o(j)\) with \(0<\mu<\infty\) by the
ergodic theorem, and successive selected \(j\)'s differ by
\(o(j)\) by positive frequency. Hence the resulting even
intervals eventually overlap and cover all sufficiently large
even lengths. Every cycle uses the same nonempty right tree
path at \(i\). This contradicts the conditioning and proves the
conclusion.
